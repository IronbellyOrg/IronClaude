"""Pure decision core for the ``sc:pr-submit`` merge guard (issues #375 and #1047).

The guard holds a pull request as a draft from the moment the run creates it or
attaches to it until one final decision. Checkpoints along the way confirm the PR is
still an open draft that nobody else toggled and never mark it ready;
:func:`final_release_decision` is the only function that can answer ``RELEASE``,
once, after every review and check on the final head is answered. A post-ready
window then decides whether the PR stays ready or goes back to a draft.

This module only DECIDES. It does no I/O: the protocol (``SKILL.md`` and
``refs/merge-guard.md``) reads the PR through ``scripts/set-draft-state.sh``,
calls these functions, appends the run-log events and performs the mutation.
That is the same split as the push triad and the re-trigger (NFR-6).

Core-purity (NFR-6 / AC-9): this module imports only ``enum``, ``dataclasses``,
``re`` and ``is_conflict_cycle`` from ``.conflicts``, and contains no
version-control or hosting command word on any line.

Guard state is the plain dict returned by :func:`fold_draft_guard` (or ``None``
when the run log holds no guard record); decisions read it with ``.get`` so a
hand-built dict works the same way.
"""

from __future__ import annotations

import re
from dataclasses import dataclass
from enum import Enum

from .conflicts import is_conflict_cycle

# Event names of the two guard events (the members of ``EventType`` carry the
# same values; a test pins the equality because this module cannot import them).
REQUESTED = "draft_guard_requested"
SETTLED = "draft_guard_settled"

# The strings crash recovery returns for a dangling push (see ``recovery.py``).
# ``recovery`` imports ``run_log``, which imports this module, so the values are
# repeated here and a test asserts they equal the ``recovery`` constants.
BRANCH_LANDED = "landed"
BRANCH_NOT_LANDED = "not_landed"
BRANCH_AMBIGUOUS = "ambiguous"

_CYCLE_KINDS = ("fix", "ci")
_MIN_ORDINAL = 3  # the guard acts only at --monitor 3
_PUSH_COMPLETED = "push_completed"

# The whole-run guard: one reserved cycle id, the request purposes the fold reads,
# and the closed list of post-ready window outcomes. ``fix_cycle_id`` never mints
# ``run``, so no caller can mistake it for a fix or CI cycle.
RUN_CYCLE = "run"
PURPOSE_CREATED_DRAFT = "created_draft"
PURPOSE_FINAL = "final"
PURPOSE_POST_READY = "post_ready"
POST_READY_OUTCOMES = (
    "clean",
    "findings_fixable",
    "findings_capped",
    "pending",
    "head_moved",
    "auto_merge_armed",
)
# The values ``FinalEvidence.security_review`` may take. Any other value is unknown and
# holds the release. A tuple, not a set: a value that cannot be hashed must hold too.
_SECURITY_REVIEW_VALUES = ("answered", "pending", "unobservable", "absent")


class GuardMode(str, Enum):
    """The ``--merge-guard`` flag values. ``off`` makes the guard inert."""

    DRAFT = "draft"
    OFF = "off"


class Direction(str, Enum):
    """The target state of one draft/ready mutation."""

    DRAFT = "draft"
    READY = "ready"


class Phase(str, Enum):
    """Folded guard phases. These are fold values, not ``MonitorState`` members."""

    ENGAGE_PENDING = "engage_pending"
    HELD = "held"
    RELEASE_PENDING = "release_pending"
    RELEASED = "released"
    DISABLED = "disabled"


class GuardAction(str, Enum):
    """What the protocol must do next."""

    NOOP = "noop"
    ENGAGE = "engage"
    RELEASE = "release"
    RETRY_RELEASE = "retry_release"
    REBIND = "rebind"
    HOLD = "hold"
    REPORT_HELD = "report_held"
    SKIP_ALREADY_DRAFT = "skip_already_draft"
    SKIP_USER_OVERRIDE = "skip_user_override"
    RECONCILE = "reconcile"
    HALT_PR_NOT_OPEN = "halt_pr_not_open"
    HALT_UNAVAILABLE = "halt_unavailable"
    POST_READY_WINDOW = "post_ready_window"


@dataclass(frozen=True)
class GuardRead:
    """Parsed output of the read mode of ``scripts/set-draft-state.sh``."""

    ok: bool
    state: str | None = None
    is_draft: bool | None = None
    head_sha: str | None = None
    auto_merge_armed: bool = False
    transitions: int | None = None
    complete: bool = False


