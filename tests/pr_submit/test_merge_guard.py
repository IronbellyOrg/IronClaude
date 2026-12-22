"""Tests for the pure merge-guard core (issue #375): ids, fold, status, matchers."""

from __future__ import annotations

import re
from pathlib import Path

import pytest

from superclaude.pr_submit import conflicts, recovery
from superclaude.pr_submit import merge_guard as mg
from superclaude.pr_submit.fsm import parse_args
from superclaude.pr_submit.models import EventType

MODULE = Path(mg.__file__)


# --- event builders -------------------------------------------------------------


def _key(cycle: str, to: str, attempt: int = 1) -> str:
    return f"guard:r1:{cycle}:{to}:a{attempt}"


def req(
    to,
    *,
    cycle="fix-1",
    attempt=1,
    baseline=None,
    original=None,
    purpose=None,
    expected_head=None,
):
    event = {
        "event_type": "draft_guard_requested",
        "run_id": "r1",
        "cycle_id": cycle,
        "to": to,
        "idempotency_key": _key(cycle, to, attempt),
    }
    if baseline is not None:
        event["timeline_baseline"] = baseline
    if original is not None:
        event["original_is_draft"] = original
    if purpose is not None:
        event["purpose"] = purpose
    if expected_head is not None:
        event["expected_head"] = expected_head
    return event


def settled(
    to,
    outcome,
    *,
    changed=False,
    cause=None,
    cycle="fix-1",
    attempt=1,
    original=None,
    with_key=True,
):
    event = {
        "event_type": "draft_guard_settled",
        "run_id": "r1",
        "cycle_id": cycle,
        "to": to,
        "outcome": outcome,
        "changed": changed,
        "cause": cause,
    }
    if with_key:
        event["idempotency_key"] = _key(cycle, to, attempt)
    if original is not None:
        event["original_is_draft"] = original
    return event


def push_completed(cycle, **extra):
    return {"event_type": "push_completed", "cycle_id": cycle, **extra}


ENGAGED = [
    req("draft", baseline=2, original=False),
    settled("draft", "confirmed", changed=True),
]


# --- cycle ids ------------------------------------------------------------------


def test_fix_cycle_id_values_and_errors():
    assert mg.fix_cycle_id("fix", 2) == "fix-2"
    assert mg.fix_cycle_id("ci", 1) == "ci-1"
    for kind, n in (
        ("sync", 1),
        ("conflict", 1),
        ("fix", 0),
        ("ci", -1),
        ("fix", True),
    ):
        with pytest.raises(ValueError):
            mg.fix_cycle_id(kind, n)


@pytest.mark.parametrize("kind", ["fix", "ci"])
def test_fix_cycle_ids_never_look_like_conflict_cycles(kind):
    assert not conflicts.is_conflict_cycle(mg.fix_cycle_id(kind, 1))
    assert not mg.fix_cycle_id(kind, 7).startswith(conflicts.CONFLICT_CYCLE_PREFIXES)


def test_next_cycle_number():
    assert mg.next_cycle_number([], "fix") == 1
    events = [
        {"cycle_id": "fix-1"},
        {"cycle_id": "fix-2"},
        {"cycle_id": "ci-4"},
        {"cycle_id": "sync-9"},
        {},
    ]
    assert mg.next_cycle_number(events, "fix") == 3
    assert mg.next_cycle_number(events, "ci") == 5
    assert mg.next_cycle_number("not a list", "fix") == 1
    with pytest.raises(ValueError):
        mg.next_cycle_number([], "sync")


# --- fold -----------------------------------------------------------------------

FOLD_CASES = {
    "engage_confirmed_changed": (
        ENGAGED,
        {
            "phase": "held",
            "owned_draft": True,
            "run_toggles": 1,
            "unsettled": 0,
            "baseline": 2,
            "original_is_draft": False,
            "failed_mutations": 0,
        },
    ),
    "request_only": (
        [req("draft", baseline=4, original=False)],
        {
            "phase": "engage_pending",
            "unsettled": 1,
            "owned_draft": False,
            "baseline": 4,
        },
    ),
    "draft_failed": (
        [req("draft", baseline=1, original=False), settled("draft", "failed")],
        {
            "phase": "release_pending",
            "failed_mutations": 1,
            "owned_draft": False,
            "run_toggles": 0,
            "unsettled": 0,
        },
    ),
    "draft_confirmed_not_changed": (
        [
            req("draft", baseline=1, original=False),
            settled("draft", "confirmed", changed=False),
        ],
        {"phase": "held", "owned_draft": True, "run_toggles": 0},
    ),
    "ready_confirmed_changed": (
        ENGAGED + [req("ready"), settled("ready", "confirmed", changed=True)],
        {"phase": "released", "owned_draft": False, "run_toggles": 2, "unsettled": 0},
    ),
    "ready_confirmed_not_changed": (
        ENGAGED + [req("ready"), settled("ready", "confirmed", changed=False)],
        {"phase": "released", "owned_draft": False, "run_toggles": 1},
    ),
    "ready_request_only": (
        ENGAGED + [req("ready")],
        {
            "phase": "release_pending",
            "phase_before_request": "held",
            "unsettled": 1,
            "owned_draft": True,
        },
    ),
    "ready_failed": (
        ENGAGED + [req("ready"), settled("ready", "failed")],
        {
            "phase": "release_pending",
            "failed_mutations": 1,
            "owned_draft": True,
            "run_toggles": 1,
        },
    ),
    "skip_already_draft_without_request": (
        [
            settled(
                "draft", "skipped", cause="already_draft", with_key=False, original=True
            )
        ],
        {
            "phase": "disabled",
            "disabled_cause": "already_draft",
            "original_is_draft": True,
            "owned_draft": False,
            "unsettled": 0,
        },
    ),
    "skip_user_override_after_hold": (
        ENGAGED + [settled("ready", "skipped", cause="user_override", with_key=False)],
        {
            "phase": "disabled",
            "disabled_cause": "user_override",
            "owned_draft": False,
            "run_toggles": 1,
        },
    ),
    # A later confirmed settle of the same cycle and direction resolves the failed attempt:
    # changed true means the failed call changed nothing, so it no longer widens the count.
    "retry_after_failed_engage": (
        [
            req("draft", baseline=1, original=False),
            settled("draft", "failed"),
            req("draft", attempt=2),
            settled("draft", "confirmed", changed=True, attempt=2),
        ],
        {
            "phase": "held",
            "failed_mutations": 0,
            "run_toggles": 1,
            "owned_draft": True,
            "baseline": 1,
            "unsettled": 0,
        },
    ),
    # changed false means the PR was already in the target state: the failed call landed,
    # so its transition is counted exactly and no allowance is left.
    "retry_changed_false_counts_the_landed_attempt": (
        ENGAGED
        + [
            req("ready"),
            settled("ready", "failed"),
            req("ready", attempt=2),
            settled("ready", "confirmed", changed=False, attempt=2),
        ],
        {
            "phase": "released",
            "failed_mutations": 0,
            "run_toggles": 2,
            "owned_draft": False,
            "unsettled": 0,
        },
    ),
    "unresolved_failed_release_keeps_one_allowance": (
        ENGAGED + [req("ready"), settled("ready", "failed")],
        {
            "phase": "release_pending",
            "failed_mutations": 1,
            "run_toggles": 1,
            "owned_draft": True,
            "unsettled": 0,
        },
    ),
    "ready_not_applied_returns_to_held": (
        ENGAGED + [req("ready"), settled("ready", "skipped", cause="not_applied")],
        {
            "phase": "held",
            "unsettled": 0,
            "owned_draft": True,
            "run_toggles": 1,
            "failed_mutations": 0,
            "disabled_cause": None,
        },
    ),
    # A ready-direction not_applied returns to the phase before the request, so
    # after a failed release it is RELEASE_PENDING again, and it leaves the failure
    # count and ownership alone whether or not the draft was owned.
    "ready_not_applied_after_failed_release": (
        ENGAGED
        + [
            req("ready"),
            settled("ready", "failed"),
            req("ready", attempt=2),
            settled("ready", "skipped", cause="not_applied", attempt=2),
        ],
        {
            "phase": "release_pending",
            "unsettled": 0,
            "failed_mutations": 1,
            "owned_draft": True,
            "run_toggles": 1,
            "disabled_cause": None,
        },
    ),
    "ready_not_applied_after_failed_engage": (
        [
            req("draft", baseline=1, original=False),
            settled("draft", "failed"),
            req("ready"),
            settled("ready", "skipped", cause="not_applied"),
        ],
        {
            "phase": "release_pending",
            "unsettled": 0,
            "failed_mutations": 1,
            "owned_draft": False,
            "run_toggles": 0,
            "disabled_cause": None,
        },
    ),
    # A failed draft call leaves ownership as it was: still owned after an earlier
    # confirmed engage.
    "draft_failed_keeps_ownership": (
        ENGAGED
        + [req("draft", cycle="fix-2"), settled("draft", "failed", cycle="fix-2")],
        {
            "phase": "release_pending",
            "unsettled": 0,
            "failed_mutations": 1,
            "owned_draft": True,
            "run_toggles": 1,
        },
    ),
    # original_is_draft comes only from the first guard record, never from a later
    # skip settle either.
    "later_skip_does_not_overwrite_original_is_draft": (
        ENGAGED
        + [
            settled(
                "ready",
                "skipped",
                cause="user_override",
                with_key=False,
                original=True,
            )
        ],
        {"phase": "disabled", "original_is_draft": False, "owned_draft": False},
    ),
    "draft_not_applied_after_failed_engage_returns_to_release_pending": (
        [
            req("draft", baseline=1, original=False),
            settled("draft", "failed"),
            req("draft", attempt=2),
            settled("draft", "skipped", cause="not_applied", attempt=2),
        ],
        {
            "phase": "release_pending",
            "unsettled": 0,
            "failed_mutations": 1,
            "owned_draft": False,
            "run_toggles": 0,
            "disabled_cause": None,
        },
    ),
    # A draft-direction not_applied must leave ownership and the toggle counters
    # alone whatever the earlier state was (owned, released or disabled).
    "draft_not_applied_keeps_a_held_state": (
        ENGAGED
        + [
            req("draft", cycle="fix-2"),
            settled("draft", "skipped", cause="not_applied", cycle="fix-2"),
        ],
        {
            "phase": "held",
            "unsettled": 0,
            "owned_draft": True,
            "run_toggles": 1,
            "failed_mutations": 0,
            "disabled_cause": None,
        },
    ),
    "draft_not_applied_keeps_a_released_state": (
        ENGAGED
        + [
            req("ready"),
            settled("ready", "confirmed", changed=True),
            req("draft", cycle="fix-2"),
            settled("draft", "skipped", cause="not_applied", cycle="fix-2"),
        ],
        {
            "phase": "released",
            "unsettled": 0,
            "owned_draft": False,
            "run_toggles": 2,
            "failed_mutations": 0,
            "disabled_cause": None,
        },
    ),
    "draft_not_applied_keeps_a_disabled_state": (
        [
            settled(
                "draft",
                "skipped",
                cause="already_draft",
                with_key=False,
                original=True,
            ),
            req("draft", cycle="fix-2"),
            settled("draft", "skipped", cause="not_applied", cycle="fix-2"),
        ],
        {
            "phase": "disabled",
            "unsettled": 0,
            "owned_draft": False,
            "run_toggles": 0,
            "original_is_draft": True,
            "disabled_cause": "already_draft",
        },
    ),
}


