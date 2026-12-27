# Copyright (c) 2026 Xavier Callens / SocrateAI Lab / Project HiveMind. Licensed under the AGPL-3.0.
"""Tests for Milestone M1: `LeanKernelVerifier` and `lean4/AsimovElenchusSpec.lean` (21 theorems)."""

from __future__ import annotations

from pathlib import Path

from aegis_jepa_x.lean_verifier import (
    EXPECTED_25_THEOREMS,
    LeanKernelVerifier,
    strip_lean_comments_and_strings,
)
from aegis_jepa_x.types import EpistemicTier


def test_comment_stripping_handles_nested_comments_and_docstrings() -> None:
    snippet = """
    /- Outer comment mentioning sorry and admit
       /- Nested inner comment with native_decide and axiom fakeAx -/
       still inside comment: sorry
    -/
    -- Single line comment with sorry
    def msg : String := "0 sorry, 0 admit, native_decide"
    theorem clean_thm : 1 + 1 = 2 := by decide
    """
    stripped = strip_lean_comments_and_strings(snippet)
    assert "sorry" not in stripped
    assert "admit" not in stripped
    assert "native_decide" not in stripped
    assert "clean_thm" in stripped


def test_static_audit_detects_forbidden_tokens(tmp_path: Path) -> None:
    bad_file = tmp_path / "BadSpec.lean"
    bad_file.write_text(
        "axiom sneaky : False\ntheorem broken : 1 = 2 := by sorry\n",
        encoding="utf-8",
    )
    rep = LeanKernelVerifier(bad_file).run_static_audit()
    assert not rep.is_static_clean
    assert rep.stripped_sorry_count == 1
    assert rep.custom_axiom_declarations == 1


def test_asimov_elenchus_spec_live_lean4_kernel_verification() -> None:
    verifier = LeanKernelVerifier()
    lean_bin, _ = verifier.discover_lean_binaries()
    receipt = verifier.verify(require_kernel=(lean_bin is not None))

    assert receipt.static_audit.is_static_clean
    assert receipt.static_audit.stripped_sorry_count == 0
    assert receipt.static_audit.stripped_admit_count == 0
    assert receipt.static_audit.stripped_native_decide_count == 0
    assert receipt.static_audit.custom_axiom_declarations == 0
    assert len(receipt.static_audit.theorem_names) == 25
    assert set(receipt.static_audit.theorem_names) == set(EXPECTED_25_THEOREMS)

    if lean_bin is not None:
        assert receipt.kernel_invoked
        assert receipt.kernel_exit_code == 0
        assert receipt.is_tier_a_certified
        assert receipt.tier == EpistemicTier.TIER_A
        assert not receipt.uses_classical_choice
        assert receipt.forbidden_axioms_found == ()
        for thm in EXPECTED_25_THEOREMS:
            assert thm in receipt.theorem_axioms
            assert set(receipt.theorem_axioms[thm]).issubset({"propext", "Quot.sound"})
    assert len(receipt.receipt_sha256) == 64