@dataclass(frozen=True)
class GuardDecision:
    """One decision: the action, why, the settle cause it implies, and notes."""

    action: GuardAction
    reason: str
    cause: str | None = None
    notes: tuple[str, ...] = ()


# ---------------------------------------------------------------------------
# Cycle identity
# ---------------------------------------------------------------------------


def _is_int(value: object) -> bool:
    return isinstance(value, int) and not isinstance(value, bool)


def fix_cycle_id(kind: str, n: int) -> str:
    """``"fix-<n>"`` for kind ``fix``, ``"ci-<n>"`` for kind ``ci``.

    Raises ``ValueError`` for any other kind or when ``n < 1``. The two prefixes
    never collide with the reserved conflict-cycle prefixes.
    """
    if kind not in _CYCLE_KINDS:
        raise ValueError("cycle kind must be 'fix' or 'ci'")
    if not (_is_int(n) and n >= 1):
        raise ValueError("cycle number must be an int >= 1")
    return f"{kind}-{n}"


def next_cycle_number(events: object, kind: str) -> int:
    """1 + the highest ``<kind>-<n>`` seen in any event's ``cycle_id``; 1 when none."""
    if kind not in _CYCLE_KINDS:
        raise ValueError("cycle kind must be 'fix' or 'ci'")
    pattern = re.compile(rf"^{kind}-([0-9]+)$")
    highest = 0
    for event in _iter_events(events):
        cycle_id = event.get("cycle_id")
        if isinstance(cycle_id, str):
            match = pattern.match(cycle_id)
            if match:
                highest = max(highest, int(match.group(1)))
    return highest + 1


def _iter_events(events: object):
    if not isinstance(events, (list, tuple)):
        return
    for event in events:
        if isinstance(event, dict):
            yield event


# ---------------------------------------------------------------------------
# Fold of the two guard events
# ---------------------------------------------------------------------------


def _new_record(cycle_id: object, baseline: object, original_is_draft: object) -> dict:
    return {
        "phase": Phase.ENGAGE_PENDING.value,
        "phase_before_request": None,
        "cycle_id": cycle_id,
        "original_is_draft": original_is_draft,
        "baseline": baseline,
        "run_toggles": 0,
        "unsettled": 0,
        "failed_mutations": 0,
        "owned_draft": False,
        "disabled_cause": None,
        "release_cause": None,
        "run_owned": False,
        "redraft_pending": False,
        "ready_calls": 0,
        "progress_since_ready": False,
        "expected_head": None,
    }


def fold_draft_guard(events: object) -> dict | None:
    """Fold the guard events into the ``draft_guard`` state, or ``None`` when absent.

    Fields: ``phase``, ``phase_before_request``, ``cycle_id``,
    ``original_is_draft``, ``baseline``, ``run_toggles``, ``unsettled``,
    ``failed_mutations``, ``owned_draft``, ``disabled_cause``, ``release_cause``,
    ``run_owned``, ``redraft_pending``, ``ready_calls``, ``progress_since_ready``
    and ``expected_head``.

    ``original_is_draft`` and ``baseline`` come only from the first guard record
    (a first request, or a first skip), never from a later read. A settled
    ``not_applied`` request of either direction clears its key and returns the
    phase to the one before the request; when that request was the first guard
    record the whole record is erased, so the next request is a first request
    again. Every other ``skipped`` settle copies the event's ``cause`` into
    ``disabled_cause`` and clears ``run_owned``.

    ``expected_head`` is the first request's ``expected_head``, then the
    ``target_sha`` of every later completed push of any kind; a push without a
    non-empty ``target_sha`` leaves it unchanged. ``release_cause`` is the
    ``purpose`` of the request a confirmed ready settle answers (else the settle's
    own ``cause``), so a settle that resume reconciled keeps the request's purpose.
    ``ready_calls`` counts confirmed ready calls that landed; ``progress_since_ready``
    is false after each of them and true after a completed push that is not a
    sync push.
    """
    record: dict | None = None
    pending: dict[str, str | None] = {}  # key -> phase before that request
    purposes: dict[str, object] = {}  # key -> purpose of that request
    failed_open: dict[tuple, int] = {}  # (cycle, direction) -> failed, not yet resolved
    for event in _iter_events(events):
        event_type = event.get("event_type")
        if event_type == REQUESTED:
            record = _fold_requested(record, pending, event, purposes)
        elif event_type == SETTLED:
            record = _fold_settled(record, pending, event, failed_open, purposes)
        elif event_type == _PUSH_COMPLETED and record is not None:
            _fold_push(record, event)
    if record is not None:
        record["unsettled"] = len(pending)
    return record


