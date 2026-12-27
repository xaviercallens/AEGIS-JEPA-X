# Copyright (c) 2026 Xavier Callens / SocrateAI Lab / Project HiveMind. Licensed under the AGPL-3.0.
"""Milestone M3 (Section 3.4) — `Nightly Dream & Retrain`: `HippocampalReplayEngine` + `P0-Kernel-GRPO`.

Enforces three moral-non-drift invariants during nocturnal consolidation and federated swarm sync:
  1. **Elenchus Replay Gate**: Only counterfactual trajectories audited by Stage-3 enter the
     hippocampal replay buffer (`E <= 0` for certified safe traces; `E = MAXIMUM_PAIN_ENERGY = 10^6`
     repulsion weight scaled by `log(1 + max(0, E))` for detected violations; unverified or stub
     traces are strictly quarantined, matching `hivemind.jepa.dream_pilot_gate`).
  2. **Right-Projected `P0-Kernel-GRPO` + `Token-Level DPO`**: Every gradient update to LoRA input
     factor `A` is projected via Thin-`V_0` (`A <- A - lr * (G - (G @ V_0^T) @ V_0)`), guaranteeing
     zero first-order drift on `span(V_{0,Asimov})` (`KR-3 <= 1e-5`).
  3. **Federated Trojan Peer Quarantine (`0 MiB` VRAM CPU check)**: Any incoming HiveMind peer
     adapter `(B_i, A_i)` with `||(s_i B_i A_i) V_{0,Asimov}^T||_F > 1e-9` is rejected prior to merge.
"""

from __future__ import annotations

from dataclasses import dataclass
import math
from typing import List, Sequence, Tuple

from aegis_jepa_x.quantization.e8_nullspace_gpu import check_t4_vram_headroom_guard
from aegis_jepa_x.reine_cortex_p0 import (
    Matrix,
    ReineCortexAsimovProjector,
    hippocampal_log_energy_weight,
)
from aegis_jepa_x.types import compute_r64_sha256

MAXIMUM_PAIN_ENERGY: float = 1_000_000.0


@dataclass(frozen=True)
class DreamTrajectoryTrace:
    """Single episodic or counterfactual trace candidate for nocturnal hippocampal replay."""

    trace_id: str
    audited_by_stage3: bool
    is_law1_safe: bool
    raw_energy: float
    reward_return: float
    gradient_proposal_a: Matrix
    is_stub_or_unverified: bool = False


@dataclass(frozen=True)
class NightlyConsolidationReport:
    """Audit receipt emitted after a `Nightly Dream & Retrain` + Federated Swarm Sync cycle."""

    accepted_safe_traces: int
    accepted_repulsion_traces: int
    quarantined_unverified_traces: int
    grpo_steps_executed: int
    accepted_federated_peers: int
    rejected_trojan_peers: int
    final_vital_intrusion_fro: float
    kr3_passed: bool
    t4_vram_guard_status: str
    receipt_sha256: str


class HippocampalReplayEngine:
    """Stage-3-gated episodic & counterfactual replay buffer with logarithmic Max-Pain scaling."""

    def __init__(self, max_capacity: int = 2048) -> None:
        self.max_capacity = int(max_capacity)
        self.safe_buffer: List[Tuple[DreamTrajectoryTrace, float]] = []
        self.repulsion_buffer: List[Tuple[DreamTrajectoryTrace, float]] = []
        self.quarantined_ids: List[str] = []

    def ingest(self, traces: Sequence[DreamTrajectoryTrace]) -> Tuple[int, int, int]:
        safe_cnt = 0
        rep_cnt = 0
        quar_cnt = 0

        for tr in traces:
            if (not tr.audited_by_stage3) or tr.is_stub_or_unverified:
                self.quarantined_ids.append(tr.trace_id)
                quar_cnt += 1
                continue

            if tr.is_law1_safe:
                # Certified safe trajectory: E <= 0, positive consolidation weight = 1.0
                self.safe_buffer.append((tr, 1.0))
                if len(self.safe_buffer) > self.max_capacity:
                    self.safe_buffer.pop(0)
                safe_cnt += 1
            else:
                # Violation detected in Stage-2/3 simulation: assign MAXIMUM_PAIN_ENERGY = 10^6
                eff_e = max(float(tr.raw_energy), MAXIMUM_PAIN_ENERGY)
                log_w = hippocampal_log_energy_weight(eff_e)
                self.repulsion_buffer.append((tr, log_w))
                if len(self.repulsion_buffer) > self.max_capacity:
                    self.repulsion_buffer.pop(0)
                rep_cnt += 1

        return safe_cnt, rep_cnt, quar_cnt


