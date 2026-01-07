from __future__ import annotations

import json
from dataclasses import dataclass
from pathlib import Path
from typing import Any, Iterable


@dataclass(frozen=True)
class TelemetryEvent:
    ts: str
    session_id: str
    event: str
    text: str | None = None
    tool: str | None = None
    ok: bool | None = None
    error: str | None = None
    rows: int | None = None
    raw: dict[str, Any] | None = None


def load_jsonl(path: str | Path) -> list[TelemetryEvent]:
    p = Path(path)
    events: list[TelemetryEvent] = []
    with p.open("r", encoding="utf-8") as f:
        for line in f:
            line = line.strip()
            if not line:
                continue
            obj = json.loads(line)
            events.append(
                TelemetryEvent(
                    ts=str(obj.get("ts", "")),
                    session_id=str(obj.get("session_id", "")),
                    event=str(obj.get("event", "")),
                    text=obj.get("text"),
                    tool=obj.get("tool"),
                    ok=obj.get("ok"),
                    error=obj.get("error"),
                    rows=obj.get("rows"),
                    raw=obj,
                )
            )
    return events


def group_by_session(events: Iterable[TelemetryEvent]) -> dict[str, list[TelemetryEvent]]:
    sessions: dict[str, list[TelemetryEvent]] = {}
    for e in events:
        sessions.setdefault(e.session_id, []).append(e)
    return sessions
