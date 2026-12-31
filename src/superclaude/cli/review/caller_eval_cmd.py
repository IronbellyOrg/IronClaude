"""`superclaude review caller-eval`: measure the review commands on fixed cases."""

from __future__ import annotations

from pathlib import Path

import click

from superclaude.cli.review.caller_eval import cases

_DIR = click.Path(file_okay=False, path_type=Path)


@click.group(name="caller-eval")
def command() -> None:
    """Cases, freeze, runs and scores of spec-panel and reflect."""


@command.command(name="cases")
@click.option("--dev", required=True, type=_DIR, help="The repository's .dev folder.")
@click.option("--out", required=True, type=_DIR, help="The evaluation folder.")
def cases_command(dev: Path, out: Path) -> None:
    """Build the cases and answer keys."""
    listing = cases.build(dev, out)
    click.echo(f"{len(listing['files'])} files written under {out}")


@command.command(name="freeze")
@click.option("--dir", "root", required=True, type=_DIR, help="The evaluation folder.")
@click.option(
    "--check", is_flag=True, help="Write nothing; name what is missing or changed."
)
def freeze_command(root: Path, check: bool) -> None:
    """Fix cases, keys, scorer, run order and repeats by hash."""
    if not check:
        click.echo(f"written: {cases.freeze(root)}")
        return
    cases.private_folder(root)
    problems = cases.check_frozen(root)
    if problems:
        raise click.ClickException("\n".join(problems))
    click.echo("ok")


@command.command(name="run")
@click.option("--dir", "root", required=True, type=_DIR, help="The evaluation folder.")
@click.option("--caller", required=True, type=click.Choice(cases.CALLERS))
@click.option("--case", "cid", required=True)
@click.option("--rep", required=True, type=click.IntRange(min=1))
@click.option("--out", required=True, type=_DIR, help="Where the records are copied.")
@click.option("--env", "env_name", help="Review environment (default anthropic-only).")
def run_command(
    root: Path, caller: str, cid: str, rep: int, out: Path, env_name: str | None
) -> None:
    """One headless review of one case. Calls models."""
    from superclaude.cli.review.caller_eval import run as runs

    folder = runs.run(root, caller, cid, rep, out, env_name)
    click.echo(f"written: {folder / 'run.json'}")


@command.command(name="score")
@click.option("--dir", "root", required=True, type=_DIR, help="The evaluation folder.")
@click.option(
    "--runs", "runs_dir", required=True, type=_DIR, help="Copied run records."
)
@click.option("--judge-model", required=True)
@click.option("--second-judge-model", "second", required=True)
@click.option("--out", required=True, type=_DIR, help="Where the figures are written.")
@click.option("--replies", type=_DIR, help="Saved judge replies; no model is called.")
def score_command(
    root: Path,
    runs_dir: Path,
    judge_model: str,
    second: str,
    out: Path,
    replies: Path | None,
) -> None:
    """Score runs with the frozen judge. Calls models unless --replies is given."""
    from superclaude.cli.review.caller_eval import score as scoring

    result = scoring.score(root, runs_dir, judge_model, second, out, replies)
    state = f"incomplete, {len(result['missing'])} run(s) missing"
    click.echo(
        f"written: {out / 'score.json'} ({state if result['incomplete'] else 'complete'})"
    )
