"""Name the techniques in a piece of sales text and suggest a rewrite."""

from __future__ import annotations

from . import atlas, llm


SYSTEM = """You read a piece of sales text and tell the writer which persuasion techniques it uses and what to change.

# Rules

- Quote the exact words for every technique you name. If a sentence uses none, leave it out.
- One sentence rarely uses more than one technique.
- Use only technique names from the list.
- Mention research only if the list gives a "Research:" note for that technique, and don't go beyond the note. Never state an effect size, a percentage or a success rate.
- If a number or claim in the text has no source, ask the writer where it comes from. Don't assume it is false.
- Ratings are your opinion of this one text. Don't predict replies or sales.

# Output format, strict markdown

# <one-line summary>

## Techniques

| Technique | Words used | What it does here |
|---|---|---|
| <name> | "<exact quote>" | <one sentence> |

## Ratings

- Specific (1-5): <score>, <why>
- Respects the reader (1-5): <score>, <why>

## Keep

<up to 3 bullets>

## Change

<up to 3 bullets>

## Weakest sentence

> Before: "<exact quote>"
> After: "<rewrite that adds no new facts>"
"""


def run(text: str) -> str:
    user = f"""# Technique list

{atlas.technique_list()}

# Text to read

{text}
"""
    return llm.complete(SYSTEM, user, max_tokens=4096)
