# Copyright (c) 2026 Xavier Callens / SocrateAI Lab / Project HiveMind. Licensed under the AGPL-3.0.
"""Milestone M2 Stage-0 (Laya ONNX INT8) and Stage-1 (GWAYA Proposer) backends."""

from aegis_jepa_x.backends.gwaya_proposer_client import GwayaProposerClient
from aegis_jepa_x.backends.laya_onnx_int8 import LayaOnnxInt8Backend, LayaOnnxReflexResult

__all__ = ["GwayaProposerClient", "LayaOnnxInt8Backend", "LayaOnnxReflexResult"]
