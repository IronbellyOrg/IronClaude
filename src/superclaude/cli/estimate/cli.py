"""The ``superclaude estimate`` command group.

Each verb calls the entry point of one promoted evidence module with that
module's defaults (the estimation root is ``.dev/estimation`` under the working
directory) and prints the one-line result the module printed when run as a
script.
"""

from __future__ import annotations

import click

from superclaude.cli.estimate import (
    acquire,
    build_dataset,
    collect,
    estimate_table,
    rebuild,
    record_time,
    survey,
    table,
    transcripts,
    visibility,
)


@click.group(name="estimate")
def estimate_group() -> None:
    """Build and read the evidence behind the claim estimate."""


@estimate_group.command("survey")
def survey_command() -> None:
    """Survey the owner's repositories for claim comments (read-only GitHub)."""
    result = survey.run()
    click.echo(survey.summary_line(result))
    warning = survey.cap_warning(result)
    if warning:
        click.echo(warning, err=True)


@estimate_group.command("acquire")
def acquire_command() -> None:
    """Acquire the raw pages of every in-scope repository (read-only GitHub)."""
    result = acquire.run()
    for entry in result["repositories"]:
        click.echo(
            f"{entry['repository']} {entry['visibility']} "
            f"files per kind: {entry['files']} items: {entry['items']}"
        )


@estimate_group.command("build-dataset")
def build_dataset_command() -> None:
    """Build the dataset from the pending pages, then finalize the snapshot."""
    interval = (
        visibility.pending_root(visibility.NON_PUBLIC, visibility.ROOT)
        / "transcript-intervals.jsonl"
    )
    result = build_dataset.run(interval_path=interval)
    click.echo(
        f"included {result['included']}, excluded {result['excluded']}; "
        f"manifest policy {result['policy_sha256'][:12]}"
    )
    click.echo(f"snapshot {build_dataset.finalize()}")


@estimate_group.command("rebuild")
@click.argument("first_snapshot_id")
@click.option(
    "--rescan-transcripts",
    is_flag=True,
    help="Scan the session transcripts again instead of reading the interval file of the first snapshot.",
)
@click.option(
    "--projects",
    default=str(transcripts.PROJECTS),
    show_default=True,
    type=click.Path(file_okay=False),
    help="Folder of session transcripts; read only with --rescan-transcripts.",
)
def rebuild_command(
    first_snapshot_id: str, rescan_transcripts: bool, projects: str
) -> None:
    """Rebuild snapshot FIRST_SNAPSHOT_ID with the subsystem registry (no network)."""
    new = rebuild.rebuild(
        first_snapshot_id, projects=projects if rescan_transcripts else None
    )
    click.echo(f"new snapshot {new}")


@estimate_group.command("table")
@click.argument("folder", type=click.Path())
def table_command(folder: str) -> None:
    """Write table.json and table-report.md into the snapshot FOLDER."""
    result = table.run(folder)
    click.echo(
        f"table of snapshot {result['snapshot_id']}: "
        f"{result['counts']['records']} records, "
        f"{result['counts']['active_authoritative']} with authoritative "
        "active hours"
    )


@estimate_group.command("collect")
@click.option(
    "--root",
    default=str(visibility.ROOT),
    show_default=True,
    type=click.Path(file_okay=False),
    help="Estimation root; records go to <root>/shadow/.",
)
@click.option(
    "--checkout",
    "checkouts",
    multiple=True,
    type=click.Path(exists=True, file_okay=False),
    help="Another checkout to read besides this one and the orca worktrees.",
)
def collect_command(root: str, checkouts: tuple[str, ...]) -> None:
    """Copy the shadow records of claims into <root>/shadow/ (never overwrites)."""
    for line in collect.run(root, checkouts)["lines"]:
        click.echo(line)


@estimate_group.command("build-table")
@click.option(
    "--snapshot",
    required=True,
    type=click.Path(exists=True, file_okay=False),
    help="Finalized snapshot folder, for example .dev/estimation/dataset/<id>.",
)
@click.option(
    "--source-commit", required=True, help="Commit hash recorded in the header."
)
@click.option(
    "--out",
    default=str(estimate_table.TABLE_PATH),
    show_default=True,
    type=click.Path(dir_okay=False),
    help="Where to write the table.",
)
@click.option(
    "--definitions",
    default=str(estimate_table.DEFINITIONS_PATH),
    show_default=True,
    type=click.Path(exists=True, dir_okay=False),
    help="The definitions file whose hash goes into the header.",
)
@click.option(
    "--adopted-arm",
    default=None,
    help="Text the header records for the adopted arm (default: none, the header holds null).",
)
def build_table_command(
    snapshot: str,
    source_commit: str,
    out: str,
    definitions: str,
    adopted_arm: str | None,
) -> None:
    """Write the shipped reference table from a finalized SNAPSHOT."""
    try:
        result = estimate_table.run(
            snapshot, source_commit, out, definitions, adopted_arm
        )
    except (estimate_table.EstimateTableError, build_dataset.PolicyMismatch) as exc:
        raise click.ClickException(str(exc)) from exc
    head = result["header"]
    click.echo(
        f"wrote {out}: snapshot {head['snapshot_date']}, "
        f"{sum(len(f['classes']) for f in result['families'])} classes"
    )


def _limits(ctx, param, value):
    """``S1,S2,...`` as positive whole seconds; refused before anything is read."""
    if value is None:
        return None
    parts = value.split(",")
    if not all(part.isdecimal() and int(part) > 0 for part in parts):
        raise click.BadParameter("a comma list of positive whole seconds")
    return [int(part) for part in parts]


@estimate_group.command("record-time")
@click.argument("number", type=click.IntRange(min=1))
@click.option(
    "--limits",
    callback=_limits,
    help="Idle limits in seconds, as S1,S2,...; used for the printed totals only.",
)
def record_time_command(number: int, limits: list[int] | None) -> None:
    """Save the private working-time record of issue NUMBER (read-only GitHub)."""
    status, cause, record = record_time.record(number)
    line = f"RECORD {status} issue={number}"
    if cause:
        line += f" cause={cause}"
    if record:
        line += f" windows={len(record['windows'])} coverage={record['coverage']}"
    elif cause == "no_evidence":
        line += " coverage=unavailable"
    click.echo(line)
    if limits and record and status != "conflict":
        view = record_time.read_record(
            record["issue"], limits=limits, closed_at=record["closed_at"]
        )
        for totals in view["limits"]:
            click.echo(
                f"LIMIT {totals['limit_s']} active={totals['active_s']} "
                f"waiting={totals['waiting_s']} gaps={totals['gaps_over']} "
                f"coverage={view['coverage']} usable={'yes' if view['usable'] else 'no'}"
            )
    if status == "failed":
        raise SystemExit(1)
