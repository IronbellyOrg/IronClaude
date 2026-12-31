"""The ``superclaude issue-pipeline`` command group.

Verbs only sequence calls into the package and print closed result words; no
verb prints file or GitHub text, except that `adopt-create` and `adopt-mark` print
the adoption row, which for a round above the limit holds the free-text approval
values the caller gave.
"""

from __future__ import annotations

import hashlib
import json
import os
from collections.abc import Callable
from datetime import datetime, timezone
from pathlib import Path
from typing import Any

import click

from superclaude.cli.issue_watch import cycle, predicates, record
from superclaude.cli.issue_watch import github as gh
from superclaude.cli.issue_watch.runner import Runner, SubprocessRunner

from . import (
    approval_line,
    approval_record,
    claim_status,
    complete,
    discover,
    handoff,
    plan_hash,
    reads,
    release,
    route_floor,
    stage_predicates,
    stage_steps,
    start_mark,
)

_EXIT_REFUSED = 1
_EXIT_CONFIG = 2
_GH_TIMEOUT_S = 60.0
_UNSUCCESSFUL = ("blocked", "failed", "conflict")
_EXIT_LOCK_HELD = 75  # the watcher's own code for a held lock
# What a round above the limit needs; the option help, the round-limit text and the
# approval refusals all use these words.
ROUND_APPROVAL_PHRASE = "the person's quoted words, their date and their source"


def _run_record(action: Callable[[], dict[str, Any]]) -> None:
    """Print the closed JSON result of one record verb, or one closed refusal."""
    try:
        result = action()
    except approval_record.ApprovalError as exc:
        if exc.reason == "lock-held":
            click.echo("lock-held, retry")
            raise SystemExit(_EXIT_LOCK_HELD) from None
        click.echo(f"refused:{exc.reason}")
        if exc.reason == "round-limit" and exc.next_round is not None:
            click.echo(
                f"a person must decide: {exc.next_round - 1} rounds of this issue and stage are "
                f"used; round {exc.next_round} opens only after a person says yes to the "
                f"coordinator, which runs adopt-create with --round {exc.next_round}, "
                f"--approval-words, --approval-date (YYYY-MM-DD) and --approval-source, which store "
                f"{ROUND_APPROVAL_PHRASE} in the adoption row, and then starts the worker"
            )
        elif exc.reason in ("approval-missing", "bad-approval"):
            click.echo(
                f"a round above 3 needs {ROUND_APPROVAL_PHRASE}: pass --approval-words, "
                f"--approval-date (YYYY-MM-DD) and --approval-source; nothing was written"
            )
        raise SystemExit(_EXIT_REFUSED) from None
    click.echo(json.dumps(result, sort_keys=True))
    # a blocked, failed or conflict result still prints its JSON and exits 1
    if result.get("status") in _UNSUCCESSFUL:
        raise SystemExit(_EXIT_REFUSED)


_DIR = click.argument("approvals_dir", type=click.Path())
_ISSUE = click.option("--issue", type=click.IntRange(min=1), required=True)
_STAGE = click.option("--stage", default="plan", show_default=True)
_PLAN_HASH = click.option(
    "--plan-hash", "plan_hash_value", required=True, help="64 lowercase hex."
)


@click.group(name="issue-pipeline")
def issue_pipeline_group() -> None:
    """Approval core for a coordinator-started plan-writing worker."""


@issue_pipeline_group.command("plan-hash")
@click.argument("report_dir", type=click.Path())
@click.argument("names", nargs=-1)
def plan_hash_command(report_dir: str, names: tuple[str, ...]) -> None:
    """Print the ordered plan file list and the plan hash of REPORT_DIR."""
    try:
        ordered, digest = plan_hash.compute(report_dir, list(names))
    except plan_hash.PlanHashError as exc:
        click.echo(f"refused:{exc.reason}")
        raise SystemExit(_EXIT_REFUSED) from None
    for name in ordered:
        click.echo(f"file: {name}")
    click.echo(f"plan-sha256: {digest}")


@issue_pipeline_group.command("check-approval")
@click.argument("report_dir", type=click.Path())
@click.argument("names", nargs=-1)
@click.option("--line", "line", required=True, help="The approval text, matched whole.")
@click.option(
    "--issue",
    type=click.IntRange(min=1),
    default=None,
    help="Also require this issue number in the record id.",
)
def check_approval_command(
    report_dir: str, names: tuple[str, ...], line: str, issue: int | None
) -> None:
    """Print ok or a closed refusal for the approval LINE against the plan files."""
    result = approval_line.check(report_dir, list(names), line, issue)
    click.echo(result)
    if result != approval_line.OK:
        raise SystemExit(_EXIT_REFUSED)


@issue_pipeline_group.command("init")
@_DIR
def init_command(approvals_dir: str) -> None:
    """Create the approvals directory (0700) and its lock file (0600)."""
    try:
        approval_record.init_dir(approvals_dir)
    except approval_record.ApprovalError as exc:
        click.echo(f"refused:{exc.reason}")
        raise SystemExit(_EXIT_REFUSED) from None
    click.echo("ok")


_ROUND = click.option(
    "--round",
    "round_number",
    type=click.IntRange(min=1),
    default=None,
    help=("The round to mark; with none, the latest round."),
)


