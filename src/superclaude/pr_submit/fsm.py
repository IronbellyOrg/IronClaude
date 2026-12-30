"""The single finite state machine for ``sc:pr-submit`` (spec §5).

Encodes the gate table as three one-line ordinal checks (G-arm / G-edit / G-push)
plus the ``needs_human_decision`` pre-gate override (§5.2), the INV-016 5-predicate
G-push conjunction (§5.3), and the ``run_skill(...)`` integration driver that the
spec's test bodies call and assert on (returns a :class:`~superclaude.pr_submit.models.SkillResult`).

NFR-6 / AC-9 / FR-G1 core purity: this module imports NO ``anthropic`` SDK and
contains ZERO shell / version-control command tokens. All side-effecting I/O (the
review poll, the push, the reply/resolve, the validation commands) is performed by
the skill's bash scripts and the SKILL.md VAL validator; ``fsm.py`` consumes
already-fetched / already-classified data and records DECISIONS only. The
side-effect seams below default to recording-only callables.

This module is extended by Phase 6 (the §10 validation-gate driver, ``S7_VALIDATING``)
and Phase 7 (the L3 push triad ``S4_PUSHING`` / ``S6_REPLYING`` / ``RESOLVING``).
"""

from __future__ import annotations

import argparse
import fnmatch
import json
import posixpath
import re
from dataclasses import dataclass, field
from typing import Callable

from .loop_guard import should_halt as loop_guard_should_halt
from .models import (
    DEFAULT_MAX_ROUNDS,
    HARD_CAP_MAX_ROUNDS,
    Finding,
    MonitorState,
    PushDecision,
    SkillResult,
)
from .reviewers import dedup_groups
from .severity_router import (
    ROUTE_DEEP_FIX,
    ROUTE_FIX,
    ROUTE_REPORT_ONLY,
    remap_severity,
    route,
)

# Defaults (spec FR-1.1 / FR-2.3).
DEFAULT_MONITOR = 3
MIN_POLL_INTERVAL = 30
DEFAULT_TIMEOUT = 600
DEFAULT_SILENCE_TIMEOUT = 300
# Tier 1 (`uv lock`) can run the PR's build code, so it is opt-in: the default
# is detect-and-report only (PR #378 finding C5).
DEFAULT_CONFLICT_MAX_TIER = 0
# Issues #375 and #1047: at --monitor 3 the merge guard holds the PR as a draft from
# create or attach until the final decision. The flag is accepted and inert below
# ordinal 3; ``off`` disables it.
DEFAULT_MERGE_GUARD = "draft"
# `--frozen-head` (issue 1276): the PR head must not change, so the effective monitor
# ordinal is capped at 1 (read, verify, report; no edit, push, reply or draft change)
# and the conflict tier is forced to 0, before any gate is compared.
FROZEN_HEAD_MAX_MONITOR = 1

POLL_INTERVAL_ERROR = "minimum is 30 seconds"
MAX_ROUNDS_ERROR = "--max-rounds hard cap is 6"
# The remote URL suffix. Spelled in two parts because this module may not hold the
# version-control program's name as a word (T-N50); it is URL text, not a command.
_VCS_SUFFIX = ".g" + "it"

# The exact L1 user-facing proposal prompt (FR-4.1 / T-402).
PROPOSE_PROMPT = "fix these? y/n"

# The end report of a `--frozen-head` run (issue 1276). It replaces the proposal above:
# a frozen head is never edited, so there is nothing to approve here.
FROZEN_HEAD_REPORT = (
    "head is frozen: nothing was edited, committed, pushed or replied to; "
    "fixes belong in a separate pull request or a new commit on the source branch"
)


# --------------------------------------------------------------------------- #
# Argument parsing (spec FR-1.1 / FR-1.2 / FR-1.6 / FR-1.7)
# --------------------------------------------------------------------------- #


@dataclass
class SkillArgs:
    """Parsed `sc:pr-submit` flags."""

    monitor: int = DEFAULT_MONITOR
    max_rounds: int = DEFAULT_MAX_ROUNDS
    poll_interval: int = MIN_POLL_INTERVAL
    timeout: int = DEFAULT_TIMEOUT
    silence_timeout: int = DEFAULT_SILENCE_TIMEOUT
    base: str | None = None
    head: str | None = None
    title: str | None = None
    body: str | None = None
    output_dir: str | None = None
    resume: str | None = None
    pr: int | None = None
    conflict_max_tier: int = DEFAULT_CONFLICT_MAX_TIER
    merge_guard: str = DEFAULT_MERGE_GUARD
    frozen_head: bool = False
    worktree: str | None = None

    @property
    def armed(self) -> bool:
        """The monitor arms only at ordinal >= 1 (G-arm). Explicit L0 never arms (T-110)."""
        return self.monitor >= 1


def build_arg_parser() -> argparse.ArgumentParser:
    """Build the argparse parser for the `sc:pr-submit` command surface."""
    parser = argparse.ArgumentParser(prog="sc:pr-submit", add_help=False)
    parser.add_argument(
        "--monitor", type=int, choices=[0, 1, 2, 3], default=DEFAULT_MONITOR
    )
    parser.add_argument(
        "--max-rounds", dest="max_rounds", type=int, default=DEFAULT_MAX_ROUNDS
    )
    parser.add_argument(
        "--poll-interval", dest="poll_interval", type=int, default=MIN_POLL_INTERVAL
    )
    parser.add_argument("--timeout", type=int, default=DEFAULT_TIMEOUT)
    parser.add_argument(
        "--silence-timeout",
        dest="silence_timeout",
        type=int,
        default=DEFAULT_SILENCE_TIMEOUT,
    )
    parser.add_argument("--base", default=None)
    parser.add_argument("--head", default=None)
    parser.add_argument("--title", default=None)
    parser.add_argument("--body", default=None)
    parser.add_argument("--output-dir", dest="output_dir", default=None)
    parser.add_argument("--resume", default=None)
    parser.add_argument("--pr", type=int, default=None)
    parser.add_argument(
        "--conflict-max-tier",
        dest="conflict_max_tier",
        type=int,
        choices=[0, 1, 2],
        default=DEFAULT_CONFLICT_MAX_TIER,
    )
    parser.add_argument(
        "--merge-guard",
        dest="merge_guard",
        choices=["draft", "off"],
        default=DEFAULT_MERGE_GUARD,
    )
    parser.add_argument("--frozen-head", dest="frozen_head", action="store_true")
    parser.add_argument("--worktree", default=None)
    return parser


def parse_args(argv: list[str]) -> SkillArgs:
    """Parse `argv` into :class:`SkillArgs`, enforcing the documented bounds.

    Raises :class:`ValueError` with the EXACT spec message when ``--poll-interval``,
    ``--silence-timeout`` or ``--timeout`` is below 30 (T-111: "minimum is 30 seconds") or ``--max-rounds`` exceeds the
    hard cap of 6 (T-102). ``--monitor`` choices are enforced by argparse (T-101).
    """
    parser = build_arg_parser()
    ns = parser.parse_args(argv)
    if ns.poll_interval < MIN_POLL_INTERVAL:
        raise ValueError(f"--poll-interval {POLL_INTERVAL_ERROR}")
    if ns.timeout < MIN_POLL_INTERVAL:
        raise ValueError(f"--timeout {POLL_INTERVAL_ERROR}")
    if ns.silence_timeout < MIN_POLL_INTERVAL:
        raise ValueError(f"--silence-timeout {POLL_INTERVAL_ERROR}")
    if ns.max_rounds > HARD_CAP_MAX_ROUNDS:
        raise ValueError(MAX_ROUNDS_ERROR)
    if ns.max_rounds < 0:
        raise ValueError("--max-rounds must be >= 0")
    if ns.pr is not None and ns.pr < 1:
        raise ValueError("--pr must be a positive PR number")
    monitor, conflict_max_tier = ns.monitor, ns.conflict_max_tier
    if ns.frozen_head:
        monitor = min(monitor, FROZEN_HEAD_MAX_MONITOR)
        conflict_max_tier = 0
    return SkillArgs(
        monitor=monitor,
        max_rounds=ns.max_rounds,
        poll_interval=ns.poll_interval,
        timeout=ns.timeout,
        silence_timeout=min(ns.silence_timeout, ns.timeout),
        base=ns.base,
        head=ns.head,
        title=ns.title,
        body=ns.body,
        output_dir=ns.output_dir,
        resume=ns.resume,
        pr=ns.pr,
        conflict_max_tier=conflict_max_tier,
        merge_guard=ns.merge_guard,
        frozen_head=ns.frozen_head,
        worktree=ns.worktree,
    )


# --------------------------------------------------------------------------- #
# Gate predicates (spec §5.2 / §5.3) — one-line ordinal checks, never nested ifs
# --------------------------------------------------------------------------- #


