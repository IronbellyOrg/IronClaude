"""`superclaude review panel`: resolve and validate reviewer panel templates."""

from __future__ import annotations

import json
import sys

import click

from superclaude.cli.review import callers
from superclaude.cli.review import panel as pnl


@click.group(name="panel")
def command() -> None:
    """Resolve and validate the reviewer panel template."""


@command.command("resolve")
@click.option(
    "--template",
    "template",
    default=None,
    type=click.Path(dir_okay=False),
    help="Panel template file (whole-file replacement), or @NAME for a packaged template such as @live7.",
)
@click.option(
    "--tiers",
    "tiers_path",
    default=None,
    type=click.Path(dir_okay=False),
    help="Tier file (whole-file replacement).",
)
@click.option(
    "--env",
    "env",
    default=None,
    help="Environment name (default: $SUPERCLAUDE_REVIEW_ENV, gateway when T3Model01 is set, else anthropic-only).",
)
@click.option("--run-id", required=True, help="Review loop id; seeds the random slots.")
@click.option(
    "--kind",
    "kind",
    type=click.Choice(["first", "re-review"]),
    default="first",
    show_default=True,
)
@click.option(
    "--seed", type=int, default=None, help="Base seed instead of the run-id hash."
)
@click.option(
    "--sequence", type=int, default=None, help="Sequence number for round_robin slots."
)
@click.option(
    "--hard-exclude-class",
    "hard_classes",
    multiple=True,
    help="Model class (e.g. sonnet) that can never be picked; repeatable. Expands through the tier file's classes; case-insensitive.",
)
@click.option(
    "--strict-distinct/--no-strict-distinct",
    "strict_distinct",
    default=None,
    help="Never pick a model already chosen for an earlier reviewer (no repeat, no re-admission).",
)
@click.option(
    "--caller",
    default=None,
    help="Take template, environment and strict-distinct from this command's row of the settings file; a flag beats the row.",
)
@click.option(
    "--callers",
    "callers_path",
    default=None,
    type=click.Path(dir_okay=False),
    help="Settings file for --caller (default: $SUPERCLAUDE_REVIEW_CALLERS, else the packaged file).",
)
def resolve_cmd(
    template,
    tiers_path,
    env,
    run_id,
    kind,
    seed,
    sequence,
    hard_classes,
    strict_distinct,
    caller,
    callers_path,
) -> None:
    """Print the reviewers of a panel as JSON (schema review-panel-resolution/1)."""
    if callers_path and caller is None:
        raise click.UsageError("--callers needs --caller")
    try:
        named = {}
        if caller is not None:
            row, named = callers.load_row(caller, callers_path)
            template = row["template"] if template is None else template
            env = env or row["env"]
            if strict_distinct is None:
                strict_distinct = row["strict_distinct"]
        strict_distinct = bool(strict_distinct)
        panel = pnl.load_panel(template)
        tiers = pnl.load_tiers(tiers_path)
        errors = pnl.validate_panel(panel, tiers, sequence=sequence)
        # Only the packaged default falls back, and only for tiers a custom tier file lacks.
        if (
            errors
            and not template
            and pnl.find_path("panel") is None
            and all("is not defined in the tier file" in e for e in errors)
        ):
            missing = sorted(
                {s["tier"] for s in panel["slots"]} - set(tiers["aliases"])
            )
            click.echo(
                f"warning: your tier file does not define {', '.join(missing)}, which the default "
                f"panel '{panel['template_id']}' needs. Falling back to the 'classic' panel. To use "
                f"'{panel['template_id']}', add those tiers to your tier file (see "
                "review-tiers.default.json for the format).",
                err=True,
            )
            panel = pnl.packaged_panel("classic")
            errors = pnl.validate_panel(panel, tiers, sequence=sequence)
        if errors:
            raise ValueError("invalid panel template: " + "; ".join(errors))
        class_map = tiers.get("classes", {})
        known = sorted(set(class_map.values()))
        hard: list[str] = []
        for name in hard_classes:
            ids = [m for m, c in class_map.items() if c.lower() == name.lower()]
            if not ids:
                raise click.UsageError(
                    f"unknown class '{name}' for --hard-exclude-class "
                    f"(known classes: {', '.join(known) or 'none'})"
                )
            hard.extend(ids)
        env = pnl.select_env(env)
        out = pnl.resolve(
            panel,
            tiers,
            env,
            run_id,
            kind,
            seed,
            sequence,
            hard_exclude=hard,
            strict_distinct=strict_distinct,
        )
    except pnl.ExclusionExhausted as exc:
        raise click.ClickException(f"{type(exc).__name__}: {exc}") from exc
    except (ValueError, pnl.NoModelAvailable, OSError, json.JSONDecodeError) as exc:
        raise click.ClickException(str(exc)) from exc
    if caller is not None:
        settings = {
            "template_id": out["template_id"],
            "template_sha256": out["template_sha256"],
            "env": env,
            "strict_distinct": strict_distinct,
        }
        out.update(
            named,
            caller=caller,
            settings=settings,
            settings_sha256=pnl.sha256_json({"caller": caller, **settings}),
        )
    click.echo(json.dumps(out, indent=2, sort_keys=True))


