# Copyright (c) 2026 Xavier Callens / SocrateAI Lab / Project HiveMind. Licensed under the AGPL-3.0.
"""Tests for the Project HiveMind extension bridge and `aegis-jepa-x` CLI."""

from __future__ import annotations

import json
from pathlib import Path

import pytest

from aegis_jepa_x.cli import main as cli_main
from aegis_jepa_x.hivemind_bridge import HiveMindExtensionBridge


def test_hivemind_extension_bridge_live_or_standalone(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    # 1. Default discovery (connects to sibling /home/antigravity/xaviercallens/HiveMind when present)
    bridge = HiveMindExtensionBridge()
    status = bridge.audit_extension_bridge()
    assert status.elenchus_cross_audit_agrees
    assert len(status.bridge_receipt_sha256) == 64
    if status.hivemind_detected:
        assert status.elenchus_r64_module_loaded
        assert status.elenchus_spec_classification == "PROVEN_INVARIANT"

    # 2. Standalone sovereign fallback when HIVEMIND_ROOT is absent
    monkeypatch.setenv("HIVEMIND_ROOT", str(tmp_path / "nonexistent"))
    standalone = HiveMindExtensionBridge(hivemind_root=tmp_path / "nonexistent")
    st_status = standalone.audit_extension_bridge()
    assert st_status.elenchus_cross_audit_agrees


def test_cli_entrypoints(capsys: pytest.CaptureFixture[str]) -> None:
    rc_demo = cli_main(["demo-airlock"])
    assert rc_demo == 0
    demo_out = json.loads(capsys.readouterr().out)
    assert demo_out["decision"] == "CertifiedAction"
    assert demo_out["selected_policy_id"] == "pi_safe_vent_and_verify_evacuation"

    rc_lean = cli_main(["verify-lean", "--static-only"])
    assert rc_lean == 0
    lean_out = json.loads(capsys.readouterr().out)
    assert lean_out["static_audit"]["is_static_clean"] is True

    rc_bridge = cli_main(["audit-hivemind-bridge"])
    assert rc_bridge == 0
    bridge_out = json.loads(capsys.readouterr().out)
    assert bridge_out["elenchus_cross_audit_agrees"] is True
