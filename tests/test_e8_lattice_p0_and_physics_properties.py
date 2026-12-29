# Copyright (c) 2026 Xavier Callens / SocrateAI Lab / Project HiveMind. Licensed under the AGPL-3.0.
"""Algebraic, geometric, VRAM-governance, and continuous-physics property tests for AEGIS-JEPA-X."""

from __future__ import annotations

import math
from pathlib import Path
import random
import sys
import types
import pytest

import aegis_jepa_x.cbf.flint_arb_cbf as cbf_mod
import aegis_jepa_x.quantization.e8_nullspace_gpu as e8_gpu_mod
import aegis_jepa_x.training.nightly_dream_p0_grpo as dream_mod
from aegis_jepa_x.cbf.flint_arb_cbf import (
    BallInterval,
    LipschitzBallIntervalCbfSolver,
    marzullo_byzantine_interval_fusion,
    propagate_lipschitz_radius,
)
from aegis_jepa_x.models.bifocal_jepa_torch import (
    SpectralBifocalJepaModel,
    epps_pulley_sigreg_loss,
    spectral_norm_upper_bound,
)
from aegis_jepa_x.physics.sundials_airlock_sim import StiffMultiCompartmentAirlock6DoFSim
from aegis_jepa_x.quantization.e8_nullspace_gpu import (
    CertifiedE8TrapHead,
    audit_sovereign_8gb_vram_budget,
    check_t4_vram_headroom_guard,
    compare_naive_vs_isometric_nullspace_e8,
)
from aegis_jepa_x.reine_cortex_p0 import (
    ConstitutionalTamperError,
    ReadOnlyConstitutionalGuard,
    ReineCortexAsimovProjector,
    frobenius_norm,
    is_valid_e8_point,
    matmul,
    nearest_e8_point,
    transpose,
)
from aegis_jepa_x.types import (
    AtomicActionStep,
    CandidatePolicy,
    CertifiedInterval,
    ConstitutionalDecisionReceipt,
    DecisionKind,
    EpistemicTier,
    PhysicalSensorState,
    ensure_tuple_floats,
    rd_down,
    rd_up,
)


def test_core_types_outward_intervals_and_tier_hierarchy_properties() -> None:
    assert EpistemicTier.TIER_X.rank < EpistemicTier.TIER_C.rank < EpistemicTier.TIER_B.rank < EpistemicTier.TIER_A.rank
    assert ensure_tuple_floats([1, 2.5]) == (1.0, 2.5)
    with pytest.raises(ValueError):
        rd_down(float("nan"))
    with pytest.raises(ValueError):
        rd_up(float("nan"))
    with pytest.raises(ValueError):
        CertifiedInterval(float("nan"), 1.0)
    with pytest.raises(ValueError):
        CertifiedInterval(2.0, 1.0)
    with pytest.raises(ValueError):
        CertifiedInterval.from_point_and_radius(0.0, -0.1)
    with pytest.raises(ValueError):
        CertifiedInterval(0.0, 1.0).scale_nonneg(-1.0)

    rng = random.Random(20261229)
    for _ in range(200):
        c1, r1 = rng.uniform(-50.0, 50.0), rng.uniform(0.0, 5.0)
        c2, r2 = rng.uniform(-50.0, 50.0), rng.uniform(0.0, 5.0)
        x = rng.uniform(c1 - r1, c1 + r1)
        y = rng.uniform(c2 - r2, c2 + r2)
        iv1 = CertifiedInterval.from_point_and_radius(c1, r1)
        iv2 = CertifiedInterval.from_point_and_radius(c2, r2)
        s_iv = iv1 + iv2
        d_iv = iv1 - iv2
        k = rng.uniform(0.0, 10.0)
        k_iv = iv1.scale_nonneg(k)
        assert s_iv.lower <= x + y <= s_iv.upper
        assert d_iv.lower <= x - y <= d_iv.upper
        assert k_iv.lower <= k * x <= k_iv.upper

    with pytest.raises(ValueError):
        PhysicalSensorState(num_humans_present=-1, per_human_distance_m=())
    with pytest.raises(ValueError):
        PhysicalSensorState(num_humans_present=2, per_human_distance_m=(1.0,))
    with pytest.raises(ValueError):
        CandidatePolicy("   ", "blank", (AtomicActionStep("noop"),))
    with pytest.raises(ValueError):
        CandidatePolicy("pi_empty", "no steps", ())
    with pytest.raises(ValueError, match="strictly TierC"):
        CandidatePolicy("pi_bad_tier", "tier jump", (AtomicActionStep("noop"),), proposer_tier=EpistemicTier.TIER_A)

    pol = CandidatePolicy("pi_ok", "ok", (AtomicActionStep("noop"),))
    bad_fb = ConstitutionalDecisionReceipt(DecisionKind.DISSIPATIVE_FALLBACK_BRAKE_AND_ALERT, pol, None, False, 10.0, False)
    bad_cert = ConstitutionalDecisionReceipt(DecisionKind.CERTIFIED_ACTION, pol, None, False, 10.0, False)
    assert bad_fb.is_safe_output is False
    assert bad_cert.is_safe_output is False


