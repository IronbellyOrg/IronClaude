"""`superclaude review identity`: record and check who answered each started reviewer.

`record` is for reviewers with no panel manifest (the older list and the document loop).
`check` says whether every started reviewer has its records; `review manifest advance
--stage published` runs the same check for a panel run.
"""

from __future__ import annotations

import json
import shlex
from collections.abc import Mapping, Sequence
from pathlib import Path
from typing import Any

import click
import yaml

from superclaude.cli.review import identity as idn
from superclaude.cli.review import manifest as mf
from superclaude.cli.review import panel as pnl

STEPS = (idn.REFLECT_STEP, "document-loop")
# Why the older list stands in for a requested panel.
REPLACED_PANEL = (
    "resolve_failed",
    "no_launch_option",
    "agent_file_missing",
    "launch_check_failed",
)
_ADVANCE = "superclaude review manifest advance"


def _model_list(resolution: Mapping[str, Any]) -> Mapping[str, Any]:
    """The model list in effect, matched to ``resolution``, the saved reviewer choice.

    The list may come from the repository under review. When it cannot be loaded and the
    choice carries no fingerprint of its list, the packaged one stands in, with a warning.
    """
    try:
        tiers = pnl.load_tiers()
    except (ValueError, OSError, RecursionError) as exc:
        if resolution.get("tiers_sha256"):
            raise
        click.echo(
            f"warning: cannot load the model list, using the packaged one: {exc}",
            err=True,
        )
        tiers = pnl.packaged_tiers()
    return idn.require_same_tiers(resolution, tiers)


@click.group(name="identity")
def command() -> None:
    """Who was asked to review, and which model answered."""


@command.command("record")
@click.option("--out", required=True, type=click.Path(file_okay=False))
@click.option("--run-id", required=True)
@click.option("--step", required=True, type=click.Choice(STEPS))
@click.option("--round", "round_", required=True, type=click.IntRange(min=1))
@click.option("--reviewer-id", required=True)
@click.option(
    "--agent-id",
    default=None,
    help="The id of the started reviewer; none when it failed to start.",
)
@click.option(
    "--resolution",
    default=None,
    type=click.Path(exists=True, dir_okay=False),
    help="The saved `review panel resolve` output the reviewer comes from.",
)
@click.option(
    "--requested",
    default=None,
    type=click.Choice(idn.SHORT_NAMES),
    help="The short name an older-list reviewer was started on.",
)
@click.option(
    "--replaced-panel",
    default=None,
    type=click.Choice(REPLACED_PANEL),
    help="The older list ran in place of a requested panel, for this reason.",
)
@click.option(
    "--reask",
    is_flag=True,
    help="The one extra call for a broken findings block; written as attempt 2.",
)
@click.option(
    "--failure-reason",
    default=None,
    help="A short code for why the reviewer failed, such as agent_type_not_found.",
)
def record_cmd(
    out,
    run_id,
    step,
    round_,
    reviewer_id,
    agent_id,
    resolution,
    requested,
    replaced_panel,
    reask,
    failure_reason,
) -> None:
    """Write one reviewer's row to <out>/panel/telemetry/. A repeat adds nothing."""
    if (resolution is None) == (requested is None):
        raise click.UsageError("give exactly one of --resolution and --requested")
    attempt = 2 if reask else 1
    context = {}
    if replaced_panel:
        context["replaced_panel"] = replaced_panel
    if reask:
        context["purpose"] = "reask"
    if failure_reason:
        context["failure_reason"] = failure_reason  # the row has no other place for it
    try:
        saved, seat = {}, None
        if resolution:
            saved = idn.read_resolution(resolution)
            seat = idn.seat_of(saved, reviewer_id)
            if seat is None:
                raise idn.IdentityError(
                    f"{reviewer_id!r} is not a reviewer of {resolution}"
                )
            requested = seat.get("model") or ""
        with idn.locked(out):
            rows = idn.read_rows(out, run_id)
            record_id = idn.row_id(run_id, step, round_, reviewer_id, attempt)
            held = next((r for r in rows if r.get("record_id") == record_id), None)
            if held is not None:
                # the first stored value is final: no second read of the log
                if (
                    agent_id
                    and (held.get("model_identity") or {}).get("agent_id") != agent_id
                ):
                    raise idn.IdentityError(
                        f"{reviewer_id!r} already has a usage-log row for another agent id"
                    )
                result, status = "noop", held["call_evidence"]["status"]
            else:
                record = idn.observe(
                    requested,
                    agent_id,
                    _model_list(saved),
                    seat=seat,
                    replaced_panel=bool(replaced_panel),
                    failure_reason=failure_reason,
                )
                row = idn.telemetry_row(
                    run_id=run_id,
                    step=step,
                    round_=round_,
                    reviewer_id=reviewer_id,
                    attempt=attempt,
                    record=record,
                    resolution=saved,
                    seat=seat,
                    launch=idn.launch_name(seat) if seat else requested,
                    context=context,
                )
                idn.row_is_new(rows, row)
                idn.append_row(out, row)
                result, status = "recorded", record["status"]
    except (ValueError, OSError) as exc:  # IdentityError is a ValueError
        raise click.ClickException(f"{type(exc).__name__}: {exc}") from exc
    click.echo(
        json.dumps(
            {"result": result, "record_id": record_id, "status": status}, sort_keys=True
        )
    )