def _fold_push(record: dict, event: dict) -> None:
    target_sha = event.get("target_sha")
    if isinstance(target_sha, str) and target_sha:
        record["expected_head"] = target_sha
    if (event.get("kind") or "fix") != "sync":
        record["progress_since_ready"] = True


def _fold_requested(
    record: dict | None, pending: dict, event: dict, purposes: dict
) -> dict:
    to = event.get("to")
    key = event.get("idempotency_key")
    if record is None:
        record = _new_record(
            event.get("cycle_id"),
            event.get("timeline_baseline"),
            event.get("original_is_draft"),
        )
        head = event.get("expected_head")
        if isinstance(head, str) and head:
            record["expected_head"] = head
        before = None
    else:
        before = record["phase"]
        record["phase_before_request"] = before
        record["cycle_id"] = event.get("cycle_id", record["cycle_id"])
    record["phase"] = (
        Phase.ENGAGE_PENDING.value
        if to == Direction.DRAFT.value
        else Phase.RELEASE_PENDING.value
    )
    if before is None:
        record["phase_before_request"] = None
    if isinstance(key, str):
        pending[key] = before
        purposes[key] = event.get("purpose")
    return record


def _fold_settled(
    record: dict | None,
    pending: dict,
    event: dict,
    failed_open: dict,
    purposes: dict,
) -> dict | None:
    key = event.get("idempotency_key")
    had_request = isinstance(key, str) and key in pending
    before = pending.pop(key, None) if had_request else None
    purpose = purposes.pop(key, None) if isinstance(key, str) else None
    outcome = event.get("outcome")
    cause = event.get("cause")
    to = event.get("to")
    changed = bool(event.get("changed"))

    if outcome == "skipped":
        if cause == "not_applied":
            if record is None or not had_request:
                return record  # nothing pending to undo
            if before is None:
                return None  # the first guard record never took effect
            record["phase"] = before
            return record
        if record is None:
            record = _new_record(
                event.get("cycle_id"),
                event.get("timeline_baseline"),
                event.get("original_is_draft"),
            )
        record["phase"] = Phase.DISABLED.value
        record["owned_draft"] = False
        record["run_owned"] = False
        record["disabled_cause"] = cause
        return record

    if record is None:
        return None
    scope = (event.get("cycle_id"), to)
    if outcome == "failed":
        record["phase"] = Phase.RELEASE_PENDING.value
        record["failed_mutations"] += 1
        failed_open[scope] = failed_open.get(scope, 0) + 1
        if (
            to == Direction.DRAFT.value
            and record["run_owned"]
            and record["release_cause"] == PURPOSE_FINAL
        ):
            record["redraft_pending"] = True
        return record
    if outcome == "confirmed":
        if to == Direction.DRAFT.value:
            record["phase"] = Phase.HELD.value
            record["owned_draft"] = True
            record["run_owned"] = True
            record["redraft_pending"] = False
        else:
            record["phase"] = Phase.RELEASED.value
            record["owned_draft"] = False
            record["release_cause"] = purpose if purpose is not None else cause
        if isinstance(event.get("cycle_id"), str):
            record["cycle_id"] = event["cycle_id"]  # a re-bound held guard follows it
        if changed:
            record["run_toggles"] += 1
            if to == Direction.READY.value:
                _count_ready(record)
        # A later confirmed settle of the same cycle and direction resolves the earlier
        # failed attempts: `changed` true means they changed nothing; `changed` false
        # means the PR was already in the target state, so one of them landed.
        resolved = failed_open.pop(scope, 0)
        if resolved:
            record["failed_mutations"] -= resolved
            if not changed:
                record["run_toggles"] += 1
                if to == Direction.READY.value:
                    _count_ready(record)
    return record


def _count_ready(record: dict) -> None:
    """One ready call that landed: count it and start a new progress window."""
    record["ready_calls"] += 1
    record["progress_since_ready"] = False


def pending_requests(events: object) -> list[dict]:
    """Guard requests with no matching settle, matched by ``idempotency_key``.

    The guard keeps its own crash window: ``recovery.py`` pairs only the push
    events. A retry carries a different ``:a<k>`` key suffix, so it is its own
    request.
    """
    requests: dict[str, dict] = {}
    for event in _iter_events(events):
        event_type = event.get("event_type")
        key = event.get("idempotency_key")
        if not isinstance(key, str):
            continue
        if event_type == REQUESTED:
            requests[key] = event
        elif event_type == SETTLED:
            requests.pop(key, None)
    return list(requests.values())


