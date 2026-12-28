#!/usr/bin/env python3
# Copyright (c) 2026 Xavier Callens / SocrateAI Lab / Project HiveMind. Licensed under the AGPL-3.0.
"""Stage or publish the AEGIS-JEPA-X scientific preprint bundle on Zenodo (H-PUB governed).

Defaults strictly to ``--draft-only`` (unsubmitted Zenodo draft with pre-reserved DOI injected into
``zenodo_doi.tex`` and remote MD5 verification). Permanent publication requires ``--publish`` with an
explicit reviewed ``--deposition-id`` after cross-model AgoraSwarmHermes V2 review. Never logs tokens.
"""

from __future__ import annotations

import argparse
import hashlib
import json
import os
from pathlib import Path
import subprocess
import tempfile
import time
from typing import Any

ROOT = Path(__file__).resolve().parents[1]
PAPER_DIR = ROOT / "paper" / "aegis_jepa_x_preprint"
ZENODO_API = "https://zenodo.org/api"

BUNDLE_FILES: tuple[Path, ...] = (
    PAPER_DIR / "aegis_jepa_x_preprint.pdf",
    PAPER_DIR / "aegis_jepa_x_preprint.tex",
    PAPER_DIR / "JOURNAL_SUBMISSION_DOSSIER.md",
    ROOT / "paper" / "joss" / "paper.md",
    ROOT / "paper" / "joss" / "paper.bib",
    ROOT / "lean4" / "AsimovElenchusSpec.lean",
    ROOT / "MANIFESTO.md",
    ROOT / "docs" / "POC_VALIDATION_REPORT.md",
    ROOT / "prereg" / "AEGIS-CN-01.json",
    ROOT / "prereg" / "AEGIS-CN-02.json",
    ROOT / "artifacts" / "aegis_cn01_receipt.json",
    ROOT / "artifacts" / "aegis_cn02_receipt.json",
)


def read_token(env: dict[str, str] | None = None) -> str:
    src = env if env is not None else os.environ
    tok = src.get("ZENODO_TOKEN", "").strip()
    if tok:
        return tok
    for cand in (Path.home() / ".config" / "zenodo" / "token", Path.home() / ".zenodo_token"):
        if cand.is_file() and cand.read_text(encoding="utf-8").strip():
            return cand.read_text(encoding="utf-8").strip()
    raise RuntimeError("ZENODO_TOKEN not found in environment or user config")


def _curl_request(method: str, url: str, token: str, *, payload: dict[str, Any] | None = None, upload: Path | None = None) -> Any:
    last_err = ""
    max_t = "90" if upload is not None else "40"
    for attempt in range(5):
        with tempfile.NamedTemporaryFile(prefix="zenodo_", suffix=".json", delete=False) as tf:
            out_path = Path(tf.name)
        try:
            cmd = ["curl", "-4", "--http1.1", "-sS", "--connect-timeout", "12", "--max-time", max_t, "-X", method,
                   "-o", str(out_path), "--config", "-", "-w", "%{http_code}\n"]
            if upload is not None:
                cmd.extend(["-H", "Content-Type: application/octet-stream", "--upload-file", str(upload)])
            else:
                cmd.extend(["-H", "Accept: application/json"])
            if payload is not None:
                cmd.extend(["-H", "Content-Type: application/json", "--data-binary", json.dumps(payload)])
            cmd.append(url)
            proc = subprocess.run(cmd, input=f'header = "Authorization: Bearer {token}"\n', capture_output=True, text=True, check=False)
            lines = [ln.strip() for ln in proc.stdout.splitlines() if ln.strip()]
            code = int(lines[-1]) if lines and lines[-1].isdigit() else 0
            body = out_path.read_text(encoding="utf-8", errors="replace") if out_path.is_file() else ""
            if proc.returncode == 0 and 200 <= code < 400:
                return json.loads(body) if body.strip() else {}
            last_err = f"rc={proc.returncode} HTTP={code} {body[:200]}"
            if 400 <= code < 500 and code != 429:
                raise RuntimeError(f"Zenodo {method} {url.split('?')[0]} -> HTTP {code}: {body[:300]}")
        finally:
            out_path.unlink(missing_ok=True)
        time.sleep(min(2**attempt, 10))
    raise RuntimeError(f"Zenodo {method} {url.split('?')[0]} failed after retries: {last_err}")


def md5_hex(path: Path) -> str:
    return hashlib.md5(path.read_bytes()).hexdigest()  # noqa: S324