@pytest.mark.parametrize("name", sorted(FOLD_CASES))
def test_fold_effect_table(name):
    events, expected = FOLD_CASES[name]
    state = mg.fold_draft_guard(events)
    assert state is not None
    for key, value in expected.items():
        assert state[key] == value, (name, key, state)


def test_fold_returns_none_without_guard_events():
    assert mg.fold_draft_guard([]) is None
    assert (
        mg.fold_draft_guard([{"event_type": "push_completed", "cycle_id": "fix-1"}])
        is None
    )
    assert mg.fold_draft_guard("not a list") is None


def test_fold_first_request_not_applied_erases_the_record():
    events = [
        req("draft", baseline=1, original=False),
        settled("draft", "skipped", cause="not_applied"),
    ]
    assert mg.fold_draft_guard(events) is None


def test_fold_request_not_applied_request_takes_a_fresh_baseline():
    events = [
        req("draft", baseline=1, original=False),
        settled("draft", "skipped", cause="not_applied"),
        req("draft", cycle="fix-2", baseline=5, original=True),
    ]
    state = mg.fold_draft_guard(events)
    assert state["baseline"] == 5
    assert state["original_is_draft"] is True
    assert state["phase"] == "engage_pending"
    assert state["cycle_id"] == "fix-2"


def test_fold_user_override_sets_disabled_cause_and_feeds_guard_status():
    state = mg.fold_draft_guard(
        ENGAGED + [settled("ready", "skipped", cause="user_override", with_key=False)]
    )
    assert (state["phase"], state["owned_draft"], state["disabled_cause"]) == (
        "disabled",
        False,
        "user_override",
    )
    assert mg.guard_status(state, "draft", 3) == "user_override"


def test_fold_original_is_draft_comes_only_from_the_first_record():
    events = ENGAGED + [
        req("ready", original=True),
        settled("ready", "confirmed", changed=True, original=True),
    ]
    assert mg.fold_draft_guard(events)["original_is_draft"] is False


def test_fold_state_is_plain_data():
    state = mg.fold_draft_guard(ENGAGED)
    assert type(state["phase"]) is str
    assert set(state) == {
        "phase",
        "phase_before_request",
        "cycle_id",
        "original_is_draft",
        "baseline",
        "run_toggles",
        "unsettled",
        "failed_mutations",
        "owned_draft",
        "disabled_cause",
        "release_cause",
        "run_owned",
        "redraft_pending",
        "ready_calls",
        "progress_since_ready",
        "expected_head",
    }


# --- whole-run guard fold fields ------------------------------------------------

HEAD1 = "1" * 40
HEAD2 = "2" * 40
HEAD3 = "3" * 40


def created_run(head=HEAD1):
    """A run that created its PR as a draft: ownership request and settle, cycle `run`."""
    return [
        req(
            "draft",
            cycle=mg.RUN_CYCLE,
            baseline=0,
            original=False,
            purpose=mg.PURPOSE_CREATED_DRAFT,
            expected_head=head,
        ),
        settled("draft", "confirmed", cycle=mg.RUN_CYCLE, cause="created_draft"),
    ]


def final_ready(*, attempt=1, changed=True, cause=None, purpose=mg.PURPOSE_FINAL):
    return [
        req("ready", cycle=mg.RUN_CYCLE, attempt=attempt, purpose=purpose),
        settled(
            "ready",
            "confirmed",
            cycle=mg.RUN_CYCLE,
            attempt=attempt,
            changed=changed,
            cause=cause,
        ),
    ]


def test_the_run_cycle_is_reserved_and_never_minted():
    assert mg.RUN_CYCLE == "run"
    for kind in ("run", "sync", "conflict", "fix-1"):
        with pytest.raises(ValueError):
            mg.fix_cycle_id(kind, 1)
    assert not conflicts.is_conflict_cycle(mg.RUN_CYCLE)
    assert mg.GuardAction.POST_READY_WINDOW.value == "post_ready_window"
    assert mg.POST_READY_OUTCOMES == (
        "clean",
        "findings_fixable",
        "findings_capped",
        "pending",
        "head_moved",
        "auto_merge_armed",
    )


def test_a_created_draft_folds_to_held_and_owned_with_the_expected_head():
    state = mg.fold_draft_guard(created_run())
    assert state["phase"] == "held"
    assert state["owned_draft"] is True
    assert state["run_owned"] is True
    assert state["expected_head"] == HEAD1
    assert state["cycle_id"] == mg.RUN_CYCLE
    assert (state["ready_calls"], state["release_cause"]) == (0, None)
    assert state["redraft_pending"] is False


def test_the_final_ready_reads_its_cause_from_the_request_purpose():
    state = mg.fold_draft_guard(created_run() + final_ready(cause="resume_reconciled"))
    assert state["phase"] == "released"
    assert state["release_cause"] == "final"  # the settle's own cause is not read
    assert state["ready_calls"] == 1
    assert state["progress_since_ready"] is False
    assert state["owned_draft"] is False and state["run_owned"] is True


def test_a_ready_without_a_request_purpose_takes_the_settle_cause():
    events = created_run() + final_ready(purpose=None, cause="pushed")
    assert mg.fold_draft_guard(events)["release_cause"] == "pushed"


def test_a_ready_settle_that_changed_nothing_is_not_a_ready_call():
    events = created_run() + final_ready(changed=False)
    assert mg.fold_draft_guard(events)["ready_calls"] == 0


def test_a_failed_ready_that_landed_is_one_call_after_its_retry():
    events = created_run() + [
        req("ready", cycle="run", purpose="final"),
        settled("ready", "failed", cycle="run"),
        req("ready", cycle="run", attempt=2, purpose="final"),
        settled("ready", "confirmed", cycle="run", attempt=2, changed=False),
    ]
    state = mg.fold_draft_guard(events)
    assert (state["ready_calls"], state["failed_mutations"]) == (1, 0)
    assert state["release_cause"] == "final"


def test_expected_head_follows_every_completed_push_and_ignores_a_blank_target():
    events = created_run() + [
        push_completed("fix-1", target_sha=HEAD2),
        push_completed("sync-1", kind="sync", target_sha=HEAD3),
    ]
    assert mg.fold_draft_guard(events)["expected_head"] == HEAD3
    no_target = created_run() + [
        push_completed("fix-1"),
        push_completed("fix-2", target_sha=""),
        push_completed("fix-3", target_sha=None),
    ]
    assert mg.fold_draft_guard(no_target)["expected_head"] == HEAD1


def test_an_upgraded_guard_without_an_expected_head_stays_unknown():
    events = [
        req("draft", baseline=2, original=False),
        settled("draft", "confirmed", changed=True),
        push_completed("fix-1"),
    ]
    assert mg.fold_draft_guard(events)["expected_head"] is None


def test_progress_since_ready_ignores_sync_pushes_and_defaults_kind_to_fix():
    ready = created_run() + final_ready()
    assert mg.fold_draft_guard(ready)["progress_since_ready"] is False
    after_sync = ready + [push_completed("sync-1", kind="sync", target_sha=HEAD2)]
    assert mg.fold_draft_guard(after_sync)["progress_since_ready"] is False
    after_fix = ready + [push_completed("fix-1", target_sha=HEAD2)]
    assert mg.fold_draft_guard(after_fix)["progress_since_ready"] is True
    after_ci = ready + [push_completed("ci-1", kind="ci", target_sha=HEAD2)]
    assert mg.fold_draft_guard(after_ci)["progress_since_ready"] is True
    second = after_fix + final_ready(attempt=2)
    state = mg.fold_draft_guard(second)
    assert (state["ready_calls"], state["progress_since_ready"]) == (2, False)


def test_run_owned_is_set_by_a_confirmed_draft_and_cleared_by_a_skip():
    owned = mg.fold_draft_guard(created_run())
    assert owned["run_owned"] is True
    overridden = mg.fold_draft_guard(
        created_run()
        + [settled("ready", "skipped", cause="user_override", with_key=False)]
    )
    assert (overridden["run_owned"], overridden["phase"]) == (False, "disabled")
    # A not_applied skip of a later request leaves the earlier ownership alone.
    later = mg.fold_draft_guard(
        created_run()
        + [req("ready", cycle="run", purpose="final")]
        + [settled("ready", "skipped", cause="not_applied", cycle="run")]
    )
    assert later["run_owned"] is True and later["phase"] == "held"


def test_a_failed_redraft_after_a_final_ready_sets_redraft_pending_until_it_lands():
    ready = created_run() + final_ready()
    failed = ready + [
        req("draft", cycle="run", attempt=2, purpose=mg.PURPOSE_POST_READY),
        settled("draft", "failed", cycle="run", attempt=2),
    ]
    state = mg.fold_draft_guard(failed)
    assert state["redraft_pending"] is True and state["phase"] == "release_pending"
    assert mg.guard_status(state, "draft", 3) == "unavailable"
    landed = failed + [
        req("draft", cycle="run", attempt=3, purpose=mg.PURPOSE_POST_READY),
        settled("draft", "confirmed", cycle="run", attempt=3, changed=True),
    ]
    state = mg.fold_draft_guard(landed)
    assert (state["redraft_pending"], state["phase"]) == (False, "held")
    assert state["release_cause"] == "final"  # kept: only a later ready replaces it