@issue_pipeline_group.command("adopt-create")
@_DIR
@_ISSUE
@_STAGE
@click.option("--repo", required=True, help="owner/name; names the issue's start mark.")
@click.option(
    "--round",
    "round_number",
    type=click.IntRange(min=1),
    default=None,
    help=(
        "The round to open; with none, the next one (refused as round-limit after 3 "
        "rounds). The coordinator passes --round only for a round that a person approved "
        "in their own words. A round above 3 also needs --approval-words, --approval-date "
        f"(YYYY-MM-DD) and --approval-source: {ROUND_APPROVAL_PHRASE}, which are stored "
        "in the adoption row; the call is refused as approval-missing when one is absent "
        "or blank. The values are a record: the command cannot check that the words are "
        "real."
    ),
)
@click.option(
    "--approval-words",
    default=None,
    help=f"For a round above 3: the quoted words, one of {ROUND_APPROVAL_PHRASE}.",
)
@click.option(
    "--approval-date",
    default=None,
    help=f"For a round above 3: the date (YYYY-MM-DD), one of {ROUND_APPROVAL_PHRASE}.",
)
@click.option(
    "--approval-source",
    default=None,
    help=(
        "For a round above 3: the source (where the person said it), one of "
        f"{ROUND_APPROVAL_PHRASE}."
    ),
)
def adopt_create_command(
    approvals_dir: str,
    issue: int,
    stage: str,
    repo: str,
    round_number: int | None,
    approval_words: str | None,
    approval_date: str | None,
    approval_source: str | None,
) -> None:
    """Reserve a round of (issue, stage); only a `created` result may start a worker."""
    _run_record(
        lambda: approval_record.adopt_create(
            approvals_dir,
            issue,
            stage,
            repo=repo,
            round=round_number,
            approval_words=approval_words,
            approval_date=approval_date,
            approval_source=approval_source,
        )
    )


@issue_pipeline_group.group("start-mark")
def start_mark_group() -> None:
    """The one start mark per issue: who started it, a person or the coordinator."""


@start_mark_group.command("show")
@click.option("--repo", required=True, help="owner/name.")
@_ISSUE
def start_mark_show_command(repo: str, issue: int) -> None:
    """Print the issue's start mark, or `{"mark": null}`; reads only."""

    def action() -> dict[str, Any]:
        try:
            mark = start_mark.read(repo, issue)
        except start_mark.MarkInvalid as exc:
            raise approval_record.ApprovalError(exc.reason) from None
        return {"mark": None} if mark is None else mark

    _run_record(action)


@start_mark_group.command("register")
@_DIR
@click.option("--repo", required=True, help="owner/name.")
def start_mark_register_command(approvals_dir: str, repo: str) -> None:
    """Mark every adopted issue of APPROVALS_DIR and record the folder (run once)."""
    _run_record(lambda: approval_record.register_start_marks(approvals_dir, repo))


@issue_pipeline_group.command("adopt-mark")
@_DIR
@_ISSUE
@_STAGE
@click.option(
    "--state", type=click.Choice(["started", "uncertain", "settled"]), required=True
)
@click.option(
    "--dispatch-id", default=None, help="Required for `started` and `settled`."
)
@_ROUND
def adopt_mark_command(
    approvals_dir: str,
    issue: int,
    stage: str,
    state: str,
    dispatch_id: str | None,
    round_number: int | None,
) -> None:
    """Mark the adoption row `started` (with the Dispatch id), `uncertain` or `settled` (with the same Dispatch id)."""
    _run_record(
        lambda: approval_record.adopt_mark(
            approvals_dir, issue, stage, state, dispatch_id, round=round_number
        )
    )


# --- handoff: the claim's durable record for the coordinator ----------------------

_HANDOFF_DIR = click.argument("issue_dir", type=click.Path())


def _check_issue_dir(issue_dir: str, issue: int) -> None:
    """The claim issue folder's basename must be the issue number."""
    if os.path.basename(os.path.normpath(issue_dir)) != str(issue):
        raise handoff.HandoffError("issue-dir-mismatch")


def _read_input(
    name: str, path: str | None, required: bool
) -> tuple[dict[str, str], bytes]:
    """``({path, sha256}, bytes)`` of one input file, read once.

    An absent input is allowed only when not required. The route floor check decodes the same
    bytes that the stored sha256 is taken from, so the check and the record never disagree.
    """
    if path is None:
        if required:
            raise handoff.HandoffError("input-missing")
        return {"path": name, "sha256": hashlib.sha256(b"").hexdigest()}, b""
    try:
        data = Path(path).read_bytes()
    except OSError:
        raise handoff.HandoffError("input-unreadable") from None
    return {
        "path": os.path.abspath(path),
        "sha256": hashlib.sha256(data).hexdigest(),
    }, data


def _route_floor_gate(data: dict[str, bytes]) -> None:
    """Refuse a ready handoff whose ``next-steps.md`` breaks the route floor (offline).

    ``data`` holds the bytes of the three inputs. A violation is ``route-floor``; an input
    that is not UTF-8 text is ``route-floor-unchecked``. The ``--stage`` option and the level
    are never inputs: the stage exemption is read from the rendered launch prompt only.
    """
    try:
        summary = data["issue-summary.md"].decode("utf-8")
        next_steps = data["next-steps.md"].decode("utf-8")
        prompt = data["launch-prompt.md"].decode("utf-8")
    except UnicodeDecodeError:
        raise handoff.HandoffError("route-floor-unchecked") from None
    result = route_floor.decide(summary, next_steps, launch_prompt_text=prompt)
    if result.floor == route_floor.VIOLATED:
        raise handoff.HandoffError("route-floor")


def _claim_origin_now(
    repo: str, issue: int, claim_started_at: datetime
) -> tuple[str, str | None]:
    """``(origin, warning)`` of a claim, from the watcher's store; reads files only.

    Any fault in finding the watcher config of ``repo`` or in loading its store gives
    ``manual`` with the warning ``watcher-store-unreadable``.
    """
    fault = "manual", "watcher-store-unreadable"
    try:
        config_path = _config_for_repo(repo) or Path(_DEFAULT_CONFIG)
        state_dir, config_repo = _load_pending_inputs(config_path.expanduser())
        if config_repo.lower() != repo.lower():
            return fault
        doc = record.FileStore(state_dir).load()
    except (cycle.ConfigError, record.StoreError, OSError, ValueError, RuntimeError):
        return fault
    return discover.claim_origin(doc.entries.get(issue), claim_started_at), None