def held_cycle_published(events: object, guard: dict | None) -> bool:
    """True when the held cycle's push completed, normally or by recovery."""
    if not guard:
        return False
    cycle_id = guard.get("cycle_id")
    if not isinstance(cycle_id, str):
        return False
    return any(
        event.get("event_type") == "push_completed"
        and event.get("cycle_id") == cycle_id
        for event in _iter_events(events)
    )


# ---------------------------------------------------------------------------
# Status mapping
# ---------------------------------------------------------------------------


def _phase(guard: dict | None) -> str | None:
    if not guard:
        return None
    phase = guard.get("phase")
    return phase.value if isinstance(phase, Phase) else phase


def _is_off(mode: object, ordinal: object) -> bool:
    return mode == GuardMode.OFF or not (_is_int(ordinal) and ordinal >= _MIN_ORDINAL)


def guard_status(guard: dict | None, mode: object, ordinal: object) -> str:
    """The ``merge_guard`` output field: first match wins.

    ``off``, ``released``, ``held``, ``user_override`` or ``unavailable``. A run
    with the guard on that never engaged has no record and reports ``unavailable``.
    """
    if guard is None and _is_off(mode, ordinal):
        return "off"
    if guard is None:
        return "unavailable"
    phase = _phase(guard)
    if phase == Phase.HELD.value:
        return "held"
    if phase in (Phase.ENGAGE_PENDING.value, Phase.RELEASE_PENDING.value):
        return "held" if guard.get("owned_draft") else "unavailable"
    if phase == Phase.DISABLED.value:
        cause = guard.get("disabled_cause")
        if cause == "user_override":
            return "user_override"
        if cause == "already_draft":
            return "off"
        return "unavailable"
    if phase == Phase.RELEASED.value:
        return "released"
    return "unavailable"


# ---------------------------------------------------------------------------
# Toggle classification
# ---------------------------------------------------------------------------


def classify_toggles(guard: dict | None, read: GuardRead) -> str:
    """``"ok"``, ``"foreign"`` or ``"unreadable"``: the only foreign-toggle test.

    No actor identity is used (one login serves the human and the agent): the
    count of draft/ready transitions on the timeline is compared with the count
    the guard itself made, with slack for calls that failed or were never settled.
    """
    if (
        not read.ok
        or not read.complete
        or read.transitions is None
        or read.is_draft is None
        or not guard
        or not _is_int(guard.get("baseline"))
    ):
        return "unreadable"
    observed = read.transitions - guard["baseline"]
    run_toggles = guard.get("run_toggles", 0)
    slack = guard.get("unsettled", 0) + guard.get("failed_mutations", 0)
    if observed < run_toggles:
        return "unreadable"  # events are missing from the timeline
    if observed > run_toggles + slack:
        return "foreign"
    expected = {Phase.HELD.value: True, Phase.RELEASED.value: False}.get(_phase(guard))
    if expected is not None and read.is_draft != expected:
        return "foreign"
    return "ok"


# ---------------------------------------------------------------------------
# Decisions
# ---------------------------------------------------------------------------


def _inert(mode: object, ordinal: object, cycle_id: object) -> str | None:
    if mode == GuardMode.OFF:
        return "mode_off"
    if not (_is_int(ordinal) and ordinal >= _MIN_ORDINAL):
        return "ordinal"
    if is_conflict_cycle(cycle_id):
        return "conflict_cycle"
    return None


