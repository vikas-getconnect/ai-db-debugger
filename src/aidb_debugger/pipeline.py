from __future__ import annotations

import json
from pathlib import Path

import yaml

from .bundle import SessionBundle
from .detectors import DETECTOR_REGISTRY, Finding
from .retrieval import load_kb_markdown, simple_retrieve
from .telemetry import group_by_session, load_jsonl
from .report import write_markdown_report, write_json_report


def _load_rules(path: str | Path) -> dict:
    return yaml.safe_load(Path(path).read_text(encoding="utf-8"))


def run_dry_run(telemetry_path: str, kb_path: str, rules_path: str, outdir: str) -> None:
    events = load_jsonl(telemetry_path)
    sessions = group_by_session(events)

    kb = load_kb_markdown(kb_path)
    rules = _load_rules(rules_path) or {}
    enabled = rules.get("enabled_detectors", list(DETECTOR_REGISTRY.keys()))

    bundles: list[SessionBundle] = []
    all_findings: dict[str, list[Finding]] = {}

    for sid, evs in sessions.items():
        query_text = " ".join([e.text or "" for e in evs if e.text])
        kb_snips = simple_retrieve(kb, query_text, k=3)
        bundle = SessionBundle(session_id=sid, events=evs, kb_snippets=kb_snips)
        bundles.append(bundle)

        findings: list[Finding] = []
        for det_id in enabled:
            fn = DETECTOR_REGISTRY.get(det_id)
            if fn:
                findings.extend(fn(evs))
        all_findings[sid] = findings

    out = Path(outdir)
    out.mkdir(parents=True, exist_ok=True)

    write_markdown_report(out / "report.md", bundles, all_findings)
    write_json_report(out / "report.json", bundles, all_findings)

    # small smoke: ensure JSON serializable
    json.loads((out / "report.json").read_text(encoding="utf-8"))
