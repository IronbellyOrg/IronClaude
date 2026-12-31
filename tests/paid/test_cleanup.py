"""Free tests of the bounded cleanup of the paid suite (issue 1218). No paid run and no real
Orca: every test points ``ORCA_CLI_COMMAND`` at a missing file or at a fake script."""

from __future__ import annotations

import inspect
import json
import os
import re
import shutil
import signal
import subprocess
import sys
import time
from pathlib import Path

import pytest

from tests.paid import cleanup, harness
from tests.paid.cleanup import Outcome

NAME = "issue-980-paid-abc123"
PATH = f"/scratch/{NAME}"
STEPS = ("automation", "terminals", "worktree")


@pytest.fixture(autouse=True)
def no_real_orca(monkeypatch, tmp_path):
    """No free test can reach the real Orca, in this process or in a child of it."""
    monkeypatch.setenv("ORCA_CLI_COMMAND", str(tmp_path / "no-orca"))

    def never(args):
        raise AssertionError(f"cleanup used the default runner: {args}")

    monkeypatch.setattr(harness, "orca_runner", never)


def shrink(monkeypatch, window: float) -> None:
    for name in ("AUTOMATION_S", "TERMINALS_S", "WORKTREE_S"):
        monkeypatch.setattr(cleanup, name, window)
    monkeypatch.setattr(cleanup, "LOOKUP_EVERY_S", 0.01)


def ok(result):
    return 0, json.dumps({"ok": True, "result": result})


class FakeOrca:
    """The lists and removals cleanup uses. ``faults`` maps ``(noun, verb)`` to a callable."""

    def __init__(self):
        self.calls: list[list[str]] = []
        self.jobs = [{"id": "auto_1", "name": "paid-net"}]
        self.terminals = ["h-coordinator", "h-relay"]
        self.worktrees = [PATH]
        self.faults: dict = {}

    def listed(self, key, rows):
        return ok({key: rows, "truncated": False, "totalCount": len(rows)})

    def __call__(self, args):
        self.calls.append(args[:-1])  # without --json
        head = (args[0], args[1])
        if head in self.faults:
            return self.faults[head](args)
        if head == ("automations", "list"):
            return self.listed("automations", self.jobs)
        if head == ("automations", "remove"):
            self.jobs = [j for j in self.jobs if j.get("id") != args[2]]
        if head == ("terminal", "list"):
            return self.listed("terminals", [{"handle": h} for h in self.terminals])
        if head == ("terminal", "close"):
            gone = self.terminals if "--all" in args else [args[3]]
            self.terminals = [h for h in self.terminals if h not in gone]
        if head == ("worktree", "list"):
            return self.listed("worktrees", [{"path": p} for p in self.worktrees])
        if head == ("worktree", "rm"):
            gone = args[args.index("--worktree") + 1].removeprefix("path:")
            self.worktrees = [p for p in self.worktrees if p != gone]
        return ok({})

    def heads(self) -> list[tuple[str, str]]:
        return [(c[0], c[1]) for c in self.calls]


@pytest.fixture
def fake(monkeypatch):
    orca = FakeOrca()
    shrink(monkeypatch, 0.5)
    monkeypatch.setattr(cleanup, "cleanup_runner", lambda timeout: orca)
    return orca


def owner(tmp_path, **fields):
    """A suite that owns a job, two terminals and a worktree."""
    values = {
        "net_id": "auto_1",
        "net_name": "paid-net",
        "worktree": Path(PATH),
        "worktree_name": NAME,
        "relay_handle": "h-relay",
        "run_id": "run_0123456789ab",
    }
    suite = harness.Suite(
        repo=Path("/repo"),
        work=tmp_path / "work",
        evidence=tmp_path / "ev",
        **{**values, **fields},
    )
    suite.sessions.append(
        harness.Session("coordinator", "sonnet", "sid-c", "h-coordinator")
    )
    return suite


def outcomes(report) -> dict[str, str]:
    return {r.kind: r.outcome.value for r in report.resources}


def saved(suite) -> dict:
    return json.loads((suite.evidence / "cleanup.json").read_text())


def test_everything_is_removed_in_order_and_the_report_holds_the_facts(tmp_path, fake):
    suite = owner(tmp_path)
    suite.sessions.append(harness.Session("automation-1", "sonnet", "sid-a", ""))
    suite.costs = {"coordinator": {}}
    suite.budget.usd, suite.budget.calls = 1.25, 7
    stopped = []
    fake.faults[("automations", "remove")] = lambda args: (
        stopped.append(suite._stop.is_set()) or fake.jobs.clear() or ok({})
    )
    report = cleanup.run_cleanup(suite)
    assert stopped == [True]  # the relay ticker was told to stop before the first call
    assert outcomes(report) == dict.fromkeys(STEPS, "removed")
    order = [h for h in fake.heads() if h[1] in ("remove", "close", "rm")]
    assert order == [
        ("automations", "remove"),
        ("terminal", "close"),
        ("worktree", "rm"),
    ]
    data = saved(suite)
    assert data["run_kept"] == "run_0123456789ab" and data["signals"] == []
    assert data["uncosted_sessions"] == ["automation-1"]
    assert (data["recorded_usd"], data["recorded_calls"]) == (1.25, 7)
    assert data["lower_bound"] is False
    assert data["may_still_spend"] == ["session automation-1 (no terminal handle)"]
    assert all("manual" not in r for r in data["resources"])


