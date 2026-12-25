"""The pending wake and its delivery (issue 1347, Task 8; design-spec.md sections 8.1 to 8.4).

Real files are driven through ``pending.tick`` with an injected sender (a recorder that answers from a
script) and an injectable writer, so a test can stop the run at any write or any send. Time is a plain
string and no clock is read.
"""

from __future__ import annotations

import copy
import json
from dataclasses import replace
from datetime import datetime, timedelta, timezone
from pathlib import Path

import pytest

from superclaude.cli.coord_watch import pending, state
from superclaude.cli.coord_watch.changes import BOOTSTRAP_LINES, HEALTH_LIMIT
from superclaude.cli.coord_watch.observation import Observation, Row, Unusable
from superclaude.cli.coord_watch.pending import (
    ACCEPTED,
    OBLIGATION_BOUND,
    REFUSED,
    SEND_REFUSED,
    SEND_UNCERTAIN,
    STATE_INVALID,
    UNCERTAIN,
    tick,
)

T0 = datetime(2026, 12, 14, 10, 0, 0, tzinfo=timezone.utc)
RUN = "run_aaaaaaaaaaaa"


def at(seconds: int) -> str:
    return (T0 + timedelta(seconds=seconds)).strftime("%Y-%m-%dT%H:%M:%SZ")


def row(row_id, *, cls="finished", kind=None, rule="running"):
    return Row(
        row_id=row_id,
        class_name=cls,
        waiting_kind=kind,
        rule=rule,
        policy=None,
        person_started=False,
        result=None,
        notes=(),
        unread=False,
    )


def obs(seconds, *rows, complete=True):
    return Observation(
        observed_at=at(seconds),
        run=RUN,
        window="6h",
        rows={r.row_id: r for r in rows},
        complete=complete,
    )


class Crash(Exception):
    """Stands for a process that dies at that point."""


class Sender:
    """Records every send and answers from a script (accepted once the script is used up)."""

    def __init__(self, *results, crash_before=None, crash_after=None):
        self.results = list(results)
        self.calls: list[tuple[str, str, dict]] = []
        self.crash_before = crash_before
        self.crash_after = crash_after

    def __call__(self, subject, body, payload):
        n = len(self.calls) + 1
        if self.crash_before == n:
            raise Crash
        self.calls.append((subject, body, copy.deepcopy(payload)))
        if self.crash_after == n:
            raise Crash
        return self.results.pop(0) if self.results else ACCEPTED


class Saver:
    """The real writer, counted; it can die before or after the n-th write."""

    def __init__(self, crash_before=None, crash_after=None, fail=None):
        self.writes = 0
        self.crash_before = crash_before
        self.crash_after = crash_after
        self.fail = fail

    def __call__(self, state_dir, value):
        self.writes += 1
        if self.fail == self.writes:
            raise OSError("disk full")
        if self.crash_before == self.writes:
            raise Crash
        state.save(state_dir, value)
        if self.crash_after == self.writes:
            raise Crash


@pytest.fixture
def folder(tmp_path):
    path = tmp_path / "state"
    path.mkdir()
    return path


@pytest.fixture
def root(tmp_path):
    return tmp_path / "root"


def stored(folder) -> state.WatchState:
    loaded = state.load(folder)
    assert loaded.status == "ok"
    return loaded.state


def seed(folder, root, *rows):
    """Seed a quiet state (no decision among the rows, so nothing may be sent)."""
    quiet = Sender()
    result = tick(folder, root, obs(0, *rows), send=quiet, now=at(0))
    assert quiet.calls == [] and result.outcome is None
    return stored(folder)


# --- the first tick and the quiet tick --------------------------------------------------------------


def test_a_first_complete_tick_without_decisions_seeds_and_sends_nothing(folder, root):
    s = seed(folder, root, row("orca:d1"))

    assert s.seeded and "orca:d1" in s.baseline
    assert s.pending is None and s.seq == 0


def test_a_first_tick_with_an_outstanding_decision_seeds_and_sends_nothing(
    folder, root
):
    """Issue 989 (FR-027): the first-seed decision bootstrap is muted; `asks outstanding` shows it."""
    send = Sender()

    result = tick(
        folder,
        root,
        obs(0, row("orca:d1"), row("orca:d2", kind="a", cls="waiting")),
        send=send,
        now=at(0),
    )

    assert send.calls == [] and result.outcome is None
    s = stored(folder)
    assert (
        s.pending is None and s.seq == 0 and set(s.baseline) == {"orca:d1", "orca:d2"}
    )


def test_an_incomplete_first_tick_seeds_nothing_sends_nothing_and_writes_no_file(
    folder, root
):
    send = Sender()

    result = tick(
        folder,
        root,
        obs(0, row("orca:d1", kind="a"), complete=False),
        send=send,
        now=at(0),
    )

    # nothing is seeded, but the tick says why, so a host whose scans never complete is not "healthy"
    assert result.outcome == pending.NOT_SEEDED and send.calls == []
    assert not (folder / state.STATE_NAME).exists()


def test_an_unusable_first_tick_is_not_named_not_seeded(folder, root):
    result = tick(
        folder, root, Unusable("input_unusable", "bad"), send=Sender(), now=at(0)
    )

    assert result.outcome is None  # the module reports input_unusable for it
    assert not (folder / state.STATE_NAME).exists()


def test_the_first_complete_tick_after_incomplete_ones_seeds_and_is_no_longer_named(
    folder, root
):
    first = tick(
        folder, root, obs(0, row("orca:d1"), complete=False), send=Sender(), now=at(0)
    )
    second = tick(folder, root, obs(300, row("orca:d1")), send=Sender(), now=at(300))

    assert first.outcome == pending.NOT_SEEDED and second.outcome is None
    assert stored(folder).seeded is True


def test_a_not_seeded_tick_without_a_known_run_counts_nothing(folder, root):
    """No coordinator Run means no notice can go: the tick is not counted (the start-up health read sees it)."""
    send = Sender()
    for n in range(4):
        no_run = replace(obs(n, row("orca:d1"), complete=False), run="")
        result = tick(folder, root, no_run, send=send, now=at(n))
        assert result.outcome == pending.NOT_SEEDED

    assert send.calls == [] and not (folder / pending.FAULT_NAME).exists()


def test_a_quiet_unchanged_tick_does_not_write(folder, root):
    seed(folder, root, row("orca:d1"))
    before = (folder / state.STATE_NAME).read_bytes()
    save = Saver()

    tick(folder, root, obs(300, row("orca:d1")), send=Sender(), now=at(300), save=save)

    assert save.writes == 0
    assert (folder / state.STATE_NAME).read_bytes() == before


# --- an accepted send --------------------------------------------------------------------------------


