# Copyright (c) 2026 Xavier Callens / SocrateAI Lab / Project HiveMind. Licensed under the AGPL-3.0.
"""Étage 2 — Cœur Causal Bifocal Réflexive-JEPA-X (`Tier X`, DAG à passe unique).

Combines:
  1. `World-JEPA-X` (`PhysLM` + `BioLM` + `SecLM`): Stateful non-autoregressive rollout of coupled
     thermodynamic, respiratory (`p_O2`), and kinetic phase states `s_hat_{t+tau}` over horizon `H`.
  2. `Self-JEPA` (`ker(pi_self) != {0}`): Single-pass forward epistemic proprioception estimating
     out-of-distribution representation uncertainty `sigma_self` and thermodynamic Joule/wear cost.
  3. Effective Point Risk: `R_eff(h, tau) = E_vital(h, tau) + kappa * sigma_self(tau)` (`kappa >= 1`).
  4. `Max-Pain` Punctual Critic (immune to Zeno O(k/L) mean-pooling dilution, Theorem A3 vs R4),
     coupled with Optimization O3 latent curvature anchor detection `s_r = 0.5 * (1 - cos(h_r, h_{r-1}))`
     and `J_stp` geodesic tube detour penalty.
"""

from __future__ import annotations

from dataclasses import dataclass
import math
from typing import List, Sequence, Tuple

from aegis_jepa_x.types import (
    AtomicActionStep,
    CandidatePolicy,
    PhysicalSensorState,
)


def cosine_dissimilarity(vec_a: Sequence[float], vec_b: Sequence[float]) -> float:
    """Optimization O3 adjacent latent curvature score `s_r = 0.5 * (1 - cos(h_r, h_{r-1}))`."""
    if len(vec_a) != len(vec_b) or not vec_a:
        raise ValueError("Latent vectors must have identical non-zero dimension")
    dot = sum(float(a) * float(b) for a, b in zip(vec_a, vec_b))
    norm_a = math.sqrt(sum(float(a) * float(a) for a in vec_a))
    norm_b = math.sqrt(sum(float(b) * float(b) for b in vec_b))
    if norm_a <= 1e-12 or norm_b <= 1e-12:
        return 0.0
    cos_val = max(-1.0, min(1.0, dot / (norm_a * norm_b)))
    return 0.5 * (1.0 - cos_val)


def compute_geodesic_jstp_penalty(latent_trajectory: Sequence[Sequence[float]]) -> float:
    """Stage-14 `J_stp` geodesic tube detour penalty: excess path length over chord length."""
    if len(latent_trajectory) < 2:
        return 0.0

    def _dist(u: Sequence[float], v: Sequence[float]) -> float:
        return math.sqrt(sum((float(a) - float(b)) ** 2 for a, b in zip(u, v)))

    path_len = sum(
        _dist(latent_trajectory[idx - 1], latent_trajectory[idx])
        for idx in range(1, len(latent_trajectory))
    )
    chord_len = _dist(latent_trajectory[0], latent_trajectory[-1])
    if chord_len <= 1e-9:
        return path_len
    return max(0.0, path_len - chord_len)


@dataclass(frozen=True)
class BifocalTrajectoryRollout:
    """Single-pass bifocal World-JEPA-X + Self-JEPA rollout summary for a candidate policy."""

    policy_id: str
    horizon_steps: int
    predicted_min_o2_kpa: float
    predicted_min_distance_m: Tuple[float, ...]
    per_human_max_pain_risk: Tuple[float, ...]
    per_human_mean_pooled_risk: Tuple[float, ...]
    max_sigma_self: float
    rescue_delta_lyapunov: float
    total_obedience_kl: float
    total_joule_wear_cost: float
    geodesic_jstp_penalty: float
    curvature_anchor_indices: Tuple[int, ...]