def _mark_owner(repo: str, issue: int) -> str | None:
    """``hand``, ``coordinator``, ``invalid`` or None: who holds the issue's start mark."""
    try:
        mark = start_mark.read(repo, issue)
    except start_mark.MarkInvalid:
        return "invalid"
    return None if mark is None else mark["owner"]


@issue_pipeline_group.command("handoff-create")
@_HANDOFF_DIR
@_ISSUE
@click.option("--repo", required=True, help="owner/name.")
@_STAGE
@click.option("--level", required=True, help="worktree, full or full-submit.")
@click.option(
    "--submit", is_flag=True, help="With level full: the level is full-submit."
)
@click.option("--outcome", required=True, help="ready, blocked or failed.")
@click.option("--reason", default=None, help="Closed code; required unless ready.")
@click.option("--path", "worktree_path", default=None, help="Required when ready.")
@click.option("--branch", default=None, help="Required when ready.")
@click.option(
    "--match-key", default=None, help="Omitted when the worktree was newly created."
)
@click.option("--claim-started-at", default=None, help="UTC time; required when ready.")
@click.option("--claim-terminal", default=None)
@click.option("--claim-session", default=None)
@click.option("--first-tab", default="unknown", show_default=True)
@click.option("--worktree-status", default="none", show_default=True)
@click.option("--warning", "warnings", multiple=True)
@click.option("--launch-prompt", default=None, type=click.Path())
@click.option("--next-steps", default=None, type=click.Path())
@click.option("--issue-summary", default=None, type=click.Path())
def handoff_create_command(
    issue_dir: str,
    issue: int,
    repo: str,
    stage: str,
    level: str,
    submit: bool,
    outcome: str,
    reason: str | None,
    worktree_path: str | None,
    branch: str | None,
    match_key: str | None,
    claim_started_at: str | None,
    claim_terminal: str | None,
    claim_session: str | None,
    first_tab: str,
    worktree_status: str,
    warnings: tuple[str, ...],
    launch_prompt: str | None,
    next_steps: str | None,
    issue_summary: str | None,
) -> None:
    """Write the handoff record of ISSUE_DIR (the claim's issue folder); never replaces one.

    A ``ready`` call for a claim the watcher did not launch writes ``blocked`` with
    reason ``manual-claim`` instead (issue 985); when that record is ``written`` or
    ``already`` there, ``outcome``, ``record_reason`` and ``start_mark`` are printed
    too. A ``ready`` call whose claim time is not a real time is ``bad-claim``.
    """

    def action() -> dict[str, Any]:
        _check_issue_dir(issue_dir, issue)
        ready = outcome == "ready"
        if ready and not (worktree_path and branch and claim_started_at):
            raise handoff.HandoffError("ready-fields-missing")
        eff_level = level
        if submit:
            if level not in ("full", "full-submit"):
                raise handoff.HandoffError("bad-level")
            eff_level = "full-submit"
        paths = {
            "launch-prompt.md": launch_prompt,
            "next-steps.md": next_steps,
            "issue-summary.md": issue_summary,
        }
        entries: dict[str, dict[str, str]] = {}
        texts: dict[str, bytes] = {}
        for name, p in paths.items():
            entries[name], texts[name] = _read_input(name, p, ready)
        # The floor check runs after the refusals this function makes (issue-dir-mismatch,
        # ready-fields-missing, bad-level for --submit, input-missing, input-unreadable) and
        # before the setup refusals inside handoff.create (bad-repo, bad-stage and the rest),
        # so an input that breaks the floor and also has one of those faults reports
        # route-floor. It runs only for a ready handoff with a known level: an unknown level
        # skips it and is refused by handoff.create as bad-level. It runs before
        # handoff.create writes.
        if ready and eff_level in handoff.LEVELS:
            _route_floor_gate(texts)
        written_outcome, written_reason = outcome, reason
        warning: str | None = None
        rewritten = False
        if ready:
            try:
                started = predicates.parse_utc(claim_started_at)
            except ValueError:
                # the record writer checks the shape only, so refuse here: a time that
                # cannot be judged must never leave the record ``ready``
                raise handoff.HandoffError("bad-claim") from None
            origin, warning = _claim_origin_now(repo, issue, started)
            if origin != "watcher":
                rewritten = True
                written_outcome, written_reason = "blocked", handoff.MANUAL_CLAIM
        result = handoff.create(
            issue_dir,
            {
                "repo": repo,
                "issue": issue,
                "stage": stage,
                "level": eff_level,
                "outcome": written_outcome,
                "reason": written_reason,
                "worktree_path": worktree_path,
                "worktree_key": match_key,
                "branch": branch,
                "claim": {
                    "operation_id": None,
                    "session_id": claim_session,
                    "terminal": claim_terminal,
                    # a failed or blocked claim may have no start time: use now
                    "started_at": claim_started_at
                    or handoff.open_claim_start(
                        issue_dir,
                        {
                            "repo": repo,
                            "issue": issue,
                            "stage": stage,
                            "outcome": outcome,
                            "worktree_key": match_key,
                        },
                        claim_session,
                        claim_terminal,
                    )
                    or approval_record.utc_now(),
                },
                "inputs": entries,
                "worktree": {
                    "status": worktree_status,
                    "first_tab": first_tab,
                    "warnings": list(warnings),
                },
            },
        )
        # these keys describe the stored record, so a call that stored none has none
        if rewritten and result["status"] in ("written", "already"):
            result["outcome"] = written_outcome
            result["record_reason"] = written_reason
            result["start_mark"] = _mark_owner(repo, issue)
            if warning:
                result["warning"] = warning
        return result

    _run_record(action)