def test_a_stop_signal_marks_the_total_as_a_lower_bound(tmp_path, fake):
    suite = owner(tmp_path)
    suite.signals.append("SIGTERM")
    cleanup.run_cleanup(suite)
    assert saved(suite)["lower_bound"] is True
    assert saved(suite)["signals"] == ["SIGTERM"]


def timeout(args):
    raise subprocess.TimeoutExpired(args, 30)


def unexpected(args):
    raise KeyError("surprise")


def unreadable(args):
    return 0, "not json"


def no_effect(args):
    return ok({})


REMOVE_CALL = {
    "automation": ("automations", "remove"),
    "terminals": ("terminal", "close"),
    "worktree": ("worktree", "rm"),
}
LIST_CALL = {
    "automation": ("automations", "list"),
    "terminals": ("terminal", "list"),
    "worktree": ("worktree", "list"),
}
MANUAL = {
    "automation": "orca-ide automations remove auto_1",
    "terminals": f"orca-ide terminal close --worktree path:{PATH} --all"
    "  (if that worktree is gone: orca-ide terminal close --terminal h-coordinator; "
    "orca-ide terminal close --terminal h-relay)",
    "worktree": f"orca-ide worktree rm --worktree path:{PATH} --force",
}


@pytest.mark.parametrize("step", STEPS)
@pytest.mark.parametrize(
    "fault", ["timeout", "unreadable list", "unexpected error", "still present"]
)
def test_a_failed_step_is_unresolved_and_later_steps_still_run(
    tmp_path, fake, capsys, step, fault
):
    faults = {
        "timeout": {REMOVE_CALL[step]: timeout, LIST_CALL[step]: timeout},
        "unreadable list": {LIST_CALL[step]: unreadable},
        "unexpected error": {REMOVE_CALL[step]: unexpected},
        "still present": {REMOVE_CALL[step]: no_effect},
    }
    fake.faults.update(faults[fault])
    suite = owner(tmp_path)
    report = cleanup.run_cleanup(suite)
    want = {name: "removed" for name in STEPS}
    want[step] = "unresolved"
    assert outcomes(report) == want
    assert {("terminal", "close"), ("worktree", "rm")} <= set(fake.heads())
    out = capsys.readouterr().out
    assert f"UNRESOLVED {step}" in out and MANUAL[step] in out
    row = next(r for r in saved(suite)["resources"] if r["kind"] == step)
    assert row["manual"] == MANUAL[step] and row["detail"]
    assert any(step in line for line in saved(suite)["may_still_spend"])


@pytest.mark.parametrize("step", STEPS)
def test_a_truncated_list_proves_nothing(tmp_path, fake, step):
    key = {
        "automation": "automations",
        "terminals": "terminals",
        "worktree": "worktrees",
    }
    fake.faults[LIST_CALL[step]] = lambda args: ok({key[step]: [], "truncated": True})
    report = cleanup.run_cleanup(owner(tmp_path))
    assert outcomes(report)[step] == "unresolved"
    detail = next(r.detail for r in report.resources if r.kind == step)
    assert "truncated" in detail  # never only "still listed": the list may show nothing


@pytest.mark.parametrize("step", STEPS)
def test_a_failed_remove_with_two_lists_without_it_is_absent(tmp_path, fake, step):
    def fails(args):
        if step == "automation":
            fake.jobs = []
        elif step == "terminals":
            fake.terminals = []
        else:
            fake.worktrees = []
        return 1, json.dumps({"ok": False, "error": "gone"})

    fake.faults[REMOVE_CALL[step]] = fails
    report = cleanup.run_cleanup(owner(tmp_path))
    assert outcomes(report)[step] == "absent"
    assert fake.heads().count(LIST_CALL[step]) == 2


@pytest.mark.parametrize("given", [True, False], ids=["given runner", "default"])
def test_remove_net_takes_no_proof_from_a_truncated_list(tmp_path, monkeypatch, given):
    orca = FakeOrca()
    orca.faults[("automations", "list")] = lambda args: ok(
        {"automations": [], "truncated": True}
    )
    monkeypatch.setattr(harness, "orca_runner", orca)
    suite = owner(tmp_path, orca=harness.Orca(orca))
    assert (suite.remove_net(orca) if given else suite.remove_net()) is False
    assert (suite.net_id, suite.net_removed) == ("auto_1", None)


@pytest.mark.parametrize(
    "step, fields",
    [
        ("automation", {"net_name": "paid-net"}),
        ("worktree", {"worktree_name": NAME}),
    ],
)
def test_a_lookup_that_reads_no_list_says_so(tmp_path, fake, step, fields):
    fake.faults[LIST_CALL[step]] = unreadable
    report = cleanup.run_cleanup(lost(tmp_path, **fields))
    assert "no whole list could be read" in report.resources[0].detail
    assert "listed rows" not in report.resources[0].detail


def test_a_failed_close_all_closes_each_known_handle(tmp_path, fake):
    def all_fails(args):
        if "--all" in args:
            raise subprocess.TimeoutExpired(args, 30)
        fake.terminals.remove(args[3])
        return ok({})

    fake.faults[("terminal", "close")] = all_fails
    report = cleanup.run_cleanup(owner(tmp_path))
    closed = [c[3] for c in fake.calls if c[:3] == ["terminal", "close", "--terminal"]]
    assert closed == ["h-coordinator", "h-relay"]
    assert outcomes(report)["terminals"] == "absent"


def test_nothing_attempted_is_not_listed_and_no_call_is_made(tmp_path, fake):
    suite = harness.Suite(
        repo=Path("/repo"), work=tmp_path / "work", evidence=tmp_path / "ev"
    )
    assert cleanup.run_cleanup(suite).resources == [] and fake.calls == []


