"""The observer reads the ``progress`` object of the sweep file (issue 1099, Task 11).

``parse_sweep`` gives ``SweepRead.progress`` and ``progress_state``; the observer's clock rules
live in ``view.progress_for_view`` (the rule ``build_view`` applies from Task 13) and in the
collector, which keeps the newest believed object of a session.
"""

from __future__ import annotations

import dataclasses
import json
from datetime import datetime, timezone

import pytest

from superclaude.cli.observe import sweepfile, view
from superclaude.cli.observe.sanitize import sanitize
from superclaude.cli.observe.sweepfile import parse_sweep

from .test_collector import sweep_collector
from .test_sweepfile import doc, put

NAME = "latest.json"
NOW = datetime(2026, 12, 3, 12, 0, 10, tzinfo=timezone.utc).timestamp()


def iso(epoch: float) -> str:
    return datetime.fromtimestamp(epoch, timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")


def progress_doc(observed_at: str, generated_at: str | None = None, **over) -> dict:
    out = {
        "schemaVersion": 1,
        "producer": {"name": "superclaude-sweep", "version": "1"},
        "projectKey": "/repo",
        "revision": "0123456789abcdef",
        "generatedAt": generated_at or observed_at,
        "observedAt": observed_at,
        "coverage": "complete",
        "project": {
            "activeWorktrees": 1,
            "unknownWorktrees": 0,
            "omittedWorktrees": 0,
            "finishedOrIdleWorktrees": 0,
            "tasks": {"total": 4, "complete": 1, "open": 3, "blocked": 0, "ruled": 0},
            "stageCounts": {"implement": 1},
        },
        "worktrees": [
            {
                "worktreeKey": "issue-9",
                "label": "issue-9",
                "active": True,
                "stage": {"word": "implement", "index": 2, "of": 3},
                "basis": "ledger+plan",
                "signals": {"retries": 0, "lastChangeAt": None},
                "steps": [],
                "packages": [
                    {
                        "packageKey": "TASK-WF-x-20261223-000000",
                        "phase": "running",
                        "state": "ok",
                        "reason": None,
                        "stage": {"index": 2, "of": 3},
                        "tasks": {
                            "total": 4,
                            "complete": 1,
                            "open": 3,
                            "blocked": 0,
                            "ruled": 0,
                        },
                        "spec": None,
                    }
                ],
            }
        ],
    }
    out.update(over)
    return out


def read_of(progress: object = ...) -> sweepfile.SweepRead:
    """``parse_sweep`` of a sweep file; the ``progress`` key is left out when none is given."""
    body = doc()
    if progress is not ...:
        body["progress"] = progress
    return parse_sweep(json.dumps(body).encode("utf-8"), NAME)


def test_a_valid_progress_object_is_ok_and_parsed() -> None:
    read = read_of(progress_doc("2026-12-03T12:00:05Z"))

    assert (read.state, read.progress_state) == ("OK", "ok")
    assert read.progress is not None and read.progress.state == "ok"
    assert read.progress.project.active == 1
    assert read.progress.project.tasks.total == 4
    row = read.progress.worktrees[0]
    assert (row.worktree_key, row.stage_index, row.basis) == (
        "issue-9",
        2,
        "ledger+plan",
    )
    assert row.packages[0].tasks.complete == 1
    assert read.progress.document["worktrees"][0]["worktreeKey"] == "issue-9"


@pytest.mark.parametrize(
    ("progress", "state"),
    [
        (None, "absent"),  # the key is present but null
        ("corrupt", "invalid"),
        ([1, 2], "invalid"),
        ({"observedAt": "2026-12-03T12:00:05Z"}, "invalid"),  # no schemaVersion
        ({"schemaVersion": True}, "invalid"),
        (
            {"schemaVersion": 2, "observedAt": "2026-12-03T12:00:05Z"},
            "unsupported-version",
        ),
    ],
)
def test_a_bad_progress_object_sets_only_the_progress_fields(progress, state) -> None:
    plain = read_of()  # the same file without the key
    bad = read_of(progress)

    assert plain.progress_state == "absent" and plain.progress is None
    assert (bad.progress, bad.progress_state) == (None, state)
    assert dataclasses.replace(bad, progress_state=None) == dataclasses.replace(
        plain, progress_state=None
    )


def test_strings_are_sanitized_and_raw_keys_stay_apart_from_the_cleaned_labels() -> (
    None
):
    esc, osc = "\x1b[31m", "\x1b]0;title\x07"
    body = progress_doc("2026-12-03T12:00:05Z")
    first = dict(body["worktrees"][0])
    first.update(worktreeKey=f"wt{esc}", label=f"label{osc}text\n")
    second = dict(body["worktrees"][0])
    second.update(
        worktreeKey="wt", label="labeltext "
    )  # cleans to the same text as the first
    body["worktrees"] = [first, second]
    body["worktrees"][0]["packages"][0]["packageKey"] = f"pkg{esc}"

    read = read_of(body)

    rows = read.progress.worktrees
    assert (
        len(rows) == 2
    )  # two records are never merged because their cleaned text matches
    assert rows[0].worktree_key == sanitize(f"wt{esc}") == rows[1].worktree_key
    assert rows[0].label == sanitize(f"label{osc}text\n")
    assert rows[0].packages[0].package_key == sanitize(f"pkg{esc}")
    text = json.dumps(read.progress.document)
    assert (
        "\\u001b" not in text
        and "\\u0007" not in text
        and "\\n" not in text.replace("\\\\n", "")
    )


@pytest.mark.parametrize(
    ("observed", "generated", "state"),
    [
        (NOW + 31, NOW, "invalid"),
        (NOW + 29, NOW + 29, "ok"),
        (NOW, NOW + 31, "invalid"),  # generatedAt ahead while observedAt is fine
        (NOW, NOW + 30, "ok"),
        (NOW - 3600, NOW - 3600, "ok"),  # old is not ahead
    ],
)
def test_a_time_more_than_thirty_seconds_ahead_of_the_clock_is_invalid(
    observed, generated, state
) -> None:
    read = read_of(progress_doc(iso(observed), iso(generated)))
    assert read.progress_state == "ok"  # the reader is pure: no clock here

    progress, shown = view.progress_for_view(read, NOW)

    assert shown == state
    assert (progress is None) == (state == "invalid")


def test_a_time_that_is_not_a_time_is_invalid_and_a_skewed_read_draws_nothing() -> None:
    odd = read_of(progress_doc("yesterday"))
    assert view.progress_for_view(odd, NOW) == (None, "invalid")

    skewed = read_of(progress_doc(iso(NOW)))
    skewed = dataclasses.replace(
        skewed, collected_end=NOW + 120
    )  # the sweep read itself
    assert view.progress_for_view(skewed, NOW) == (None, "skewed")

    assert view.progress_for_view(None, NOW) == (None, None)
    assert view.progress_for_view(read_of(), NOW) == (None, "absent")


def put_progress(folder, observed, n, **kwargs) -> None:
    body = doc()
    body["progress"] = progress_doc(observed, **kwargs)
    put(folder, NAME, body, mtime_ns=1_000_000_000 * (10 + n))


def test_an_older_observed_at_never_shows_as_newer_within_one_session(
    tmp_path, fake_clock, argv_log
) -> None:
    base = fake_clock.wall()
    collector = sweep_collector(tmp_path, fake_clock, argv_log)
    put_progress(tmp_path, iso(base - 10), 1)
    first = collector.run_once().sweep
    assert first.progress_stale is False and first.progress.observed_at == iso(
        base - 10
    )

    put_progress(tmp_path, iso(base - 70), 2)  # a file whose observedAt is older
    second = collector.run_once().sweep
    assert second.progress_stale is True
    assert second.progress is first.progress  # the first object, unchanged
    assert second.progress.observed_at == iso(base - 10)  # it keeps its own age
    again = collector.run_once().sweep  # an unchanged file: the same retained object
    assert again is second

    put_progress(tmp_path, iso(base - 5), 3)  # a newer one is accepted
    third = collector.run_once().sweep
    assert third.progress_stale is False and third.progress.observed_at == iso(base - 5)


def test_a_document_that_is_not_believed_never_becomes_the_kept_object(
    tmp_path, fake_clock, argv_log
) -> None:
    base = fake_clock.wall()
    collector = sweep_collector(tmp_path, fake_clock, argv_log)
    put_progress(tmp_path, iso(base - 20), 1)
    first = collector.run_once().sweep

    put_progress(
        tmp_path, iso(base + 31), 2
    )  # 31 seconds ahead of the observer's clock
    future = collector.run_once().sweep
    assert future.progress_stale is False
    # the file's own collected.end is a fixed date, so give the read a sweep time near the clock
    unskewed = dataclasses.replace(future, collected_end=base - 5)
    assert view.progress_for_view(unskewed, base) == (None, "invalid")

    put_progress(
        tmp_path, iso(base - 10), 3
    )  # newer than the first, older than the future one
    later = collector.run_once().sweep
    assert later.progress_stale is False  # the future-dated object never won
    assert later.progress.observed_at == iso(base - 10) != first.progress.observed_at


def test_a_read_without_progress_keeps_the_session_object_for_the_next_read(
    tmp_path, fake_clock, argv_log
) -> None:
    base = fake_clock.wall()
    collector = sweep_collector(tmp_path, fake_clock, argv_log)
    put_progress(tmp_path, iso(base - 10), 1)
    first = collector.run_once().sweep
    put(tmp_path, NAME, doc(), mtime_ns=1_000_000_000 * 12)  # a file without the key
    assert collector.run_once().sweep.progress_state == "absent"

    put_progress(tmp_path, iso(base - 60), 3)
    assert collector.run_once().sweep.progress is first.progress
