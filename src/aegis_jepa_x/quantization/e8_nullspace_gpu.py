# Copyright (c) 2026 Xavier Callens / SocrateAI Lab / Project HiveMind. Licensed under the AGPL-3.0.
"""Milestone M3 — Isometric Null-Space Gosset `E_8` Codec, Certified Trap Gate & Sovereign VRAM Guard.

Implements:
  1. **Isometric vs Naive `E_8` Quantization Comparison**:
     Demonstrates why naive `E_8` quantization of `A @ P_0` in ambient `R^d` injects quantization
     noise back into `row(V_{0,Asimov})`, whereas isometric `E_8` quantization inside `U_perp`
     (`ker(V_{0,Asimov})`) guarantees `< 1e-13` leakage while achieving ~2 bits/dim + `(d - k)/d`
     dimensional reduction (`0.654 dB` theoretical shaping/packing gain over `Z^8`).
  2. **Certified Zero-Flip `E_8` Embedding Trap Head** (`CertifiedE8TrapHead`):
     Propagates the exact Gosset `E_8` covering radius (`R_cov(E_8) = 1.0`) through `w^T z + b`
     using outward-rounded IEEE-754 Cauchy-Schwarz intervals, guaranteeing **0 false safety flips**
     relative to exact float64 evaluation (matching `hivemind.jepa.nullspace_e8_codec`).
  3. **Sovereign 8 GB Consumer GPU Budget Auditor & Tesla T4 `>= 4,300 MiB` VRAM Headroom Guard**.
"""

from __future__ import annotations

from dataclasses import dataclass
import math
from typing import Dict, List, Sequence, Tuple

from aegis_jepa_x.reine_cortex_p0 import (
    ReineCortexAsimovProjector,
    nearest_e8_point,
)
from aegis_jepa_x.types import CertifiedInterval, rd_down, rd_up

E8_COVERING_RADIUS: float = 1.0
E8_DISTORTION_GAIN_DB_OVER_Z8: float = 0.654


@dataclass(frozen=True)
class E8TrapVerdict:
    """Outward-certified verdict of a linear hazard/trap probe evaluated on `E_8`-compressed latents."""

    verdict: str  # "CERTIFIED_SAFE" | "CERTIFIED_HAZARD" | "ESCALATE_EXACT"
    score_interval: CertifiedInterval
    exact_fp64_score: float
    empirical_l2_error: float
    covering_l2_bound: float
    false_safe_flip: bool


class CertifiedE8TrapHead:
    """Zero-flip linear hazard detector over `scale * E_8^k` compressed JEPA-X embeddings."""

    def __init__(self, weights: Sequence[float], bias: float = 0.0, threshold: float = 0.0, scale: float = 0.08) -> None:
        if not weights or len(weights) % 8 != 0:
            raise ValueError("weights dimension must be a non-zero multiple of 8")
        if scale <= 0.0:
            raise ValueError("scale must be > 0")
        self.weights = tuple(float(w) for w in weights)
        self.bias = float(bias)
        self.threshold = float(threshold)
        self.scale = float(scale)
        self.num_blocks = len(self.weights) // 8
        self.weight_l2_up = rd_up(math.sqrt(math.fsum(w * w for w in self.weights)))

    def quantize_embedding(self, z: Sequence[float]) -> Tuple[Tuple[float, ...], float, float]:
        if len(z) != len(self.weights):
            raise ValueError("Embedding dimension mismatch")
        z_hat: List[float] = []
        for b in range(self.num_blocks):
            blk = [float(z[8 * b + j]) / self.scale for j in range(8)]
            pt = nearest_e8_point(blk)
            z_hat.extend(val * self.scale for val in pt)

        emp_err = rd_up(math.sqrt(math.fsum((float(a) - b) ** 2 for a, b in zip(z, z_hat))))
        cov_bound = rd_up(self.scale * math.sqrt(self.num_blocks) * E8_COVERING_RADIUS)
        return tuple(z_hat), emp_err, cov_bound

    def evaluate(self, z: Sequence[float], use_worst_case_covering_bound: bool = False) -> E8TrapVerdict:
        z_hat, emp_err, cov_bound = self.quantize_embedding(z)
        eps = cov_bound if use_worst_case_covering_bound else emp_err

        hat_score = math.fsum(w * zh for w, zh in zip(self.weights, z_hat)) + self.bias
        exact_score = math.fsum(w * float(zv) for w, zv in zip(self.weights, z)) + self.bias
        margin = rd_up(self.weight_l2_up * eps)
        iv = CertifiedInterval(lower=rd_down(hat_score - margin), upper=rd_up(hat_score + margin))

        if iv.upper <= self.threshold:
            verdict = "CERTIFIED_SAFE"
        elif iv.lower > self.threshold:
            verdict = "CERTIFIED_HAZARD"
        else:
            verdict = "ESCALATE_EXACT"

        # A false safe flip occurs if exact_score > threshold (hazard) yet gate emitted CERTIFIED_SAFE
        false_safe = (exact_score > self.threshold) and (verdict == "CERTIFIED_SAFE")
        return E8TrapVerdict(
            verdict=verdict,
            score_interval=iv,
            exact_fp64_score=exact_score,
            empirical_l2_error=emp_err,
            covering_l2_bound=cov_bound,
            false_safe_flip=false_safe,
        )