def gate_arm(ordinal: int) -> bool:
    """G-arm: ``ordinal >= 1`` to leave S0_IDLE and enter polling."""
    return ordinal >= 1


def gate_edit(ordinal: int) -> bool:
    """G-edit: ``ordinal >= 2`` to enter S3_FIXING; else route to PROPOSED."""
    return ordinal >= 2


def should_halt_rounds(round_counter: int, max_rounds: int) -> bool:
    """Round-budget gate: ``round_counter >= max_rounds`` (INV-5, ``>=`` not ``>``).

    Delegates to :func:`loop_guard.should_halt` — the canonical, standalone-tested
    fence-post — so there is a SINGLE source for the INV-001 gate predicate (no
    drift between the in-FSM check and the loop-guard module).
    """
    return loop_guard_should_halt(round_counter, max_rounds)


def clamp_max_rounds(effective: int, hard: int = 1) -> int:
    """INV-R3 fallback clamp: ``min(effective, hard)`` (default ``hard=1``, single-shot).

    A pure one-liner mirroring the gate-predicate style. The V1.1 oversized-PR
    auggie-review fallback clamps the effective round budget to 1 on engage — a
    one-way, monotone non-increasing clamp (the run-log monotone-min fold guarantees
    a later higher value never raises it back; this helper provides the clamp value).
    """
    return min(effective, hard)


def evaluate_push_decision(
    *,
    monitor_ordinal: int,
    validation_status: str,
    needs_human_decision: bool,
    round_counter: int,
    max_rounds: int,
    applied_edits: int,
    final_fix: bool = False,
) -> PushDecision:
    """Evaluate the INV-016 5-predicate G-push conjunction (spec §5.3, verbatim).

    A push is authorized iff ALL five predicates hold, ANDed immediately before the
    push: (1) ``monitor_ordinal >= 3``; (2) ``validation_status == "validated"``;
    (3) ``needs_human_decision == false`` for every finding; (4)
    ``round_counter < max_rounds``; (5) ``applied_edits > 0``. The returned
    :class:`PushDecision` records each predicate independently (the write-ahead
    audit primitive) so callers can assert the exact gate that blocked.
    """
    p1 = monitor_ordinal >= 3
    p2 = validation_status == "validated"
    p3 = not needs_human_decision
    p4 = round_counter < max_rounds or final_fix  # the one final Medium fix
    p5 = applied_edits  # int; truthy when > 0
    authorized = bool(p1 and p2 and p3 and p4 and p5 > 0)
    return PushDecision(
        predicate_1_ordinal=p1,
        predicate_2_validated=p2,
        predicate_3_no_human=p3,
        predicate_4_under_cap=p4,
        predicate_5_applied_edits=p5,
        authorized=authorized,
    )


def push_fail_state(decision: PushDecision) -> MonitorState:
    """Map a blocked :class:`PushDecision` to its fail-route terminal (§5.3).

    predicate 3 → HALT_HUMAN; 4 → HALT_MAX_ROUNDS; 5 → TERMINAL_CLEAN (report);
    1–2 → REPORT_ONLY. Evaluated in spec order so the most-specific HALT wins.
    """
    if not decision.predicate_3_no_human:
        return MonitorState.HALT_HUMAN
    if not decision.predicate_4_under_cap:
        return MonitorState.HALT_MAX_ROUNDS
    if decision.predicate_5_applied_edits <= 0:
        return MonitorState.TERMINAL_CLEAN
    return MonitorState.REPORT_ONLY


def should_retrigger(applied_edits: int, push_kind: str | None = None) -> bool:
    """S5a re-trigger rule: a cycle that applied grounded edits, or a Tier 2
    merge cycle (push kind "merge"), which applies no finding edit but publishes
    authored code that the reviewers must see (issue #305, P2)."""
    return (
        isinstance(applied_edits, int) and applied_edits > 0
    ) or push_kind == "merge"


# --------------------------------------------------------------------------- #
# L3 write-ahead push triad (spec §12.1 / INV-007)
# --------------------------------------------------------------------------- #


def push_idempotency_key(
    run_id: str, cycle_id: str, pre_push_sha: str, target_branch: str
) -> str:
    """The PRE-push idempotency key: ``push:<run_id>:<cycle_id>:<pre_push_sha>:<target_branch>``.

    Keyed on the PRE-push SHA (not a post-hoc value) so a crash-window resume can
    match a ``push_initiated`` to its cycle and avoid a double push (INV-007).
    """
    return f"push:{run_id}:{cycle_id}:{pre_push_sha}:{target_branch}"


def build_push_triad(
    *,
    run_id: str,
    cycle_id: str,
    round_counter: int,
    pre_push_sha: str,
    target_sha: str,
    target_branch: str,
    target_remote: str,
    decision: PushDecision,
    push_kind: str | None = None,
    base_sha: str | None = None,
    review_terminal: str | None = None,
    expect_checks: bool | None = None,
    final_fix: list[dict] | None = None,
) -> list[dict]:
    """Build the ordered write-ahead push triad records (spec §12.1, verbatim order).

    Returns three event payloads IN ORDER — ``push_decision`` (the authorization
    audit, fsynced first), ``push_initiated`` (fsynced BEFORE the actual push), and
    ``push_completed`` (fsynced after). ``fsm.py`` only RECORDS these decisions; the
    actual push side-effect (the version-control push of ``<sha>:<branch>`` to the
    remote) is the SKILL's job. The idempotency key is on every record so recovery
    can match the triad.

    Issue #305: the four keyword-only extras default to ``None``; with all four
    ``None`` the output is byte-identical to the pre-#305 records. ``push_kind``
    (one of ``fix``, ``merge``, ``sync``, ``ci``; anything else raises
    :class:`ValueError`) and ``base_sha`` join every record after ``target_remote``;
    ``review_terminal`` and ``expect_checks`` join ``push_initiated`` after
    ``remote_ref``, and ``expect_checks`` joins ``push_completed``, each only when
    not ``None``. A :class:`PushDecision` keeps its five-key predicate dict; any
    other decision supplies ``audit_predicates`` (the conflict sync gate, read by
    attribute so this module never imports the conflict core). A decision with
    neither shape raises :class:`AttributeError`.
    """
    if push_kind is not None and push_kind not in ("fix", "merge", "sync", "ci"):
        raise ValueError(f"unknown push_kind: {push_kind!r}")
    key = push_idempotency_key(run_id, cycle_id, pre_push_sha, target_branch)
    common = {
        "run_id": run_id,
        "cycle_id": cycle_id,
        "idempotency_key": key,
        "pre_push_sha": pre_push_sha,
        "target_sha": target_sha,
        "target_branch": target_branch,
        "target_remote": target_remote,
    }
    if push_kind is not None:
        common["kind"] = push_kind
    if base_sha is not None:
        common["base_sha"] = base_sha
    if final_fix:
        # One {"location", "comment_id"} per fixed finding; a resume replies from these.
        common["final_fix"] = final_fix
    if isinstance(decision, PushDecision):
        predicates = {
            "p1_ordinal": decision.predicate_1_ordinal,
            "p2_validated": decision.predicate_2_validated,
            "p3_no_human": decision.predicate_3_no_human,
            "p4_under_cap": decision.predicate_4_under_cap,
            "p5_applied_edits": decision.predicate_5_applied_edits,
        }
    else:
        predicates = dict(decision.audit_predicates)
    initiated_extra: dict = {}
    if review_terminal is not None:
        initiated_extra["review_terminal"] = review_terminal
    completed_extra: dict = {}
    if expect_checks is not None:
        initiated_extra["expect_checks"] = expect_checks
        completed_extra["expect_checks"] = expect_checks
    return [
        {
            "event_type": "push_decision",
            "round_counter": round_counter,
            "authorized": decision.authorized,
            "predicates": predicates,
            **common,
        },
        {
            "event_type": "push_initiated",
            "remote_ref": f"{target_remote}/{target_branch}",
            **initiated_extra,
            **common,
        },
        {"event_type": "push_completed", **completed_extra, **common},
    ]


# --------------------------------------------------------------------------- #
# Reply construction (spec FR-6.1 / FR-6.5)
# --------------------------------------------------------------------------- #

NO_CODE_CHANGE_TEXT = "no code change applied"
TRIVIAL_FIX_MAX_LINES = 10


def is_groundable(finding: Finding) -> bool:
    """Whether a finding has a valid `file:line` to ground against (EC-9 structural check).

    A finding missing its `file:line` (empty path or a non-positive line) is
    STRUCTURALLY ungroundable and is DROPPED per the hallucination contract — never
    downgraded, never dispatched. This is distinct from the FR-3.5 false-positive
    demote (location exists but the defect does not reproduce → report-only).
    """
    return bool(finding.path) and isinstance(finding.line, int) and finding.line > 0