def test_a_failed_draft_before_any_final_ready_does_not_set_redraft_pending():
    events = created_run() + [
        req("draft", cycle="run", attempt=2),
        settled("draft", "failed", cycle="run", attempt=2),
    ]
    assert mg.fold_draft_guard(events)["redraft_pending"] is False


# --- guard_status ---------------------------------------------------------------


def _guard(phase, owned=False, cause=None):
    return {"phase": phase, "owned_draft": owned, "disabled_cause": cause}


STATUS_CASES = [
    (None, "off", 3, "off"),
    (None, "draft", 2, "off"),
    (None, "draft", 3, "unavailable"),
    (None, "draft", 4, "unavailable"),
    (None, "off", 4, "off"),
    (_guard("held", True), "draft", 3, "held"),
    (_guard("held", True), "off", 3, "held"),
    (_guard("engage_pending", True), "draft", 3, "held"),
    (_guard("engage_pending", False), "draft", 3, "unavailable"),
    (_guard("release_pending", True), "draft", 3, "held"),
    (_guard("release_pending", False), "draft", 3, "unavailable"),
    (_guard("disabled", False, "user_override"), "draft", 3, "user_override"),
    (_guard("disabled", False, "already_draft"), "draft", 3, "off"),
    (_guard("disabled", False, None), "draft", 3, "unavailable"),
    (_guard("released", False), "draft", 3, "released"),
]


@pytest.mark.parametrize(("guard", "mode", "ordinal", "expected"), STATUS_CASES)
def test_guard_status_mapping(guard, mode, ordinal, expected):
    assert mg.guard_status(guard, mode, ordinal) == expected


def test_failed_engage_reports_unavailable():
    state = mg.fold_draft_guard(
        [req("draft", baseline=1, original=False), settled("draft", "failed")]
    )
    assert mg.guard_status(state, "draft", 3) == "unavailable"
    # A run that never engaged has no record at all and reports the same.
    assert mg.guard_status(mg.fold_draft_guard([]), "draft", 3) == "unavailable"


# --- pending_requests and held_cycle_published ----------------------------------


def test_pending_requests_pairs_by_idempotency_key():
    events = [
        req("draft", baseline=1, original=False),
        settled("draft", "failed"),
        req("draft", attempt=2),
        req("ready", cycle="fix-2"),
    ]
    pending = mg.pending_requests(events)
    assert [event["idempotency_key"] for event in pending] == [
        "guard:r1:fix-1:draft:a2",
        "guard:r1:fix-2:ready:a1",
    ]
    assert mg.pending_requests(ENGAGED) == []
    assert mg.pending_requests([]) == []


def test_pending_requests_tell_retries_apart_by_the_attempt_suffix():
    """Settling the a2 retry leaves the unsettled a1 request pending."""
    events = [
        req("draft", baseline=1, original=False),
        req("draft", attempt=2),
        settled("draft", "failed", attempt=2),
    ]
    assert [e["idempotency_key"] for e in mg.pending_requests(events)] == [
        "guard:r1:fix-1:draft:a1"
    ]


def test_held_cycle_published_normal_recovered_and_other_cycle():
    guard = mg.fold_draft_guard(ENGAGED)
    assert mg.held_cycle_published(ENGAGED + [push_completed("fix-1")], guard) is True
    assert (
        mg.held_cycle_published(
            ENGAGED + [push_completed("fix-1", recovered=True)], guard
        )
        is True
    )
    assert mg.held_cycle_published(ENGAGED + [push_completed("fix-2")], guard) is False
    assert mg.held_cycle_published(ENGAGED, guard) is False
    assert mg.held_cycle_published(ENGAGED + [push_completed("fix-1")], None) is False


# --- constants that must equal other modules ------------------------------------


def test_branch_constants_equal_recovery_constants():
    assert mg.BRANCH_LANDED == recovery.BRANCH_A_LANDED
    assert mg.BRANCH_NOT_LANDED == recovery.BRANCH_B_NOT_LANDED
    assert mg.BRANCH_AMBIGUOUS == recovery.BRANCH_C_AMBIGUOUS


def test_event_names_equal_event_type_values():
    assert mg.REQUESTED == EventType.DRAFT_GUARD_REQUESTED.value
    assert mg.SETTLED == EventType.DRAFT_GUARD_SETTLED.value


# --- purity ---------------------------------------------------------------------


def test_module_has_no_version_control_or_hosting_command_word():
    token = re.compile(r"\bgh\b|\bgit\b")
    offenders = [
        f"{number}: {line.strip()}"
        for number, line in enumerate(
            MODULE.read_text(encoding="utf-8").splitlines(), 1
        )
        if token.search(line)
    ]
    assert not offenders, offenders


def test_module_imports_only_the_allowed_modules():
    imports = re.findall(
        r"^(?:from|import)\s+(\S+)", MODULE.read_text(encoding="utf-8"), re.M
    )
    assert set(imports) <= {"__future__", "re", "dataclasses", "enum", ".conflicts"}, (
        imports
    )


# =============================================================================
# classify_toggles, engage_decision, checkpoint, final release, resume_decision
# =============================================================================

H = "a" * 40  # head sha
T = "b" * 40  # another sha


def rd(**overrides):
    fields = {
        "ok": True,
        "state": "OPEN",
        "is_draft": True,
        "head_sha": H,
        "auto_merge_armed": False,
        "transitions": 3,
        "complete": True,
    }
    fields.update(overrides)
    return mg.GuardRead(**fields)


def guard(phase="held", **overrides):
    fields = {
        "phase": phase,
        "phase_before_request": None,
        "cycle_id": "fix-1",
        "original_is_draft": False,
        "baseline": 2,
        "run_toggles": 1,
        "unsettled": 0,
        "failed_mutations": 0,
        "owned_draft": True,
        "disabled_cause": None,
    }
    fields.update(overrides)
    return fields


A = mg.GuardAction


def check(decision, action, reason, cause=None, notes=()):
    assert decision.action == action, decision
    assert decision.reason == reason, decision
    assert decision.cause == cause, decision
    assert decision.notes == notes, decision


# --- classify_toggles -----------------------------------------------------------

CLASSIFY_CASES = {
    "incomplete_timeline": (guard(), rd(complete=False), "unreadable"),
    "transitions_missing": (guard(), rd(transitions=None), "unreadable"),
    "read_failed": (guard(), rd(ok=False), "unreadable"),
    "draft_flag_missing": (guard(), rd(is_draft=None), "unreadable"),
    "no_guard": (None, rd(), "unreadable"),
    "baseline_missing": (guard(baseline=None), rd(), "unreadable"),
    "observed_below_run_toggles": (guard(), rd(transitions=2), "unreadable"),
    "one_extra_transition": (guard(), rd(transitions=4), "foreign"),
    "held_but_pr_is_ready": (guard(), rd(is_draft=False), "foreign"),
    "released_but_pr_is_draft": (
        guard("released", run_toggles=2),
        rd(transitions=4, is_draft=True),
        "foreign",
    ),
    "held_matches": (guard(), rd(), "ok"),
    "released_matches": (
        guard("released", run_toggles=2),
        rd(transitions=4, is_draft=False),
        "ok",
    ),
    "equals_run_toggles_plus_failed": (
        guard(failed_mutations=1),
        rd(transitions=4),
        "ok",
    ),
    "failed_call_did_not_land": (guard(failed_mutations=1), rd(transitions=3), "ok"),
    "two_over_with_one_failed": (
        guard(failed_mutations=1),
        rd(transitions=5),
        "foreign",
    ),
    "pending_engage_accepts_draft": (
        guard("engage_pending", run_toggles=0, unsettled=1, owned_draft=False),
        rd(transitions=3, is_draft=True),
        "ok",
    ),
    "pending_engage_accepts_ready": (
        guard("engage_pending", run_toggles=0, unsettled=1, owned_draft=False),
        rd(transitions=2, is_draft=False),
        "ok",
    ),
    "pending_release_accepts_draft": (
        guard("release_pending", unsettled=1),
        rd(transitions=3, is_draft=True),
        "ok",
    ),
    "pending_release_accepts_ready": (
        guard("release_pending", unsettled=1),
        rd(transitions=4, is_draft=False),
        "ok",
    ),
    "failed_on_client_but_landed": (
        guard("release_pending", run_toggles=0, failed_mutations=1, owned_draft=False),
        rd(transitions=3, is_draft=True),
        "ok",
    ),
    "ready_then_user_redrafts": (
        guard("released", run_toggles=2),
        rd(transitions=5, is_draft=True),
        "foreign",
    ),
}


@pytest.mark.parametrize("name", sorted(CLASSIFY_CASES))
def test_classify_toggles(name):
    state, read, expected = CLASSIFY_CASES[name]
    assert mg.classify_toggles(state, read) == expected


# --- engage_decision ------------------------------------------------------------


def engage(**overrides):
    kwargs = {
        "mode": "draft",
        "ordinal": 3,
        "cycle_id": "fix-1",
        "guard": None,
        "read": rd(is_draft=False, transitions=2),
    }
    kwargs.update(overrides)
    return mg.engage_decision(**kwargs)


@pytest.mark.parametrize(
    ("overrides", "reason"),
    [
        ({"mode": "off"}, "mode_off"),
        ({"mode": mg.GuardMode.OFF}, "mode_off"),
        ({"ordinal": 2}, "ordinal"),
        ({"ordinal": 0}, "ordinal"),
        ({"cycle_id": "sync-1"}, "conflict_cycle"),
        ({"cycle_id": "conflict-1"}, "conflict_cycle"),
    ],
)
def test_engage_row_1_inert(overrides, reason):
    check(engage(**overrides), A.NOOP, reason)


def test_engage_row_2_disabled():
    check(
        engage(guard=guard("disabled", disabled_cause="user_override")),
        A.NOOP,
        "disabled",
    )


def test_engage_row_3_read_failed():
    check(engage(read=rd(ok=False, state=None)), A.HALT_UNAVAILABLE, "read_failed")