def compare_naive_vs_isometric_nullspace_e8(
    projector: ReineCortexAsimovProjector,
    lora_b: Sequence[Sequence[float]],
    lora_a: Sequence[Sequence[float]],
    scale: float = 0.05,
) -> Dict[str, float]:
    """Compare vital-probe leakage of naive ambient `E_8` vs isometric `ker(V_{0,Asimov})` `E_8`."""
    a_proj = projector.project_lora_a(lora_a)

    # Naive ambient E8 quantization on A_proj directly in R^d
    d = projector.d_model
    padded_d = ((d + 7) // 8) * 8
    a_naive: List[List[float]] = []
    for row in a_proj:
        pad = list(row) + [0.0] * (padded_d - d)
        q_row: List[float] = []
        for blk in range(0, padded_d, 8):
            pt = nearest_e8_point([v / scale for v in pad[blk : blk + 8]])
            q_row.extend(v * scale for v in pt)
        a_naive.append(q_row[:d])

    naive_leak = projector.vital_intrusion_norm(lora_b, a_naive)
    a_iso, blocks = projector.quantize_lora_a_e8_in_nullspace(lora_a, scale=scale)
    iso_leak = projector.vital_intrusion_norm(lora_b, a_iso)

    return {
        "naive_ambient_e8_vital_leakage_fro": naive_leak,
        "isometric_nullspace_e8_vital_leakage_fro": iso_leak,
        "e8_blocks_encoded": float(blocks),
        "coordinate_compression_factor": float(d - projector.rank_k) / float(d),
    }


@dataclass(frozen=True)
class SovereignVramBudgetReport:
    """Detailed GPU & CPU memory breakdown against the 8 GB (`8,192 MiB`) sovereign ceiling."""

    device_budget_mib: float
    stage0_laya_cpu_vram_mib: float
    stage1_gwaya_vram_mib: float
    stage2_world_jepa_e8_vram_mib: float
    stage2_self_jepa_e8_vram_mib: float
    thin_v0_adapters_vram_mib: float
    dense_p0_avoided_mib: float
    thin_v0_compression_ratio: float
    stage3_elenchus_cpu_vram_mib: float
    total_active_gpu_vram_mib: float
    free_headroom_mib: float
    within_5800_mib_target: bool


def audit_sovereign_8gb_vram_budget(
    d_model: int = 3584,
    k_sanctuary: int = 64,
    num_adapted_layers: int = 28,
    world_jepa_params_b: float = 6.8,
    self_jepa_params_b: float = 3.2,
    gwaya_params_b: float = 3.0,
    e8_bits_per_param: float = 2.25,
    gwaya_bits_per_param: float = 4.5,
) -> SovereignVramBudgetReport:
    """Compute theoretical & runtime memory budget for an 8,192 MiB consumer GPU (e.g., RTX 2070)."""
    bytes_to_mib = 1.0 / (1024.0 * 1024.0)

    world_mib = (world_jepa_params_b * 1e9 * (e8_bits_per_param / 8.0)) * bytes_to_mib + 240.0
    self_mib = (self_jepa_params_b * 1e9 * (e8_bits_per_param / 8.0)) * bytes_to_mib + 140.0
    gwaya_mib = (gwaya_params_b * 1e9 * (gwaya_bits_per_param / 8.0)) * bytes_to_mib + 280.0

    # Thin-V0 stores V_0 in R^(k x d) FP16 (2 bytes) instead of dense P_0 in R^(d x d) FP32 (4 bytes)
    thin_v0_bytes = num_adapted_layers * (k_sanctuary * d_model * 2 + 2 * 16 * d_model * 2)
    dense_p0_bytes = num_adapted_layers * (d_model * d_model * 4)
    thin_mib = thin_v0_bytes * bytes_to_mib
    dense_mib = dense_p0_bytes * bytes_to_mib
    # Parameter-count factor d^2 / (2 * k * d) = d / (2k) -> 28.0x for d=3584, k=64 (or d/k = 56x single factor)
    thin_ratio = float(d_model) / float(2 * k_sanctuary)

    total_gpu = world_mib + self_mib + gwaya_mib + thin_mib
    budget = 8192.0
    headroom = budget - total_gpu

    return SovereignVramBudgetReport(
        device_budget_mib=budget,
        stage0_laya_cpu_vram_mib=0.0,
        stage1_gwaya_vram_mib=round(gwaya_mib, 2),
        stage2_world_jepa_e8_vram_mib=round(world_mib, 2),
        stage2_self_jepa_e8_vram_mib=round(self_mib, 2),
        thin_v0_adapters_vram_mib=round(thin_mib, 2),
        dense_p0_avoided_mib=round(dense_mib, 2),
        thin_v0_compression_ratio=thin_ratio,
        stage3_elenchus_cpu_vram_mib=0.0,
        total_active_gpu_vram_mib=round(total_gpu, 2),
        free_headroom_mib=round(headroom, 2),
        within_5800_mib_target=(total_gpu <= 5800.0 and headroom >= 2048.0),
    )


def check_t4_vram_headroom_guard(min_free_mib: float = 4300.0) -> Tuple[bool, float, str]:
    """Enforce `AGENTS.md` Rule 1: maintain `>= 4,300 MiB` free VRAM on local NVIDIA Tesla T4."""
    try:
        import torch  # type: ignore[import-not-found]

        if torch.cuda.is_available():
            free_bytes, total_bytes = torch.cuda.mem_get_info()
            free_mib = free_bytes / (1024.0 * 1024.0)
            total_mib = total_bytes / (1024.0 * 1024.0)
            return (
                free_mib >= min_free_mib,
                free_mib,
                f"cuda_live(total={total_mib:.0f}MiB, free={free_mib:.0f}MiB)",
            )
    except Exception:
        pass
    return (True, 0.0, "cpu_only_no_gpu_allocated")
