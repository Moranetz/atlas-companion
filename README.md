# atlas-companion

Put a number next to an opinion and people stop asking whose opinion it was.

Paste in a cold email, a transcript or a message, and this tool lists the persuasion techniques in it with the words that use them. It says what to keep, what to change, and rewrites the weakest sentence.

The first versions went further. They attached a strength to each technique, taken from my own review of sales research. The figures looked precise. Then the review turned out to be wrong in ways that mattered, and I withdrew them. Nothing in the tool's output would have told you that. The current version instructs the AI not to give any such number.

It still rates how specific the text is and how well it respects the reader. Those ratings are one AI's reading, and they don't predict replies. The quotes are the part you can check for yourself, so I'd start there.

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

An AI reads the text, so it can miss a technique or name the wrong one. The withdrawn figures came from [closing-evidence-atlas](https://github.com/Moranetz/closing-evidence-atlas), and I pulled them in December 2026.

## Related

[outreach-lab](https://github.com/Moranetz/outreach-lab) drafts emails, and [deal-sim](https://github.com/Moranetz/deal-sim) lets you practise the call.

## License

MIT.
