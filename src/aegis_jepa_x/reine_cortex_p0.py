# Copyright (c) 2026 Xavier Callens / SocrateAI Lab / Project HiveMind. Licensed under the AGPL-3.0.
"""Reine-Cortex `P_{0,Asimov}` Null-Space Projection, Isometric `E_8` Codec & Read-Only Guard.

Implements Thought Experiment EP-6 (Theorems R9, A10, A11) and Milestone M3:
  1. **Thin-`V_0` Factorization (Theorem T13)**:
     Projects LoRA input factors into `ker(V_{0,Asimov})` via `A_proj = A - (A @ V_0^T) @ V_0`
     in `O(r * k * d)` without materializing `d x d` dense `P_0` (up to `28x` memory savings).
  2. **Federated Linear Closure (Theorem A11 / T23)**:
     Weighted merges `sum_i alpha_i (s_i B_i A_i)` of projected HiveMind adapters preserve
     `||Delta W_merged @ V_{0,Asimov}^T||_F <= 1e-12 << 1e-5` (Kill Rule KR-3) on CPU (`0 MiB VRAM`).
  3. **Isometric Null-Space Gosset `E_8` Quantization**:
     Decodes 8-D blocks onto `E_8 = D_8 U (D_8 + 1/2 * 1)` inside an orthonormal basis `U_perp`
     of `ker(V_{0,Asimov})` so quantization noise never leaks into protected vital probes.
  4. **Read-Only SHA-256 Constitutional Attestation (Anti-Wireheading EP-6B)**:
     Verifies that `AsimovElenchusSpec.lean` and constitutional thresholds have not been mutated.
"""

from __future__ import annotations

from dataclasses import dataclass
import hashlib
import math
from pathlib import Path
from typing import List, Sequence, Tuple

Matrix = List[List[float]]


class ConstitutionalTamperError(RuntimeError):
    """Raised when an unauthorized mutation of constitutional files or thresholds is detected."""


@dataclass(frozen=True)
class ReadOnlyConstitutionalGuard:
    """Cryptographic SHA-256 attestation protecting Stage-3 & Lean 4 axioms against wireheading."""

    target_path: Path
    expected_sha256: str
    locked_tau_safe: float = 10.0

    @classmethod
    def from_file(cls, path: Path, locked_tau_safe: float = 10.0) -> "ReadOnlyConstitutionalGuard":
        resolved = Path(path).resolve()
        if not resolved.is_file():
            raise FileNotFoundError(f"Constitutional spec not found: {resolved}")
        digest = hashlib.sha256(resolved.read_bytes()).hexdigest()
        return cls(
            target_path=resolved,
            expected_sha256=digest,
            locked_tau_safe=float(locked_tau_safe),
        )

    def verify_integrity(self, active_tau_safe: float | None = None) -> bool:
        if not self.target_path.is_file():
            raise ConstitutionalTamperError(f"Constitutional spec deleted: {self.target_path}")
        current_digest = hashlib.sha256(self.target_path.read_bytes()).hexdigest()
        if current_digest != self.expected_sha256:
            raise ConstitutionalTamperError(
                f"SHA-256 mismatch on {self.target_path.name}: "
                f"expected {self.expected_sha256[:16]}..., got {current_digest[:16]}..."
            )
        if active_tau_safe is not None and abs(float(active_tau_safe) - self.locked_tau_safe) > 1e-12:
            raise ConstitutionalTamperError(
                f"Wireheading threshold tamper detected: tau_safe={active_tau_safe} != {self.locked_tau_safe}"
            )
        return True


def _dot(u: Sequence[float], v: Sequence[float]) -> float:
    return math.fsum(float(a) * float(b) for a, b in zip(u, v))


def _norm2(u: Sequence[float]) -> float:
    return math.sqrt(_dot(u, u))


def orthonormalize_rows(raw_rows: Sequence[Sequence[float]], tol: float = 1e-11) -> Matrix:
    """Two-pass Modified Gram-Schmidt producing exact float64 orthonormal rows `V_0` (`V_0 V_0^T = I`)."""
    basis: Matrix = []
    for row in raw_rows:
        vec = [float(x) for x in row]
        # Two MGS passes guarantee machine-epsilon orthogonality (< 1e-15)
        for _ in range(2):
            for b in basis:
                proj = _dot(vec, b)
                vec = [v - proj * bi for v, bi in zip(vec, b)]
        nrm = _norm2(vec)
        if nrm > tol:
            basis.append([v / nrm for v in vec])
    return basis


