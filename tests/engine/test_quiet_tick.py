"""The quiet tick and the single wake, end to end and offline (issue 1347, Task 11).

Each test runs the real ``run_tick`` and the real worker process against a temporary checkout. The
sweep is a stand-in that serves a scripted scan (``fake_modules.S_sweepstub``); ``coord_watch`` is the
real module; Orca is a fake executable that logs its argv and answers by a mode file. Shims named
``claude``, ``codex``, ``git``, ``orca`` and ``orca-ide`` sit first on ``PATH`` and log any call, so a
tick that started a model or one of those commands by name would show (a process started by absolute
path would not). The real sweep publication is Task 5.

The module finds the coordinator Run itself (issue 1347, follow-up): the fake Orca answers ``run-list``
with the ``COORD-IronClaude`` Run whatever the mode is, and the ``git`` shim answers the origin read
with a GitHub URL. ``Lab.calls()`` holds the sends only; ``Lab.reads()`` the ``run-list`` reads, and
``Lab.git()`` the shim's log, which must hold the one allowed origin read and nothing else.
"""

from __future__ import annotations

import json
import os
import sys
from datetime import datetime, timedelta, timezone
from pathlib import Path

import pytest

from superclaude.cli.coord_watch.policy import WATCH_ORCA, WATCH_READ_GIT
from superclaude.cli.engine import state
from superclaude.cli.engine.allowlist import check
from superclaude.cli.engine.worker import run_tick

from . import fake_modules

HERE = Path(__file__).resolve().parent
T0 = datetime(2026, 12, 14, 10, 0, 0, tzinfo=timezone.utc)
SPECS = [fake_modules.S_sweepstub]
REFS = ["fake_modules:S_sweepstub", "superclaude.cli.coord_watch.module:SPEC"]
BASE = [["orca:d1", "working", None]]
NEW_ROW = [*BASE, ["orca:d2", "working", None]]
ASKING = [*BASE, ["orca:d2", "waiting", "a"]]
IDLE = [["orca:d1", "idle", None]]
HEADER = "[SWEEP-CHANGE] "

FAKE_ORCA = f"""#!{sys.executable}
import json, os, sys
with open(os.environ["FAKE_ORCA_LOG"], "a") as log:
    log.write(json.dumps(sys.argv[1:]) + "\\n")
mode = open(os.environ["FAKE_ORCA_MODE_FILE"]).read().strip()
if sys.argv[1:3] == ["orchestration", "run-list"]:  # the lookup of the coordinator Run
    print('{{"ok":true,"result":{{"runs":[{{"id":"run_0123456789ab","objective":"COORD-IronClaude: relay"}}]}}}}')
elif mode == "accept":
    print('{{"ok":true,"result":{{"id":"m1"}}}}')
elif mode == "refuse":
    print('{{"ok":false,"error":{{"message":"no such run"}}}}')
    sys.exit(1)
else:
    print("this is not json")
"""
SHIM = '#!/bin/sh\necho "$0 $@" >> "$SHIM_LOG"\n'
GIT_SHIM = SHIM + 'echo "https://github.com/IronbellyOrg/IronClaude.git"\n'


def at(seconds: int) -> str:
    return (T0 + timedelta(seconds=seconds)).strftime("%Y-%m-%dT%H:%M:%SZ")


