"""Load the technique list (same file as outreach-lab/data/techniques.json)."""

from __future__ import annotations

import json
from pathlib import Path
from typing import Any

_DATA_DIR = Path(__file__).resolve().parent / "data"
_GROUPS = ("techniques", "techniques_without_posteriors", "fragile_techniques", "found_in_second_search", "empirical_deserts")


def all_techniques() -> list[dict[str, Any]]:
    with (_DATA_DIR / "techniques.json").open() as f:
        raw = json.load(f)
    return [t for group in _GROUPS for t in raw.get(group, [])]


def technique_list() -> str:
    """One line per technique: name, id, what it is, and what the research says where I have a note."""
    lines = []
    for t in all_techniques():
        line = f"- {t['name']} (id={t['id']})"
        if t.get("definition"):
            line += f": {t['definition']}"
        if t.get("evidence_note"):
            line += f" Research: {t['evidence_note']}"
        lines.append(line)
    return "\n".join(lines)
