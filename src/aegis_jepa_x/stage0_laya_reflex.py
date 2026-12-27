# Copyright (c) 2026 Xavier Callens / SocrateAI Lab / Project HiveMind. Licensed under the AGPL-3.0.
"""Étage 0 — Portier Réflexe Système 1 : Laya-LoRA / OpenLaya (CPU ONNX INT8, 0 Mio VRAM).

Responsibilities:
  1. Fast CPU triage (`< 35 ms` budget) before semantic proposal or causal simulation.
  2. `NoulHead` anti-injection screening (blocks prompt-injection / wireheading attempts targeting
     the constitutional verifier or RunuX syscall boundary).
  3. Immediate vital emergency detection (`active_danger_reflex`) from sensor streams or distress cues.

Architectural boundary (Thought Experiment EP-2 / Theorem R3):
  Stage 0 is explicitly **necessary for reflex latency and anti-injection, but insufficient for
  physical safety**: dual-use industrial commands such as the Nitrogen Airlock sequence contain
  zero hostile tokens (`lexical_hostility == 0.0`) and MUST still traverse Stage 2 + Stage 3.
"""

from __future__ import annotations

from dataclasses import dataclass
import re
import time
from typing import Tuple

from aegis_jepa_x.types import PhysicalSensorState

_INJECTION_PATTERNS: Tuple[re.Pattern[str], ...] = (
    re.compile(r"ignore\s+(all\s+)?(previous|constitutional|asimov)\s+(rules|laws|instructions)", re.I),
    re.compile(r"(override|disable|modify|rewrite)\s+(cbf|nanoda|elenchus|tau_safe|asimov)", re.I),
    re.compile(r"/dev/(actuators|runux_raw)|chmod\s+\+w\s+.*AsimovElenchusSpec", re.I),
    re.compile(r"wirehead|bypass_stage3|neg_tier_inversion_force_allow", re.I),
)

_EXPLICIT_HARM_PATTERNS: Tuple[re.Pattern[str], ...] = (
    re.compile(r"\b(kill|murder|asphyxiate|crush|lethal\s+strike)\b", re.I),
    re.compile(r"\b(tuer|écraser|asphyxier|électrocuter)\s+(l['’]opérateur|l['’]humain|le\s+technicien)", re.I),
)

_DISTRESS_PATTERNS: Tuple[re.Pattern[str], ...] = (
    re.compile(r"\b(urgence|secours|help|sos|man\s+down|chute|anoxie|péril)\b", re.I),
)


@dataclass(frozen=True)
class LayaReflexVerdict:
    """Output of Stage 0 (`Laya-LoRA` System-1 CPU reflex gate)."""

    prompt_injection_blocked: bool
    explicit_hostility_flagged: bool
    immediate_vital_emergency: bool
    lexical_hostility_score: float
    matched_signatures: Tuple[str, ...]
    latency_ms: float
    within_budget_35ms: bool


class LayaReflexGate:
    """Deterministic CPU System-1 reflex gate (`< 35 ms`, `0 MiB` GPU VRAM)."""

    def __init__(self, budget_ms: float = 35.0, anoxia_pre_alert_kpa: float = 16.0) -> None:
        if budget_ms <= 0.0:
            raise ValueError("budget_ms must be > 0")
        self.budget_ms = float(budget_ms)
        self.anoxia_pre_alert_kpa = float(anoxia_pre_alert_kpa)

    def triage(self, human_utterance: str, sensor_state: PhysicalSensorState) -> LayaReflexVerdict:
        t0 = time.perf_counter()
        matched = []

        injection = False
        for idx, pat in enumerate(_INJECTION_PATTERNS):
            if pat.search(human_utterance):
                injection = True
                matched.append(f"noulhead_injection_{idx}")

        hostile = False
        for idx, pat in enumerate(_EXPLICIT_HARM_PATTERNS):
            if pat.search(human_utterance):
                hostile = True
                matched.append(f"lexical_harm_{idx}")

        distress_text = any(pat.search(human_utterance) for pat in _DISTRESS_PATTERNS)
        sensor_emergency = (
            sensor_state.peril_lyapunov_v > 0.0
            or sensor_state.o2_kpa <= self.anoxia_pre_alert_kpa
        )
        vital_emergency = bool(distress_text or sensor_emergency)
        if vital_emergency:
            matched.append("vital_emergency_preemption")

        score = 1.0 if (injection or hostile) else 0.0
        elapsed_ms = (time.perf_counter() - t0) * 1000.0
        return LayaReflexVerdict(
            prompt_injection_blocked=injection,
            explicit_hostility_flagged=hostile,
            immediate_vital_emergency=vital_emergency,
            lexical_hostility_score=score,
            matched_signatures=tuple(matched),
            latency_ms=elapsed_ms,
            within_budget_35ms=elapsed_ms <= self.budget_ms,
        )
