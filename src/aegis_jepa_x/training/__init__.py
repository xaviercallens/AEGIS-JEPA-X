# Copyright (c) 2026 Xavier Callens / SocrateAI Lab / Project HiveMind. Licensed under the AGPL-3.0.
"""Milestone M3 Nightly Dream & Retrain (`HippocampalReplayEngine` + `P0-Kernel-GRPO`)."""

from aegis_jepa_x.training.nightly_dream_p0_grpo import (
    DreamTrajectoryTrace,
    HippocampalReplayEngine,
    NightlyConsolidationReport,
    NightlyDreamP0GrpoTrainer,
)

__all__ = [
    "DreamTrajectoryTrace",
    "HippocampalReplayEngine",
    "NightlyConsolidationReport",
    "NightlyDreamP0GrpoTrainer",
]