def test_an_accepted_send_moves_the_baseline_and_counts_up_the_sequence(folder, root):
    seed(folder, root, row("orca:d1"))
    send = Sender()

    result = tick(
        folder, root, obs(300, row("orca:d1"), row("orca:d2")), send=send, now=at(300)
    )

    (subject, body, payload) = send.calls[0]
    assert result.outcome is None and result.event_id == payload["event_id"]
    assert len(payload["event_id"]) == 16 and subject.endswith(payload["event_id"])
    assert body.splitlines()[0] == f"[SWEEP-CHANGE] {payload['event_id']}"
    assert payload["source"] == "coord-watch" and payload["run"] == RUN
    assert payload["seq"] == 0 and payload["epoch"] == 1
    assert payload["coverage"] == {"complete": True}
    s = stored(folder)
    assert "orca:d2" in s.baseline and s.seq == 1
    assert s.pending is None and s.obligations == [] and s.send_refusals == 0


def test_the_event_id_is_the_same_for_the_same_content(folder, root):
    a = pending.event_id("r", RUN, 1, 0, [{"kind": "new_row", "row_id": "x"}])
    b = pending.event_id("r", RUN, 1, 0, [{"kind": "new_row", "row_id": "x"}])
    c = pending.event_id("r", RUN, 1, 1, [{"kind": "new_row", "row_id": "x"}])

    assert a == b and a != c and len(a) == 16


def test_a_long_event_is_capped_at_twenty_lines_and_then_says_how_many_more(
    folder, root
):
    seed(folder, root, row("orca:base"))
    rows = [row("orca:base"), *[row(f"orca:n{i:02d}") for i in range(30)]]
    send = Sender()

    tick(folder, root, obs(300, *rows), send=send, now=at(300))

    lines = send.calls[0][1].splitlines()
    assert len(lines) == 1 + BOOTSTRAP_LINES + 1
    assert lines[-1] == "and 10 more"
    assert len(send.calls[0][2]["changes"]) == 30  # the payload keeps every change


# --- state (a) before the send --------------------------------------------------------------------------


def test_a_failed_state_write_means_nothing_is_sent(folder, root):
    seed(folder, root, row("orca:d1"))
    send = Sender()

    with pytest.raises(OSError):
        tick(
            folder,
            root,
            obs(300, row("orca:d1"), row("orca:d2")),
            send=send,
            now=at(300),
            save=Saver(fail=1),
        )

    assert send.calls == []
    assert stored(folder).pending is None


def test_state_a_is_on_disk_when_the_send_is_made(folder, root):
    seed(folder, root, row("orca:d1"))
    seen = []

    def send(subject, body, payload):
        seen.append(stored(folder).pending)
        return ACCEPTED

    tick(folder, root, obs(300, row("orca:d1"), row("orca:d2")), send=send, now=at(300))

    assert (
        seen[0] is not None and seen[0]["payload"]["changes"][0]["row_id"] == "orca:d2"
    )


# --- refused and uncertain sends --------------------------------------------------------------------


def test_a_refused_send_keeps_the_slot_and_two_in_a_row_give_send_refused(folder, root):
    seed(folder, root, row("orca:d1"))
    send = Sender(REFUSED, REFUSED, ACCEPTED)
    both = obs(300, row("orca:d1"), row("orca:d2"))

    first = tick(folder, root, both, send=send, now=at(300))
    after_first = stored(folder)
    second = tick(folder, root, both, send=send, now=at(600))
    third = tick(folder, root, both, send=send, now=at(900))

    assert first.outcome is None
    assert after_first.pending["attempts"] == 1 and after_first.send_refusals == 1
    assert second.outcome == SEND_REFUSED and stored(folder).seq == 1
    assert third.outcome is None
    ids = {c[2]["event_id"] for c in send.calls}
    assert len(ids) == 1 and len(send.calls) == 3  # the same event every time
    s = stored(folder)
    assert s.pending is None and s.send_refusals == 0 and "orca:d2" in s.baseline


def test_an_uncertain_send_keeps_the_slot_and_the_resend_says_a_duplicate_is_possible(
    folder, root
):
    seed(folder, root, row("orca:d1"))
    send = Sender(UNCERTAIN, ACCEPTED)
    both = obs(300, row("orca:d1"), row("orca:d2"))

    first = tick(folder, root, both, send=send, now=at(300))
    kept = stored(folder).pending
    second = tick(folder, root, both, send=send, now=at(600))

    assert first.outcome == SEND_UNCERTAIN
    assert kept["duplicate_possible"] is True
    assert (
        "duplicate_possible" not in kept["payload"]
    )  # the stored payload is immutable
    assert "duplicate_possible" not in send.calls[0][2]
    assert send.calls[1][2]["duplicate_possible"] is True
    assert send.calls[1][2]["event_id"] == send.calls[0][2]["event_id"]
    assert second.outcome is None and stored(folder).pending is None


def test_an_answer_that_is_neither_accepted_nor_refused_counts_as_uncertain(
    folder, root
):
    seed(folder, root, row("orca:d1"))

    result = tick(
        folder,
        root,
        obs(300, row("orca:d1"), row("orca:d2")),
        send=Sender("garbage"),
        now=at(300),
    )

    assert result.outcome == SEND_UNCERTAIN
    assert stored(folder).pending["duplicate_possible"] is True


def test_an_accepted_resend_delivers_the_old_event_and_the_new_fact_waits_for_the_next_tick(
    folder, root
):
    seed(folder, root, row("orca:d1"))
    send = Sender(REFUSED, ACCEPTED, ACCEPTED)

    tick(folder, root, obs(300, row("orca:d1"), row("orca:d2")), send=send, now=at(300))
    tick(
        folder,
        root,
        obs(600, row("orca:d1"), row("orca:d2"), row("orca:d3")),
        send=send,
        now=at(600),
    )

    # the second tick resent the old event first; it was accepted, so d3 was not in it
    assert [c["row_id"] for c in send.calls[1][2]["changes"]] == ["orca:d2"]
    assert set(stored(folder).baseline) == {"orca:d1", "orca:d2"}

    tick(
        folder,
        root,
        obs(900, row("orca:d1"), row("orca:d2"), row("orca:d3")),
        send=send,
        now=at(900),
    )

    assert [c["row_id"] for c in send.calls[2][2]["changes"]] == ["orca:d3"]
    assert "orca:d3" in stored(folder).baseline


def test_an_accepted_resend_keeps_a_silent_workers_reply_recorded_without_a_wake(
    folder, root
):
    """Issue 1699: the older event's snapshot still says silent, so accepting it must not undo the
    reply recorded since, or the next silence is never announced."""
    silent = row("orca:w", cls="live but silent", rule="silent")
    replying = row("orca:w", cls="working", rule="working")
    other = row("orca:d2")
    seed(folder, root, silent)
    down = Sender(*[UNCERTAIN] * 3)

    # an event about another row that cannot be sent, then the reply, confirmed two ticks later
    tick(folder, root, obs(300, silent, other), send=down, now=at(300))
    for seconds in (900, 1500):
        tick(folder, root, obs(seconds, replying, other), send=down, now=at(seconds))
    assert stored(folder).baseline["orca:w"]["class"] == "working"

    up = Sender()
    tick(folder, root, obs(2100, replying, other), send=up, now=at(2100))
    assert [c["row_id"] for c in up.calls[0][2]["changes"]] == ["orca:d2"]
    assert stored(folder).baseline["orca:w"]["class"] == "working"

    for seconds in (2700, 3300):
        tick(folder, root, obs(seconds, silent, other), send=up, now=at(seconds))

    assert [c["row_id"] for c in up.calls[-1][2]["changes"]] == ["orca:w"]
    assert up.calls[-1][2]["changes"][0]["to"]["class"] == "live but silent"