class Lab:
    def __init__(self, tmp_path: Path, monkeypatch) -> None:
        from superclaude.cli.coord_watch import module as watch_module

        self.specs = [*SPECS, watch_module.SPEC]
        self.root = (tmp_path / "checkout").resolve()
        self.root.mkdir()
        self.xdg = tmp_path / "xdg"
        self.xdg.mkdir()
        self.script = tmp_path / "scan.json"
        self.mode = tmp_path / "mode.txt"
        self.log = tmp_path / "orca-calls.log"
        self.shims = tmp_path / "shims.log"
        exe = tmp_path / "fake-orca"
        exe.write_text(FAKE_ORCA)
        exe.chmod(0o755)
        bin_dir = tmp_path / "bin"
        bin_dir.mkdir()
        self.bin = bin_dir
        for name in ("claude", "codex", "git", "orca", "orca-ide"):
            (bin_dir / name).write_text(GIT_SHIM if name == "git" else SHIM)
            (bin_dir / name).chmod(0o755)
        monkeypatch.setenv("SHIM_LOG", str(self.shims))
        monkeypatch.setenv("PATH", f"{bin_dir}{os.pathsep}{os.environ['PATH']}")
        monkeypatch.setenv(
            "PYTHONPATH", f"{HERE}{os.pathsep}{os.environ.get('PYTHONPATH', '')}"
        )
        monkeypatch.setenv(fake_modules.ROWS_ENV, str(self.script))
        monkeypatch.setenv("ORCA_CLI_COMMAND", str(exe))
        monkeypatch.setenv("FAKE_ORCA_LOG", str(self.log))
        monkeypatch.setenv("FAKE_ORCA_MODE_FILE", str(self.mode))
        monkeypatch.syspath_prepend(str(HERE))
        self.base = datetime.now(timezone.utc)
        self.k = 0

    def tick(
        self, rows, *, t: int, mode="accept", only=None, fail=False, incomplete=False
    ):
        """One engine tick whose scan has ``rows`` and was observed ``t`` seconds after T0."""
        self.k += 1
        self.script.write_text(
            json.dumps(
                {
                    "rows": rows,
                    "observed_at": at(t),
                    "fail": fail,
                    "incomplete": incomplete,
                }
            )
        )
        self.mode.write_text(mode)
        moment = self.base + timedelta(
            seconds=400 * self.k
        )  # every module is due again
        return run_tick(
            self.root,
            specs=self.specs,
            refs=REFS,
            only=only,
            state_home=self.xdg,
            now=lambda: moment,
        )

    def every_call(self) -> list[list[str]]:
        if not self.log.exists():
            return []
        return [json.loads(line) for line in self.log.read_text().splitlines()]

    def reads(self) -> list[list[str]]:
        """The ``run-list`` reads of the coordinator-Run lookup, one per tick that ran the watcher."""
        return [a for a in self.every_call() if a[:2] == ["orchestration", "run-list"]]

    def calls(self) -> list[list[str]]:
        """The sends: every logged call that is not that read."""
        return [a for a in self.every_call() if a[:2] != ["orchestration", "run-list"]]

    def git(self) -> list[str]:
        """The lines the ``git`` shim logged; only ``git`` ran, the other shims never did."""
        if not self.shims.exists():
            return []
        return self.shims.read_text().splitlines()

    def origin_read(self) -> str:
        return f"{self.bin / 'git'} -C {self.root} remote get-url origin"

    def sent(self) -> list[dict]:
        """Each send as ``{subject, body, payload}``."""
        found = []
        for argv in self.calls():
            value = lambda flag: argv[argv.index(flag) + 1]  # noqa: E731
            found.append(
                {
                    "subject": value("--subject"),
                    "body": value("--body"),
                    "payload": json.loads(value("--payload")),
                }
            )
        return found

    def folder(self, name: str) -> Path:
        key = state.root_key(self.root)
        return state.module_state_path(key, name, self.xdg).parent

    def statuses(self, result) -> dict[str, str]:
        return {row["name"]: row["status"] for row in result.modules}


@pytest.fixture
def lab(tmp_path, monkeypatch):
    lab = Lab(tmp_path, monkeypatch)
    yield lab
    # the process record: the only commands any tick started are the allowed send, the ``run-list``
    # read and the one origin read, never a model and never another command by name
    assert set(lab.git()) <= {lab.origin_read()}, lab.shims.read_text()
    for argv in lab.every_call():
        check(WATCH_ORCA, argv)
    for line in lab.git():
        check(WATCH_READ_GIT, line.split()[1:])