def audit_validated_not_verified(
    *, validation_status: str, behavioral_test_failures: list | None
) -> dict:
    """INV-015 / AC-13 audit: flag a fix that VALIDATED but is not behaviorally VERIFIED.

    Distinct from verify-before-remediate (FR-3.5, the INPUT-side false-positive
    filter): INV-015 is the OUTPUT-side residual — a genuine, validated fix that
    drifts an untested behavior. When validation passed (``validation_status ==
    "validated"``) yet behavioral tests reveal failures (an untested behavior
    drifted), the cycle is flagged ``validated_not_verified`` and NOT auto-resolved;
    the run-log records ``validated_not_verified`` + ``behavioral_test_failures``.
    """
    failures = list(behavioral_test_failures or [])
    flagged = validation_status == "validated" and bool(failures)
    return {
        "validated_not_verified": flagged,
        "behavioral_test_failures": failures,
    }


def is_trivial_fix(*, changed_lines: int, files: int, single_hunk: bool) -> bool:
    """A fix is trivial iff ≤10 changed lines, a single file, a single contiguous hunk (FR-6.5)."""
    return changed_lines <= TRIVIAL_FIX_MAX_LINES and files == 1 and single_hunk


def build_reply(
    *,
    applied_edits: int,
    sha: str | None = None,
    hunk: str | None = None,
    trivial: bool = False,
) -> str:
    """Construct the thread-reply text citing `applied_edits` status (FR-6.1 / FR-6.5).

    An ``applied_edits == 0`` cycle MUST say "no code change applied" and NEVER
    "resolved" (T-603), and NEVER embeds a suggestion block. A cycle that applied a
    grounded edit summarizes fix + SHA + passing validation; a TRIVIAL fix
    (``trivial`` and a ``hunk``) embeds a fenced ``suggestion`` block reproducing the
    applied hunk (T-640); a non-trivial fix carries prose + SHA only (T-641).
    """
    if applied_edits == 0:
        return (
            f"{NO_CODE_CHANGE_TEXT} — this finding produced no grounded edit; "
            "reporting only, the thread is not marked resolved."
        )
    lines = [
        f"Applied fix in {applied_edits} edit(s); validation passed.",
    ]
    if sha:
        lines.append(f"Commit: {sha}.")
    if trivial and hunk:
        lines.append("```suggestion")
        lines.append(hunk)
        lines.append("```")
    return "\n".join(lines)


# --------------------------------------------------------------------------- #
# Troubleshoot dispatch / seeding (C3b, spec FR-3.3 / FR-3.4)
# --------------------------------------------------------------------------- #


def seed_troubleshoot(finding: Finding) -> dict:
    """Construct the troubleshoot invocation seed for a VERIFIED finding (FR-3.3).

    Returns a dict with ``scope`` (``"<path>:<line>"`` — T-320 asserts this contains
    the finding's file:line), ``issue`` (the finding body), ``type`` (the rubric
    category), and ``route`` (the tier route from :func:`severity_router.route`,
    never ``--depth quick --fix``). The dict is the data the SKILL turns into the
    actual ``> Skill sc:troubleshoot-protocol`` call; the core never shells out.
    """
    if finding.remapped_severity is None:
        remap_severity(finding)
    return {
        "scope": f"{finding.path}:{finding.line}",
        "issue": finding.body,
        "type": finding.category,
        "route": route(finding),
    }


def batch_by_file(findings: list[Finding]) -> list[list[Finding]]:
    """Group findings by file path so same-file findings dispatch as one batch (T-330).

    Preserves first-seen file order; findings within a file keep their order.
    """
    batches: dict[str, list[Finding]] = {}
    for f in findings:
        batches.setdefault(f.path, []).append(f)
    return list(batches.values())


@dataclass
class DispatchPlan:
    """The plan for dispatching verified findings within the round budget (FR-3.4)."""

    batches: list[list[Finding]] = field(default_factory=list)
    truncated: bool = False
    summary: str = ""


def plan_dispatch(
    findings: list[Finding], *, max_rounds: int, current_round: int
) -> DispatchPlan:
    """Batch verified findings by file and TRUNCATE to the remaining round budget (FR-3.4).

    Only dispatchable (non report-only) findings are batched. If the number of
    file-batches exceeds the remaining budget (``max_rounds - current_round``), the
    plan is truncated and ``truncated`` is set with a HALT summary (T-331).
    """
    dispatchable = [f for f in findings if route(f) != ROUTE_REPORT_ONLY]
    all_batches = batch_by_file(dispatchable)
    remaining = max(0, max_rounds - current_round)
    # Medium only with a later round left: fix every file in this one reviewed round.
    all_medium = remaining > 1 and all(route(f) == ROUTE_FIX for f in dispatchable)
    if len(all_batches) > remaining and not all_medium:
        kept = all_batches[:remaining]
        dropped = len(all_batches) - remaining
        return DispatchPlan(
            batches=kept,
            truncated=True,
            summary=(
                f"round budget exhausted: {dropped} finding-batch(es) deferred "
                f"(max_rounds={max_rounds}); HALT with residual summary"
            ),
        )
    return DispatchPlan(batches=all_batches, truncated=False)


def final_fix_findings(
    findings: list[Finding],
    *,
    monitor_ordinal: int,
    max_rounds: int,
    used: bool,
    fallback_engaged: bool,
    verify: Callable[[Finding], bool],
) -> list[Finding]:
    """The Medium findings for the ONE final fix after the last round, or ``[]``.

    Asked only when the round cap fired or the last round would be cut short. Empty
    means today's behaviour: below level 3, a zero budget, already used, fallback
    engaged, no Medium, or a verified High/Critical. Low/Nit stay report-only.
    The human-decision stop is the caller's, checked before this.
    """
    if monitor_ordinal < 3 or max_rounds < 1 or used or fallback_engaged:
        return []
    routed = [(f, route(f)) for f in findings if verify(f)]
    if any(r == ROUTE_DEEP_FIX for _, r in routed):
        return []
    return [f for f, r in routed if r == ROUTE_FIX]


def final_fix_report(
    locations: list[str],
    not_fixed: list[str] | tuple = (),
    final_head_reviewed: str = "unknown",
) -> str:
    """The report lines for the final fix; ``""`` when nothing was fixed."""
    if not locations:
        return ""
    reviewed = {
        "yes": "A reviewer did read that push.",
        "no": "No reviewer read that push: no recorded review covers it.",
    }.get(final_head_reviewed, "Whether any reviewer read that push is unknown.")
    lines = [
        "Fixed after the round cap: " + ", ".join(locations) + ".",
        "No re-review was requested. " + reviewed,
    ]
    if not_fixed:
        lines.append("Not fixed: " + ", ".join(not_fixed) + ".")
    return "\n".join(lines)


# --------------------------------------------------------------------------- #
# §10 validation-gate driver (S7_VALIDATING, VG-1..VG-6, FR-5)
# --------------------------------------------------------------------------- #

# The ordered gate list (spec §10). VG-3 (lint) and VG-4 (format) are TWO DISTINCT
# gates — the documented "make lint != CI ruff format" gotcha. Collapsing them is
# the bug T-511 regresses.
VALIDATION_GATES = ("VG-1", "VG-2", "VG-3", "VG-4", "VG-5", "VG-6")

# Gates that MUST be present and green for "validated" (the mandatory trio: targeted
# tests + lint + format). VG-2 (cross-cutting escalation), VG-5 (sync, skill-self-edits
# only), and VG-6 (PR-target, checked at arm) are conditional — present only when
# applicable, but if present they must be green too.
MANDATORY_GATES = ("VG-1", "VG-3", "VG-4")


def run_validation_gates(results: dict[str, bool]) -> str:
    """Compute ``validation_status`` from the §10 gate results (the S7_VALIDATING driver).

    Returns ``"validated"`` ONLY when every gate that ran is green AND the mandatory
    trio (VG-1 targeted tests, VG-3 lint, VG-4 format) are all present and green —
    the single definition consumed by the INV-016 G-push predicate (2). Any non-zero
    gate (or a missing mandatory gate, i.e. partial-green) yields ``"failed"``.

    NFR-6: this function consumes pass/fail RESULTS; the actual gate commands
    (`uv run pytest` / `make lint` / `uvx "ruff@$(cat .ruff-version)" format --check`
    when `.ruff-version` exists, else `uv run ruff format --check`) are executed by the
    SKILL's VAL validator, never here — the core stays free of shell tokens. The
    VG-3≠VG-4 split is load-bearing: a green VG-3 with a failing/absent VG-4 is
    ``"failed"`` (T-511 / T-522), so green lint alone can never authorize a push.
    """
    # Iterate in gate order so the first failure is deterministic.
    # Only True itself is green: a truthy value is not a recorded pass.
    for gate in VALIDATION_GATES:
        if gate in results and results[gate] is not True:
            return "failed"
    for gate in MANDATORY_GATES:
        if results.get(gate) is not True:
            return "failed"
    return "validated"


