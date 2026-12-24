"""`superclaude review grader-eval`: preflight, freeze, verify, run and score the grader study."""

from __future__ import annotations

import json
from pathlib import Path

import click

from superclaude.cli.review.decide.eval.runner_env import (
    Deps,
    RunnerError,
    resolve_upstream,
    settings_file,
)
from superclaude.cli.review.grader_eval import arms as arms_mod
from superclaude.cli.review.grader_eval import batches, scorecard
from superclaude.cli.review.grader_eval import freeze as freeze_mod
from superclaude.cli.review.grader_select import shipping_figures

# `runner` needs fcntl (Linux only), so the two commands that use it import it themselves:
# this module is loaded on every CLI start.


def make_deps() -> Deps:
    """The real deps; tests replace this function to inject fakes."""
    return Deps()


@click.group(name="grader-eval")
@click.option(
    "--repo",
    "repo",
    hidden=True,
    type=click.Path(file_okay=False, path_type=Path),
    help="Repository root that holds the study files (tests).",
)
@click.pass_context
def command(ctx: click.Context, repo: Path | None) -> None:
    """Hash-freeze and run the grader evaluation (issue 1438)."""
    ctx.obj = freeze_mod.Layout(repo=repo) if repo else freeze_mod.Layout()


def _fail(exc: Exception) -> click.ClickException:
    return click.ClickException(f"{getattr(exc, 'code', 'E-GRADER-EVAL')}: {exc}")


def _upstream(deps: Deps, explicit: str | None) -> str:
    settings = deps.settings_path or settings_file(deps.environ)
    try:
        found = resolve_upstream(explicit, deps.environ, settings)
    except RunnerError as exc:
        raise _fail(exc) from exc
    if found is None:
        raise click.ClickException(
            "E-NO-UPSTREAM: pass --upstream, set GW_PROXY_UPSTREAM, or list "
            f"ANTHROPIC_BASE_URL in the env block of {settings}"
        )
    return found


_run_options = [
    click.option(
        "--upstream",
        default=None,
        help="The gateway upstream URL for each call's proxy.",
    ),
    click.option(
        "--model", "models", multiple=True, help="Run only this model (repeatable)."
    ),
    click.option("--slots", default=3, show_default=True, type=click.IntRange(1, 3)),
    click.option("--isolation", type=click.Choice(["home", "bare"]), default="home"),
]


def _with(options):
    def wrap(fn):
        for opt in reversed(options):
            fn = opt(fn)
        return fn

    return wrap


@command.command("preflight")
@_with(_run_options)
@click.option(
    "--output",
    "output",
    default=None,
    type=click.Path(dir_okay=False, path_type=Path),
    help="Also write the table as markdown to this file.",
)
@click.pass_obj
def preflight_cmd(layout, upstream, models, slots, isolation, output):
    """One tiny unscored call per model: requested and served identity, with the frozen effort."""
    from superclaude.cli.review.grader_eval import runner

    deps = make_deps()
    try:
        rows = runner.preflight(
            layout,
            deps,
            upstream=_upstream(deps, upstream),
            models=models or None,
            slots=slots,
            bare=isolation == "bare",
        )
    except (runner.RunnerError, freeze_mod.FreezeError, RunnerError) as exc:
        raise _fail(exc) from exc
    table = runner.format_preflight(rows)
    click.echo(table, nl=False)
    if output:
        output.write_text(table, encoding="utf-8")


@command.command("freeze")
@click.pass_obj
def freeze_cmd(layout):
    """Hash the cases, scorers and arms and write freeze.json (refused after a scored row)."""
    try:
        doc = freeze_mod.freeze(layout)
    except freeze_mod.FreezeError as exc:
        raise _fail(exc) from exc
    click.echo(f"frozen study {doc['study_id']} root {doc['root']}")


@command.command("verify")
@click.option(
    "--ci",
    "ci",
    is_flag=True,
    help="Check only the stored hashes of the case file, the arms file and the analysis plan, and the row roots.",
)
@click.pass_obj
def verify_cmd(layout, ci):
    """Recompute the gated groups and name the first one that differs."""
    try:
        out = freeze_mod.verify_ci(layout) if ci else freeze_mod.verify(layout)
    except freeze_mod.FreezeError as exc:
        raise _fail(exc) from exc
    for line in out.get("environment", []):
        click.echo(line)
    click.echo(f"verify ok root {out['root']}")


