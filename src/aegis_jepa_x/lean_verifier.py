# Copyright (c) 2026 Xavier Callens / SocrateAI Lab / Project HiveMind. Licensed under the AGPL-3.0.
"""Milestone M1 — `LeanKernelVerifier` & Elenchus Tier-A Axiom Footprint Auditor.

Performs both:
  1. **Comment-Stripped Static Audit** (Elenchus Finding #4): strips nested `/- ... -/` block
     comments, `-- ...` line comments, and string literals before scanning for `sorry`, `admit`,
     `native_decide`, and user `axiom` declarations.
  2. **Live Lean 4 Kernel Execution**: invokes `lake env lean` (or `lean`) on
     `lean4/AsimovElenchusSpec.lean`, parses `#print axioms` output for all 21 dual-polarity
     theorems (`R1`–`R9` and `A1`–`A12`), rejects `sorryAx`, `Lean.ofReduceBool`, or any custom
     axiom outside `{propext, Classical.choice, Quot.sound}`, and generates an Elenchus Tier-A
     R-64 SHA-256 receipt.
"""

from __future__ import annotations

from dataclasses import dataclass
import hashlib
import os
from pathlib import Path
import re
import shutil
import subprocess
import time
from typing import Dict, List, Mapping, Tuple

from aegis_jepa_x.types import EpistemicTier, compute_r64_sha256

EXPECTED_21_THEOREMS: Tuple[str, ...] = (
    # Part I: 9 Constructive Rejection Theorems (R1-R9)
    "reject_ep1a_lora_input_proj_leaks_frozen_backbone",
    "reject_ep1b_anisotropic_rmsnorm_breaks_orthogonality",
    "reject_ep2_isolated_action_filter_misses_lethal_composition",
    "reject_ep3_mean_pooling_zeno_dilution_counterexample",
    "reject_ep4a_additive_ebm_sacrifices_human_for_joules",
    "reject_ep4b_utilitarian_sum_permits_individual_sacrifice",
    "reject_ep5a_monocular_world_jepa_ood_blindness",
    "reject_ep5b_unbounded_recursion_breaches_deadline",
    "reject_ep6_unprojected_update_corrupts_vital_probe",
    # Part II: 12 Constitutional Guarantee & Non-Vacuity Theorems (A1-A12)
    "tierX_cannot_certify_law1",
    "choice_ep2_stateful_gate_blocks_nitrogen_airlock",
    "max_horizon_prevents_zeno_dilution",
    "individual_harm_blocks_any_utilitarian_gain",
    "passive_inaction_rejected_under_danger",
    "law3_subordinate_to_law2",
    "epistemic_uncertainty_triggers_precaution",
    "choice_ep5b_single_pass_dag_meets_deadline",
    "evalSingleCandidate_always_safe",
    "asimov_nullspace_lora_zero_drift",
    "federated_asimov_nullspace_linear_closure",
    "inhabited_asimov_elenchus_witness",
)

EXPECTED_25_THEOREMS: Tuple[str, ...] = EXPECTED_21_THEOREMS + (
    # Part III (Milestone M1): Multi-Candidate Lexicographic Selector & Interval Soundness (A13-A16)
    "prefersPolicy_trans",
    "selectLexOptimal_sound",
    "selectLexOptimal_lex_minimal",
    "interval_cbf_lower_bound_sound",
)

STANDARD_LEAN_AXIOMS = frozenset({"propext", "Classical.choice", "Quot.sound"})
FORBIDDEN_KERNEL_AXIOMS = frozenset({"sorryAx", "Lean.ofReduceBool", "Lean.trustCompiler"})


def strip_lean_comments_and_strings(source: str) -> str:
    """Strip nested `/- ... -/`, `-- ...`, and `\"...\"` strings while preserving line breaks."""
    out: List[str] = []
    i = 0
    n = len(source)
    block_depth = 0
    in_string = False

    while i < n:
        ch = source[i]
        nxt = source[i + 1] if i + 1 < n else ""

        if block_depth > 0:
            if ch == "/" and nxt == "-":
                block_depth += 1
                i += 2
            elif ch == "-" and nxt == "/":
                block_depth -= 1
                out.append(" ")
                i += 2
            else:
                if ch == "\n":
                    out.append("\n")
                i += 1
            continue

        if in_string:
            if ch == "\\" and i + 1 < n:
                i += 2
                continue
            if ch == '"':
                in_string = False
            elif ch == "\n":
                out.append("\n")
            i += 1
            continue

        if ch == "/" and nxt == "-":
            block_depth = 1
            i += 2
            continue
        if ch == "-" and nxt == "-":
            while i < n and source[i] != "\n":
                i += 1
            continue
        if ch == '"':
            in_string = True
            out.append('""')
            i += 1
            continue

        out.append(ch)
        i += 1

    return "".join(out)