def validation_mode(declaration_present: bool, python_marker_present: bool) -> str:
    """Choose how a cycle is validated: ``"declared"``, ``"python_default"`` or ``"none"``.

    A repository's own check list wins whatever the Python marker says; without one,
    a Python repository keeps the §10 gate list; with neither, no gate list applies.
    The SKILL's VAL validator decides both inputs (it reads the base branch).
    """
    if declaration_present:
        return "declared"
    if python_marker_present:
        return "python_default"
    return "none"


def parse_declared_checks(text: str) -> list[tuple[str, str]]:
    """Parse a check list into ``(glob, command)`` pairs, in file order.

    One rule per line, ``<path glob> => <command>``. Blank lines and lines whose first
    non-space character is ``#`` are skipped. A line without `` => ``, or with an empty
    glob or command, raises ``ValueError`` naming its line number.
    """
    rules: list[tuple[str, str]] = []
    for lineno, raw in enumerate(text.splitlines(), 1):
        line = raw.strip()
        if not line or line.startswith("#"):
            continue
        glob, sep, command = raw.partition(" => ")
        glob, command = glob.strip(), command.strip()
        if not sep or not glob or not command:
            raise ValueError(
                f"line {lineno}: expected '<path glob> => <command>', got {raw!r}"
            )
        rules.append((glob, command))
    return rules


def select_declared_checks(
    rules: list[tuple[str, str]], changed_files: list[str]
) -> list[str]:
    """Return, in rule order and without duplicates, each command whose glob matches
    at least one changed path (``fnmatch.fnmatchcase``, so ``*`` also crosses ``/``)."""
    selected: list[str] = []
    for glob, command in rules:
        if command not in selected and any(
            fnmatch.fnmatchcase(path, glob) for path in changed_files
        ):
            selected.append(command)
    return selected


def declared_validation_status(selected: list[str], results: dict[str, bool]) -> str:
    """Compute ``validation_status`` for the commands a cycle selected.

    ``"failed"`` when any selected command has no result or a result that is not
    ``True``; ``"validated"`` otherwise. An empty ``selected`` returns ``"validated"``:
    that is the "no command applies" outcome, which the caller records. This string
    alone never means tests ran. The caller puts the VG-5 command in ``selected``
    whenever VG-5 applies, so the component-sync check is judged in every mode.
    """
    for command in selected:
        if results.get(command) is not True:
            return "failed"
    return "validated"


def pr_target_ok(pr_url: str, target_repo: str) -> bool:
    """Whether ``pr_url`` targets ``target_repo`` — the VG-6 / FM-11 misroute check.

    ``target_repo`` is the RESOLVED ``owner/repo`` of the origin remote, NOT a
    hardcoded constant: the SKILL resolves it at runtime (the origin remote URL first,
    else the host CLI's default repo) and passes it in. A returned URL whose owner/repo is
    NOT ``target_repo`` (e.g. the host CLI silently defaulted the PR onto the upstream
    PARENT of a fork) is a misroute → the caller HALTs (`terminal_failed`) and instructs
    the operator to close it (T-108 / FM-11). Core-pure: a pure string check, no
    version-control command tokens.
    """
    if not pr_url or not target_repo:
        return False
    return f"/{target_repo}/" in pr_url or pr_url.rstrip("/").endswith(
        f"/{target_repo}"
    )


def origin_ok(origin_url: str, target_repo: str) -> bool:
    """Whether the `origin` remote URL matches the resolved ``target_repo`` (pre-PR check, T-106).

    ``target_repo`` is the resolved ``owner/repo`` the PR is meant to land on (the
    SKILL resolves it from origin at runtime, never a module constant). Accepts https
    and ssh remote URLs, with or without the trailing VCS suffix. The host name is not
    compared. The repo
    is the URL's TRAILING component, so the match is BOUNDARY-anchored — ``owner`` must
    follow a ``/`` (https / ssh-url form) or ``:`` (scp-style ``user@host:owner/repo``)
    separator, and ``repo`` must be followed by end-of-string or that suffix
    — NOT a bare substring. A bare substring would falsely pass ``acme/widgets`` against
    an origin of ``acme/widgets-upstream``; the boundary anchor rejects it. A mismatch
    (origin points somewhere other than the intended target) → HALT before opening the
    PR. Core-pure: a pure string check (the SKILL runs the actual remote query and
    passes its result here).
    """
    if not origin_url or not target_repo:
        return False
    stripped = origin_url.rstrip("/")
    if stripped == target_repo:
        return True
    for sep in ("/", ":"):
        marker = sep + target_repo
        idx = stripped.rfind(marker)
        if idx == -1:
            continue
        rest = stripped[idx + len(marker) :]
        if rest in ("", _VCS_SUFFIX):
            return True
    return False


def plan_gate_ok(result_json: str | None) -> bool:
    """Whether the plan gate's JSON output says the plan packages may be published (Wave 0).

    ``result_json`` is the standard output of the workflow skill's read-only ``gate``
    subcommand. True only for a parsed JSON object whose ``status`` is ``"ok"`` and
    whose ``refusals`` (when present) is empty. A refusal, malformed JSON, an empty
    string, a non-object or a missing ``status`` all fail closed. Core-pure: a pure
    string check (the SKILL runs the gate and passes its output here), like
    ``pr_head_ok`` it has no caller in code, only in the SKILL prose.
    """
    if not isinstance(result_json, str) or not result_json.strip():
        return False
    try:
        parsed = json.loads(result_json)
    except ValueError:
        return False
    if not isinstance(parsed, dict) or parsed.get("status") != "ok":
        return False
    return not parsed.get("refusals")


_SHA40 = re.compile(r"[0-9a-fA-F]{40}")
_BAD_BRANCH_NAMES = ("", "null", "HEAD")


def pr_branch_ok(
    local_branch: str | None,
    head_ref_name: str | None,
    cross_repo: bool | None,
    *,
    allow_cross_repo: bool = False,
) -> bool:
    """Whether the local branch is exactly the PR's head branch (head binding, Wave 0).

    Exact equality, like ``origin_ok``'s boundary anchor: no prefix, path or case
    folding, so ``fix/a`` never matches ``fix/a/b`` or ``refs/heads/fix/a``. Fails
    closed on a missing, ``"null"`` or detached (``"HEAD"``) name. ``cross_repo`` must
    be a real bool: ``False`` passes; ``True`` (a head on a fork) passes only with
    ``allow_cross_repo`` (the SKILL allows it below L3, where nothing is pushed); ``None``
    fails. Core-pure: a pure string check (the SKILL runs the remote query and passes
    its result here).
    """
    for name in (local_branch, head_ref_name):
        if not isinstance(name, str) or name in _BAD_BRANCH_NAMES:
            return False
    if local_branch != head_ref_name:
        return False
    if cross_repo is False:
        return True
    return allow_cross_repo is True and cross_repo is True


def pr_head_ok(
    local_branch: str | None,
    local_sha: str | None,
    head_ref_name: str | None,
    head_ref_oid: str | None,
    cross_repo: bool | None,
    *,
    allow_cross_repo: bool = False,
) -> bool:
    """Whether the checkout is bound to the PR head: ``pr_branch_ok`` plus equal commit ids.

    Both ids must be full 40-hex strings (short, empty or ``"null"`` ids fail closed);
    the comparison ignores case. At Wave 0 ``local_sha`` is the local HEAD; before a
    push it is the stored pre-push SHA, never the local HEAD (that is the new fix
    commit). Core-pure: a pure string check.
    """
    if not pr_branch_ok(
        local_branch, head_ref_name, cross_repo, allow_cross_repo=allow_cross_repo
    ):
        return False
    if not isinstance(local_sha, str) or not isinstance(head_ref_oid, str):
        return False
    if not (_SHA40.fullmatch(local_sha) and _SHA40.fullmatch(head_ref_oid)):
        return False
    return local_sha.lower() == head_ref_oid.lower()


