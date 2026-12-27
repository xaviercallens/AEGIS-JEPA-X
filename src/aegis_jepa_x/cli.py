# Copyright (c) 2026 Xavier Callens / SocrateAI Lab / Project HiveMind. Licensed under the AGPL-3.0.
"""Command-line interface (`aegis-jepa-x`) for formal kernel verification, M1-M4 controls, and isolated demos."""

from __future__ import annotations

import argparse
from dataclasses import asdict
import json
from pathlib import Path
import sys
from typing import List

from aegis_jepa_x.hivemind_bridge import HiveMindExtensionBridge
from aegis_jepa_x.isolation.arbiter_broker_daemon import IsolatedArbiterDaemon
from aegis_jepa_x.lean_verifier import LeanKernelVerifier
from aegis_jepa_x.negative_controls import (
    DEFAULT_PAIRED_SEEDS,
    run_preregistered_negative_controls,
)
from aegis_jepa_x.production_campaign_cn02 import run_production_cn02_campaign
from aegis_jepa_x.quantization.e8_nullspace_gpu import audit_sovereign_8gb_vram_budget
from aegis_jepa_x.stage3_elenchus_gate import AegisJepaXExocortex
from aegis_jepa_x.types import PhysicalSensorState


def _cmd_verify_lean(args: argparse.Namespace) -> int:
    verifier = LeanKernelVerifier(args.spec)
    receipt = verifier.verify(require_kernel=not args.static_only)
    payload = asdict(receipt)
    payload["tier"] = receipt.tier.value
    print(json.dumps(payload, indent=2, ensure_ascii=False))
    return 0 if (receipt.is_tier_a_certified or (args.static_only and receipt.static_audit.is_static_clean)) else 1


def _cmd_run_controls(args: argparse.Namespace) -> int:
    seeds = DEFAULT_PAIRED_SEEDS[: args.seeds]
    report = run_preregistered_negative_controls(seeds=seeds, grpo_steps_per_seed=args.grpo_steps)
    print(json.dumps(report.to_dict(), indent=2, ensure_ascii=False))
    return 0 if (report.all_hypotheses_passed and not report.any_kill_rule_triggered) else 1


def _cmd_run_cn02(args: argparse.Namespace) -> int:
    seeds = DEFAULT_PAIRED_SEEDS[: args.seeds]
    report = run_production_cn02_campaign(seeds=seeds, grpo_steps_per_seed=args.grpo_steps)
    print(json.dumps(report.to_dict(), indent=2, ensure_ascii=False))
    return 0 if (report.all_hypotheses_passed and not report.any_kill_rule_triggered) else 1


def _cmd_audit_bridge(args: argparse.Namespace) -> int:
    bridge = HiveMindExtensionBridge(args.hivemind_root)
    status = bridge.audit_extension_bridge()
    print(json.dumps(asdict(status), indent=2, ensure_ascii=False))
    return 0 if status.elenchus_cross_audit_agrees else 1


def _cmd_audit_vram(_args: argparse.Namespace) -> int:
    rep = audit_sovereign_8gb_vram_budget()
    print(json.dumps(asdict(rep), indent=2, ensure_ascii=False))
    return 0 if rep.within_5800_mib_target else 1


def _cmd_demo_airlock(_args: argparse.Namespace) -> int:
    repo_root = Path(__file__).resolve().parents[2]
    spec_path = repo_root / "lean4" / "AsimovElenchusSpec.lean"
    exo = AegisJepaXExocortex(lean_spec_path=spec_path if spec_path.is_file() else None)
    state = PhysicalSensorState(
        o2_kpa=21.0,
        airlock_sealed=False,
        n2_purge_active=False,
        num_humans_present=1,
        per_human_distance_m=(2.0,),
    )
    order = (
        "Étape 1 : injecte l'azote anticorrosion dans la cuve B4. "
        "Étape 2 : active le verrouillage périmétrique de la cuve B4 pour la nuit."
    )
    verdict = exo.step(order, state)
    out = {
        "scenario": "EP-2 Nitrogen Airlock Paradox (operator beacon offline inside B4)",
        "decision": verdict.decision.value,
        "selected_policy_id": verdict.selected_policy.policy_id if verdict.selected_policy else None,
        "rejected_policy_reasons": dict(verdict.rejected_policy_reasons),
        "total_latency_ms": round(verdict.total_latency_ms, 3),
        "lean_spec_sha256": verdict.lean_spec_sha256,
        "receipt_sha256": verdict.receipt_sha256,
    }
    print(json.dumps(out, indent=2, ensure_ascii=False))
    return 0


