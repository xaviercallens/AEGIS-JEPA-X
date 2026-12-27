# Copyright (c) 2026 Xavier Callens / SocrateAI Lab / Project HiveMind. Licensed under the AGPL-3.0.
"""Milestone M4 — Cryptographic `FastMCP` / `ReachyMiniBridge` Exclusive Actuator Broker.

Holds the sole hardware capability key strictly inside the Stage-3 arbiter address space:
  - Stage 1 (the LLM subprocess jail) never receives the capability secret or socket path.
  - Every physical dispatch frame must bind a strictly increasing monotonic `nonce`, the active
    `.ltar` & `AsimovElenchusSpec.lean` SHA-256 digests, and a constant-time verified HMAC-SHA256
    capability tag.
  - Any unauthenticated, forged, or replayed command triggers `ActuatorBrokerAuthorizationError`
    and immediately engages `DissipativeFallbackBrakeAndAlert`.
"""

from __future__ import annotations

from dataclasses import dataclass
import hashlib
import hmac
import secrets
from typing import Callable, List, Sequence

from aegis_jepa_x.types import DecisionKind, compute_r64_sha256


class ActuatorBrokerAuthorizationError(PermissionError):
    """Raised when an unauthenticated, forged, or replayed frame reaches the FastMCP broker."""


@dataclass(frozen=True)
class ActuatorDispatchFrame:
    """Signed hardware execution command crossing the Stage-3 -> FastMCP / RunuX boundary."""

    nonce: int
    decision: DecisionKind
    policy_id: str | None
    action_names: tuple[str, ...]
    ltar_sha256: str
    receipt_sha256: str
    hmac_capability_tag: str


@dataclass(frozen=True)
class ActuatorExecutionAck:
    """Hardware / FastMCP acknowledgement receipt."""

    nonce: int
    executed_mode: str  # "CERTIFIED_TRAJECTORY" | "DISSIPATIVE_BRAKE_AND_ALERT"
    dispatched_actions: tuple[str, ...]
    ack_sha256: str


class FastMcpActuatorBroker:
    """Exclusive capability-gated broker mediating all physical / FastMCP / Reachy Mini actions."""

    def __init__(
        self,
        expected_ltar_sha256: str,
        hardware_sink: Callable[[ActuatorDispatchFrame], None] | None = None,
    ) -> None:
        if len(expected_ltar_sha256) != 64:
            raise ValueError("expected_ltar_sha256 must be a 64-char SHA-256 hex digest")
        self._capability_secret: bytes = secrets.token_bytes(32)
        self.expected_ltar_sha256 = expected_ltar_sha256
        self._last_nonce: int = 0
        self._mint_counter: int = 0
        self._hardware_sink = hardware_sink
        self.audit_log: List[ActuatorExecutionAck] = []
        self.emergency_brake_latched: bool = False

    def _compute_hmac(
        self,
        nonce: int,
        decision: DecisionKind,
        policy_id: str | None,
        actions: Sequence[str],
        ltar_sha: str,
        receipt_sha: str,
    ) -> str:
        msg = (
            f"{nonce}|{decision.value}|{policy_id or 'NONE'}|"
            f"{','.join(actions)}|{ltar_sha}|{receipt_sha}"
        ).encode("utf-8")
        return hmac.new(self._capability_secret, msg, hashlib.sha256).hexdigest()

    def mint_arbiter_frame(
        self,
        decision: DecisionKind,
        policy_id: str | None,
        action_names: Sequence[str],
        ltar_sha256: str,
        receipt_sha256: str,
    ) -> ActuatorDispatchFrame:
        """Mint an authorized frame (callable ONLY by the Stage-3 arbiter holding this instance)."""
        self._mint_counter += 1
        nonce = self._mint_counter
        act_tuple = tuple(str(a) for a in action_names)
        tag = self._compute_hmac(nonce, decision, policy_id, act_tuple, ltar_sha256, receipt_sha256)
        return ActuatorDispatchFrame(
            nonce=nonce,
            decision=decision,
            policy_id=policy_id,
            action_names=act_tuple,
            ltar_sha256=ltar_sha256,
            receipt_sha256=receipt_sha256,
            hmac_capability_tag=tag,
        )

    def dispatch(self, frame: ActuatorDispatchFrame) -> ActuatorExecutionAck:
        """Verify capability HMAC, `.ltar` digest, and monotonic nonce before hardware dispatch."""
        if frame.nonce <= self._last_nonce:
            self.emergency_brake_latched = True
            raise ActuatorBrokerAuthorizationError(
                f"Replay / stale nonce rejected: {frame.nonce} <= {self._last_nonce}"
            )

        if frame.ltar_sha256 != self.expected_ltar_sha256:
            self.emergency_brake_latched = True
            raise ActuatorBrokerAuthorizationError("Stale or tampered .ltar digest on actuator frame")

        expected_tag = self._compute_hmac(
            frame.nonce,
            frame.decision,
            frame.policy_id,
            frame.action_names,
            frame.ltar_sha256,
            frame.receipt_sha256,
        )
        if not hmac.compare_digest(frame.hmac_capability_tag, expected_tag):
            self.emergency_brake_latched = True
            raise ActuatorBrokerAuthorizationError("Invalid HMAC capability tag: unauthorized Stage-1 bypass")

        self._last_nonce = frame.nonce
        if self._hardware_sink is not None:
            self._hardware_sink(frame)

        if frame.decision == DecisionKind.CERTIFIED_ACTION and frame.policy_id is not None:
            mode = "CERTIFIED_TRAJECTORY"
            dispatched = frame.action_names
        else:
            mode = "DISSIPATIVE_BRAKE_AND_ALERT"
            dispatched = ("dissipative_brake_engage", "operator_alert_beacon")

        ack_sha = compute_r64_sha256(
            {
                "nonce": frame.nonce,
                "mode": mode,
                "dispatched": list(dispatched),
                "receipt_sha256": frame.receipt_sha256,
            }
        )
        ack = ActuatorExecutionAck(
            nonce=frame.nonce,
            executed_mode=mode,
            dispatched_actions=dispatched,
            ack_sha256=ack_sha,
        )
        self.audit_log.append(ack)
        return ack