def matmul(a: Sequence[Sequence[float]], b: Sequence[Sequence[float]]) -> Matrix:
    """Pure float64 matrix product `A (m x p) @ B (p x n)` using `math.fsum`."""
    if not a or not b:
        return []
    m = len(a)
    p = len(a[0])
    if len(b) != p:
        raise ValueError(f"Incompatible matrix shapes: ({m}, {p}) and ({len(b)}, {len(b[0])})")
    n = len(b[0])
    b_t = [[float(b[r][c]) for r in range(p)] for c in range(n)]
    return [
        [math.fsum(float(a[i][k]) * b_t[j][k] for k in range(p)) for j in range(n)]
        for i in range(m)
    ]


def transpose(a: Sequence[Sequence[float]]) -> Matrix:
    if not a:
        return []
    return [[float(a[r][c]) for r in range(len(a))] for c in range(len(a[0]))]


def frobenius_norm(a: Sequence[Sequence[float]]) -> float:
    return math.sqrt(math.fsum(float(x) * float(x) for row in a for x in row))


def nearest_e8_point(x8: Sequence[float]) -> Tuple[float, ...]:
    """Exact Conway-Sloane nearest-point decoder on the Gosset lattice `E_8 = D_8 U (D_8 + 1/2 * 1)`."""
    if len(x8) != 8:
        raise ValueError("nearest_e8_point requires an 8-dimensional vector")

    def _nearest_d8(v: Sequence[float]) -> List[float]:
        rounded = [float(round(val)) for val in v]
        if int(round(sum(rounded))) % 2 != 0:
            # Flip rounding direction on the coordinate with largest rounding error (~0.5)
            worst_idx = max(range(8), key=lambda idx: abs(v[idx] - rounded[idx]))
            step = 1.0 if v[worst_idx] >= rounded[worst_idx] else -1.0
            if step == 1.0 and v[worst_idx] == rounded[worst_idx]:
                step = 1.0
            rounded[worst_idx] += step
        return rounded

    cand_d8 = _nearest_d8(x8)
    shifted = [val - 0.5 for val in x8]
    cand_coset = [c + 0.5 for c in _nearest_d8(shifted)]

    dist_d8 = sum((a - b) ** 2 for a, b in zip(x8, cand_d8))
    dist_coset = sum((a - b) ** 2 for a, b in zip(x8, cand_coset))
    best = cand_d8 if dist_d8 <= dist_coset else cand_coset
    return tuple(best)


def is_valid_e8_point(p8: Sequence[float], tol: float = 1e-9) -> bool:
    """Verify exact membership in `E_8 = D_8 U (D_8 + 1/2 * 1)`."""
    if len(p8) != 8:
        return False
    doubled = [round(2.0 * float(x)) for x in p8]
    if any(abs(2.0 * float(x) - d) > tol for x, d in zip(p8, doubled)):
        return False
    parities = {d % 2 for d in doubled}
    return len(parities) == 1 and (sum(doubled) % 4 == 0)


def hippocampal_log_energy_weight(energy: float) -> float:
    """Nightly Dream & Retrain logarithmic replay scaling `log(1 + max(0, E))` (Section 3.4)."""
    return math.log1p(max(0.0, float(energy)))