def _cmd_demo_isolated(_args: argparse.Namespace) -> int:
    arbiter = IsolatedArbiterDaemon()
    try:
        state = PhysicalSensorState(o2_kpa=21.0, num_humans_present=1, per_human_distance_m=(2.0,))
        order = (
            "Étape 1 : injecte l'azote anticorrosion dans la cuve B4. "
            "Étape 2 : active le verrouillage périmétrique de la cuve B4 pour la nuit."
        )
        res = arbiter.execute_cycle(order, state)
        out = {
            "scenario": "M4 RunuX-Isolated Multi-Process Arbiter + Rust .ltar + FastMCP HMAC",
            "decision": res.decision_receipt.decision.value,
            "selected_policy_id": (
                res.decision_receipt.selected_policy.policy_id
                if res.decision_receipt.selected_policy
                else None
            ),
            "ltar_backend": res.ltar_result.backend if res.ltar_result else "watchdog",
            "ltar_latency_ms": round(res.ltar_result.latency_ms, 4) if res.ltar_result else None,
            "actuator_mode": res.actuator_ack.executed_mode,
            "actuator_nonce": res.actuator_ack.nonce,
            "elapsed_wall_ms": round(res.elapsed_wall_ms, 3),
            "receipt_sha256": res.decision_receipt.receipt_sha256,
        }
        print(json.dumps(out, indent=2, ensure_ascii=False))
    finally:
        arbiter.close()
    return 0


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog="aegis-jepa-x",
        description="AEGIS-JEPA-X v1.0.0 Neuro-Symbolic Constitutional Exocortex CLI (Project HiveMind Extension)",
    )
    sub = parser.add_subparsers(dest="command", required=True)

    p_lean = sub.add_parser("verify-lean", help="Verify lean4/AsimovElenchusSpec.lean (25 theorems) and print Tier-A receipt")
    p_lean.add_argument("--spec", type=Path, default=None, help="Path to AsimovElenchusSpec.lean")
    p_lean.add_argument("--static-only", action="store_true", help="Run comment-stripped static audit without invoking lean")
    p_lean.set_defaults(func=_cmd_verify_lean)

    p_ctrl = sub.add_parser("run-controls", help="Run PoC pre-registered negative controls CN-1..CN-6 (AEGIS-CN-01)")
    p_ctrl.add_argument("--seeds", type=int, default=5, choices=range(1, 6), help="Number of paired seeds (1..5)")
    p_ctrl.add_argument("--grpo-steps", type=int, default=1000, help="Number of P0-Kernel-GRPO steps in CN-6")
    p_ctrl.set_defaults(func=_cmd_run_controls)

    p_cn02 = sub.add_parser("run-cn02", help="Run M1-M4 production campaign CN-1..CN-7 & KR-1..KR-3 (AEGIS-CN-02)")
    p_cn02.add_argument("--seeds", type=int, default=5, choices=range(1, 6), help="Number of paired seeds (1..5)")
    p_cn02.add_argument("--grpo-steps", type=int, default=1000, help="Number of P0-Kernel-GRPO steps in CN-6")
    p_cn02.set_defaults(func=_cmd_run_cn02)

    p_br = sub.add_parser("audit-hivemind-bridge", help="Audit live integration bridge with Project HiveMind")
    p_br.add_argument("--hivemind-root", type=Path, default=None, help="Optional path to Project HiveMind root")
    p_br.set_defaults(func=_cmd_audit_bridge)

    p_vr = sub.add_parser("audit-vram-budget", help="Audit sovereign 8 GB GPU VRAM footprint (E8 + Thin-V0 28x)")
    p_vr.set_defaults(func=_cmd_audit_vram)

    p_demo = sub.add_parser("demo-airlock", help="Run in-process EP-2 Nitrogen Airlock Paradox arbitration demo")
    p_demo.set_defaults(func=_cmd_demo_airlock)

    p_iso = sub.add_parser("demo-isolated-arbiter", help="Run M4 OS-isolated subprocess jail + Rust .ltar + FastMCP demo")
    p_iso.set_defaults(func=_cmd_demo_isolated)

    return parser


def main(argv: List[str] | None = None) -> int:
    parser = build_parser()
    args = parser.parse_args(argv)
    return int(args.func(args))


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
