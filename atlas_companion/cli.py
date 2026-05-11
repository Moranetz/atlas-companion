"""CLI entrypoint."""

from __future__ import annotations

import sys
from pathlib import Path

import click

from . import score


@click.group()
@click.version_option()
def cli() -> None:
    """atlas-companion — score any sales text against the Closing Evidence Atlas."""


@cli.command("score")
@click.option("--file", "-f", "filepath", type=click.Path(exists=True, dir_okay=False, path_type=Path),
              help="Path to a text file with the sales text to score")
@click.option("--stdin", is_flag=True, help="Read text from stdin")
@click.option("--text", "-t", default=None, help="Pass text directly on the command line")
def cmd_score(filepath: Path | None, stdin: bool, text: str | None) -> None:
    """Score a piece of sales text against the Atlas."""
    if filepath is not None:
        text = filepath.read_text()
    elif stdin:
        text = sys.stdin.read()
    elif text is None:
        click.echo("Pass --file PATH, --stdin, or --text 'string'", err=True)
        raise SystemExit(2)
    if not text or not text.strip():
        click.echo("Empty input — nothing to score.", err=True)
        raise SystemExit(2)
    click.echo(score.run(text))


@cli.command("techniques")
def cmd_techniques() -> None:
    """Print the Atlas technique library used for scoring."""
    from . import atlas
    click.echo(atlas.all_techniques_for_prompt())


if __name__ == "__main__":
    cli()
