from __future__ import annotations

import re
from pathlib import Path


def load_kb_markdown(path: str | Path) -> str:
    return Path(path).read_text(encoding="utf-8")


def simple_retrieve(kb_markdown: str, query: str, k: int = 3) -> list[str]:
    # Super small local retriever: pick sections whose text shares tokens with query.
    sections = re.split(r"\n(?=## )", kb_markdown)
    q_tokens = set(re.findall(r"[a-zA-Z]{3,}", query.lower()))

    scored: list[tuple[int, str]] = []
    for sec in sections:
        sec_tokens = set(re.findall(r"[a-zA-Z]{3,}", sec.lower()))
        score = len(q_tokens & sec_tokens)
        if score > 0:
            scored.append((score, sec.strip()))

    scored.sort(key=lambda t: t[0], reverse=True)
    return [s for _, s in scored[:k]]