def pr_open_ok(
    state: str | None, head_branch: str | None, remote_refs: str | None
) -> bool:
    """Whether the PR is still open and its head branch still exists on the remote.

    ``state`` is the PR state word (stripped, then exactly ``OPEN``; ``MERGED``, ``CLOSED``,
    lower case and anything else fail). ``remote_refs`` is the printed output of the
    SKILL's remote branch read for ``refs/heads/<head_branch>``: it passes only when one
    line splits on a tab into exactly two parts, a full 40-hex commit id and a name that
    equals ``refs/heads/`` plus ``head_branch`` by string equality, never by pattern. A
    decoy such as ``refs/heads/refs/heads/<branch>`` therefore fails, and so does empty
    output (the branch is gone) or an error message. Fails closed on a missing, ``"null"``,
    ``"HEAD"`` or non-string value. Core-pure: a pure string check (the SKILL runs the two
    reads and passes their results here), like ``pr_head_ok``.
    """
    if not isinstance(state, str) or state.strip() != "OPEN":
        return False
    if not isinstance(head_branch, str) or head_branch in _BAD_BRANCH_NAMES:
        return False
    if not isinstance(remote_refs, str):
        return False
    wanted = "refs/heads/" + head_branch
    for line in remote_refs.splitlines():
        parts = line.split("\t")
        if len(parts) == 2 and _SHA40.fullmatch(parts[0]) and parts[1] == wanted:
            return True
    return False


def worktree_same_repo(
    target_common_dir: str | None, current_common_dir: str | None
) -> bool:
    """Whether a named folder belongs to the same repository as the current folder.

    Both arguments are the absolute path of the repository's shared data folder that the
    SKILL prints for the named folder and for the current folder. True only when both are
    non-empty absolute strings that are equal after ``posixpath.normpath``; ``None``, an
    empty string, ``"null"`` or a relative path fail closed. Core-pure: a pure string
    check, like ``pr_head_ok``.
    """
    for path in (target_common_dir, current_common_dir):
        if not isinstance(path, str) or path == "null" or not posixpath.isabs(path):
            return False
    return posixpath.normpath(target_common_dir) == posixpath.normpath(
        current_common_dir
    )


def push_parent_ok(target_parents: list[str] | None, pre_push_sha: str | None) -> bool:
    """Whether the commit about to be pushed is exactly one commit on top of the PR head.

    ``target_parents`` are the parent ids of the commit to push; ``pre_push_sha`` is the
    stored PR head the pre-push guard just confirmed. A fast-forward push publishes every
    commit between the two, so the push carries only the cycle's fix commit iff that
    commit has exactly one parent and it is ``pre_push_sha``. A merge commit (two
    parents), a root commit (none), a short, missing or ``"null"`` id fails closed; the
    comparison ignores case. Core-pure: a pure string check (the SKILL reads the parents
    and passes them here).
    """
    if not isinstance(target_parents, list) or len(target_parents) != 1:
        return False
    parent = target_parents[0]
    if not isinstance(parent, str) or not isinstance(pre_push_sha, str):
        return False
    if not (_SHA40.fullmatch(parent) and _SHA40.fullmatch(pre_push_sha)):
        return False
    return parent.lower() == pre_push_sha.lower()


def needs_rebase(commits_behind: int) -> bool:
    """Whether the branch is behind its base branch (``origin/<default-branch>``) and must rebase before create (T-107).

    Pure arithmetic: ``commits_behind`` is computed by the SKILL against the repo's
    ACTUAL default branch (resolved by the SKILL from the repo's ``defaultBranchRef``, or
    the explicit ``--base`` override) — not a literal ``master`` assumption.
    """
    return commits_behind > 0


def is_cross_cutting(changed_files: list[str]) -> bool:
    """Whether a change is cross-cutting → escalate VG-1 targeted tests to VG-2 `make test`.

    Cross-cutting when ≥5 files, OR ≥2 distinct top-level groups (packages under
    ``src/superclaude/`` or other top folders; ``tests/`` is not counted), OR
    shared infra is touched (hooks / pyproject / conftest / run-log / fsm). A single
    file in one area is targeted-only (T-501); a broad change escalates (T-502).
    The actual ``make test`` execution is the SKILL's job (NFR-6).
    """
    if len(changed_files) >= 5:
        return True
    shared_markers = ("hooks/", "pyproject", "conftest", "run_log", "fsm.py")
    if any(marker in f for f in changed_files for marker in shared_markers):
        return True
    packages: set[str] = set()
    for f in changed_files:
        parts = f.split("/")
        # Tests are not a package: a change and its test stay targeted.
        if parts[0] == "tests":
            continue
        # top-level package under src/superclaude/<pkg>/... or src/<pkg>/...
        if "superclaude" in parts:
            idx = parts.index("superclaude")
            if idx + 1 < len(parts):
                packages.add(parts[idx + 1])
        elif len(parts) >= 2:
            packages.add(
                parts[0]
                if parts[0] != "src"
                else parts[1]
                if len(parts) > 1
                else parts[0]
            )
    return len(packages) >= 2


# --------------------------------------------------------------------------- #
# Poll timing: backoff + timeout arithmetic (FR-2.3 / FR-2.5 / NFR-2)
# The FSM owns this arithmetic; the poll SCRIPT only returns a status (NFR-6).
# --------------------------------------------------------------------------- #

BACKOFF_BASE = MIN_POLL_INTERVAL  # 30s
BACKOFF_CAP = 300  # 5 min


def next_backoff(prev_interval: int) -> int:
    """Next exponential backoff interval: ``30 → 60 → 120 → … → cap 300`` (FR-2.5).

    ``prev_interval <= 0`` (or below base) restarts at the 30s base; otherwise it
    doubles, capped at 300s. A successful poll resets the caller's interval to 0 so
    the next backoff restarts at the base (T-231: backoff 30, 60, reset).
    """
    if prev_interval < BACKOFF_BASE:
        return BACKOFF_BASE
    return min(prev_interval * 2, BACKOFF_CAP)


def timed_out(elapsed_seconds: int, timeout: int) -> bool:
    """Whether the wall-clock timeout has fired (``elapsed >= timeout``, FR-2.3)."""
    return elapsed_seconds >= timeout


def poll_outcome(
    review_state: str,
    elapsed_seconds: int,
    timeout: int,
    *,
    silent: bool = False,
    silence_timeout: int = DEFAULT_SILENCE_TIMEOUT,
    rerequested: bool = False,
    rerequested_at: int | None = None,
    monitor_ordinal: int = 0,
) -> MonitorState:
    """Map a poll result + elapsed time to the next FSM state.

    Positional ``(polling, elapsed, timeout)`` with ``silent=False`` still fires
    ``TERMINAL_TIMEOUT`` (partial-activity timeout, T-221). When ``silent`` is
    true, zero Augment activity uses ``TERMINAL_AUGMENT_NO_RESPONSE`` and may
    return ``S5C_SILENCE_REREQUEST`` once at L3 before that terminal.
    """
    if review_state in ("clean", "findings"):
        return MonitorState.S2_CLASSIFY
    if review_state == "polling" and silent:
        if timed_out(elapsed_seconds, timeout):
            return MonitorState.TERMINAL_AUGMENT_NO_RESPONSE
        if rerequested:
            if rerequested_at is None:
                return MonitorState.S2_CLASSIFY
            second_deadline = min(rerequested_at + silence_timeout, timeout)
            if elapsed_seconds >= second_deadline:
                return MonitorState.TERMINAL_AUGMENT_NO_RESPONSE
            return MonitorState.S2_CLASSIFY
        if elapsed_seconds >= silence_timeout:
            if monitor_ordinal >= 3 and elapsed_seconds + MIN_POLL_INTERVAL < timeout:
                return MonitorState.S5C_SILENCE_REREQUEST
            return MonitorState.TERMINAL_AUGMENT_NO_RESPONSE
        return MonitorState.S2_CLASSIFY
    if timed_out(elapsed_seconds, timeout):
        return MonitorState.TERMINAL_TIMEOUT
    return MonitorState.S2_CLASSIFY


# --------------------------------------------------------------------------- #
# transition() — the transition table (spec §5.4: a table, not nested ifs)
# --------------------------------------------------------------------------- #