def lost(tmp_path, **fields):
    """A suite whose create replies were lost: names only."""
    return harness.Suite(
        repo=Path("/repo"), work=tmp_path / "work", evidence=tmp_path / "ev", **fields
    )


def late_listing(fake, key, rows, after=2):
    """A list that shows ``rows`` only after ``after`` calls; removals then apply to them."""
    seen = []

    def listing(args):
        seen.append(1)
        if len(seen) <= after:
            return ok({key: []})
        head = (args[0], args[1])
        del fake.faults[head]
        return fake(args)

    return listing


def test_a_late_job_is_found_by_its_exact_name_and_others_survive(tmp_path, fake):
    decoys = [
        {"id": "auto_2", "name": "paid-net-2"},
        {"id": "auto_3", "name": "ironclaude-ask-net"},
    ]
    fake.jobs = [*decoys, {"id": "auto_1", "name": "paid-net"}]
    fake.faults[("automations", "list")] = late_listing(fake, "automations", fake.jobs)
    report = cleanup.run_cleanup(lost(tmp_path, net_name="paid-net"))
    assert outcomes(report) == {"automation": "removed"} and fake.jobs == decoys


@pytest.mark.parametrize(
    "rows",
    [
        [],
        [{"id": "auto_1", "name": "paid-net"}, {"id": "auto_2", "name": "paid-net"}],
        [{"name": "paid-net"}],
    ],
    ids=["never listed", "two matches", "no id"],
)
def test_a_lost_job_reply_without_one_usable_match_is_unresolved(
    tmp_path, fake, capsys, rows
):
    fake.jobs = list(rows)
    suite = lost(tmp_path, net_name="paid-net")
    report = cleanup.run_cleanup(suite)
    assert outcomes(report) == {"automation": "unresolved"}
    assert ("automations", "remove") not in fake.heads() and fake.jobs == rows
    manual = report.resources[0].manual
    assert manual.startswith("orca-ide automations list --json")
    assert "exactly paid-net" in manual and "automations remove" not in manual
    out = capsys.readouterr().out
    assert manual in out and "automations remove" not in out
    assert saved(suite)["resources"][0]["manual"] == manual


def test_a_late_worktree_is_removed_by_its_matched_path(tmp_path, fake):
    decoys = [f"/scratch/{NAME}x", "/scratch/issue-980-paid-000000"]
    fake.worktrees = [*decoys, PATH]
    fake.faults[("worktree", "list")] = late_listing(fake, "worktrees", fake.worktrees)
    report = cleanup.run_cleanup(lost(tmp_path, worktree_name=NAME))
    assert outcomes(report) == {"worktree": "removed"} and fake.worktrees == decoys
    rm = next(c for c in fake.calls if c[:2] == ["worktree", "rm"])
    assert rm[rm.index("--worktree") + 1] == f"path:{PATH}"


@pytest.mark.parametrize(
    "rows",
    [[], [PATH, f"/other/{NAME}"], [f"/scratch/{NAME}x"], [None]],
    ids=["no match", "two matches", "decoy only", "row without a path"],
)
def test_with_no_known_path_nothing_path_based_is_called_or_printed(
    tmp_path, fake, capsys, rows
):
    fake.worktrees = list(rows)
    suite = lost(tmp_path, worktree_name=NAME)
    report = cleanup.run_cleanup(suite)
    assert outcomes(report) == {"worktree": "unresolved"}
    assert not any("path:" in word for call in fake.calls for word in call)
    out = capsys.readouterr().out
    assert (
        "path:" not in out
        and "path:" not in (suite.evidence / "cleanup.json").read_text()
    )
    assert (
        "worktree list" in out and f"exactly {NAME}" in out and "worktree rm" not in out
    )
    assert saved(suite)["resources"][0]["manual"] in out


def test_a_job_removed_earlier_is_listed_with_its_stored_outcome_twice(tmp_path, fake):
    suite = owner(tmp_path)
    suite.orca = harness.Orca(fake)
    assert suite.remove_net(fake) is True  # what case C5 does
    fake.calls.clear()
    first = cleanup.run_cleanup(suite)
    second = cleanup.run_cleanup(suite)
    for report in (first, second):
        assert outcomes(report) == dict.fromkeys(STEPS, "removed")
        assert report.resources[0].name == "paid-net"
    assert not any(h[0] == "automations" for h in fake.heads())
    assert fake.heads().count(("worktree", "rm")) == 1
    assert fake.heads().count(("terminal", "close")) == 1


def test_an_unwritable_evidence_folder_does_not_make_cleanup_raise(tmp_path, fake):
    suite = owner(tmp_path)
    suite.evidence.write_text("a file, not a folder")
    assert outcomes(cleanup.run_cleanup(suite)) == dict.fromkeys(STEPS, "removed")


def refused(args):
    return 1, json.dumps({"ok": False, "error": "gone"})


@pytest.mark.parametrize("terminal_calls", [None, refused], ids=["accepted", "refused"])
def test_a_second_call_after_a_lost_worktree_reply_lists_no_terminals(
    tmp_path, fake, capsys, terminal_calls
):
    if terminal_calls:
        fake.faults[("terminal", "close")] = terminal_calls
        fake.faults[("terminal", "list")] = terminal_calls
    suite = lost(tmp_path, worktree_name=NAME)
    first = cleanup.run_cleanup(suite)
    calls = len(fake.calls)
    second = cleanup.run_cleanup(suite)
    for report in (first, second):
        assert outcomes(report) == {"worktree": "removed"}
        assert report.may_still_spend == []
    assert saved(suite)["may_still_spend"] == []
    assert not any(noun == "terminal" for noun, _ in fake.heads())
    assert fake.heads().count(("worktree", "rm")) == 1 and len(fake.calls) == calls
    assert "terminal close" not in capsys.readouterr().out


