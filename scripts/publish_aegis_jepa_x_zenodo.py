#!/usr/bin/env python3
# Copyright (c) 2026 Xavier Callens / SocrateAI Lab / Project HiveMind. Licensed under the AGPL-3.0.
"""Stage or publish the AEGIS-JEPA-X scientific preprint and reproducibility bundle on Zenodo.

Governance & H-PUB Safety:
- Defaults strictly to ``--draft-only`` (creates or updates an unsubmitted Zenodo draft deposition,
  extracts the pre-reserved DOI into ``paper/aegis_jepa_x_preprint/zenodo_doi.tex``, recompiles the PDF
  twice with ``pdflatex``, uploads all artifacts, verifies MD5 checksums, and writes a draft receipt).
- Permanent publication (``POST /api/deposit/depositions/<id>/actions/publish``) ONLY runs when
  ``--publish`` is explicitly passed AFTER cross-model V2 review on ``AgoraSwarmHermes`` and owner
  ``H-PUB`` approval.
- Never logs, prints, or persists ``ZENODO_TOKEN``.
"""

from __future__ import annotations

import argparse
import hashlib
import json
import os
from pathlib import Path
import subprocess
import sys
import time
from typing import Any
import urllib.error
import urllib.request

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


def read_token() -> str:
    tok = os.environ.get("ZENODO_TOKEN", "").strip()
    if tok:
        return tok
    for cand in (
        Path.home() / ".config" / "zenodo" / "token",
        Path.home() / ".zenodo_token",
    ):
        if cand.is_file():
            val = cand.read_text(encoding="utf-8").strip()
            if val:
                return val
    raise RuntimeError("ZENODO_TOKEN not found in environment or ~/.config/zenodo/token")


def api_json(
    method: str,
    url: str,
    token: str,
    payload: dict[str, Any] | None = None,
) -> Any:
    import tempfile

    last_err = ""
    for attempt in range(5):
        with tempfile.NamedTemporaryFile(prefix="zenodo_resp_", suffix=".json", delete=False) as tf:
            out_path = Path(tf.name)
        try:
            cmd = [
                "curl",
                "-4",
                "--http1.1",
                "-sS",
                "--connect-timeout",
                "12",
                "--max-time",
                "35",
                "-X",
                method,
                "-H",
                "Accept: application/json",
                "-o",
                str(out_path),
                "--config",
                "-",
                "-w",
                "%{http_code}\n",
            ]
            if payload is not None:
                cmd.extend(["-H", "Content-Type: application/json", "--data-binary", json.dumps(payload)])
            cmd.append(url)
            curl_cfg = f'header = "Authorization: Bearer {token}"\n'
            proc = subprocess.run(cmd, input=curl_cfg, capture_output=True, text=True, check=False)
            lines = [ln.strip() for ln in proc.stdout.splitlines() if ln.strip()]
            code = int(lines[-1]) if lines and lines[-1].isdigit() else 0
            body = out_path.read_text(encoding="utf-8", errors="replace") if out_path.is_file() else ""
            if proc.returncode == 0 and 200 <= code < 400:
                return json.loads(body) if body.strip() else {}
            last_err = f"rc={proc.returncode} HTTP={code} {body[:240]} {proc.stderr[:160]}"
            if 400 <= code < 500 and code != 429:
                raise RuntimeError(f"Zenodo {method} {url.split('?')[0]} -> HTTP {code}: {body[:400]}")
        finally:
            out_path.unlink(missing_ok=True)
        time.sleep(min(2 ** attempt, 10))
    raise RuntimeError(f"Zenodo {method} {url.split('?')[0]} failed after retries: {last_err}")