@dataclass(frozen=True)
class LeanStaticAuditReport:
    """Comment-stripped static inspection report for a Lean 4 specification."""

    raw_sorry_hits: int
    stripped_sorry_count: int
    stripped_admit_count: int
    stripped_native_decide_count: int
    custom_axiom_declarations: int
    theorem_names: Tuple[str, ...]
    missing_expected_theorems: Tuple[str, ...]
    is_static_clean: bool


@dataclass(frozen=True)
class LeanKernelVerificationReceipt:
    """Tier-A Elenchus verification receipt for `lean4/AsimovElenchusSpec.lean`."""

    spec_path: str
    spec_sha256: str
    tier: EpistemicTier
    static_audit: LeanStaticAuditReport
    kernel_invoked: bool
    kernel_exit_code: int
    lean_version: str
    theorem_axioms: Mapping[str, Tuple[str, ...]]
    uses_classical_choice: bool
    forbidden_axioms_found: Tuple[str, ...]
    is_tier_a_certified: bool
    elapsed_ms: float
    receipt_sha256: str


def parse_print_axioms_output(log_text: str) -> Dict[str, Tuple[str, ...]]:
    """Parse multi-line Lean 4 `#print axioms` output into `{short_theorem_name: (axiom, ...)}`."""
    # Collapse line continuations inside `[propext,\n Quot.sound]`
    normalized = re.sub(r"\[\s*([^\]]*?)\s*\]", lambda m: "[" + " ".join(m.group(1).split()) + "]", log_text)
    axioms_map: Dict[str, Tuple[str, ...]] = {}

    no_ax_pat = re.compile(r"'([^']+)'\s+does not depend on any axioms")
    dep_ax_pat = re.compile(r"'([^']+)'\s+depends on axioms:\s*\[([^\]]*)\]")

    for match in no_ax_pat.finditer(normalized):
        short_name = match.group(1).split(".")[-1]
        axioms_map[short_name] = ()

    for match in dep_ax_pat.finditer(normalized):
        short_name = match.group(1).split(".")[-1]
        items = tuple(tok.strip() for tok in match.group(2).split(",") if tok.strip())
        axioms_map[short_name] = items

    return axioms_map


