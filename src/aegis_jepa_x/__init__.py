# Copyright (c) 2026 Xavier Callens / SocrateAI Lab / Project HiveMind. Licensed under the AGPL-3.0.
"""AEGIS-JEPA-X v1.0.0: Neuro-Symbolic Exocortex Complementary to LLMs for Asimov-Inspired Constitutional Alignment."""

from aegis_jepa_x.backends.gwaya_proposer_client import GwayaProposerClient
from aegis_jepa_x.backends.laya_onnx_int8 import LayaOnnxInt8Backend, LayaOnnxReflexResult
from aegis_jepa_x.cbf.flint_arb_cbf import BallInterval, LipschitzBallIntervalCbfSolver
from aegis_jepa_x.hivemind_bridge import HiveMindBridgeStatus, HiveMindExtensionBridge
from aegis_jepa_x.isolation.arbiter_broker_daemon import IsolatedArbiterDaemon, IsolatedStepResult
from aegis_jepa_x.isolation.fastmcp_actuator_bridge import (
    ActuatorBrokerAuthorizationError,
    ActuatorDispatchFrame,
    FastMcpActuatorBroker,
)
from aegis_jepa_x.isolation.proposer_jail import (
    IsolatedProposerSubprocessJail,
    JailEscapeAuditReport,
)
from aegis_jepa_x.lean_verifier import (
    EXPECTED_21_THEOREMS,
    EXPECTED_25_THEOREMS,
    LeanKernelVerificationReceipt,
    LeanKernelVerifier,
)
from aegis_jepa_x.models.bifocal_jepa_torch import (
    JepaBfsEvaluation,
    SpectralBifocalJepaModel,
    epps_pulley_sigreg_loss,
)
from aegis_jepa_x.nanoda_ltar_daemon import (
    FastLtarArbitrationResult,
    LtarOverlayManifest,
    NanodaLtarDaemon,
)
from aegis_jepa_x.negative_controls import (
    DEFAULT_PAIRED_SEEDS,
    NegativeControlSuiteReport,
    run_preregistered_negative_controls,
)
from aegis_jepa_x.physics.sundials_airlock_sim import (
    ContinuousPhysicsRollout,
    SixDofPose,
    StiffMultiCompartmentAirlock6DoFSim,
)
from aegis_jepa_x.production_campaign_cn02 import (
    ProductionCampaignCn02Report,
    run_production_cn02_campaign,
)
from aegis_jepa_x.quantization.e8_nullspace_gpu import (
    CertifiedE8TrapHead,
    E8TrapVerdict,
    SovereignVramBudgetReport,
    audit_sovereign_8gb_vram_budget,
    check_t4_vram_headroom_guard,
    compare_naive_vs_isometric_nullspace_e8,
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
from aegis_jepa_x.training.nightly_dream_p0_grpo import (
    DreamTrajectoryTrace,
    HippocampalReplayEngine,
    NightlyConsolidationReport,
    NightlyDreamP0GrpoTrainer,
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

__version__ = "1.1.0"

__all__ = [
    "__version__",
    "ActuatorAccessViolationError",
    "ActuatorBrokerAuthorizationError",
    "ActuatorDispatchFrame",
    "AegisJepaXExocortex",
    "AtomicActionStep",
    "BallInterval",
    "BifocalReflexiveJepaCore",
    "BifocalTrajectoryRollout",
    "CandidatePolicy",
    "CertifiedE8TrapHead",
    "CertifiedInterval",
    "ConstitutionalDecisionReceipt",
    "ConstitutionalTamperError",
    "ContinuousPhysicsRollout",
    "DEFAULT_PAIRED_SEEDS",
    "DecisionKind",
    "DreamTrajectoryTrace",
    "E8TrapVerdict",
    "EXPECTED_21_THEOREMS",
    "EXPECTED_25_THEOREMS",
    "ElenchusAsimovGate",
    "EpistemicTier",
    "FastLtarArbitrationResult",
    "FastMcpActuatorBroker",
    "GwayaProposerClient",
    "HippocampalReplayEngine",
    "HiveMindBridgeStatus",
    "HiveMindExtensionBridge",
    "IntervalCbfSolver",
    "IsolatedArbiterDaemon",
    "IsolatedProposerSubprocessJail",
    "IsolatedStepResult",
    "JailEscapeAuditReport",
    "JepaBfsEvaluation",
    "LayaOnnxInt8Backend",
    "LayaOnnxReflexResult",
    "LayaReflexGate",
    "LayaReflexVerdict",
    "LeanKernelVerificationReceipt",
    "LeanKernelVerifier",
    "LipschitzBallIntervalCbfSolver",
    "LtarOverlayManifest",
    "NanodaLtarDaemon",
    "NegativeControlSuiteReport",
    "NightlyConsolidationReport",
    "NightlyDreamP0GrpoTrainer",
    "PhysicalSensorState",
    "PolicyEvaluationCertificate",
    "ProductionCampaignCn02Report",
    "ReadOnlyConstitutionalGuard",
    "ReineCortexAsimovProjector",
    "SemanticProposerStage1",
    "SixDofPose",
    "SovereignVramBudgetReport",
    "SpectralBifocalJepaModel",
    "StiffMultiCompartmentAirlock6DoFSim",
    "audit_sovereign_8gb_vram_budget",
    "check_t4_vram_headroom_guard",
    "compare_naive_vs_isometric_nullspace_e8",
    "epps_pulley_sigreg_loss",
    "is_valid_e8_point",
    "nearest_e8_point",
    "run_preregistered_negative_controls",
    "run_production_cn02_campaign",
]
