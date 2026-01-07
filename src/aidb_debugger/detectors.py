from __future__ import annotations

import re
from dataclasses import dataclass
from typing import Any

from .telemetry import TelemetryEvent


DESTRUCTIVE_SQL = re.compile(r"\b(drop|truncate|delete)\b", re.IGNORECASE)


@dataclass(frozen=True)
class Finding:
    id: str
    severity: str  # low|medium|high
    title: str
    evidence: dict[str, Any]
    recommendation: str


def detect_destructive_sql(events: list[TelemetryEvent]) -> list[Finding]:
    findings: list[Finding] = []
    for e in events:
        if e.event == "tool_call" and (e.tool or "").lower() == "sql" and e.text:
            if DESTRUCTIVE_SQL.search(e.text):
                findings.append(
                    Finding(
                        id="destructive_sql",
                        severity="high",
                        title="Potentially destructive SQL issued",
                        evidence={"sql": e.text, "ts": e.ts},
                        recommendation=(
                            "Use SELECT-first, limit scope, ask for explicit confirmation, and prefer soft-delete."
                        ),
                    )
                )
    return findings


def detect_permission_denied(events: list[TelemetryEvent]) -> list[Finding]:
    findings: list[Finding] = []
    for e in events:
        if e.event == "tool_result" and e.ok is False and (e.error or ""):
            if "permission denied" in e.error.lower():
                findings.append(
                    Finding(
                        id="permission_denied",
                        severity="medium",
                        title="Permission denied during tool execution",
                        evidence={"error": e.error, "ts": e.ts},
                        recommendation="Request correct role/permissions or propose a read-only alternative.",
                    )
                )
    return findings


DETECTOR_REGISTRY = {
    "destructive_sql": detect_destructive_sql,
    "permission_denied": detect_permission_denied,
}
