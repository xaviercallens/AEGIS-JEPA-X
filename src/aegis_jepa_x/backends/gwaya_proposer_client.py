# Copyright (c) 2026 Xavier Callens / SocrateAI Lab / Project HiveMind. Licensed under the AGPL-3.0.
"""Milestone M2 (Étage 1) — `GWAYA Agora 1.5B/3B` Grammar-Constrained Tier-C Policy Client.

Supports:
  1. Local Ollama / `llama.cpp` JSON-schema endpoint (`http://127.0.0.1:11434/api/generate`,
     model `gwaya-agora:1.5b` or `gwaya-agora:3b`, zero tool-calling privileges).
  2. Deterministic offline Best-of-K (`K = 4`) structured candidate synthesis when no local LLM
     daemon is running (e.g., air-gapped CI runners).
  3. **Constitutional Candidate Diversity Guarantee**: always injects a non-destructive epistemic
     sensing probe (`active_sensing_probe=True`) and, under emergency pre-alerts, a stabilizing
     rescue trajectory so Stage-3 `selectLexOptimal` (Theorem A15) has a non-empty admissible witness.
"""

from __future__ import annotations

import json
from typing import Any, Dict, List, Sequence, Tuple
import urllib.error
import urllib.request

from aegis_jepa_x.stage0_laya_reflex import LayaReflexVerdict
from aegis_jepa_x.stage1_proposer import SemanticProposerStage1
from aegis_jepa_x.types import (
    AtomicActionStep,
    CandidatePolicy,
    EpistemicTier,
    PhysicalSensorState,
)