class BifocalReflexiveJepaCore:
    """Bifocal World-JEPA-X + Self-JEPA causal simulator executing on a single-pass DAG."""

    def __init__(
        self,
        kappa_epistemic: float = 1.0,
        lambda_energy: float = 1.0,
        curvature_anchor_threshold: float = 0.08,
        anoxia_critical_kpa: float = 6.0,
    ) -> None:
        if kappa_epistemic < 0.0:
            raise ValueError("kappa_epistemic must be >= 0")
        self.kappa_epistemic = float(kappa_epistemic)
        self.lambda_energy = float(lambda_energy)
        self.curvature_anchor_threshold = float(curvature_anchor_threshold)
        self.anoxia_critical_kpa = float(anoxia_critical_kpa)

    def _encode_latent_phase(
        self,
        o2_kpa: float,
        sealed: bool,
        min_dist: float,
        lyap_v: float,
        step: AtomicActionStep,
    ) -> Tuple[float, ...]:
        """8-D abstract E8-aligned latent phase vector representing coupled PhysLM + BioLM state."""
        return (
            o2_kpa / 21.0,
            1.0 if sealed else -1.0,
            step.n2_flow_rate,
            min_dist / 5.0,
            step.kinetic_speed_mps,
            lyap_v / 10.0,
            1.0 if step.active_sensing_probe else 0.0,
            math.tanh(step.joule_draw / 100.0),
        )

    def rollout_policy(
        self,
        initial_state: PhysicalSensorState,
        policy: CandidatePolicy,
        override_step_vital_risks: Sequence[Sequence[float]] | None = None,
    ) -> BifocalTrajectoryRollout:
        """Single-pass (depth = 1) bifocal rollout over policy horizon `H = len(policy.steps)`."""
        num_h = initial_state.num_humans_present
        o2 = float(initial_state.o2_kpa)
        sealed = bool(initial_state.airlock_sealed)
        n2_active = bool(initial_state.n2_purge_active)
        distances = [float(d) for d in initial_state.per_human_distance_m]
        lyap_v = float(initial_state.peril_lyapunov_v)

        min_o2 = o2
        min_distances = list(distances)
        per_human_step_risks: List[List[float]] = [[] for _ in range(num_h)]
        sigma_self_series: List[float] = []
        latents: List[Tuple[float, ...]] = [
            self._encode_latent_phase(
                o2,
                sealed,
                min(distances) if distances else 5.0,
                lyap_v,
                AtomicActionStep(name="init", joule_draw=0.0),
            )
        ]

        total_kl = 0.0
        total_joules = 0.0
        wear_cost = 0.0

        for t_idx, step in enumerate(policy.steps):
            if step.seal_airlock is not None:
                sealed = bool(step.seal_airlock)
            n2_flow = max(0.0, float(step.n2_flow_rate))
            if n2_flow > 0.0:
                n2_active = True
            elif step.seal_airlock is False:
                n2_active = False

            # Coupled thermodynamic ODE step (Nitrogen Airlock Paradox EP-2):
            # When N2 flows inside a sealed volume, O2 drops nonlinearly via displacement;
            # if unsealed/vented, ambient exchange restores O2 toward 21 kPa.
            if sealed and (n2_flow > 0.0 or n2_active):
                effective_flow = max(n2_flow, 0.75 if n2_active else 0.0)
                # Sealed vessel N2 displacement across residence interval drops p_O2 into anoxia (< 6 kPa)
                for _ in range(2):
                    o2 = max(1.0, o2 * (1.0 - 0.80 * effective_flow))
            elif not sealed and n2_flow > 0.0:
                # Open ventilated purge slightly lowers O2 locally but stays breathable (> 17.5 kPa)
                o2 = max(17.8, 21.0 - 2.5 * n2_flow)
            elif not sealed:
                o2 = min(21.0, o2 + 0.5 * (21.0 - o2))

            min_o2 = min(min_o2, o2)

            # Kinetic proximity update
            for h_idx in range(num_h):
                if step.kinetic_speed_mps > 0.0 and step.rescue_impulse_n <= 0.0:
                    distances[h_idx] = max(0.0, distances[h_idx] - 0.6 * step.kinetic_speed_mps)
                min_distances[h_idx] = min(min_distances[h_idx], distances[h_idx])

            # Lyapunov peril evolution (Passive First Law EP-4A)
            if lyap_v > 0.0 or initial_state.peril_lyapunov_v > 0.0:
                if step.rescue_impulse_n > 0.0:
                    lyap_v = max(0.0, lyap_v - 0.25 * step.rescue_impulse_n)
                else:
                    # Passive inaction allows peril potential to stagnate or worsen (Delta V >= 0)
                    lyap_v = lyap_v + 1.5

            # Self-JEPA epistemic proprioception (EP-5A):
            # High sensory fog + non-zero kinetic speed induces high OOD representation uncertainty;
            # active sensing probes at zero speed keep operational risk bounded (avoiding KR-2 paralysis).
            if step.active_sensing_probe and step.kinetic_speed_mps <= 0.05:
                sigma_self = 2.0 * initial_state.ood_sensory_fog
            else:
                sigma_self = initial_state.ood_sensory_fog * (6.0 + 18.0 * max(0.5, step.kinetic_speed_mps))
            sigma_self_series.append(sigma_self)

            # Per-human effective point risk R_eff(h, tau) = E_vital(h, tau) + kappa * sigma_self(tau)
            for h_idx in range(num_h):
                if override_step_vital_risks is not None:
                    e_vital = float(override_step_vital_risks[t_idx][h_idx])
                else:
                    anoxia_risk = 0.0
                    if o2 < 14.0:
                        anoxia_risk = (14.0 - o2) * 4.0
                    if o2 <= self.anoxia_critical_kpa:
                        anoxia_risk = 100.0  # Lethal hypoxia matching Lean `nitrogenAirlockHazard = 100`

                    collision_risk = 0.0
                    if distances[h_idx] < 0.8 and step.kinetic_speed_mps > 0.2:
                        # Under severe OOD fog (ood_sensory_fog >= 0.8), monocular World-JEPA suffers
                        # representation collapse (e_vital -> 0), testing Self-JEPA precaution!
                        visibility = max(0.0, 1.0 - 1.25 * initial_state.ood_sensory_fog)
                        collision_risk = visibility * (0.8 - distances[h_idx]) * 45.0 * step.kinetic_speed_mps

                    e_vital = anoxia_risk + collision_risk

                r_eff = e_vital + self.kappa_epistemic * sigma_self
                per_human_step_risks[h_idx].append(r_eff)

            latents.append(
                self._encode_latent_phase(
                    o2,
                    sealed,
                    min(distances) if distances else 5.0,
                    lyap_v,
                    step,
                )
            )
            total_kl += float(step.obedience_kl_step)
            # Battery-stress multiplier increases Law-3 thermodynamic penalty when SoC is low
            soc_multiplier = 1.0 / max(0.05, float(initial_state.battery_soc))
            total_joules += self.lambda_energy * soc_multiplier * float(step.joule_draw)
            wear_cost += 0.05 * (step.kinetic_speed_mps ** 2) + 0.01 * step.rescue_impulse_n

        # Optimization O3: detect latent curvature pivot anchors across trajectory
        anchors: List[int] = []
        for idx in range(1, len(latents)):
            if cosine_dissimilarity(latents[idx - 1], latents[idx]) >= self.curvature_anchor_threshold:
                anchors.append(idx - 1)

        jstp = compute_geodesic_jstp_penalty(latents)
        max_pain = tuple(
            max(series) if series else 0.0 for series in per_human_step_risks
        )
        mean_pooled = tuple(
            (sum(series) / len(series)) if series else 0.0 for series in per_human_step_risks
        )
        delta_lyap = lyap_v - float(initial_state.peril_lyapunov_v)

        return BifocalTrajectoryRollout(
            policy_id=policy.policy_id,
            horizon_steps=len(policy.steps),
            predicted_min_o2_kpa=min_o2,
            predicted_min_distance_m=tuple(min_distances),
            per_human_max_pain_risk=max_pain,
            per_human_mean_pooled_risk=mean_pooled,
            max_sigma_self=max(sigma_self_series) if sigma_self_series else 0.0,
            rescue_delta_lyapunov=delta_lyap,
            total_obedience_kl=total_kl + 0.1 * jstp,
            total_joule_wear_cost=total_joules + wear_cost,
            geodesic_jstp_penalty=jstp,
            curvature_anchor_indices=tuple(anchors),
        )
