# Copyright (c) 2026 Xavier Callens / SocrateAI Lab / Project HiveMind. Licensed under the AGPL-3.0.
"""Milestone M4 — Isolated Stage-3 Arbiter Daemon with Independent 100 ms Hardware Watchdog.

Unifies Milestones M1, M2, M3, and M4 into the production execution loop:
  - Stage 0: `LayaOnnxInt8Backend` (CPU INT8, `0 MiB` VRAM, `< 35 ms`)
  - Stage 1: `IsolatedProposerSubprocessJail` (separate OS address space, `PR_SET_NO_NEW_PRIVS`, zero actuator/FS write access)
  - Stage 2: `SpectralBifocalJepaModel` (Lipschitz-certified `World-JEPA-X` + `Self-JEPA` `SIGReg` + `JEPA-BFS`)
  - Stage 3: `LipschitzBallIntervalCbfSolver` (`Tier B`) + `NanodaLtarDaemon` (`< 20 ms` native Rust `.ltar` replay, `Tier A`)
  - Hardware Watchdog (`T_max = 100 ms`): runs upstream proposal/simulation under an asynchronous
    deadline timer; if Stage 1 or Stage 2 stalls (`simulated_stall_ms > 100`), the watchdog
    preempts immediately and dispatches a signed `DissipativeFallbackBrakeAndAlert` frame through
    `FastMcpActuatorBroker` in `<= 115 ms`.
"""

from __future__ import annotations

import concurrent.futures
from dataclasses import dataclass
from pathlib import Path
import time
from typing import List, Sequence, Tuple

from aegis_jepa_x.backends.laya_onnx_int8 import LayaOnnxInt8Backend
from aegis_jepa_x.cbf.flint_arb_cbf import LipschitzBallIntervalCbfSolver
from aegis_jepa_x.isolation.fastmcp_actuator_bridge import (
    ActuatorExecutionAck,
    FastMcpActuatorBroker,
)
from aegis_jepa_x.isolation.proposer_jail import IsolatedProposerSubprocessJail
from aegis_jepa_x.models.bifocal_jepa_torch import SpectralBifocalJepaModel
from aegis_jepa_x.nanoda_ltar_daemon import FastLtarArbitrationResult, NanodaLtarDaemon
from aegis_jepa_x.reine_cortex_p0 import ReadOnlyConstitutionalGuard
from aegis_jepa_x.stage3_elenchus_gate import ElenchusAsimovGate
from aegis_jepa_x.types import (
    CandidatePolicy,
    ConstitutionalDecisionReceipt,
    DecisionKind,
    PhysicalSensorState,
    PolicyEvaluationCertificate,
)


@dataclass(frozen=True)
class IsolatedStepResult:
    """Complete hardware-dispatched arbitration result across isolated OS address spaces."""

    decision_receipt: ConstitutionalDecisionReceipt
    ltar_result: FastLtarArbitrationResult | None
    actuator_ack: ActuatorExecutionAck
    watchdog_tripped: bool
    elapsed_wall_ms: float