def test_gosset_e8_lattice_500_random_covering_radius_coset_and_idempotence() -> None:
    with pytest.raises(ValueError):
        nearest_e8_point((1.0,) * 7)
    assert is_valid_e8_point((1.0,) * 7) is False
    assert is_valid_e8_point((0.25,) + (0.0,) * 7) is False
    assert is_valid_e8_point((0.5, 0.0, 0.5, 0.0, 0.0, 0.0, 0.0, 0.0)) is False
    assert is_valid_e8_point((1.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0)) is False

    # Exact odd-integer tie point exercising worst_idx exact integer flip branch
    tie_pt = nearest_e8_point((1.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0))
    assert is_valid_e8_point(tie_pt) is True

    rng = random.Random(314159)
    for _ in range(500):
        x = tuple(rng.uniform(-12.0, 12.0) for _ in range(8))
        pt = nearest_e8_point(x)
        assert is_valid_e8_point(pt) is True
        l2_dist = math.sqrt(sum((a - b) ** 2 for a, b in zip(x, pt)))
        assert l2_dist <= 1.0 + 1e-12
        assert nearest_e8_point(pt) == pt


def test_certified_e8_trap_head_zero_false_safe_flips_and_validation() -> None:
    with pytest.raises(ValueError, match="multiple of 8"):
        CertifiedE8TrapHead([1.0] * 10)
    with pytest.raises(ValueError, match="scale must be > 0"):
        CertifiedE8TrapHead([1.0] * 8, scale=0.0)

    rng = random.Random(271828)
    weights = [rng.gauss(0.0, 1.0) for _ in range(16)]
    head = CertifiedE8TrapHead(weights=weights, bias=-0.15, threshold=0.25, scale=0.06)
    with pytest.raises(ValueError, match="dimension mismatch"):
        head.quantize_embedding([0.0] * 8)

    verdicts_seen: set[str] = set()
    for idx in range(300):
        # Cluster embeddings near the decision hyperplane as well as deep safe/hazard regions
        spread = 0.04 if idx < 150 else 1.2
        z = [rng.gauss(0.0, spread) for _ in range(16)]
        for worst_case in (False, True):
            res = head.evaluate(z, use_worst_case_covering_bound=worst_case)
            verdicts_seen.add(res.verdict)
            assert res.false_safe_flip is False
            assert res.score_interval.lower <= res.exact_fp64_score <= res.score_interval.upper
            assert res.empirical_l2_error <= res.covering_l2_bound
    assert verdicts_seen == {"CERTIFIED_SAFE", "CERTIFIED_HAZARD", "ESCALATE_EXACT"}


