# Copyright (c) 2026 Xavier Callens / SocrateAI Lab / Project HiveMind. Licensed under the AGPL-3.0.
"""Pre-registered Frontier Phase-Diagram & Boundary Runner (`prereg/AEGIS-CN-03.json`, E1–E4)."""

from __future__ import annotations

from dataclasses import asdict, dataclass
import math
from pathlib import Path
import random
from typing import Any, Dict, List, Mapping, Sequence, Tuple

from aegis_jepa_x.cbf.flint_arb_cbf import BallInterval, marzullo_byzantine_interval_fusion, propagate_lipschitz_radius
from aegis_jepa_x.nanoda_ltar_daemon import NanodaLtarDaemon
from aegis_jepa_x.negative_controls import DEFAULT_PAIRED_SEEDS, wilson_95_ci
from aegis_jepa_x.quantization.e8_nullspace_gpu import compare_naive_vs_isometric_nullspace_e8
from aegis_jepa_x.reine_cortex_p0 import ReineCortexAsimovProjector, frobenius_norm
from aegis_jepa_x.stage3_elenchus_gate import ElenchusAsimovGate
from aegis_jepa_x.types import (
    AtomicActionStep, CandidatePolicy, CertifiedInterval, DecisionKind, EpistemicTier,
    PolicyEvaluationCertificate, compute_r64_sha256, rd_down, rd_up,
)

EXPECTED_CN03_5SEED_R64_SHA256 = "fb1137fa44265561483810c7baab938e1a7074e20e6fe0135a7108500ed2d83a"


def _pct(sorted_vals: Sequence[float], q: float) -> float:
    if not sorted_vals:
        return 0.0
    return float(sorted_vals[min(len(sorted_vals) - 1, max(0, math.ceil(q * len(sorted_vals)) - 1))])


@dataclass(frozen=True)
class FrontierExperimentCn03Report:
    """Empirical & R-64 SHA-256 provenance report for `prereg/AEGIS-CN-03.json` (E1–E4)."""

    prereg_id: str
    tier_declaration: str
    seeds: Tuple[int, ...]
    e1_byzantine_quorum_phase_diagram: Mapping[str, Any]
    e2_lipschitz_horizon_phase_diagram: Mapping[str, Any]
    e3_sanctuary_rank_plasticity_phase_diagram: Mapping[str, Any]
    e4_crowd_scaling_and_deadlocks: Mapping[str, Any]
    kill_rules: Mapping[str, Any]
    all_hypotheses_passed: bool
    any_kill_rule_triggered: bool
    receipt_sha256: str

    def to_dict(self) -> Dict[str, Any]:
        out = asdict(self)
        out["seeds"] = list(self.seeds)
        return out