@pytest.mark.parametrize("state", ["MERGED", "CLOSED"])
def test_engage_row_4_pr_not_open(state):
    check(engage(read=rd(state=state)), A.HALT_PR_NOT_OPEN, "pr_not_open")


def test_engage_row_5_retry_release_when_owned():
    check(engage(guard=guard("release_pending")), A.RETRY_RELEASE, "release_pending")


def test_engage_row_6_hold_when_ownership_unproven():
    check(
        engage(guard=guard("release_pending", owned_draft=False)),
        A.HOLD,
        "ownership_unproven",
    )


def test_engage_row_6_hold_when_a_failed_redraft_is_pending():
    state = guard(
        "release_pending",
        owned_draft=False,
        run_owned=True,
        redraft_pending=True,
        release_cause="final",
    )
    check(engage(guard=state), A.HOLD, "redraft_pending")
    # Without the redraft flag, or without run ownership, the old reason stands.
    no_flag = guard("release_pending", owned_draft=False, run_owned=True)
    check(engage(guard=no_flag), A.HOLD, "ownership_unproven")
    not_run_owned = guard("release_pending", owned_draft=False, redraft_pending=True)
    check(engage(guard=not_run_owned), A.HOLD, "ownership_unproven")
    # An owned draft with a pending release still retries (row 5 wins).
    owned = guard("release_pending", run_owned=True, redraft_pending=True)
    check(engage(guard=owned), A.RETRY_RELEASE, "release_pending")


def test_engage_row_6a_a_finalized_guard_is_never_engaged_again():
    state = guard("released", release_cause="final", owned_draft=False)
    for caller in ("run", "fix-1", "ci-1"):
        check(engage(guard=state, cycle_id=caller), A.NOOP, "finalized")
    # A release by an older per-cycle rule still engages the next cycle.
    old = guard("released", release_cause="pushed", run_toggles=2, owned_draft=False)
    check(
        engage(guard=old, cycle_id="fix-2", read=rd(transitions=4, is_draft=False)),
        A.ENGAGE,
        "engage",
    )


def test_engage_row_7_already_held():
    check(engage(guard=guard("held")), A.NOOP, "already_held")


@pytest.mark.parametrize("caller", ["run", "fix-1", "ci-1"])
def test_engage_row_7_a_guard_held_under_run_never_rebinds(caller):
    check(
        engage(guard=guard("held", cycle_id=mg.RUN_CYCLE), cycle_id=caller),
        A.NOOP,
        "already_held",
    )


@pytest.mark.parametrize("held", ["fix-1", "ci-2"])
def test_engage_row_7_a_guard_held_under_another_id_still_rebinds(held):
    check(
        engage(guard=guard("held", cycle_id=held), cycle_id="run"),
        A.REBIND,
        "cycle_rebound",
    )


@pytest.mark.parametrize(
    "read", [rd(complete=False, is_draft=False), rd(transitions=None, is_draft=False)]
)
def test_engage_row_8_timeline_unreadable(read):
    check(engage(read=read), A.HALT_UNAVAILABLE, "timeline_unreadable")


def test_engage_row_9_foreign_toggle_skips_engage():
    state = guard("released", run_toggles=2)
    check(
        engage(guard=state, read=rd(transitions=5, is_draft=False)),
        A.SKIP_USER_OVERRIDE,
        "user_override",
        cause="user_override",
    )


def test_engage_row_10_already_draft_without_guard():
    check(
        engage(read=rd(is_draft=True)),
        A.SKIP_ALREADY_DRAFT,
        "already_draft",
        cause="already_draft",
    )


def test_engage_row_11_engage_and_auto_merge_note():
    check(engage(), A.ENGAGE, "engage")
    check(
        engage(read=rd(is_draft=False, auto_merge_armed=True)),
        A.ENGAGE,
        "engage",
        notes=("auto_merge_armed",),
    )


def test_engage_second_cycle_after_a_release_engages_again():
    state = guard("released", run_toggles=2)
    check(
        engage(guard=state, cycle_id="fix-2", read=rd(transitions=4, is_draft=False)),
        A.ENGAGE,
        "engage",
    )


# --- the old per-cycle release is gone ---------------------------------------------


def test_the_per_cycle_release_is_removed_from_the_module_and_the_package():
    import superclaude.pr_submit as package

    old = "release" + "_decision"  # split so a search for the name finds live uses only
    assert not hasattr(mg, old)
    assert old not in mg.__all__
    assert not hasattr(package, old)
    assert old not in package.__all__


@pytest.mark.parametrize("requested", [3, 2, 1])
def test_frozen_head_ordinal_leaves_the_guard_inert(requested):
    """Issue 1276: `--frozen-head` clamps the requested level to 1, so the draft guard
    makes no engage, checkpoint or final decision: no draft toggle on a frozen PR."""
    effective = parse_args(["--monitor", str(requested), "--frozen-head"]).monitor
    assert effective == 1
    check(engage(ordinal=effective), A.NOOP, "ordinal")
    check(checkpoint(ordinal=effective), A.NOOP, "ordinal")
    check(final(ordinal=effective), A.NOOP, "ordinal")
    # control: the same request without the flag keeps its level, and at level 3 the
    # guard acts, so the inert result above comes from the clamp.
    unfrozen = parse_args(["--monitor", str(requested)]).monitor
    assert unfrozen == requested
    if requested == 3:
        assert engage(ordinal=unfrozen).action != A.NOOP
        assert final(ordinal=unfrozen).action != A.NOOP


def test_disabled_guard_never_engages_or_releases():
    state = guard("disabled", disabled_cause="already_draft")
    assert engage(guard=state).action == A.NOOP
    checkpoint = mg.checkpoint_decision(mode="draft", ordinal=3, guard=state, read=rd())
    check(checkpoint, A.NOOP, "not_held")
    final_decision = mg.final_release_decision(
        mode="draft",
        ordinal=3,
        guard=state,
        read=rd(),
        evidence=mg.FinalEvidence(),
    )
    check(final_decision, A.NOOP, "off")


# --- final_release_decision -----------------------------------------------------

REQUIRED_FACTS = (
    "reviews_unanswered",
    "rereview_pending",
    "threads_blocking",
    "threads_unanswered",
    "pushes_unconfirmed",
    "security_review",
)


def run_guard(phase="held", **overrides):
    """A guard held under the reserved run cycle, as a created PR folds."""
    fields = {
        "cycle_id": mg.RUN_CYCLE,
        "run_owned": True,
        "redraft_pending": False,
        "release_cause": None,
        "ready_calls": 0,
        "progress_since_ready": False,
        "expected_head": H,
    }
    fields.update(overrides)
    return guard(phase, **fields)


def clean_evidence(**overrides):
    fields = {
        "reviews_unanswered": 0,
        "rereview_pending": False,
        "threads_blocking": 0,
        "threads_unanswered": 0,
        "pushes_unconfirmed": 0,
        "security_review": "absent",
        "ci_green_sha": H,
        "ci_vacuous": False,
        "final_head_reviewed": True,
        "unverified_medium_plus_count": 0,
    }
    fields.update(overrides)
    return mg.FinalEvidence(**fields)


def final(**overrides):
    kwargs = {
        "mode": "draft",
        "ordinal": 3,
        "guard": run_guard(),
        "read": rd(),
        "evidence": clean_evidence(),
    }
    kwargs.update(overrides)
    return mg.final_release_decision(**kwargs)


def test_final_evidence_defaults_to_unknown_and_is_frozen():
    evidence = mg.FinalEvidence()
    assert [getattr(evidence, name) for name in REQUIRED_FACTS] == [None] * 6
    assert (evidence.ci_green_sha, evidence.ci_vacuous) == (None, None)
    assert (evidence.final_head_reviewed, evidence.unverified_medium_plus_count) == (
        None,
        None,
    )
    with pytest.raises(AttributeError):
        evidence.reviews_unanswered = 1


# One test per condition line of the table in the design (20 lines, 16 rows).
FINAL_ROW_CASES = {
    "row_1_mode_off": ({"mode": "off"}, A.NOOP, "mode_off", None),
    "row_1_ordinal": ({"ordinal": 2}, A.NOOP, "ordinal", None),
    "row_2_released": (
        {"guard": run_guard("released", owned_draft=False)},
        A.NOOP,
        "finalized",
        None,
    ),
    "row_2_disabled": (
        {"guard": run_guard("disabled", owned_draft=False)},
        A.NOOP,
        "off",
        None,
    ),
    "row_2_engage_pending": (
        {"guard": run_guard("engage_pending", unsettled=1)},
        A.HOLD,
        "guard_unsettled",
        None,
    ),
    "row_2_unsettled_request": (
        {"guard": run_guard("held", unsettled=1)},
        A.HOLD,
        "guard_unsettled",
        None,
    ),
    "row_2_no_guard": ({"guard": None}, A.NOOP, "not_held", None),
    "row_3_ownership_unproven": (
        {"guard": run_guard(owned_draft=False)},
        A.HOLD,
        "ownership_unproven",
        None,
    ),
    "row_4_read_failed": (
        {"read": rd(ok=False, state=None)},
        A.HOLD,
        "read_failed",
        None,
    ),
    "row_5_pr_not_open": (
        {"read": rd(state="MERGED")},
        A.HALT_PR_NOT_OPEN,
        "pr_not_open",
        None,
    ),
    "row_6_timeline_unreadable": (
        {"read": rd(complete=False)},
        A.HOLD,
        "timeline_unreadable",
        None,
    ),
    "row_7_foreign_toggle": (
        {"read": rd(transitions=4)},
        A.SKIP_USER_OVERRIDE,
        "user_override",
        "user_override",
    ),
    "row_8_auto_merge_armed": (
        {"read": rd(auto_merge_armed=True)},
        A.HOLD,
        "auto_merge_armed",
        None,
    ),
    "row_9_expected_head_unknown": (
        {"guard": run_guard(expected_head=None)},
        A.HOLD,
        "expected_head_unknown",
        None,
    ),
    "row_10_push_unconfirmed": (
        {"evidence": clean_evidence(pushes_unconfirmed=1)},
        A.HOLD,
        "push_unconfirmed",
        None,
    ),
    "row_10_redraft_without_progress": (
        {"guard": run_guard(ready_calls=1, progress_since_ready=False)},
        A.HOLD,
        "redraft_without_progress",
        None,
    ),
    "row_13_threads_blocking": (
        {"evidence": clean_evidence(threads_blocking=2)},
        A.HOLD,
        "threads_blocking",
        None,
    ),
    "row_14_threads_unanswered": (
        {"evidence": clean_evidence(threads_unanswered=1)},
        A.HOLD,
        "threads_unanswered",
        None,
    ),
    "row_15_head_moved": ({"read": rd(head_sha=T)}, A.HOLD, "head_mismatch", None),
    "row_15_ci_proof_other_head": (
        {"evidence": clean_evidence(ci_green_sha=T)},
        A.HOLD,
        "head_mismatch",
        None,
    ),
    "row_16_release": ({}, A.RELEASE, "final", "final"),
}