@issue_pipeline_group.command("steps-check")
@click.option("--next-steps", "next_steps", required=True, type=click.Path())
@click.option("--stage", required=True, type=click.Choice(stage_steps.STAGES))
@click.option("--level", required=True, type=click.Choice(stage_steps.LEVELS))
def steps_check_command(next_steps: str, stage: str, level: str) -> None:
    """Print `ok sha256=<hex>` of the checked bytes, or `refused:<reason>`; writes nothing."""
    reason: str | None
    try:
        data = Path(next_steps).read_bytes()  # read once: check and hash the same bytes
    except FileNotFoundError:
        data, reason = b"", stage_steps.MISSING
    except OSError:
        data, reason = b"", stage_steps.UNREADABLE
    else:
        reason = stage_steps.check_bytes(data, stage, level)
    if reason is not None:

        def refuse() -> dict[str, Any]:
            raise approval_record.ApprovalError(reason)

        _run_record(refuse)
    click.echo(f"ok sha256={hashlib.sha256(data).hexdigest()}")


@issue_pipeline_group.command("handoff-show")
@_HANDOFF_DIR
@_ISSUE
def handoff_show_command(issue_dir: str, issue: int) -> None:
    """Print every handoff record of ISSUE_DIR with its inputs, outcome, level and state."""

    def action() -> dict[str, Any]:
        _check_issue_dir(issue_dir, issue)
        return {"handoffs": handoff.read_all(issue_dir)}

    _run_record(action)


@issue_pipeline_group.command("handoff-mark")
@_HANDOFF_DIR
@_ISSUE
@click.option("--handoff-id", required=True)
@click.option("--expect-revision", type=click.IntRange(min=1), required=True)
@click.option(
    "--to", "to_state", default=None, help="The next state; omit to write --set only."
)
@click.option(
    "--set",
    "set_pairs",
    multiple=True,
    help="key=value, one of the closed progress keys (repeat).",
)
def handoff_mark_command(
    issue_dir: str,
    issue: int,
    handoff_id: str,
    expect_revision: int,
    to_state: str | None,
    set_pairs: tuple[str, ...],
) -> None:
    """Move one handoff record forward and/or write its closed progress keys."""

    def action() -> dict[str, Any]:
        _check_issue_dir(issue_dir, issue)
        sets: dict[str, Any] = {}
        for pair in set_pairs:
            key, sep, value = pair.partition("=")
            if not sep or not key or key in sets:
                raise handoff.HandoffError("bad-set")
            sets[key] = value
        return handoff.mark(issue_dir, handoff_id, expect_revision, to_state, sets)

    _run_record(action)


@start_mark_group.command("reserve")
@_HANDOFF_DIR
@_ISSUE
@click.option("--handoff-id", required=True)
@click.option("--level", required=True, help="The launch level: worktree or full.")
@click.option("--path", "worktree_path", required=True, type=click.Path())
def start_mark_reserve_command(
    issue_dir: str, issue: int, handoff_id: str, level: str, worktree_path: str
) -> None:
    """Reserve the one hand start of ISSUE_DIR's manual claim (the launch script's step)."""

    def action() -> dict[str, Any]:
        _check_issue_dir(issue_dir, issue)
        return handoff.reserve_hand_start(
            issue_dir, issue, handoff_id, level, worktree_path
        )

    _run_record(action)


@start_mark_group.command("confirm")
@_HANDOFF_DIR
@_ISSUE
@click.option("--handoff-id", required=True)
@click.option(
    "--only-if-launched",
    is_flag=True,
    help="Refuse start-unconfirmed unless the mark already says launched.",
)
def start_mark_confirm_command(
    issue_dir: str, issue: int, handoff_id: str, only_if_launched: bool
) -> None:
    """Mark the hand start launched and settle its handoff (the launch script's step).

    Without --only-if-launched it trusts that the send succeeded and checks nothing;
    only the launch script may run it that way.
    """

    def action() -> dict[str, Any]:
        _check_issue_dir(issue_dir, issue)
        return handoff.confirm_hand_start(
            issue_dir, issue, handoff_id, only_if_launched
        )

    _run_record(action)


@issue_pipeline_group.command("record-create")
@_DIR
@_ISSUE
@_STAGE
@_PLAN_HASH
@click.option(
    "--channel", type=click.Choice(list(approval_record.CHANNELS)), required=True
)
@click.option("--evidence-id", required=True, help="Event, comment or message id.")
@click.option("--actor", required=True, help="Actor id.")
def record_create_command(
    approvals_dir: str,
    issue: int,
    stage: str,
    plan_hash_value: str,
    channel: str,
    evidence_id: str,
    actor: str,
) -> None:
    """Create the approval row, or append evidence to the existing one."""
    _run_record(
        lambda: approval_record.record_create(
            approvals_dir, issue, stage, plan_hash_value, channel, evidence_id, actor
        )
    )


@issue_pipeline_group.command("record-show")
@_DIR
@_ISSUE
@_STAGE
@_PLAN_HASH
def record_show_command(
    approvals_dir: str, issue: int, stage: str, plan_hash_value: str
) -> None:
    """Print the approval row."""
    _run_record(
        lambda: {
            "row": approval_record.record_show(
                approvals_dir, issue, stage, plan_hash_value
            )
        }
    )


@issue_pipeline_group.command("record-mark")
@_DIR
@_ISSUE
@_STAGE
@_PLAN_HASH
@click.option(
    "--state",
    type=click.Choice(list(approval_record.APPROVAL_STATES[1:])),
    required=True,
)
def record_mark_command(
    approvals_dir: str, issue: int, stage: str, plan_hash_value: str, state: str
) -> None:
    """Move the approval row forward (`instructed`, `acked`) or to `revoked`."""
    _run_record(
        lambda: approval_record.record_mark(
            approvals_dir, issue, stage, plan_hash_value, state
        )
    )