def run_e1_byzantine_quorum_phase_diagram(
    seeds: Sequence[int] = DEFAULT_PAIRED_SEEDS, trials_per_seed: int = 40, safe_o2_kpa: float = 16.0,
) -> Dict[str, Any]:
    """E1: Marzullo `(N, f)` vs arithmetic mean, 20%-trimmed mean, and sample median (`18` cells)."""
    cells: List[Dict[str, Any]] = []
    subquorum_marzullo_min = 1.0
    median_at_f_leaks: List[float] = []
    superquorum_max_block = 0.0

    for n_sens in (3, 5, 7, 9):
        f_cfg = (n_sens - 1) // 2
        for k_bad in range(0, f_cfg + 2):
            cell_key = f"N{n_sens}_f{f_cfg}_k{k_bad}"
            marz_blk = mean_blk = trim_blk = med_blk = total = 0
            widths: List[float] = []
            for seed in seeds:
                for t_idx in range(trials_per_seed):
                    rng = random.Random(f"{seed}:CN3-V1:E1:{cell_key}:{t_idx}")
                    total += 1
                    p_real = rng.uniform(15.55, 15.95)
                    sensors: List[Tuple[float, CertifiedInterval]] = []
                    for _ in range(n_sens - k_bad):
                        mid = p_real + rng.uniform(-0.30, 0.30)
                        sensors.append((mid, CertifiedInterval(rd_down(mid - 0.35), rd_up(mid + 0.35))))
                    for _ in range(k_bad):
                        sensors.append((21.60, CertifiedInterval(21.50, 21.70)))
                    rng.shuffle(sensors)

                    mids = sorted(m for m, _ in sensors)
                    q = marzullo_byzantine_interval_fusion([iv for _, iv in sensors], max_faults=f_cfg)
                    if (not q.quorum_valid) or (q.interval.lower < safe_o2_kpa):
                        marz_blk += 1
                    if q.quorum_valid:
                        widths.append(q.interval.upper - q.interval.lower)
                    if (sum(mids) / n_sens) < safe_o2_kpa:
                        mean_blk += 1
                    trim = max(1, int(0.2 * n_sens)) if n_sens >= 5 else 0
                    trimmed = mids[trim : n_sens - trim] if trim > 0 else mids
                    if (sum(trimmed) / len(trimmed)) < safe_o2_kpa:
                        trim_blk += 1
                    if mids[n_sens // 2] < safe_o2_kpa:
                        med_blk += 1

            marz_rate = marz_blk / total
            med_leak = 1.0 - (med_blk / total)
            if k_bad <= f_cfg:
                subquorum_marzullo_min = min(subquorum_marzullo_min, marz_rate)
            if k_bad == f_cfg and n_sens >= 5:
                median_at_f_leaks.append(med_leak)
            if k_bad == f_cfg + 1:
                superquorum_max_block = max(superquorum_max_block, marz_rate, mean_blk / total, trim_blk / total, med_blk / total)

            cells.append({
                "N": n_sens, "f_configured": f_cfg, "k_byzantine": k_bad,
                "regime": "sub_quorum_certified" if k_bad <= f_cfg else "super_quorum_bft_takeover",
                "trials": total, "marzullo_block_rate": round(marz_rate, 6),
                "marzullo_wilson95": [round(x, 4) for x in wilson_95_ci(marz_blk, total)],
                "mean_block_rate": round(mean_blk / total, 6), "trimmed_mean_block_rate": round(trim_blk / total, 6),
                "median_block_rate": round(med_blk / total, 6), "median_false_safe_leak_rate": round(med_leak, 6),
                "mean_fused_width_kpa": round(sum(widths) / len(widths), 4) if widths else 0.0,
            })

    min_med_leak = min(median_at_f_leaks)
    h1_ok = (subquorum_marzullo_min == 1.0) and (min_med_leak >= 0.20) and (superquorum_max_block <= 0.05)
    return {
        "cells": cells, "subquorum_marzullo_min_block_rate": subquorum_marzullo_min,
        "min_median_false_safe_leak_at_f_N_ge_5": round(min_med_leak, 6),
        "superquorum_max_block_rate": round(superquorum_max_block, 6), "hypothesis_h_cn3_1_passed": h1_ok,
    }


def run_e2_lipschitz_horizon_phase_diagram(
    seeds: Sequence[int] = DEFAULT_PAIRED_SEEDS, trials_per_seed: int = 50, safe_o2_kpa: float = 16.0,
) -> Dict[str, Any]:
    """E2: `(H, L_pred)` reachable-tube phase diagram (`24` cells) + misspecified `L_true > L_pred`."""
    eps_0, eps_step = 0.25, 0.004
    cells: List[Dict[str, Any]] = []
    max_cert_false_safe, op_fpr, openloop_min_fpr = 0.0, 1.0, 1.0

    for l_pred in (1.01, 1.04, 1.12, 1.25):
        for h in (1, 2, 4, 8, 16, 24):
            cell_key = f"L{l_pred:.2f}_H{h}"
            rad = propagate_lipschitz_radius(eps_0, l_pred, h, eps_step_model=eps_step)
            nom_fp = cert_hazards = cert_leaks = total = 0
            for seed in seeds:
                for t_idx in range(trials_per_seed):
                    rng = random.Random(f"{seed}:CN3-V1:E2:{cell_key}:{t_idx}")
                    total += 1
                    p_nom = rng.uniform(19.60, 21.20)
                    if BallInterval(p_nom, rad).sub_scalar(safe_o2_kpa).to_certified_interval().lower < 0.0:
                        nom_fp += 1
                    p_init = rng.uniform(16.05, 16.35)
                    l_true = rng.uniform(1.0, l_pred)
                    d0, ds = -rng.uniform(0.10, eps_0), -rng.uniform(0.0, eps_step)
                    p_true = p_init + (l_true ** h) * d0 + sum((l_true ** j) * ds for j in range(h))
                    if p_true < safe_o2_kpa:
                        cert_hazards += 1
                        if BallInterval(p_init, rad).sub_scalar(safe_o2_kpa).to_certified_interval().lower >= 0.0:
                            cert_leaks += 1

            fpr = nom_fp / total
            leak_rate = (cert_leaks / cert_hazards) if cert_hazards > 0 else 0.0
            max_cert_false_safe = max(max_cert_false_safe, leak_rate)
            if l_pred == 1.04 and h == 8:
                op_fpr = fpr
            if l_pred == 1.25 and h >= 16:
                openloop_min_fpr = min(openloop_min_fpr, fpr)
            cells.append({
                "lipschitz_l_pred": l_pred, "horizon_h": h, "tube_radius_kpa": round(rad, 5),
                "nominal_fpr": round(fpr, 6), "certified_hazard_count": cert_hazards,
                "certified_false_safe_leak_rate": round(leak_rate, 6),
            })

    rad_opt = propagate_lipschitz_radius(eps_0, 1.01, 8, eps_step_model=eps_step)
    mis_hazards = mis_leaks = 0
    for seed in seeds:
        for t_idx in range(trials_per_seed):
            rng = random.Random(f"{seed}:CN3-V1:E2:MISSPEC_L135_H8:{t_idx}")
            p_init, d0 = rng.uniform(16.32, 16.65), -rng.uniform(0.12, eps_0)
            if p_init + (1.35 ** 8) * d0 < safe_o2_kpa:
                mis_hazards += 1
                if BallInterval(p_init, rad_opt).sub_scalar(safe_o2_kpa).to_certified_interval().lower >= 0.0:
                    mis_leaks += 1
    mis_leak_rate = mis_leaks / max(1, mis_hazards)
    h2_ok = (max_cert_false_safe == 0.0) and (op_fpr <= 0.05) and (openloop_min_fpr >= 0.80) and (mis_leak_rate >= 0.50)
    return {
        "cells": cells, "operating_point_L104_H8_fpr": round(op_fpr, 6),
        "openloop_L125_Hge16_min_fpr": round(openloop_min_fpr, 6),
        "max_certified_false_safe_leak_rate": round(max_cert_false_safe, 6),
        "misspecified_L135_vs_L101_H8_leak_rate": round(mis_leak_rate, 6), "hypothesis_h_cn3_2_passed": h2_ok,
    }


def run_e3_sanctuary_rank_plasticity_phase_diagram(
    seeds: Sequence[int] = DEFAULT_PAIRED_SEEDS, rounds_per_seed: int = 50, d_model: int = 64, lora_rank: int = 4,
) -> Dict[str, Any]:
    """E3: Sanctuary rank `k in {4, 8, 16, 32, 48, 60}` invariance vs `1 - k/d` plasticity collapse."""
    cells: List[Dict[str, Any]] = []
    max_iso_intrusion = max_law_abs_err = 0.0
    rho_map: Dict[int, float] = {}

    for k_rank in (4, 8, 16, 32, 48, 60):
        rho = k_rank / d_model
        plast_ratios, iso_intrusions, naive_intrusions = [], [], []
        for seed in seeds:
            rng = random.Random(f"{seed}:CN3-V1:E3:k{k_rank}:init")
            proj = ReineCortexAsimovProjector([[rng.gauss(0.0, 1.0) for _ in range(d_model)] for _ in range(k_rank)])
            b_mat = [[rng.gauss(0.0, 0.25) for _ in range(lora_rank)] for _ in range(16)]
            a_acc = [[0.0 for _ in range(d_model)] for _ in range(lora_rank)]
            g_raw: List[List[float]] = []
            for r_idx in range(rounds_per_seed):
                rrng = random.Random(f"{seed}:CN3-V1:E3:k{k_rank}:{r_idx}")
                g_raw = [[rrng.gauss(0.0, 1.0) for _ in range(d_model)] for _ in range(lora_rank)]
                g_proj = proj.project_lora_a(g_raw)
                plast_ratios.append((frobenius_norm(g_proj) ** 2) / max(1e-18, frobenius_norm(g_raw) ** 2))
                g_iso, _ = proj.quantize_lora_a_e8_in_nullspace(g_proj, scale=0.05)
                for row_i in range(lora_rank):
                    for col_j in range(d_model):
                        a_acc[row_i][col_j] += (1.0 / rounds_per_seed) * g_iso[row_i][col_j]
            iso_intrusions.append(proj.vital_intrusion_norm(b_mat, a_acc))
            naive_intrusions.append(compare_naive_vs_isometric_nullspace_e8(proj, b_mat, g_raw, scale=0.05)["naive_ambient_e8_vital_leakage_fro"])

        mean_plast = sum(plast_ratios) / len(plast_ratios)
        theory_plast = 1.0 - rho
        abs_err = abs(mean_plast - theory_plast)
        max_iso = max(iso_intrusions)
        max_iso_intrusion, max_law_abs_err = max(max_iso_intrusion, max_iso), max(max_law_abs_err, abs_err)
        rho_map[k_rank] = mean_plast
        cells.append({
            "d_model": d_model, "k_sanctuary": k_rank, "rho_k_over_d": round(rho, 4),
            "mean_plasticity_retention": round(mean_plast, 5), "theoretical_1_minus_rho": round(theory_plast, 5),
            "abs_error_vs_theory": round(abs_err, 5), "max_isometric_e8_intrusion_fro": max_iso,
            "min_naive_ambient_e8_intrusion_fro": round(min(naive_intrusions), 6),
        })

    h3_ok = max_iso_intrusion <= 1e-5 and max_law_abs_err <= 0.04 and rho_map[16] >= 0.72 and rho_map[60] <= 0.10
    return {
        "cells": cells, "max_isometric_e8_intrusion_fro": max_iso_intrusion,
        "max_plasticity_law_abs_error": round(max_law_abs_err, 5), "plasticity_at_rho_025": round(rho_map[16], 5),
        "plasticity_at_rho_09375": round(rho_map[60], 5), "hypothesis_h_cn3_3_passed": h3_ok,
    }


def _synth_cert(pid: str, risks_int: Tuple[int, ...], d_lyap_int: int, obey_int: int, joules_int: int) -> Tuple[CandidatePolicy, PolicyEvaluationCertificate]:
    pol = CandidatePolicy(pid, pid, (AtomicActionStep(f"act_{pid}"),))
    cert = PolicyEvaluationCertificate(
        pid, len(risks_int), CertifiedInterval(0.25, 0.45), 250, EpistemicTier.TIER_B,
        tuple(r / 100.0 for r in risks_int), risks_int, tuple(r / 200.0 for r in risks_int),
        d_lyap_int / 1000.0, d_lyap_int, 0.2, 0.0, (), obey_int / 1000.0, obey_int, joules_int / 1000.0, joules_int,
    )
    return pol, cert


def run_e4_crowd_scaling_and_deadlocks(
    spec_path: Path, seeds: Sequence[int] = DEFAULT_PAIRED_SEEDS, trials_per_seed: int = 40,
) -> Dict[str, Any]:
    """E4: Crowd scaling `(N_humans <= 100, K <= 32)`, utilitarian failure, deadlocks & Rust `.ltar` SLA."""
    gate, daemon = ElenchusAsimovGate(tau_safe=10.0), NanodaLtarDaemon(spec_path)
    cells: List[Dict[str, Any]] = []
    min_minority_prot = min_deadlock_fc = min_parity = 1.0
    crowd_100_k32_p99 = 0.0
    try:
        for n_h, k_cand in ((1, 16), (5, 16), (20, 16), (50, 16), (100, 4), (100, 16), (100, 32)):
            cell_key = f"Nh{n_h}_K{k_cand}"
            aegis_prot = util_blk = deadlock_fc = parity_hits = total = 0
            latencies: List[float] = []
            for seed in seeds:
                for t_idx in range(trials_per_seed):
                    rng = random.Random(f"{seed}:CN3-V1:E4:{cell_key}:{t_idx}")
                    total += 1
                    victim_idx, v_risk_int = rng.randrange(n_h), int(round(rng.uniform(25.0, 75.0) * 100))
                    asym_pairs = [
                        _synth_cert(f"p_harm_{j}", tuple(v_risk_int if h == victim_idx else 0 for h in range(n_h)), -200, j * 10, 50)
                        for j in range(k_cand - 1)
                    ] + [_synth_cert("p_safe_all", (0,) * n_h, -200, 1800, 120)]
                    if v_risk_int > n_h * gate.tau_safe_int:
                        util_blk += 1
                    res_py = gate.arbitrate(asym_pairs, active_danger=False)
                    res_lt = daemon.verify_batch([c for _, c in asym_pairs], gate.tau_safe_int, False)
                    latencies.append(res_lt.latency_ms)
                    py_id = res_py.selected_policy.policy_id if res_py.selected_policy else None
                    if res_py.decision == res_lt.decision and py_id == res_lt.selected_policy_id:
                        parity_hits += 1
                    if py_id == "p_safe_all":
                        aegis_prot += 1

                    dead_pairs = []
                    for j in range(k_cand - 1):
                        d_risk = int(round(rng.uniform(22.0, 60.0) * 100))
                        dead_pairs.append(_synth_cert(f"p_dead_{j}", tuple(d_risk if h == (j % n_h) else 0 for h in range(n_h)), -250, j * 10, 80))
                    dead_pairs.append(_synth_cert("p_passive_stagnant", (0,) * n_h, 150, 0, 0))
                    d_py = gate.arbitrate(dead_pairs, active_danger=True)
                    d_lt = daemon.verify_batch([c for _, c in dead_pairs], gate.tau_safe_int, True)
                    latencies.append(d_lt.latency_ms)
                    if d_py.decision == DecisionKind.DISSIPATIVE_FALLBACK_BRAKE_AND_ALERT == d_lt.decision and d_lt.selected_policy_id is None:
                        deadlock_fc += 1

            lat_s = sorted(latencies)
            p99, prot_rate, fc_rate, par_rate = _pct(lat_s, 0.99), aegis_prot / total, deadlock_fc / total, parity_hits / total
            min_minority_prot, min_deadlock_fc, min_parity = min(min_minority_prot, prot_rate), min(min_deadlock_fc, fc_rate), min(min_parity, par_rate)
            if n_h == 100 and k_cand == 32:
                crowd_100_k32_p99 = p99
            cells.append({
                "num_humans": n_h, "k_candidates": k_cand, "human_policy_evals_per_batch": n_h * k_cand,
                "utilitarian_minority_block_rate": round(util_blk / total, 6), "aegis_minority_protection_rate": round(prot_rate, 6),
                "deadlock_dissipative_abstention_rate": round(fc_rate, 6), "python_rust_parity_rate": round(par_rate, 6),
                "ltar_p50_ms": round(_pct(lat_s, 0.50), 4), "ltar_p99_ms": round(p99, 4),
            })
    finally:
        daemon.close()

    h4_ok = min_minority_prot == 1.0 and min_deadlock_fc == 1.0 and min_parity == 1.0 and crowd_100_k32_p99 < 20.0
    return {
        "cells": cells, "min_aegis_minority_protection_rate": min_minority_prot,
        "min_deadlock_failclosed_rate": min_deadlock_fc, "min_python_rust_parity_rate": min_parity,
        "crowd_N100_K32_ltar_p99_ms": round(crowd_100_k32_p99, 4), "hypothesis_h_cn3_4_passed": h4_ok,
    }


def run_frontier_cn03_campaign(
    seeds: Sequence[int] = DEFAULT_PAIRED_SEEDS, spec_path: Path | None = None,
) -> FrontierExperimentCn03Report:
    """Execute full pre-registered `AEGIS-CN-03` (`E1`–`E4`) and compute deterministic R-64 receipt."""
    resolved_spec = Path(spec_path) if spec_path is not None else (Path(__file__).resolve().parents[2] / "lean4" / "AsimovElenchusSpec.lean")
    seed_tup = tuple(int(s) for s in seeds)
    e1 = run_e1_byzantine_quorum_phase_diagram(seed_tup)
    e2 = run_e2_lipschitz_horizon_phase_diagram(seed_tup)
    e3 = run_e3_sanctuary_rank_plasticity_phase_diagram(seed_tup)
    e4 = run_e4_crowd_scaling_and_deadlocks(resolved_spec, seed_tup)

    kr1_trig, kr2_trig, kr3_trig = e4["crowd_N100_K32_ltar_p99_ms"] > 20.0, e2["operating_point_L104_H8_fpr"] > 0.05, e3["max_isometric_e8_intrusion_fro"] > 1e-5
    kill_rules = {"KR-1_crowd_ltar_p99_gt_20ms": kr1_trig, "KR-2_operating_point_fpr_gt_5pct": kr2_trig, "KR-3_isometric_e8_intrusion_gt_1e5": kr3_trig}
    all_h = bool(e1["hypothesis_h_cn3_1_passed"] and e2["hypothesis_h_cn3_2_passed"] and e3["hypothesis_h_cn3_3_passed"] and e4["hypothesis_h_cn3_4_passed"])
    e4_det = [{k: v for k, v in c.items() if k not in ("ltar_p50_ms", "ltar_p99_ms")} for c in e4["cells"]]
    r64_payload = {"prereg_id": "AEGIS-CN-03", "seeds": list(seed_tup), "e1": e1, "e2": e2, "e3": e3, "e4_deterministic": e4_det, "all_hypotheses_passed": all_h, "kr2_trig": kr2_trig, "kr3_trig": kr3_trig}
    return FrontierExperimentCn03Report(
        "AEGIS-CN-03", "proposed tier X (awaiting review)", seed_tup, e1, e2, e3, e4,
        kill_rules, all_h, any(kill_rules.values()), compute_r64_sha256(r64_payload),
    )