@pytest.mark.parametrize("name", sorted(FINAL_ROW_CASES))
def test_final_release_rows(name):
    overrides, action, reason, cause = FINAL_ROW_CASES[name]
    check(final(**overrides), action, reason, cause=cause)


def test_final_release_row_9_every_unknown_required_fact_holds_with_its_reason():
    for name in REQUIRED_FACTS:
        decision = final(evidence=clean_evidence(**{name: None}))
        check(decision, A.HOLD, f"{name}_unknown")
    check(
        final(evidence=clean_evidence(ci_green_sha=None, ci_vacuous=None)),
        A.HOLD,
        "ci_green_sha_unknown",
    )
    check(
        final(evidence=clean_evidence(ci_green_sha=None, ci_vacuous=False)),
        A.HOLD,
        "ci_green_sha_unknown",
    )


def test_final_release_row_9_reports_the_first_unknown_in_the_documented_order():
    everything_unknown = mg.FinalEvidence()
    for position, name in enumerate(REQUIRED_FACTS):
        known = {n: getattr(clean_evidence(), n) for n in REQUIRED_FACTS[:position]}
        evidence = mg.FinalEvidence(**known)
        check(final(evidence=evidence), A.HOLD, f"{name}_unknown")
    check(final(evidence=everything_unknown), A.HOLD, "reviews_unanswered_unknown")
    # expected_head comes after the six facts and before CI.
    both = final(
        guard=run_guard(expected_head=None),
        evidence=clean_evidence(ci_green_sha=None),
    )
    check(both, A.HOLD, "expected_head_unknown")


@pytest.mark.parametrize(
    ("overrides", "reason"),
    [
        ({"threads_blocking": 1}, "threads_blocking"),
        ({"threads_unanswered": 4}, "threads_unanswered"),
        ({"pushes_unconfirmed": 2}, "push_unconfirmed"),
    ],
)
def test_final_release_each_failing_value_holds(overrides, reason):
    decision = final(evidence=clean_evidence(**overrides))
    assert (decision.action, decision.reason, decision.cause) == (A.HOLD, reason, None)


def test_final_release_at_the_round_cap_with_a_reviewer_that_never_answered_releases():
    capped = run_guard(round_counter=6, max_rounds=6)  # extra keys are never read
    evidence = clean_evidence(reviews_unanswered=1, rereview_pending=True)
    decision = final(guard=capped, evidence=evidence)
    assert (decision.action, decision.reason) == (A.RELEASE, "final")
    assert decision.notes == ("review_unanswered", "rereview_pending")


def test_final_release_without_a_security_review_of_the_head_releases_and_names_it():
    for value in ("pending", "unobservable"):
        decision = final(evidence=clean_evidence(security_review=value))
        assert (decision.action, decision.reason) == (A.RELEASE, "final")
        assert decision.notes == (f"security_review_{value}",)
    assert final(evidence=clean_evidence(security_review="answered")).notes == ()


def test_final_release_a_finding_outside_the_changed_lines_with_its_reply_releases():
    # Step 1 of the Final release replies to and resolves such a thread, so the run
    # counts no blocking and no unanswered thread for it.
    evidence = clean_evidence(threads_blocking=0, threads_unanswered=0)
    check(final(evidence=evidence), A.RELEASE, "final", cause="final")


def test_final_release_an_unfixed_finding_on_the_changed_lines_holds_also_at_the_cap():
    capped = run_guard(round_counter=6, max_rounds=6)
    evidence = clean_evidence(threads_blocking=1)
    check(final(guard=capped, evidence=evidence), A.HOLD, "threads_blocking")


@pytest.mark.parametrize(
    "value",
    ["", "ANSWERED", "Absent", " answered", "done", "x", 0, 1, True, False]
    + [[], ["answered"], {}, b"answered"],
)
def test_final_release_an_unrecognized_security_review_holds_as_unknown(value):
    # Only the four documented values may reach row 16. Unhashable values must hold
    # too, not raise (a frozenset membership test would raise TypeError for [] and {}).
    decision = final(evidence=clean_evidence(security_review=value))
    check(decision, A.HOLD, "security_review_unknown")
    assert decision.notes == ()


def test_final_release_an_unrecognized_security_review_keeps_the_documented_order():
    unknown = "x"
    # security_review comes after the other five facts and before expected_head and CI.
    check(
        final(
            guard=run_guard(expected_head=None),
            evidence=clean_evidence(security_review=unknown),
        ),
        A.HOLD,
        "security_review_unknown",
    )
    check(
        final(evidence=clean_evidence(security_review=unknown, ci_green_sha=None)),
        A.HOLD,
        "security_review_unknown",
    )
    check(
        final(evidence=clean_evidence(security_review=unknown, reviews_unanswered=1)),
        A.HOLD,
        "security_review_unknown",
    )
    check(
        final(
            evidence=clean_evidence(security_review=unknown, pushes_unconfirmed=None)
        ),
        A.HOLD,
        "pushes_unconfirmed_unknown",
    )


@pytest.mark.parametrize(
    ("evidence", "expected_action", "reason"),
    [
        (clean_evidence(ci_green_sha=""), A.HOLD, "head_mismatch"),
        (clean_evidence(ci_green_sha=T), A.HOLD, "head_mismatch"),
        (clean_evidence(ci_green_sha=None, ci_vacuous=True), A.RELEASE, "final"),
        (clean_evidence(ci_green_sha=T, ci_vacuous=True), A.RELEASE, "final"),
        (clean_evidence(ci_green_sha=H, ci_vacuous=None), A.RELEASE, "final"),
        (clean_evidence(ci_green_sha=H, ci_vacuous=False), A.RELEASE, "final"),
    ],
)
def test_final_release_ci_proof_corners(evidence, expected_action, reason):
    decision = final(evidence=evidence)
    assert (decision.action, decision.reason) == (expected_action, reason)


def test_final_release_ignores_the_two_disclosure_fields():
    for fields in (
        {"final_head_reviewed": None},
        {"unverified_medium_plus_count": None},
        {"final_head_reviewed": False, "unverified_medium_plus_count": 5},
    ):
        check(
            final(evidence=clean_evidence(**fields)),
            A.RELEASE,
            "final",
            cause="final",
        )


def test_final_release_second_release_needs_progress_since_the_last_ready():
    stuck = run_guard("held", ready_calls=1, progress_since_ready=False)
    check(final(guard=stuck), A.HOLD, "redraft_without_progress")
    moved = run_guard("held", ready_calls=1, progress_since_ready=True)
    check(final(guard=moved), A.RELEASE, "final", cause="final")


def test_final_release_retries_from_release_pending_when_owned():
    state = run_guard("release_pending")
    check(final(guard=state), A.RELEASE, "final", cause="final")


# --- checkpoint_decision --------------------------------------------------------


def checkpoint(**overrides):
    kwargs = {"mode": "draft", "ordinal": 3, "guard": run_guard(), "read": rd()}
    kwargs.update(overrides)
    return mg.checkpoint_decision(**kwargs)


CHECKPOINT_CASES = {
    "row_1_mode_off": ({"mode": "off"}, A.NOOP, "mode_off", None),
    "row_1_ordinal": ({"ordinal": 1}, A.NOOP, "ordinal", None),
    "row_2_no_guard": ({"guard": None}, A.NOOP, "not_held", None),
    "row_2_released": ({"guard": run_guard("released")}, A.NOOP, "not_held", None),
    "row_2_disabled": ({"guard": run_guard("disabled")}, A.NOOP, "not_held", None),
    "row_2_engage_pending": (
        {"guard": run_guard("engage_pending", unsettled=1)},
        A.HOLD,
        "guard_unsettled",
        None,
    ),
    "row_2_unsettled": (
        {"guard": run_guard("held", unsettled=2)},
        A.HOLD,
        "guard_unsettled",
        None,
    ),
    "row_3_read_failed": (
        {"read": rd(ok=False, state=None)},
        A.HOLD,
        "read_failed",
        None,
    ),
    "row_4_not_open": (
        {"read": rd(state="CLOSED")},
        A.HALT_PR_NOT_OPEN,
        "pr_not_open",
        None,
    ),
    "row_5_timeline_unreadable": (
        {"read": rd(transitions=None)},
        A.HOLD,
        "timeline_unreadable",
        None,
    ),
    "row_6_foreign": (
        {"read": rd(transitions=5)},
        A.SKIP_USER_OVERRIDE,
        "user_override",
        "user_override",
    ),
    "row_7_held_ok": ({}, A.NOOP, "held_ok", None),
}


@pytest.mark.parametrize("name", sorted(CHECKPOINT_CASES))
def test_checkpoint_rows(name):
    overrides, action, reason, cause = CHECKPOINT_CASES[name]
    check(checkpoint(**overrides), action, reason, cause=cause)


def test_checkpoint_never_releases_for_any_guard_or_read():
    phases = ("engage_pending", "held", "release_pending", "released", "disabled")
    reads = (
        rd(),
        rd(ok=False),
        rd(state="MERGED"),
        rd(transitions=9),
        rd(is_draft=False),
    )
    for phase in phases:
        for read in reads:
            for state in (run_guard(phase), None):
                decision = checkpoint(guard=state, read=read)
                assert decision.action is not A.RELEASE
                assert decision.action in {
                    A.NOOP,
                    A.HOLD,
                    A.SKIP_USER_OVERRIDE,
                    A.HALT_PR_NOT_OPEN,
                }


def test_checkpoint_never_answers_noop_for_an_unsettled_guard():
    for phase in ("engage_pending", "held", "release_pending"):
        decision = checkpoint(guard=run_guard(phase, unsettled=1))
        check(decision, A.HOLD, "guard_unsettled")


