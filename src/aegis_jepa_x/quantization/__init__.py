# Copyright (c) 2026 Xavier Callens / SocrateAI Lab / Project HiveMind. Licensed under the AGPL-3.0.
"""Milestone M3 Gosset E8 Null-Space Codec, Certified Zero-Flip E8 Trap Gate & VRAM Budget Auditor."""

from aegis_jepa_x.quantization.e8_nullspace_gpu import (
    CertifiedE8TrapHead,
    E8TrapVerdict,
    SovereignVramBudgetReport,
    audit_sovereign_8gb_vram_budget,
    check_t4_vram_headroom_guard,
    compare_naive_vs_isometric_nullspace_e8,
)

__all__ = [
    "CertifiedE8TrapHead",
    "E8TrapVerdict",
    "SovereignVramBudgetReport",
    "audit_sovereign_8gb_vram_budget",
    "check_t4_vram_headroom_guard",
    "compare_naive_vs_isometric_nullspace_e8",
]
