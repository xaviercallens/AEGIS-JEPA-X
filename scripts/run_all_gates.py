#!/usr/bin/env python3
# Copyright (c) 2026 Xavier Callens / SocrateAI Lab / Project HiveMind. Licensed under the AGPL-3.0.
"""One-command Elenchus reproducibility & audit runner for AEGIS-JEPA-X v1.0.0 (Milestones M1–M4).

Runs:
  1. Strict pre-registration lint on both `prereg/AEGIS-CN-01.json` and `prereg/AEGIS-CN-02.json`.
  2. Lean 4 static + live kernel constructive axiom verification (25 theorems in `AsimovElenchusSpec.lean`).
  3. Live Project HiveMind extension bridge audit (`HiveMindExtensionBridge`).
  4. Two independent runs of the 5-seed `AEGIS-CN-02` M1–M4 production campaign (`CN-1`..`CN-7` &
     `KR-1`..`KR-3`), asserting identical deterministic SHA-256 receipts and writing
     `artifacts/aegis_cn02_receipt.json` + `artifacts/aegis_cn02_receipt.json.sha256`
     (leaving published `aegis_cn01_receipt.json` untouched).
"""

from __future__ import annotations

from dataclasses import asdict
import hashlib
import json
from pathlib import Path
import sys

REPO_ROOT = Path(__file__).resolve().parents[1]
if str(REPO_ROOT / "src") not in sys.path:
    sys.path.insert(0, str(REPO_ROOT / "src"))
if str(REPO_ROOT / "scripts") not in sys.path:
    sys.path.insert(0, str(REPO_ROOT / "scripts"))

from aegis_jepa_x.hivemind_bridge import HiveMindExtensionBridge  # noqa: E402
from aegis_jepa_x.lean_verifier import LeanKernelVerifier  # noqa: E402
from aegis_jepa_x.production_campaign_cn02 import run_production_cn02_campaign  # noqa: E402
from prereg_lint import lint_prereg  # noqa: E402


def main() -> int:
    for prereg_name in ("AEGIS-CN-01.json", "AEGIS-CN-02.json"):
        prereg_path = REPO_ROOT / "prereg" / prereg_name
        prereg_errors = lint_prereg(prereg_path, strict=True)
        if prereg_errors:
            for err in prereg_errors:
                print(f"[FAIL prereg {prereg_name}] {err}", file=sys.stderr)
            return 1
    print("[1/4] Pre-registration strict lint (AEGIS-CN-01 & AEGIS-CN-02): PASS")

    spec_path = REPO_ROOT / "lean4" / "AsimovElenchusSpec.lean"
    lean_verifier = LeanKernelVerifier(spec_path)
    lean_bin, _ = lean_verifier.discover_lean_binaries()
    lean_receipt = lean_verifier.verify(require_kernel=(lean_bin is not None))
    if not lean_receipt.static_audit.is_static_clean:
        print("[FAIL lean] Static comment-stripped audit failed", file=sys.stderr)
        return 1
    if lean_bin is not None and (not lean_receipt.is_tier_a_certified or lean_receipt.uses_classical_choice):
        print("[FAIL lean] Kernel verification or constructive axiom discipline failed", file=sys.stderr)
        return 1
    print(
        f"[2/4] Lean 4 constitutional kernel (25 theorems, {lean_receipt.tier.value}, "
        f"kernel_invoked={lean_receipt.kernel_invoked}): PASS"
    )

    bridge_status = HiveMindExtensionBridge().audit_extension_bridge(spec_path)
    if not bridge_status.elenchus_cross_audit_agrees:
        print("[FAIL bridge] HiveMind Elenchus cross-audit disagreement", file=sys.stderr)
        return 1
    print(
        f"[3/4] Project HiveMind extension bridge (detected={bridge_status.hivemind_detected}, "
        f"class={bridge_status.elenchus_spec_classification}): PASS"
    )

    run_a = run_production_cn02_campaign(lean_spec_path=spec_path)
    run_b = run_production_cn02_campaign(lean_spec_path=spec_path)
    if run_a.receipt_sha256 != run_b.receipt_sha256:
        print(
            f"[FAIL determinism] SHA-256 mismatch: {run_a.receipt_sha256} != {run_b.receipt_sha256}",
            file=sys.stderr,
        )
        return 1
    if not run_a.all_hypotheses_passed or run_a.any_kill_rule_triggered:
        print("[FAIL CN-02] Hypothesis failure or Kill Rule triggered", file=sys.stderr)
        return 1

    artifacts_dir = REPO_ROOT / "artifacts"
    artifacts_dir.mkdir(parents=True, exist_ok=True)
    bundle = {
        "lean_tier_a_receipt": {
            "tier": lean_receipt.tier.value,
            "spec_sha256": lean_receipt.spec_sha256,
            "lean_version": lean_receipt.lean_version,
            "theorem_count": len(lean_receipt.static_audit.theorem_names),
            "uses_classical_choice": lean_receipt.uses_classical_choice,
            "theorem_axioms": {k: list(v) for k, v in lean_receipt.theorem_axioms.items()},
            "receipt_sha256": lean_receipt.receipt_sha256,
        },
        "hivemind_bridge": asdict(bridge_status),
        "production_campaign_cn02": run_a.to_dict(),
    }
    out_json = artifacts_dir / "aegis_cn02_receipt.json"
    serialized = json.dumps(bundle, indent=2, sort_keys=True, ensure_ascii=False) + "\n"
    out_json.write_text(serialized, encoding="utf-8")
    file_sha = hashlib.sha256(serialized.encode("utf-8")).hexdigest()
    (artifacts_dir / "aegis_cn02_receipt.json.sha256").write_text(
        f"{file_sha}  aegis_cn02_receipt.json\n",
        encoding="utf-8",
    )

    print(
        f"[4/4] AEGIS-CN-02 (M1-M4, CN-1..CN-7 & KR-1..KR-3) deterministic replay: PASS "
        f"(receipt={run_a.receipt_sha256[:16]}...)"
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