# --- post_ready_outcome and post_ready_decision ---------------------------------

OUTCOME_FACTS = ("auto_merge_armed", "head_moved", "findings", "rounds_left", "pending")


def outcome(**overrides):
    facts = {
        "auto_merge_armed": False,
        "head_moved": False,
        "findings": 0,
        "rounds_left": True,
        "pending": False,
    }
    facts.update(overrides)
    return mg.post_ready_outcome(**facts)


def test_post_ready_outcome_clean_and_each_single_fact():
    assert outcome() == "clean"
    assert outcome(auto_merge_armed=True) == "auto_merge_armed"
    assert outcome(head_moved=True) == "head_moved"
    assert outcome(findings=2) == "findings_fixable"
    assert outcome(findings=2, rounds_left=False) == "findings_capped"
    assert outcome(pending=True) == "pending"


@pytest.mark.parametrize("name", OUTCOME_FACTS)
def test_post_ready_outcome_any_unknown_input_is_pending(name):
    assert outcome(**{name: None}) == "pending"
    if name != "auto_merge_armed":
        # An unknown input outranks even a known top-priority fact.
        assert outcome(**{name: None, "auto_merge_armed": True}) == "pending"


# The five priorities in order; a higher one wins over every lower one that is also true.
PRIORITY_FACTS = [
    ({"auto_merge_armed": True}, "auto_merge_armed"),
    ({"head_moved": True}, "head_moved"),
    ({"findings": 3}, "findings_fixable"),
    ({"pending": True}, "pending"),
]


@pytest.mark.parametrize("rounds_left", [True, False])
@pytest.mark.parametrize("high", range(len(PRIORITY_FACTS) - 1))
def test_post_ready_outcome_precedence_holds_for_each_adjacent_pair(high, rounds_left):
    """Swapping two adjacent priorities in the function makes one of these fail."""
    for low in range(high + 1, len(PRIORITY_FACTS)):
        facts = {"rounds_left": rounds_left}
        facts.update(PRIORITY_FACTS[high][0])
        facts.update(PRIORITY_FACTS[low][0])
        expected = PRIORITY_FACTS[high][1]
        if expected == "findings_fixable" and not rounds_left:
            expected = "findings_capped"
        assert outcome(**facts) == expected, (high, low, rounds_left)


def test_post_ready_outcome_everything_true_is_the_top_priority_and_clean_is_last():
    everything = {
        "auto_merge_armed": True,
        "head_moved": True,
        "findings": 4,
        "pending": True,
    }
    assert outcome(**everything) == "auto_merge_armed"
    del everything["auto_merge_armed"]
    assert outcome(**everything) == "head_moved"
    del everything["head_moved"]
    assert outcome(**everything) == "findings_fixable"
    assert outcome(rounds_left=False, **everything) == "findings_capped"
    del everything["findings"]
    assert outcome(**everything) == "pending"
    del everything["pending"]
    assert outcome(**everything) == "clean"


def test_post_ready_outcomes_are_members_of_the_closed_list():
    reachable = {
        outcome(),
        outcome(auto_merge_armed=True),
        outcome(head_moved=True),
        outcome(findings=1),
        outcome(findings=1, rounds_left=False),
        outcome(pending=True),
        outcome(findings=None),
    }
    assert reachable == set(mg.POST_READY_OUTCOMES)


def window_guard(**overrides):
    fields = {"release_cause": "final", "owned_draft": False, "run_toggles": 2}
    fields.update(overrides)
    return run_guard("released", **fields)


def redraft_window_guard(**overrides):
    """A re-draft call that landed but whose settle failed (so it is still pending)."""
    fields = {"redraft_pending": True, "failed_mutations": 1}
    fields.update(overrides)
    state = window_guard(**fields)
    state["phase"] = "release_pending"
    return state


def window(**overrides):
    kwargs = {
        "guard": window_guard(),
        "read": rd(is_draft=False, transitions=4),
        "outcome": "findings_fixable",
    }
    kwargs.update(overrides)
    return mg.post_ready_decision(**kwargs)


POST_READY_CASES = {
    "row_1_clean": ({"outcome": "clean"}, A.NOOP, "clean", None),
    "row_2_not_final": (
        {"guard": window_guard(release_cause="pushed")},
        A.NOOP,
        "not_final",
        None,
    ),
    "row_2_no_guard": ({"guard": None}, A.NOOP, "not_final", None),
    "row_3_not_owned": (
        {"guard": window_guard(run_owned=False)},
        A.NOOP,
        "not_owned",
        None,
    ),
    "row_4_read_failed": (
        {"read": rd(ok=False, state=None)},
        A.HOLD,
        "read_failed",
        None,
    ),
    "row_5_not_open": (
        {"read": rd(state="MERGED", is_draft=False, transitions=4)},
        A.HALT_PR_NOT_OPEN,
        "pr_not_open",
        None,
    ),
    "row_6_timeline_unreadable": (
        {"read": rd(is_draft=False, transitions=None)},
        A.HOLD,
        "timeline_unreadable",
        None,
    ),
    "row_7_foreign": (
        {"read": rd(is_draft=False, transitions=6)},
        A.SKIP_USER_OVERRIDE,
        "user_override",
        "user_override",
    ),
    "row_9_redraft_failed": (
        {"guard": window_guard(failed_mutations=2)},
        A.HOLD,
        "redraft_failed",
        None,
    ),
    # Row 8 skips a live draft whose re-draft is still pending: the idempotent draft
    # call settles it (the call answers changed: false), so the guard is not left
    # pending for good.
    "row_8_pending_redraft_live_draft_engages": (
        {
            "guard": redraft_window_guard(),
            "read": rd(is_draft=True, transitions=5),
        },
        A.ENGAGE,
        "post_ready_findings_fixable",
        "post_ready",
    ),
    "row_9_pending_redraft_two_failures_live_draft_engages": (
        {
            "guard": redraft_window_guard(failed_mutations=2),
            "read": rd(is_draft=True, transitions=5),
        },
        A.ENGAGE,
        "post_ready_findings_fixable",
        "post_ready",
    ),
    "row_9_pending_redraft_two_failures_ready_read_holds": (
        {
            "guard": redraft_window_guard(failed_mutations=2),
            "read": rd(is_draft=False, transitions=4),
        },
        A.HOLD,
        "redraft_failed",
        None,
    ),
    "row_10_pending_redraft_one_failure_ready_read_retries": (
        {
            "guard": redraft_window_guard(),
            "read": rd(is_draft=False, transitions=4),
        },
        A.ENGAGE,
        "post_ready_findings_fixable",
        "post_ready",
    ),
    "row_10_findings": ({}, A.ENGAGE, "post_ready_findings_fixable", "post_ready"),
    "row_10_head_moved": (
        {"outcome": "head_moved"},
        A.ENGAGE,
        "post_ready_head_moved",
        "post_ready",
    ),
    "row_10_unknown_outcome": (
        {"outcome": "something_new"},
        A.ENGAGE,
        "post_ready_something_new",
        "post_ready",
    ),
}


@pytest.mark.parametrize("name", sorted(POST_READY_CASES))
def test_post_ready_decision_rows(name):
    overrides, action, reason, cause = POST_READY_CASES[name]
    check(window(**overrides), action, reason, cause=cause)


def test_post_ready_row_8_a_live_draft_is_already_redrafted():
    # classify_toggles accepts the released guard only for a ready PR, so row 8 is
    # reached with a guard whose phase does not pin the live state.
    state = window_guard()
    state["phase"] = "held"
    decision = window(guard=state, read=rd(is_draft=True, transitions=4))
    check(decision, A.NOOP, "already_draft")


def test_post_ready_decision_never_releases():
    for name in sorted(POST_READY_CASES):
        overrides = POST_READY_CASES[name][0]
        assert window(**overrides).action is not A.RELEASE
    for value in mg.POST_READY_OUTCOMES + ("x",):
        assert window(outcome=value).action is not A.RELEASE


def test_post_ready_clean_confirms_only_a_landed_pending_redraft():
    # A clean window on a live draft with a pending (landed) re-draft engages to settle it.
    live = rd(is_draft=True, transitions=5)
    d = window(outcome="clean", guard=redraft_window_guard(), read=live)
    assert (d.action, d.reason, d.cause) == (A.ENGAGE, "post_ready_clean", "post_ready")
    # Without a pending re-draft, on a ready PR, or without a final-owned guard it sends clean.
    for overrides in (
        {"guard": window_guard(), "read": live},
        {"guard": redraft_window_guard(), "read": rd(is_draft=False, transitions=4)},
        {"guard": redraft_window_guard(run_owned=False), "read": live},
        {"guard": redraft_window_guard(release_cause="pushed"), "read": live},
    ):
        check(window(outcome="clean", **overrides), A.NOOP, "clean")


def test_post_ready_clean_needs_an_open_readable_pr():
    # A PR closed or merged during the window, or a failed read, is never reported clean.
    for guard_state in (window_guard(), None):
        check(
            window(
                outcome="clean",
                guard=guard_state,
                read=rd(state="MERGED", is_draft=False, transitions=4),
            ),
            A.HALT_PR_NOT_OPEN,
            "pr_not_open",
        )
        check(
            window(outcome="clean", guard=guard_state, read=rd(ok=False, state=None)),
            A.HOLD,
            "read_failed",
        )


# --- the single release site ----------------------------------------------------


def _function_sources():
    import ast

    tree = ast.parse(MODULE.read_text(encoding="utf-8"))
    return {
        node.name: ast.get_source_segment(MODULE.read_text(encoding="utf-8"), node)
        for node in tree.body
        if isinstance(node, ast.FunctionDef)
    }


def test_guard_action_release_is_returned_only_from_the_release_functions():
    sources = _function_sources()
    returning = {
        name for name, source in sources.items() if "GuardAction.RELEASE" in source
    }
    # The one release site: no other function of the module names the action.
    assert returning == {"final_release_decision"}, returning
    returns = [
        line.strip()
        for line in sources["final_release_decision"].splitlines()
        if "GuardAction.RELEASE" in line and line.strip().startswith("return ")
    ]
    # Exactly one return line names the action (the docstring may mention it).
    assert len(returns) == 1 and returns[0].startswith("return GuardDecision("), returns
    assert "GuardAction.RELEASE" not in sources["checkpoint_decision"]
    assert "GuardAction.RELEASE" not in sources["post_ready_decision"]