def test_an_unchanged_scan_twice_sends_nothing_and_publishes_nothing(lab):
    first = lab.tick(BASE, t=0)
    second = lab.tick(BASE, t=300)

    assert lab.statuses(first) == {"sweep": "success", "coord_watch": "success"}
    assert lab.statuses(second) == {"sweep": "success", "coord_watch": "success"}
    assert lab.calls() == []
    assert not (
        lab.root / ".dev"
    ).exists()  # no sweep output folder, no new file in the checkout
    assert sorted(p.name for p in lab.root.iterdir()) == []


def test_one_new_row_sends_exactly_one_message_with_the_event_id_in_its_first_line(lab):
    lab.tick(BASE, t=0)

    lab.tick(NEW_ROW, t=300)
    lab.tick(
        NEW_ROW, t=600
    )  # the same scan again: the baseline moved, nothing more to say

    [event] = lab.sent()
    event_id = event["payload"]["event_id"]
    assert event["body"].splitlines()[0] == f"{HEADER}{event_id}"
    assert event["subject"].endswith(event_id)
    assert [c["row_id"] for c in event["payload"]["changes"]] == ["orca:d2"]
    assert event["payload"]["kinds"] == ["new_row"]
    assert event["payload"]["source"] == "coord-watch"


def test_a_refused_send_is_resent_first_with_the_same_event_id_and_then_accepted_once(
    lab,
):
    lab.tick(BASE, t=0)

    lab.tick(NEW_ROW, t=300, mode="refuse")
    after_refusal = lab.sent()
    lab.tick(NEW_ROW, t=600, mode="accept")
    lab.tick(NEW_ROW, t=900, mode="accept")

    sent = lab.sent()
    assert len(after_refusal) == 1 and len(sent) == 2  # accepted once, then silence
    assert sent[0]["payload"]["event_id"] == sent[1]["payload"]["event_id"]
    assert sent[0]["body"] == sent[1]["body"]


def test_an_uncertain_send_is_resent_with_duplicate_possible_true(lab):
    lab.tick(BASE, t=0)

    lab.tick(NEW_ROW, t=300, mode="garbage")
    lab.tick(NEW_ROW, t=600, mode="accept")

    first, second = lab.sent()
    assert first["payload"]["event_id"] == second["payload"]["event_id"]
    assert "duplicate_possible" not in first["payload"]
    assert second["payload"]["duplicate_possible"] is True


def test_a_failed_sweep_tick_leaves_the_watchers_state_untouched(lab):
    lab.tick(BASE, t=0)
    watch = lab.folder("coord_watch")
    before = {p.name: p.read_bytes() for p in watch.iterdir()}

    result = lab.tick(ASKING, t=300, fail=True)

    assert lab.statuses(result).get("sweep") == "failed"
    # the watcher was not run: its folder, its record included, is byte for byte what it was
    assert {p.name: p.read_bytes() for p in watch.iterdir()} == before
    assert {"state.json", "watch.json"} <= set(before)
    assert lab.calls() == []


def test_a_tick_run_with_module_sweep_never_runs_the_watcher_and_sends_nothing(lab):
    lab.tick(BASE, t=0)
    watch = lab.folder("coord_watch")
    before = {p.name: p.read_bytes() for p in watch.iterdir()}

    result = lab.tick(ASKING, t=300, only="sweep")

    assert lab.statuses(result) == {"sweep": "success"}
    assert lab.calls() == []
    assert {p.name: p.read_bytes() for p in watch.iterdir()} == before