def engage_decision(
    *,
    mode: object,
    ordinal: object,
    cycle_id: object,
    guard: dict | None,
    read: GuardRead,
) -> GuardDecision:
    """Decide whether to make the PR a draft: first matching row wins."""
    inert = _inert(mode, ordinal, cycle_id)
    if inert:  # row 1
        return GuardDecision(GuardAction.NOOP, inert)
    phase = _phase(guard)
    if phase == Phase.DISABLED.value:  # row 2
        return GuardDecision(GuardAction.NOOP, "disabled")
    if not read.ok:  # row 3
        return GuardDecision(GuardAction.HALT_UNAVAILABLE, "read_failed")
    if read.state != "OPEN":  # row 4
        return GuardDecision(GuardAction.HALT_PR_NOT_OPEN, "pr_not_open")
    if phase == Phase.RELEASE_PENDING.value:
        if guard.get("owned_draft"):  # row 5
            return GuardDecision(GuardAction.RETRY_RELEASE, "release_pending")
        if guard.get("run_owned") and guard.get("redraft_pending"):  # row 6
            # The post-ready flow owns the retry of a failed re-draft.
            return GuardDecision(GuardAction.HOLD, "redraft_pending")
        return GuardDecision(GuardAction.HOLD, "ownership_unproven")  # row 6
    if phase == Phase.RELEASED.value and guard.get("release_cause") == PURPOSE_FINAL:
        return GuardDecision(GuardAction.NOOP, "finalized")  # row 6a
    if phase == Phase.HELD.value:  # row 7
        held_cycle = guard.get("cycle_id")
        if held_cycle == RUN_CYCLE:
            # The whole-run guard is held from create or attach to the final decision.
            return GuardDecision(GuardAction.NOOP, "already_held")
        if held_cycle not in (None, cycle_id):
            # A later cycle reuses the held draft: the guard must follow it, or resume
            # would judge the release against the earlier cycle's push.
            return GuardDecision(GuardAction.REBIND, "cycle_rebound")
        return GuardDecision(GuardAction.NOOP, "already_held")
    if not read.complete or read.transitions is None:  # row 8
        return GuardDecision(GuardAction.HALT_UNAVAILABLE, "timeline_unreadable")
    if guard and classify_toggles(guard, read) == "foreign":  # row 9
        return GuardDecision(
            GuardAction.SKIP_USER_OVERRIDE, "user_override", cause="user_override"
        )
    if guard is None and read.is_draft:  # row 10
        return GuardDecision(
            GuardAction.SKIP_ALREADY_DRAFT, "already_draft", cause="already_draft"
        )
    notes = ("auto_merge_armed",) if read.auto_merge_armed else ()  # row 11
    return GuardDecision(GuardAction.ENGAGE, "engage", notes=notes)


@dataclass(frozen=True)
class FinalEvidence:
    """The facts the skill computes for the one final release decision.

    ``None`` means unknown, and an unknown required fact holds the release. The last
    two fields are disclosure only: they are printed in the exit report and never
    gate anything.
    """

    # The first two and ``security_review`` never hold the release; they only name what
    # is missing in the notes of the RELEASE answer. ``None`` still holds (unknown).
    reviews_unanswered: int | None = None  # started reviews with no attributed answer
    rereview_pending: bool | None = None
    threads_blocking: int | None = None  # fix-routed bot threads not resolved
    threads_unanswered: int | None = None  # bot threads with no disposition reply
    pushes_unconfirmed: int | None = None  # initiated pushes with no completed record
    # answered | pending | unobservable | absent; any other value is unknown
    security_review: str | None = None
    ci_green_sha: str | None = None  # the head the CI wait proved green
    ci_vacuous: bool | None = None  # proven repository without CI workflows
    final_head_reviewed: bool | None = None  # disclosure only
    unverified_medium_plus_count: int | None = None  # disclosure only


def _open_gate(read: GuardRead) -> GuardDecision | None:
    """The read and open-state rows: a failed read holds, a closed or merged PR halts."""
    if not read.ok:
        return GuardDecision(GuardAction.HOLD, "read_failed")
    if read.state != "OPEN":
        return GuardDecision(GuardAction.HALT_PR_NOT_OPEN, "pr_not_open")
    return None


def merged_read(read: GuardRead) -> bool:
    """True only for a successful read whose state word is exactly ``MERGED``.

    The exit report names a merge only on this verified answer; the not-open halt
    of :func:`_open_gate` (closed and merged alike) never does. The comparison is
    exact on purpose, like the guard's own ``read.state != "OPEN"`` tests; the push
    check ``pr_open_ok`` in ``fsm`` strips the state word.
    """
    return read.ok is True and read.state == "MERGED"


def _read_gate(guard: dict | None, read: GuardRead) -> GuardDecision | None:
    """The read, open-state and foreign-toggle rows shared by the whole-run decisions."""
    gated = _open_gate(read)
    if gated:
        return gated
    verdict = classify_toggles(guard, read)
    if verdict == "unreadable":
        return GuardDecision(GuardAction.HOLD, "timeline_unreadable")
    if verdict == "foreign":
        return GuardDecision(
            GuardAction.SKIP_USER_OVERRIDE, "user_override", cause="user_override"
        )
    return None


