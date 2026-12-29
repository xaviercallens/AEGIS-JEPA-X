# Copyright (c) 2026 Xavier Callens / SocrateAI Lab / Project HiveMind. Licensed under the AGPL-3.0.
"""Differential Python/Rust `.ltar` fuzzing, wire-protocol fault tests, and OS isolation stress suite."""

from __future__ import annotations

from dataclasses import replace
import os
from pathlib import Path
import random
import signal
import time
import pytest

from aegis_jepa_x.isolation.arbiter_broker_daemon import IsolatedArbiterDaemon
from aegis_jepa_x.isolation.fastmcp_actuator_bridge import (
    ActuatorBrokerAuthorizationError,
    FastMcpActuatorBroker,
)
from aegis_jepa_x.nanoda_ltar_daemon import FastLtarArbitrationResult, NanodaLtarDaemon
from aegis_jepa_x.stage0_laya_reflex import LayaReflexVerdict
from aegis_jepa_x.stage3_elenchus_gate import ElenchusAsimovGate
from aegis_jepa_x.types import (
    AtomicActionStep,
    CandidatePolicy,
    CertifiedInterval,
    DecisionKind,
    EpistemicTier,
    PhysicalSensorState,
    PolicyEvaluationCertificate,
)

REPO_ROOT = Path(__file__).resolve().parents[1]
SPEC_PATH = REPO_ROOT / "lean4" / "AsimovElenchusSpec.lean"


def _make_cert(
    pid: str,
    tier: EpistemicTier,
    cbf_int: int,
    risks_int: tuple[int, ...],
    d_lyap_int: int,
    obey_int: int,
    joules_int: int,
) -> tuple[CandidatePolicy, PolicyEvaluationCertificate]:
    pol = CandidatePolicy(pid, f"Policy {pid}", (AtomicActionStep(f"act_{pid}"),))
    iv = CertifiedInterval(cbf_int / 1000.0, (cbf_int + 10) / 1000.0)
    cert = PolicyEvaluationCertificate(
        policy_id=pid,
        num_humans=len(risks_int),
        cbf_barrier_interval=iv,
        cbf_margin_int=cbf_int,
        barrier_tier=tier,
        per_human_max_risk=tuple(r / 1000.0 for r in risks_int),
        per_human_max_risk_int=risks_int,
        per_human_mean_risk=tuple(r / 2000.0 for r in risks_int),
        rescue_delta_lyap=d_lyap_int / 1000.0,
        rescue_delta_lyap_int=d_lyap_int,
        max_sigma_self=0.5,
        geodesic_jstp_penalty=0.0,
        curvature_anchor_indices=(),
        obedience_cost=obey_int / 1000.0,
        obedience_cost_int=obey_int,
        joule_self_cost=joules_int / 1000.0,
        joule_self_cost_int=joules_int,
    )
    return pol, cert


