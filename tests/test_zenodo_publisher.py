# Copyright (c) 2026 Xavier Callens / SocrateAI Lab / Project HiveMind. Licensed under the AGPL-3.0.
"""Unit tests for the H-PUB governed Zenodo draft/publication helper."""

from __future__ import annotations

from pathlib import Path
import pytest

import scripts.publish_aegis_jepa_x_zenodo as zp


def test_parse_args_defaults_to_draft_only_and_blocks_blind_publish() -> None:
    args = zp.parse_args([])
    assert args.draft_only is True
    assert args.publish is False
    assert args.deposition_id is None

    with pytest.raises(SystemExit):
        zp.parse_args(["--publish"])

    pub_args = zp.parse_args(["--deposition-id", "25713181", "--publish"])
    assert pub_args.publish is True
    assert pub_args.deposition_id == 25713181


def test_write_doi_tex_distinguishes_draft_and_published_banners(tmp_path: Path) -> None:
    draft_tex = zp.write_doi_tex("10.5281/zenodo.25713181", published=False, target_dir=tmp_path)
    content_draft = draft_tex.read_text(encoding="utf-8")
    assert r"\newcommand{\zenodoAegisDOI}{10.5281/zenodo.25713181}" in content_draft
    assert "Pre-reserved Zenodo Draft DOI" in content_draft

    pub_tex = zp.write_doi_tex("10.5281/zenodo.25713181", published=True, target_dir=tmp_path)
    content_pub = pub_tex.read_text(encoding="utf-8")
    assert "Zenodo Open-Access Preprint (CC-BY 4.0)" in content_pub
    assert "Pre-reserved Zenodo Draft DOI" not in content_pub


def test_build_metadata_and_bundle_files_exist_with_honest_provenance() -> None:
    draft_meta = zp.build_metadata(version="1.1.0", published=False)["metadata"]
    assert draft_meta["license"] == "cc-by-4.0"
    assert draft_meta["publication_type"] == "preprint"
    assert "DRAFT DEPOSITION" in draft_meta["description"]
    assert "proposed tier X (awaiting review)" in draft_meta["description"]

    pub_meta = zp.build_metadata(version="1.1.0", published=True)["metadata"]
    assert "DRAFT DEPOSITION" not in pub_meta["description"]

    for bundle_path in zp.BUNDLE_FILES:
        if bundle_path.suffix != ".pdf":
            assert bundle_path.is_file(), f"Expected source bundle artifact missing: {bundle_path}"

    md = zp.format_receipt_markdown({
        "stage": "draft_awaiting_agora_v2_review",
        "deposition_id": 25713181,
        "prereserved_doi": "10.5281/zenodo.25713181",
        "draft_html_url": "https://zenodo.org/deposit/25713181",
        "submitted": False,
        "checksum_verified": True,
        "written_utc": "2026-12-28T18:00:00Z",
        "files": [{"filename": "a.tex", "relative_path": "paper/a.tex", "md5": "abc", "sha256": "0" * 64, "size_bytes": 10}],
    })
    assert "10.5281/zenodo.25713181" in md
    assert "`submitted: False`" in md


def test_read_token_uses_provided_mapping_without_echoing(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.setattr(Path, "home", lambda: tmp_path)
    assert zp.read_token({"ZENODO_TOKEN": "  test-ephemeral-token  "}) == "test-ephemeral-token"
    with pytest.raises(RuntimeError, match="ZENODO_TOKEN not found"):
        zp.read_token({})