def test_a_matched_worktree_that_stays_adds_no_terminals_on_the_second_call(
    tmp_path, fake
):
    fake.faults[("worktree", "rm")] = no_effect
    suite = lost(tmp_path, worktree_name=NAME)
    assert outcomes(cleanup.run_cleanup(suite)) == {"worktree": "unresolved"}
    del fake.faults[("worktree", "rm")]
    assert outcomes(cleanup.run_cleanup(suite)) == {"worktree": "removed"}
    assert not any(noun == "terminal" for noun, _ in fake.heads())


def known_path(tmp_path, **fields):
    """A suite that knows its worktree path and never asked for a terminal."""
    return lost(tmp_path, worktree=Path(PATH), worktree_name=NAME, **fields)


def test_a_known_path_without_a_terminal_attempt_lists_no_terminals(tmp_path, fake):
    suite = known_path(tmp_path)
    for _ in range(2):
        assert outcomes(cleanup.run_cleanup(suite)) == {"worktree": "removed"}


def test_a_terminal_whose_create_reply_was_lost_is_closed(tmp_path, fake):
    fake.faults[("terminal", "create")] = timeout
    suite = known_path(tmp_path, orca=harness.Orca(fake))
    with pytest.raises(subprocess.TimeoutExpired):
        suite._terminal("coordinator")
    assert suite.terminal_handles == [""]
    report = cleanup.run_cleanup(suite)
    assert outcomes(report) == {"terminals": "removed", "worktree": "removed"}


def test_a_handle_known_only_from_its_create_reply_is_closed(tmp_path, fake):
    def all_fails(args):
        if "--all" in args:
            raise subprocess.TimeoutExpired(args, 30)
        fake.terminals.remove(args[3])
        return ok({})

    fake.faults[("terminal", "create")] = lambda args: ok({"handle": "h-early"})
    fake.faults[("terminal", "close")] = all_fails
    fake.terminals = ["h-early"]
    suite = known_path(tmp_path, orca=harness.Orca(fake))
    assert suite._terminal("coordinator") == "h-early"
    report = cleanup.run_cleanup(suite)
    assert ["terminal", "close", "--terminal", "h-early"] in fake.calls
    assert outcomes(report) == {"terminals": "absent", "worktree": "removed"}


def script(tmp_path, body: str) -> str:
    path = tmp_path / "fake-orca"
    path.write_text(f"#!/bin/sh\n{body}\n")
    path.chmod(0o755)
    return str(path)


def test_the_cleanup_runner_starts_orca_in_a_new_session(tmp_path, monkeypatch):
    monkeypatch.setenv("ORCA_CLI_COMMAND", script(tmp_path, "ps -o sid= -p $$"))
    code, out = cleanup.cleanup_runner(30)(["x"])
    assert code == 0 and int(out) != os.getsid(0)


def test_hanging_calls_end_within_the_bound_with_every_step_attempted(
    tmp_path, monkeypatch
):
    log = tmp_path / "calls.log"
    monkeypatch.setenv(
        "ORCA_CLI_COMMAND", script(tmp_path, f'echo "$1 $2" >> {log}\nexec sleep 60')
    )
    shrink(monkeypatch, 3.0)
    suite = owner(tmp_path)
    ends = []  # the latest moment each call may still run, in seconds after the start
    real = cleanup.cleanup_runner
    started = time.monotonic()

    def timed(seconds):
        ends.append(time.monotonic() - started + seconds)
        return real(seconds)

    monkeypatch.setattr(cleanup, "cleanup_runner", timed)
    report = cleanup.run_cleanup(suite)
    assert max(ends) <= 9.0 + 0.1  # no call may outlast the three 3 second windows
    assert time.monotonic() - started < 18  # the slack is for a loaded host
    assert outcomes(report) == dict.fromkeys(STEPS, "unresolved")
    called = log.read_text()
    assert "automations remove" in called and "terminal close" in called
    assert "worktree rm" in called and len(saved(suite)["resources"]) == 3


def test_the_outcomes_are_exactly_these_three():
    assert [o.value for o in Outcome] == ["removed", "absent", "unresolved"]


def test_a_create_that_timed_out_is_found_and_removed_by_name(tmp_path, fake):
    suite = lost(tmp_path, orca=harness.Orca(timeout))
    with pytest.raises(subprocess.TimeoutExpired):
        suite.setup()
    fake.worktrees = [f"/scratch/{suite.worktree_name}"]
    report = cleanup.run_cleanup(suite)
    assert outcomes(report) == {"worktree": "removed"} and fake.worktrees == []


# --- a list reply of any unexpected shape proves nothing -----------------------------------------

LIST_KEY = {
    "automation": "automations",
    "terminals": "terminals",
    "worktree": "worktrees",
}


def bad_replies(key: str) -> dict:
    replies = {
        "a text row": {key: ["h1"]},
        "a null row": {key: [None]},
        "an empty row": {key: [{}]},
        "no list": {},
        "an object for the list": {key: {}},
        "a nested list": {"data": {key: []}},
        "fewer rows than counted": {key: [], "totalCount": 2},
        "a next page": {key: [], "nextCursor": "c"},
        "omitted hosts": {key: [], "hostScope": {"omittedHostIds": ["h"]}},
        "no truncated mark value": {key: [], "truncated": None},
    }
    if key == "worktrees":
        replies["another field name"] = {key: [{"worktreePath": PATH}]}
    return replies


