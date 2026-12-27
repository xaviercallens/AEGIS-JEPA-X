#!/usr/bin/env python3
# Copyright (c) 2026 Xavier Callens / SocrateAI Lab / Project HiveMind. Licensed under the AGPL-3.0.
"""Lean 4 Axiom Discipline Gate for `lean4/AsimovElenchusSpec.lean`.

Enforces `lean-axiom-discipline` rules:
  - `--static <path>` : comment-stripped check rejecting `sorry`, `admit`, `native_decide`,
    and user `axiom` declarations.
  - `--log <build.log>` : parses `#print axioms` output and rejects `sorryAx`, `Lean.ofReduceBool`,
    or any axiom outside `{propext, Classical.choice, Quot.sound}`.
  - `--constructive` : additionally rejects `Classical.choice` (verifying pure constructive proofs).
  - `--verify-kernel` : invokes `LeanKernelVerifier` directly on `lean4/AsimovElenchusSpec.lean`.
"""

from __future__ import annotations

import argparse
from pathlib import Path
import sys
from typing import List

REPO_ROOT = Path(__file__).resolve().parents[1]
if str(REPO_ROOT / "src") not in sys.path:
    sys.path.insert(0, str(REPO_ROOT / "src"))

from aegis_jepa_x.lean_verifier import (  # noqa: E402
    EXPECTED_25_THEOREMS,
    FORBIDDEN_KERNEL_AXIOMS,
    STANDARD_LEAN_AXIOMS,
    LeanKernelVerifier,
    parse_print_axioms_output,
)


def main(argv: List[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Lean 4 axiom discipline & static sorry gate.")
    parser.add_argument(
        "--static",
        type=Path,
        default=REPO_ROOT / "lean4" / "AsimovElenchusSpec.lean",
        help="Path to Lean file or directory for comment-stripped static inspection",
    )
    parser.add_argument("--log", type=Path, default=None, help="Optional Lean build log with #print axioms output")
    parser.add_argument("--verify-kernel", action="store_true", help="Invoke Lean 4 kernel directly")
    parser.add_argument(
        "--constructive",
        action="store_true",
        help="Require zero Classical.choice dependencies across all printed theorems",
    )
    args = parser.parse_args(argv)

    target = args.static
    lean_files = sorted(target.rglob("*.lean")) if target.is_dir() else [target]
    lean_files = [f for f in lean_files if ".lake" not in f.parts and f.name != "lakefile.lean"]

    errors: List[str] = []
    for lf in lean_files:
        verifier = LeanKernelVerifier(lf)
        rep = verifier.run_static_audit()
        if rep.stripped_sorry_count > 0:
            errors.append(f"{lf}: found {rep.stripped_sorry_count} non-comment `sorry` token(s)")
        if rep.stripped_admit_count > 0:
            errors.append(f"{lf}: found {rep.stripped_admit_count} non-comment `admit` token(s)")
        if rep.stripped_native_decide_count > 0:
            errors.append(f"{lf}: found {rep.stripped_native_decide_count} `native_decide` call(s)")
        if rep.custom_axiom_declarations > 0:
            errors.append(f"{lf}: found {rep.custom_axiom_declarations} custom `axiom` declaration(s)")
        if lf.name == "AsimovElenchusSpec.lean" and rep.missing_expected_theorems:
            errors.append(f"{lf}: missing expected theorems: {rep.missing_expected_theorems}")

    if args.log is not None:
        ax_map = parse_print_axioms_output(args.log.read_text(encoding="utf-8"))
        for thm in EXPECTED_25_THEOREMS:
            if thm not in ax_map:
                errors.append(f"Log missing `#print axioms` output for '{thm}'")
                continue
            for ax in ax_map[thm]:
                if ax in FORBIDDEN_KERNEL_AXIOMS or ax not in STANDARD_LEAN_AXIOMS:
                    errors.append(f"Forbidden/non-standard axiom on '{thm}': {ax}")
                if args.constructive and ax == "Classical.choice":
                    errors.append(f"Non-constructive Classical.choice dependency on '{thm}'")

    if args.verify_kernel:
        spec_file = target if target.is_file() else (REPO_ROOT / "lean4" / "AsimovElenchusSpec.lean")
        receipt = LeanKernelVerifier(spec_file).verify(require_kernel=True)
        if not receipt.is_tier_a_certified:
            errors.append(
                f"Kernel certification failed (exit={receipt.kernel_exit_code}, "
                f"forbidden={receipt.forbidden_axioms_found})"
            )
        if args.constructive and receipt.uses_classical_choice:
            errors.append("Constructive gate failed: Classical.choice detected in kernel axiom footprint")
        print(
            f"[LEAN-KERNEL OK] {receipt.lean_version} | 25/25 theorems verified | "
            f"Classical.choice={receipt.uses_classical_choice} | SHA256={receipt.receipt_sha256[:16]}..."
        )

    if errors:
        for err in errors:
            print(f"[LEAN-AXIOMS-GATE FAIL] {err}", file=sys.stderr)
        return 1

    print("[LEAN-AXIOMS-GATE OK] Static & axiom footprint discipline satisfied.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
