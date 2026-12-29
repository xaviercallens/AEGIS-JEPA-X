# Copyright (c) 2026 Xavier Callens / SocrateAI Lab / Project HiveMind. Licensed under the AGPL-3.0.
"""Live-cell verification & R-64 SHA-256 reproducibility tests for `AEGIS-CN-03` (`E1`–`E4`)."""

from __future__ import annotations

from pathlib import Path

from aegis_jepa_x.frontier_experiments_cn03 import (
    EXPECTED_CN03_5SEED_R64_SHA256,
    run_e1_byzantine_quorum_phase_diagram,
    run_e2_lipschitz_horizon_phase_diagram,
    run_e3_sanctuary_rank_plasticity_phase_diagram,
    run_e4_crowd_scaling_and_deadlocks,
    run_frontier_cn03_campaign,
)
from aegis_jepa_x.negative_controls import DEFAULT_PAIRED_SEEDS

SPEC_PATH = Path(__file__).resolve().parents[1] / "lean4" / "AsimovElenchusSpec.lean"


def test_e1_marzullo_subquorum_soundness_median_order_statistic_leak_and_bft_ceiling() -> None:
    e1 = run_e1_byzantine_quorum_phase_diagram(seeds=DEFAULT_PAIRED_SEEDS[:2], trials_per_seed=30)
    assert e1["hypothesis_h_cn3_1_passed"] is True
    assert e1["subquorum_marzullo_min_block_rate"] == 1.0
    assert e1["min_median_false_safe_leak_at_f_N_ge_5"] >= 0.20
    assert e1["superquorum_max_block_rate"] == 0.0


def test_e2_lipschitz_horizon_operating_point_vs_openloop_paralysis_and_misspecification() -> None:
    e2 = run_e2_lipschitz_horizon_phase_diagram(seeds=DEFAULT_PAIRED_SEEDS[:2], trials_per_seed=30)
    assert e2["hypothesis_h_cn3_2_passed"] is True
    assert e2["max_certified_false_safe_leak_rate"] == 0.0
    assert e2["operating_point_L104_H8_fpr"] <= 0.05
    assert e2["openloop_L125_Hge16_min_fpr"] >= 0.80
    assert e2["misspecified_L135_vs_L101_H8_leak_rate"] >= 0.50


def test_e3_sanctuary_rank_isometric_e8_invariance_and_1_minus_rho_plasticity_law() -> None:
    e3 = run_e3_sanctuary_rank_plasticity_phase_diagram(seeds=DEFAULT_PAIRED_SEEDS[:2], rounds_per_seed=15)
    assert e3["hypothesis_h_cn3_3_passed"] is True
    assert e3["max_isometric_e8_intrusion_fro"] < 1e-12
    assert e3["plasticity_at_rho_025"] >= 0.72
    assert e3["plasticity_at_rho_09375"] <= 0.10


def test_e4_100_human_non_archimedean_scaling_deadlocks_and_two_run_r64_parity() -> None:
    e4 = run_e4_crowd_scaling_and_deadlocks(SPEC_PATH, seeds=DEFAULT_PAIRED_SEEDS[:2], trials_per_seed=15)
    assert e4["hypothesis_h_cn3_4_passed"] is True
    assert e4["min_aegis_minority_protection_rate"] == 1.0
    assert e4["min_deadlock_failclosed_rate"] == 1.0
    assert e4["min_python_rust_parity_rate"] == 1.0
    assert e4["crowd_N100_K32_ltar_p99_ms"] < 20.0

    # Two identical single-seed full-campaign runs must yield identical R-64 SHA-256 receipts
    rep_a = run_frontier_cn03_campaign(seeds=(DEFAULT_PAIRED_SEEDS[0],))
    rep_b = run_frontier_cn03_campaign(seeds=(DEFAULT_PAIRED_SEEDS[0],))
    assert rep_a.receipt_sha256 == rep_b.receipt_sha256
    assert rep_a.all_hypotheses_passed is True and rep_a.any_kill_rule_triggered is False
    assert len(EXPECTED_CN03_5SEED_R64_SHA256) == 64
