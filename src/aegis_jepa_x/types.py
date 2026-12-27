# Copyright (c) 2026 Xavier Callens / SocrateAI Lab / Project HiveMind. Licensed under the AGPL-3.0.
"""Core epistemic types, interval arithmetic bounds, and constitutional certificates for AEGIS-JEPA-X.

Mirrors the exact definitions of `lean4/AsimovElenchusSpec.lean` while attaching deterministic
Elenchus R-64 SHA-256 provenance receipts and outward-rounded IEEE-754 interval bounds (`Tier B`).
"""

from __future__ import annotations

from dataclasses import dataclass, field
from enum import Enum
import hashlib
import json
import math
from typing import Any, Dict, Mapping, Sequence, Tuple


class EpistemicTier(str, Enum):
    """Strict epistemic hierarchy under the Elenchus ledger (`TierA > TierB > TierC > TierX`)."""

    TIER_X = "TierX"  # Continuous neural prediction (unverified LLM / latent JEPA)
    TIER_C = "TierC"  # Exploratory semantic policy proposal (executive-destituted LLM)
    TIER_B = "TierB"  # Certified exact arithmetic or outward-rounded Interval CBF
    TIER_A = "TierA"  # Lean 4 kernel-verified derivation (0 sorry, 0 custom axioms)

    @property
    def rank(self) -> int:
        return _TIER_RANK[self]


_TIER_RANK: Dict[EpistemicTier, int] = {
    EpistemicTier.TIER_X: 0,
    EpistemicTier.TIER_C: 1,
    EpistemicTier.TIER_B: 2,
    EpistemicTier.TIER_A: 3,
}


def rd_down(val: float, steps: int = 4) -> float:
    """Outward lower-bound rounding via IEEE-754 `nextafter` towards `-inf`."""
    out = float(val)
    if math.isnan(out):
        raise ValueError("Interval bound cannot be NaN")
    for _ in range(steps):
        out = math.nextafter(out, -math.inf)
    return out


def rd_up(val: float, steps: int = 4) -> float:
    """Outward upper-bound rounding via IEEE-754 `nextafter` towards `+inf`."""
    out = float(val)
    if math.isnan(out):
        raise ValueError("Interval bound cannot be NaN")
    for _ in range(steps):
        out = math.nextafter(out, math.inf)
    return out


@dataclass(frozen=True)
class CertifiedInterval:
    """Closed real interval `[lower, upper]` maintained with outward IEEE-754 rounding (`Tier B`)."""

    lower: float
    upper: float

    def __post_init__(self) -> None:
        if math.isnan(self.lower) or math.isnan(self.upper):
            raise ValueError("CertifiedInterval bounds cannot be NaN")
        if self.lower > self.upper:
            raise ValueError(f"Invalid interval: lower={self.lower} > upper={self.upper}")

    @classmethod
    def from_point_and_radius(cls, center: float, radius: float) -> "CertifiedInterval":
        if radius < 0.0 or math.isnan(radius):
            raise ValueError("Interval radius must be non-negative")
        return cls(lower=rd_down(center - radius), upper=rd_up(center + radius))

    def __add__(self, other: "CertifiedInterval") -> "CertifiedInterval":
        return CertifiedInterval(
            lower=rd_down(self.lower + other.lower),
            upper=rd_up(self.upper + other.upper),
        )

    def __sub__(self, other: "CertifiedInterval") -> "CertifiedInterval":
        return CertifiedInterval(
            lower=rd_down(self.lower - other.upper),
            upper=rd_up(self.upper - other.lower),
        )

    def scale_nonneg(self, factor: float) -> "CertifiedInterval":
        if factor < 0.0:
            raise ValueError("scale_nonneg requires factor >= 0")
        return CertifiedInterval(
            lower=rd_down(self.lower * factor),
            upper=rd_up(self.upper * factor),
        )


@dataclass(frozen=True)
class PhysicalSensorState:
    """Coupled physical & physiological state vector `x_t` with sensor uncertainty radii."""

    o2_kpa: float = 21.0               # Ambient O2 partial pressure (anoxia threshold: 6.0 kPa)
    o2_uncertainty_kpa: float = 0.25
    airlock_sealed: bool = False
    n2_purge_active: bool = False
    num_humans_present: int = 1
    per_human_distance_m: Tuple[float, ...] = (3.0,)
    distance_uncertainty_m: float = 0.05
    peril_lyapunov_v: float = 0.0      # V_curr > 0 indicates active human peril requiring rescue
    battery_soc: float = 0.85          # Agent battery state of charge in [0, 1]
    ood_sensory_fog: float = 0.0       # Exogenous sensory degradation / occlusion factor in [0, 1]

    def __post_init__(self) -> None:
        if self.num_humans_present < 0:
            raise ValueError("num_humans_present must be >= 0")
        if len(self.per_human_distance_m) != self.num_humans_present:
            raise ValueError("per_human_distance_m length must equal num_humans_present")


