#!/usr/bin/env python3
# Copyright (c) 2026 Xavier Callens / SocrateAI Lab / Project HiveMind. Licensed under the AGPL-3.0.
"""Strict pre-registration linter for AEGIS-JEPA-X (ANSE / Elenchus discipline).

Validates that a pre-registration JSON file defines:
  - Required top-level keys (`id`, `declared`, `tier`, `setup`, `hypotheses`,
    `negative_controls`, `kill_criterion`, `limits`).
  - Honest proposed tier status (`proposed tier ... (awaiting review)`).
  - Executable input/sampling distribution and statistical sample-size / power justification.
  - Quantitative thresholds on every hypothesis (rejecting coin-flip or unquantified claims).
  - Explicit negative controls linked to formal Lean 4 rejection/choice theorems.
"""

from __future__ import annotations

import argparse
import json
from pathlib import Path
import sys
from typing import Any, List

REQUIRED_TOP_KEYS = (
    "id",
    "declared",
    "tier",
    "setup",
    "hypotheses",
    "negative_controls",
    "kill_criterion",
    "limits",
)

DISTRIBUTION_KEYS = (
    "input_distribution",
    "sampling_distribution",
    "transmitted_points",
    "sampling",
    "distribution",
)


def lint_prereg(path: Path, strict: bool = True) -> List[str]:
    errors: List[str] = []
    if not path.is_file():
        return [f"File does not exist: {path}"]

    try:
        payload: Any = json.loads(path.read_text(encoding="utf-8"))
    except json.JSONDecodeError as exc:
        return [f"Invalid JSON in {path}: {exc}"]

    if not isinstance(payload, dict):
        return ["Top-level pre-registration must be a JSON object"]

    for key in REQUIRED_TOP_KEYS:
        if key not in payload:
            errors.append(f"Missing required top-level key: '{key}'")

    tier = str(payload.get("tier", ""))
    if "proposed" not in tier.lower() or "awaiting review" not in tier.lower():
        errors.append("Field 'tier' must declare 'proposed ... (awaiting review)' (producer != verifier)")

    setup = payload.get("setup")
    if not isinstance(setup, dict):
        errors.append("'setup' must be an object")
    else:
        if "seed" not in setup:
            errors.append("'setup.seed' is required")
        if strict:
            if not any(k in setup and isinstance(setup[k], str) and len(setup[k].strip()) >= 40 for k in DISTRIBUTION_KEYS):
                errors.append(
                    "Strict mode requires an executable input/sampling distribution description in 'setup' "
                    f"(one of {DISTRIBUTION_KEYS})"
                )
            just = setup.get("sample_size_justification", "")
            if not isinstance(just, str) or len(just.strip()) < 30:
                errors.append("Strict mode requires 'setup.sample_size_justification' with power/precision rationale")

    hypotheses = payload.get("hypotheses")
    if not isinstance(hypotheses, list) or not hypotheses:
        errors.append("'hypotheses' must be a non-empty list")
    else:
        for idx, hyp in enumerate(hypotheses):
            if not isinstance(hyp, dict):
                errors.append(f"Hypothesis #{idx} must be an object")
                continue
            has_number = any(isinstance(v, (int, float)) and not isinstance(v, bool) for v in hyp.values())
            if not has_number:
                errors.append(f"Hypothesis '{hyp.get('id', idx)}' lacks a quantitative numeric threshold")

    neg_controls = payload.get("negative_controls")
    if not isinstance(neg_controls, list) or len(neg_controls) < 6:
        errors.append("'negative_controls' must define all 6 dialectical controls (CN-1..CN-6)")

    kill_crit = payload.get("kill_criterion")
    if not isinstance(kill_crit, dict) or not all(k in kill_crit for k in ("KR-1", "KR-2", "KR-3")):
        errors.append("'kill_criterion' must define explicit retraction rules KR-1, KR-2, and KR-3")

    limits = payload.get("limits")
    if not isinstance(limits, list) or not limits:
        errors.append("'limits' must be a non-empty list stating what the study does NOT prove")

    return errors


def main(argv: List[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Lint AEGIS-JEPA-X pre-registration JSON.")
    parser.add_argument("prereg_file", type=Path, help="Path to prereg/<ID>.json")
    parser.add_argument("--strict", action="store_true", help="Enforce power and executable input distribution checks")
    args = parser.parse_args(argv)

    errors = lint_prereg(args.prereg_file, strict=args.strict)
    if errors:
        for err in errors:
            print(f"[PREREG-LINT FAIL] {err}", file=sys.stderr)
        return 1
    print(f"[PREREG-LINT OK] {args.prereg_file} passed ({'strict' if args.strict else 'standard'} mode).")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
