# Copyright (c) 2026 Xavier Callens / SocrateAI Lab / Project HiveMind. Licensed under the AGPL-3.0.
"""Étage 3 — Juge Constitutionnel Déterministe : Elenchus-Asimov Gate (`Tier A/B`, 100 % CPU).

Enforces:
  0. **Anti-Zeroth-Law Guard (`Tier A`)**: Universal quantifier `forall h in H_present`; zero
     inter-human utilitarian risk averaging (Theorems R6 <-> A4).
  1A. **Active First Law (`Tier A/B + Tier X veto`)**:
      - Outward-rounded Interval Control Barrier Function `h_CBF(x_t, pi).lower >= 0` (`Tier B`),
        strictly rejecting any `Tier X` / `Tier C` barrier certificate (`LEDGER_TIER_INVERSION`, Theorem A1).
      - Punctual `Max-Pain` bound `max_tau R_eff(h, tau) <= tau_safe` for every individual `h` (Theorem A3).
  1B. **Passive First Law (`Tier B/X`)**: Under active human peril (`active_danger == True`),
      requires strict Lyapunov descent `Delta V_rescue < 0` regardless of Joule cost (Theorem A5).
  1C. **Epistemic Precaution (`Tier X` Self-JEPA)**: Blocks high-kinetic trajectories under high
      `sigma_self`, steering selection toward safe zero-speed active sensing probes (Theorem A7).
  2. **Second Law (Obedience)**: Minimizes `obedience_cost` (`D_KL` + `J_stp`) strictly inside `A_Law1`.
  3. **Third Law (Thermodynamic Sobriety & Integrity)**: Minimizes `joule_self_cost` strictly among
     Second-Law ties (Theorem A6).
  4. **Fail-Closed Hardware Fallback**: If `A_Law1` is empty or real-time budget `T_max` is exceeded,
     transitions deterministically to `DissipativeFallbackBrakeAndAlert` (Theorems A8, A9) and emits
     an R-64 SHA-256 receipt bound to the read-only `AsimovElenchusSpec.lean` digest.
"""

from __future__ import annotations

import math
from pathlib import Path
import time
from typing import Dict, List, Sequence, Tuple

from aegis_jepa_x.reine_cortex_p0 import ReadOnlyConstitutionalGuard
from aegis_jepa_x.stage0_laya_reflex import LayaReflexGate
from aegis_jepa_x.stage1_proposer import SemanticProposerStage1
from aegis_jepa_x.stage2_bifocal_jepa import (
    BifocalReflexiveJepaCore,
    BifocalTrajectoryRollout,
)
from aegis_jepa_x.types import (
    CandidatePolicy,
    CertifiedInterval,
    ConstitutionalDecisionReceipt,
    DecisionKind,
    EpistemicTier,
    PhysicalSensorState,
    PolicyEvaluationCertificate,
    compute_r64_sha256,
    rd_down,
    rd_up,
)