def put_file(bucket_url: str, path: Path, token: str) -> dict[str, Any]:
    import tempfile

    url = f"{bucket_url.rstrip('/')}/{path.name}"
    last_err = ""
    for attempt in range(5):
        with tempfile.NamedTemporaryFile(prefix="zenodo_put_", suffix=".json", delete=False) as tf:
            out_path = Path(tf.name)
        try:
            cmd = [
                "curl",
                "-4",
                "--http1.1",
                "-sS",
                "--connect-timeout",
                "12",
                "--max-time",
                "75",
                "-X",
                "PUT",
                "-H",
                "Content-Type: application/octet-stream",
                "--upload-file",
                str(path),
                "-o",
                str(out_path),
                "--config",
                "-",
                "-w",
                "%{http_code}\n",
                url,
            ]
            curl_cfg = f'header = "Authorization: Bearer {token}"\n'
            proc = subprocess.run(cmd, input=curl_cfg, capture_output=True, text=True, check=False)
            lines = [ln.strip() for ln in proc.stdout.splitlines() if ln.strip()]
            code = int(lines[-1]) if lines and lines[-1].isdigit() else 0
            body = out_path.read_text(encoding="utf-8", errors="replace") if out_path.is_file() else ""
            if proc.returncode == 0 and 200 <= code < 400:
                return json.loads(body) if body.strip() else {}
            last_err = f"rc={proc.returncode} HTTP={code} {body[:240]} {proc.stderr[:160]}"
            if 400 <= code < 500 and code != 429:
                raise RuntimeError(f"Zenodo PUT {path.name} -> HTTP {code}: {body[:400]}")
        finally:
            out_path.unlink(missing_ok=True)
        time.sleep(min(2 ** attempt, 10))
    raise RuntimeError(f"Zenodo PUT {path.name} failed after retries: {last_err}")


def md5_hex(path: Path) -> str:
    return hashlib.md5(path.read_bytes()).hexdigest()  # noqa: S324 (Zenodo API checksum format)