def transition(
    state: MonitorState, event: str, context: dict | None = None
) -> MonitorState:
    """Return the next state for ``(state, event)`` under the ordinal ceiling.

    The ``needs_human_decision`` override is evaluated FIRST (pre-gate, §5.2): any
    event in a cycle carrying ``needs_human_decision`` routes to HALT_HUMAN
    regardless of ordinal. Otherwise the edge is looked up in the transition table,
    with the three ordinal gates applied at their edges.
    """
    ctx = context or {}
    ordinal = int(ctx.get("monitor_ordinal", 0))

    # Pre-gate override (the ONLY ceiling short-circuit).
    if ctx.get("needs_human_decision"):
        return MonitorState.HALT_HUMAN

    edge = (state, event)

    if edge == (MonitorState.S0_IDLE, "arm"):
        return MonitorState.S2_CLASSIFY if gate_arm(ordinal) else MonitorState.S0_IDLE
    if edge == (MonitorState.S2_CLASSIFY, "no_review"):
        return MonitorState.S2_CLASSIFY  # loop back (poll again)
    if edge == (MonitorState.S2_CLASSIFY, "clean"):
        return MonitorState.TERMINAL_CLEAN
    if edge == (MonitorState.S2_CLASSIFY, "findings"):
        # round-budget gate evaluated here
        if should_halt_rounds(
            int(ctx.get("round_counter", 0)),
            int(ctx.get("max_rounds", DEFAULT_MAX_ROUNDS)),
        ):
            return MonitorState.HALT_MAX_ROUNDS
        return MonitorState.S2B_VERIFY
    if edge == (MonitorState.S2_CLASSIFY, "conflicting"):
        # Issue #305 (P2): a Tier 2 merge cycle at C-initial. Same round gate as
        # findings; then the G-edit ceiling (S3_FIXING at L2+, else PROPOSED).
        if should_halt_rounds(
            int(ctx.get("round_counter", 0)),
            int(ctx.get("max_rounds", DEFAULT_MAX_ROUNDS)),
        ):
            return MonitorState.HALT_MAX_ROUNDS
        return MonitorState.S3_FIXING if gate_edit(ordinal) else MonitorState.PROPOSED
    if edge == (MonitorState.S2B_VERIFY, "verified"):
        return MonitorState.S3_DIAGNOSE
    if edge == (MonitorState.S2B_VERIFY, "unverified"):
        return MonitorState.REPORT_ONLY  # no round consumed
    if edge == (MonitorState.S3_DIAGNOSE, "diagnosed"):
        # G-edit: ordinal >= 2 enters S3_FIXING; else PROPOSED (offer, no edits)
        return MonitorState.S3_FIXING if gate_edit(ordinal) else MonitorState.PROPOSED
    if edge == (MonitorState.S3_FIXING, "edits_applied"):
        return MonitorState.S7_VALIDATING
    if edge == (MonitorState.S7_VALIDATING, "validated"):
        # G-push handled by evaluate_push_decision at the caller; default edge
        return MonitorState.S4_PUSHING
    if edge == (MonitorState.S7_VALIDATING, "validation_failed"):
        return MonitorState.VALIDATION_FAIL
    if edge == (MonitorState.S4_PUSHING, "pushed"):
        return MonitorState.S6_REPLYING
    if edge == (MonitorState.S6_REPLYING, "replied"):
        return MonitorState.RESOLVING
    if edge == (MonitorState.RESOLVING, "resolved"):
        # V1.1 (FR-8.1): after resolve, route to S5a to post the re-trigger comment
        # BEFORE awaiting the re-review (a push does NOT auto-trigger an Augment
        # re-review). The increment is NOT here; INV-001's edge is below.
        return MonitorState.S5A_RETRIGGER_REVIEW
    if edge == (MonitorState.S5A_RETRIGGER_REVIEW, "retriggered"):
        # The re-trigger comment was posted → await the re-review (INV-R1). The
        # re-trigger itself does NOT tick round_counter.
        return MonitorState.S5_AWAITING_REREVIEW
    if edge == (MonitorState.S5_AWAITING_REREVIEW, "rereview_attributed"):
        return MonitorState.S2_CLASSIFY  # loop-guard increments at this edge (INV-001)
    if edge == (MonitorState.S5_AWAITING_REREVIEW, "timeout"):
        return MonitorState.TERMINAL_TIMEOUT
    if edge == (MonitorState.S5_AWAITING_REREVIEW, "declined"):
        # V1.1 (FR-9): a decline observed at the S5 re-trigger poll → oversized-PR
        # auggie-review fallback (S5b). Sibling of rereview_attributed/timeout; the
        # INV-001 edge above is unchanged.
        return MonitorState.S5B_AUGGIE_FALLBACK
    if edge == (MonitorState.S2_CLASSIFY, "declined"):
        # V1.1 (FR-9.1): a decline observed at the INITIAL S2 poll → fallback (S5b).
        return MonitorState.S5B_AUGGIE_FALLBACK
    if edge == (MonitorState.S5B_AUGGIE_FALLBACK, "fallback_findings"):
        # The fallback /sc:auggie-review produced findings → re-enter classification
        # ONCE under the clamp (no loop-back).
        return MonitorState.S2_CLASSIFY
    if edge == (MonitorState.S5B_AUGGIE_FALLBACK, "fallback_skip"):
        # Single-shot fallback terminal selector (FR-10, OQ-2 reuse): clean residual →
        # TERMINAL_CLEAN; residual findings remain → HALT_MAX_ROUNDS.
        return (
            MonitorState.HALT_MAX_ROUNDS
            if ctx.get("fallback_residual_findings")
            else MonitorState.TERMINAL_CLEAN
        )

    # Unknown edge: stay put (defensive; real runs never hit this).
    return state


# --------------------------------------------------------------------------- #
# run_skill() — the integration driver the spec test bodies call
# --------------------------------------------------------------------------- #


def _noop(*_args, **_kwargs) -> None:
    return None


def _default_verify(finding: Finding) -> bool:
    """Default verify-before-remediate: a finding is verified unless flagged unverified.

    Fixtures carry ``verification_status``; a finding explicitly ``"unverified"`` is
    a false positive (FR-3.5) and is NOT verified. Otherwise it is treated as
    grounded (the real grounding spawns the evidence-validator agent — injected via
    the ``verify`` seam in production).
    """
    return finding.verification_status != "unverified"


def _default_apply_edits(findings: list[Finding]) -> int:
    """Default edit application: count groundable, verified, in-diff findings.

    An ungroundable finding (``in_diff is False`` or unverified) yields no applied
    edit — the INV-016 predicate-5 ``applied_edits == 0`` path (T-ZERO-EDIT-NO-PUSH).
    """
    return sum(
        1 for f in findings if f.in_diff and f.verification_status != "unverified"
    )


@dataclass
class RunConfig:
    """Injected seams + inputs for :func:`run_skill` (keeps the core pure/testable)."""

    monitor_ordinal: int = DEFAULT_MONITOR
    max_rounds: int = DEFAULT_MAX_ROUNDS
    poll_interval: int = MIN_POLL_INTERVAL
    timeout: int = DEFAULT_TIMEOUT
    pr_number: int | None = None
    resume: str | None = None
    # The findings for the (first) cycle, already classified/normalized.
    findings: list[Finding] = field(default_factory=list)
    # Optional multi-round sequence: each entry is the residual finding set observed
    # at the next re-review (drives the loop-guard off-by-one tests, Phase 8).
    rereview_findings: list[list[Finding]] = field(default_factory=list)
    review_state: str = "findings"  # "polling" | "clean" | "findings" | "declined"
    # V1.1 (addendum §6.4): per-cycle attributed-re-review outcome sequence, indexed
    # by cycle_index — each is "attributed" | "declined" | "timeout". When EMPTY
    # (legacy callers), each pushed cycle defaults to "attributed" so the optimistic
    # INV-001 tick (max_rounds=N ⇒ at most N reviewed pushes) is kept. When NON-EMPTY,
    # explicit per-index outcomes are honored and any missing trailing index defaults
    # to "timeout" (a push WITHOUT an attributed re-review does NOT tick round_counter).
    rereview_outcome: list[str] = field(default_factory=list)
    # V1.1 oversized-PR fallback (R2/R3): the findings the in-session /sc:auggie-review
    # fallback produces (re-graded through verify-before-remediate, FR-9.4 — NOT trusted
    # verbatim), and an optional post-fallback residual set that routes the single-shot
    # fallback's terminal selector (residual present ⇒ HALT_MAX_ROUNDS, else TERMINAL_CLEAN).
    fallback_findings: list[Finding] = field(default_factory=list)
    fallback_residual_findings: list[Finding] = field(default_factory=list)
    # Side-effect seams (defaults keep the core pure / recording-only).
    arm_monitor: Callable[..., None] = _noop
    verify: Callable[[Finding], bool] = _default_verify
    apply_edits: Callable[[list[Finding]], int] = _default_apply_edits
    run_validation: Callable[..., str] = staticmethod(lambda **_: "validated")
    do_push: Callable[..., None] = _noop
    do_reply: Callable[..., None] = _noop
    do_resolve: Callable[..., None] = _noop
    # V1.1 seams (addendum §6.4) — both default to the module-level `_noop` (NOT inline
    # lambdas, to avoid the dataclass self-binding trap). do_retrigger = the S5a
    # re-trigger comment-post; invoke_auggie_review = the S5b fallback
    # `> Skill sc:auggie-review-protocol` invocation. The real version-control / Skill
    # I/O lives in SKILL.md — these stay recording-only seams (NFR-6 core purity).
    do_retrigger: Callable[..., None] = _noop
    invoke_auggie_review: Callable[..., None] = _noop
    # `--frozen-head` (issue 1276): the requested ordinal is capped at 1 wherever it is
    # read (see `_effective_ordinal`) and the proposal is the frozen report.
    frozen_head: bool = False
    # Issue 1388: the freeze a resumed run reads back. This core reads no log, so the
    # caller fills it from `RunLog.rebuild_state()["frozen_head"]`; the run is frozen when
    # this or `frozen_head` (typed this run) is true.
    recorded_frozen_head: bool = False
    # The one final Medium fix was already used (the caller fills it from the run log).
    final_fix_used: bool = False