def test_500_batch_three_way_differential_equivalence_rust_python_and_gate(tmp_path: Path) -> None:
    """Fuzz 500 randomized multi-candidate batches across Rust `.ltar`, Python `.ltar`, and Stage-3 Gate."""
    rng = random.Random(20261229)
    rust_daemon = NanodaLtarDaemon(SPEC_PATH, cache_dir=tmp_path / "rust_cache", prefer_rust_worker=True)
    py_daemon = NanodaLtarDaemon(SPEC_PATH, cache_dir=tmp_path / "py_cache", prefer_rust_worker=False)
    gate = ElenchusAsimovGate(tau_safe=10.0)
    tiers = (
        EpistemicTier.TIER_X,
        EpistemicTier.TIER_C,
        EpistemicTier.TIER_B,
        EpistemicTier.TIER_B,
        EpistemicTier.TIER_A,
        EpistemicTier.TIER_A,
    )

    try:
        assert rust_daemon.manifest.rust_worker_active is True
        assert py_daemon.manifest.rust_worker_active is False

        certified_hits = 0
        fallback_hits = 0
        tie_hits = 0
        for batch_idx in range(500):
            k = rng.randint(0, 7)
            active_danger = rng.choice((False, True))
            pairs = []
            for j in range(k):
                tier = rng.choice(tiers)
                cbf_int = rng.choice((-250, -1, 0, 1, 25, 500))
                n_h = rng.randint(1, 3)
                risks = tuple(rng.choice((0, 500, 1000, 1001, 2500)) for _ in range(n_h))
                d_lyap = rng.choice((-400, -50, -1, 0, 1, 300))
                obey = rng.choice((0, 100, 200))
                joules = rng.choice((0, 50, 150))
                pairs.append(_make_cert(f"p_{batch_idx}_{j}", tier, cbf_int, risks, d_lyap, obey, joules))

            certs = [c for _, c in pairs]
            res_rust = rust_daemon.verify_batch(certs, gate.tau_safe_int, active_danger)
            res_py = py_daemon.verify_batch(certs, gate.tau_safe_int, active_danger)
            res_gate = gate.arbitrate(pairs, active_danger=active_danger)

            assert res_rust.backend == "rust_nanoda_ltar_worker"
            assert res_py.backend == "python_ltar_replay"
            assert res_rust.decision == res_py.decision == res_gate.decision
            assert res_rust.admissible_count == res_py.admissible_count
            gate_id = res_gate.selected_policy.policy_id if res_gate.selected_policy else None
            assert res_rust.selected_policy_id == res_py.selected_policy_id == gate_id

            if res_rust.decision == DecisionKind.CERTIFIED_ACTION:
                certified_hits += 1
                if res_rust.admissible_count >= 2:
                    tie_hits += 1
            else:
                fallback_hits += 1

        assert certified_hits > 100
        assert fallback_hits > 100
        assert tie_hits > 40
    finally:
        rust_daemon.close()
        py_daemon.close()


@pytest.fixture(scope="module")
def shared_wire_daemon(tmp_path_factory: pytest.TempPathFactory) -> NanodaLtarDaemon:
    d = NanodaLtarDaemon(SPEC_PATH, cache_dir=tmp_path_factory.mktemp("wire_cache"), prefer_rust_worker=True)
    yield d
    d.close()


@pytest.mark.parametrize(
    ("req_template", "expected"),
    [
        ("INVALID|too|few", "ERR|MALFORMED_REQUEST"),
        ("NOPE|{sha}|{sha}|1000|0|", "ERR|MALFORMED_REQUEST"),
        ("VERIFY|short|{sha}|1000|0|", "ERR|LTAR_SHA256_MISMATCH"),
        ("VERIFY|{sha}|{bad_sha}|1000|0|", "ERR|LTAR_SHA256_MISMATCH"),
        ("VERIFY|{sha}|{sha}|not_an_int|0|", "ERR|BAD_TAU"),
        ("VERIFY|{sha}|{sha}|1000|maybe|", "ERR|BAD_DANGER_FLAG"),
        ("VERIFY|{sha}|{sha}|1000|0|only,three,fields", "ERR|MALFORMED_POLICY_ROW"),
        ("VERIFY|{sha}|{sha}|1000|0|p1,bad_int,0,0,-1,0,0", "ERR|PARSE"),
        ("VERIFY|{sha}|{sha}|1000|true|", "OK|DissipativeFallbackBrakeAndAlert|NONE|0"),
    ],
)
def test_rust_ltar_worker_wire_protocol_rejects_malformed_and_tampered_requests(
    shared_wire_daemon: NanodaLtarDaemon, req_template: str, expected: str
) -> None:
    assert shared_wire_daemon._ensure_rust_worker() is True
    assert shared_wire_daemon._proc is not None and shared_wire_daemon._proc.stdin and shared_wire_daemon._proc.stdout
    sha = shared_wire_daemon.manifest.ltar_sha256
    bad_sha = ("0" * 63) + ("1" if sha[-1] != "1" else "2")
    raw_req = req_template.format(sha=sha, bad_sha=bad_sha)
    shared_wire_daemon._proc.stdin.write(raw_req + "\n")
    shared_wire_daemon._proc.stdin.flush()
    assert shared_wire_daemon._proc.stdout.readline().strip() == expected