def _panel_manifest(out: Path, run_id: str) -> dict[str, Any] | None:
    """The manifest of this run under the panel engine; one of another run counts as none."""
    path = out / "panel" / "manifest.json"
    if not path.is_file():
        return None
    manifest = mf.load(path)
    errors = mf.validate(manifest)
    if errors:
        raise mf.Invalid("; ".join(errors))
    if manifest["run_id"] != run_id or manifest["t2_engine_effective"] != "panel":
        return None
    return manifest


def _attempt_number(attempt_id: str) -> int | str:
    return int(attempt_id) if attempt_id.isdigit() else attempt_id


def _manifest_records(
    out: Path, manifest: dict[str, Any], rows: list[dict[str, Any]]
) -> tuple[list[dict[str, Any]], list[dict[str, str]], set[str]]:
    """``(records, gaps, row ids covered)`` of the panel manifest's collected attempts."""
    records: list[dict[str, Any]] = []
    gaps: list[dict[str, str]] = []
    covered: set[str] = set()
    collected = [a for a in manifest["attempts"] if a["stage"] == "collected"]
    latest = {a["reviewer_id"]: a for a in collected}
    base = f"{_ADVANCE} --out {shlex.quote(str(out))} --stage collected"
    if manifest["state"] != mf.FAILED:
        resolved = manifest.get("reviewers_resolved") or 0
        seats = idn.read_resolution(out / "panel" / "resolution.json").get("reviewers")
        ids = [s.get("reviewer_id") for s in (seats or [])[:resolved]]
        missing = [rid for rid in ids if rid not in latest]
        if not missing and len(latest) < resolved:
            missing = ["<id>"] * (resolved - len(latest))
        for rid in missing:
            gaps.append(
                {
                    "what": f"no recorded attempt for reviewer {rid}",
                    "repair": f"{base} --reviewer-id {rid} --attempt-id 1 "
                    "--completion <state> --agent-id <agent id>",
                }
            )
    on_file = {r.get("record_id") for r in rows}
    for attempt in collected:
        rid, number = attempt["reviewer_id"], attempt["attempt_id"]
        repair = (
            f"{base} --reviewer-id {rid} --attempt-id {number} "
            f"--completion {attempt['completion']}"
        )
        identity = attempt.get("identity")
        if not identity:
            if latest[rid] is attempt:
                gaps.append(
                    {
                        "what": f"no identity record for reviewer {rid}",
                        "repair": f"{repair} --agent-id <agent id>",
                    }
                )
            continue
        record_id = idn.row_id(
            manifest["run_id"],
            idn.REFLECT_STEP,
            manifest["invocation"],
            rid,
            _attempt_number(number),
        )
        covered.add(record_id)
        records.append(
            {
                "reviewer_id": rid,
                "attempt": _attempt_number(number),
                "completion": attempt["completion"],
                **identity,
            }
        )
        if record_id not in on_file:
            gaps.append(
                {"what": f"no usage-log row for reviewer {rid}", "repair": repair}
            )
    if manifest["state"] != mf.FAILED and "collected" not in manifest["stages"]:
        gaps.append({"what": "the collected stage is not closed", "repair": base})
    return records, gaps, covered


def _row_record(row: dict[str, Any]) -> dict[str, Any]:
    """A usage-log row in the shape of an identity record (a refused name reads as null)."""
    extra, evidence = row.get("model_identity") or {}, row.get("call_evidence") or {}
    return {
        "reviewer_id": row.get("reviewer_id"),
        "attempt": extra.get("attempt"),
        "requested_model": (row.get("model") or {}).get("resolved") or "",
        "served_model": evidence.get("served_model"),
        "proof": evidence.get("proof"),
        "status": evidence.get("status"),
        "fallback_used": extra.get("fallback_used"),
        "fallback_from": extra.get("fallback_from"),
        "agent_id": extra.get("agent_id"),
        "reason": (row.get("context") or {}).get("failure_reason") or "",
        "purpose": (row.get("context") or {}).get("purpose"),
        "round": row.get("round"),
        # no start or a recorded failure reason: the reviewer did not finish
        "completion": "failed"
        if (row.get("context") or {}).get("failure_reason") or not extra.get("agent_id")
        else "complete",
    }