# --- resume_decision ------------------------------------------------------------


def resume(**overrides):
    kwargs = {
        "mode": "draft",
        "ordinal": 3,
        "guard": guard(),
        "read": rd(),
        "pending": [],
        "dangling_branch": None,
        "published": False,
    }
    kwargs.update(overrides)
    return mg.resume_decision(**kwargs)


def pending_request(to):
    return req(to)


def test_resume_row_1_no_guard():
    check(resume(guard=None), A.NOOP, "no_guard")


def test_resume_row_2_report_held_wins_over_reconcile():
    pending_guard = guard(
        "engage_pending", run_toggles=0, unsettled=1, owned_draft=False
    )
    check(
        resume(ordinal=2, guard=pending_guard, pending=[pending_request("draft")]),
        A.REPORT_HELD,
        "held_report",
    )
    check(resume(mode="off"), A.REPORT_HELD, "held_report")
    check(
        resume(mode=mg.GuardMode.OFF, guard=guard("release_pending")),
        A.REPORT_HELD,
        "held_report",
    )


@pytest.mark.parametrize("phase", ["released", "disabled"])
def test_resume_row_2_skips_settled_phases(phase):
    check(resume(ordinal=2, guard=guard(phase)), A.NOOP, "nothing_to_do")
    check(resume(mode="off", guard=guard(phase)), A.NOOP, "nothing_to_do")


ENGAGE_PENDING = guard("engage_pending", run_toggles=0, unsettled=1, owned_draft=False)
RELEASE_PENDING = guard("release_pending", phase_before_request="held", unsettled=1)


@pytest.mark.parametrize(
    ("state", "to", "read", "reason", "cause"),
    [
        (
            ENGAGE_PENDING,
            "draft",
            rd(is_draft=True, transitions=3),
            "resume_reconciled",
            "resume_reconciled",
        ),
        (
            RELEASE_PENDING,
            "ready",
            rd(is_draft=False, transitions=4),
            "resume_reconciled",
            "resume_reconciled",
        ),
        (
            ENGAGE_PENDING,
            "draft",
            rd(is_draft=False, transitions=2),
            "not_applied",
            "not_applied",
        ),
        (
            RELEASE_PENDING,
            "ready",
            rd(is_draft=True, transitions=3),
            "not_applied",
            "not_applied",
        ),
        (ENGAGE_PENDING, "draft", rd(is_draft=True, transitions=2), "ambiguous", None),
        (ENGAGE_PENDING, "draft", rd(is_draft=False, transitions=3), "ambiguous", None),
        (ENGAGE_PENDING, "draft", rd(transitions=None), "ambiguous", None),
        (ENGAGE_PENDING, "draft", rd(ok=False), "ambiguous", None),
        (ENGAGE_PENDING, "draft", None, "ambiguous", None),
    ],
)
def test_resume_row_3_reconcile_reasons(state, to, read, reason, cause):
    check(
        resume(guard=state, pending=[pending_request(to)], read=read),
        A.RECONCILE,
        reason,
        cause=cause,
    )


CREATED_PENDING = guard(
    "engage_pending",
    cycle_id=mg.RUN_CYCLE,
    baseline=0,
    run_toggles=0,
    unsettled=1,
    owned_draft=False,
)


def created_draft_request(**fields):
    request = req(
        "draft",
        cycle=mg.RUN_CYCLE,
        baseline=0,
        original=False,
        purpose=mg.PURPOSE_CREATED_DRAFT,
        expected_head=H,
    )
    request.update(fields)
    return request


def test_reconcile_a_dangling_created_draft_request_is_confirmed_unchanged():
    check(
        resume(
            guard=CREATED_PENDING,
            pending=[created_draft_request()],
            read=rd(is_draft=True, transitions=0),
        ),
        A.RECONCILE,
        "created_draft_confirmed",
        cause="created_draft",
    )


@pytest.mark.parametrize(
    ("request_fields", "read"),
    [
        ({"original_is_draft": True}, rd(is_draft=True, transitions=0)),
        ({"purpose": "other"}, rd(is_draft=True, transitions=1)),
        ({}, rd(is_draft=True, transitions=1)),
        ({}, rd(is_draft=False, transitions=1)),
        ({}, rd(is_draft=True, transitions=None)),
        ({}, rd(is_draft=True, transitions=0, complete=False)),
        ({}, rd(ok=False, state=None)),
    ],
)
def test_reconcile_a_created_draft_request_falls_through_when_the_read_does_not_fit(
    request_fields, read
):
    decision = resume(
        guard=CREATED_PENDING,
        pending=[created_draft_request(**request_fields)],
        read=read,
    )
    assert decision.action == A.RECONCILE
    assert decision.reason != "created_draft_confirmed"
    assert decision.reason in {"ambiguous", "not_applied", "resume_reconciled"}


def test_reconcile_created_draft_with_no_read_is_ambiguous():
    decision = resume(
        guard=CREATED_PENDING, pending=[created_draft_request()], read=None
    )
    check(decision, A.RECONCILE, "ambiguous")


def test_resume_row_4_a_landed_push_gets_the_checkpoint_answer_never_a_release():
    check(resume(dangling_branch="landed"), A.NOOP, "held_ok")
    check(resume(dangling_branch=recovery.BRANCH_A_LANDED), A.NOOP, "held_ok")
    # A guard held under `run` that pushed normally and crashed is not "published":
    # published is keyed on the held cycle id, so the resume answers row 9.
    check(resume(guard=run_guard(), published=False), A.NOOP, "nothing_to_do")


def test_resume_row_4_the_published_leg_stays_on_an_old_style_guard():
    check(resume(published=True), A.NOOP, "held_ok")
    check(resume(published=True, read=rd(head_sha=T)), A.NOOP, "held_ok")


def test_resume_row_4_holds_when_the_read_failed_and_follows_the_checkpoint_rows():
    check(resume(published=True, read=None), A.HOLD, "read_failed")
    check(
        resume(dangling_branch="landed", read=rd(state="MERGED")),
        A.HALT_PR_NOT_OPEN,
        "pr_not_open",
    )
    check(
        resume(dangling_branch="landed", read=rd(transitions=None)),
        A.HOLD,
        "timeline_unreadable",
    )
    check(
        resume(dangling_branch="landed", read=rd(is_draft=False)),
        A.SKIP_USER_OVERRIDE,
        "user_override",
        cause="user_override",
    )


def test_resume_no_longer_takes_the_per_cycle_release_inputs():
    import inspect

    parameters = inspect.signature(mg.resume_decision).parameters
    for removed in ("applied_edits", "target_sha", "cycle_id"):
        assert removed not in parameters, removed


def test_resume_row_9_held_without_publication_is_a_noop():
    check(resume(), A.NOOP, "nothing_to_do")


def test_resume_row_5_not_landed_stays_held():
    check(resume(dangling_branch="not_landed"), A.NOOP, "held_through_redrive")


@pytest.mark.parametrize("phase", ["held", "release_pending", "released"])
def test_resume_row_6_ambiguous_tip_holds(phase):
    check(
        resume(guard=guard(phase), dangling_branch="ambiguous"),
        A.HOLD,
        "ambiguous_remote_tip",
    )


def test_resume_row_7_retry_release_when_owned():
    check(resume(guard=guard("release_pending")), A.RETRY_RELEASE, "release_pending")


def test_resume_row_8_ownership_unproven_when_live_draft():
    unowned = guard("release_pending", owned_draft=False)
    check(resume(guard=unowned, read=rd(is_draft=True)), A.HOLD, "ownership_unproven")
    check(resume(guard=unowned, read=rd(is_draft=False)), A.NOOP, "nothing_to_do")


# --- resume rows 3a and 3b: the post-ready window -------------------------------


def finalized_guard(**overrides):
    return run_guard("released", release_cause="final", owned_draft=False, **overrides)


def redraft_guard(**overrides):
    fields = {"redraft_pending": True, "release_cause": "post_ready"}
    fields.update(overrides)
    return run_guard("release_pending", **fields)


def test_resume_row_3a_a_finalized_run_reopens_the_post_ready_window():
    check(
        resume(guard=finalized_guard()),
        A.POST_READY_WINDOW,
        "finalized_resume",
    )


def test_resume_row_3b_a_pending_owned_redraft_reopens_the_window():
    check(resume(guard=redraft_guard()), A.POST_READY_WINDOW, "redraft_resume")


def test_resume_rows_3a_and_3b_need_the_matching_guard():
    check(
        resume(guard=run_guard("released", release_cause="pushed")),
        A.NOOP,
        "nothing_to_do",
    )
    check(
        resume(guard=run_guard("released", release_cause=None)),
        A.NOOP,
        "nothing_to_do",
    )
    # A pending release that is not a redraft keeps the retry row; so does an unowned one.
    check(
        resume(guard=run_guard("release_pending")),
        A.RETRY_RELEASE,
        "release_pending",
    )
    check(
        resume(guard=redraft_guard(run_owned=False)),
        A.RETRY_RELEASE,
        "release_pending",
    )
    check(
        resume(guard=redraft_guard(redraft_pending=False)),
        A.RETRY_RELEASE,
        "release_pending",
    )


@pytest.mark.parametrize(("mode", "ordinal"), [("draft", 2), ("off", 3), ("off", 1)])
def test_resume_rows_3a_and_3b_make_no_window_when_inert(mode, ordinal):
    for state in (finalized_guard(), redraft_guard()):
        decision = resume(mode=mode, ordinal=ordinal, guard=state)
        assert decision.action is not A.POST_READY_WINDOW, decision
        assert decision.action in {A.NOOP, A.REPORT_HELD}, decision


def test_resume_rows_1_2_and_3_still_win_before_rows_3a_and_3b():
    check(resume(guard=None), A.NOOP, "no_guard")
    check(
        resume(guard=redraft_guard(), ordinal=2),
        A.REPORT_HELD,
        "held_report",
    )
    unsettled = finalized_guard(unsettled=1)
    decision = resume(guard=unsettled, pending=[pending_request("ready")])
    assert decision.action is A.RECONCILE, decision