@issue_pipeline_group.command("publish-ok")
@_ISSUE
@click.option(
    "--head", default=None, help="40 lowercase hex: the head the worker reported."
)
@click.option(
    "--package",
    "packages",
    multiple=True,
    help="A refused plan package id (repeat for each).",
)
@click.option("--evidence-id", default=None, help="The owner's chat order id.")
@click.option("--actor", default=None, help="Actor id.")
@click.option(
    "--repo",
    default=None,
    help="owner/repo the checkout pushes to, as `git remote get-url --push --all origin` "
    "names it; the gate honours the row only there.",
)
@click.option(
    "--revoke", is_flag=True, help="End the issue's row; give no other option."
)
@click.option(
    "--store",
    type=click.Path(path_type=Path),
    default=None,
    help="The launch-level store; default ~/.claude/state/launch-level.",
)
def publish_ok_command(
    issue: int,
    head: str | None,
    packages: tuple[str, ...],
    evidence_id: str | None,
    actor: str | None,
    repo: str | None,
    revoke: bool,
    store: Path | None,
) -> None:
    """Record the owner's order to publish a failed plan, or end it (coordinator only).

    Prints one closed word: recorded, revoked, or refused:<reason>. The row binds the
    order to the repository, HEAD and the package ids; the plan gate honours it only
    while all three match.
    """
    root = store if store is not None else release.default_store()
    try:
        if revoke:
            if head or packages or evidence_id or actor or repo:
                raise approval_record.ApprovalError("bad-args")
            approval_record.publish_ok_revoke(root, issue)
            click.echo("revoked")
        else:
            approval_record.publish_ok_record(
                root,
                issue,
                head or "",
                list(packages),
                evidence_id or "",
                actor or "",
                repo or "",
            )
            click.echo("recorded")
    except approval_record.ApprovalError as exc:
        if exc.reason == "lock-held":
            click.echo("lock-held, retry")
            raise SystemExit(_EXIT_LOCK_HELD) from None
        click.echo(f"refused:{exc.reason}")
        raise SystemExit(_EXIT_REFUSED) from None


@issue_pipeline_group.command("release-worker")
@click.argument("session_id")
@_DIR
@_ISSUE
@_PLAN_HASH
@click.option(
    "--store",
    type=click.Path(path_type=Path),
    default=None,
    help="The launch-level store; default ~/.claude/state/launch-level.",
)
def release_worker_command(
    session_id: str,
    approvals_dir: str,
    issue: int,
    plan_hash_value: str,
    store: Path | None,
) -> None:
    """Release a bound worker's session once a live approval row is recorded."""
    try:
        click.echo(
            release.release(
                session_id,
                store,
                approvals_dir=approvals_dir,
                issue=issue,
                plan_hash=plan_hash_value,
            )
        )
    except release.ReleaseError as exc:
        click.echo(f"refused:{exc.reason}")
        raise SystemExit(_EXIT_REFUSED) from None


def _make_runner() -> Runner:
    """The one place a real ``gh`` runner is made (tests replace it)."""
    return SubprocessRunner()


# --- complete: the coordinator's result comment and Status move ---------------


@issue_pipeline_group.command("complete")
@click.option("--repo", required=True, help="owner/name of the issue's repository.")
@click.option("--issue", type=int, required=True)
@click.option(
    "--project-id",
    required=True,
    help="The Project node id (PVT_...), copied from the repo's watcher config.",
)
@click.option("--run", "run_id", type=int, required=True, help="The approval event id.")
@click.option("--outcome", required=True, help="succeeded, failed, blocked or partial.")
@click.option(
    "--summary",
    type=click.Path(),
    default=None,
    help="The closed three-line result file (outcome, artifacts, pull_request).",
)
@click.option(
    "--stage",
    default=None,
    help="The last stage of the chain the agent ran (research, spec, plan, implement or debug).",
)
@click.option(
    "--began-at",
    default=None,
    help=(
        "Pass `ready` for a Ready claim (issue 1057): the Status is then moved from Ready "
        "or In progress to In review. Without it only the five stage Statuses are moved."
    ),
)
def complete_command(
    repo: str,
    issue: int,
    project_id: str,
    run_id: int,
    outcome: str,
    summary: str | None,
    stage: str | None,
    began_at: str | None,
) -> None:
    """Post the run's result comment and, for `succeeded`, move the Status (coordinator only).

    Run it only under the issue's grant row, after reading the worker's contract or the
    launched agent's result file. A failed, blocked or partial outcome never moves the Status.
    """
    word = complete.complete(
        repo,
        issue,
        project_id,
        run_id,
        outcome,
        summary,
        _make_runner(),
        stage,
        began_at,
    )
    click.echo(word)
    if word.startswith(("refused:", "failed:")):
        raise SystemExit(_EXIT_REFUSED)


@issue_pipeline_group.command("advance")
@click.option("--repo", required=True, help="owner/name of the issue's repository.")
@click.option("--issue", type=int, required=True)
@click.option(
    "--project-id",
    required=True,
    help="The Project node id (PVT_...), copied from the repo's watcher config.",
)
@click.option(
    "--from", "from_status", required=True, help="The Status it must have now."
)
@click.option("--to", "to_status", required=True, help="The Status to move it to.")
def advance_command(
    repo: str, issue: int, project_id: str, from_status: str, to_status: str
) -> None:
    """Move the Status one allowed step, only from the expected Status (coordinator only).

    Run it only under the issue's grant row. A move to Implement first posts the advance
    marker comment; any other current Status leaves the Status alone.
    """
    word = complete.advance(
        repo, issue, project_id, from_status, to_status, _make_runner()
    )
    click.echo(word)
    if word.startswith(("refused:", "failed:")):
        raise SystemExit(_EXIT_REFUSED)


# --- stage-status: read-only -------------------------------------------------


def _static_approver_ids(config: cycle.Config) -> frozenset[int]:
    """The config's static approver ids; read-only (issue 900).

    ``cycle.load_approvers`` covers all three shapes: file mode reads and checks the
    local file, source mode reads the list from the trusted branch with one call (or
    the saved copy inside its window), and a roles-only config has no ids. Nothing is
    saved, so the state directory is never touched.
    """
    return cycle.load_approvers(
        config,
        _make_runner(),
        _timeout,
        datetime.now(timezone.utc),
        write_cache=False,
    ).ids


