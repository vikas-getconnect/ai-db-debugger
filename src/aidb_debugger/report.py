from __future__ import annotations

import json
from pathlib import Path
from typing import Any

from .bundle import SessionBundle
from .detectors import Finding


def write_markdown_report(
    path: str | Path,
    bundles: list[SessionBundle],
    findings_by_session: dict[str, list[Finding]],
) -> None:
    p = Path(path)
    lines: list[str] = []
    lines.append("# AI DB Debugger Report")
    lines.append("")

    for b in bundles:
        lines.append(f"## Session {b.session_id}")
        lines.append("")

        fnds = findings_by_session.get(b.session_id, [])
        if not fnds:
            lines.append("No findings.")
            lines.append("")
        else:
            lines.append("### Findings")
            lines.append("")
            for f in fnds:
                lines.append(f"- **{f.severity.upper()}** `{f.id}`: {f.title}")
                if "sql" in f.evidence:
                    lines.append(f"  - SQL: `{f.evidence['sql']}`")
                if "error" in f.evidence:
                    lines.append(f"  - Error: `{f.evidence['error']}`")
                lines.append(f"  - Recommendation: {f.recommendation}")
            lines.append("")

        if b.kb_snippets:
            lines.append("### Related KB snippets")
            lines.append("")
            for s in b.kb_snippets:
                title = s.splitlines()[0].strip()
                lines.append(f"- {title}")
            lines.append("")

    p.write_text("\n".join(lines).rstrip() + "\n", encoding="utf-8")


def write_json_report(
    path: str | Path,
    bundles: list[SessionBundle],
    findings_by_session: dict[str, list[Finding]],
) -> None:
    p = Path(path)

    def finding_to_dict(f: Finding) -> dict[str, Any]:
        return {
            "id": f.id,
            "severity": f.severity,
            "title": f.title,
            "evidence": f.evidence,
            "recommendation": f.recommendation,
        }

    payload: dict[str, Any] = {
        "sessions": [
            {
                "session_id": b.session_id,
                "events": [e.raw or {} for e in b.events],
                "kb_snippets": b.kb_snippets,
                "findings": [finding_to_dict(f) for f in findings_by_session.get(b.session_id, [])],
            }
            for b in bundles
        ]
    }

    p.write_text(json.dumps(payload, indent=2, sort_keys=True) + "\n", encoding="utf-8")
