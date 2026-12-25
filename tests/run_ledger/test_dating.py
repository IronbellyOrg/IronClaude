"""Dating a Run that Orca sends no time for (issue 1699): the 7-day cutoff needs a date."""

from __future__ import annotations

import json
from datetime import timedelta
from pathlib import Path

import pytest

from superclaude.cli.engine.clock import iso_utc
from superclaude.cli.sweep import ledger
from superclaude.cli.sweep.ledger import build_ledger, entry_recent

from .test_build import GEN, WT, FakeOrca, fixed_now, ok, rid

TEN_DAYS_AGO = iso_utc(GEN - timedelta(days=10))
NOW = iso_utc(GEN)
CTX = "ctx_0123456789ab"
LIVE_FIXTURE = (
    Path(__file__).parents[1] / "sweep/fixtures/live-worker-list-concise.json"
)


def concise_run(n: int) -> dict:
    return {"id": rid(n), "objective": f"run {n}"}


def concise_worker(outcome="succeeded", liveness="exited", dispatch=CTX) -> dict:
    row = {"dispatchId": dispatch, "state": "ready", "liveness": liveness}
    return row | ({"outcome": outcome} if outcome else {})


class Orca(FakeOrca):
    """Concise rows with no time, plus ``worker-show``; ``fail`` names verbs that exit 1."""

    def __init__(self, runs=(1,), workers=None, tasks=None, show=None, fail=()):
        super().__init__(
            [concise_run(n) for n in runs],
            tasks=tasks
            or {rid(n): [{"id": "task_1", "status": "ready"}] for n in runs},
            workers=workers or {rid(n): [[concise_worker()]] for n in runs},
        )
        self.show = {"dispatchedAt": TEN_DAYS_AGO} if show is None else show
        self.fail = fail

    def __call__(self, args):
        if args[1] in self.fail:
            self.calls.append(list(args))
            return 1, ""
        if args[1] == "worker-show":
            self.calls.append(list(args))
            return ok({"dispatch": self.show})
        return super().__call__(args)

    def verbs(self) -> list[str]:
        return [c[1] for c in self.calls]


def only(data: dict) -> dict:
    (entry,) = data["runs"]
    return entry


def build(fake, previous=None) -> dict:
    return build_ledger(fake, previous, fixed_now)


def test_a_first_sight_run_takes_the_time_of_its_newest_dispatch_and_is_left_out():
    entry = only(build(Orca()))
    assert entry["last_active_at"] == TEN_DAYS_AGO
    assert not entry_recent(entry, GEN)


def test_the_later_of_both_times_counts():
    later = iso_utc(GEN - timedelta(days=2))
    show = {"dispatchedAt": TEN_DAYS_AGO, "completedAt": later}
    assert only(build(Orca(show=show)))["last_active_at"] == later


def test_an_unchanged_run_keeps_its_date_without_a_second_show():
    first = build(Orca())
    second = Orca()
    assert only(build(second, first))["last_active_at"] == TEN_DAYS_AGO
    assert "worker-show" not in second.verbs()


def test_a_changed_task_or_worker_dates_the_run_now():
    first = build(Orca())
    changed = Orca(tasks={rid(1): [{"id": "task_1", "status": "blocked"}]})
    assert only(build(changed, first))["last_active_at"] == NOW
    finished = Orca(workers={rid(1): [[concise_worker("failed")]]})
    assert only(build(finished, first))["last_active_at"] == NOW


def test_a_live_worker_in_an_old_run_dates_it_now():
    fake = Orca(workers={rid(1): [[concise_worker("in_progress", "live")]]})
    entry = only(build(fake))
    assert entry["last_active_at"] == NOW
    assert entry["live_workers"] is True


def test_a_worker_orca_cannot_confirm_is_running_but_does_not_redate():
    fake = Orca(workers={rid(1): [[concise_worker("in_progress", "unverifiable")]]})
    entry = only(build(fake))
    assert entry["live_workers"] is True
    assert entry["last_active_at"] == TEN_DAYS_AGO


def test_the_captured_concise_live_row_is_read_as_live():
    rows = json.loads(LIVE_FIXTURE.read_text("utf-8"))["result"]["workers"]
    entry = only(build(Orca(workers={rid(1): [rows]})))
    assert entry["live_workers"] is True
    assert entry["last_active_at"] == NOW


def test_a_full_row_is_read_from_projection():
    full = {
        "dispatchId": CTX,
        "resource": {"worktreeId": WT["id"]},
        "projection": {"outcome": "in_progress", "liveness": {"verdict": "live"}},
    }
    assert only(build(Orca(workers={rid(1): [[full]]})))["live_workers"] is True


def test_a_failed_show_keeps_the_run():
    entry = only(build(Orca(fail=("worker-show",))))
    assert entry["last_active_at"] == NOW
    assert entry_recent(entry, GEN)


def test_a_run_that_came_back_is_dated_now():
    previous = {"dating": ledger.DATING, "generated_at": NOW, "runs": []}
    fake = Orca()
    assert only(build(fake, previous))["last_active_at"] == NOW
    assert "worker-show" not in fake.verbs()


def test_an_older_ledger_without_state_is_first_sight():
    previous = {"generated_at": NOW, "runs": [{"id": rid(1), "reasons": ["new"]}]}
    assert only(build(Orca(), previous))["last_active_at"] == TEN_DAYS_AGO


def test_a_failed_extra_worker_list_keeps_the_build_going():
    # the Run is held by its open Task, so its worker list is only read to date it
    first = build(Orca())
    entry = only(build(Orca(fail=("worker-list",)), first))
    assert entry["last_active_at"] == TEN_DAYS_AGO
    assert entry["state"] == only(first)["state"]
    assert only(build(Orca(fail=("worker-list",))))["last_active_at"] == NOW


def test_an_old_orca_time_with_a_live_worker_is_dated_now():
    fake = Orca(workers={rid(1): [[concise_worker("in_progress", "live")]]})
    fake.runs[0]["updated_at"] = "2026-11-01 10:00:00"
    entry = only(build(fake))
    assert entry["last_active_at"] == NOW
    assert "state" not in entry


@pytest.mark.parametrize("liveness", ["live", "unverifiable"])
def test_a_running_worker_in_a_run_with_a_recent_task_time_is_marked(liveness):
    recent = iso_utc(GEN - timedelta(days=2))
    fake = Orca(
        workers={rid(1): [[concise_worker("in_progress", liveness)]]},
        tasks={rid(1): [{"id": "task_1", "status": "ready", "created_at": recent}]},
    )
    entry = only(build(fake))
    assert entry["live_workers"] is True
    assert entry["last_active_at"] == (NOW if liveness == "live" else recent)
    assert "state" not in entry
    assert "worker-show" not in fake.verbs()