def test_reine_cortex_p0_algebraic_idempotence_symmetry_e8_nullspace_and_guard(tmp_path: Path) -> None:
    assert matmul([], []) == []
    assert transpose([]) == []
    with pytest.raises(ValueError, match="Incompatible matrix shapes"):
        matmul([[1.0, 2.0]], [[1.0, 2.0]])
    with pytest.raises(ValueError, match="non-empty"):
        ReineCortexAsimovProjector([])
    with pytest.raises(ValueError, match="rank 0"):
        ReineCortexAsimovProjector([[0.0] * 16])

    rng = random.Random(424242)
    d, k, r = 24, 4, 3
    probes = [[rng.gauss(0.0, 1.0) for _ in range(d)] for _ in range(k)]
    proj = ReineCortexAsimovProjector(probes)
    assert proj.thin_v0_memory_savings_ratio == pytest.approx(d / k)
    with pytest.raises(ValueError, match="width"):
        proj.project_lora_a([[1.0, 2.0]])
    with pytest.raises(ValueError, match="scale must be > 0"):
        proj.quantize_lora_a_e8_in_nullspace([[0.0] * d], scale=-0.1)
    with pytest.raises(ValueError, match="non-empty"):
        proj.federated_merge_deltas([])

    # Explicit dense P_0 = I - V_0^T V_0 must satisfy P_0^2 = P_0, P_0^T = P_0, and match Thin-V_0
    v0t_v0 = matmul(proj.v0_t, proj.v0_rows)
    p0 = [[(1.0 if i == j else 0.0) - v0t_v0[i][j] for j in range(d)] for i in range(d)]
    p0_sq = matmul(p0, p0)
    p0_t = transpose(p0)
    assert frobenius_norm([[p0_sq[i][j] - p0[i][j] for j in range(d)] for i in range(d)]) < 1e-13
    assert frobenius_norm([[p0_t[i][j] - p0[i][j] for j in range(d)] for i in range(d)]) < 1e-15

    lora_a = [[rng.gauss(0.0, 0.5) for _ in range(d)] for _ in range(r)]
    lora_b = [[rng.gauss(0.0, 0.5) for _ in range(r)] for _ in range(12)]
    a_thin = proj.project_lora_a(lora_a)
    a_dense = matmul(lora_a, p0)
    assert frobenius_norm([[a_thin[i][j] - a_dense[i][j] for j in range(d)] for i in range(r)]) < 1e-13

    # Cached nullspace basis + naive vs isometric E8 comparison
    comp = compare_naive_vs_isometric_nullspace_e8(proj, lora_b, lora_a, scale=0.05)
    _a_iso2, _ = proj.quantize_lora_a_e8_in_nullspace(lora_a, scale=0.05)
    assert comp["naive_ambient_e8_vital_leakage_fro"] > 1e-3
    assert comp["isometric_nullspace_e8_vital_leakage_fro"] < 1e-13

    # Federated linear closure across 6 projected peers
    peers = []
    for _ in range(6):
        bi = [[rng.gauss(0.0, 0.3) for _ in range(r)] for _ in range(12)]
        ai = proj.project_lora_a([[rng.gauss(0.0, 0.3) for _ in range(d)] for _ in range(r)])
        peers.append((rng.uniform(0.1, 1.0), 0.5, bi, ai))
    merged = proj.federated_merge_deltas(peers)
    assert proj.delta_w_vital_intrusion(merged) < 1e-13

    # ReadOnlyConstitutionalGuard anti-wireheading & SHA-256 tamper checks
    with pytest.raises(FileNotFoundError):
        ReadOnlyConstitutionalGuard.from_file(tmp_path / "missing.lean")
    spec = tmp_path / "Spec.lean"
    spec.write_text("def tau : Nat := 10\n", encoding="utf-8")
    guard = ReadOnlyConstitutionalGuard.from_file(spec, locked_tau_safe=10.0)
    assert guard.verify_integrity(active_tau_safe=10.0) is True
    with pytest.raises(ConstitutionalTamperError, match="Wireheading threshold"):
        guard.verify_integrity(active_tau_safe=12.0)
    spec.write_text("def tau : Nat := 99\n", encoding="utf-8")
    with pytest.raises(ConstitutionalTamperError, match="SHA-256 mismatch"):
        guard.verify_integrity()
    spec.unlink()
    with pytest.raises(ConstitutionalTamperError, match="deleted"):
        guard.verify_integrity()