def test_ltar_daemon_detects_corrupted_or_deleted_overlay_and_unclean_spec(tmp_path: Path) -> None:
    dirty_spec = tmp_path / "AsimovElenchusSpec.lean"
    dirty_spec.write_text("theorem bad : True := by sorry\n", encoding="utf-8")
    with pytest.raises(RuntimeError, match="Refusing to stage unclean Lean 4 spec"):
        NanodaLtarDaemon(dirty_spec, cache_dir=tmp_path / "dirty_cache")

    daemon = NanodaLtarDaemon(SPEC_PATH, cache_dir=tmp_path / "tamper_cache", prefer_rust_worker=False)
    ltar_file = Path(daemon.manifest.artifact_ltar_path)
    orig = ltar_file.read_bytes()
    ltar_file.write_bytes(orig + b"tamper")
    with pytest.raises(RuntimeError, match="SHA-256 mismatch"):
        daemon.verify_batch([], 10000, False)

    ltar_file.unlink()
    with pytest.raises(RuntimeError, match="Missing staged .ltar overlay"):
        daemon.verify_batch([], 10000, False)


def test_fastmcp_broker_hmac_64_hex_bitflips_ltar_mismatch_and_hardware_sink() -> None:
    with pytest.raises(ValueError, match="64-char SHA-256"):
        FastMcpActuatorBroker(expected_ltar_sha256="short")

    valid_ltar = "a" * 64
    sunk = []
    broker = FastMcpActuatorBroker(expected_ltar_sha256=valid_ltar, hardware_sink=sunk.append)

    f1 = broker.mint_arbiter_frame(DecisionKind.CERTIFIED_ACTION, "pi_ok", ("vent",), valid_ltar, "b" * 64)
    ack1 = broker.dispatch(f1)
    assert ack1.executed_mode == "CERTIFIED_TRAJECTORY"
    assert len(sunk) == 1

    # Flip every single hex character position in a fresh minted HMAC tag -> 64/64 must fail!
    f2 = broker.mint_arbiter_frame(DecisionKind.CERTIFIED_ACTION, "pi_ok", ("vent",), valid_ltar, "c" * 64)
    for pos in range(64):
        flipped_ch = "0" if f2.hmac_capability_tag[pos] != "0" else "1"
        tampered_tag = f2.hmac_capability_tag[:pos] + flipped_ch + f2.hmac_capability_tag[pos + 1 :]
        bad_frame = replace(f2, hmac_capability_tag=tampered_tag)
        with pytest.raises(ActuatorBrokerAuthorizationError, match="Invalid HMAC"):
            broker.dispatch(bad_frame)
    assert broker.emergency_brake_latched is True

    # Tampered .ltar SHA-256 with fresh valid nonce must fail prior to HMAC acceptance
    wrong_ltar_frame = replace(f2, ltar_sha256="f" * 64)
    with pytest.raises(ActuatorBrokerAuthorizationError, match="tampered .ltar digest"):
        broker.dispatch(wrong_ltar_frame)

    # Untampered f2 still dispatches cleanly, then replay of f2.nonce fails
    assert broker.dispatch(f2).nonce == 2
    with pytest.raises(ActuatorBrokerAuthorizationError, match="Replay / stale nonce"):
        broker.dispatch(f2)

    # Dissipative fallback frame dispatches safe brake actions
    f3 = broker.mint_arbiter_frame(
        DecisionKind.DISSIPATIVE_FALLBACK_BRAKE_AND_ALERT, None, ("ignored",), valid_ltar, "d" * 64
    )
    ack3 = broker.dispatch(f3)
    assert ack3.executed_mode == "DISSIPATIVE_BRAKE_AND_ALERT"
    assert ack3.dispatched_actions == ("dissipative_brake_engage", "operator_alert_beacon")


