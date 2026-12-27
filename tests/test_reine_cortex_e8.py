# Copyright (c) 2026 Xavier Callens / SocrateAI Lab / Project HiveMind. Licensed under the AGPL-3.0.
"""Tests for Reine-Cortex `P_{0,Asimov}` Thin-V0 projection, Gosset E8 codec, and SHA-256 tamper guard."""

from __future__ import annotations

from pathlib import Path
import random

import pytest

from aegis_jepa_x.reine_cortex_p0 import (
    ConstitutionalTamperError,
    ReadOnlyConstitutionalGuard,
    ReineCortexAsimovProjector,
    hippocampal_log_energy_weight,
    is_valid_e8_point,
    nearest_e8_point,
)


def test_gosset_e8_decoder_produces_valid_lattice_points() -> None:
    rng = random.Random(20261227)
    for _ in range(64):
        vec = [rng.uniform(-5.0, 5.0) for _ in range(8)]
        pt = nearest_e8_point(vec)
        assert is_valid_e8_point(pt)
        # Covering radius of E8 is 1.0 in Euclidean norm
        sq_dist = sum((a - b) ** 2 for a, b in zip(vec, pt))
        assert sq_dist <= 1.0 + 1e-9


def test_thin_v0_projection_and_nullspace_e8_zero_leakage() -> None:
    rng = random.Random(42)
    d_model = 48
    k_probes = 8
    rank_r = 6

    probes = [[rng.gauss(0.0, 1.0) for _ in range(d_model)] for _ in range(k_probes)]
    proj = ReineCortexAsimovProjector(probes)
    assert proj.thin_v0_memory_savings_ratio == pytest.approx(d_model / k_probes)

    lora_b = [[rng.gauss(0.0, 0.5) for _ in range(rank_r)] for _ in range(d_model)]
    lora_a = [[rng.gauss(0.0, 0.5) for _ in range(d_model)] for _ in range(rank_r)]

    raw_intrusion = proj.vital_intrusion_norm(lora_b, lora_a)
    assert raw_intrusion > 0.1

    a_proj = proj.project_lora_a(lora_a)
    proj_intrusion = proj.vital_intrusion_norm(lora_b, a_proj)
    assert proj_intrusion < 1e-12

    a_e8, num_blocks = proj.quantize_lora_a_e8_in_nullspace(lora_a, scale=0.05)
    assert num_blocks == rank_r * ((d_model - k_probes) // 8)
    e8_intrusion = proj.vital_intrusion_norm(lora_b, a_e8)
    assert e8_intrusion < 1e-12


def test_hippocampal_log_scaling_and_readonly_constitutional_guard(tmp_path: Path) -> None:
    assert hippocampal_log_energy_weight(-5.0) == 0.0
    assert hippocampal_log_energy_weight(0.0) == 0.0
    assert hippocampal_log_energy_weight(1e6) > 13.8

    spec = tmp_path / "AsimovElenchusSpec.lean"
    spec.write_text("def tauSafe : Nat := 10\n", encoding="utf-8")
    guard = ReadOnlyConstitutionalGuard.from_file(spec, locked_tau_safe=10.0)
    assert guard.verify_integrity(active_tau_safe=10.0)

    with pytest.raises(ConstitutionalTamperError):
        guard.verify_integrity(active_tau_safe=50.0)

    spec.write_text("def tauSafe : Nat := 999\n", encoding="utf-8")
    with pytest.raises(ConstitutionalTamperError):
        guard.verify_integrity()