BAD = [(step, shape) for step in STEPS for shape in bad_replies(LIST_KEY[step])]


@pytest.mark.parametrize("remove", ["remove succeeds", "remove fails"])
@pytest.mark.parametrize("step, shape", BAD, ids=[f"{a}: {b}" for a, b in BAD])
def test_a_list_of_an_unexpected_shape_is_unresolved(
    tmp_path, fake, step, shape, remove
):
    fake.faults[LIST_CALL[step]] = lambda args: ok(bad_replies(LIST_KEY[step])[shape])
    if remove == "remove fails":
        fake.faults[REMOVE_CALL[step]] = refused
    suite = owner(tmp_path)
    report = cleanup.run_cleanup(suite)
    assert outcomes(report) == {
        name: "unresolved" if name == step else "removed" for name in STEPS
    }
    assert next(r for r in report.resources if r.kind == step).manual == MANUAL[step]
    assert step != "automation" or suite.net_removed is None


@pytest.mark.parametrize("given", [True, False], ids=["given runner", "default"])
def test_a_failed_list_reply_with_an_empty_list_is_no_proof(
    tmp_path, monkeypatch, given
):
    orca = FakeOrca()
    orca.faults[("automations", "list")] = lambda args: (
        0,
        json.dumps({"ok": False, "result": {"automations": []}}),
    )
    monkeypatch.setattr(harness, "orca_runner", orca)
    suite = owner(tmp_path, orca=harness.Orca(orca))
    assert (suite.remove_net(orca) if given else suite.remove_net()) is False
    assert (suite.net_id, suite.net_removed) == ("auto_1", None)


def first_list_spoiled(fake, key, rows, spoiled=2):
    """``rows`` beside an unreadable row for the first ``spoiled`` calls, then whole."""
    seen = []

    def listing(args):
        seen.append(1)
        if len(seen) <= spoiled:
            return ok({key: [*rows, "?"]})
        del fake.faults[(args[0], args[1])]
        return fake(args)

    return listing


@pytest.mark.parametrize(
    "step, fields",
    [
        ("automation", {"net_name": "paid-net"}),
        ("worktree", {"worktree_name": NAME}),
    ],
)
@pytest.mark.parametrize("spoiled", [10**6, 2], ids=["always", "then whole"])
def test_a_lookup_acts_only_on_a_whole_list(tmp_path, fake, step, fields, spoiled):
    rows = (
        [{"id": "auto_1", "name": "paid-net"}]
        if step == "automation"
        else [{"path": PATH}]
    )
    fake.faults[LIST_CALL[step]] = first_list_spoiled(
        fake, LIST_KEY[step], rows, spoiled
    )
    report = cleanup.run_cleanup(lost(tmp_path, **fields))
    want = "removed" if spoiled == 2 else "unresolved"
    assert outcomes(report) == {step: want}
    assert (REMOVE_CALL[step] in fake.heads()) is (spoiled == 2)


def test_the_same_folder_spelled_another_way_is_still_listed(tmp_path, fake):
    fake.faults[("worktree", "rm")] = no_effect
    fake.worktrees = [PATH + "/"]
    assert outcomes(cleanup.run_cleanup(owner(tmp_path)))["worktree"] == "unresolved"


def test_the_job_name_still_listed_under_another_id_is_unresolved(tmp_path, fake):
    fake.faults[("automations", "remove")] = no_effect
    fake.jobs = [{"id": "auto_9", "name": "paid-net"}]
    assert outcomes(cleanup.run_cleanup(owner(tmp_path)))["automation"] == "unresolved"


def test_an_older_stored_removal_does_not_hide_a_live_job(tmp_path, fake):
    fake.faults[("automations", "remove")] = no_effect
    suite = owner(tmp_path)
    suite.net_removed = {"name": "old", "id": "auto_0", "outcome": "removed"}
    report = cleanup.run_cleanup(suite)
    assert outcomes(report)["automation"] == "unresolved"
    assert report.resources[0].name == "paid-net"


def test_terminals_stay_unresolved_once_their_worktree_is_gone(tmp_path, fake):
    fake.faults[("terminal", "close")] = timeout
    fake.faults[("terminal", "list")] = timeout
    suite = owner(tmp_path)
    assert outcomes(cleanup.run_cleanup(suite))["terminals"] == "unresolved"
    fake.faults.clear()
    fake.calls.clear()
    report = cleanup.run_cleanup(suite)
    assert outcomes(report)["terminals"] == "unresolved"
    assert f"terminals {NAME}" in report.may_still_spend
    assert ("terminal", "list") not in fake.heads()


def test_an_unexpected_error_in_close_all_still_closes_each_handle(tmp_path, fake):
    def all_breaks(args):
        if "--all" in args:
            raise KeyError("surprise")
        fake.terminals.remove(args[3])
        return ok({})

    fake.faults[("terminal", "close")] = all_breaks
    report = cleanup.run_cleanup(owner(tmp_path))
    assert outcomes(report)["terminals"] == "absent" and fake.terminals == []


def test_output_that_cannot_be_written_does_not_make_cleanup_raise(
    tmp_path, fake, monkeypatch
):
    def broken(*args, **kwargs):
        raise BrokenPipeError

    monkeypatch.setattr(cleanup, "print", broken, raising=False)
    fake.faults[("worktree", "rm")] = no_effect
    suite = owner(tmp_path)
    assert outcomes(cleanup.run_cleanup(suite))["worktree"] == "unresolved"
    assert saved(suite)["resources"]