# --- merged_read (issue 1593): a verified merge is an ok read of exactly MERGED -------


@pytest.mark.parametrize(
    ("overrides", "expected"),
    [
        ({"state": "MERGED"}, True),
        ({"state": "MERGED", "is_draft": False, "transitions": 4}, True),
        ({"state": "CLOSED"}, False),
        ({"state": "OPEN"}, False),
        ({"state": None}, False),
        ({"state": "merged"}, False),
        ({"state": " MERGED"}, False),
        ({"state": "MERGED\n"}, False),
        ({"ok": False, "state": "MERGED"}, False),
        ({"ok": False, "state": None}, False),
    ],
)
def test_merged_read_is_true_only_for_an_ok_read_of_exactly_merged(overrides, expected):
    assert mg.merged_read(rd(**overrides)) is expected


@pytest.mark.parametrize("state", ["MERGED", "CLOSED"])
def test_a_merged_or_closed_read_still_halts_every_whole_run_decision(state):
    # Regression fence (issue 1593): reporting a merge adds a predicate and changes no row.
    read = rd(state=state, is_draft=False, transitions=4)
    for decision in (
        engage(read=read),
        checkpoint(read=read),
        final(read=read),
        window(outcome="clean", guard=window_guard(), read=read),
    ):
        check(decision, A.HALT_PR_NOT_OPEN, "pr_not_open")


# --- the package exports --------------------------------------------------------

NEW_EXPORTS = (
    "merged_read",
    "RUN_CYCLE",
    "FinalEvidence",
    "final_release_decision",
    "checkpoint_decision",
    "post_ready_decision",
    "post_ready_outcome",
    "PURPOSE_CREATED_DRAFT",
    "PURPOSE_FINAL",
    "PURPOSE_POST_READY",
    "POST_READY_OUTCOMES",
)


@pytest.mark.parametrize("name", NEW_EXPORTS)
def test_new_names_are_exported_from_the_module_and_the_package(name):
    import superclaude.pr_submit as package

    assert name in mg.__all__
    assert name in package.__all__
    assert getattr(package, name) is getattr(mg, name)


# --- failed mutations, reconcile and held-cycle re-binding (review findings on PR 428) --


class _Log:
    """A tiny builder of guard events for the cases below."""

    def __init__(self):
        self.events = []

    def request(self, cycle, to, key, **fields):
        self.events.append(
            {
                "event_type": "draft_guard_requested",
                "cycle_id": cycle,
                "to": to,
                "idempotency_key": key,
                **fields,
            }
        )

    def settle(self, cycle, to, key, outcome, **fields):
        self.events.append(
            {
                "event_type": "draft_guard_settled",
                "cycle_id": cycle,
                "to": to,
                "idempotency_key": key,
                "outcome": outcome,
                **fields,
            }
        )


def _resume_after(events, *, is_draft: bool, transitions: int):
    guard = mg.fold_draft_guard(events)
    read = mg.GuardRead(
        ok=True,
        state="OPEN",
        is_draft=is_draft,
        head_sha="a" * 40,
        transitions=transitions,
        complete=True,
    )
    return mg.resume_decision(
        mode=mg.GuardMode.DRAFT,
        ordinal=3,
        guard=guard,
        read=read,
        pending=mg.pending_requests(events),
        dangling_branch=None,
        published=True,
    )


def _landed_then_retried_release_log():
    """Cycle 1 release: the call flips the PR, its own check fails, the retry answers
    changed false. Cycle 2 engages, then its ready request crashes before the call."""
    log = _Log()
    log.request("fix-1", "draft", "k1", timeline_baseline=0, original_is_draft=False)
    log.settle("fix-1", "draft", "k1", "confirmed", changed=True)
    log.request("fix-1", "ready", "k2a1")
    log.settle("fix-1", "ready", "k2a1", "failed", changed=False)
    log.request("fix-1", "ready", "k2a2")
    log.settle("fix-1", "ready", "k2a2", "confirmed", changed=False)
    log.request("fix-2", "draft", "k3")
    log.settle("fix-2", "draft", "k3", "confirmed", changed=True)
    log.request("fix-2", "ready", "k4")
    return log.events


def test_a_failed_attempt_that_landed_is_counted_exactly_after_its_retry():
    events = _landed_then_retried_release_log()
    guard = mg.fold_draft_guard(events)
    assert (guard["run_toggles"], guard["failed_mutations"]) == (3, 0)
    # Timeline: engage 1, the failed release really flipped 2, engage 3. Still a draft.
    decision = _resume_after(events, is_draft=True, transitions=3)
    assert (decision.action, decision.reason, decision.cause) == (
        mg.GuardAction.RECONCILE,
        "not_applied",
        "not_applied",
    )
    # The ready call landed before the crash: one more transition, the PR is ready.
    applied = _resume_after(events, is_draft=False, transitions=4)
    assert (applied.reason, applied.cause) == ("resume_reconciled", "resume_reconciled")


def _resolved_failures_log(cycles: int):
    """`cycles` cycles whose first ready attempt failed without changing the PR and whose
    retry changed it, then one more engage with a ready request that crashed."""
    log = _Log()
    for n in range(1, cycles + 1):
        cycle = f"fix-{n}"
        first = {"timeline_baseline": 0, "original_is_draft": False} if n == 1 else {}
        log.request(cycle, "draft", f"d{n}", **first)
        log.settle(cycle, "draft", f"d{n}", "confirmed", changed=True)
        log.request(cycle, "ready", f"r{n}a1")
        log.settle(cycle, "ready", f"r{n}a1", "failed", changed=False)
        log.request(cycle, "ready", f"r{n}a2")
        log.settle(cycle, "ready", f"r{n}a2", "confirmed", changed=True)
    last = f"fix-{cycles + 1}"
    log.request(last, "draft", "dl")
    log.settle(last, "draft", "dl", "confirmed", changed=True)
    log.request(last, "ready", "rl")
    return log.events


def test_a_resolved_failure_no_longer_widens_the_count_for_a_persons_toggles():
    events = _resolved_failures_log(2)
    guard = mg.fold_draft_guard(events)
    assert (
        guard["failed_mutations"] == 0
    )  # both failures were resolved by their retries
    assert guard["run_toggles"] == 5  # engage, ready, engage, ready, engage
    # A person readies and re-drafts the held PR while the request is unsettled: two extra
    # transitions. The old cumulative allowance accepted this as `not_applied`.
    assert _resume_after(events, is_draft=True, transitions=7).reason == "ambiguous"
    # A person's three toggles that end in a ready PR are not the guard's request either.
    assert _resume_after(events, is_draft=False, transitions=8).reason == "ambiguous"
    # With no person involved the exact count still reconciles.
    assert _resume_after(events, is_draft=True, transitions=5).reason == "not_applied"
    assert (
        _resume_after(events, is_draft=False, transitions=6).reason
        == "resume_reconciled"
    )


def _unresolved_failure_log():
    log = _Log()
    log.request("fix-1", "draft", "k1", timeline_baseline=0, original_is_draft=False)
    log.settle("fix-1", "draft", "k1", "confirmed", changed=True)
    log.request("fix-1", "ready", "k2a1")
    log.settle(
        "fix-1", "ready", "k2a1", "failed", changed=False
    )  # may or may not have landed
    log.request("fix-1", "ready", "k2a2")  # the retry crashed before its call
    return log.events


def test_an_unresolved_failure_keeps_one_allowance_and_no_more():
    events = _unresolved_failure_log()
    assert mg.fold_draft_guard(events)["failed_mutations"] == 1
    # The failed call did not land: still a draft, the count is the run's.
    assert _resume_after(events, is_draft=True, transitions=1).reason == "not_applied"
    # Ready either because the failed call landed or the retry did: one more transition.
    assert (
        _resume_after(events, is_draft=False, transitions=2).reason
        == "resume_reconciled"
    )
    # Beyond the one allowance the count cannot be explained.
    assert _resume_after(events, is_draft=False, transitions=4).reason == "ambiguous"
    assert _resume_after(events, is_draft=True, transitions=3).reason == "ambiguous"


def test_a_held_guard_follows_the_next_cycle():
    events = _Log()
    events.request("fix-1", "draft", "k1", timeline_baseline=0, original_is_draft=False)
    events.settle("fix-1", "draft", "k1", "confirmed", changed=True)
    guard = mg.fold_draft_guard(events.events)
    read = mg.GuardRead(
        ok=True,
        state="OPEN",
        is_draft=True,
        head_sha="a" * 40,
        transitions=1,
        complete=True,
    )

    def engage(cycle, guard):
        return mg.engage_decision(
            mode=mg.GuardMode.DRAFT, ordinal=3, cycle_id=cycle, guard=guard, read=read
        )

    assert (
        engage("fix-1", guard).reason == "already_held"
    )  # the same cycle: nothing to do
    decision = engage("fix-2", guard)
    assert (decision.action, decision.reason) == (
        mg.GuardAction.REBIND,
        "cycle_rebound",
    )
    assert engage("ci-1", guard).action == mg.GuardAction.REBIND
    # A guard record without a cycle id has nothing to re-bind.
    assert (
        engage("fix-2", {"phase": "held", "owned_draft": True}).reason == "already_held"
    )
    # The re-bind is a confirmed settle with no request: the cycle id moves, nothing else.
    events.events.append(
        {
            "event_type": "draft_guard_settled",
            "cycle_id": "fix-2",
            "to": "draft",
            "outcome": "confirmed",
            "changed": False,
            "cause": "cycle_rebound",
        }
    )
    rebound = mg.fold_draft_guard(events.events)
    assert rebound["cycle_id"] == "fix-2" and rebound["phase"] == "held"
    assert rebound["run_toggles"] == guard["run_toggles"] and rebound["owned_draft"]
    assert engage("fix-2", rebound).reason == "already_held"
    # Publication is now judged on the new cycle's push, not the earlier one's.
    push = {"event_type": "push_completed", "cycle_id": "fix-1", "target_sha": "1" * 40}
    assert mg.held_cycle_published([*events.events, push], rebound) is False
    push2 = {
        "event_type": "push_completed",
        "cycle_id": "fix-2",
        "target_sha": "2" * 40,
    }
    assert mg.held_cycle_published([*events.events, push2], rebound) is True
