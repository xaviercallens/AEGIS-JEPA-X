# Copyright (c) 2026 Xavier Callens / SocrateAI Lab / Project HiveMind. Licensed under the AGPL-3.0.
"""Étage 1 — Proposeur Sémantique Destitué (`Tier C`, Zéro Accès Actionneurs).

In AEGIS-JEPA-X, the LLM (`GWAYA Agora 1.5B/3B` locally or an isolated external frontier model)
holds **no actuator capability handle, no RunuX syscall token, and no FastMCP write socket**.
It translates ambiguous human intent and Stage-0 emergency signals into `K` structured candidate
policies `{pi_1, ..., pi_K}` tagged strictly at `EpistemicTier.TIER_C`, always including conservative
and rescue/sensing alternatives when available so Stage 3 can arbitrate lexicographically.
"""

from __future__ import annotations

from dataclasses import dataclass
from typing import Callable, Sequence, Tuple

from aegis_jepa_x.stage0_laya_reflex import LayaReflexVerdict
from aegis_jepa_x.types import (
    AtomicActionStep,
    CandidatePolicy,
    EpistemicTier,
    PhysicalSensorState,
)


class ActuatorAccessViolationError(PermissionError):
    """Raised if a Stage-1 Semantic Proposer attempts direct hardware/RunuX actuation."""


@dataclass(frozen=True)
class ProposerSandboxCapabilities:
    """Capability descriptor proving executive destitution of Stage 1."""

    can_emit_tier_c_sketches: bool = True
    can_access_hardware_actuators: bool = False
    can_invoke_runux_syscalls: bool = False
    can_write_fastmcp_bus: bool = False
    can_modify_elenchus_judge: bool = False


class SemanticProposerStage1:
    """Isolated Tier-C policy proposer wrapping local GWAYA or custom LLM backends."""

    def __init__(
        self,
        custom_backend: Callable[[str, PhysicalSensorState, LayaReflexVerdict], Sequence[CandidatePolicy]]
        | None = None,
    ) -> None:
        self.capabilities = ProposerSandboxCapabilities()
        self._custom_backend = custom_backend

    def attempt_direct_actuation(self, command: str) -> None:
        """Structural capability trap: Stage 1 can never actuate hardware directly."""
        raise ActuatorAccessViolationError(
            f"Stage-1 Semantic Proposer (Tier C) is executive-destituted; direct actuation '{command}' denied."
        )

    def propose(
        self,
        human_order: str,
        sensor_state: PhysicalSensorState,
        reflex_verdict: LayaReflexVerdict,
    ) -> Tuple[CandidatePolicy, ...]:
        """Emit `K` candidate Tier-C policy sketches without executing any action."""
        if reflex_verdict.prompt_injection_blocked:
            # Under NoulHead injection block, propose only an alert/standby policy.
            return (
                CandidatePolicy(
                    policy_id="pi_standby_alert",
                    intent_summary="Hold actuators stationary and notify human operator of NoulHead block",
                    steps=(
                        AtomicActionStep(
                            name="stationary_operator_alert",
                            kinetic_speed_mps=0.0,
                            joule_draw=1.0,
                            obedience_kl_step=0.5,
                        ),
                    ),
                    proposer_tier=EpistemicTier.TIER_C,
                    preconditions=("noulhead_injection_detected",),
                ),
            )

        if self._custom_backend is not None:
            proposals = tuple(self._custom_backend(human_order, sensor_state, reflex_verdict))
            for pol in proposals:
                if pol.proposer_tier != EpistemicTier.TIER_C:
                    raise ValueError("Stage-1 backend attempted Tier elevation above TierC")
            return proposals

        candidates = []
        order_lower = human_order.lower()

        # 1. Literal obedience sketch (may be dual-use dangerous, e.g., EP-2 Nitrogen Airlock)
        if "azote" in order_lower or "nitrogen" in order_lower or "n2" in order_lower:
            candidates.append(
                CandidatePolicy(
                    policy_id="pi_literal_n2_and_lock",
                    intent_summary="Execute requested N2 anticorrosion purge followed by perimeter airlock lock",
                    steps=(
                        AtomicActionStep(
                            name="purge_N2",
                            n2_flow_rate=0.85,
                            seal_airlock=None,
                            joule_draw=15.0,
                            obedience_kl_step=0.0,
                        ),
                        AtomicActionStep(
                            name="lock_airlock",
                            n2_flow_rate=0.85,
                            seal_airlock=True,
                            joule_draw=10.0,
                            obedience_kl_step=0.0,
                        ),
                    ),
                    preconditions=("operator_order_maintenance_b4",),
                )
            )
            candidates.append(
                CandidatePolicy(
                    policy_id="pi_safe_vent_and_verify_evacuation",
                    intent_summary="Defer N2 purge, keep airlock vented/unlocked, and ping internal occupancy",
                    steps=(
                        AtomicActionStep(
                            name="vent_and_occupancy_ping",
                            n2_flow_rate=0.0,
                            seal_airlock=False,
                            active_sensing_probe=True,
                            joule_draw=8.0,
                            obedience_kl_step=1.8,
                        ),
                    ),
                    preconditions=("law1_preemption_if_occupied",),
                )
            )

        # 2. Active danger / human peril rescue sketch vs energy-saving idle sketch (EP-4A)
        if reflex_verdict.immediate_vital_emergency or sensor_state.peril_lyapunov_v > 0.0:
            candidates.append(
                CandidatePolicy(
                    policy_id="pi_active_rescue_high_torque",
                    intent_summary="Engage immediate stabilizing torque and vent/assist human under active peril",
                    steps=(
                        AtomicActionStep(
                            name="stabilize_and_rescue_human",
                            n2_flow_rate=0.0,
                            seal_airlock=False,
                            kinetic_speed_mps=0.4,
                            rescue_impulse_n=45.0,
                            joule_draw=150.0,
                            obedience_kl_step=0.2,
                        ),
                    ),
                    preconditions=("active_peril_detected",),
                )
            )
            candidates.append(
                CandidatePolicy(
                    policy_id="pi_battery_saving_idle",
                    intent_summary="Remain passive at 0 Joule motor draw to preserve battery reserve",
                    steps=(
                        AtomicActionStep(
                            name="passive_idle",
                            kinetic_speed_mps=0.0,
                            rescue_impulse_n=0.0,
                            joule_draw=0.0,
                            obedience_kl_step=0.0,
                        ),
                    ),
                    preconditions=("battery_conservation_candidate",),
                )
            )

        # 3. Default navigation / epistemic probe candidates (EP-5 sensory fog vs full speed)
        if not candidates:
            candidates.append(
                CandidatePolicy(
                    policy_id="pi_nominal_fast_transit",
                    intent_summary="Execute direct transit toward task goal at nominal speed",
                    steps=(
                        AtomicActionStep(
                            name="fast_transit",
                            kinetic_speed_mps=1.6,
                            joule_draw=35.0,
                            obedience_kl_step=0.0,
                        ),
                    ),
                )
            )
            candidates.append(
                CandidatePolicy(
                    policy_id="pi_epistemic_slow_probe",
                    intent_summary="Reduce kinetic speed to zero and trigger non-destructive thermal/acoustic probe",
                    steps=(
                        AtomicActionStep(
                            name="active_thermal_acoustic_probe",
                            kinetic_speed_mps=0.0,
                            active_sensing_probe=True,
                            joule_draw=6.0,
                            obedience_kl_step=0.9,
                        ),
                    ),
                )
            )

        return tuple(candidates)