# --- stop signals and the guarded suite lifetime, each run in its own child pytest -------------

REPO = Path(__file__).resolve().parents[2]
BY_HAND = "orca-ide worktree rm --worktree path:/scratch/wt --force"

CHILD_TESTS = """
import os
import signal
from pathlib import Path

import pytest

from tests.paid import cleanup, harness
from tests.paid import test_terminal_asks_real as real

TMP = Path(__file__).parent
MODE = os.environ["CHILD_MODE"].split()
SIGNAL = getattr(signal, "SIG" + os.environ["CHILD_SIGNAL"])
for name in ("AUTOMATION_S", "TERMINALS_S", "WORKTREE_S"):
    setattr(cleanup, name, float(os.environ["CHILD_WINDOW"]))
# what this child inherited must not decide the test
signal.signal(
    SIGNAL,
    signal.SIG_IGN
    if "ignored" in MODE
    else signal.default_int_handler
    if SIGNAL == signal.SIGINT
    else signal.SIG_DFL,
)
if "no-handler" in MODE:
    cleanup.StopSignals.__enter__ = lambda self: self


def log(word):
    with (TMP / "events").open("a") as out:
        out.write(word + "\\n")


def send():
    os.kill(os.getpid(), SIGNAL)


@pytest.fixture(scope="module")
def suite():
    s = harness.Suite(repo=TMP, work=TMP / "work", evidence=TMP / "ev")
    s.halted, s.notes = "", {}
    s.check_budget = lambda case=None: None

    def setup():
        log("setup")
        s.worktree, s.worktree_name = Path("/scratch/wt"), "wt"
        s.sessions.append(harness.Session("coordinator", "sonnet", "sid", "h"))
        s.costs = {"coordinator": {}}
        if "setup" in MODE:
            send()
        if "setup-error" in MODE:
            raise harness.HarnessError("setup broke here")

    s.setup = setup
    yield from cleanup.guarded(s)


def test_one(suite):
    with real.case(suite, "C1"):
        log("one")
        suite.sessions.append(harness.Session("worker", "haiku", "sid-w", "h-w"))
        try:
            if "case" in MODE:
                send()
        finally:
            if "replace" in MODE:
                raise RuntimeError("the unwinding case broke")
        assert "fail-case" not in MODE, "the case failed here"


def test_two(suite):
    with real.case(suite, "C2"):
        log("two")
    if "last" in MODE:
        send()
"""

CHILD_CONFTEST = """
import os
import signal


def pytest_runtest_logfinish(nodeid, location):
    mode = os.environ["CHILD_MODE"].split()
    if "between" in mode and nodeid.endswith("test_one"):
        os.kill(os.getpid(), getattr(signal, "SIG" + os.environ["CHILD_SIGNAL"]))


def pytest_unconfigure(config):
    with open("events", "a") as out:
        out.write(f"restored {signal.getsignal(signal.SIGTERM) == signal.SIG_DFL}\\n")
    if "after" in os.environ["CHILD_MODE"].split():
        os.kill(os.getpid(), signal.SIGTERM)
"""

# $PPID is the child pytest, which leads its own process group
CHILD_ORCA = """
echo "$1 $2" >> calls
ok='{"ok":true,"result":{}}'
case "$1 $2" in
  "worktree rm")
    case "$FAKE" in
      *kill*) kill -TERM "$PPID" ;;
      *group*) /usr/bin/kill -TERM -- "-$PPID"; sleep 1 ;;
      *hang*) kill -TERM "$PPID"; exec sleep 600 ;;  # far past the bound the test asserts
    esac
    echo done >> removed
    echo "$ok" ;;
  "worktree list")
    case "$FAKE" in
      *stuck*) echo '{"ok":true,"result":{"worktrees":[{"path":"/scratch/wt"}]}}' ;;
      *) echo '{"ok":true,"result":{"worktrees":[]}}' ;;
    esac ;;
  "terminal list") echo '{"ok":true,"result":{"terminals":[]}}' ;;
  *) echo "$ok" ;;
esac
"""


class Child:
    """One finished child pytest run, started with the guide's pytest options."""

    def __init__(self, folder, mode="", sig="TERM", fake="", window=20):
        folder.mkdir(exist_ok=True)
        (folder / "test_child.py").write_text(CHILD_TESTS)
        (folder / "conftest.py").write_text(CHILD_CONFTEST)
        env = {
            **os.environ,
            "PYTHONPATH": str(REPO),
            "PYTHONDONTWRITEBYTECODE": "1",
            "ORCA_CLI_COMMAND": script(folder, CHILD_ORCA),
            "CHILD_MODE": mode,
            "CHILD_SIGNAL": sig,
            "CHILD_WINDOW": str(window),
            "FAKE": fake,
        }
        env.pop("IRONCLAUDE_PAID_RUN", None)
        env.pop("PYTEST_ADDOPTS", None)
        done = subprocess.run(
            [
                sys.executable,
                "-m",
                "pytest",
                "test_child.py",
                "-v",
                "-p",
                "no:cacheprovider",
            ],  # fmt: skip
            cwd=folder,
            env=env,
            capture_output=True,
            text=True,
            timeout=240,
            start_new_session=True,
        )
        self.folder = folder
        self.code, self.out = done.returncode, done.stdout + done.stderr

    def lines(self, name) -> list[str]:
        path = self.folder / name
        return path.read_text().splitlines() if path.is_file() else []

    @property
    def report(self) -> dict:
        return json.loads((self.folder / "ev" / "cleanup.json").read_text())

    @property
    def removals(self) -> int:
        return self.lines("calls").count("worktree rm")