def final_release_decision(
    *,
    mode: object,
    ordinal: object,
    guard: dict | None,
    read: GuardRead,
    evidence: FinalEvidence,
) -> GuardDecision:
    """Decide the one final ready call of a guarded run: first matching row wins.

    This is the only function that returns ``GuardAction.RELEASE``. It takes no
    cycle id and no round or cap input: a run at the last round, or one whose reviewer
    never answered, releases when CI is green and no thread is open. An unanswered
    review, a pending re-review and a security review that is not ``answered`` do not
    hold; the RELEASE answer names each in ``notes``. A required fact that is unknown
    (``None``, or a ``security_review`` outside its four values) holds with
    ``<field>_unknown``.
    """
    inert = _inert(mode, ordinal, RUN_CYCLE)
    if inert:  # row 1
        return GuardDecision(GuardAction.NOOP, inert)
    phase = _phase(guard)
    if phase == Phase.RELEASED.value:  # row 2
        return GuardDecision(GuardAction.NOOP, "finalized")
    if phase == Phase.DISABLED.value:
        return GuardDecision(GuardAction.NOOP, "off")
    if phase == Phase.ENGAGE_PENDING.value or (guard or {}).get("unsettled", 0) > 0:
        return GuardDecision(GuardAction.HOLD, "guard_unsettled")
    if phase not in (Phase.HELD.value, Phase.RELEASE_PENDING.value):
        return GuardDecision(GuardAction.NOOP, "not_held")
    if guard.get("owned_draft") is not True:  # row 3
        return GuardDecision(GuardAction.HOLD, "ownership_unproven")
    gated = _read_gate(guard, read)  # rows 4 to 7
    if gated:
        return gated
    if read.auto_merge_armed:  # row 8
        return GuardDecision(GuardAction.HOLD, "auto_merge_armed")
    if evidence.reviews_unanswered is None:  # row 9
        return GuardDecision(GuardAction.HOLD, "reviews_unanswered_unknown")
    if evidence.rereview_pending is None:
        return GuardDecision(GuardAction.HOLD, "rereview_pending_unknown")
    if evidence.threads_blocking is None:
        return GuardDecision(GuardAction.HOLD, "threads_blocking_unknown")
    if evidence.threads_unanswered is None:
        return GuardDecision(GuardAction.HOLD, "threads_unanswered_unknown")
    if evidence.pushes_unconfirmed is None:
        return GuardDecision(GuardAction.HOLD, "pushes_unconfirmed_unknown")
    if evidence.security_review not in _SECURITY_REVIEW_VALUES:
        return GuardDecision(GuardAction.HOLD, "security_review_unknown")
    expected = guard.get("expected_head")
    if expected is None:
        return GuardDecision(GuardAction.HOLD, "expected_head_unknown")
    vacuous = evidence.ci_vacuous is True
    if evidence.ci_green_sha is None and not vacuous:
        return GuardDecision(GuardAction.HOLD, "ci_green_sha_unknown")
    if evidence.pushes_unconfirmed > 0:  # row 10
        return GuardDecision(GuardAction.HOLD, "push_unconfirmed")
    if guard.get("ready_calls", 0) >= 1 and not guard.get("progress_since_ready"):
        return GuardDecision(GuardAction.HOLD, "redraft_without_progress")
    # Rows 11 and 12 (unanswered reviews, pending re-review, security review) no longer
    # hold: they are named in the notes of the RELEASE answer below.
    if evidence.threads_blocking > 0:  # row 13
        return GuardDecision(GuardAction.HOLD, "threads_blocking")
    if evidence.threads_unanswered > 0:  # row 14
        return GuardDecision(GuardAction.HOLD, "threads_unanswered")
    if read.head_sha != expected or (
        not vacuous and evidence.ci_green_sha != expected
    ):  # row 15
        return GuardDecision(GuardAction.HOLD, "head_mismatch")
    missing = (
        ("review_unanswered", evidence.reviews_unanswered > 0),
        ("rereview_pending", evidence.rereview_pending),
        (
            f"security_review_{evidence.security_review}",
            evidence.security_review in ("pending", "unobservable"),
        ),
    )
    notes = tuple(note for note, is_missing in missing if is_missing)
    return GuardDecision(GuardAction.RELEASE, "final", PURPOSE_FINAL, notes)  # row 16