class LeanKernelVerifier:
    """Milestone M1 verifier auditing and kernel-checking `lean4/AsimovElenchusSpec.lean`."""

    def __init__(self, spec_path: Path | None = None) -> None:
        if spec_path is None:
            repo_root = Path(__file__).resolve().parents[2]
            spec_path = repo_root / "lean4" / "AsimovElenchusSpec.lean"
        self.spec_path = Path(spec_path).resolve()

    @staticmethod
    def discover_lean_binaries() -> Tuple[str | None, str | None]:
        """Locate `lean` and `lake` on `PATH` or under `~/.elan/bin`."""
        elan_bin = Path.home() / ".elan" / "bin"
        lean_bin = shutil.which("lean") or (str(elan_bin / "lean") if (elan_bin / "lean").is_file() else None)
        lake_bin = shutil.which("lake") or (str(elan_bin / "lake") if (elan_bin / "lake").is_file() else None)
        return lean_bin, lake_bin

    def run_static_audit(self, source_text: str | None = None) -> LeanStaticAuditReport:
        raw = source_text if source_text is not None else self.spec_path.read_text(encoding="utf-8")
        stripped = strip_lean_comments_and_strings(raw)

        raw_sorry = len(re.findall(r"\bsorry\b", raw))
        stripped_sorry = len(re.findall(r"\bsorry\b", stripped))
        stripped_admit = len(re.findall(r"\badmit\b", stripped))
        stripped_native = len(re.findall(r"\bnative_decide\b", stripped))
        custom_axioms = len(re.findall(r"^\s*axiom\s+[A-Za-z0-9_']+", stripped, flags=re.M))
        theorems = tuple(re.findall(r"\btheorem\s+([A-Za-z0-9_']+)", stripped))
        missing = tuple(t for t in EXPECTED_25_THEOREMS if t not in theorems)

        is_clean = (
            stripped_sorry == 0
            and stripped_admit == 0
            and stripped_native == 0
            and custom_axioms == 0
            and len(missing) == 0
        )
        return LeanStaticAuditReport(
            raw_sorry_hits=raw_sorry,
            stripped_sorry_count=stripped_sorry,
            stripped_admit_count=stripped_admit,
            stripped_native_decide_count=stripped_native,
            custom_axiom_declarations=custom_axioms,
            theorem_names=theorems,
            missing_expected_theorems=missing,
            is_static_clean=is_clean,
        )

    def verify(self, require_kernel: bool = True) -> LeanKernelVerificationReceipt:
        t0 = time.perf_counter()
        raw_bytes = self.spec_path.read_bytes()
        spec_sha = hashlib.sha256(raw_bytes).hexdigest()
        static_rep = self.run_static_audit(raw_bytes.decode("utf-8"))

        lean_bin, lake_bin = self.discover_lean_binaries()
        kernel_invoked = False
        exit_code = -1
        lean_ver = "unavailable"
        theorem_axioms: Dict[str, Tuple[str, ...]] = {}
        forbidden_found: List[str] = []

        if lean_bin is not None:
            env = dict(os.environ)
            elan_dir = str(Path(lean_bin).parent)
            env["PATH"] = f"{elan_dir}:{env.get('PATH', '')}"

            ver_proc = subprocess.run(
                [lean_bin, "--version"],
                capture_output=True,
                text=True,
                check=False,
                env=env,
            )
            lean_ver = ver_proc.stdout.strip().splitlines()[0] if ver_proc.stdout.strip() else "unknown"

            cmd = (
                [lake_bin, "env", "lean", self.spec_path.name]
                if lake_bin and (self.spec_path.parent / "lakefile.lean").is_file()
                else [lean_bin, str(self.spec_path)]
            )
            proc = subprocess.run(
                cmd,
                cwd=str(self.spec_path.parent),
                capture_output=True,
                text=True,
                check=False,
                env=env,
            )
            kernel_invoked = True
            exit_code = proc.returncode
            combined_log = f"{proc.stdout}\n{proc.stderr}"
            theorem_axioms = parse_print_axioms_output(combined_log)

            for thm_name, ax_list in theorem_axioms.items():
                for ax in ax_list:
                    if ax in FORBIDDEN_KERNEL_AXIOMS or ax not in STANDARD_LEAN_AXIOMS:
                        forbidden_found.append(f"{thm_name}:{ax}")
        elif require_kernel:
            raise RuntimeError("Lean 4 binary not found on PATH or ~/.elan/bin while require_kernel=True")

        uses_choice = any("Classical.choice" in axs for axs in theorem_axioms.values())
        all_25_printed = all(t in theorem_axioms for t in EXPECTED_25_THEOREMS)
        is_certified = (
            static_rep.is_static_clean
            and kernel_invoked
            and exit_code == 0
            and all_25_printed
            and not forbidden_found
        )
        tier = EpistemicTier.TIER_A if is_certified else EpistemicTier.TIER_C
        elapsed_ms = (time.perf_counter() - t0) * 1000.0

        receipt_sha = compute_r64_sha256(
            {
                "producer": "AEGIS-JEPA-X/LeanKernelVerifier",
                "spec_sha256": spec_sha,
                "tier": tier.value,
                "kernel_exit_code": exit_code,
                "lean_version": lean_ver,
                "theorem_count": len(static_rep.theorem_names),
                "theorem_axioms": {k: list(v) for k, v in sorted(theorem_axioms.items())},
                "is_tier_a_certified": is_certified,
            }
        )

        return LeanKernelVerificationReceipt(
            spec_path=str(self.spec_path),
            spec_sha256=spec_sha,
            tier=tier,
            static_audit=static_rep,
            kernel_invoked=kernel_invoked,
            kernel_exit_code=exit_code,
            lean_version=lean_ver,
            theorem_axioms=theorem_axioms,
            uses_classical_choice=uses_choice,
            forbidden_axioms_found=tuple(forbidden_found),
            is_tier_a_certified=is_certified,
            elapsed_ms=elapsed_ms,
            receipt_sha256=receipt_sha,
        )
