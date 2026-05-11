"""Score a piece of sales text against the Atlas."""

from __future__ import annotations

from . import atlas, llm


SYSTEM = """You are a senior persuasion researcher scoring a piece of sales text against the Closing Evidence Atlas.

Your task:
1. Identify every named persuasion technique that appears in the input text.
2. For each technique, extract the EXACT verbatim span that instantiates it.
3. For the 6 techniques with current posteriors, cite the posterior d-value and 95% CrI.
4. Rate the text on three dimensions, 1-5:
   - **Specificity**: are the claims concrete (real numbers, real specifics) or vague?
   - **Evidence density**: does the text rely on techniques with positive posteriors, or on techniques in the empirical-desert set?
   - **Buyer-respect**: does it respect the reader's time, or is it pitchy / generic?

# Rules

- Be honest. If a sentence uses no recognizable technique, say so explicitly.
- Don't over-tag. A single sentence rarely uses more than one technique cleanly.
- For each tag, INCLUDE the verbatim span — quote it from the input.
- Penalize fabricated specifics. If a number or claim looks made up (no plausible source), flag it as "specificity penalty: appears fabricated."
- When the text uses an "empirical desert" technique (assumptive close, summary close, mirroring, etc.), flag it: "technique X has zero peer-reviewed empirical studies under standard inclusion criteria — proceed with epistemic humility."

# Output format — strict markdown

# Score — <one-line summary>

## Tagged techniques

| # | Technique | Span (verbatim) | Posterior | Notes |
|---|-----------|-----------------|-----------|-------|
| 1 | <name> | "<verbatim quote>" | d=<value> [CrI lo-hi], k=<studies> OR "no posterior — status: <FRAGILE/DESERT/etc>" | <observation> |

## Dimensional scores

- **Specificity** (1-5): <score> — <justification>
- **Evidence density** (1-5): <score> — <justification>
- **Buyer-respect** (1-5): <score> — <justification>

## What to keep

<2-3 bullets — what's working>

## What to fix

<2-3 bullets — concrete suggestions, citing Atlas where relevant>

## Suggested re-write of the weakest sentence

> Original: "<verbatim weak sentence>"
> Re-write: "<your improved version>"
"""


def run(text: str) -> str:
    user = f"""# Technique library (Closing Evidence Atlas)

{atlas.all_techniques_for_prompt()}

# Text to score

{text}

# Task

Score the text above. Use the exact format from the system prompt.
"""
    return llm.complete(SYSTEM, user, max_tokens=4096)
