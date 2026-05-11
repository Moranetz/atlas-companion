"""Load the Closing Evidence Atlas technique library (mirror of outreach-lab/data/techniques.json)."""

from __future__ import annotations

import json
from pathlib import Path
from typing import Any

_DATA_DIR = Path(__file__).resolve().parent.parent / "data"


def _load_raw() -> dict[str, Any]:
    with (_DATA_DIR / "techniques.json").open() as f:
        return json.load(f)


def techniques_with_posteriors() -> list[dict[str, Any]]:
    return _load_raw()["techniques"]


def all_techniques_for_prompt() -> str:
    """Compact technique list for prompt injection — includes posteriors and definitions for the 6 scored techniques, plus names+ids of the other 33."""
    raw = _load_raw()
    lines = ["## Techniques with current posteriors (use these for scoring):"]
    for t in raw["techniques"]:
        p = t["atlas_posterior"]
        lines.append(
            f"- {t['name']} (id={t['id']}, cluster={t['cluster']}): "
            f"d={p['d_mu']} [CrI {p['ci_lower']}-{p['ci_upper']}], k={p['k_studies']}. "
            f"{t['definition']}"
        )
    lines.append("\n## Other named techniques (tag-by-name only; no posterior to score):")
    for population_key in ("techniques_without_posteriors", "fragile_techniques", "empirical_deserts"):
        for t in raw.get(population_key, []):
            lines.append(f"- {t['name']} (id={t['id']}, cluster={t.get('cluster','-')}, status={population_key})")
    return "\n".join(lines)


def get_technique(technique_id: str) -> dict[str, Any] | None:
    raw = _load_raw()
    for population_key in ("techniques", "techniques_without_posteriors", "fragile_techniques", "empirical_deserts"):
        for t in raw.get(population_key, []):
            if t["id"] == technique_id:
                return t
    return None