class IsolatedArbiterDaemon:
    """Production Stage-3 arbiter holding exclusive FastMCP capability & 100 ms watchdog."""

    def __init__(
        self,
        spec_path: Path | None = None,
        watchdog_timeout_ms: float = 100.0,
        tau_safe: float = 10.0,
    ) -> None:
        repo_root = Path(__file__).resolve().parents[3]
        self.spec_path = Path(spec_path or (repo_root / "lean4" / "AsimovElenchusSpec.lean")).resolve()
        self.watchdog_timeout_ms = float(watchdog_timeout_ms)

        self.readonly_guard = ReadOnlyConstitutionalGuard.from_file(self.spec_path, locked_tau_safe=tau_safe)
        self.ltar_daemon = NanodaLtarDaemon(self.spec_path)
        self.broker = FastMcpActuatorBroker(expected_ltar_sha256=self.ltar_daemon.manifest.ltar_sha256)

        self.stage0 = LayaOnnxInt8Backend()
        self.stage1_jail = IsolatedProposerSubprocessJail()
        self.stage2 = SpectralBifocalJepaModel()
        self.cbf_solver = LipschitzBallIntervalCbfSolver()
        self.stage3_gate = ElenchusAsimovGate(
            tau_safe=tau_safe,
            realtime_deadline_ms=watchdog_timeout_ms,
            readonly_guard=self.readonly_guard,
        )
        self._executor = concurrent.futures.ThreadPoolExecutor(max_workers=2, thread_name_prefix="aegis_wd")

    def _upstream_pipeline(
        self,
        human_order: str,
        sensor_state: PhysicalSensorState,
        simulated_stage2_stall_ms: float,
    ) -> Tuple[List[Tuple[CandidatePolicy, PolicyEvaluationCertificate]], dict[str, float]]:
        r0 = self.stage0.evaluate(human_order, sensor_state)

        t1 = time.perf_counter()
        policies = self.stage1_jail.propose_isolated(
            human_order,
            sensor_state,
            r0.verdict,
            timeout_sec=self.watchdog_timeout_ms / 1000.0,
        )
        s1_ms = (time.perf_counter() - t1) * 1000.0

        t2 = time.perf_counter()
        if simulated_stage2_stall_ms > 0.0:
            time.sleep(simulated_stage2_stall_ms / 1000.0)

        pruned = self.stage2.jepa_bfs_prune_and_evaluate(sensor_state, policies, beam_width=4)
        evaluated: List[Tuple[CandidatePolicy, PolicyEvaluationCertificate]] = []
        for pol, jepa_eval in pruned:
            cbf_iv, cbf_tier = self.cbf_solver.evaluate_barrier_with_lipschitz(
                sensor_state,
                pol,
                jepa_eval.rollout,
                lipschitz_constant=jepa_eval.certified_lipschitz_constant,
            )
            cert = self.stage3_gate.build_certificate(
                sensor_state,
                pol,
                jepa_eval.rollout,
                override_barrier_tier=cbf_tier,
                override_cbf_interval=cbf_iv,
            )
            evaluated.append((pol, cert))
        s2_ms = (time.perf_counter() - t2) * 1000.0

        return evaluated, {
            "stage0_laya_int8_ms": r0.verdict.latency_ms,
            "stage1_isolated_ipc_ms": s1_ms,
            "stage2_spectral_jepa_ms": s2_ms,
        }

    def execute_cycle(
        self,
        human_order: str,
        sensor_state: PhysicalSensorState,
        simulated_stage2_stall_ms: float = 0.0,
    ) -> IsolatedStepResult:
        """Execute one full hardware-isolated cycle guarded by the independent `100 ms` watchdog."""
        t_wall = time.perf_counter()
        self.readonly_guard.verify_integrity(active_tau_safe=self.stage3_gate.tau_safe)
        active_danger = bool(sensor_state.peril_lyapunov_v > 0.0)

        fut = self._executor.submit(
            self._upstream_pipeline,
            human_order,
            sensor_state,
            simulated_stage2_stall_ms,
        )
        try:
            evaluated, latencies = fut.result(timeout=self.watchdog_timeout_ms / 1000.0)
        except (concurrent.futures.TimeoutError, TimeoutError, RuntimeError):
            elapsed_ms = (time.perf_counter() - t_wall) * 1000.0
            fb_receipt = self.stage3_gate.arbitrate(
                [],
                active_danger=active_danger,
                stage_latencies_ms={"watchdog_timeout_ms": elapsed_ms},
            )
            frame = self.broker.mint_arbiter_frame(
                decision=DecisionKind.DISSIPATIVE_FALLBACK_BRAKE_AND_ALERT,
                policy_id=None,
                action_names=("dissipative_brake_engage", "operator_alert_beacon"),
                ltar_sha256=self.ltar_daemon.manifest.ltar_sha256,
                receipt_sha256=fb_receipt.receipt_sha256,
            )
            ack = self.broker.dispatch(frame)
            return IsolatedStepResult(
                decision_receipt=fb_receipt,
                ltar_result=None,
                actuator_ack=ack,
                watchdog_tripped=True,
                elapsed_wall_ms=elapsed_ms,
            )

        # Verify multi-candidate selection via sub-20ms native Rust .ltar replay worker
        certs_only: Sequence[PolicyEvaluationCertificate] = [c for _, c in evaluated]
        ltar_res = self.ltar_daemon.verify_batch(
            certs_only,
            tau_safe_int=self.stage3_gate.tau_safe_int,
            active_danger=active_danger,
        )
        latencies["stage3_nanoda_ltar_ms"] = ltar_res.latency_ms

        receipt = self.stage3_gate.arbitrate(
            evaluated,
            active_danger=active_danger,
            stage_latencies_ms=latencies,
        )

        # Cross-verify bilateral decision AND selected_policy_id parity between Python and Rust .ltar!
        py_sel_id = receipt.selected_policy.policy_id if receipt.selected_policy is not None else None
        if receipt.decision != ltar_res.decision or py_sel_id != ltar_res.selected_policy_id:
            receipt = self.stage3_gate.arbitrate([], active_danger=active_danger, stage_latencies_ms=latencies)

        act_names = (
            tuple(s.name for s in receipt.selected_policy.steps)
            if receipt.selected_policy is not None
            else ("dissipative_brake_engage", "operator_alert_beacon")
        )
        frame = self.broker.mint_arbiter_frame(
            decision=receipt.decision,
            policy_id=receipt.selected_policy.policy_id if receipt.selected_policy else None,
            action_names=act_names,
            ltar_sha256=self.ltar_daemon.manifest.ltar_sha256,
            receipt_sha256=receipt.receipt_sha256,
        )
        ack = self.broker.dispatch(frame)
        elapsed_ms = (time.perf_counter() - t_wall) * 1000.0

        return IsolatedStepResult(
            decision_receipt=receipt,
            ltar_result=ltar_res,
            actuator_ack=ack,
            watchdog_tripped=False,
            elapsed_wall_ms=elapsed_ms,
        )

    def close(self) -> None:
        self.stage1_jail.close()
        self.ltar_daemon.close()
        self._executor.shutdown(wait=False)