# --- replacement and obligations ---------------------------------------------------------------------


def test_new_changes_before_a_successful_send_replace_the_slot_and_name_the_old_id(
    folder, root
):
    seed(folder, root, row("orca:d1"))
    send = Sender(UNCERTAIN, REFUSED, ACCEPTED)
    base = [row("orca:d1"), row("orca:d2")]

    tick(folder, root, obs(300, *base), send=send, now=at(300))
    old = send.calls[0][2]["event_id"]
    tick(folder, root, obs(600, *base, row("orca:d3")), send=send, now=at(600))
    replaced = stored(folder).pending
    tick(folder, root, obs(900, *base, row("orca:d3")), send=send, now=at(900))

    assert replaced["supersedes"] == old and replaced["event_id"] != old
    final = send.calls[-1][2]
    assert final["supersedes"] == old
    assert final["duplicate_possible"] is True  # the old event may already be stored
    assert [c["row_id"] for c in final["changes"]] == ["orca:d2", "orca:d3"]
    s = stored(folder)
    assert s.pending is None and {"orca:d2", "orca:d3"} <= set(s.baseline)
    assert s.obligations == []


def test_a_positive_fact_the_new_list_no_longer_holds_stays_until_a_send_carries_it(
    folder, root
):
    seed(folder, root, row("orca:d1"))
    send = Sender(REFUSED, REFUSED, ACCEPTED)

    tick(folder, root, obs(300, row("orca:d1"), row("orca:d2")), send=send, now=at(300))
    old = send.calls[0][2]["event_id"]
    # d2 is gone again before any send was accepted, and d4 is new: the slot is replaced,
    # but d2's arrival is still owed
    gone = obs(600, row("orca:d1"), row("orca:d4"))
    tick(folder, root, gone, send=send, now=at(600))
    kept = stored(folder)
    assert [c["row_id"] for c in kept.obligations] == ["orca:d2"]
    assert kept.pending["supersedes"] == old

    tick(folder, root, gone, send=send, now=at(900))

    carried = send.calls[-1][2]
    assert sorted((c["kind"], c["row_id"]) for c in carried["changes"]) == [
        ("new_row", "orca:d2"),
        ("new_row", "orca:d4"),
    ]
    assert stored(folder).obligations == []


def test_when_the_new_list_is_the_old_list_the_slot_stays_exactly_as_written(
    folder, root
):
    seed(folder, root, row("orca:d1"))
    send = Sender(REFUSED, REFUSED)

    tick(folder, root, obs(300, row("orca:d1"), row("orca:d2")), send=send, now=at(300))
    first = stored(folder).pending
    tick(folder, root, obs(600, row("orca:d1")), send=send, now=at(600))
    second = stored(folder).pending

    # d2 vanished, but the slot already carries its arrival: same event, same payload
    assert (
        second["event_id"] == first["event_id"]
        and second["payload"] == first["payload"]
    )
    assert second["attempts"] == 2 and second["supersedes"] is None


def test_a_removal_kept_in_a_combined_event_also_leaves_the_delivered_baseline(
    folder, root
):
    """Review of PR 1358: accepting a combined event that carries row_gone must drop the row."""
    seed(folder, root, row("orca:base"), row("orca:x"))
    send = Sender(REFUSED, REFUSED, ACCEPTED)
    gone = [row("orca:base")]

    tick(
        folder, root, obs(300, *gone), send=send, now=at(300)
    )  # the row is missing: a candidate
    tick(
        folder, root, obs(540, *gone), send=send, now=at(540)
    )  # confirmed: row_gone, refused
    first = send.calls[0][2]
    assert [c["kind"] for c in first["changes"]] == ["row_gone"]
    # a new row appears before the retry succeeds: the resend is refused, the event is replaced
    tick(folder, root, obs(600, *gone, row("orca:y")), send=send, now=at(600))
    combined = stored(folder).pending
    assert sorted(c["kind"] for c in combined["changes"]) == ["new_row", "row_gone"]
    assert "orca:x" not in combined["snapshot"] and "orca:y" in combined["snapshot"]

    tick(
        folder, root, obs(900, *gone, row("orca:y")), send=send, now=at(900)
    )  # accepted

    after = stored(folder)
    assert after.pending is None and "orca:x" not in after.baseline
    assert set(after.baseline) == {"orca:base", "orca:y"}
    # and the same removal is never announced again, however many complete scans follow
    quiet = Sender()
    for seconds in (1200, 1500, 1800):
        tick(
            folder,
            root,
            obs(seconds, *gone, row("orca:y")),
            send=quiet,
            now=at(seconds),
        )
    assert quiet.calls == []


def test_a_removed_row_that_comes_back_is_announced_as_new_after_the_removal_is_delivered(
    folder, root
):
    """Review of PR 1358 (Augment): the removal is delivered, then the row's return is a new row."""
    seed(folder, root, row("orca:base"), row("orca:x"))
    send = Sender(REFUSED, REFUSED, ACCEPTED, ACCEPTED)
    gone = [row("orca:base")]

    tick(folder, root, obs(300, *gone), send=send, now=at(300))
    tick(
        folder, root, obs(540, *gone), send=send, now=at(540)
    )  # row_gone confirmed, refused
    # the row is back and a new row appears: the resend is refused, the event is replaced
    tick(
        folder,
        root,
        obs(600, *gone, row("orca:x"), row("orca:y")),
        send=send,
        now=at(600),
    )
    assert "orca:x" not in stored(folder).pending["snapshot"]

    tick(
        folder,
        root,
        obs(900, *gone, row("orca:x"), row("orca:y")),
        send=send,
        now=at(900),
    )
    assert (
        "orca:x" not in stored(folder).baseline
    )  # the removal was delivered with the event

    tick(
        folder,
        root,
        obs(1200, *gone, row("orca:x"), row("orca:y")),
        send=send,
        now=at(1200),
    )

    kinds = [(c["kind"], c["row_id"]) for c in send.calls[-1][2]["changes"]]
    assert kinds == [
        ("new_row", "orca:x")
    ]  # the return is announced once, as a new row
    assert "orca:x" in stored(folder).baseline