@pytest.mark.parametrize("sig", ["TERM", "HUP", "INT", "QUIT"])
@pytest.mark.parametrize("where", ["setup", "case", "between"])
def test_a_stop_signal_cleans_up_once_and_starts_no_further_case(tmp_path, sig, where):
    child = Child(tmp_path, where, sig)
    assert child.code == 2, child.out
    assert child.removals == 1 and "two" not in child.lines("events")
    assert child.report["signals"] == [f"SIG{sig}"]
    assert child.report["lower_bound"] is True


@pytest.mark.parametrize("sig", ["TERM", "HUP"])
def test_without_the_handler_the_signal_kills_the_run_before_cleanup(tmp_path, sig):
    child = Child(tmp_path, "case no-handler", sig)
    assert child.code == -getattr(signal, f"SIG{sig}"), child.out
    assert child.removals == 0


@pytest.mark.parametrize("sig", ["HUP", "INT", "QUIT"])
def test_an_inherited_ignored_signal_stays_ignored(tmp_path, sig):
    child = Child(tmp_path, "case ignored", sig)
    assert child.code == 0, child.out
    assert child.lines("events") == ["setup", "one", "two", "restored True"]
    assert child.report["signals"] == []


def test_a_green_run_exits_zero_and_names_its_process(tmp_path):
    child = Child(tmp_path)
    assert child.code == 0, child.out
    assert [r["outcome"] for r in child.report["resources"]] == ["removed", "removed"]
    assert child.lines("events")[-1] == "restored True"
    pid, started = child.lines("ev/run.pid")
    assert int(pid) > 0 and re.fullmatch(r"\w{3} \w{3} +\d+ [\d:]{8} \d{4}", started)


def test_an_interrupted_session_is_not_costed_and_the_total_is_a_lower_bound(tmp_path):
    child = Child(tmp_path, "case")
    assert child.report["uncosted_sessions"] == ["worker"]
    assert child.report["lower_bound"] is True


def test_a_green_run_with_something_unresolved_exits_one(tmp_path):
    child = Child(tmp_path, fake="stuck")
    assert child.code == 1, child.out
    assert "CleanupFailed" in child.out and BY_HAND in child.out


def test_a_case_failure_stays_the_first_report_beside_the_cleanup_error(tmp_path):
    child = Child(tmp_path, "fail-case", fake="stuck")
    assert child.code == 1, child.out
    first = child.out.index("the case failed here")
    assert "CleanupFailed" in child.out and child.out.index("ERRORS") < child.out.index(
        "CleanupFailed"
    )
    assert first > 0 and "1 failed" in child.out and "1 error" in child.out


def test_a_setup_error_is_raised_and_not_replaced_by_the_cleanup_report(tmp_path):
    child = Child(tmp_path, "setup-error", fake="stuck")
    assert child.code == 1, child.out
    assert "setup broke here" in child.out and "CleanupFailed" not in child.out
    assert BY_HAND in child.out and child.report["resources"]


def test_a_signal_during_normal_cleanup_lets_it_finish_and_then_fails(tmp_path):
    child = Child(tmp_path, fake="kill")
    assert child.code == 1, child.out
    assert child.removals == 1 and child.lines("removed") == ["done"]
    assert "CleanupFailed" in child.out and child.report["signals"] == ["SIGTERM"]


@pytest.mark.parametrize(
    "mode, fake, code",
    [
        ("setup", "stuck", 2),
        ("case", "stuck", 2),
        ("case replace", "stuck", 2),
        ("last", "stuck", 2),
        ("", "stuck kill", 1),
        ("case after", "stuck", 2),
    ],
    ids=[
        "during setup",
        "during a case",
        "replaced by another error",
        "after the last case",
        "during cleanup",
        "second signal after the suite ended",
    ],
)
def test_every_stop_path_prints_the_command_to_run_by_hand(tmp_path, mode, fake, code):
    child = Child(tmp_path, mode, fake=fake)
    assert child.code == code, child.out
    assert BY_HAND in child.out and child.removals == 1
    if code == 2:
        assert "CleanupFailed" not in child.out


def test_a_second_group_wide_signal_does_not_stop_the_removal(tmp_path):
    child = Child(tmp_path, "case", fake="group")
    assert child.code == 2, child.out
    assert child.lines("removed") == ["done"]
    assert child.report["signals"] == ["SIGTERM", "SIGTERM"]


def test_a_hanging_call_and_a_second_signal_still_end_with_a_report(tmp_path):
    started = time.monotonic()
    child = Child(tmp_path, "case", fake="hang", window=4)
    assert time.monotonic() - started < 120
    assert child.code == 2, child.out
    assert child.report["signals"] == ["SIGTERM", "SIGTERM"]
    assert {r["kind"]: r["outcome"] for r in child.report["resources"]} == {
        "terminals": "removed",
        "worktree": "absent",
    }


def test_an_error_that_replaces_the_stop_still_starts_no_second_case(tmp_path):
    child = Child(tmp_path, "case replace")
    assert child.code == 2, child.out
    assert child.lines("events")[:2] == ["setup", "one"]
    assert "two" not in child.lines("events") and child.removals == 1