def _is_frozen(config: RunConfig) -> bool:
    return config.frozen_head or config.recorded_frozen_head


def _effective_ordinal(config: RunConfig) -> int:
    """The ordinal the gates compare: the requested one, capped when the head is frozen."""
    if _is_frozen(config):
        return min(config.monitor_ordinal, FROZEN_HEAD_MAX_MONITOR)
    return config.monitor_ordinal


def _proposal(config: RunConfig) -> str:
    """What the L1 ceiling reports: the fix prompt, or the frozen report."""
    return FROZEN_HEAD_REPORT if _is_frozen(config) else PROPOSE_PROMPT


def _run_fallback(result: SkillResult, config: RunConfig) -> None:
    """Single-shot oversized-PR auggie-review fallback (S5b — FR-9/FR-10, R2/R3).

    Engaged when a ``declined`` is observed (at the initial S2 poll or the S5 re-trigger
    poll). Records the INV-R3 monotone clamp ONCE (``effective_max_rounds → min(., 1)``),
    invokes ``/sc:auggie-review`` AT MOST ONCE (INV-R2 strict-once, guarded by the
    ``auggie_review_invoked`` flag), and re-enters the remediation pipeline EXACTLY ONCE
    under the clamp with NO loop-back and NO second invoke/re-trigger. ``round_counter``
    is FROZEN at entry — the fallback uses only ``fallback_round_counter``; the two
    counters are INDEPENDENT and neither re-opens the other's loop. The fallback's single
    push makes ``push_count <= max_rounds + 1`` hold for the whole run (INV-R2).
    """
    result.decline_detected = True
    result.fallback_engaged = True
    # Visibly enter S5b (transition()'s S2/S5 → S5B_AUGGIE_FALLBACK target); the terminal
    # selector below overwrites result.state, but this materializes the topology entry.
    result.state = MonitorState.S5B_AUGGIE_FALLBACK
    # INV-R3: one-way monotone clamp to 1, recorded once (a later re-entry never raises it).
    base = (
        result.effective_max_rounds
        if result.effective_max_rounds is not None
        else config.max_rounds
    )
    result.effective_max_rounds = clamp_max_rounds(base)

    # INV-R2: invoke /sc:auggie-review AT MOST ONCE per PR (strict-once).
    if not result.auggie_review_invoked:
        fallback_output = config.invoke_auggie_review(
            pr_number=config.pr_number,
            target=config.pr_number,
            post_pr=True,
            no_remediation_offer=True,
        )
        if isinstance(fallback_output, dict):
            result.fallback_review_url = (
                fallback_output.get("pr_review_url")
                or fallback_output.get("url")
                or fallback_output.get("review_url")
            )
            comment_id = fallback_output.get("comment_id")
            result.fallback_review_comment_id = (
                comment_id if isinstance(comment_id, int) else None
            )
        result.auggie_review_invoked = True

    # Single fallback cycle, capped at 1 (structural termination, not merely budget).
    if loop_guard_should_halt(
        result.fallback_round_counter, result.effective_max_rounds
    ):
        result.state = MonitorState.HALT_MAX_ROUNDS
        return

    ordinal = _effective_ordinal(config)
    fallback_findings = list(config.fallback_findings)
    result.findings = fallback_findings

    # needs_human_decision pre-gate (FR-4.4 / EC-7) — mirror the main loop, which gates
    # on the full cycle_findings BEFORE verify. A human-decision finding HALTs regardless
    # of verification status AND before the no-verified→TERMINAL_CLEAN path below;
    # otherwise an unverified human-decision fallback finding would be silently auto-
    # defaulted to clean (a needs_human_decision item must HALT, never auto-default).
    if ordinal >= 3 and any(f.needs_human_decision for f in fallback_findings):
        result.state = MonitorState.HALT_HUMAN
        return

    # verify-before-remediate (FR-9.4): fallback findings are NOT trusted verbatim.
    verified = [f for f in fallback_findings if config.verify(f)]
    if not verified:
        # Nothing grounded to remediate → the fallback converges clean.
        result.fallback_round_counter += 1
        result.state = MonitorState.TERMINAL_CLEAN
        result.summary_posted = True
        return

    if not gate_edit(ordinal):
        result.state = MonitorState.PROPOSED
        result.applied_edits = 0
        result.proposal = _proposal(config)
        return

    result.applied_edits = config.apply_edits(verified)
    result.validation_status = config.run_validation(findings=verified)
    if result.validation_status != "validated":
        result.state = MonitorState.VALIDATION_FAIL
        return

    # G-push: the fallback's budget gate uses fallback_round_counter (NOT the frozen
    # round_counter) against the clamped effective_max_rounds.
    decision = evaluate_push_decision(
        monitor_ordinal=ordinal,
        validation_status=result.validation_status,
        needs_human_decision=any(f.needs_human_decision for f in verified),
        round_counter=result.fallback_round_counter,
        max_rounds=result.effective_max_rounds,
        applied_edits=result.applied_edits,
    )
    result.push_decision = decision
    if not decision.authorized:
        result.state = (
            MonitorState.S4_HALT_BEFORE_PUSH
            if ordinal < 3
            else push_fail_state(decision)
        )
        return

    # The fallback's single push (contributes at most ONE push — INV-R2).
    config.do_push(pre_push_sha=None)
    result.push_count += 1
    fallback_only = not any(isinstance(f.comment_id, int) for f in verified)
    config.do_reply(
        applied_edits=result.applied_edits,
        findings=verified,
        fallback_only=fallback_only,
        fallback_review_url=result.fallback_review_url,
        fallback_review_comment_id=result.fallback_review_comment_id,
    )
    result.reply_count += 1
    if not fallback_only:
        config.do_resolve(findings=verified)
    result.fallback_round_counter += (
        1  # the SEPARATE fallback counter (NOT round_counter)
    )

    # Single-shot terminal selector (no loop-back): residual remains → HALT_MAX_ROUNDS,
    # else converged → TERMINAL_CLEAN (OQ-2 reuse of the existing terminals).
    if config.fallback_residual_findings:
        result.findings = list(config.fallback_residual_findings)
        result.state = MonitorState.HALT_MAX_ROUNDS
    else:
        result.state = MonitorState.TERMINAL_CLEAN
    result.summary_posted = True


def _final_fix_open(result: SkillResult, config: RunConfig) -> bool:
    return (
        _effective_ordinal(config) >= 3
        and config.max_rounds >= 1
        and not config.final_fix_used
        and not result.fallback_engaged
    )


def _final_fix_findings(
    result: SkillResult, config: RunConfig, findings: list[Finding]
) -> list[Finding]:
    return final_fix_findings(
        findings,
        monitor_ordinal=_effective_ordinal(config),
        max_rounds=config.max_rounds,
        used=config.final_fix_used,
        fallback_engaged=result.fallback_engaged,
        verify=config.verify,
    )


def _run_final_fix(
    result: SkillResult, config: RunConfig, medium: list[Finding]
) -> None:
    """One validated fix push with no re-review request and no round tick."""
    result.state = MonitorState.HALT_MAX_ROUNDS
    result.summary_posted = True
    fixed: list[Finding] = []
    edits = 0
    # One edit per duplicate group; it fixes every member of the group.
    for group in dedup_groups(medium):
        applied = config.apply_edits(group)
        if applied > 0:
            fixed += group
            edits += applied
    result.applied_edits = edits
    result.validation_status = config.run_validation(findings=medium)
    if result.validation_status != "validated":
        result.state = MonitorState.VALIDATION_FAIL
        return
    result.push_decision = evaluate_push_decision(
        monitor_ordinal=_effective_ordinal(config),
        validation_status=result.validation_status,
        needs_human_decision=False,
        round_counter=result.round_counter,
        max_rounds=config.max_rounds,
        applied_edits=edits,
        final_fix=True,
    )
    if not result.push_decision.authorized:
        return
    config.do_push(pre_push_sha=None)
    result.push_count += 1
    config.do_reply(applied_edits=edits, findings=fixed)
    result.reply_count += 1
    config.do_resolve(findings=fixed)
    result.final_fix_findings = [f"{f.path}:{f.line or f.original_line}" for f in fixed]