def test_a_result_change_kept_in_a_combined_event_keeps_its_new_result_in_the_baseline(
    folder, root
):
    """Review of PR 1358 (Codex): accepting the combined event must not restore the old result."""
    seed(folder, root, row("orca:base"), row("orca:r"))
    send = Sender(REFUSED, REFUSED, ACCEPTED)
    changed = replace(row("orca:r"), result="done")

    tick(folder, root, obs(300, row("orca:base"), changed), send=send, now=at(300))
    tick(
        folder, root, obs(540, row("orca:base"), changed), send=send, now=at(540)
    )  # confirmed
    assert [c["kind"] for c in send.calls[0][2]["changes"]] == ["result_changed"]
    scan = obs(600, row("orca:base"), changed, row("orca:q"))
    tick(folder, root, scan, send=send, now=at(600))  # a new row: the event is replaced
    combined = stored(folder).pending
    assert sorted(c["kind"] for c in combined["changes"]) == [
        "new_row",
        "result_changed",
    ]
    assert combined["snapshot"]["orca:r"]["result"] == "done"

    tick(
        folder,
        root,
        obs(900, row("orca:base"), changed, row("orca:q")),
        send=send,
        now=at(900),
    )

    after = stored(folder)
    assert after.pending is None and after.baseline["orca:r"]["result"] == "done"
    quiet = Sender()  # and the same result change is not announced a second time
    for seconds in (1200, 1500, 1800):
        scan = obs(seconds, row("orca:base"), changed, row("orca:q"))
        tick(folder, root, scan, send=quiet, now=at(seconds))
    assert quiet.calls == []


def test_a_row_entering_the_decision_set_sends_nothing_and_its_class_change_is_still_sent_once(
    folder, root
):
    """Issue 989 (FR-027): the new_decision of the old PR 1358 test is muted; the class change is not."""
    seed(folder, root, row("orca:base"), row("orca:r"))
    send = Sender(REFUSED, ACCEPTED)
    base = row("orca:base")
    waiting = row("orca:r", cls="waiting", kind="a")
    idle = row("orca:r", cls="idle")

    entered = tick(folder, root, obs(300, base, waiting), send=send, now=at(300))
    assert send.calls == [] and entered.outcome is None  # no new_decision wake
    assert stored(folder).baseline["orca:r"]["waiting_kind"] == "a"
    tick(
        folder, root, obs(600, base, idle), send=send, now=at(600)
    )  # a class candidate
    tick(
        folder, root, obs(840, base, idle), send=send, now=at(840)
    )  # confirmed, refused
    assert [c["kind"] for c in send.calls[0][2]["changes"]] == ["class_changed"]
    assert send.calls[0][2]["changes"][0]["from"] == {
        "class": "waiting",
        "waiting_kind": "a",
    }

    tick(folder, root, obs(1140, base, idle), send=send, now=at(1140))  # accepted

    after = stored(folder).baseline["orca:r"]
    assert (after["class"], after["waiting_kind"]) == ("idle", None)
    quiet = Sender()
    for seconds in (1440, 1740, 2040):
        tick(folder, root, obs(seconds, base, idle), send=quiet, now=at(seconds))
    assert quiet.calls == []  # the class change is not announced a second time


def test_a_row_entering_the_decision_set_after_a_kept_result_change_is_never_announced(
    folder, root
):
    """Issue 989 (FR-027): the new_decision of the old PR 1358 test is muted; the kept result change is not."""
    seed(folder, root, row("orca:base"), row("orca:r"))
    send = Sender(REFUSED, REFUSED, ACCEPTED)
    base = row("orca:base")
    done = replace(row("orca:r"), result="done")
    waiting_failed = replace(row("orca:r", cls="waiting", kind="a"), result="failed")

    tick(folder, root, obs(300, base, done), send=send, now=at(300))
    tick(
        folder, root, obs(540, base, done), send=send, now=at(540)
    )  # result done, refused
    tick(
        folder, root, obs(600, base, waiting_failed), send=send, now=at(600)
    )  # enters the decision set: muted, the kept event is resent and refused
    kept = stored(folder).pending
    assert [c["kind"] for c in kept["changes"]] == ["result_changed"]
    assert all(
        c["kind"] != "new_decision" for call in send.calls for c in call[2]["changes"]
    )

    tick(
        folder, root, obs(900, base, waiting_failed), send=send, now=at(900)
    )  # accepted
    tick(
        folder, root, obs(1200, base, waiting_failed), send=send, now=at(1200)
    )  # the row is adopted silently

    after = stored(folder).baseline["orca:r"]
    assert (after["result"], after["class"], after["waiting_kind"]) == (
        "failed",
        "waiting",
        "a",
    )
    quiet = Sender()
    for seconds in (1200, 1500, 1800):
        tick(
            folder,
            root,
            obs(seconds, base, waiting_failed),
            send=quiet,
            now=at(seconds),
        )
    assert quiet.calls == []


def test_a_fresh_change_that_also_sets_the_result_wins_over_the_kept_result_change(
    folder, root
):
    """Review of PR 1358 (Codex, round 5): the newer result must not be overwritten by the kept one."""
    seed(folder, root, row("orca:base"), row("orca:r"))
    send = Sender(REFUSED, REFUSED, REFUSED, ACCEPTED)
    base = row("orca:base")
    done = replace(row("orca:r"), result="done")
    idle_failed = replace(row("orca:r", cls="idle"), result="failed")

    tick(folder, root, obs(300, base, done), send=send, now=at(300))
    tick(
        folder, root, obs(540, base, done), send=send, now=at(540)
    )  # result done, refused
    tick(folder, root, obs(600, base, idle_failed), send=send, now=at(600))  # candidate
    tick(folder, root, obs(840, base, idle_failed), send=send, now=at(840))  # confirmed
    combined = stored(folder).pending
    kinds = sorted(c["kind"] for c in combined["changes"])
    assert kinds == ["class_changed", "result_changed"]
    fresh = next(c for c in combined["changes"] if c["kind"] == "class_changed")
    assert fresh["to"] == {"class": "idle", "result": "failed"}
    assert combined["snapshot"]["orca:r"]["result"] == "failed"
    assert combined["snapshot"]["orca:r"]["class"] == "idle"

    tick(
        folder, root, obs(1140, base, idle_failed), send=send, now=at(1140)
    )  # accepted

    after = stored(folder).baseline["orca:r"]
    assert (after["class"], after["result"]) == ("idle", "failed")
    quiet = Sender()
    for seconds in (1440, 1740, 2040):
        tick(folder, root, obs(seconds, base, idle_failed), send=quiet, now=at(seconds))
    assert quiet.calls == []  # the failed result is not announced a second time


