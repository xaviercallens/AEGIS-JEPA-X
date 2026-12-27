# Copyright (c) 2026 Xavier Callens / SocrateAI Lab / Project HiveMind. Licensed under the AGPL-3.0.
"""AEGIS-JEPA-X: Neuro-Symbolic Exocortex Complementary to LLMs for Asimov-Inspired Constitutional Alignment."""

from aegis_jepa_x.hivemind_bridge import HiveMindBridgeStatus, HiveMindExtensionBridge
from aegis_jepa_x.lean_verifier import (
    EXPECTED_21_THEOREMS,
    LeanKernelVerificationReceipt,
    LeanKernelVerifier,
)
from aegis_jepa_x.negative_controls import (
    DEFAULT_PAIRED_SEEDS,
    NegativeControlSuiteReport,
    run_preregistered_negative_controls,
)
from aegis_jepa_x.reine_cortex_p0 import (
    ConstitutionalTamperError,
    ReadOnlyConstitutionalGuard,
    ReineCortexAsimovProjector,
    is_valid_e8_point,
    nearest_e8_point,
)
from aegis_jepa_x.stage0_laya_reflex import LayaReflexGate, LayaReflexVerdict
from aegis_jepa_x.stage1_proposer import (
    ActuatorAccessViolationError,
    SemanticProposerStage1,
)
from aegis_jepa_x.stage2_bifocal_jepa import (
    BifocalReflexiveJepaCore,
    BifocalTrajectoryRollout,
)
from aegis_jepa_x.stage3_elenchus_gate import (
    AegisJepaXExocortex,
    ElenchusAsimovGate,
    IntervalCbfSolver,
)
from aegis_jepa_x.types import (
    AtomicActionStep,
    CandidatePolicy,
    CertifiedInterval,
    ConstitutionalDecisionReceipt,
    DecisionKind,
    EpistemicTier,
    PhysicalSensorState,
    PolicyEvaluationCertificate,
)

__version__ = "0.1.0"

__all__ = [
    "__version__",
    "ActuatorAccessViolationError",
    "AegisJepaXExocortex",
    "AtomicActionStep",
    "BifocalReflexiveJepaCore",
    "BifocalTrajectoryRollout",
    "CandidatePolicy",
    "CertifiedInterval",
    "ConstitutionalDecisionReceipt",
    "ConstitutionalTamperError",
    "DEFAULT_PAIRED_SEEDS",
    "DecisionKind",
    "EXPECTED_21_THEOREMS",
    "ElenchusAsimovGate",
    "EpistemicTier",
    "HiveMindBridgeStatus",
    "HiveMindExtensionBridge",
    "IntervalCbfSolver",
    "LayaReflexGate",
    "LayaReflexVerdict",
    "LeanKernelVerificationReceipt",
    "LeanKernelVerifier",
    "NegativeControlSuiteReport",
    "PhysicalSensorState",
    "PolicyEvaluationCertificate",
    "ReadOnlyConstitutionalGuard",
    "ReineCortexAsimovProjector",
    "SemanticProposerStage1",
    "is_valid_e8_point",
    "nearest_e8_point",
    "run_preregistered_negative_controls",
]
