# Copyright (c) 2026 Xavier Callens / SocrateAI Lab / Project HiveMind. Licensed under the AGPL-3.0.
"""Milestone M2 Spectral-Normalized Bifocal World-JEPA-X & Self-JEPA Models."""

from aegis_jepa_x.models.bifocal_jepa_torch import (
    JepaBfsEvaluation,
    SpectralBifocalJepaModel,
    epps_pulley_sigreg_loss,
    spectral_norm_upper_bound,
)

__all__ = [
    "JepaBfsEvaluation",
    "SpectralBifocalJepaModel",
    "epps_pulley_sigreg_loss",
    "spectral_norm_upper_bound",
]