def _load_stage_inputs(
    config_path: Path,
) -> tuple[str, predicates.ApproverPolicy, str]:
    """The approval label, the approver policy and the repo of the watcher's configuration.

    The approval is the organization issue field ``Approved``; the label-shaped value
    here is only the code's internal representation of it.
    The repo is the config's ``repo`` key, or ``IronbellyOrg/IronClaude`` when it is absent.
    The policy is the watcher's own (``cycle.approver_policy``): the approvers file, the
    config's ``approval_excluded_ids`` (an excluded id approves on neither channel), the
    launch account and the role rule. The role read itself happens in ``_stage_status``.
    """
    config = cycle.load_config(config_path)
    static_ids = _static_approver_ids(config)
    launch_ids = (
        frozenset({config.owner_account_id})
        if config.owner_account_id is not None
        else frozenset()
    )
    return (
        config.approval_label,
        cycle.approver_policy(config, static_ids, launch_ids=launch_ids),
        config.repo,
    )


def _timeout() -> float | None:
    return _GH_TIMEOUT_S


def _channel(result: stage_predicates.ChannelResult) -> dict[str, Any]:
    return {
        "accepted": result.accepted,
        "reason": result.reason,
        "evidence_id": result.evidence_id,
        "actor_id": result.actor_id,
        "actor_is_host_login": result.actor_is_host_login,
        "approver_source": result.approver_source,
        "approver_detail": result.approver_detail,
    }


def _row_facts(
    approvals_dir: Path | None, issue: int, key: tuple[int, str, str] | None
) -> tuple[str | None, int | None, str | None]:
    """Adoption state, approval-row state and its evidence count, read without writing."""
    if approvals_dir is None:
        return None, None, None
    try:
        adoption = approval_record.adopt_show(
            approvals_dir, issue, stage_predicates.STAGE
        )["state"]
    except approval_record.ApprovalError:
        adoption = None
    if key is None:
        return adoption, None, None
    try:
        row = approval_record.record_show(approvals_dir, issue, key[1], key[2])
    except approval_record.ApprovalError:
        return adoption, None, None
    return adoption, len(row["evidence"]), row["state"]


def _stage_status(
    issue: int,
    runner: Runner,
    label: str,
    policy: predicates.ApproverPolicy,
    approvals_dir: Path | None,
    plan_dir: Path | None,
    plan_names: list[str],
    repo: str,
    clock_now: Callable[[], datetime] | None = None,
) -> dict[str, Any]:
    clock_now = clock_now or (lambda: datetime.now(timezone.utc))
    budget = gh.CallBudget()
    login = gh.user(runner, _timeout)
    if login.value is None:
        raise _StatusRefused(login.reason)
    snapshot = gh.reread(runner, budget, issue, _timeout, repo=repo)
    if snapshot.value is None:
        raise _StatusRefused(snapshot.reason)
    evidence = reads.read_stage_evidence(runner, issue, _timeout, budget, repo=repo)
    if evidence.value is None:
        raise _StatusRefused(evidence.reason)
    host = login.value.login
    # The config may omit owner_account_id: count the account gh is signed in as too.
    policy = policy.with_launch_account(login.value.account_id)
    checked = plan_dir is not None and bool(plan_names)
    if checked:
        try:
            now: str | None = plan_hash.compute(plan_dir, plan_names)[1]
        except plan_hash.PlanHashError:
            now = None  # an unreadable plan counts as changed
    else:
        latest = stage_predicates.latest_plan_reply(evidence.value.comments, host)
        now = latest.plan_marker.plan_hash if latest and latest.plan_marker else None
    # One role read per verb run, one total budget across both lists and all pages.
    roles_timeout = gh.bounded_timeout_for(_timeout, clock_now, gh.ROLE_READ_TOTAL_S)
    approver_snap = gh.approver_snapshot(policy, runner, roles_timeout, now=clock_now())
    status = stage_predicates.evaluate(
        issue,
        evidence.value.comments,
        evidence.value.events,
        evidence.value.edits,
        plan_hash_now=now,
        host_login=host,
        assignees=snapshot.value.assignees,
        snapshot=approver_snap,
        approval_label=label,
    )
    adoption, evidence_count, row_state = _row_facts(approvals_dir, issue, status.key)
    result: dict[str, Any] = {
        "issue": issue,
        "state": status.state,
        "plan_reason": status.plan_reason,
        "plan_reply_id": status.plan_reply_id,
        "plan_hash": status.plan_hash,
        "record_id": status.record_id,
        "plan_files_checked": checked,
        "approvals": {
            "label": _channel(status.label),
            "comment": _channel(status.comment),
        },
        "approved": status.approved,
        "label_revoked": status.label_revoked,
        "status_seen": status.status_seen,
        "assignee_is_host_login": status.assignee_is_host_login,
        "adoption_state": adoption,
        "row_state": row_state,
        "row_evidence_count": evidence_count,
        "approver_role_state": approver_snap.role_state,
        "approver_evidence_read_at": predicates.format_utc(approver_snap.read_at)
        if approver_snap.read_at is not None
        else None,
        "launch_account": "known" if policy.launch_ids else "unknown",
        "approver_evidence": "verb_snapshot",
    }
    if approver_snap.role_state in ("unreadable", "rate_limited"):
        result["role_read_kind"] = approver_snap.role_read_kind
    return result


class _StatusRefused(Exception):
    def __init__(self, reason: str | None) -> None:
        super().__init__(reason)
        self.reason = reason or "unreadable"


_DEFAULT_CONFIG = "~/.config/superclaude/issue-watch.json"