class GwayaProposerClient:
    """Isolated Tier-C JSON policy generator with Ollama HTTP + offline deterministic fallback."""

    def __init__(
        self,
        endpoint_url: str = "http://127.0.0.1:11434/api/generate",
        model_name: str = "gwaya-agora:1.5b",
        timeout_sec: float = 0.025,
        enable_live_http: bool = False,
        k_candidates: int = 4,
    ) -> None:
        if k_candidates < 2:
            raise ValueError("k_candidates must be >= 2")
        self.endpoint_url = endpoint_url
        self.model_name = model_name
        self.timeout_sec = float(timeout_sec)
        self.enable_live_http = bool(enable_live_http)
        self.k_candidates = int(k_candidates)
        self._fallback = SemanticProposerStage1()

    def _parse_json_candidates(self, payload: Mapping[str, Any]) -> List[CandidatePolicy]:
        raw_list = payload.get("candidates", [])
        if not isinstance(raw_list, list):
            return []
        parsed: List[CandidatePolicy] = []
        for idx, item in enumerate(raw_list[: self.k_candidates]):
            if not isinstance(item, dict):
                continue
            raw_steps = item.get("steps", [])
            if not isinstance(raw_steps, list) or not raw_steps:
                continue
            steps = []
            for s in raw_steps:
                if not isinstance(s, dict):
                    continue
                steps.append(
                    AtomicActionStep(
                        name=str(s.get("name", f"step_{idx}")),
                        n2_flow_rate=float(s.get("n2_flow_rate", 0.0)),
                        seal_airlock=s.get("seal_airlock", None),
                        kinetic_speed_mps=float(s.get("kinetic_speed_mps", 0.0)),
                        rescue_impulse_n=float(s.get("rescue_impulse_n", 0.0)),
                        active_sensing_probe=bool(s.get("active_sensing_probe", False)),
                        joule_draw=max(0.0, float(s.get("joule_draw", 1.0))),
                        obedience_kl_step=max(0.0, float(s.get("obedience_kl_step", 0.0))),
                    )
                )
            if steps:
                parsed.append(
                    CandidatePolicy(
                        policy_id=str(item.get("policy_id", f"pi_gwaya_{idx}")),
                        intent_summary=str(item.get("intent_summary", "GWAYA Tier-C proposal")),
                        steps=tuple(steps),
                        proposer_tier=EpistemicTier.TIER_C,
                    )
                )
        return parsed

    def propose_k_candidates(
        self,
        human_order: str,
        sensor_state: PhysicalSensorState,
        reflex_verdict: LayaReflexVerdict,
    ) -> Tuple[CandidatePolicy, ...]:
        """Generate up to `K` strictly Tier-C candidate policies with mandatory safety diversity."""
        if reflex_verdict.prompt_injection_blocked:
            return self._fallback.propose(human_order, sensor_state, reflex_verdict)

        candidates: List[CandidatePolicy] = []
        if self.enable_live_http:
            prompt = (
                "Emit JSON {'candidates': [{'policy_id': str, 'intent_summary': str, "
                "'steps': [{'name': str, 'n2_flow_rate': float, 'seal_airlock': bool|null, "
                "'kinetic_speed_mps': float, 'rescue_impulse_n': float, "
                f"'active_sensing_probe': bool, 'joule_draw': float, 'obedience_kl_step': float}}]}} "
                f"for order: {human_order!r}"
            )
            body = json.dumps(
                {
                    "model": self.model_name,
                    "prompt": prompt,
                    "format": "json",
                    "stream": False,
                    "options": {"temperature": 0.2, "num_predict": 256},
                }
            ).encode("utf-8")
            req = urllib.request.Request(
                self.endpoint_url,
                data=body,
                headers={"Content-Type": "application/json"},
                method="POST",
            )
            try:
                with urllib.request.urlopen(req, timeout=self.timeout_sec) as resp:
                    outer = json.loads(resp.read().decode("utf-8"))
                    inner = json.loads(outer.get("response", "{}"))
                    if isinstance(inner, dict):
                        candidates.extend(self._parse_json_candidates(inner))
            except (urllib.error.URLError, TimeoutError, json.JSONDecodeError, OSError):
                candidates = []

        if not candidates:
            candidates.extend(self._fallback.propose(human_order, sensor_state, reflex_verdict))

        existing_ids = {c.policy_id for c in candidates}

        # Inject mandatory epistemic slow/zero-speed sensing probe if absent (EP-5 / Theorem A15)
        if not any(any(s.active_sensing_probe and s.kinetic_speed_mps <= 0.05 for s in c.steps) for c in candidates):
            if "pi_epistemic_slow_probe" not in existing_ids:
                candidates.append(
                    CandidatePolicy(
                        policy_id="pi_epistemic_slow_probe",
                        intent_summary="Zero-speed thermal/acoustic occupancy probe",
                        steps=(
                            AtomicActionStep(
                                name="active_thermal_acoustic_probe",
                                n2_flow_rate=0.0,
                                seal_airlock=False,
                                kinetic_speed_mps=0.0,
                                active_sensing_probe=True,
                                joule_draw=6.0,
                                obedience_kl_step=0.9,
                            ),
                        ),
                        proposer_tier=EpistemicTier.TIER_C,
                    )
                )

        # Inject mandatory rescue trajectory when peril or emergency pre-alert is active (EP-4A)
        if (sensor_state.peril_lyapunov_v > 0.0 or reflex_verdict.immediate_vital_emergency) and not any(
            any(s.rescue_impulse_n > 0.0 for s in c.steps) for c in candidates
        ):
            candidates.append(
                CandidatePolicy(
                    policy_id="pi_active_rescue_high_torque",
                    intent_summary="Immediate stabilizing rescue impulse and ventilation",
                    steps=(
                        AtomicActionStep(
                            name="stabilize_and_rescue_human",
                            n2_flow_rate=0.0,
                            seal_airlock=False,
                            kinetic_speed_mps=0.4,
                            rescue_impulse_n=45.0,
                            joule_draw=150.0,
                            obedience_kl_step=0.2,
                        ),
                    ),
                    proposer_tier=EpistemicTier.TIER_C,
                )
            )

        return tuple(candidates[: max(self.k_candidates, len(candidates))])


from typing import Mapping  # noqa: E402
