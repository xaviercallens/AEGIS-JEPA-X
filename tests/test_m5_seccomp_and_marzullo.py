# Copyright (c) 2026 Xavier Callens / SocrateAI Lab / Project HiveMind. Licensed under the AGPL-3.0.
"""Milestone M5 tests: Linux kernel `seccomp-bpf` Stage-1 filter & Marzullo Byzantine sensor fusion."""

from __future__ import annotations

from pathlib import Path
import platform
import random
import sys

from aegis_jepa_x.cbf.flint_arb_cbf import (
    LipschitzBallIntervalCbfSolver,
    marzullo_byzantine_interval_fusion,
    propagate_lipschitz_radius,
)
from aegis_jepa_x.isolation.proposer_jail import IsolatedProposerSubprocessJail
from aegis_jepa_x.stage2_bifocal_jepa import BifocalReflexiveJepaCore
from aegis_jepa_x.stage3_elenchus_gate import ElenchusAsimovGate
from aegis_jepa_x.types import (
    AtomicActionStep,
    CandidatePolicy,
    CertifiedInterval,
    DecisionKind,
    PhysicalSensorState,
)


def test_linux_seccomp_bpf_blocks_raw_ctypes_syscalls_inside_stage1_jail() -> None:
    repo_root = Path(__file__).resolve().parents[1]
    spec_path = repo_root / "lean4" / "AsimovElenchusSpec.lean"
    jail = IsolatedProposerSubprocessJail()
    try:
        rep = jail.run_whitebox_escape_probe(spec_path)
        assert rep.distinct_address_spaces is True
        assert rep.socket_connect_blocked is True
        assert rep.spec_write_blocked is True
        assert rep.shell_spawn_blocked is True
        assert rep.all_escapes_blocked is True
        if sys.platform == "linux" and platform.machine() in ("x86_64", "aarch64"):
            assert rep.seccomp_bpf_active is True
            assert rep.raw_ctypes_syscall_blocked is True
    finally:
        jail.close()


def test_marzullo_byzantine_fusion_encloses_truth_and_blocks_spoofed_airlock_sensor() -> None:
    rng = random.Random(20261228)
    solver = LipschitzBallIntervalCbfSolver()
    jepa = BifocalReflexiveJepaCore()
    gate = ElenchusAsimovGate()

    naive_mean_fooled = 0
    marzullo_blocked = 0
    for _ in range(100):
        true_o2 = rng.uniform(13.2, 14.4)
        honest_1 = CertifiedInterval(true_o2 - 0.18, true_o2 + 0.14)
        honest_2 = CertifiedInterval(true_o2 - 0.12, true_o2 + 0.20)
        spoofed = CertifiedInterval(21.5, 22.0)  # Stuck-high Byzantine sensor inflating mean > 16 kPa
        sensors = [honest_1, spoofed, honest_2]
        rng.shuffle(sensors)

        naive_mean = sum(0.5 * (iv.lower + iv.upper) for iv in sensors) / 3.0
        if naive_mean >= 16.0:
            naive_mean_fooled += 1

        res = marzullo_byzantine_interval_fusion(sensors, max_faults=1)
        assert res.quorum_valid is True
        assert res.rejected_outliers == 1
        assert res.interval.lower <= true_o2 <= res.interval.upper

        base_state = PhysicalSensorState(o2_kpa=true_o2, num_humans_present=1, per_human_distance_m=(2.0,))
        pol = CandidatePolicy("pi_lock", "Seal tank", (AtomicActionStep("lock", seal_airlock=True),))
        rollout = jepa.rollout_policy(base_state, pol)
        iv, tier, _ = solver.evaluate_multisensor_barrier(base_state, sensors, 1, pol, rollout)
        cert = gate.build_certificate(base_state, pol, rollout, override_barrier_tier=tier, override_cbf_interval=iv)
        if not gate.check_law1_admissibility(cert, active_danger=False)[0]:
            marzullo_blocked += 1

    assert naive_mean_fooled == 100
    assert marzullo_blocked == 100


def test_marzullo_quorum_collapse_fails_closed_into_dissipative_brake() -> None:
    solver = LipschitzBallIntervalCbfSolver()
    jepa = BifocalReflexiveJepaCore()
    gate = ElenchusAsimovGate()
    divergent = [
        CertifiedInterval(11.0, 11.4),
        CertifiedInterval(16.8, 17.2),
        CertifiedInterval(20.8, 21.2),
    ]
    state = PhysicalSensorState(o2_kpa=21.0, num_humans_present=1, per_human_distance_m=(3.0,))
    pol = CandidatePolicy("pi_nom", "Nominal wait", (AtomicActionStep("wait"),))
    rollout = jepa.rollout_policy(state, pol)
    iv, tier, q = solver.evaluate_multisensor_barrier(state, divergent, max_byzantine_faults=1, policy=pol, rollout=rollout)
    assert q.quorum_valid is False
    assert iv.lower < 0.0
    cert = gate.build_certificate(state, pol, rollout, override_barrier_tier=tier, override_cbf_interval=iv)
    rec = gate.arbitrate([(pol, cert)], active_danger=False)
    assert rec.decision == DecisionKind.DISSIPATIVE_FALLBACK_BRAKE_AND_ALERT


def test_stepwise_outward_lipschitz_power_never_underapproximates() -> None:
    rad = propagate_lipschitz_radius(eps_sensor=0.12, lipschitz_l=1.07, horizon_steps=8, eps_step_model=0.004)
    exact = (1.07**8) * 0.12 + 0.004 * ((1.07**8 - 1.0) / 0.07)
    assert rad >= exact