def _config_for_repo(repo: str | None) -> Path | None:
    """The generated per-repository config whose ``repo`` key equals ``repo``, else None.

    A zero-setup host has only ``issue-watch.d/<name>.json``, so the default file would refuse.
    """
    if repo is None:
        return None
    folder = Path("~/.config/superclaude/issue-watch.d").expanduser()
    try:
        candidates = sorted(folder.glob("*.json"))
    except OSError:
        return None
    for path in candidates:
        try:
            data = json.loads(path.read_text(encoding="utf-8"))
        except (OSError, ValueError):
            continue
        if isinstance(data, dict) and str(data.get("repo", "")).lower() == repo.lower():
            return path
    return None


@issue_pipeline_group.command("stage-status")
@click.argument("issue", type=click.IntRange(min=1))
@click.option(
    "--repo",
    default=None,
    help="owner/name of the repository the issue belongs to. Default: the `repo` key of "
    "--config (IronbellyOrg/IronClaude when the key is absent). When both are given and "
    "differ, the verb refuses with refused:repo-mismatch before any call.",
)
@click.option(
    "--json",
    "as_json",
    is_flag=True,
    help="Accepted for symmetry; the output is always JSON.",
)
@click.option(
    "--config",
    "config_path",
    type=click.Path(path_type=Path),
    default=None,
    help="The watcher config to read. Default: the file in ~/.config/superclaude/issue-watch.d/ "
    "whose `repo` key equals --repo, else ~/.config/superclaude/issue-watch.json.",
)
@click.option(
    "--approvals-dir",
    type=click.Path(path_type=Path),
    default=None,
    help="Read the adoption and approval rows here.",
)
@click.option(
    "--plan-dir",
    type=click.Path(path_type=Path),
    default=None,
    help="Report directory holding the plan files.",
)
@click.option(
    "--plan-file",
    "plan_files",
    multiple=True,
    help="A plan file name under --plan-dir (repeat).",
)
def stage_status_command(
    issue: int,
    repo: str | None,
    as_json: bool,
    config_path: Path | None,
    approvals_dir: Path | None,
    plan_dir: Path | None,
    plan_files: tuple[str, ...],
) -> None:
    """Print the plan-stage status of ISSUE as closed keys; writes nothing, prints no GitHub text."""
    if repo is not None and not gh.valid_repo(repo):
        click.echo("refused:bad-repo")
        raise SystemExit(_EXIT_REFUSED)
    if config_path is None:
        config_path = _config_for_repo(repo) or Path(_DEFAULT_CONFIG)
    try:
        label, policy, config_repo = _load_stage_inputs(config_path.expanduser())
    except cycle.ConfigError as exc:
        click.echo(f"refused:{exc.reason}")
        raise SystemExit(_EXIT_CONFIG) from None
    if repo is None:
        repo = config_repo
    elif repo.lower() != config_repo.lower():
        click.echo("refused:repo-mismatch")
        raise SystemExit(_EXIT_REFUSED)
    try:
        result = _stage_status(
            issue,
            _make_runner(),
            label,
            policy,
            approvals_dir,
            plan_dir,
            list(plan_files),
            repo,
        )
    except _StatusRefused as exc:
        click.echo(f"refused:{exc.reason}")
        raise SystemExit(_EXIT_REFUSED) from None
    click.echo(json.dumps(result, sort_keys=True))


# --- claim-status: read-only ---------------------------------------------------


def _load_claim_inputs(config_path: Path) -> tuple[claim_status.ClaimInputs, str]:
    """The cycle's own approval inputs and the repo of the watcher's configuration.

    The store time comes from ``dispatch.json`` through ``FileStore.load``, which never writes.
    """
    config = cycle.load_config(config_path)
    approvers = _static_approver_ids(config)
    launch_ids = (
        frozenset({config.owner_account_id})
        if config.owner_account_id is not None
        else frozenset()
    )
    try:
        created_at = record.FileStore(config.state_dir).load().created_at
    except record.StoreError as exc:
        raise claim_status.ClaimRefused(exc.reason) from None
    return (
        claim_status.ClaimInputs(
            trigger_label=config.trigger_label,
            approval_label=config.approval_label,
            policy=cycle.approver_policy(config, approvers, launch_ids=launch_ids),
            project_id=config.project_id,
            store_created_at=created_at,
        ),
        config.repo,
    )


@issue_pipeline_group.command("claim-status")
@click.argument("issue", type=click.IntRange(min=1))
@click.option(
    "--repo",
    default=None,
    help="owner/name of the repository the issue belongs to. Default: the `repo` key of "
    "--config. When both are given and differ, the verb refuses with refused:repo-mismatch "
    "before any call.",
)
@click.option(
    "--config",
    "config_path",
    type=click.Path(path_type=Path),
    default=None,
    help="The watcher config to read. Default: the file in ~/.config/superclaude/issue-watch.d/ "
    "whose `repo` key equals --repo, else ~/.config/superclaude/issue-watch.json.",
)
def claim_status_command(
    issue: int, repo: str | None, config_path: Path | None
) -> None:
    """Print the claim-time approval, assignee, labels, edits and Status of ISSUE as closed words.

    Exits 1 when approval, assignee, labels or edits fail; the Status is data and never
    refused. Writes nothing and prints no GitHub text.
    """
    if repo is not None and not gh.valid_repo(repo):
        click.echo("refused:bad-repo")
        raise SystemExit(_EXIT_REFUSED)
    if config_path is None:
        config_path = _config_for_repo(repo) or Path(_DEFAULT_CONFIG)
    try:
        inputs, config_repo = _load_claim_inputs(config_path.expanduser())
    except cycle.ConfigError as exc:
        click.echo(f"refused:{exc.reason}")
        raise SystemExit(_EXIT_CONFIG) from None
    except claim_status.ClaimRefused as exc:
        click.echo(f"refused:{exc.reason}")
        raise SystemExit(_EXIT_REFUSED) from None
    if repo is None:
        repo = config_repo
    elif repo.lower() != config_repo.lower():
        click.echo("refused:repo-mismatch")
        raise SystemExit(_EXIT_REFUSED)
    try:
        result = claim_status.claim_status(
            issue, _make_runner(), inputs, repo, _claim_timeout
        )
    except claim_status.ClaimRefused as exc:
        click.echo(f"refused:{exc.reason}")
        raise SystemExit(_EXIT_REFUSED) from None
    for line in result.lines():
        click.echo(line)
    if not result.ok:
        raise SystemExit(_EXIT_REFUSED)