def checkpoint_decision(
    *, mode: object, ordinal: object, guard: dict | None, read: GuardRead
) -> GuardDecision:
    """Confirm the PR is still an open draft nobody else toggled; never releases."""
    inert = _inert(mode, ordinal, RUN_CYCLE)
    if inert:  # row 1
        return GuardDecision(GuardAction.NOOP, inert)
    phase = _phase(guard)
    if not guard or phase in (Phase.RELEASED.value, Phase.DISABLED.value):  # row 2
        return GuardDecision(GuardAction.NOOP, "not_held")
    if phase == Phase.ENGAGE_PENDING.value or guard.get("unsettled", 0) > 0:
        return GuardDecision(GuardAction.HOLD, "guard_unsettled")  # never NOOP
    gated = _read_gate(guard, read)  # rows 3 to 6
    if gated:
        return gated
    return GuardDecision(GuardAction.NOOP, "held_ok")  # row 7


def post_ready_outcome(
    *,
    auto_merge_armed: object,
    head_moved: object,
    findings: object,
    rounds_left: object,
    pending: object,
) -> str:
    """Reduce the post-ready window facts to one outcome; an unknown fact is pending."""
    facts = (auto_merge_armed, head_moved, findings, rounds_left, pending)
    if any(fact is None for fact in facts):
        return "pending"
    if auto_merge_armed:
        return "auto_merge_armed"
    if head_moved:
        return "head_moved"
    if findings > 0:
        return "findings_fixable" if rounds_left else "findings_capped"
    if pending:
        return "pending"
    return "clean"


def post_ready_decision(
    *, guard: dict | None, read: GuardRead, outcome: object
) -> GuardDecision:
    """Decide what a post-ready outcome does: an owned re-draft, else report."""
    state = guard or {}
    # Row 1: a clean window sends clean, unless an earlier re-draft landed on the live
    # draft and its settle failed. That one still needs its confirming call (row 10), or
    # the fold keeps the guard unavailable and the next final release is blocked.
    # A clean window still needs an open PR: one closed or merged during the window is
    # not a successful run, so the read and open-state rows run before clean is sent.
    landed_redraft = (
        state.get("release_cause") == PURPOSE_FINAL
        and bool(state.get("run_owned"))
        and bool(state.get("redraft_pending"))
        and read.is_draft is True
    )
    if outcome == "clean" and not landed_redraft:  # row 1
        return _open_gate(read) or GuardDecision(GuardAction.NOOP, "clean")
    if state.get("release_cause") != PURPOSE_FINAL:  # row 2
        return GuardDecision(GuardAction.NOOP, "not_final")
    if not state.get("run_owned"):  # row 3
        return GuardDecision(GuardAction.NOOP, "not_owned")
    gated = _read_gate(guard, read)  # rows 4 to 7
    if gated:
        return gated
    # Row 8: a live draft needs no re-draft, unless an earlier re-draft that landed is
    # still pending (its settle failed). Then row 10 engages: the idempotent draft call
    # answers ``changed: false`` and its confirmed settle clears the pending flag.
    if read.is_draft is True and not state.get("redraft_pending"):  # row 8
        return GuardDecision(GuardAction.NOOP, "already_draft")
    if state.get("failed_mutations", 0) >= 2 and read.is_draft is not True:  # row 9
        return GuardDecision(GuardAction.HOLD, "redraft_failed")
    return GuardDecision(  # row 10
        GuardAction.ENGAGE, f"post_ready_{outcome}", cause=PURPOSE_POST_READY
    )


def _created_draft_confirmed(
    guard: dict, request: dict, read: GuardRead | None
) -> bool:
    """A dangling create-time request whose PR is a draft with no toggle since the baseline."""
    baseline = guard.get("baseline")
    return (
        request.get("purpose") == PURPOSE_CREATED_DRAFT
        and request.get("original_is_draft") is False
        and read is not None
        and read.ok
        and read.complete
        and read.is_draft is True
        and _is_int(read.transitions)
        and _is_int(baseline)
        and read.transitions - baseline == guard.get("run_toggles", 0)
    )