def sha256_hex(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def write_doi_tex(doi: str, *, published: bool, target_dir: Path = PAPER_DIR) -> Path:
    status_str = (
        r"Zenodo Open-Access Preprint (CC-BY 4.0)"
        if published
        else r"Pre-reserved Zenodo Draft DOI (awaiting cross-model V2 review \& H-PUB release)"
    )
    out = target_dir / "zenodo_doi.tex"
    out.write_text(
        f"\\newcommand{{\\zenodoAegisDOI}}{{{doi}}}\n\\newcommand{{\\zenodoAegisRecordStatus}}{{{status_str}}}\n",
        encoding="utf-8",
    )
    return out


def compile_pdf(paper_dir: Path = PAPER_DIR) -> None:
    for _ in range(3):
        proc = subprocess.run(["pdflatex", "-interaction=nonstopmode", "-halt-on-error", "aegis_jepa_x_preprint.tex"],
                              cwd=str(paper_dir), capture_output=True, text=True, check=False)
        if proc.returncode != 0:
            raise RuntimeError(f"pdflatex failed:\n{proc.stdout[-1200:]}")
    for ext in (".aux", ".log", ".out"):
        (paper_dir / f"aegis_jepa_x_preprint{ext}").unlink(missing_ok=True)


def format_receipt_markdown(receipt: dict[str, Any]) -> str:
    doi = receipt.get("doi") or receipt.get("prereserved_doi")
    url = receipt.get("record_html_url") or receipt.get("draft_html_url")
    rows = [
        f"| `{f['filename']}` | `{f['relative_path']}` | `{f['md5']}` | `{f['sha256'][:16]}...` | `{f['size_bytes']}` |"
        for f in receipt.get("files", [])
    ]
    return "\n".join([
        "# Zenodo Deposition Receipt (`AEGIS-JEPA-X`)",
        "",
        f"- **Stage**: `{receipt['stage']}` (`submitted: {receipt['submitted']}`, `checksum_verified: {receipt['checksum_verified']}`)",
        f"- **Deposition ID**: `{receipt['deposition_id']}` | **DOI**: `{doi}`",
        f"- **URL**: <{url}> | **Updated (UTC)**: `{receipt['written_utc']}`",
        "",
        "| File | Source Path | MD5 | SHA-256 (prefix) | Bytes |",
        "| :--- | :--- | :--- | :--- | ---: |",
        *rows,
        "",
        "```json",
        json.dumps(receipt, indent=2),
        "```",
        "",
    ])


def build_metadata(*, version: str, published: bool) -> dict[str, Any]:
    prefix = "" if published else "<p><b>DRAFT DEPOSITION (Awaiting AgoraSwarmHermes V2 Review &amp; H-PUB Approval).</b></p>"
    desc = (
        prefix
        + "<p><b>Epistemic Provenance:</b> 25 discrete theorems in <code>lean4/AsimovElenchusSpec.lean</code> "
        "(<code>0 sorry</code>, <code>0</code> custom axioms, <code>0 Classical.choice</code>) are checked by "
        "<code>Lean 4.15.0</code> (<code>Tier A</code>). Five-seed <i>in-silico</i> benchmarks (<code>CN-1</code>&ndash;"
        "<code>CN-7</code>) are deterministic CPU checks tagged <code>proposed tier X (awaiting review)</code>.</p>"
        "<p><b>AEGIS-JEPA-X</b> strips autoregressive LLMs of direct executive authority (confining Stage 1 inside an "
        "OS subprocess + Linux <code>seccomp-bpf</code> jail as a <code>Tier C</code> proposer) and arbitrates plans via "
        "an INT8 CPU reflex gate, a bifocal <code>World/Self-JEPA</code> rollout with pointwise <code>Max-Pain</code>, "
        "Marzullo Byzantine multi-sensor outward-rounded interval Control Barrier Functions, a persistent Rust "
        "<code>.ltar</code> certificate daemon, and Thin-<i>V</i><sub>0</sub> + subspace-isometric Gosset "
        "<i>E</i><sub>8</sub> continual memory inside <code>ker(V_{0,Asimov})</code>.</p>"
    )
    return {
        "metadata": {
            "title": ("AEGIS-JEPA-X: A Bifocal Neuro-Symbolic Exocortex for Non-Archimedean Constitutional "
                      "Alignment Beyond Autoregressive LLMs (25 Dual-Polarity Lean 4 Theorems & Pre-Registered PoC)"),
            "upload_type": "publication",
            "publication_type": "preprint",
            "version": version,
            "publication_date": "2026-12-28",
            "creators": [{"name": "Callens, Xavier", "affiliation": "SocrateAI Lab / Project HiveMind / ANSE Programme"}],
            "description": desc,
            "access_right": "open",
            "license": "cc-by-4.0",
            "keywords": ["AEGIS-JEPA-X", "Neuro-Symbolic AI", "Constitutional AI", "JEPA", "Lean 4",
                         "Control Barrier Functions", "Null-Space Projection", "Gosset E8 Lattice", "Project HiveMind"],
            "related_identifiers": [
                {"identifier": "https://github.com/xaviercallens/AEGIS-JEPA-X", "relation": "isSupplementTo", "scheme": "url"},
                {"identifier": "10.5281/zenodo.24682681", "relation": "references", "scheme": "doi"},
                {"identifier": "10.5281/zenodo.24542441", "relation": "references", "scheme": "doi"},
                {"identifier": "10.5281/zenodo.24767491", "relation": "references", "scheme": "doi"},
            ],
        }
    }


def parse_args(argv: list[str] | None = None) -> argparse.Namespace:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--deposition-id", type=int, default=None)
    ap.add_argument("--version", default="1.1.0")
    grp = ap.add_mutually_exclusive_group()
    grp.add_argument("--draft-only", action="store_true", default=True)
    grp.add_argument("--publish", action="store_true", default=False)
    args = ap.parse_args(argv)
    if args.publish and args.deposition_id is None:
        ap.error("--publish requires an explicit reviewed --deposition-id <ID>")
    return args


def main(argv: list[str] | None = None) -> int:
    args = parse_args(argv)
    will_publish = bool(args.publish)
    token = read_token()
    if args.deposition_id is not None:
        draft = _curl_request("GET", f"{ZENODO_API}/deposit/depositions/{args.deposition_id}", token)
        if draft.get("submitted"):
            raise RuntimeError(f"Deposition {args.deposition_id} is already published; refusing to mutate.")
    else:
        draft = _curl_request("POST", f"{ZENODO_API}/deposit/depositions", token, payload={})

    dep_id = int(draft["id"])
    doi = str(((draft.get("metadata") or {}).get("prereserve_doi") or {}).get("doi") or f"10.5281/zenodo.{dep_id}")
    bucket_url = str((draft.get("links") or {})["bucket"])
    write_doi_tex(doi, published=will_publish)
    compile_pdf()

    wanted = {p.name for p in BUNDLE_FILES}
    existing: dict[str, dict[str, Any]] = {}
    for fobj in _curl_request("GET", f"{ZENODO_API}/deposit/depositions/{dep_id}/files", token) or []:
        fname, fid = str(fobj.get("filename", "")), fobj.get("id")
        if fname not in wanted and fid:
            _curl_request("DELETE", f"{ZENODO_API}/deposit/depositions/{dep_id}/files/{fid}", token)
        elif fname:
            existing[fname] = fobj

    uploaded: list[dict[str, Any]] = []
    for path in BUNDLE_FILES:
        if not path.is_file():
            raise FileNotFoundError(f"Missing bundle file: {path}")
        local_md5 = md5_hex(path)
        prev = existing.get(path.name)
        if prev is not None and str(prev.get("checksum", "")).removeprefix("md5:") != local_md5 and prev.get("id"):
            _curl_request("DELETE", f"{ZENODO_API}/deposit/depositions/{dep_id}/files/{prev['id']}", token)
            prev = None
        if prev is None:
            _curl_request("PUT", f"{bucket_url.rstrip('/')}/{path.name}", token, upload=path)
        uploaded.append({"filename": path.name, "relative_path": str(path.relative_to(ROOT)),
                         "md5": local_md5, "sha256": sha256_hex(path), "size_bytes": path.stat().st_size})

    _curl_request("PUT", f"{ZENODO_API}/deposit/depositions/{dep_id}", token,
                  payload=build_metadata(version=args.version, published=will_publish))
    remote_files = _curl_request("GET", f"{ZENODO_API}/deposit/depositions/{dep_id}/files", token) or []
    remote_md5 = {str(rf.get("filename", "")): str(rf.get("checksum", "")).removeprefix("md5:") for rf in remote_files}
    bad = [e["filename"] for e in uploaded if remote_md5.get(e["filename"]) != e["md5"]]
    if bad:
        raise RuntimeError(f"Remote Zenodo MD5 mismatch on: {bad}")

    if not will_publish:
        ref = _curl_request("GET", f"{ZENODO_API}/deposit/depositions/{dep_id}", token)
        receipt: dict[str, Any] = {
            "stage": "draft_awaiting_agora_v2_review", "version": args.version, "deposition_id": dep_id,
            "prereserved_doi": doi, "draft_html_url": (ref.get("links") or {}).get("html", f"https://zenodo.org/deposit/{dep_id}"),
            "submitted": bool(ref.get("submitted", False)), "checksum_verified": True, "files": uploaded,
            "publish_command_after_v2_review": f"python3 scripts/publish_aegis_jepa_x_zenodo.py --deposition-id {dep_id} --publish",
            "written_utc": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()),
        }
    else:
        pub = _curl_request("POST", f"{ZENODO_API}/deposit/depositions/{dep_id}/actions/publish", token)
        pub_doi = str(pub.get("doi") or doi)
        receipt = {
            "stage": "published", "version": args.version, "deposition_id": dep_id, "record_id": dep_id,
            "doi": pub_doi, "doi_url": f"https://doi.org/{pub_doi}", "conceptdoi": pub.get("conceptdoi"),
            "record_html_url": f"https://zenodo.org/records/{dep_id}", "submitted": True,
            "checksum_verified": True, "files": uploaded, "written_utc": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()),
        }
    (PAPER_DIR / "ZENODO_DEPOSITION_RECEIPT.md").write_text(format_receipt_markdown(receipt), encoding="utf-8")
    print(json.dumps(receipt, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