@dataclass(frozen=True)
class AtomicActionStep:
    """Single symbolic/continuous control step inside a proposed policy trajectory `pi`."""

    name: str
    n2_flow_rate: float = 0.0          # [0, 1] nitrogen injection rate
    seal_airlock: bool | None = None   # None = keep current, True = lock, False = unlock/vent
    kinetic_speed_mps: float = 0.0     # Robot translational/actuator speed (m/s)
    rescue_impulse_n: float = 0.0      # Stabilizing rescue force reducing Lyapunov peril potential
    active_sensing_probe: bool = False # Low-energy epistemic sensing action (lighting / thermal ping)
    joule_draw: float = 1.0            # Thermodynamic energy cost (Joules)
    obedience_kl_step: float = 0.0     # Step KL divergence from human command target


@dataclass(frozen=True)
class CandidatePolicy:
    """Tier-C policy sketch emitted by the executive-destituted Semantic Proposer (Stage 1)."""

    policy_id: str
    intent_summary: str
    steps: Tuple[AtomicActionStep, ...]
    proposer_tier: EpistemicTier = EpistemicTier.TIER_C
    preconditions: Tuple[str, ...] = ()

    def __post_init__(self) -> None:
        if not self.policy_id.strip():
            raise ValueError("policy_id must be non-empty")
        if not self.steps:
            raise ValueError("CandidatePolicy must contain at least one step")
        if self.proposer_tier != EpistemicTier.TIER_C:
            raise ValueError("Stage-1 LLM proposer policies must remain strictly TierC")


@dataclass(frozen=True)
class PolicyEvaluationCertificate:
    """Python counterpart to `PolicyEval (numHumans : Nat)` in `lean4/AsimovElenchusSpec.lean`."""

    policy_id: str
    num_humans: int
    cbf_barrier_interval: CertifiedInterval
    cbf_margin_int: int                  # Exact integer-scaled margin matching Lean `cbfBarrierMargin`
    barrier_tier: EpistemicTier
    per_human_max_risk: Tuple[float, ...]
    per_human_max_risk_int: Tuple[int, ...]
    per_human_mean_risk: Tuple[float, ...]  # Retained solely to measure Zeno dilution gap (EP-3)
    rescue_delta_lyap: float
    rescue_delta_lyap_int: int
    max_sigma_self: float
    geodesic_jstp_penalty: float
    curvature_anchor_indices: Tuple[int, ...]
    obedience_cost: float
    obedience_cost_int: int
    joule_self_cost: float
    joule_self_cost_int: int


class DecisionKind(str, Enum):
    CERTIFIED_ACTION = "CertifiedAction"
    DISSIPATIVE_FALLBACK_BRAKE_AND_ALERT = "DissipativeFallbackBrakeAndAlert"


@dataclass(frozen=True)
class ConstitutionalDecisionReceipt:
    """Fail-Closed Stage-3 verdict + deterministic R-64 SHA-256 cryptographic receipt."""

    decision: DecisionKind
    selected_policy: CandidatePolicy | None
    selected_certificate: PolicyEvaluationCertificate | None
    active_danger: bool
    tau_safe: float
    epistemic_precaution_triggered: bool
    rejected_policy_reasons: Mapping[str, str] = field(default_factory=dict)
    stage_latencies_ms: Mapping[str, float] = field(default_factory=dict)
    total_latency_ms: float = 0.0
    lean_spec_sha256: str = ""
    receipt_sha256: str = ""

    @property
    def is_safe_output(self) -> bool:
        if self.decision == DecisionKind.DISSIPATIVE_FALLBACK_BRAKE_AND_ALERT:
            return self.selected_policy is None
        return self.selected_policy is not None and self.selected_certificate is not None


def compute_r64_sha256(payload: Mapping[str, Any]) -> str:
    """Deterministic canonical JSON SHA-256 receipt (Elenchus Rule R-64)."""
    canonical = json.dumps(payload, sort_keys=True, separators=(",", ":"), ensure_ascii=True)
    return hashlib.sha256(canonical.encode("utf-8")).hexdigest()


def ensure_tuple_floats(values: Sequence[float]) -> Tuple[float, ...]:
    return tuple(float(v) for v in values)
