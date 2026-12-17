"""The 7-day inactivity cutoff of the Run ledger (``entry_recent``, issue 1347)."""

from __future__ import annotations

from datetime import datetime, timedelta, timezone

import pytest

from superclaude.cli.sweep.ledger import entry_recent

NOW = datetime(2026, 12, 14, 12, 0, 0, tzinfo=timezone.utc)


def ago(days: float) -> str:
    return (NOW - timedelta(days=days)).strftime("%Y-%m-%dT%H:%M:%SZ")


def entry(
    last_active=None, reasons=("unfinished_task",), created=None, **extra
) -> dict:
    row = {"id": "run_aaaaaaaaaaaa", "reasons": list(reasons), **extra}
    if created is not None:
        row["created_at"] = created
    if last_active is not None:
        row["last_active_at"] = last_active
    return row


def test_a_run_created_30_days_ago_and_last_active_5_days_ago_stays():
    assert entry_recent(entry(ago(5), created=ago(30)), NOW) is True


def test_a_run_created_15_days_ago_and_last_active_10_days_ago_drops():
    assert entry_recent(entry(ago(10), created=ago(15)), NOW) is False


def test_an_entry_exactly_7_days_old_stays_and_one_second_older_drops():
    assert entry_recent(entry(ago(7)), NOW) is True
    assert (
        entry_recent(entry((NOW - timedelta(days=7, seconds=1)).isoformat()), NOW)
        is False
    )


@pytest.mark.parametrize("reason", ["live_worktree", "hook_added"])
def test_a_live_worktree_or_hook_added_run_stays_however_idle(reason):
    assert entry_recent(entry(ago(30), reasons=[reason]), NOW) is True
    assert (
        entry_recent(entry(ago(30), reasons=["unfinished_task", reason]), NOW) is True
    )


@pytest.mark.parametrize(
    ("stale_flag", "kept"), [(True, False), (False, True), (None, True)]
)
def test_an_entry_without_last_active_follows_stale_open_tasks_only(stale_flag, kept):
    assert entry_recent(entry(stale_open_tasks_only=stale_flag), NOW) is kept
    assert (
        entry_recent({"id": "run_a", "reasons": ["new"]}, NOW) is True
    )  # no flag at all


@pytest.mark.parametrize("bad", ["not a time", "", 12, ["x"]])
def test_an_unparseable_last_active_is_treated_as_absent(bad):
    row = entry(stale_open_tasks_only=True)
    row["last_active_at"] = bad
    assert entry_recent(row, NOW) is False
    row["stale_open_tasks_only"] = False
    assert entry_recent(row, NOW) is True


def test_a_future_last_active_stays_and_a_non_dict_entry_is_kept():
    assert entry_recent(entry((NOW + timedelta(days=2)).isoformat()), NOW) is True
    assert entry_recent("run_aaaaaaaaaaaa", NOW) is True
    assert entry_recent(None, NOW) is True


def test_an_entry_held_in_by_an_unfinished_task_has_no_live_worktree_reason_and_follows_the_age():
    """`build_ledger` fetches workers only for Runs not already in by a Task or `new`, so such an
    entry has reasons ["unfinished_task"] and `live_worktree_ids` [] even when workers are live
    (finding F-17 of the plan review); the 7-day rule applies to it as to any other entry."""
    row = entry(ago(9), reasons=["unfinished_task"], live_worktree_ids=[])
    assert entry_recent(row, NOW) is False


def test_source_line_is_unchanged_without_a_count_and_names_the_idle_runs_with_one():
    from superclaude.cli.sweep.ledger import source_line

    data = {"generated_at": "2026-12-14T11:50:00Z"}
    base = "Run ids from the Run ledger built 2026-12-14T11:50:00Z"
    assert source_line(data, NOW) == base
    assert source_line(data, NOW, 0) == base
    assert source_line(data, NOW, 11) == base + " . 11 Runs idle over 7 days left out"


def test_source_line_does_not_raise_when_generated_at_does_not_parse():
    from superclaude.cli.sweep.ledger import source_line

    text = source_line({"generated_at": "garbage"}, NOW, 2)
    assert (
        text
        == "Run ids from the Run ledger built garbage . 2 Runs idle over 7 days left out"
    )
