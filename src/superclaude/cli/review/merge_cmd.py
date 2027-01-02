"""`superclaude review merge`: merge reviewer reports into the ledger and write the merged report."""

from __future__ import annotations

import json
import os
import shutil
import uuid

import click

from superclaude.cli.review import ledger as led
from superclaude.cli.review import ledger_files


def _read(path: str) -> str:
    try:
        with open(path, encoding="utf-8", newline="") as fh:
            return fh.read()
    except OSError as exc:
        raise click.ClickException(f"cannot read {path}: {exc}") from exc


def _publish(merged: str, out: str, ledger: dict, ledger_path: str) -> None:
    """Save the ledger, then move the report to `out`.

    The report is written to a temporary file first: a round cannot be merged twice, so a disk or
    permission error has to surface before the ledger advances.
    """
    tmp = f"{out}.{uuid.uuid4().hex}.tmp"  # plain open, so the report gets normal permissions
    try:
        os.makedirs(os.path.dirname(os.path.abspath(out)), exist_ok=True)
        with open(tmp, "x", encoding="utf-8") as fh:
            fh.write(merged)
        if os.path.exists(out):
            shutil.copymode(out, tmp)
        led.save(ledger, ledger_path)
    except BaseException as exc:
        if os.path.exists(tmp):
            os.unlink(tmp)
        if isinstance(exc, OSError):
            raise click.ClickException(
                f"nothing was published: cannot write {out} or {ledger_path}: {exc}"
            ) from exc
        raise
    try:
        os.replace(tmp, out)
    except OSError as exc:
        raise click.ClickException(
            f"the ledger is saved but the report could not be moved to {out}: {exc}; it is in {tmp}"
        ) from exc


@click.command(name="merge")
@click.option(
    "--ledger",
    "ledger_path",
    required=True,
    type=click.Path(dir_okay=False),
    help="Ledger file; created by round 1.",
)
@click.option(
    "--doc",
    "doc",
    default=None,
    type=click.Path(exists=True, dir_okay=False),
    help="The candidate reviewed in this round (one file).",
)
@click.option(
    "--files",
    "file_list",
    default=None,
    type=click.Path(exists=True, dir_okay=False),
    help="Several reviewed files, one 'repo path<TAB>content path' line each (instead of --doc).",
)
@click.option(
    "--round",
    "round_n",
    required=True,
    type=click.IntRange(min=1),
    help="Review number (1 to 4).",
)
@click.option(
    "--report",
    "reports",
    multiple=True,
    required=True,
    help="REVIEWER_ID=PATH of a reviewer report; repeat for each reviewer.",
)
@click.option(
    "--resolution",
    "resolution",
    default=None,
    type=click.Path(exists=True, dir_okay=False),
    help="Panel resolution JSON (model per reviewer).",
)
@click.option(
    "--out",
    "out",
    required=True,
    type=click.Path(dir_okay=False),
    help="Where to write the merged report.",
)
@click.option(
    "--cap",
    type=click.IntRange(min=1),
    default=4,
    show_default=True,
    help="Review cap used when round 1 creates the ledger.",
)
def command(
    ledger_path, doc, file_list, round_n, reports, resolution, out, cap
) -> None:
    """Merge the reviewer reports of one round; print the verdict, decision and Reviser brief ids as JSON."""
    if os.path.realpath(out) == os.path.realpath(ledger_path):
        raise click.UsageError("--out and --ledger must be different files")
    if (doc is None) == (file_list is None):
        raise click.UsageError("give exactly one of --doc and --files")
    models: dict[str, str] = {}
    resolved: dict = {}
    if resolution:
        try:
            resolved = json.loads(_read(resolution))
            models = {r["reviewer_id"]: r["model"] for r in resolved["reviewers"]}
        except (KeyError, TypeError, json.JSONDecodeError) as exc:
            raise click.ClickException(
                f"{resolution} is not a panel resolution: {exc}"
            ) from exc
    reviewers = []
    for item in reports:
        rid, sep, path = item.partition("=")
        if not sep or not rid or not path:
            raise click.ClickException(
                f"--report must be REVIEWER_ID=PATH, got {item!r}"
            )
        reviewers.append(
            {
                "reviewer_id": rid,
                "model": models.get(rid),
                "report_path": path,
                "text": _read(path),
            }
        )
    try:
        doc_text = (
            ledger_files.read_file_list(file_list, deletions=False)
            if file_list
            else _read(doc)
        )
        if os.path.exists(ledger_path):
            ledger = led.load(ledger_path)
        elif round_n == 1:
            ledger = led.new_ledger(doc, cap)
        else:
            raise click.ClickException(
                f"ledger {ledger_path} does not exist; round {round_n} needs the earlier rounds"
            )
        # `resolve --caller` adds the hash; a loop keeps the settings of its first round
        settings = resolved.get("settings_sha256")
        kept = ledger.get("settings_sha256")
        if kept and settings != kept:
            raise click.ClickException(
                f"nothing was merged: this ledger was started with review settings {kept}, "
                f"this round has {settings or 'none'}; resolve it with the same --caller and flags"
            )
        if settings and not ledger["rounds"]:
            ledger["settings_sha256"] = settings
        # --resolution names who has to report; only a file-list round enforces it
        result = led.merge_round(
            ledger,
            doc_text,
            round_n,
            reviewers,
            expected_reviewers=list(models) if resolution and file_list else None,
        )
        merged = led.render_merged_report(ledger, result, doc, doc_text, round_n)
        if resolved.get("callers_file"):
            merged = merged.replace(
                "\nreviewers:\n",
                f"\nsettings file: {resolved['callers_file']} sha256 "
                f"{resolved.get('callers_file_sha256')}\nreviewers:\n",
                1,
            )
    except led.LedgerError as exc:
        raise click.ClickException(str(exc)) from exc
    _publish(merged, out, ledger, ledger_path)
    printable = {k: v for k, v in result.items() if not k.startswith("_")}
    click.echo(json.dumps(printable, indent=1, sort_keys=True))