@command.command("run")
@click.option("--stage", type=click.Choice(["gold", "h1", "h2"]), required=True)
@_with(_run_options)
@click.pass_obj
def run_cmd(layout, stage, upstream, models, slots, isolation):
    """Run one stage: gold (Opus), h1 (larger models) or h2 (smaller models)."""
    from superclaude.cli.review.grader_eval import runner

    deps = make_deps()
    try:
        out = runner.run_stage(
            layout,
            stage,
            deps,
            upstream=_upstream(deps, upstream),
            models=models or None,
            slots=slots,
            bare=isolation == "bare",
        )
    except (runner.RunnerError, freeze_mod.FreezeError, RunnerError) as exc:
        raise _fail(exc) from exc
    click.echo(json.dumps(out, sort_keys=True))


# The frozen files `score` runs or reads that `verify_ci` leaves out. The rest of the frozen
# scorer files only make or check model calls, so a later change there must not stop a rescore.
SCORE_FILES = (
    freeze_mod.TIERS_FILE,
    "src/superclaude/cli/review/grader.py",
    "src/superclaude/cli/review/grader_eval/__init__.py",
    "src/superclaude/cli/review/grader_eval/arms.py",
    "src/superclaude/cli/review/grader_eval/batches.py",
    "src/superclaude/cli/review/grader_eval/freeze.py",
    "src/superclaude/cli/review/grader_eval/scorecard.py",
    "src/superclaude/cli/review/grader_eval/scoring.py",
    "src/superclaude/cli/review/decide/eval/stats.py",
)


def _require_frozen_score_files(layout) -> None:
    stored = freeze_mod.load_freeze(layout, freeze_mod.study_id_of(layout))
    frozen = {**stored["scorers"], **stored["arms"]}
    for rel in SCORE_FILES:
        path = layout.path(rel)
        if not path.is_file() or freeze_mod.sha256_file(path) != frozen.get(rel):
            raise freeze_mod.FreezeMismatch("score", rel)


def _require_complete(layout) -> None:
    """Refuse a half-run study: the frozen scorer would count each missing call as invalid."""
    study = freeze_mod.study_id_of(layout)
    doc = arms_mod.load_arms(
        layout.path(freeze_mod.ARMS_FILE), layout.path(freeze_mod.TIERS_FILE)
    )
    data = batches.load_cases(layout.path(freeze_mod.CASES_FILE))
    have = {
        (r["model"], r["case"], int(r["repeat"]))
        for r in freeze_mod.read_rows(layout, study)
        if r.get("scored") is True and r.get("study") == study
    }
    missing = sum(
        (model, batch["batch"], n) not in have
        for model, row in doc["models"].items()
        for batch in data["batches"]
        for n in range(1, int(doc["repeats"][row["size"]]) + 1)
    )
    if missing:
        raise click.ClickException(
            f"E-GRADER-EVAL: study {study} is incomplete: {missing} calls have no result row"
        )


@command.command("score")
@click.option("--resamples", default=10000, show_default=True, type=click.IntRange(1))
@click.pass_obj
def score_cmd(layout, resamples):
    """Compute the scores from results.jsonl; write scores.json and shipping.json."""
    try:
        freeze_mod.verify_ci(layout)  # cases, arms, plan and rows are the frozen ones
        _require_frozen_score_files(layout)  # and so is the scoring code
        _require_complete(layout)
        scores = scorecard.write_scores(layout, resamples=resamples)
        figures = shipping_figures(
            scores, arms_mod.load_tiers(layout.path(freeze_mod.TIERS_FILE))
        )
    except (freeze_mod.FreezeError, KeyError, StopIteration) as exc:
        raise _fail(exc) from exc
    out = freeze_mod.storage_dir(layout, scores["study_id"]) / "shipping.json"
    out.write_text(
        json.dumps(figures, indent=2, sort_keys=True) + "\n", encoding="utf-8"
    )
    click.echo(f"scored study {scores['study_id']}: {scores['result']}")
    click.echo(
        "shippable setups (an installed template resolves them): "
        + (", ".join(figures["fallback"]["shipped_candidates"]) or "none")
    )