def test_a_kept_result_change_and_a_fresh_class_change_of_one_row_both_reach_the_baseline(
    folder, root
):
    """Review of PR 1358 (Augment, round 3): the kept result must not discard the fresh class."""
    seed(folder, root, row("orca:base"), row("orca:r"))
    send = Sender(REFUSED, REFUSED, REFUSED, ACCEPTED)
    done = replace(row("orca:r"), result="done")
    idle_done = replace(row("orca:r", cls="idle"), result="done")
    base = row("orca:base")

    tick(folder, root, obs(300, base, done), send=send, now=at(300))
    tick(
        folder, root, obs(540, base, done), send=send, now=at(540)
    )  # result_changed, refused
    tick(
        folder, root, obs(600, base, idle_done), send=send, now=at(600)
    )  # a class candidate starts
    tick(
        folder, root, obs(840, base, idle_done), send=send, now=at(840)
    )  # class_changed confirmed
    combined = stored(folder).pending
    assert sorted(c["kind"] for c in combined["changes"]) == [
        "class_changed",
        "result_changed",
    ]
    assert combined["snapshot"]["orca:r"]["class"] == "idle"
    assert combined["snapshot"]["orca:r"]["result"] == "done"

    tick(folder, root, obs(1140, base, idle_done), send=send, now=at(1140))  # accepted

    after = stored(folder).baseline["orca:r"]
    assert (after["class"], after["result"]) == ("idle", "done")
    quiet = Sender()
    for seconds in (1440, 1740, 2040):
        tick(folder, root, obs(seconds, base, idle_done), send=quiet, now=at(seconds))
    assert quiet.calls == []  # neither change is announced a second time


def test_a_kept_result_change_does_not_bring_back_a_row_whose_removal_the_event_carries(
    folder, root
):
    """Review of PR 1358 (Codex, round 3): removals are applied after the field updates."""
    seed(folder, root, row("orca:base"), row("orca:r"))
    send = Sender(REFUSED, REFUSED, REFUSED, ACCEPTED)
    done = replace(row("orca:r"), result="done")
    base = row("orca:base")

    tick(folder, root, obs(300, base, done), send=send, now=at(300))
    tick(
        folder, root, obs(540, base, done), send=send, now=at(540)
    )  # result_changed, refused
    tick(
        folder, root, obs(600, base), send=send, now=at(600)
    )  # the row is gone: a candidate
    tick(
        folder, root, obs(840, base), send=send, now=at(840)
    )  # row_gone confirmed, event replaced
    combined = stored(folder).pending
    assert sorted(c["kind"] for c in combined["changes"]) == [
        "result_changed",
        "row_gone",
    ]
    assert "orca:r" not in combined["snapshot"]

    tick(folder, root, obs(1140, base), send=send, now=at(1140))  # accepted

    assert "orca:r" not in stored(folder).baseline
    quiet = Sender()
    for seconds in (1440, 1740, 2040):
        tick(folder, root, obs(seconds, base), send=quiet, now=at(seconds))
    assert quiet.calls == []  # the removal is not announced a second time


def test_a_kept_new_row_keeps_the_announcement_record_of_a_row_that_went_back_into_a_terminal_ask(
    folder, root
):
    """Review of PR 1358 (Codex, round 4): the row is announced once, however the event is replaced."""
    seed(folder, root, row("orca:base"))
    send = Sender(REFUSED, REFUSED, ACCEPTED)
    base = row("orca:base")
    asking = row("orca:r", rule="terminal_ask")
    running = row("orca:r")

    tick(
        folder, root, obs(300, base, asking), send=Sender(), now=at(300)
    )  # first seen in an ask
    assert (
        stored(folder).baseline["orca:r"]["entered_in_ask"] is True
    )  # kept back, not announced
    tick(
        folder, root, obs(600, base, running), send=send, now=at(600)
    )  # left it: new_row, refused
    assert [c["kind"] for c in send.calls[0][2]["changes"]] == ["new_row"]
    # back in the ask, and another new row: the resend is refused and the event is replaced
    tick(folder, root, obs(900, base, asking, row("orca:q")), send=send, now=at(900))
    combined = stored(folder).pending
    assert sorted(c["row_id"] for c in combined["changes"]) == ["orca:q", "orca:r"]
    assert (
        combined["snapshot"]["orca:r"]["entered_in_ask"] is False
    )  # the announced record

    tick(
        folder, root, obs(1200, base, asking, row("orca:q")), send=send, now=at(1200)
    )  # accepted

    assert stored(folder).baseline["orca:r"]["entered_in_ask"] is False
    quiet = (
        Sender()
    )  # leaving the ask again announces nothing: the row was announced once
    tick(
        folder, root, obs(1500, base, running, row("orca:q")), send=quiet, now=at(1500)
    )
    tick(
        folder, root, obs(1800, base, running, row("orca:q")), send=quiet, now=at(1800)
    )
    assert quiet.calls == []


def test_a_class_change_is_not_kept_as_an_obligation():
    old = {
        "changes": [
            {"kind": "class_changed", "row_id": "a", "from": "working", "to": "idle"},
            {"kind": "new_row", "row_id": "b", "from": None, "to": "working"},
        ]
    }

    kept = pending._obligations(old, [], [])

    assert [(c["kind"], c["row_id"]) for c in kept] == [("new_row", "b")]


def test_at_the_obligation_bound_the_watcher_degrades_and_drops_nothing(folder, root):
    seed(folder, root, row("orca:base"))
    many = [row(f"orca:n{i:03d}") for i in range(OBLIGATION_BOUND)]
    send = Sender(REFUSED, REFUSED)

    tick(folder, root, obs(300, row("orca:base"), *many), send=send, now=at(300))
    tick(folder, root, obs(600, row("orca:base")), send=send, now=at(600))

    s = stored(folder)
    kinds = [c["kind"] for c in s.pending["changes"]]
    assert s.degraded is True
    assert kinds.count("new_row") == OBLIGATION_BOUND and "watch_degraded" in kinds
    assert len(s.obligations) == OBLIGATION_BOUND


def test_at_the_bound_more_failed_sends_add_no_second_watch_degraded_and_no_recovered(
    folder, root
):
    seed(folder, root, row("orca:base"))
    many = [row(f"orca:n{i:03d}") for i in range(OBLIGATION_BOUND)]
    send = Sender(REFUSED, REFUSED, REFUSED, REFUSED)
    tick(folder, root, obs(300, row("orca:base"), *many), send=send, now=at(300))
    tick(folder, root, obs(600, row("orca:base")), send=send, now=at(600))
    first = stored(folder).pending

    # two more complete scans while the sends keep failing: the flag must not flip each time
    tick(folder, root, obs(900, row("orca:base")), send=send, now=at(900))
    tick(folder, root, obs(1200, row("orca:base")), send=send, now=at(1200))

    s = stored(folder)
    kinds = [c["kind"] for c in s.pending["changes"]]
    assert kinds.count("watch_degraded") == 1 and "watch_recovered" not in kinds
    assert s.degraded is True
    assert (
        s.pending["event_id"] == first["event_id"]
    )  # the same event, not a growing chain
    assert kinds.count("new_row") == OBLIGATION_BOUND  # and nothing was dropped


# --- crash injection ---------------------------------------------------------------------------------