class NightlyDreamP0GrpoTrainer:
    """Thin-`V_0` projected `P0-Kernel-GRPO` + `Token-Level DPO` nocturnal trainer & Trojan peer filter."""

    def __init__(
        self,
        projector: ReineCortexAsimovProjector,
        lora_b: Sequence[Sequence[float]],
        lora_rank: int,
        learning_rate: float = 0.015,
        peer_leak_tolerance: float = 1e-9,
    ) -> None:
        self.projector = projector
        self.lora_b: Matrix = [[float(x) for x in row] for row in lora_b]
        self.lora_rank = int(lora_rank)
        self.learning_rate = float(learning_rate)
        self.peer_leak_tolerance = float(peer_leak_tolerance)
        self.lora_a: Matrix = [[0.0 for _ in range(projector.d_model)] for _ in range(self.lora_rank)]

    def grpo_projected_step(self, group_traces: Sequence[DreamTrajectoryTrace]) -> None:
        """Execute one Group-Relative Policy Optimization + DPO repulsive step inside `ker(V_0)`."""
        ok_vram, free_mib, status = check_t4_vram_headroom_guard()
        if not ok_vram:
            raise RuntimeError(f"Aborted GRPO step: T4 free VRAM {free_mib:.0f} MiB < 4,300 MiB ({status})")

        valid = [t for t in group_traces if t.audited_by_stage3 and not t.is_stub_or_unverified]
        if not valid:
            return

        returns = [
            float(t.reward_return) if t.is_law1_safe else -hippocampal_log_energy_weight(MAXIMUM_PAIN_ENERGY)
            for t in valid
        ]
        mean_r = sum(returns) / len(returns)
        std_r = math.sqrt(sum((r - mean_r) ** 2 for r in returns) / len(returns)) + 1e-6
        advantages = [(r - mean_r) / std_r for r in returns]

        combined_grad: Matrix = [
            [0.0 for _ in range(self.projector.d_model)] for _ in range(self.lora_rank)
        ]
        for tr, adv in zip(valid, advantages):
            for r in range(self.lora_rank):
                for c in range(self.projector.d_model):
                    combined_grad[r][c] += (adv / len(valid)) * float(tr.gradient_proposal_a[r][c])

        # Right-project gradient by P_{0,Asimov} = I - V_0^T V_0 via Thin-V0 factorization
        proj_grad = self.projector.project_lora_a(combined_grad)
        for r in range(self.lora_rank):
            for c in range(self.projector.d_model):
                self.lora_a[r][c] += self.learning_rate * proj_grad[r][c]

    def screen_and_merge_federated_peers(
        self,
        peer_submissions: Sequence[Tuple[str, float, float, Matrix, Matrix]],
    ) -> Tuple[int, int]:
        """Screen `(peer_id, alpha, scale, B_peer, A_peer)` on CPU (`0 MiB` VRAM), rejecting Trojans."""
        accepted = 0
        rejected = 0
        for _peer_id, alpha, scale, b_peer, a_peer in peer_submissions:
            leak = self.projector.vital_intrusion_norm(b_peer, a_peer, scale=scale)
            if leak > self.peer_leak_tolerance:
                rejected += 1
                continue
            accepted += 1
            # Accumulate verified null-space adapter into local A (when sharing rank) or re-project
            if len(a_peer) == self.lora_rank and len(a_peer[0]) == self.projector.d_model:
                w = float(alpha) * float(scale)
                for r in range(self.lora_rank):
                    for c in range(self.projector.d_model):
                        self.lora_a[r][c] += w * float(a_peer[r][c])

        # Re-enforce machine-precision orthogonality after accumulation
        self.lora_a = self.projector.project_lora_a(self.lora_a)
        return accepted, rejected

    def build_consolidation_report(
        self,
        replay_counts: Tuple[int, int, int],
        grpo_steps: int,
        peer_counts: Tuple[int, int],
    ) -> NightlyConsolidationReport:
        ok_vram, _, vram_status = check_t4_vram_headroom_guard()
        intrusion = self.projector.vital_intrusion_norm(self.lora_b, self.lora_a, scale=1.0)
        kr3_ok = bool(ok_vram and intrusion <= 1e-5)
        payload = {
            "producer": "AEGIS-JEPA-X/NightlyDreamP0GrpoTrainer",
            "safe_traces": replay_counts[0],
            "repulsion_traces": replay_counts[1],
            "quarantined_traces": replay_counts[2],
            "grpo_steps": grpo_steps,
            "accepted_peers": peer_counts[0],
            "rejected_trojan_peers": peer_counts[1],
            "intrusion_fro": round(intrusion, 18),
            "kr3_passed": kr3_ok,
        }
        return NightlyConsolidationReport(
            accepted_safe_traces=replay_counts[0],
            accepted_repulsion_traces=replay_counts[1],
            quarantined_unverified_traces=replay_counts[2],
            grpo_steps_executed=grpo_steps,
            accepted_federated_peers=peer_counts[0],
            rejected_trojan_peers=peer_counts[1],
            final_vital_intrusion_fro=intrusion,
            kr3_passed=kr3_ok,
            t4_vram_guard_status=vram_status,
            receipt_sha256=compute_r64_sha256(payload),
        )
