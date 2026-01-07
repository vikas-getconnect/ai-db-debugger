from __future__ import annotations

from dataclasses import dataclass

from .telemetry import TelemetryEvent


@dataclass(frozen=True)
class SessionBundle:
    session_id: str
    events: list[TelemetryEvent]
    kb_snippets: list[str]