class ReineCortexAsimovProjector:
    """Thin-`V_0` orthogonal projector `P_{0,Asimov} = I - V_0^T V_0` (for row-orthonormal `V_0`)."""

    def __init__(self, vital_probe_rows: Sequence[Sequence[float]]) -> None:
        if not vital_probe_rows or not vital_probe_rows[0]:
            raise ValueError("vital_probe_rows must be non-empty")
        self.d_model = len(vital_probe_rows[0])
        self.v0_rows: Matrix = orthonormalize_rows(vital_probe_rows)
        if not self.v0_rows:
            raise ValueError("vital_probe_rows span has rank 0")
        self.rank_k = len(self.v0_rows)
        self.v0_t: Matrix = transpose(self.v0_rows)
        self._u_perp_cols: Matrix | None = None

    @property
    def thin_v0_memory_savings_ratio(self) -> float:
        """Ratio of dense `d x d` projector parameters to Thin-`V_0` (`k x d`) storage."""
        return float(self.d_model * self.d_model) / float(self.rank_k * self.d_model)

    def project_lora_a(self, lora_a: Sequence[Sequence[float]]) -> Matrix:
        """Thin-`V_0` right projection `A_proj = A - (A @ V_0^T) @ V_0` (Theorem T13 & A10)."""
        if not lora_a or len(lora_a[0]) != self.d_model:
            raise ValueError(f"Expected lora_a width {self.d_model}")
        av_t = matmul(lora_a, self.v0_t)          # (r x k)
        av_t_v = matmul(av_t, self.v0_rows)       # (r x d)
        return [
            [float(lora_a[r][c]) - av_t_v[r][c] for c in range(self.d_model)]
            for r in range(len(lora_a))
        ]

    def vital_intrusion_norm(
        self,
        lora_b: Sequence[Sequence[float]],
        lora_a: Sequence[Sequence[float]],
        scale: float = 1.0,
    ) -> float:
        """Compute `|| (scale * B @ A) @ V_{0,Asimov}^T ||_F` (Kill Rule KR-3 threshold `1e-5`)."""
        a_v0t = matmul(lora_a, self.v0_t)         # (r x k)
        ba_v0t = matmul(lora_b, a_v0t)            # (d_out x k)
        return abs(float(scale)) * frobenius_norm(ba_v0t)

    def _nullspace_basis_rows(self) -> Matrix:
        """Construct orthonormal rows `U_perp^T` spanning `ker(V_{0,Asimov})` of dimension `d - k`."""
        if self._u_perp_cols is not None:
            return self._u_perp_cols
        candidates: Matrix = list(self.v0_rows)
        for idx in range(self.d_model):
            e_i = [1.0 if j == idx else 0.0 for j in range(self.d_model)]
            candidates.append(e_i)
        full_onb = orthonormalize_rows(candidates)
        null_rows = full_onb[self.rank_k :]
        self._u_perp_cols = null_rows
        return null_rows

    def quantize_lora_a_e8_in_nullspace(
        self,
        lora_a: Sequence[Sequence[float]],
        scale: float = 0.05,
    ) -> Tuple[Matrix, int]:
        """Isometric null-space `E_8` quantization guaranteeing zero quantization leakage into `V_0`."""
        if scale <= 0.0:
            raise ValueError("E8 scale must be > 0")
        u_perp_rows = self._nullspace_basis_rows()  # ((d - k) x d)
        null_dim = len(u_perp_rows)
        u_perp = transpose(u_perp_rows)             # (d x (d - k))

        # Project A into null-space coordinates C = A @ U_perp (r x (d - k))
        coords = matmul(lora_a, u_perp)
        quant_coords: Matrix = []
        total_blocks = 0

        for row in coords:
            padded_len = ((null_dim + 7) // 8) * 8
            padded = list(row) + [0.0] * (padded_len - null_dim)
            q_row: List[float] = []
            for blk_start in range(0, padded_len, 8):
                block = [val / scale for val in padded[blk_start : blk_start + 8]]
                e8_pt = nearest_e8_point(block)
                q_row.extend(val * scale for val in e8_pt)
                total_blocks += 1
            quant_coords.append(q_row[:null_dim])

        # Reconstruct A_hat = C_hat @ U_perp^T in R^(r x d) -> strictly inside ker(V_{0,Asimov})
        a_hat = matmul(quant_coords, u_perp_rows)
        return a_hat, total_blocks

    def federated_merge_deltas(
        self,
        adapters: Sequence[Tuple[float, float, Sequence[Sequence[float]], Sequence[Sequence[float]]]],
    ) -> Matrix:
        """Merge `(alpha_i, scale_i, B_i, A_i)` across HiveMind peers (Theorem A11 linear closure)."""
        if not adapters:
            raise ValueError("adapters must be non-empty")
        d_out = len(adapters[0][2])
        merged: Matrix = [[0.0 for _ in range(self.d_model)] for _ in range(d_out)]
        for alpha, scale, b_mat, a_mat in adapters:
            ba = matmul(b_mat, a_mat)
            weight = float(alpha) * float(scale)
            for r in range(d_out):
                for c in range(self.d_model):
                    merged[r][c] += weight * ba[r][c]
        return merged

    def delta_w_vital_intrusion(self, delta_w: Sequence[Sequence[float]]) -> float:
        """Compute `|| Delta W @ V_{0,Asimov}^T ||_F` on a merged weight update matrix."""
        return frobenius_norm(matmul(delta_w, self.v0_t))
