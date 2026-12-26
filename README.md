# atlas-companion

> Score any sales text — cold email, transcript, LinkedIn message, voicemail script — against the [Closing Evidence Atlas](https://github.com/Moranetz/closing-evidence-atlas).

Companion tool to [outreach-lab](https://github.com/Moranetz/outreach-lab). Where `outreach-lab` generates text using Atlas-tagged techniques, `atlas-companion` reverses the loop: take an existing piece of sales text and tell you which techniques it actually uses, score it on three dimensions, and suggest re-writes of the weakest sentence.

## What it does

```bash
atlas-companion score --file my_cold_email.txt
```

Output (truncated):

```markdown
# Score — Strong specificity, weak technique mix

## Tagged techniques

| # | Technique | Span | Posterior | Notes |
|---|-----------|------|-----------|-------|
| 1 | Gain framing | "Teams using this cut p99 from 412ms to 89ms in 11 days" | d=0.354 [CrI 0.280-0.429], k=9 | Specificity floor strong |
| 2 | Assumptive close | "When would you want to start onboarding?" | no posterior — status: fragile_techniques | ⚠ only one likely study found |

## Dimensional scores

- Specificity (1-5): 4 — concrete numbers, real specifics
- Evidence density (1-5): 2 — leans on assumptive close, where the search found only one likely study
- Buyer-respect (1-5): 3 — could trim 20%

## Suggested re-write

> Original: "When would you want to start onboarding?"
> Re-write: "If we agreed today that this is worth a real test, what's the next concrete step on your side?"
```

## Why

Most sales-training tools teach techniques without telling you which ones the literature actually supports. The [Closing Evidence Atlas](https://github.com/Moranetz/closing-evidence-atlas) searched for experiments behind 39 of them, and for many it found none. Several of its early results have since been corrected or withdrawn, so read its README before relying on a label here.

`atlas-companion` tells you which techniques your text uses and what the atlas recorded for each.

## Install

```bash
git clone https://github.com/Moranetz/atlas-companion.git
cd atlas-companion
python -m venv .venv && source .venv/bin/activate
pip install -e .
export ANTHROPIC_API_KEY=sk-ant-...
```

## Use

```bash
# from a file
atlas-companion score --file path/to/email.txt

# from stdin
cat my_email.txt | atlas-companion score --stdin

# inline
atlas-companion score --text "Hi Marion, just circling back on this..."

# list the technique library
atlas-companion techniques
```

## What it is NOT

- Not a sales-style scorer. It scores against ONE methodology (the Atlas) by design.
- Not a generator. For that, use [outreach-lab](https://github.com/Moranetz/outreach-lab).
- Not a CRM. Tag, score, log manually if you want a dataset.

## See also

- [closing-evidence-atlas](https://github.com/Moranetz/closing-evidence-atlas) — the meta-analysis
- [outreach-lab](https://github.com/Moranetz/outreach-lab) — the generator (paired tool)

## License

MIT.