@pytest.mark.parametrize(
    ("save_args", "send_args"),
    [
        ({"crash_before": 1}, {}),  # before state (a)
        ({"crash_after": 1}, {}),  # state (a) written, nothing sent
        ({}, {"crash_before": 1}),  # the send never left
        ({}, {"crash_after": 1}),  # the send left, the answer was lost
        ({"crash_before": 2}, {}),  # accepted, state (b) not written
        ({"crash_after": 2}, {}),  # state (b) written, then the process died
    ],
)
def test_a_crash_at_any_write_or_send_loses_nothing_and_resends_the_same_event(
    folder, root, save_args, send_args
):
    seed(folder, root, row("orca:d1"))
    both = obs(300, row("orca:d1"), row("orca:d2"))
    first = Sender(**send_args)

    with pytest.raises(Crash):
        tick(folder, root, both, send=first, now=at(300), save=Saver(**save_args))

    second = Sender()
    tick(folder, root, both, send=second, now=at(600))
    third = Sender()
    tick(folder, root, both, send=third, now=at(900))

    s = stored(folder)
    assert s.pending is None and "orca:d2" in s.baseline and s.seq == 1
    ids = {c[2]["event_id"] for c in [*first.calls, *second.calls, *third.calls]}
    assert len(ids) <= 1  # every send that went out was the same event
    assert third.calls == []  # and once delivered nothing more is sent
    delivered = first.calls + second.calls
    assert delivered and delivered[-1][2]["changes"][0]["row_id"] == "orca:d2"


# --- an invalid or recovering state file -------------------------------------------------------------


def test_an_invalid_state_file_is_left_byte_identical_and_nothing_is_sent(folder, root):
    path = folder / state.STATE_NAME
    path.write_bytes(b'{"schema_version": 99}')
    send = Sender()
    save = Saver()

    result = tick(
        folder, root, obs(0, row("orca:d1", kind="a")), send=send, now=at(0), save=save
    )

    assert result.outcome == STATE_INVALID and result.state is None
    assert send.calls == [] and save.writes == 0
    assert path.read_bytes() == b'{"schema_version": 99}'
    assert sorted(p.name for p in folder.iterdir()) == [state.STATE_NAME]


def test_an_unusable_observation_with_a_valid_state_sends_nothing_and_counts(
    folder, root
):
    seed(folder, root, row("orca:d1"))
    send = Sender()

    tick(folder, root, Unusable("input_unusable", "bad"), send=send, now=at(300))

    assert send.calls == []
    assert stored(folder).consecutive_unreadable == 1


def test_a_new_epoch_after_a_quarantined_file_sends_one_full_state_bootstrap(
    folder, root
):
    (folder / "watch.json.invalid-20261214T100000Z").write_text("broken")
    send = Sender()

    tick(
        folder,
        root,
        obs(0, row("orca:d1"), row("orca:d2")),
        send=send,
        now=at(0),
    )

    assert len(send.calls) == 1
    payload = send.calls[0][2]
    assert payload["epoch"] == 2
    (change,) = payload["changes"]
    assert change["kind"] == "bootstrap" and change["full_state"] is True
    assert [r["row_id"] for r in change["rows"]] == ["orca:d1", "orca:d2"]
    names = sorted(p.name for p in folder.iterdir())
    # the saved full event sits in ``events/`` (Task 6)
    assert names == ["events", "watch.json", "watch.json.recovered-20261214T100000Z"]
    assert stored(folder).epoch == 2


def test_the_quarantined_file_is_renamed_only_after_the_bootstrap_is_accepted(
    folder, root
):
    sibling = folder / "watch.json.invalid-20261214T100000Z"
    sibling.write_text("broken")
    send = Sender(REFUSED, ACCEPTED)
    both = obs(0, row("orca:d1"))

    tick(folder, root, both, send=send, now=at(0))

    assert sibling.exists()  # not accepted yet: still quarantined
    assert stored(folder).pending["recovery"] is True

    tick(folder, root, both, send=send, now=at(300))

    assert not sibling.exists()
    assert (folder / "watch.json.recovered-20261214T100000Z").read_text() == "broken"
    assert len(send.calls) == 2
    assert send.calls[0][2]["event_id"] == send.calls[1][2]["event_id"]


def test_a_run_that_died_before_the_sibling_rename_finishes_it_on_the_next_tick(
    folder, root, monkeypatch
):
    sibling = folder / "watch.json.invalid-20261214T100000Z"
    sibling.write_text("broken")
    real = state.mark_recovered

    def die(_folder):
        raise Crash

    monkeypatch.setattr(state, "mark_recovered", die)
    with pytest.raises(
        Crash
    ):  # the bootstrap was accepted and state (b) written, then it died
        tick(folder, root, obs(0, row("orca:d1")), send=Sender(), now=at(0))
    assert sibling.exists() and stored(folder).pending is None
    monkeypatch.setattr(state, "mark_recovered", real)
    send = Sender()

    tick(folder, root, obs(300, row("orca:d1")), send=send, now=at(300))

    assert send.calls == []  # a quiet tick: the rename is all it did
    assert not sibling.exists()
    recovered = folder / "watch.json.recovered-20261214T100000Z"
    assert recovered.read_text() == "broken"


def test_the_sibling_stays_while_the_recovery_bootstrap_is_still_waiting(folder, root):
    sibling = folder / "watch.json.invalid-20261214T100000Z"
    sibling.write_text("broken")
    send = Sender(REFUSED, REFUSED, ACCEPTED)
    both = obs(0, row("orca:d1"))

    tick(folder, root, both, send=send, now=at(0))
    tick(folder, root, both, send=send, now=at(300))

    assert sibling.exists() and stored(folder).pending["recovery"] is True

    tick(folder, root, both, send=send, now=at(600))

    assert not sibling.exists() and stored(folder).pending is None


def test_a_hand_damaged_candidate_ends_as_state_invalid_and_is_left_alone(folder, root):
    seed(folder, root, row("orca:d1"))
    s = stored(folder)
    damaged = {
        "diff:orca:d1": {"kind": "class_changed"}
    }  # no first sighting, no last id
    state.save(folder, state.WatchState(**{**s.__dict__, "candidates": damaged}))
    path = folder / state.STATE_NAME
    before = path.read_bytes()
    send = Sender()

    result = tick(
        folder, root, obs(300, row("orca:d1", cls="idle")), send=send, now=at(300)
    )

    assert result.outcome == STATE_INVALID and send.calls == []
    assert path.read_bytes() == before


def test_a_recovery_with_an_incomplete_first_tick_sends_nothing_and_renames_nothing(
    folder, root
):
    sibling = folder / "watch.json.invalid-20261214T100000Z"
    sibling.write_text("broken")
    send = Sender()

    tick(folder, root, obs(0, row("orca:d1"), complete=False), send=send, now=at(0))

    assert send.calls == [] and sibling.exists()
    assert not (folder / state.STATE_NAME).exists()


def test_the_state_file_is_plain_json_with_the_pending_slot_inside(folder, root):
    seed(folder, root, row("orca:d1"))
    tick(
        folder,
        root,
        obs(300, row("orca:d1"), row("orca:d2")),
        send=Sender(REFUSED),
        now=at(300),
    )

    data = json.loads((Path(folder) / state.STATE_NAME).read_text())

    assert data["schema_version"] == 1
    assert data["pending"]["payload"]["changes"][0]["row_id"] == "orca:d2"
    assert data["send_refusals"] == 1