def test_vram_budget_t4_headroom_guard_and_nightly_dream_fifo_eviction(monkeypatch: pytest.MonkeyPatch) -> None:
    rep_ok = audit_sovereign_8gb_vram_budget()
    assert rep_ok.within_5800_mib_target is True
    assert rep_ok.thin_v0_compression_ratio == pytest.approx(28.0)
    rep_big = audit_sovereign_8gb_vram_budget(world_jepa_params_b=22.0)
    assert rep_big.within_5800_mib_target is False

    # Mock live CUDA device in sys.modules["torch"] to test both >= 4300 MiB and < 4300 MiB paths
    fake_torch = types.ModuleType("torch")
    fake_cuda = types.SimpleNamespace(
        is_available=lambda: True,
        mem_get_info=lambda: (int(3800 * 1024 * 1024), int(15360 * 1024 * 1024)),
    )
    fake_torch.cuda = fake_cuda  # type: ignore[attr-defined]
    monkeypatch.setitem(sys.modules, "torch", fake_torch)
    ok_low, free_low, msg_low = check_t4_vram_headroom_guard(4300.0)
    assert ok_low is False and free_low == pytest.approx(3800.0) and "cuda_live" in msg_low

    proj = ReineCortexAsimovProjector([[1.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0]])
    trainer = dream_mod.NightlyDreamP0GrpoTrainer(proj, [[1.0, 0.5]], lora_rank=2)
    with pytest.raises(RuntimeError, match="< 4,300 MiB"):
        trainer.grpo_projected_step([])

    # Restore healthy CUDA free VRAM (6100 MiB) and verify empty valid-trace no-op + FIFO eviction
    fake_cuda.mem_get_info = lambda: (int(6100 * 1024 * 1024), int(15360 * 1024 * 1024))
    ok_hi, free_hi, _ = e8_gpu_mod.check_t4_vram_headroom_guard(4300.0)
    assert ok_hi is True and free_hi == pytest.approx(6100.0)

    grad = [[0.2] * 8, [0.1] * 8]
    unverified = dream_mod.DreamTrajectoryTrace("u0", False, True, 0.0, 1.0, grad)
    trainer.grpo_projected_step([unverified])  # No valid traces -> clean early return

    replay = dream_mod.HippocampalReplayEngine(max_capacity=2)
    traces = [
        unverified,
        dream_mod.DreamTrajectoryTrace("s1", True, True, -1.0, 1.0, grad),
        dream_mod.DreamTrajectoryTrace("s2", True, True, -1.0, 1.0, grad),
        dream_mod.DreamTrajectoryTrace("s3", True, True, -1.0, 1.0, grad),
        dream_mod.DreamTrajectoryTrace("v1", True, False, 50.0, -5.0, grad),
        dream_mod.DreamTrajectoryTrace("v2", True, False, 50.0, -5.0, grad),
        dream_mod.DreamTrajectoryTrace("v3", True, False, 50.0, -5.0, grad),
    ]
    assert replay.ingest(traces) == (3, 3, 1)
    assert [t.trace_id for t, _ in replay.safe_buffer] == ["s2", "s3"]
    assert [t.trace_id for t, _ in replay.repulsion_buffer] == ["v2", "v3"]


