# atlas-companion

Paste in a cold email, a call transcript or a LinkedIn message. It names the persuasion techniques in it, quotes the words that use them, and rewrites the weakest sentence.

```bash
git clone https://github.com/Moranetz/atlas-companion.git
cd atlas-companion
python -m venv .venv && source .venv/bin/activate
pip install -e .
export ANTHROPIC_API_KEY=your-key

atlas-companion score --file my_email.txt
```

You can also pass text with `--text "..."` or `--stdin`. `atlas-companion techniques` prints the 39 techniques it knows and doesn't need a key.

## What you get

- A table of the techniques it found, each with the exact words
- A rating for how specific the text is and how well it respects the reader
- What to keep and what to change
- A rewrite of the weakest sentence

An AI reads the text, so it can miss a technique or name the wrong one. The ratings are its opinion. They don't predict replies.

Earlier versions scored your text with effect sizes from my [closing-evidence-atlas](https://github.com/Moranetz/closing-evidence-atlas). I withdrew those numbers in December 2026, and this version tells the AI not to state any.

## Related

[outreach-lab](https://github.com/Moranetz/outreach-lab) drafts emails, and [deal-sim](https://github.com/Moranetz/deal-sim) lets you practise the call.

## License

MIT.