def _reconcile(guard: dict, read: GuardRead | None, pending: list) -> GuardDecision:
    """Resume row 3: settle the last unsettled request from the live state."""
    request = pending[-1]
    if _created_draft_confirmed(guard, request, read):
        return GuardDecision(
            GuardAction.RECONCILE,
            "created_draft_confirmed",
            cause=PURPOSE_CREATED_DRAFT,
        )
    if (
        read is None
        or classify_toggles(guard, read) in ("unreadable", "foreign")
        or read.transitions is None
    ):
        return GuardDecision(GuardAction.RECONCILE, "ambiguous")
    observed = read.transitions - guard["baseline"]
    run_toggles = guard.get("run_toggles", 0)
    # `failed_mutations` counts only failed attempts that no later settle of the same cycle
    # and direction resolved (the fold folds a landed one into `run_toggles`), so up to that
    # many transitions may have happened without being counted. The live state decides; the
    # count only has to fit that allowance. A person's single toggle in the request's own
    # direction cannot be told from the request, so it reconciles as applied.
    uncertain = guard.get("failed_mutations", 0)
    wants_draft = request.get("to") == Direction.DRAFT.value
    matches = read.is_draft is wants_draft
    if matches and run_toggles + 1 <= observed <= run_toggles + 1 + uncertain:
        return GuardDecision(
            GuardAction.RECONCILE, "resume_reconciled", cause="resume_reconciled"
        )
    if not matches and run_toggles <= observed <= run_toggles + uncertain:
        return GuardDecision(GuardAction.RECONCILE, "not_applied", cause="not_applied")
    return GuardDecision(GuardAction.RECONCILE, "ambiguous")


def resume_decision(
    *,
    mode: object,
    ordinal: object,
    guard: dict | None,
    read: GuardRead | None,
    pending: list,
    dangling_branch: str | None,
    published: bool,
) -> GuardDecision:
    """Decide what ``--resume`` does about the guard: first matching row wins.

    ``dangling_branch`` is ``None`` or a ``BRANCH_*`` constant; ``published`` is
    :func:`held_cycle_published` (a push that completed normally before the
    crash leaves no dangling window, for a log written by the per-cycle guard).
    Row 4 runs :func:`checkpoint_decision`: a resume never marks the PR ready, the
    final decision does.
    """
    if not guard:  # row 1
        return GuardDecision(GuardAction.NOOP, "no_guard")
    phase = _phase(guard)
    settled_phases = (Phase.RELEASED.value, Phase.DISABLED.value)
    if (not _is_int(ordinal) or ordinal < _MIN_ORDINAL or mode == GuardMode.OFF) and (
        phase not in settled_phases
    ):  # row 2
        return GuardDecision(GuardAction.REPORT_HELD, "held_report")
    if pending:  # row 3
        return _reconcile(guard, read, pending)
    if _inert(mode, ordinal, RUN_CYCLE) is None:
        if (
            phase == Phase.RELEASED.value
            and guard.get("release_cause") == PURPOSE_FINAL
        ):
            return GuardDecision(
                GuardAction.POST_READY_WINDOW, "finalized_resume"
            )  # row 3a
        if (
            phase == Phase.RELEASE_PENDING.value
            and guard.get("run_owned")
            and guard.get("redraft_pending")
        ):
            return GuardDecision(
                GuardAction.POST_READY_WINDOW, "redraft_resume"
            )  # row 3b
    if phase == Phase.HELD.value and (dangling_branch == BRANCH_LANDED or published):
        if read is None:  # row 4
            return GuardDecision(GuardAction.HOLD, "read_failed")
        return checkpoint_decision(mode=mode, ordinal=ordinal, guard=guard, read=read)
    if dangling_branch == BRANCH_NOT_LANDED and phase == Phase.HELD.value:  # row 5
        return GuardDecision(GuardAction.NOOP, "held_through_redrive")
    if dangling_branch == BRANCH_AMBIGUOUS:  # row 6
        return GuardDecision(GuardAction.HOLD, "ambiguous_remote_tip")
    if phase == Phase.RELEASE_PENDING.value:
        if guard.get("owned_draft"):  # row 7
            return GuardDecision(GuardAction.RETRY_RELEASE, "release_pending")
        if read is not None and read.is_draft:  # row 8
            return GuardDecision(GuardAction.HOLD, "ownership_unproven")
    return GuardDecision(GuardAction.NOOP, "nothing_to_do")  # row 9


__all__ = [
    "BRANCH_AMBIGUOUS",
    "BRANCH_LANDED",
    "BRANCH_NOT_LANDED",
    "POST_READY_OUTCOMES",
    "PURPOSE_CREATED_DRAFT",
    "PURPOSE_FINAL",
    "PURPOSE_POST_READY",
    "RUN_CYCLE",
    "Direction",
    "FinalEvidence",
    "GuardAction",
    "GuardDecision",
    "GuardMode",
    "GuardRead",
    "Phase",
    "checkpoint_decision",
    "classify_toggles",
    "engage_decision",
    "final_release_decision",
    "fix_cycle_id",
    "fold_draft_guard",
    "guard_status",
    "held_cycle_published",
    "merged_read",
    "next_cycle_number",
    "pending_requests",
    "post_ready_decision",
    "post_ready_outcome",
    "resume_decision",
]