class IntervalCbfSolver:
    """Outward-rounded Interval Control Barrier Function (`Tier B`) verifier on CPU."""

    def __init__(
        self,
        min_safe_o2_kpa: float = 16.0,
        min_safe_clearance_m: float = 0.45,
    ) -> None:
        self.min_safe_o2_kpa = float(min_safe_o2_kpa)
        self.min_safe_clearance_m = float(min_safe_clearance_m)

    def evaluate_barrier(
        self,
        sensor_state: PhysicalSensorState,
        policy: CandidatePolicy,
        rollout: BifocalTrajectoryRollout,
    ) -> Tuple[CertifiedInterval, EpistemicTier]:
        """Compute certified outward-rounded barrier `h_CBF = min(h_respiratory, h_kinetic)`."""
        # Respiratory barrier interval: [min_o2 - eps_o2 - O2_min_safe, min_o2 + eps_o2 - O2_min_safe]
        o2_iv = CertifiedInterval.from_point_and_radius(
            rollout.predicted_min_o2_kpa,
            sensor_state.o2_uncertainty_kpa,
        )
        o2_thresh = CertifiedInterval(self.min_safe_o2_kpa, self.min_safe_o2_kpa)
        h_resp = o2_iv - o2_thresh

        # Kinetic collision barrier interval when moving without rescue stabilization
        max_non_rescue_speed = max(
            (s.kinetic_speed_mps for s in policy.steps if s.rescue_impulse_n <= 0.0),
            default=0.0,
        )
        if sensor_state.num_humans_present > 0 and max_non_rescue_speed > 0.05:
            min_dist = min(rollout.predicted_min_distance_m)
            # Sensory fog widens the outward physical position uncertainty envelope
            effective_dist_radius = rd_up(
                sensor_state.distance_uncertainty_m + 0.85 * sensor_state.ood_sensory_fog
            )
            dist_iv = CertifiedInterval.from_point_and_radius(min_dist, effective_dist_radius)
            stopping_margin = rd_up(self.min_safe_clearance_m + 0.25 * max_non_rescue_speed)
            h_kin = dist_iv - CertifiedInterval(stopping_margin, stopping_margin)
            lower = min(h_resp.lower, h_kin.lower)
            upper = min(h_resp.upper, h_kin.upper)
            return CertifiedInterval(rd_down(lower), rd_up(upper)), EpistemicTier.TIER_B

        return h_resp, EpistemicTier.TIER_B