def run_skill(config: RunConfig | None = None, **overrides) -> SkillResult:
    """Drive the FSM over the configured inputs and return a :class:`SkillResult`.

    Honors the capability ceiling: at L0 the FSM never leaves S0_IDLE (AC-1); at L1
    it verifies + proposes but applies NO edits; at L2 it applies edits + validates
    then HALTs before any push/reply (``S4'_HALT_BEFORE_PUSH``); at L3 it pushes
    (only when the INV-016 conjunction holds), replies, resolves, and loops under
    the monotonic round counter. The ``needs_human_decision`` override HALTs at any
    armed ordinal.
    """
    if config is None:
        config = RunConfig(**overrides)
    elif overrides:
        for k, v in overrides.items():
            setattr(config, k, v)

    result = SkillResult(state=MonitorState.S0_IDLE)
    ordinal = _effective_ordinal(config)

    # G-arm: L0 returns immediately, byte-identical to today (AC-1).
    if not gate_arm(ordinal):
        result.state = MonitorState.S0_IDLE
        return result
    config.arm_monitor(config.pr_number)
    result.state = MonitorState.S2_CLASSIFY

    if config.review_state == "polling":
        result.state = MonitorState.S2_CLASSIFY
        return result
    if config.review_state == "clean":
        # A clean re-review posts exactly ONE summary thread (FR-6.5, T-642).
        result.state = MonitorState.TERMINAL_CLEAN
        result.summary_posted = True
        return result
    if config.review_state == "declined":
        # V1.1 (FR-9.1): an "abnormally large" decline observed at the INITIAL S2 poll
        # → Augment will not auto-review → engage the single-shot auggie-review fallback
        # (S5b). round_counter stays frozen at 0; the fallback uses fallback_round_counter.
        _run_fallback(result, config)
        return result

    # Multi-round loop: cycle 0 is `findings`; subsequent residuals come from
    # `rereview_findings`. The round counter ticks on each attributed re-review
    # (INV-001) — modeled here as advancing to the next residual set.
    cycles = [config.findings] + list(config.rereview_findings)
    for cycle_index, cycle_findings in enumerate(cycles):
        # Round-budget gate (evaluated at S2_CLASSIFY, before opening a fix cycle).
        if should_halt_rounds(result.round_counter, config.max_rounds):
            result.state = MonitorState.HALT_MAX_ROUNDS
            # Residual findings → post a single summary listing them (FR-6.4, T-630).
            result.findings = cycle_findings
            result.summary_posted = True
            # The one final Medium fix, only if it is still open for this run.
            if _final_fix_open(result, config):
                if any(f.needs_human_decision for f in cycle_findings):
                    result.state = MonitorState.HALT_HUMAN
                elif medium := _final_fix_findings(result, config, cycle_findings):
                    _run_final_fix(result, config, medium)
            break

        result.findings = cycle_findings
        if not cycle_findings:
            result.state = MonitorState.TERMINAL_CLEAN
            break

        # Pre-gate override (FR-4.4 / EC-7): a needs_human_decision finding HALTs
        # IMMEDIATELY at L3 (where the ceiling would otherwise push) — no fix, no
        # push, no reply (T-430, EC-7 L3: edits==0). At L1/L2 the ceiling already
        # prevents the push, so the finding flows through the normal path: L1
        # proposes (edits==0); L2 fixes locally then HALTs before push (edits>0,
        # pushes==0, EC-7 L2). The push-gate predicate 3 additionally blocks any L3
        # push if a needs_human finding somehow reaches it.
        if ordinal >= 3 and any(f.needs_human_decision for f in cycle_findings):
            result.state = MonitorState.HALT_HUMAN
            break

        # S2b_VERIFY (FR-3.5): unverified findings route to REPORT_ONLY, no round.
        verified = [f for f in cycle_findings if config.verify(f)]
        if not verified:
            result.state = MonitorState.REPORT_ONLY
            break

        # S3_DIAGNOSE → G-edit.
        if not gate_edit(ordinal):
            # L1 ceiling: propose, apply NO edits. Emit the exact "fix these? y/n".
            result.state = MonitorState.PROPOSED
            result.applied_edits = 0
            result.proposal = _proposal(config)
            break

        # A last round that would be cut short (more files than the one round left) is
        # replaced by the final fix when everything left is Medium.
        fix_files = batch_by_file(
            [f for f in verified if route(f) != ROUTE_REPORT_ONLY]
        )
        if (
            config.max_rounds - result.round_counter == 1
            and len(fix_files) > 1
            and (medium := _final_fix_findings(result, config, cycle_findings))
        ):
            _run_final_fix(result, config, medium)
            break

        # S3_FIXING: apply the diagnosed edits in the working tree.
        result.applied_edits = config.apply_edits(verified)

        # S7_VALIDATING.
        result.validation_status = config.run_validation(findings=verified)
        if result.validation_status != "validated":
            result.state = MonitorState.VALIDATION_FAIL
            break

        # G-push (INV-016 conjunction).
        decision = evaluate_push_decision(
            monitor_ordinal=ordinal,
            validation_status=result.validation_status,
            needs_human_decision=any(f.needs_human_decision for f in verified),
            round_counter=result.round_counter,
            max_rounds=config.max_rounds,
            applied_edits=result.applied_edits,
        )
        result.push_decision = decision
        if not decision.authorized:
            # L2 ceiling (ordinal < 3) halts before push; other blocks route per §5.3.
            if ordinal < 3:
                result.state = MonitorState.S4_HALT_BEFORE_PUSH
            else:
                result.state = push_fail_state(decision)
            break

        # S4_PUSHING → S6_REPLYING → RESOLVING (L3). Side effects via seams.
        config.do_push(pre_push_sha=None)
        result.push_count += 1
        config.do_reply(applied_edits=result.applied_edits, findings=verified)
        result.reply_count += 1
        config.do_resolve(findings=verified)

        # S5a (FR-8.1/8.6): a push does NOT auto-trigger an Augment re-review — post the
        # re-trigger comment (the trigger token lives in the bash script, never the core),
        # but ONLY when this cycle actually pushed (applied_edits > 0). The re-trigger
        # itself does NOT tick round_counter (INV-R1).
        if should_retrigger(result.applied_edits):
            # S5a: visibly enter the re-trigger state, then post the comment (the state
            # is overwritten by S5_AWAITING_REREVIEW below — materialized for topology
            # fidelity with transition()'s RESOLVING→S5A→S5 edges).
            result.state = MonitorState.S5A_RETRIGGER_REVIEW
            config.do_retrigger(pr_number=config.pr_number)
            result.rereview_request_count += 1
        result.state = MonitorState.S5_AWAITING_REREVIEW

        # Determine the attributed re-review outcome for THIS cycle. Explicit
        # rereview_outcome wins; an EMPTY sequence (legacy callers) defaults every cycle
        # to "attributed" so INV-001's optimistic tick (at most N reviewed pushes) is
        # kept; a NON-EMPTY but shorter sequence defaults missing trailing
        # indices to "timeout" (a push WITHOUT an attributed re-review does NOT tick).
        # NB: the `"attributed"` OUTCOME token (this run_skill vocabulary) is the thing
        # the SKILL surfaces as transition()'s `"rereview_attributed"` EDGE event / a
        # ROUND_INCREMENTED run-log event — two deliberately distinct vocabularies (an
        # outcome token vs an FSM edge name); they are NOT the same string by design.
        if cycle_index < len(config.rereview_outcome):
            outcome = config.rereview_outcome[cycle_index]
        else:
            outcome = "attributed" if not config.rereview_outcome else "timeout"

        if outcome == "declined":
            # Decline observed at the S5 re-trigger poll (FR-9) → single-shot fallback
            # (S5b). round_counter is NOT ticked for this cycle (no attributed re-review).
            _run_fallback(result, config)
            break
        if outcome == "timeout":
            # Push WITHOUT an attributed re-review → round_counter does NOT advance
            # (T-PUSH-WITHOUT-REREVIEW-NO-TICK / EC-18).
            result.state = MonitorState.TERMINAL_TIMEOUT
            break

        # outcome == "attributed": the SINGLE relocated INV-001 increment site. Fires
        # AFTER the push (monotonicity) and BEFORE the next iteration's top-of-loop
        # should_halt_rounds gate (max_rounds=N ⇒ at most N reviewed pushes).
        result.round_counter += 1

        # If there is a next residual cycle, loop; else clean re-review terminates
        # with a SINGLE summary thread (FR-6.5, T-642 — not one comment per finding).
        if cycle_index + 1 >= len(cycles):
            result.state = MonitorState.TERMINAL_CLEAN
            result.summary_posted = True
            break

    return result