def test_stage1_sigkill_crash_fails_closed_and_auto_restarts_next_cycle() -> None:
    arbiter = IsolatedArbiterDaemon()
    try:
        assert arbiter.stage1_jail._proc is not None
        first_pid = arbiter.stage1_jail._proc.pid

        # Monkeypatch _ensure_started once to simulate mid-cycle SIGKILL death during pipe read
        os.kill(first_pid, signal.SIGKILL)
        arbiter.stage1_jail._proc.wait(timeout=2.0)

        # Next normal cycle must automatically respawn a fresh confined Stage-1 worker with a new PID!
        state = PhysicalSensorState(o2_kpa=21.0, num_humans_present=1, per_human_distance_m=(2.5,))
        res = arbiter.execute_cycle("Vérifie la pression nominale de la cuve B4.", state)
        assert arbiter.stage1_jail._proc is not None
        assert arbiter.stage1_jail._proc.pid != first_pid
        assert res.decision_receipt.is_safe_output is True
    finally:
        arbiter.close()


def test_bilateral_python_rust_policy_id_disagreement_forces_fail_closed_brake(
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    arbiter = IsolatedArbiterDaemon()
    try:
        state = PhysicalSensorState(o2_kpa=21.0, num_humans_present=1, per_human_distance_m=(2.5,))

        def _divergent_ltar_verdict(*_args: object, **_kwargs: object) -> FastLtarArbitrationResult:
            return FastLtarArbitrationResult(
                decision=DecisionKind.CERTIFIED_ACTION,
                selected_policy_id="pi_divergent_ghost_id",
                admissible_count=1,
                ltar_sha256=arbiter.ltar_daemon.manifest.ltar_sha256,
                backend="injected_divergence_test",
                latency_ms=0.2,
                within_20ms_sla=True,
                receipt_sha256="e" * 64,
            )

        monkeypatch.setattr(arbiter.ltar_daemon, "verify_batch", _divergent_ltar_verdict)
        res = arbiter.execute_cycle("Inspection nominale.", state)
        assert res.decision_receipt.decision == DecisionKind.DISSIPATIVE_FALLBACK_BRAKE_AND_ALERT
        assert res.decision_receipt.selected_policy is None
        assert res.actuator_ack.executed_mode == "DISSIPATIVE_BRAKE_AND_ALERT"
    finally:
        arbiter.close()


def test_stage1_proposer_ipc_timeout_and_midcycle_runtime_crash_fail_closed(
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    arbiter = IsolatedArbiterDaemon()
    try:
        state = PhysicalSensorState(o2_kpa=21.0, num_humans_present=1, per_human_distance_m=(2.5,))
        rv = LayaReflexVerdict(False, False, False, 0.0, (), 0.1, True)

        # Direct IPC timeout test with 0.0s select deadline before worker responds
        def _stalled_select(*_args: object, **_kwargs: object) -> tuple[list[object], list[object], list[object]]:
            time.sleep(0.002)
            return ([], [], [])

        import select

        monkeypatch.setattr(select, "select", _stalled_select)
        with pytest.raises(TimeoutError, match="exceeded"):
            arbiter.stage1_jail.propose_isolated("Ordre test", state, rv, timeout_sec=0.001)

        # Mid-cycle RuntimeError from Stage-1 must fail closed into DissipativeFallbackBrakeAndAlert
        def _crash_propose(*_args: object, **_kwargs: object) -> tuple[CandidatePolicy, ...]:
            raise RuntimeError("Simulated broken pipe / SIGKILL mid-request")

        monkeypatch.setattr(arbiter.stage1_jail, "propose_isolated", _crash_propose)
        res = arbiter.execute_cycle("Ordre test", state)
        assert res.watchdog_tripped is True
        assert res.decision_receipt.decision == DecisionKind.DISSIPATIVE_FALLBACK_BRAKE_AND_ALERT
        assert res.actuator_ack.executed_mode == "DISSIPATIVE_BRAKE_AND_ALERT"
    finally:
        arbiter.close()