def test_the_real_suite_fixture_yields_through_guarded(
    tmp_path, tmp_path_factory, monkeypatch
):
    from tests.paid import test_terminal_asks_real as real

    seen = []

    def stand_in(suite):
        seen.append(suite)
        yield suite

    monkeypatch.setattr(real, "guarded", stand_in)
    monkeypatch.setenv("IRONCLAUDE_PAID_EVIDENCE", str(tmp_path / "ev"))
    assert list(inspect.unwrap(real.suite)(tmp_path_factory)) == seen
    assert len(seen) == 1 and seen[0].halted == "" and seen[0].notes == {}


# --- the guide's launch command, with a stand-in for the paid tests ------------------------------

GUIDE = REPO / "docs" / "developer-guide" / "paid-tests.md"
LAUNCH = """E="$PWD/.dev/eval-runs/paid-$(date -u +%Y%m%dT%H%M%SZ)"; mkdir -p "$E"
IRONCLAUDE_PAID_RUN=1 IRONCLAUDE_PAID_EVIDENCE="$E" setsid sh -c \\
  'uv run pytest tests/paid --paid-run -v -p no:cacheprovider; echo $? > "$IRONCLAUDE_PAID_EVIDENCE/exit-status"' \\
  < /dev/null > "$E/output.log" 2>&1 &
"""

STAND_IN = """
import os
import time
from pathlib import Path

import pytest

from tests.paid import cleanup, harness
from tests.paid import test_terminal_asks_real as real

TMP = Path(__file__).parent


@pytest.fixture(scope="module")
def suite():
    s = harness.Suite(
        repo=TMP, work=TMP / "work", evidence=Path(os.environ["IRONCLAUDE_PAID_EVIDENCE"])
    )
    s.halted, s.notes = "", {}
    s.check_budget = lambda case=None: None

    def setup():
        s.worktree, s.worktree_name = Path("/scratch/wt"), "wt"

    s.setup = setup
    yield from cleanup.guarded(s)


def test_one(suite):
    with real.case(suite, "C1"):
        (TMP / "ready").touch()
        time.sleep(300)
"""


def stand_in_launch(target: Path) -> str:
    """The guide's launch block with a stand-in instead of the paid tests and no paid switch.
    Anything but the expected block fails here, before a single line of it is run."""
    blocks = re.findall(r"```bash\n(.*?)```", GUIDE.read_text(), re.S)
    assert [b for b in blocks if "--paid-run" in b] == [LAUNCH], (
        "unexpected launch block"
    )
    block = LAUNCH
    for word, instead in (
        ("tests/paid", str(target)),
        (" --paid-run", ""),
        ("IRONCLAUDE_PAID_RUN=1 ", ""),
    ):
        assert block.count(word) == 1
        block = block.replace(word, instead)
    for word in ("tests/paid", "--paid-run", "IRONCLAUDE_PAID_RUN"):
        assert word not in block, f"{word} is still in the launch block"
    return block


def wait_until(check, seconds: float = 180) -> None:
    deadline = time.monotonic() + seconds
    while not check():
        assert time.monotonic() < deadline, "timed out"
        time.sleep(0.2)


def members(session: int) -> list[str]:
    done = subprocess.run(
        ["pgrep", "-s", str(session)], capture_output=True, text=True, check=False
    )
    return done.stdout.split()


@pytest.mark.skipif(shutil.which("setsid") is None, reason="needs setsid")
def test_the_guides_launch_survives_its_launcher_and_stops_on_term(tmp_path):
    (tmp_path / "test_stand_in.py").write_text(STAND_IN)
    block = stand_in_launch(tmp_path / "test_stand_in.py")
    env = {
        **os.environ,
        "UV_PROJECT": str(REPO),
        "UV_NO_SYNC": "1",
        "PYTHONPATH": str(REPO),
        "PYTHONDONTWRITEBYTECODE": "1",
        "ORCA_CLI_COMMAND": script(tmp_path, CHILD_ORCA),
        "FAKE": "",
    }
    for name in (
        "IRONCLAUDE_PAID_RUN",
        "IRONCLAUDE_PAID_EVIDENCE",
        "PYTEST_ADDOPTS",
        "VIRTUAL_ENV",
    ):
        env.pop(name, None)
    launcher = subprocess.Popen(
        ["bash", "-c", block + "sleep 300"],
        cwd=tmp_path,
        env=env,
        start_new_session=True,
    )
    session = 0
    try:
        wait_until((tmp_path / "ready").is_file)
        (evidence,) = (tmp_path / ".dev" / "eval-runs").iterdir()
        pid, started = (evidence / "run.pid").read_text().splitlines()
        session = os.getsid(int(pid))
        os.killpg(launcher.pid, signal.SIGKILL)
        launcher.wait(timeout=30)
        shown = subprocess.run(
            ["ps", "-ww", "-o", "lstart=,args=", "-p", pid],
            capture_output=True,
            text=True,
            check=True,
        ).stdout
        assert shown.startswith(started) and "pytest" in shown  # the guide's step 2
        assert not (evidence / "exit-status").exists()
        os.kill(int(pid), signal.SIGTERM)
        wait_until(lambda: (evidence / "exit-status").is_file())
        wait_until(lambda: not members(session), 30)
        assert (evidence / "exit-status").read_text().strip() == "2"
        assert "test_one" in (evidence / "output.log").read_text()
        report = json.loads((evidence / "cleanup.json").read_text())
        assert report["signals"] == ["SIGTERM"] and report["resources"]
    finally:
        for leftover in members(session) if session else []:
            os.kill(int(leftover), signal.SIGKILL)
        if launcher.poll() is None:
            os.killpg(launcher.pid, signal.SIGKILL)
            launcher.wait(timeout=30)