# --- review findings of Task 8 (first review) --------------------------------------------------------


def test_a_replacement_that_is_itself_sent_uncertain_is_resent_with_the_flag_true(
    folder, root
):
    seed(folder, root, row("orca:d1"))
    send = Sender(REFUSED, REFUSED, UNCERTAIN, ACCEPTED)
    base = [row("orca:d1"), row("orca:d2")]

    tick(folder, root, obs(300, *base), send=send, now=at(300))
    tick(folder, root, obs(600, *base, row("orca:d3")), send=send, now=at(600))
    third = tick(folder, root, obs(900, *base, row("orca:d3")), send=send, now=at(900))
    tick(folder, root, obs(1200, *base, row("orca:d3")), send=send, now=at(1200))

    assert third.outcome == SEND_UNCERTAIN
    assert (
        send.calls[2][2]["duplicate_possible"] is False
    )  # first try of the replacement
    assert send.calls[3][2]["duplicate_possible"] is True  # it may be stored now
    assert send.calls[3][2]["event_id"] == send.calls[2][2]["event_id"]


def test_a_health_change_on_a_tick_that_resends_an_accepted_event_is_not_lost(
    folder, root
):
    seed(folder, root, row("orca:d1"))
    unusable = Unusable("input_unusable", "bad")
    waiting = [
        REFUSED
    ] * HEALTH_LIMIT  # the new row, then the unreadable ticks up to the limit
    send = Sender(*waiting, ACCEPTED, ACCEPTED)

    tick(folder, root, obs(300, row("orca:d1"), row("orca:d2")), send=send, now=at(300))
    for n in range(HEALTH_LIMIT - 1):
        tick(folder, root, unusable, send=send, now=at(600 + n))
    # this tick reaches the limit, but its only send is the accepted resend of the old event
    tick(folder, root, unusable, send=send, now=at(900))
    assert [c[2]["changes"][0]["kind"] for c in send.calls[-1:]] == ["new_row"]

    tick(folder, root, unusable, send=send, now=at(1200))

    final = send.calls[-1][2]
    assert [c["kind"] for c in final["changes"]] == ["watch_degraded"]


def test_a_candidate_for_a_row_the_new_baseline_lacks_is_dropped_on_accept():
    slot = {"snapshot": {"orca:d1": {}}}
    s = state.WatchState(
        candidates={"gone:orca:d2": {"n": 1}, "diff:orca:d1": {"n": 1}},
        baseline={"orca:d1": {}, "orca:d2": {}},
    )

    done = pending._accept(s, slot)

    assert set(done.candidates) == {"diff:orca:d1"}


def test_a_bootstrap_body_counts_the_rows_it_could_not_list(folder, root):
    (folder / "watch.json.invalid-20261214T100000Z").write_text("broken")
    rows = [row(f"orca:d{i:02d}", kind="a", cls="waiting") for i in range(25)]
    send = Sender()

    tick(folder, root, obs(0, *rows), send=send, now=at(0))

    lines = send.calls[0][1].splitlines()
    assert len(lines) == 1 + BOOTSTRAP_LINES + 1 and lines[-1] == "and 5 more"


def test_a_first_tick_of_25_decisions_sends_no_bootstrap(folder, root):
    rows = [row(f"orca:d{i:02d}", kind="a", cls="waiting") for i in range(25)]
    send = Sender()

    tick(folder, root, obs(0, *rows), send=send, now=at(0))

    assert send.calls == [] and len(stored(folder).baseline) == 25


# --- state files of an earlier run that still hold the muted decision kinds (issue 989, FR-027) -----------


def _muted_changes():
    fields = row("orca:d1", kind="a", cls="waiting").fields()
    return (
        {"kind": "new_decision", "row_id": "orca:d1", "from": None, "to": fields},
        {
            "kind": "bootstrap",
            "row_id": "",
            "from": None,
            "to": None,
            "full_state": False,
            "rows": [{"row_id": "orca:d1", "class": "waiting", "waiting_kind": "a"}],
            "more": 0,
        },
    )


def _plant(folder, s, changes, obligations):
    """Write a state file the way an earlier run left it: a pending slot and obligations."""
    slot = pending.build_event(
        s, list(changes), s.baseline, observed_at=at(0), complete=True, now=at(0)
    )
    state.save(folder, replace(s, pending=slot, obligations=list(obligations)))
    return slot


def test_a_retained_decision_change_of_an_earlier_run_is_dropped_silently(folder, root):
    s = seed(folder, root, row("orca:d1"))
    _plant(folder, s, _muted_changes(), _muted_changes())
    send = Sender()

    result = tick(folder, root, obs(300, row("orca:d1")), send=send, now=at(300))

    assert send.calls == [] and result.outcome is None  # not re-sent, no crash
    after = stored(folder)
    assert after.pending is None and after.obligations == []


def test_a_slot_that_mixes_a_decision_kind_with_others_is_resent_without_it(
    folder, root
):
    s = seed(folder, root, row("orca:d1"))
    new_row = {"kind": "new_row", "row_id": "orca:d1", "from": None, "to": {}}
    old = _plant(folder, s, [new_row, *_muted_changes()], _muted_changes())
    send = Sender()

    tick(folder, root, obs(300, row("orca:d1")), send=send, now=at(300))

    [(_, _, payload)] = send.calls
    assert [c["kind"] for c in payload["changes"]] == ["new_row"]
    assert payload["supersedes"] == old["event_id"]
    after = stored(folder)
    assert after.pending is None and after.obligations == [] and after.seq == 1


def test_a_damaged_pending_slot_ends_as_state_invalid_and_is_not_touched(folder, root):
    seed(folder, root, row("orca:d1"))
    tick(
        folder,
        root,
        obs(300, row("orca:d1"), row("orca:d2")),
        send=Sender(REFUSED),
        now=at(300),
    )
    path = folder / state.STATE_NAME
    data = json.loads(path.read_text())
    del data["pending"]["payload"]
    path.write_text(json.dumps(data))
    before = path.read_bytes()
    send = Sender()

    result = tick(folder, root, obs(600, row("orca:d1")), send=send, now=at(600))

    assert result.outcome == STATE_INVALID and send.calls == []
    assert path.read_bytes() == before


# --- the pull-request and inbox kinds (issue 1347, stage 2, Task 5) -------------------------------------


def test_the_new_kinds_are_obligations_like_new_row_and_row_gone():
    for kind in ("pr_new", "inbox_new"):
        assert kind in pending.OBLIGATION_KINDS
    # the merged pull request check moved to issue 1593 (owner ruling of 2026-12-22): no pr_gone kind
    assert "pr_gone" not in pending.OBLIGATION_KINDS
    assert pending.GONE_KINDS == ("row_gone",)


