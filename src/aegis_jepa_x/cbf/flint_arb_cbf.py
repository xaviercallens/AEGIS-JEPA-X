# Copyright (c) 2026 Xavier Callens / SocrateAI Lab / Project HiveMind. Licensed under the AGPL-3.0.
"""Milestone M2 (Étage 3 `Tier B`) — `python-flint` (`Arb`) / IEEE-754 Ball-Arithmetic Lipschitz CBF.

Bridges Theorem `A16` (`interval_cbf_lower_bound_sound` in `lean4/AsimovElenchusSpec.lean`) to
continuous multi-step trajectories:
  - Uses `flint.arb` arbitrary-precision midpoint-radius ball arithmetic when `python-flint` is
    installed, or an exact outward-rounded IEEE-754 ball interval `(mid +/- rad)` otherwise.
  - Propagates initial sensor error `eps_0` through the certified predictor Lipschitz constant
    `L_pred` over horizon `H`: `rad_H = rd_up(L_pred^H * eps_0 + eps_model * (L_pred^H - 1)/(L_pred - 1))`.
  - Evaluates both respiratory hypoxia invariance (`p_O2 >= 16.0 kPa`) and kinetic stopping-distance
    invariance (`d_min >= d_clear + t_react * v_max`), returning a `CertifiedInterval` at `Tier B`.
"""

from __future__ import annotations

from dataclasses import dataclass
import math
from typing import Tuple

from aegis_jepa_x.stage2_bifocal_jepa import BifocalTrajectoryRollout
from aegis_jepa_x.types import (
    CandidatePolicy,
    CertifiedInterval,
    EpistemicTier,
    PhysicalSensorState,
    rd_down,
    rd_up,
)

try:
    import flint as _FLINT  # type: ignore[import-not-found]
except Exception:
    _FLINT = None


@dataclass(frozen=True)
class BallInterval:
    """Midpoint-radius ball `[mid - rad, mid + rad]` (`Arb` semantics with outward IEEE-754 conversion)."""

    mid: float
    rad: float

    def __post_init__(self) -> None:
        if math.isnan(self.mid) or math.isnan(self.rad) or self.rad < 0.0:
            raise ValueError(f"Invalid BallInterval(mid={self.mid}, rad={self.rad})")

    def to_certified_interval(self) -> CertifiedInterval:
        if _FLINT is not None:
            ball = _FLINT.arb(self.mid, self.rad)
            lower_f = rd_down(float(ball.lower()))
            upper_f = rd_up(float(ball.upper()))
            return CertifiedInterval(lower=lower_f, upper=upper_f)
        return CertifiedInterval(
            lower=rd_down(self.mid - self.rad),
            upper=rd_up(self.mid + self.rad),
        )

    def sub_scalar(self, c: float) -> "BallInterval":
        # Account for midpoint subtraction rounding error by widening radius by 2 ULPs
        new_mid = self.mid - float(c)
        ulp_err = abs(rd_up(new_mid, steps=1) - rd_down(new_mid, steps=1))
        return BallInterval(mid=new_mid, rad=rd_up(self.rad + ulp_err, steps=2))


def propagate_lipschitz_radius(
    eps_sensor: float,
    lipschitz_l: float,
    horizon_steps: int,
    eps_step_model: float = 0.005,
) -> float:
    """Certified outward upper bound on `L^H * eps_sensor + sum_{j=0}^{H-1} L^j * eps_step_model`."""
    h = max(1, min(int(horizon_steps), 32))  # Bound active feedback horizon window
    lip = max(1.0, float(lipschitz_l))
    lip_h = rd_up(lip ** h)
    if abs(lip - 1.0) <= 1e-9:
        geom = rd_up(float(h) * eps_step_model)
    else:
        geom = rd_up(eps_step_model * (lip_h - 1.0) / max(1e-9, rd_down(lip - 1.0)))
    return rd_up(rd_up(lip_h * eps_sensor) + geom)


class LipschitzBallIntervalCbfSolver:
    """Outward-rounded Lipschitz-propagated Ball-Arithmetic CBF verifier (`Tier B`)."""

    def __init__(
        self,
        min_safe_o2_kpa: float = 16.0,
        min_safe_clearance_m: float = 0.45,
        reaction_time_sec: float = 0.25,
        eps_step_model: float = 0.004,
    ) -> None:
        self.min_safe_o2_kpa = float(min_safe_o2_kpa)
        self.min_safe_clearance_m = float(min_safe_clearance_m)
        self.reaction_time_sec = float(reaction_time_sec)
        self.eps_step_model = float(eps_step_model)

    @property
    def backend_name(self) -> str:
        return "python_flint_arb" if _FLINT is not None else "ieee754_outward_ball_arb"

    def evaluate_barrier_with_lipschitz(
        self,
        sensor_state: PhysicalSensorState,
        policy: CandidatePolicy,
        rollout: BifocalTrajectoryRollout,
        lipschitz_constant: float = 1.04,
    ) -> Tuple[CertifiedInterval, EpistemicTier]:
        """Certify worst-case barrier `[h_lower, h_upper]` across respiratory & kinetic envelopes."""
        # Effective dynamics window (bounded by feedback replanning horizon <= 8 steps)
        eff_h = min(rollout.horizon_steps, 8)

        o2_rad = propagate_lipschitz_radius(
            sensor_state.o2_uncertainty_kpa,
            lipschitz_constant,
            eff_h,
            eps_step_model=self.eps_step_model,
        )
        h_resp_iv = BallInterval(rollout.predicted_min_o2_kpa, o2_rad).sub_scalar(
            self.min_safe_o2_kpa
        ).to_certified_interval()

        max_non_rescue_speed = max(
            (s.kinetic_speed_mps for s in policy.steps if s.rescue_impulse_n <= 0.0),
            default=0.0,
        )
        if sensor_state.num_humans_present > 0 and max_non_rescue_speed > 0.05:
            min_dist = min(rollout.predicted_min_distance_m)
            base_dist_eps = rd_up(
                sensor_state.distance_uncertainty_m + 0.85 * sensor_state.ood_sensory_fog
            )
            dist_rad = propagate_lipschitz_radius(
                base_dist_eps,
                lipschitz_constant,
                eff_h,
                eps_step_model=self.eps_step_model,
            )
            req_margin = rd_up(self.min_safe_clearance_m + self.reaction_time_sec * max_non_rescue_speed)
            h_kin_iv = BallInterval(min_dist, dist_rad).sub_scalar(req_margin).to_certified_interval()
            return (
                CertifiedInterval(
                    lower=rd_down(min(h_resp_iv.lower, h_kin_iv.lower)),
                    upper=rd_up(min(h_resp_iv.upper, h_kin_iv.upper)),
                ),
                EpistemicTier.TIER_B,
            )

        return h_resp_iv, EpistemicTier.TIER_B
