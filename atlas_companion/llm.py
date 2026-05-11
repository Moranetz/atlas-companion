"""Anthropic Claude API wrapper."""

from __future__ import annotations

import os
import sys

try:
    import anthropic
except ImportError:
    anthropic = None  # type: ignore


MODEL = "claude-opus-4-7"  # this is judgement-heavy work; use Opus


def _client() -> "anthropic.Anthropic":
    if anthropic is None:
        sys.exit("[atlas-companion] anthropic SDK not installed. Run: pip install anthropic")
    key = os.environ.get("ANTHROPIC_API_KEY")
    if not key:
        sys.exit("[atlas-companion] ANTHROPIC_API_KEY not set.")
    return anthropic.Anthropic(api_key=key)


def complete(system: str, user: str, *, max_tokens: int = 4096) -> str:
    client = _client()
    resp = client.messages.create(
        model=MODEL,
        max_tokens=max_tokens,
        system=system,
        messages=[{"role": "user", "content": user}],
    )
    parts = [b.text for b in resp.content if getattr(b, "type", None) == "text"]
    return "".join(parts).strip()