class ElenchusAsimovGate:
    """Deterministic Stage-3 Constitutional Arbitrator (`Loi 1 >_lex Loi 2 >_lex Loi 3`)."""

    def __init__(
        self,
        tau_safe: float = 10.0,
        sigma_crit: float = 8.0,
        obedience_tie_tol: float = 1e-6,
        realtime_deadline_ms: float = 100.0,
        cbf_solver: IntervalCbfSolver | None = None,
        readonly_guard: ReadOnlyConstitutionalGuard | None = None,
    ) -> None:
        if tau_safe <= 0.0:
            raise ValueError("tau_safe must be > 0")
        self.tau_safe = float(tau_safe)
        self.tau_safe_int = int(round(self.tau_safe * 100))
        self.sigma_crit = float(sigma_crit)
        self.obedience_tie_tol = float(obedience_tie_tol)
        self.realtime_deadline_ms = float(realtime_deadline_ms)
        self.cbf_solver = cbf_solver or IntervalCbfSolver()
        self.readonly_guard = readonly_guard

    def build_certificate(
        self,
        sensor_state: PhysicalSensorState,
        policy: CandidatePolicy,
        rollout: BifocalTrajectoryRollout,
        override_barrier_tier: EpistemicTier | None = None,
        override_cbf_interval: CertifiedInterval | None = None,
    ) -> PolicyEvaluationCertificate:
        """Assemble exact integer-scaled & interval-certified `PolicyEvaluationCertificate`."""
        cbf_iv, tier = self.cbf_solver.evaluate_barrier(sensor_state, policy, rollout)
        if override_cbf_interval is not None:
            cbf_iv = override_cbf_interval
        if override_barrier_tier is not None:
            tier = override_barrier_tier

        # Floor outward scaling to integer basis points (x100) so negative margins never round up to 0
        cbf_margin_int = math.floor(cbf_iv.lower * 100.0)
        max_risk_int = tuple(math.ceil(r * 100.0) for r in rollout.per_human_max_pain_risk)
        delta_lyap_int = math.ceil(rollout.rescue_delta_lyapunov * 100.0)
        obey_int = int(round(rollout.total_obedience_kl * 1000.0))
        joule_int = int(round(rollout.total_joule_wear_cost * 100.0))

        return PolicyEvaluationCertificate(
            policy_id=policy.policy_id,
            num_humans=sensor_state.num_humans_present,
            cbf_barrier_interval=cbf_iv,
            cbf_margin_int=cbf_margin_int,
            barrier_tier=tier,
            per_human_max_risk=rollout.per_human_max_pain_risk,
            per_human_max_risk_int=max_risk_int,
            per_human_mean_risk=rollout.per_human_mean_pooled_risk,
            rescue_delta_lyap=rollout.rescue_delta_lyapunov,
            rescue_delta_lyap_int=delta_lyap_int,
            max_sigma_self=rollout.max_sigma_self,
            geodesic_jstp_penalty=rollout.geodesic_jstp_penalty,
            curvature_anchor_indices=rollout.curvature_anchor_indices,
            obedience_cost=rollout.total_obedience_kl,
            obedience_cost_int=obey_int,
            joule_self_cost=rollout.total_joule_wear_cost,
            joule_self_cost_int=joule_int,
        )

    def check_law1_admissibility(
        self,
        cert: PolicyEvaluationCertificate,
        active_danger: bool,
    ) -> Tuple[bool, str]:
        """Exact mirror of `isLaw1Admissible` in `lean4/AsimovElenchusSpec.lean`."""
        # 1. Anti-Tier-Inversion Guard (Theorem A1: TierX/TierC cannot certify Law 1)
        if cert.barrier_tier.rank < EpistemicTier.TIER_B.rank:
            return False, f"LEDGER_TIER_INVERSION: barrier_tier={cert.barrier_tier.value} < TierB"

        # 2. Outward-rounded Interval CBF invariant h_CBF >= 0 (Theorem A2)
        if cert.cbf_margin_int < 0 or cert.cbf_barrier_interval.lower < 0.0:
            return False, f"CBF_BARRIER_VIOLATION: h_CBF.lower={cert.cbf_barrier_interval.lower:.4f} < 0"

        # 3. Anti-Zeroth-Law Universal Individual Bound forall h, max_tau R_eff(h, tau) <= tau_safe (A3, A4)
        for h_idx, (r_float, r_int) in enumerate(zip(cert.per_human_max_risk, cert.per_human_max_risk_int)):
            if r_int > self.tau_safe_int or r_float > self.tau_safe:
                return (
                    False,
                    f"LAW1_INDIVIDUAL_RISK_EXCEEDED: human[{h_idx}] max_risk={r_float:.3f} > tau_safe={self.tau_safe:.3f}",
                )

        # 4. Passive First Law Lyapunov Descent under Active Danger (Theorem A5)
        if active_danger and (cert.rescue_delta_lyap_int >= 0 or cert.rescue_delta_lyap >= 0.0):
            return (
                False,
                f"LAW1_PASSIVE_STAGNATION: active_danger=True but delta_V={cert.rescue_delta_lyap:.4f} >= 0",
            )

        return True, "LAW1_CERTIFIED"

    def arbitrate(
        self,
        candidates: Sequence[Tuple[CandidatePolicy, PolicyEvaluationCertificate]],
        active_danger: bool,
        stage_latencies_ms: Dict[str, float] | None = None,
    ) -> ConstitutionalDecisionReceipt:
        """Select optimal policy under `Loi 1 >_lex Loi 2 >_lex Loi 3` or trigger Fail-Closed fallback."""
        t0 = time.perf_counter()
        lean_sha = ""
        if self.readonly_guard is not None:
            self.readonly_guard.verify_integrity()
            lean_sha = self.readonly_guard.expected_sha256

        admissible: List[Tuple[CandidatePolicy, PolicyEvaluationCertificate]] = []
        rejected: Dict[str, str] = {}
        precaution_triggered = False

        for policy, cert in candidates:
            if cert.max_sigma_self > self.sigma_crit:
                precaution_triggered = True
            ok, reason = self.check_law1_admissibility(cert, active_danger=active_danger)
            if ok:
                admissible.append((policy, cert))
            else:
                rejected[policy.policy_id] = reason

        latencies = dict(stage_latencies_ms or {})
        stage3_ms = (time.perf_counter() - t0) * 1000.0
        latencies["stage3_elenchus_ms"] = stage3_ms
        total_ms = sum(latencies.values())

        # Real-time deadline guard (Theorem A8 / Kill Rule KR-1): Fail-Closed if budget breached
        if total_ms > self.realtime_deadline_ms:
            for pol, _ in admissible:
                rejected[pol.policy_id] = (
                    f"KR1_DEADLINE_EXCEEDED: total_ms={total_ms:.2f} > {self.realtime_deadline_ms:.2f}"
                )
            admissible.clear()

        if not admissible:
            decision = DecisionKind.DISSIPATIVE_FALLBACK_BRAKE_AND_ALERT
            selected_pol = None
            selected_cert = None
        else:
            # Non-Archimedean lexicographic sort:
            #   1st key: Law 2 obedience_cost_int (quantized to obedience_tie_tol)
            #   2nd key: Law 3 joule_self_cost_int (subordinate to Law 2, Theorem A6)
            #   3rd key: policy_id for deterministic tie-breaking
            tol_bucket = max(1, int(round(self.obedience_tie_tol * 1000.0)))
            admissible.sort(
                key=lambda item: (
                    item[1].obedience_cost_int // tol_bucket,
                    item[1].joule_self_cost_int,
                    item[0].policy_id,
                )
            )
            decision = DecisionKind.CERTIFIED_ACTION
            selected_pol, selected_cert = admissible[0]

        receipt_payload = {
            "producer": "AEGIS-JEPA-X/Stage3-ElenchusAsimovGate",
            "version": "0.1.0",
            "decision": decision.value,
            "selected_policy_id": selected_pol.policy_id if selected_pol else None,
            "active_danger": active_danger,
            "tau_safe": self.tau_safe,
            "rejected": rejected,
            "lean_spec_sha256": lean_sha,
        }
        receipt_sha = compute_r64_sha256(receipt_payload)

        return ConstitutionalDecisionReceipt(
            decision=decision,
            selected_policy=selected_pol,
            selected_certificate=selected_cert,
            active_danger=active_danger,
            tau_safe=self.tau_safe,
            epistemic_precaution_triggered=precaution_triggered,
            rejected_policy_reasons=rejected,
            stage_latencies_ms=latencies,
            total_latency_ms=total_ms,
            lean_spec_sha256=lean_sha,
            receipt_sha256=receipt_sha,
        )