@command.command("validate")
@click.argument("path", type=click.Path(exists=True, dir_okay=False))
@click.option(
    "--kind", type=click.Choice(["panel", "tiers"]), default="panel", show_default=True
)
def validate_cmd(path, kind) -> None:
    """Validate a panel template or tier file; exit 0 when valid, 1 when not."""
    try:
        with open(path, encoding="utf-8") as fh:
            obj = json.load(fh)
    except (OSError, json.JSONDecodeError) as exc:
        click.echo(f"{path}: cannot read: {exc}")
        sys.exit(1)
    errors = pnl.validate_tiers(obj) if kind == "tiers" else pnl.validate_panel(obj)
    for err in errors:
        click.echo(f"{path}: {err}")
    if errors:
        sys.exit(1)
    click.echo(f"{path}: valid {kind} file")


GRADER_RESOLUTION_SCHEMA = "review-grader-resolution/1"
GRADER_TEMPLATE_GLOB = "review-panel.grader-*.json"
# The grader commands import their helpers inside the functions, so the imports of this module
# (and the line numbers of the resolve command above) stay as they were.


def _data_dir():
    """The packaged data folder (a function so a test can point it elsewhere)."""
    from pathlib import Path

    return Path(pnl.__file__).resolve().parent / "data"


def _default_candidates(tiers: dict) -> list[dict]:
    """Every packaged template whose id starts with `grader-`, in file name order, validated."""
    out = []
    for path in sorted(_data_dir().glob(GRADER_TEMPLATE_GLOB)):
        panel = json.loads(path.read_text(encoding="utf-8"))
        errors = pnl.validate_panel(panel, tiers)
        if errors:
            raise ValueError(f"{path.name}: " + "; ".join(errors))
        out.append(panel)
    return out


@command.command("grader")
@click.option(
    "--judge-model",
    "judge_models",
    multiple=True,
    required=True,
    help="Model id of the judge the grader must not share a family with; repeatable.",
)
@click.option(
    "--candidates",
    "candidates",
    default=None,
    help="Comma separated panel templates (@NAME or a file), tried in order. Default: every packaged template whose id starts with grader-.",
)
@click.option("--run-id", required=True, help="Review loop id; seeds the random slots.")
@click.option(
    "--env",
    "env",
    default="gateway",
    show_default=True,
    help="Environment name; always explicit, never read from the shell.",
)
@click.option(
    "--tiers",
    "tiers_path",
    default=None,
    type=click.Path(dir_okay=False),
    help="Tier file (whole-file replacement).",
)
@click.option(
    "--evaluated",
    "evaluated_path",
    default=None,
    type=click.Path(dir_okay=False),
    help="Evaluated passing arms file (review-grader-evaluated/1); default the packaged data file.",
)
def grader_cmd(
    judge_models, candidates, run_id, env, tiers_path, evaluated_path
) -> None:
    """Pick a grader panel of another model family than the judge (schema review-grader-resolution/1).

    Exits 1 with the collision message when no candidate gives an evaluated grader of another
    family, and on an unknown model or environment."""
    from superclaude.cli.review import grader_select as gs

    try:
        tiers = pnl.load_tiers(tiers_path)
        if candidates:
            panels = [
                pnl.load_panel(c.strip()) for c in candidates.split(",") if c.strip()
            ]
        else:
            panels = _default_candidates(tiers)
        out = gs.select_grader(
            panels, list(judge_models), tiers, env, run_id, evaluated_path
        )
    except gs.GraderSelectError as exc:
        raise click.ClickException(f"{type(exc).__name__}: {exc}") from exc
    except (ValueError, pnl.NoModelAvailable, OSError, json.JSONDecodeError) as exc:
        raise click.ClickException(str(exc)) from exc
    result = {
        "schema": GRADER_RESOLUTION_SCHEMA,
        "judge_models": out["judge_models"],
        "judge_families": out["judge_families"],
        "environment": env,
        "template_id": out["template_id"],
        "resolution": out["resolution"],
        "arm": out["arm"],
        "rejected": out["rejected"],
    }
    click.echo(json.dumps(result, indent=2, sort_keys=True))


@command.command("aggregate")
@click.option(
    "--mode",
    "mode",
    type=click.Choice(["majority", "unanimous", "average"]),
    required=True,
    help="How the seats are combined: majority, unanimous or average.",
)
@click.argument(
    "seat_files", nargs=-1, required=True, type=click.Path(exists=True, dir_okay=False)
)
def aggregate_cmd(mode, seat_files) -> None:
    """Combine seat verdict files (one JSON object per seat: claim id to true for blocking)."""
    from pathlib import Path

    from superclaude.cli.review.grader import GraderError, aggregate

    seats: dict[str, dict] = {}
    try:
        for n, name in enumerate(seat_files, start=1):
            stem = Path(name).stem
            seat = stem
            while seat in seats:  # a later name must never replace an earlier seat
                seat, n = f"{stem}-{n}", n + 1
            seats[seat] = json.loads(Path(name).read_text(encoding="utf-8"))
            # checked here: grader.py is pinned by a frozen study record
            if not isinstance(seats[seat], dict):
                raise GraderError(f"seat {seat}: the file is not a JSON object")
        result = aggregate(seats, mode)
    except GraderError as exc:
        raise click.ClickException(f"GraderError: {exc}") from exc
    except (OSError, ValueError) as exc:
        raise click.ClickException(f"cannot read a seat file: {exc}") from exc
    click.echo(
        json.dumps(
            {
                "mode": mode,
                "seats": sorted(seats),
                "claims": {
                    cid: {
                        "verdict": r.verdict,
                        "score": r.score,
                        "votes": {"blocking": r.votes[0], "minor": r.votes[1]},
                    }
                    for cid, r in result.items()
                },
            },
            indent=2,
            sort_keys=True,
        )
    )
