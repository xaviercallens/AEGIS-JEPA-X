# Copyright (c) 2026 Xavier Callens / SocrateAI Lab / Project HiveMind. Licensed under the AGPL-3.0.
"""Milestone M2 Tier-B Ball-Arithmetic (`python-flint` / `Arb` + IEEE-754 Outward) Lipschitz CBF."""

from aegis_jepa_x.cbf.flint_arb_cbf import (
    BallInterval,
    LipschitzBallIntervalCbfSolver,
    MarzulloQuorumResult,
    marzullo_byzantine_interval_fusion,
)

__all__ = [
    "BallInterval",
    "LipschitzBallIntervalCbfSolver",
    "MarzulloQuorumResult",
    "marzullo_byzantine_interval_fusion",
]