def sha256_hex(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def write_doi_tex(doi: str, *, published: bool) -> None:
    status_str = (
        r"Zenodo Open-Access Preprint (CC-BY 4.0)"
        if published
        else r"Pre-reserved Zenodo Draft DOI (awaiting cross-model V2 review \& H-PUB release)"
    )
    (PAPER_DIR / "zenodo_doi.tex").write_text(
        f"\\newcommand{{\\zenodoAegisDOI}}{{{doi}}}\n"
        f"\\newcommand{{\\zenodoAegisRecordStatus}}{{{status_str}}}\n",
        encoding="utf-8",
    )


def compile_pdf() -> None:
    for _ in range(2):
        proc = subprocess.run(
            ["pdflatex", "-interaction=nonstopmode", "-halt-on-error", "aegis_jepa_x_preprint.tex"],
            cwd=str(PAPER_DIR),
            capture_output=True,
            text=True,
            check=False,
        )
        if proc.returncode != 0:
            raise RuntimeError(f"pdflatex failed:\n{proc.stdout[-1500:]}\n{proc.stderr[-1000:]}")
    for ext in (".aux", ".log", ".out"):
        aux = PAPER_DIR / f"aegis_jepa_x_preprint{ext}"
        if aux.is_file():
            aux.unlink()


def build_metadata(*, version: str, published: bool) -> dict[str, Any]:
    stage_banner = (
        "<p><b>Peer-Review &amp; Epistemic Provenance Notice:</b> Discrete formal claims (25 theorems in "
        "<code>lean4/AsimovElenchusSpec.lean</code>, <code>0 sorry</code>, <code>0</code> custom axioms, "
        "<code>0 Classical.choice</code>) are machine-checked by the Lean 4.15.0 kernel (<code>Tier A</code>). "
        "Pre-registered five-seed <i>in-silico</i> proof-of-concept campaigns (<code>CN-1</code>&ndash;<code>CN-7</code>) "
        "are reproducible deterministic CPU benchmarks tagged <code>proposed tier X (awaiting review)</code> under the "
        "<i>Producer &ne; Verifier</i> protocol.</p>"
    )
    if not published:
        stage_banner = (
            "<p><b>DRAFT DEPOSITION (Awaiting AgoraSwarmHermes Cross-Model V2 Review &amp; H-PUB Approval).</b></p>"
            + stage_banner
        )
    description = (
        stage_banner
        + "<p><b>AEGIS-JEPA-X</b> (<i>Asimovian Elenchus-Governed Inference over Symbiotic JEPA-X</i>) introduces a "
        "four-stage neuro-symbolic safety exocortex that enforces the <i>executive destitution</i> of autoregressive "
        "Large Language Models (relegating the LLM to an OS-sandboxed <code>Tier C</code> semantic proposer) and "
        "delegates causal physical simulation, epistemic self-uncertainty inflation, and non-Archimedean constitutional "
        "arbitration (<code>Law 1 &succ;<sub>lex</sub> Law 2 &succ;<sub>lex</sub> Law 3</code>) to: (0) an INT8 CPU "
        "reflex gate (<code>Laya-LoRA</code>, 0 MiB GPU VRAM); (2) a bifocal <code>World-JEPA-X</code> + "
        "<code>Self-JEPA</code> rollout engine using horizon-invariant pointwise <code>Max-Pain</code> aggregation; "
        "and (3) a deterministic CPU arbiter backed by outward-rounded Lipschitz-ball interval Control Barrier Functions, "
        "a persistent native Rust <code>.ltar</code> proof certificate worker (<code>p99 = 1.76 ms</code>), and a "
        "monotonic HMAC-SHA256 actuator broker. Continual nocturnal RL (<code>P0-Kernel-GRPO</code>) and federated "
        "swarm fusion preserve vital safety probes via Thin-<i>V</i><sub>0</sub> orthogonal projection (28.0&times; "
        "memory compression) combined with subspace-isometric Gosset <i>E</i><sub>8</sub> lattice quantization inside "
        "<code>ker(V_{0,Asimov})</code> (<code>8.03e-17</code> post-1,000-step intrusion within a 4,969.91 MiB / "
        "8,192 MiB sovereign consumer GPU budget).</p>"
        "<p>Source repository, CI, and bilingual constitutional charter: "
        "<a href=\"https://github.com/xaviercallens/AEGIS-JEPA-X\">https://github.com/xaviercallens/AEGIS-JEPA-X</a>.</p>"
    )
    return {
        "metadata": {
            "title": (
                "AEGIS-JEPA-X: A Bifocal Neuro-Symbolic Exocortex for Non-Archimedean Constitutional "
                "Alignment Beyond Autoregressive LLMs (25 Dual-Polarity Lean 4 Theorems & Pre-Registered PoC)"
            ),
            "upload_type": "publication",
            "publication_type": "preprint",
            "version": version,
            "publication_date": "2026-12-28",
            "creators": [
                {
                    "name": "Callens, Xavier",
                    "affiliation": "SocrateAI Lab / Project HiveMind / ANSE Programme",
                }
            ],
            "description": description,
            "access_right": "open",
            "license": "cc-by-4.0",
            "keywords": [
                "AEGIS-JEPA-X",
                "Neuro-Symbolic AI",
                "Constitutional AI Alignment",
                "Asimov Three Laws",
                "JEPA",
                "Lean 4",
                "Formal Verification",
                "Control Barrier Functions",
                "Null-Space Projection",
                "Gosset E8 Lattice Quantization",
                "Project HiveMind",
            ],
            "related_identifiers": [
                {
                    "identifier": "https://github.com/xaviercallens/AEGIS-JEPA-X",
                    "relation": "isSupplementTo",
                    "scheme": "url",
                },
                {
                    "identifier": "10.5281/zenodo.24682681",
                    "relation": "references",
                    "scheme": "doi",
                },
                {
                    "identifier": "10.5281/zenodo.24542441",
                    "relation": "references",
                    "scheme": "doi",
                },
                {
                    "identifier": "10.5281/zenodo.24767491",
                    "relation": "references",
                    "scheme": "doi",
                },
            ],
        }
    }


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--deposition-id", type=int, default=None, help="Existing unsubmitted Zenodo draft ID to update/publish")
    parser.add_argument("--version", default="1.1.0", help="Semantic version tag for Zenodo metadata")
    mode = parser.add_mutually_exclusive_group()
    mode.add_argument("--draft-only", action="store_true", default=True, help="Stage/update unsubmitted Zenodo draft (default)")
    mode.add_argument("--publish", action="store_true", default=False, help="Permanently publish after AgoraSwarmHermes V2 review")
    args = parser.parse_args(argv)

    will_publish = bool(args.publish)
    token = read_token()

    if args.deposition_id is not None:
        draft = api_json("GET", f"{ZENODO_API}/deposit/depositions/{args.deposition_id}", token)
        if draft.get("submitted"):
            raise RuntimeError(f"Deposition {args.deposition_id} is already published; refusing to mutate.")
    else:
        if will_publish:
            raise RuntimeError("--publish requires an explicit reviewed --deposition-id <ID>.")
        draft = api_json("POST", f"{ZENODO_API}/deposit/depositions", token, payload={})

    dep_id = int(draft["id"])
    prereserved_doi = str(
        ((draft.get("metadata") or {}).get("prereserve_doi") or {}).get("doi")
        or f"10.5281/zenodo.{dep_id}"
    )
    bucket_url = str((draft.get("links") or {})["bucket"])

    # Inject pre-reserved DOI and status macro into zenodo_doi.tex and recompile PDF cleanly
    write_doi_tex(prereserved_doi, published=will_publish)
    compile_pdf()

    # Incremental sync: keep files whose MD5 already matches, delete stale/mismatched ones
    wanted_names = {p.name for p in BUNDLE_FILES}
    existing_files = api_json("GET", f"{ZENODO_API}/deposit/depositions/{dep_id}/files", token)
    existing_by_name: dict[str, dict[str, Any]] = {}
    for fobj in existing_files or []:
        fname = str(fobj.get("filename", ""))
        fid = fobj.get("id")
        if fname not in wanted_names and fid:
            api_json("DELETE", f"{ZENODO_API}/deposit/depositions/{dep_id}/files/{fid}", token)
        elif fname:
            existing_by_name[fname] = fobj

    uploaded_entries: list[dict[str, Any]] = []
    for path in BUNDLE_FILES:
        if not path.is_file():
            raise FileNotFoundError(f"Missing bundle file: {path}")
        local_md5 = md5_hex(path)
        prev = existing_by_name.get(path.name)
        prev_md5 = str((prev or {}).get("checksum", "")).removeprefix("md5:")
        if prev is not None and prev_md5 != local_md5 and prev.get("id"):
            api_json("DELETE", f"{ZENODO_API}/deposit/depositions/{dep_id}/files/{prev['id']}", token)
            prev = None
        if prev is None:
            put_file(bucket_url, path, token)
        uploaded_entries.append(
            {
                "filename": path.name,
                "relative_path": str(path.relative_to(ROOT)),
                "md5": local_md5,
                "sha256": sha256_hex(path),
                "size_bytes": path.stat().st_size,
            }
        )

    meta_payload = build_metadata(version=args.version, published=will_publish)
    api_json("PUT", f"{ZENODO_API}/deposit/depositions/{dep_id}", token, payload=meta_payload)

    # Verify remote MD5 checksums on draft before either returning or publishing
    remote_files = api_json("GET", f"{ZENODO_API}/deposit/depositions/{dep_id}/files", token)
    remote_md5 = {
        str(rf.get("filename", "")): str(rf.get("checksum", "")).removeprefix("md5:")
        for rf in (remote_files or [])
    }
    mismatches = [e["filename"] for e in uploaded_entries if remote_md5.get(e["filename"]) != e["md5"]]
    if mismatches:
        raise RuntimeError(f"Remote Zenodo MD5 mismatch on: {mismatches}")

    if not will_publish:
        refreshed = api_json("GET", f"{ZENODO_API}/deposit/depositions/{dep_id}", token)
        receipt = {
            "stage": "draft_awaiting_agora_v2_review",
            "version": args.version,
            "deposition_id": dep_id,
            "prereserved_doi": prereserved_doi,
            "draft_html_url": (refreshed.get("links") or {}).get("html", f"https://zenodo.org/deposit/{dep_id}"),
            "submitted": bool(refreshed.get("submitted", False)),
            "checksum_verified": True,
            "files": uploaded_entries,
            "publish_command_after_v2_review": (
                f"python3 scripts/publish_aegis_jepa_x_zenodo.py --deposition-id {dep_id} --publish"
            ),
            "written_utc": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()),
        }
        (PAPER_DIR / "ZENODO_DEPOSITION_RECEIPT.json").write_text(
            json.dumps(receipt, indent=2) + "\n",
            encoding="utf-8",
        )
        print(json.dumps(receipt, indent=2))
        return 0

    pub = api_json("POST", f"{ZENODO_API}/deposit/depositions/{dep_id}/actions/publish", token)
    time.sleep(2)
    rec = api_json("GET", f"{ZENODO_API}/records/{dep_id}", token)
    pub_doi = str(pub.get("doi") or rec.get("doi") or prereserved_doi)
    receipt = {
        "stage": "published",
        "version": args.version,
        "deposition_id": dep_id,
        "record_id": dep_id,
        "doi": pub_doi,
        "doi_url": f"https://doi.org/{pub_doi}",
        "conceptdoi": pub.get("conceptdoi") or rec.get("conceptdoi"),
        "record_html_url": f"https://zenodo.org/records/{dep_id}",
        "submitted": bool(pub.get("submitted", True)),
        "checksum_verified": True,
        "files": uploaded_entries,
        "written_utc": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()),
    }
    (PAPER_DIR / "ZENODO_DEPOSITION_RECEIPT.json").write_text(
        json.dumps(receipt, indent=2) + "\n",
        encoding="utf-8",
    )
    print(json.dumps(receipt, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
