"""The progress band in the view and the snapshot (issue 1099, Task 13).

``build_view`` fills ``View.progress`` only when the sweep group is shown and the sweep read holds
a believed ``progress`` object (the clock rule is ``progress_for_view``); the snapshot export
carries the producer's document unchanged under an optional root ``progress``.
"""

from __future__ import annotations

import copy
import dataclasses
import json
from datetime import datetime, timezone

import pytest
from jsonschema import Draft7Validator

from superclaude.cli.observe import export
from superclaude.cli.observe.adapter import LiveSource
from superclaude.cli.observe.collector import Collector
from superclaude.cli.observe.sweepfile import SweepRead, parse_sweep
from superclaude.cli.observe.view import ProgressBand, Session, build_view
from tests.observe.conftest import (
    SCHEMA,
    FakeDiscover,
    FakeRunner,
    make_envelope,
    make_rows,
)
from tests.observe.test_snapshot_schema import (
    FORBIDDEN_KEYS,
    FORBIDDEN_WORDS,
    _only_keys,
)
from tests.observe.test_sweepfile import doc

VALIDATOR = Draft7Validator(SCHEMA)
LIMIT = 1200.0


def iso(epoch: float) -> str:
    return datetime.fromtimestamp(epoch, timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")


def tasks(total: int, complete: int, blocked: int = 0) -> dict:
    return {
        "total": total,
        "complete": complete,
        "open": total - complete,
        "blocked": blocked,
        "ruled": 0,
    }


def package(
    key: str, total: int, complete: int, phase: str = "running", **over
) -> dict:
    out = {
        "packageKey": key,
        "planRevision": "a" * 16,
        "sourceRevision": "b" * 16,
        "inputRevision": "c" * 16,
        "stage": {"index": 2, "of": 3},
        "phase": phase,
        "state": "ok",
        "reason": None,
        "tasks": tasks(total, complete),
        "spec": None,
    }
    out.update(over)
    return out


def worktree(key: str, active, packages=(), **over) -> dict:
    out = {
        "worktreeKey": key,
        "label": key,
        "active": active,
        "stage": {"word": "implement", "index": 2, "of": 3},
        "basis": "ledger+plan",
        "signals": {"retries": 1, "lastChangeAt": None},
        "steps": [],
        "packages": list(packages),
    }
    out.update(over)
    return out


def progress_doc(clock, **over) -> dict:
    """One fully measurable active worktree, one unknown worktree and one idle worktree."""
    seen = iso(clock.wall() - 40)
    out = {
        "schemaVersion": 1,
        "producer": {"name": "superclaude-sweep", "version": "1"},
        "projectKey": "/repo",
        "revision": "0123456789abcdef",
        "generatedAt": seen,
        "observedAt": seen,
        "coverage": "partial",
        "project": {
            "activeWorktrees": 1,
            "unknownWorktrees": 1,
            "omittedWorktrees": 0,
            "finishedOrIdleWorktrees": 1,
            "tasks": tasks(5, 3, blocked=1),
            "stageCounts": {"implement": 1},
        },
        "worktrees": [
            worktree("issue-1374", True, [package("TASK-WF-a-1", 5, 3)]),
            worktree(
                "issue-1301",
                None,
                [],
                reason="no-evidence",
                stage={"word": None, "index": None, "of": 3},
                basis="unknown",
            ),
            worktree(
                "issue-1099",
                False,
                [package("TASK-WF-b-1", 2, 2, phase="awaiting-final")],
            ),
        ],
    }
    out.update(over)
    return out


def sweep_read(clock, progress=..., **fields) -> SweepRead:
    body = doc()
    body["collected"] = {"start": iso(clock.wall() - 50), "end": iso(clock.wall() - 30)}
    if progress is not ...:
        body["progress"] = progress
    read = parse_sweep(json.dumps(body).encode("utf-8"), "latest.json")
    return dataclasses.replace(read, folder="/repo/.dev/sweeps", **fields)


def result_of(clock):
    rows = make_rows(1, 1)
    runner = FakeRunner([], [(0, json.dumps(make_envelope(rows, total=1)))])
    return Collector(LiveSource(runner, FakeDiscover([])), clock).run_once()


def view_of(clock, read, show=True, limit=LIMIT):
    result = dataclasses.replace(result_of(clock), sweep=read)
    return build_view(result, Session(), clock, limit, show)


# -- the band ---------------------------------------------------------------------------------


def test_the_band_holds_the_project_row_and_every_worktree_row_in_display_order(
    fake_clock,
):
    view = view_of(fake_clock, sweep_read(fake_clock, progress_doc(fake_clock)))

    band = view.progress
    assert isinstance(band, ProgressBand)
    assert [r.key for r in band.rows] == ["issue-1374", "issue-1301", "issue-1099"]
    project = band.project
    assert (project.active, project.unknown, project.partial) == (1, 1, True)
    assert (project.done, project.total, project.open, project.blocked) == (3, 5, 2, 1)
    assert project.awaiting_final == 1  # the finished-by-tasks package of the idle row
    assert (band.age_seconds, band.stale, band.coverage) == (40, False, "partial")
    first, unknown, idle = band.rows
    assert (first.done, first.total, first.stage_index, first.measurable) == (
        3,
        5,
        2,
        True,
    )
    assert (unknown.active, unknown.reason, unknown.done) == (None, "no-evidence", None)
    assert idle.active is False and idle.measurable is False


def test_known_is_measurable_active_over_active_plus_unknown_and_idle_is_in_neither(
    fake_clock,
):
    view = view_of(fake_clock, sweep_read(fake_clock, progress_doc(fake_clock)))

    project = view.progress.project
    assert (project.known, project.known_of) == (1, 2)


def test_dropped_rows_leave_the_worktree_counts_and_only_the_sums_change(fake_clock):
    body = progress_doc(fake_clock)
    body["project"].update(omittedWorktrees=4, tasks=tasks(0, 0))
    body["worktrees"] = []  # the producer dropped every row

    project = view_of(fake_clock, sweep_read(fake_clock, body)).progress.project

    assert (project.active, project.unknown, project.omitted) == (1, 1, 4)
    assert (project.total, project.known, project.known_of) == (0, 0, 2)


def test_a_complete_coverage_has_no_partial_marker(fake_clock):
    body = progress_doc(fake_clock, coverage="complete")

    assert (
        view_of(fake_clock, sweep_read(fake_clock, body)).progress.project.partial
        is False
    )


def test_a_spec_run_row_carries_its_milestone_count_and_is_measurable(fake_clock):
    body = progress_doc(fake_clock)
    body["worktrees"] = [
        worktree(
            "issue-1099",
            True,
            stage={"word": None, "index": 1, "of": 3},
            basis="artifact-presence",
            steps=[
                {"name": "seed-brief", "state": "present"},
                {"name": "enrichment", "state": "missing"},
                {"name": "merged-requirements", "state": "present"},
                {"name": "return-contract", "state": "absent"},
            ],
        )
    ]

    row = view_of(fake_clock, sweep_read(fake_clock, body)).progress.rows[0]

    assert (row.milestones, row.stage_index, row.measurable) == ((2, 4), 1, True)
    assert (row.done, row.total) == (None, None)


def test_the_label_is_cleaned_and_the_raw_key_is_kept_apart(fake_clock):
    body = progress_doc(fake_clock)
    body["worktrees"] = [
        worktree("same", True, label="la\x1b[31mbel\x1b]0;t\x07"),
        worktree("same-too", True, label="label"),
    ]

    rows = view_of(fake_clock, sweep_read(fake_clock, body)).progress.rows

    assert [r.label for r in rows] == ["label", "label"]
    assert [r.key for r in rows] == ["same", "same-too"]  # two records, never merged


def test_the_stale_flag_follows_the_sweep_age_the_limit_and_a_kept_object(fake_clock):
    body = progress_doc(fake_clock)
    read = sweep_read(fake_clock, body)

    assert view_of(fake_clock, read, limit=LIMIT).progress.stale is False
    assert (
        view_of(fake_clock, read, limit=10.0).progress.stale is True
    )  # the sweep is older
    kept = dataclasses.replace(read, progress_stale=True)
    stale = view_of(fake_clock, kept, limit=LIMIT).progress
    assert (
        stale.stale is True and stale.age_seconds == 40
    )  # the age is the object's own


@pytest.mark.parametrize(
    "case",
    ["sweep off", "absent", "invalid", "ahead of the clock", "skewed read", "no read"],
)
def test_no_band_is_drawn_without_a_believed_object_or_with_the_sweep_off(
    fake_clock, case
):
    ahead = progress_doc(fake_clock)
    ahead["observedAt"] = iso(fake_clock.wall() + 31)
    show = True
    read = sweep_read(fake_clock, progress_doc(fake_clock))
    if case == "sweep off":
        show = False
    elif case == "absent":
        read = sweep_read(fake_clock)
    elif case == "invalid":
        read = sweep_read(fake_clock, "corrupt")
    elif case == "ahead of the clock":
        read = sweep_read(fake_clock, ahead)
    elif case == "skewed read":
        read = dataclasses.replace(read, collected_end=fake_clock.wall() + 120)
    else:
        read = None

    assert view_of(fake_clock, read, show=show).progress is None


# -- the snapshot -----------------------------------------------------------------------------


def snapshot_of(view) -> dict:
    return json.loads(export.snapshot_json(view))


def test_a_snapshot_validates_with_and_without_the_root_progress_object(fake_clock):
    with_progress = view_of(
        fake_clock, sweep_read(fake_clock, progress_doc(fake_clock))
    )
    without = view_of(fake_clock, sweep_read(fake_clock))

    snapshot = snapshot_of(with_progress)
    assert VALIDATOR.is_valid(snapshot) and "progress" in snapshot
    assert snapshot["schemaVersion"] == 1  # the snapshot version stays 1
    plain = snapshot_of(without)
    assert VALIDATOR.is_valid(plain) and "progress" not in plain
    assert not VALIDATOR.is_valid(
        {**snapshot, "progressX": {}}
    )  # still closed at the root
    assert not VALIDATOR.is_valid({**snapshot, "progress": "text"})


def test_an_unknown_optional_field_of_the_document_reaches_the_snapshot_and_validates(
    fake_clock,
):
    body = progress_doc(fake_clock)
    body["worktrees"][0]["packages"][0]["extraNote"] = "kept"
    body["futureGroup"] = {"x": [1, 2]}

    snapshot = snapshot_of(view_of(fake_clock, sweep_read(fake_clock, body)))

    assert snapshot["progress"]["worktrees"][0]["packages"][0]["extraNote"] == "kept"
    assert snapshot["progress"]["futureGroup"] == {"x": [1, 2]}
    assert VALIDATOR.is_valid(snapshot)


def test_the_document_in_the_snapshot_is_the_producers_document_sanitized(fake_clock):
    body = progress_doc(fake_clock)
    sent = copy.deepcopy(body)

    snapshot = snapshot_of(view_of(fake_clock, sweep_read(fake_clock, body)))

    assert snapshot["progress"] == sent  # nothing added, dropped or recomputed


def test_a_snapshot_with_progress_carries_no_forbidden_key_or_word(fake_clock):
    """The guard of test_snapshot_schema runs over the fixture variants, which carry no
    ``progress``. The same banned keys and words apply here; ``worktree`` is allowed only inside
    the document's own key names and the ``worktree-not-readable`` reason word."""
    body = progress_doc(fake_clock)
    body["worktrees"][1]["reason"] = "worktree-not-readable"
    snapshot = snapshot_of(view_of(fake_clock, sweep_read(fake_clock, body)))

    key_names = {key for _, key in _only_keys(snapshot)}
    assert key_names.isdisjoint(FORBIDDEN_KEYS), key_names & FORBIDDEN_KEYS
    text = json.dumps(snapshot).lower()
    for allowed in ("worktreekey", "worktrees", "worktree-not-readable"):
        text = text.replace(allowed, "")
    assert not any(word in text for word in FORBIDDEN_WORDS)