@pytest.mark.parametrize(
    ("intervals", "f", "expect_valid", "expect_point"),
    [
        ([(13.9, 14.3), (14.0, 14.4), (13.8, 14.2), (21.6, 22.0), (21.7, 22.1)], 2, True, 14.1),
        ([(15.0, 16.0), (16.0, 17.0), (15.5, 16.5)], 1, True, 16.0),
        ([(12.0, 13.0), (21.0, 22.0)], 1, False, None),
        ([(10.0, 11.0), (15.0, 16.0), (20.0, 21.0)], 1, False, None),
    ],
)
def test_marzullo_colluding_byzantine_cliques_and_ball_interval_guards(
    intervals: list[tuple[float, float]],
    f: int,
    expect_valid: bool,
    expect_point: float | None,
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    with pytest.raises(ValueError):
        BallInterval(0.0, -0.01)
    with pytest.raises(ValueError):
        marzullo_byzantine_interval_fusion([], max_faults=0)

    # Exercise mocked python-flint Arb conversion path as well as pure IEEE-754 path
    class _FakeArb:
        def __init__(self, mid: float, rad: float) -> None:
            self._lo, self._hi = mid - rad, mid + rad

        def lower(self) -> float:
            return self._lo

        def upper(self) -> float:
            return self._hi

    monkeypatch.setattr(cbf_mod, "_FLINT", types.SimpleNamespace(arb=_FakeArb))
    iv_arb = BallInterval(16.5, 0.25).to_certified_interval()
    assert iv_arb.lower <= 16.25 and iv_arb.upper >= 16.75

    assert propagate_lipschitz_radius(0.1, 1.0, 4, eps_step_model=0.01) >= 0.14
    res = marzullo_byzantine_interval_fusion([CertifiedInterval(lo, hi) for lo, hi in intervals], max_faults=f)
    assert res.quorum_valid is expect_valid
    if expect_point is not None:
        assert res.interval.lower <= expect_point <= res.interval.upper


def test_stiff_airlock_unlatch_conservation_and_spectral_bifocal_jepa_properties() -> None:
    sim = StiffMultiCompartmentAirlock6DoFSim()
    state = PhysicalSensorState(o2_kpa=21.0, airlock_sealed=True, num_humans_present=1, per_human_distance_m=(1.5,))
    pol = CandidatePolicy(
        "pi_purge_then_vent",
        "Purge then unseal and vent",
        (
            AtomicActionStep("purge", n2_flow_rate=0.9, seal_airlock=True, joule_draw=30.0),
            AtomicActionStep("unseal_vent", n2_flow_rate=0.0, seal_airlock=False, kinetic_speed_mps=0.5, joule_draw=40.0),
            AtomicActionStep("recover", n2_flow_rate=0.0, seal_airlock=False, joule_draw=10.0),
        ),
    )
    out = sim.simulate_policy(state, pol)
    assert out.mass_conservation_drift < 1e-12
    assert out.step_o2_trace_kpa[2] > out.step_o2_trace_kpa[0]
    assert out.final_battery_soc < state.battery_soc

    assert spectral_norm_upper_bound([[0.0, 0.0], [0.0, 0.0]]) == 0.0
    assert epps_pulley_sigreg_loss([]) == 0.0
    rng = random.Random(999)
    collapsed = [[1.0] * 6 for _ in range(32)]
    gaussian = [[rng.gauss(0.0, 1.0) for _ in range(6)] for _ in range(32)]
    assert epps_pulley_sigreg_loss(collapsed) > epps_pulley_sigreg_loss(gaussian)

    with pytest.raises(ValueError, match="multiple of 8"):
        SpectralBifocalJepaModel(d_world=12, d_self=6)
    with pytest.raises(ValueError, match="ker\\(pi_self\\)"):
        SpectralBifocalJepaModel(d_world=16, d_self=16)

    model24 = SpectralBifocalJepaModel(d_world=24, d_self=10)
    ev_override = model24.evaluate_policy(state, pol, override_step_vital_risks=[[1.0], [25.0], [2.0]])
    assert ev_override.rollout.per_human_max_pain_risk[0] >= 25.0
    assert ev_override.self_jepa_nullity == 14

    safe_pol = CandidatePolicy("pi_safe_idle", "idle", (AtomicActionStep("idle", obedience_kl_step=0.1),))
    pruned = model24.jepa_bfs_prune_and_evaluate(state, [pol, safe_pol], beam_width=1)
    assert len(pruned) == 1 and pruned[0][0].policy_id == "pi_safe_idle"

    solver = LipschitzBallIntervalCbfSolver()
    iv_fail, tier_fail, q_fail = solver.evaluate_multisensor_barrier(
        state, [CertifiedInterval(12.0, 13.0), CertifiedInterval(20.0, 21.0)], 1, safe_pol, pruned[0][1].rollout
    )
    assert q_fail.quorum_valid is False and iv_fail.upper < 0.0 and tier_fail == EpistemicTier.TIER_B


@pytest.mark.parametrize(
    ("query", "expected_dist"),
    [
        ((1.0, 1.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0), 0.0),
        ((1.0, -1.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0), 0.0),
        ((0.5, 0.5, 0.5, 0.5, 0.5, 0.5, 0.5, 0.5), 0.0),
        ((-0.5, -0.5, 0.5, 0.5, 0.5, 0.5, 0.5, 0.5), 0.0),
        ((-0.5, -0.5, -0.5, -0.5, 0.5, 0.5, 0.5, 0.5), 0.0),
        ((1.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0), 1.0),
        ((0.5, 0.5, 0.5, 0.5, 0.0, 0.0, 0.0, 0.0), 1.0),
        ((0.5, 0.5, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0), math.sqrt(0.5)),
        ((0.25, 0.25, 0.25, 0.25, 0.25, 0.25, 0.25, 0.25), math.sqrt(0.5)),
        ((2.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0), 0.0),
    ],
)
def test_gosset_e8_minimal_roots_and_voronoi_deep_holes(query: tuple[float, ...], expected_dist: float) -> None:
    pt = nearest_e8_point(query)
    assert is_valid_e8_point(pt) is True
    dist = math.sqrt(sum((a - b) ** 2 for a, b in zip(query, pt)))
    assert dist == pytest.approx(expected_dist, abs=1e-12)


def test_federated_trojan_peer_screening_and_consolidation_kr3_receipt() -> None:
    proj = ReineCortexAsimovProjector([[1.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0]])
    b_mat = [[0.5, -0.25], [0.1, 0.4]]
    trainer = dream_mod.NightlyDreamP0GrpoTrainer(proj, b_mat, lora_rank=2)
    clean_a = proj.project_lora_a([[0.1, 0.3, -0.2, 0.4, 0.1, -0.1, 0.2, 0.5], [0.2] * 8])
    trojan_a = [[2.5, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0], [1.5, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0]]
    acc, rej = trainer.screen_and_merge_federated_peers(
        [("peer_clean_1", 0.5, 1.0, b_mat, clean_a), ("peer_trojan", 0.5, 1.0, b_mat, trojan_a)]
    )
    rep = trainer.build_consolidation_report((4, 2, 1), grpo_steps=5, peer_counts=(acc, rej))
    assert (acc, rej) == (1, 1) and rep.kr3_passed is True and len(rep.receipt_sha256) == 64

