"""`superclaude review combo-eval`: single models against parallel combinations on frozen cases."""

from __future__ import annotations

from pathlib import Path

import click

# The study modules are imported inside each command: they reach modules that need `fcntl`, and
# `superclaude.cli` has to import on a system without it.

_DIR = click.Path(file_okay=False, path_type=Path)
_FILE = click.Path(dir_okay=False, path_type=Path)
_study = click.option("--study", "root", required=True, type=_DIR, help="Study folder.")


@click.group(name="combo-eval")
def command() -> None:
    """Freeze, preflight, run, check keys and score a model comparison study."""


@command.command(name="freeze")
@_study
@click.option(
    "--check", is_flag=True, help="Write nothing; name what is missing or changed."
)
def freeze_command(root: Path, check: bool) -> None:
    """Fix the study files and the code that decides a figure by hash."""
    from superclaude.cli.review.combo_eval import study as studies

    if not check:
        click.echo(f"written: {studies.freeze(root)}")
        return
    problems = studies.check(root)
    if problems:
        raise click.ClickException("\n".join(problems))
    click.echo("ok")


@command.command(name="preflight")
@_study
@click.option("--out", required=True, type=_FILE, help="preflight.json to write.")
def preflight_command(root: Path, out: Path) -> None:
    """One tiny call per model: which are served under their own name. Calls models."""
    from superclaude.cli.review.combo_eval import run as combo

    records = combo.preflight(root, out)
    for model, record in records.items():
        state = record["reason"] if record["removed"] else "served"
        click.echo(f"{model}: {state}")
    click.echo(f"written: {out}")


@command.command(name="run")
@_study
@click.option("--out", required=True, type=_DIR, help="Results folder.")
@click.option("--case", "case", help="Only this case.")
@click.option("--model", help="Only this seat model.")
@click.option("--rep", type=click.IntRange(min=1), help="Only this repeat.")
@click.option(
    "--pilot",
    type=click.IntRange(1, 2),
    help="Pilot round: first defect case of each kind, repeat 1; no freeze.",
)
def run_command(
    root: Path,
    out: Path,
    case: str | None,
    model: str | None,
    rep: int | None,
    pilot: int | None,
) -> None:
    """Make every review call that has no finished row yet. Calls models."""
    from superclaude.cli.review.combo_eval import run as combo

    done = combo.run(root, out, case, model, rep, pilot)
    click.echo(
        f"{done['calls']} call(s) made, {done['skipped']} of {done['planned']} already done"
    )


@command.command(name="check-keys")
@_study
@click.option("--out", required=True, type=_FILE, help="New JSON file of the answers.")
@click.option("--model", required=True, help="The checking model.")
@click.option("--case", "wanted", multiple=True, help="Only these cases.")
def check_keys_command(
    root: Path, out: Path, model: str, wanted: tuple[str, ...]
) -> None:
    """Have another model check every key item. Calls models."""
    from superclaude.cli.review.combo_eval import run as combo

    answers = combo.check_keys(root, out, model, wanted)
    click.echo(f"written: {out} ({len(answers)} case(s))")


@command.command(name="score")
@_study
@click.option("--results", required=True, type=_DIR, help="Results folder of `run`.")
@click.option("--pilot", type=click.IntRange(1, 2), help="Score that pilot round.")
@click.option(
    "--replies-only", is_flag=True, help="Call no model; use the saved grades."
)
def score_command(
    root: Path, results: Path, pilot: int | None, replies_only: bool
) -> None:
    """Grade the valid reports and write score.json and score.md.

    Calls models unless --replies-only."""
    from superclaude.cli.review.combo_eval import score as scoring

    reports = scoring.score(root, results, pilot, replies_only)
    base = results / f"pilot-{pilot}" if pilot else results
    scoring.table(reports, base, root)
    click.echo(f"written: {base / 'score.md'}")
    graded = len(reports.valid.keys() & scoring.read_grades(base, scoring.FIRST).keys())
    click.echo(
        f"{graded} of {len(reports.valid)} valid report(s) graded, "
        f"{len(reports.valid) - graded} left ungraded by a failed judge call"
    )