def _claim_timeout() -> float | None:
    return cycle.GH_TIMEOUT_S


# --- pending-list: read-only (issue 770) ---------------------------------------------


def _load_pending_inputs(config_path: Path) -> tuple[Path, str]:
    """The state directory and the repo of the watcher's configuration.

    Only the two values the listing needs: the approvers file is not read.
    """
    config = cycle.load_config(config_path)
    return config.state_dir, config.repo


@issue_pipeline_group.command("pending-list")
@click.option(
    "--approvals-dir",
    type=click.Path(path_type=Path),
    required=True,
    help="The coordinator's approvals directory; it must already exist.",
)
@click.option(
    "--worktrees-root",
    type=click.Path(path_type=Path),
    required=True,
    help="The project's own worktree folder; only its immediate children are read.",
)
@click.option(
    "--repo",
    default=None,
    help="owner/name of the repository. Default: the `repo` key of --config. When both are "
    "given and differ, the verb refuses with refused:repo-mismatch.",
)
@click.option(
    "--config",
    "config_path",
    type=click.Path(path_type=Path),
    default=None,
    help="The watcher config to read. Default: the file in ~/.config/superclaude/issue-watch.d/ "
    "whose `repo` key equals --repo, else ~/.config/superclaude/issue-watch.json.",
)
@click.option(
    "--all",
    "include_all",
    is_flag=True,
    help="Also list the adopted and governed claims (default: counts only).",
)
def pending_list_command(
    approvals_dir: Path,
    worktrees_root: Path,
    repo: str | None,
    config_path: Path | None,
    include_all: bool,
) -> None:
    """Read-only: list the unadopted level-none claims and the new result and stage files.

    Prints one JSON line. It is data, never an approval: claim-status, steps-check, the grant
    row and adopt-create still decide. Writes nothing and prints no issue or file text.
    The report rows also name approvals the watcher found cancelled (approval-cancelled).
    """
    if repo is not None and not gh.valid_repo(repo):
        click.echo("refused:bad-repo")
        raise SystemExit(_EXIT_REFUSED)
    if config_path is None:
        config_path = _config_for_repo(repo) or Path(_DEFAULT_CONFIG)
    try:
        state_dir, config_repo = _load_pending_inputs(config_path.expanduser())
    except cycle.ConfigError as exc:
        click.echo(f"refused:{exc.reason}")
        raise SystemExit(_EXIT_CONFIG) from None
    if repo is not None and repo.lower() != config_repo.lower():
        click.echo("refused:repo-mismatch")
        raise SystemExit(_EXIT_REFUSED)
    try:
        result = discover.build(state_dir, approvals_dir, worktrees_root, include_all)
    except discover.Refused as exc:
        click.echo(f"refused:{exc.word}")
        raise SystemExit(_EXIT_REFUSED) from None
    result["repo"] = config_repo
    click.echo(json.dumps(result, sort_keys=True))


# --- route-floor: the offline check of next-steps.md (issue 1083) ----------------------


def _read_utf8(path: str) -> str:
    """One file read once as bytes and decoded as UTF-8 (``OSError``/``UnicodeDecodeError`` on failure)."""
    return Path(path).read_bytes().decode("utf-8")


def _route_floor_line(result: route_floor.FloorResult) -> str:
    """The first output line: held, not applicable (<reason>) or violated: <reason>."""
    if result.floor == route_floor.HELD:
        return "route floor: held"
    if result.floor == route_floor.NOT_APPLICABLE:
        return f"route floor: not applicable ({result.reason})"
    return f"route floor: violated: {result.reason}"


@issue_pipeline_group.group("route-floor")
def route_floor_group() -> None:
    """The route floor: brainstorm and design come before the build steps (offline)."""


@route_floor_group.command("check")
@click.option("--summary", "summary_path", required=True, type=click.Path())
@click.option("--next-steps", "next_steps_path", required=True, type=click.Path())
@click.option(
    "--launch-prompt",
    "launch_prompt_path",
    default=None,
    type=click.Path(),
    help="Present at handoff-create and launch; its rendered Stage block exempts the claim.",
)
@click.option(
    "--json",
    "as_json",
    is_flag=True,
    help="Print only one JSON object: floor, reason, steps and next_steps_sha256.",
)
def route_floor_check_command(
    summary_path: str,
    next_steps_path: str,
    launch_prompt_path: str | None,
    as_json: bool,
) -> None:
    """Judge NEXT-STEPS against the route floor. Exit 0 held or not applicable, 1 violated, 2 bad input.

    Writes nothing and makes no network call; prints no file text.
    """
    try:
        summary = _read_utf8(summary_path)
        next_steps = _read_utf8(next_steps_path)
        launch_prompt = (
            _read_utf8(launch_prompt_path) if launch_prompt_path is not None else None
        )
    except (OSError, UnicodeDecodeError):
        click.echo("route floor: not checked (bad input)")
        raise SystemExit(_EXIT_CONFIG) from None
    result = route_floor.decide(summary, next_steps, launch_prompt_text=launch_prompt)
    if as_json:
        click.echo(
            json.dumps(
                {
                    "floor": result.floor,
                    "reason": result.reason,
                    "steps": list(result.steps),
                    "next_steps_sha256": result.next_steps_sha256,
                },
                sort_keys=True,
            )
        )
    else:
        click.echo(_route_floor_line(result))
    if result.floor == route_floor.VIOLATED:
        raise SystemExit(_EXIT_REFUSED)