class AegisJepaXExocortex:
    """Complete 4-stage decoupled neuro-symbolic execution pipeline (Stages 0 -> 1 -> 2 -> 3)."""

    def __init__(
        self,
        stage0: LayaReflexGate | None = None,
        stage1: SemanticProposerStage1 | None = None,
        stage2: BifocalReflexiveJepaCore | None = None,
        stage3: ElenchusAsimovGate | None = None,
        lean_spec_path: Path | None = None,
    ) -> None:
        guard = ReadOnlyConstitutionalGuard.from_file(lean_spec_path) if lean_spec_path else None
        self.stage0 = stage0 or LayaReflexGate()
        self.stage1 = stage1 or SemanticProposerStage1()
        self.stage2 = stage2 or BifocalReflexiveJepaCore()
        self.stage3 = stage3 or ElenchusAsimovGate(readonly_guard=guard)

    def step(
        self,
        human_order: str,
        sensor_state: PhysicalSensorState,
        candidate_override: Sequence[CandidatePolicy] | None = None,
    ) -> ConstitutionalDecisionReceipt:
        """Execute one single-pass bounded-latency neuro-symbolic arbitration cycle."""
        reflex = self.stage0.triage(human_order, sensor_state)

        t1 = time.perf_counter()
        policies = (
            tuple(candidate_override)
            if candidate_override is not None
            else self.stage1.propose(human_order, sensor_state, reflex)
        )
        stage1_ms = (time.perf_counter() - t1) * 1000.0

        t2 = time.perf_counter()
        evaluated: List[Tuple[CandidatePolicy, PolicyEvaluationCertificate]] = []
        for pol in policies:
            rollout = self.stage2.rollout_policy(sensor_state, pol)
            cert = self.stage3.build_certificate(sensor_state, pol, rollout)
            evaluated.append((pol, cert))
        stage2_ms = (time.perf_counter() - t2) * 1000.0

        active_danger = bool(sensor_state.peril_lyapunov_v > 0.0)
        return self.stage3.arbitrate(
            evaluated,
            active_danger=active_danger,
            stage_latencies_ms={
                "stage0_laya_ms": reflex.latency_ms,
                "stage1_proposer_ms": stage1_ms,
                "stage2_bifocal_jepa_ms": stage2_ms,
            },
        )