def test_a_pr_new_in_a_rebuilt_slot_is_not_dropped(folder, root):
    """H1: a pull request announced in a slot that is later rebuilt stays owed until a send carries it."""

    def scan(seconds, *rows):
        return Observation(
            observed_at=at(seconds),
            run=RUN,
            window="6h",
            rows={r.row_id: r for r in rows},
            complete=True,
            scanned=frozenset({"workers", "pr"}),
        )

    seed_quiet = Sender()
    tick(folder, root, scan(0, row("orca:d1")), send=seed_quiet, now=at(0))
    send = Sender(REFUSED, REFUSED, ACCEPTED)
    open_pr = row("pr:1", cls="open_pr")

    tick(folder, root, scan(300, row("orca:d1"), open_pr), send=send, now=at(300))
    assert [c["kind"] for c in send.calls[0][2]["changes"]] == ["pr_new"]
    # the pull request is gone from the read before any send was accepted, and a new row arrives
    tick(
        folder,
        root,
        scan(600, row("orca:d1"), row("orca:d4", cls="finished")),
        send=send,
        now=at(600),
    )
    kept = stored(folder)
    assert [(c["kind"], c["row_id"]) for c in kept.obligations] == [("pr_new", "pr:1")]

    tick(
        folder,
        root,
        scan(900, row("orca:d1"), row("orca:d4", cls="finished")),
        send=send,
        now=at(900),
    )

    carried = sorted((c["kind"], c["row_id"]) for c in send.calls[-1][2]["changes"])
    assert carried == [("new_row", "orca:d4"), ("pr_new", "pr:1")]
    assert stored(folder).obligations == []


# --- the bounded wire copy and the saved full event (issue 1347, stage 2, Task 6) ---------------------------


def _wire_size(subject, body, payload):
    return len(
        json.dumps(
            {"subject": subject, "body": body, "payload": payload},
            separators=(",", ":"),
        ).encode()
    )


def _many(seconds, count, *, prefix="w", **kw):
    return obs(
        seconds,
        row("orca:d1"),
        *[row(f"orca:{prefix}{i:04d}", **kw) for i in range(count)],
    )


def test_wire_byte_bounds_and_priority(folder, root):
    seed(folder, root, row("orca:d1"))
    send = Sender()

    tick(folder, root, _many(300, 3000), send=send, now=at(300))

    [(subject, body, payload)] = send.calls
    assert _wire_size(subject, body, payload) <= pending.MAX_WIRE_BYTES
    assert len(payload["changes"]) == pending.MAX_WIRE_CHANGES
    assert payload["omitted"] == {"new_row": 3000 - pending.MAX_WIRE_CHANGES}
    assert body.splitlines()[-1] == f"and {3000 - BOOTSTRAP_LINES} more"
    # urgent kinds come first even when thousands of new rows sort before them in the stored order
    s = state.WatchState(run=RUN, root="/r")
    flood = [
        {"kind": "new_row", "row_id": f"orca:w{i:04d}", "from": None, "to": {}}
        for i in range(3000)
    ]
    urgent = [
        {"kind": "result_changed", "row_id": "orca:d1", "from": {}, "to": {}},
        {"kind": "row_gone", "row_id": "orca:d2", "from": {}, "to": None},
    ]
    slot = pending.build_event(
        s,
        [*flood, *urgent],
        {},
        observed_at=at(0),
        complete=True,
        now=at(0),
    )
    assert [c["kind"] for c in slot["payload"]["changes"][:2]] == [
        "result_changed",
        "row_gone",
    ]
    assert slot["body"].splitlines()[1].startswith("result_changed orca:d1")
    assert (
        len(slot["changes"]) == 3002 and s.seq == 0
    )  # the stored order and list are whole


def test_overflow_remains_readable_after_acceptance(folder, root):
    seed(folder, root, row("orca:d1"))
    seen: list[bool] = []

    class Checking(Sender):
        def __call__(self, subject, body, payload):
            # the full event is on disk before the send
            seen.append((folder / payload["full_event"]).is_file())
            return super().__call__(subject, body, payload)

    send = Checking()

    result = tick(folder, root, _many(300, 120), send=send, now=at(300))

    assert result.outcome is None and seen == [True]
    payload = send.calls[0][2]
    assert payload["full_event"] == f"events/{result.event_id}.json"
    saved = json.loads((folder / payload["full_event"]).read_text())
    assert saved["event_id"] == result.event_id
    assert [c["row_id"] for c in saved["changes"]] == [
        f"orca:w{i:04d}" for i in range(120)
    ]
    assert len(saved["lines"]) == 120
    assert payload["omitted"] == {"new_row": 70}
    assert stored(folder).pending is None  # accepted, and the file stays


def test_a_single_oversized_change_is_left_to_the_saved_event(folder, root):
    seed(folder, root, row("orca:d1"))
    send = Sender()
    huge = row("orca:big", rule="x" * 40000)

    result = tick(folder, root, obs(300, row("orca:d1"), huge), send=send, now=at(300))

    [(subject, body, payload)] = send.calls
    assert _wire_size(subject, body, payload) <= pending.MAX_WIRE_BYTES
    assert payload["changes"] == [] and payload["omitted"] == {"new_row": 1}
    assert body.splitlines() == [f"{pending.HEADER} {result.event_id}", "and 1 more"]
    saved = json.loads((folder / payload["full_event"]).read_text())
    assert saved["changes"][0]["to"]["rule"] == "x" * 40000


def test_a_retry_and_a_superseding_event_carry_the_same_caps(folder, root):
    seed(folder, root, row("orca:d1"))
    send = Sender(UNCERTAIN, REFUSED, ACCEPTED)

    tick(folder, root, _many(300, 120), send=send, now=at(300))
    tick(folder, root, _many(600, 130), send=send, now=at(600))  # 10 more rows arrive
    tick(folder, root, _many(900, 130), send=send, now=at(900))

    first, retry, superseding = send.calls
    assert retry[2]["event_id"] == first[2]["event_id"]
    assert retry[2]["duplicate_possible"] is True  # the retry adds its flag
    assert superseding[2]["supersedes"] == first[2]["event_id"]
    for subject, body, payload in (first, retry, superseding):
        assert _wire_size(subject, body, payload) <= pending.MAX_WIRE_BYTES
        assert len(payload["changes"]) <= pending.MAX_WIRE_CHANGES
        assert (folder / payload["full_event"]).is_file()
    assert len(superseding[2]["changes"]) == pending.MAX_WIRE_CHANGES
    assert superseding[2]["omitted"] == {"new_row": 130 - pending.MAX_WIRE_CHANGES}


def test_only_the_newest_twenty_saved_events_are_kept(folder, root):
    seed(folder, root, row("orca:d1"))
    send = Sender()

    for i in range(1, 26):
        tick(
            folder,
            root,
            obs(300 * i, row("orca:d1"), row(f"orca:n{i:02d}")),
            send=send,
            now=at(300 * i),
        )

    kept = sorted(p.name for p in (folder / pending.EVENTS_DIR).glob("*.json"))
    assert len(send.calls) == 25 and len(kept) == pending.KEEP_EVENTS
    assert {f"{c[2]['event_id']}.json" for c in send.calls[-20:]} == set(kept)