def test_a_class_change_is_confirmed_across_quiet_ticks_and_sends_one_wake_after_the_floor(
    lab,
):
    lab.tick(BASE, t=0)

    lab.tick(IDLE, t=60)  # a candidate starts
    lab.tick(IDLE, t=180)  # 120 s of 240: still quiet
    assert lab.calls() == []
    lab.tick(IDLE, t=299)  # one second short of the floor
    assert lab.calls() == []
    lab.tick(IDLE, t=300)  # 240 s after the first sighting
    lab.tick(IDLE, t=600)

    [event] = lab.sent()
    [change] = event["payload"]["changes"]
    assert (change["kind"], change["row_id"]) == ("class_changed", "orca:d1")
    assert change["from"] == {"class": "working"} and change["to"] == {"class": "idle"}
    assert not (
        lab.root / ".dev"
    ).exists()  # the stand-in published no pair, and none was needed


def test_a_first_scan_with_an_outstanding_decision_sends_one_capped_bootstrap_of_it(
    lab,
):
    lab.tick(ASKING, t=0)
    lab.tick(ASKING, t=300)

    [event] = lab.sent()
    [change] = event["payload"]["changes"]
    assert change["kind"] == "bootstrap" and change["full_state"] is False
    assert [r["row_id"] for r in change["rows"]] == ["orca:d2"]  # the decision only
    assert event["body"].splitlines()[0] == f"{HEADER}{event['payload']['event_id']}"


def test_a_refused_first_bootstrap_is_resent_as_the_same_bootstrap_not_as_new_rows(lab):
    lab.tick(ASKING, t=0, mode="refuse")
    lab.tick(ASKING, t=300, mode="accept")
    lab.tick(ASKING, t=600, mode="accept")

    first, second = lab.sent()
    assert first["payload"]["event_id"] == second["payload"]["event_id"]
    assert [c["kind"] for c in second["payload"]["changes"]] == ["bootstrap"]
    assert len(lab.sent()) == 2  # the seed rows were in the baseline from the start


def test_a_host_whose_scans_never_complete_shows_not_seeded_and_never_looks_healthy(
    lab,
):
    lab.tick(BASE, t=0, incomplete=True)
    result = lab.tick(ASKING, t=300, incomplete=True)

    row = next(r for r in result.modules if r["name"] == "coord_watch")
    assert (row["status"], row["reason_code"]) == ("degraded", "not_seeded")
    assert not (lab.folder("coord_watch") / "watch.json").exists()  # nothing was seeded
    assert lab.calls() == []
    record, _ = state.read_module_state(
        state.module_state_path(state.root_key(lab.root), "coord_watch", lab.xdg)
    )
    assert record.last_complete_scan_at is None  # so `engine status` calls it unhealthy

    lab.tick(
        BASE, t=600
    )  # the first complete scan seeds it and the module is healthy again
    record, _ = state.read_module_state(
        state.module_state_path(state.root_key(lab.root), "coord_watch", lab.xdg)
    )
    assert record.status == "success" and record.last_complete_scan_at is not None
    assert (lab.folder("coord_watch") / "watch.json").exists()


def test_every_process_the_ticks_start_is_the_allowed_send_and_none_is_a_model(lab):
    lab.tick(BASE, t=0)
    lab.tick(NEW_ROW, t=300)

    calls = lab.calls()
    assert len(calls) == 1
    check(WATCH_ORCA, calls[0])
    # no claude, codex, orca or orca-ide was run: the shim log holds only the origin read, once per tick
    assert lab.git() == [lab.origin_read()] * 2
    assert (
        len(lab.reads()) == 2
    )  # one ``run-list`` per tick, nothing else was asked of Orca


def test_a_tick_without_a_usable_watcher_run_reads_nothing_and_a_sweep_only_tick_neither(
    lab,
):
    lab.tick(BASE, t=0)  # 1 lookup
    lab.tick(BASE, t=300, only="sweep")  # the watcher does not run
    lab.tick(ASKING, t=600, fail=True)  # the sweep fails: the watcher does not run
    assert len(lab.reads()) == 1 and lab.git() == [lab.origin_read()]

    lab.tick(BASE, t=900)  # 2 lookups

    assert len(lab.reads()) == 2 and lab.git() == [lab.origin_read()] * 2
    assert lab.calls() == []