def _reports_unmet_floor(contract: str | Path) -> bool:
    """Whether the result file says the run is partial because of the class floor."""
    try:
        data = yaml.safe_load(Path(contract).read_text(encoding="utf-8"))
    except yaml.YAMLError as exc:
        raise idn.IdentityError(f"cannot read {contract}: {exc}") from exc
    if not isinstance(data, dict):
        return False
    degraded = data.get("degraded_components")
    return (
        data.get("status") == "partial"
        and isinstance(degraded, list)
        and "t2_floor_unmet" in degraded
    )


def run_check(
    out: str | Path,
    run_id: str,
    agent_ids: Sequence[str] = (),
    failed: Sequence[str] = (),
    contract: str | Path | None = None,
) -> dict[str, Any]:
    """Whether every started reviewer has its records; ``gaps`` holds what is missing.

    One run is checked. With a panel manifest it is the manifest's invocation, so rows of an
    earlier one are not read. Without it, the current round is the latest round among the given
    agent ids: a failed reviewer and the model counts are judged on that round.
    When the class floor is unmet, ``contract``, the result file, has to say so.
    """
    out = Path(out)
    rows = idn.read_rows(out, run_id)
    records: list[dict[str, Any]] = []
    gaps: list[dict[str, str]] = []
    covered: set[str] = set()
    try:
        manifest = _panel_manifest(out, run_id)
    except mf.ManifestError as exc:
        manifest = None
        gaps.append(
            {
                "what": f"the manifest cannot be read: {exc}",
                "repair": f"superclaude review manifest validate --out {shlex.quote(str(out))}",
            }
        )
    if manifest is not None:
        rows = [r for r in rows if r.get("round") == manifest["invocation"]]
        records, more, covered = _manifest_records(out, manifest, rows)
        gaps += more
    records += [_row_record(r) for r in rows if r.get("record_id") not in covered]

    record_cmd_line = (
        f"superclaude review identity record --out {shlex.quote(str(out))} "
        f"--run-id {shlex.quote(run_id)} --step <step> --round <n>"
    )
    source = "(--resolution <file> | --requested <short name>)"
    agents = {r.get("agent_id") for r in records}
    for agent in agent_ids:
        if agent not in agents:
            gaps.append(
                {
                    "what": f"no record for agent id {agent}",
                    "repair": f"{record_cmd_line} --reviewer-id <id> "
                    f"--agent-id {shlex.quote(agent)} {source}",
                }
            )
    rounds = [
        r["round"] for r in records if "round" in r and r["agent_id"] in agent_ids
    ]
    if manifest is None and rounds:
        records = [r for r in records if r.get("round") == max(rounds)]
    reviewers = {r.get("reviewer_id") for r in records}
    for rid in failed:
        if rid not in reviewers:
            gaps.append(
                {
                    "what": f"no record for failed reviewer {rid}",
                    "repair": f"{record_cmd_line} --reviewer-id {shlex.quote(rid)} {source}",
                }
            )
    # one record per reviewer for the counts: its latest attempt, the extra re-ask call aside
    seats = {r["reviewer_id"]: r for r in records if r.get("purpose") != "reask"}
    counts = idn.distinct_models(seats.values())
    floor = idn.class_result(
        [r for rid, r in seats.items() if rid not in failed],
        _model_list(idn.read_resolution(out / "panel" / "resolution.json")),
        (manifest or {}).get("author_class"),
    )
    if contract is not None and floor["floor_unmet"]:
        if not _reports_unmet_floor(contract):
            gaps.append(
                {
                    "what": "the class floor is unmet and the result file does not say so",
                    "repair": "set status: partial, add t2_floor_unmet to "
                    f"degraded_components in {shlex.quote(str(contract))} and open "
                    "REPORT.md with the banner",
                }
            )
    return {
        **floor,
        "ok": not gaps,
        "gaps": gaps,
        "records": records,
        "distinct_requested": counts["requested"],
        "distinct_served": counts["served"],
    }


@command.command("check")
@click.option("--out", required=True, type=click.Path(file_okay=False))
@click.option("--run-id", required=True)
@click.option(
    "--agent-id",
    "agent_ids",
    multiple=True,
    help="The agent id of each started reviewer; repeatable.",
)
@click.option(
    "--failed",
    multiple=True,
    help="The reviewer id of each reviewer that failed; repeatable.",
)
@click.option(
    "--contract",
    default=None,
    type=click.Path(exists=True, dir_okay=False),
    help="The run's return-contract.yaml.",
)
def check_cmd(out, run_id, agent_ids, failed, contract) -> None:
    """Print the records and their gaps as JSON; exit 0 when nothing is missing, else 1."""
    try:
        result = run_check(out, run_id, agent_ids, failed, contract)
    except (ValueError, OSError) as exc:
        raise click.ClickException(f"{type(exc).__name__}: {exc}") from exc
    click.echo(json.dumps(result, indent=2, sort_keys=True))
    if not result["ok"]:
        raise SystemExit(1)
