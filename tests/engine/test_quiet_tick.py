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
import re
import subprocess
import sys
import time
from datetime import datetime, timedelta, timezone
from pathlib import Path

import pytest

from superclaude.cli.coord_watch.policy import WATCH_ORCA, WATCH_READ_GIT
from superclaude.cli.engine import state
from superclaude.cli.engine.allowlist import check
from superclaude.cli.engine.worker import run_tick
from superclaude.cli.sweep import probes
from superclaude.cli.sweep.classify import (
    NOTE_CONTRACT_UNREADABLE,
    NOTE_EXITED_UNREADABLE,
)

from . import fake_modules

HERE = Path(__file__).resolve().parent
T0 = datetime(2026, 12, 14, 10, 0, 0, tzinfo=timezone.utc)
SPECS = [fake_modules.S_sweepstub]
REFS = ["fake_modules:S_sweepstub", "superclaude.cli.coord_watch.module:SPEC"]
BASE = [["orca:d1", "working", None]]
NEW_ROW = [*BASE, ["orca:d2", "finished", None]]
ASKING = [*BASE, ["orca:d2", "waiting on a person", "a"]]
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
        self,
        rows,
        *,
        t: int,
        mode="accept",
        only=None,
        fail=False,
        incomplete=False,
        sources=None,
        scope_root=None,
    ):
        """One engine tick whose scan has ``rows`` and was observed ``t`` seconds after T0.

        ``sources`` is a list of ``{"name", "unscanned"?}`` entries added to the scan's sources;
        ``scope_root`` names another checkout, which makes the payload unusable for the watcher.
        """
        self.k += 1
        script = {
            "rows": rows,
            "observed_at": at(t),
            "fail": fail,
            "incomplete": incomplete,
        }
        if sources is not None:
            script["sources"] = sources
        if scope_root is not None:
            script["scope_root"] = scope_root
        self.script.write_text(json.dumps(script))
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


def test_a_first_scan_with_an_outstanding_decision_sends_no_bootstrap(lab):
    """Issue 989 (FR-027): the decision bootstrap is muted; `asks outstanding` shows the decision."""
    lab.tick(ASKING, t=0, mode="refuse")
    lab.tick(ASKING, t=300)

    assert lab.sent() == [] and lab.calls() == []


def test_a_seeded_decision_stays_silent_and_a_later_non_decision_row_is_still_announced(
    lab,
):
    later = [*ASKING, ["orca:d3", "finished", None]]
    lab.tick(ASKING, t=0)
    lab.tick(ASKING, t=300)
    assert lab.sent() == []  # the seed rows were in the baseline from the start

    lab.tick(later, t=600)

    [event] = lab.sent()
    assert [(c["kind"], c["row_id"]) for c in event["payload"]["changes"]] == [
        ("new_row", "orca:d3")
    ]
    assert event["body"].splitlines()[0] == f"{HEADER}{event['payload']['event_id']}"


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


# --- the not_seeded fault notice (issue 1347, stage 2, Task 7) -----------------------------------------

FAULT_HEAD = re.compile(
    r"^\[SWEEP-CHANGE\] (?P<id>[0-9a-f]{16}) watcher not seeded after 3 ticks: (?P<rest>.*)$"
)


def fault_of(lab) -> dict:
    return json.loads((lab.folder("coord_watch") / "fault.json").read_text())


def plant_fault(lab, **record) -> bytes:
    path = lab.folder("coord_watch") / "fault.json"
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(
        json.dumps({"version": 1, "episode": 1, "count": 0, "notice": None, **record})
    )
    return path.read_bytes()


def test_three_failing_ticks_with_an_accepting_orca_send_exactly_one_notice(lab):
    for t in (0, 300):
        lab.tick(ASKING, t=t, incomplete=True)
    assert lab.calls() == []  # two failures are not a fault yet
    assert fault_of(lab)["count"] == 2 and fault_of(lab)["notice"] is None

    lab.tick(ASKING, t=600, incomplete=True)
    lab.tick(ASKING, t=900, incomplete=True)
    lab.tick(ASKING, t=1200, incomplete=True)

    [event] = lab.sent()  # accepted at once: never sent again
    assert event["payload"]["kinds"] == ["watch_fault"]
    assert event["payload"]["source"] == "coord-watch"
    assert FAULT_HEAD.match(event["body"])
    assert event["subject"] == f"Sweep change {event['payload']['event_id']}"
    fault = fault_of(lab)
    assert fault["count"] == 5 and fault["notice"]["accepted"] is True
    assert fault["notice"]["tries"] == 1
    assert not (lab.folder("coord_watch") / "watch.json").exists()  # still not seeded


def test_not_seeded_notice_replay_across_restart(lab):
    lab.tick(ASKING, t=0, incomplete=True)
    lab.tick(ASKING, t=300, incomplete=True)
    assert lab.sent() == []

    lab.tick(ASKING, t=600, incomplete=True, mode="garbage")  # uncertain
    [first] = lab.sent()
    assert fault_of(lab)["notice"]["accepted"] is False
    assert fault_of(lab)["notice"]["tries"] == 1

    # every tick is a new worker process, so this is the restart: the same notice goes again
    result = lab.tick(ASKING, t=900, incomplete=True, mode="accept")
    first, second = lab.sent()
    assert second["subject"] == first["subject"] and second["body"] == first["body"]
    assert second["payload"]["event_id"] == first["payload"]["event_id"]
    assert "duplicate_possible" not in first["payload"]
    assert second["payload"]["duplicate_possible"] is True
    assert {
        k: v for k, v in second["payload"].items() if k != "duplicate_possible"
    } == (first["payload"])
    notice = fault_of(lab)["notice"]
    assert (notice["accepted"], notice["tries"]) == (True, 2)
    row = next(r for r in result.modules if r["name"] == "coord_watch")
    assert (row["status"], row["reason_code"]) == ("degraded", "not_seeded")

    lab.tick(ASKING, t=1200, incomplete=True)
    assert len(lab.sent()) == 2  # accepted: nothing more while the episode lasts

    seeded = lab.tick(BASE, t=1500)  # the first seeded tick closes the episode
    assert (lab.folder("coord_watch") / "watch.json").exists()
    row = next(r for r in seeded.modules if r["name"] == "coord_watch")
    assert (row["status"], row["reason_code"]) == ("success", None)
    fault = fault_of(lab)
    assert (fault["episode"], fault["count"], fault["notice"]) == (2, 0, None)
    lab.tick(
        NEW_ROW, t=1800
    )  # a real change after it is the ordinary wake, never a second notice
    kinds = [e["payload"]["kinds"] for e in lab.sent()]
    assert kinds == [["watch_fault"], ["watch_fault"], ["new_row"]]


def test_a_seeded_tick_drops_an_unsent_notice_of_the_closed_episode(lab):
    lab.tick(ASKING, t=0, incomplete=True)
    lab.tick(ASKING, t=300, incomplete=True)
    lab.tick(ASKING, t=600, incomplete=True, mode="refuse")
    assert fault_of(lab)["notice"]["accepted"] is False

    lab.tick(BASE, t=900)
    lab.tick(BASE, t=1200)

    assert (
        len(lab.sent()) == 1
    )  # only the refused try: a seeded host is not "not seeded"
    assert fault_of(lab)["notice"] is None


def test_the_notice_body_names_the_unread_count_and_at_most_five_gaps(lab):
    gaps = [{"name": f"gap {n}", "unscanned": "outside root"} for n in range(7)]
    for t in (0, 300, 600):
        lab.tick(ASKING, t=t, incomplete=True, sources=gaps)

    [event] = lab.sent()
    found = FAULT_HEAD.match(event["body"])
    assert found and "\n" not in event["body"]  # one line
    assert found["rest"] == "0, orca worker-list, gap 0, gap 1, gap 2, gap 3"


def test_failed_tick_never_resets_state_files(lab):
    lab.tick(BASE, t=0)  # seeds watch.json
    folder = lab.folder("coord_watch")
    watch = json.loads((folder / "watch.json").read_text())
    watch["consecutive_unreadable"] = 1
    (folder / "watch.json").write_text(json.dumps(watch))
    notice = {
        "event_id": "0123456789abcdef",
        "subject": "Sweep change 0123456789abcdef",
        "body": f"{HEADER}0123456789abcdef watcher not seeded after 3 ticks: 4, gap",
        "accepted": False,
        "tries": 2,
    }
    planted = plant_fault(lab, count=7, notice=notice)

    failed = lab.tick(
        ASKING, t=300, fail=True
    )  # the sweep fails: the watcher does not run
    assert lab.statuses(failed).get("sweep") == "failed"
    assert (folder / "fault.json").read_bytes() == planted
    assert json.loads((folder / "watch.json").read_text()) == watch

    lab.tick(ASKING, t=600, scope_root=str(lab.root.parent))  # a payload it cannot use
    watch_now = json.loads((folder / "watch.json").read_text())
    assert watch_now["consecutive_unreadable"] >= 1  # it may rise, it is never reset
    assert watch_now["baseline"] == watch["baseline"]
    assert (folder / "fault.json").read_bytes() == planted  # not touched, not reset
    assert lab.calls() == []

    # a not_seeded tick: the state file is missing, the fault count may rise and is never reset
    (folder / "watch.json").unlink()
    lab.tick(ASKING, t=1200, incomplete=True, mode="refuse")
    after = fault_of(lab)
    assert after["count"] == 8 and after["notice"]["event_id"] == notice["event_id"]
    assert after["notice"]["tries"] == 3 and after["notice"]["accepted"] is False


def test_unusable_payload_without_state_is_shown_not_counted(lab, monkeypatch):
    from click.testing import CliRunner

    from superclaude.cli.main import main

    planted = plant_fault(lab, count=1)
    for t in (0, 300, 600, 900):
        result = lab.tick(BASE, t=t, scope_root=str(lab.root.parent))

    row = next(r for r in result.modules if r["name"] == "coord_watch")
    assert (row["status"], row["reason_code"]) == ("degraded", "input_unusable")
    folder = lab.folder("coord_watch")
    assert (folder / "fault.json").read_bytes() == planted  # the counter is unchanged
    assert not (folder / "watch.json").exists()
    assert lab.calls() == []  # no notice, however many ticks

    monkeypatch.setenv("XDG_STATE_HOME", str(lab.xdg))
    shown = CliRunner().invoke(main, ["engine", "status", "--root", str(lab.root)])
    json_view = CliRunner().invoke(
        main, ["engine", "status", "--root", str(lab.root), "--json"]
    )
    line = next(x for x in shown.stdout.splitlines() if x.startswith("coord_watch:"))
    assert "reason_code=input_unusable" in line
    module = next(
        m for m in json.loads(json_view.stdout)["modules"] if m["name"] == "coord_watch"
    )
    assert module["state"]["reason_code"] == "input_unusable"


# --- the host shape of 2026-12-15: old finished workers nobody can read (issue 1347, stage 2, Task 3) ---


def old_worker(row_id, *notes):
    return [row_id, "finished", None, {"lifecycle": "settled", "notes": list(notes)}]


def worker_list(unscanned=None, name=f"orca worker-list {fake_modules.STUB_RUN}"):
    """A worker-list source of the scan; with no reason it is a list read without a gap."""
    return {"name": name, "unscanned": unscanned}


def host_shape():
    """14 old finished workers, as on the host: 9 with an unreadable contract, 5 with the exit note only."""
    rows = [old_worker(f"orca:c{n}", NOTE_CONTRACT_UNREADABLE) for n in range(9)]
    rows += [old_worker(f"orca:e{n}", NOTE_EXITED_UNREADABLE) for n in range(5)]
    sources = [
        {"name": f"contract c{n}", "unscanned": "contract not readable"}
        for n in range(9)
    ]
    return [*BASE, *rows], [worker_list(), *sources]


def test_host_shape_seeds_through_run_tick(lab):
    rows, sources = host_shape()

    first = lab.tick(rows, t=0, sources=sources)
    second = lab.tick(rows, t=300, sources=sources)

    for result in (first, second):
        row = next(r for r in result.modules if r["name"] == "coord_watch")
        assert (row["status"], row["reason_code"]) == ("success", None)
    watch = json.loads((lab.folder("coord_watch") / "watch.json").read_text())
    assert len(rows) == 15 and "orca:c0" in json.dumps(watch)
    assert lab.calls() == []  # the seed and the quiet tick after it send nothing


@pytest.mark.parametrize(
    "blocker",
    [
        {"name": "contract c0", "unscanned": "outside root"},
        {"name": "contract c0", "unscanned": "kept copy refused: hash mismatch"},
        {"name": "orca worker-show c0", "unscanned": "show cap reached (3 of 9)"},
        {"name": "orca worker-show c0", "unscanned": "time budget reached (90 s)"},
        {"name": "claude project key file.jsonl", "unscanned": "scan cap"},
        {"name": "transcript /x/y.jsonl", "unscanned": "transcript not readable"},
        {
            "name": f"orca worker-list {fake_modules.STUB_RUN} page 2",
            "unscanned": "cut",
        },
    ],
    ids=[
        "outside-root",
        "kept-copy-refused",
        "show-cap",
        "time-budget",
        "ask-transcript-scan-cap",
        "transcript-source",
        "worker-list-gap",
    ],
)
def test_retired_exemption_preserves_blockers(lab, blocker):
    rows, sources = host_shape()

    result = lab.tick(rows, t=0, sources=[*sources, blocker])

    row = next(r for r in result.modules if r["name"] == "coord_watch")
    assert (row["status"], row["reason_code"]) == ("degraded", "not_seeded")
    assert not (lab.folder("coord_watch") / "watch.json").exists()
    assert lab.calls() == []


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


# --- the REAL sweep module, through the real worker (issue 1347, stage 2, Task 1) ---------------------
# The tests above use a stand-in sweep. These run ``superclaude.cli.sweep.module`` itself: a real git
# checkout, a fake Orca that answers the sweep's three reads with an empty Run, a Run ledger that names
# that Run, and no Orca identity, so the sweep takes the ledger Run as the engine's cron tick does.

REAL_REFS = ["superclaude.cli.sweep.module:SPEC"]
REAL_RUN = "run_0123456789ab"

FAKE_SWEEP_ORCA = f"""#!{sys.executable}
import json, os, sys
with open(os.environ["FAKE_ORCA_LOG"], "a") as log:
    log.write(json.dumps(sys.argv[1:]) + "\\n")
answers = {{"worker-list": {{"workers": []}}, "task-list": {{"tasks": []}}, "ps": {{"worktrees": []}}}}
result = answers.get(sys.argv[2]) if len(sys.argv) > 2 else None
if result is None:
    sys.exit(1)
print(json.dumps({{"ok": True, "result": result}}))
"""


class RealSweepLab:
    def __init__(self, tmp_path: Path, monkeypatch) -> None:
        from superclaude.cli.sweep.ledger import compute_counts

        self.root = (tmp_path / "checkout").resolve()
        self.root.mkdir()
        subprocess.run(["git", "init", "-q", str(self.root)], check=True)
        self.home = tmp_path / "home"
        (self.home / ".local" / "state").mkdir(parents=True)
        self.xdg = tmp_path / "xdg"
        self.xdg.mkdir()
        self.log = tmp_path / "orca-calls.log"
        self.shims = tmp_path / "shims.log"
        exe = tmp_path / "fake-orca"
        exe.write_text(FAKE_SWEEP_ORCA)
        exe.chmod(0o755)
        bin_dir = tmp_path / "bin"
        bin_dir.mkdir()
        for name in ("claude", "codex", "orca", "orca-ide"):
            (bin_dir / name).write_text(SHIM)
            (bin_dir / name).chmod(0o755)
        entries = [{"id": REAL_RUN, "source": "build", "reasons": ["new"]}]
        ledger = tmp_path / "run-ledger.json"
        ledger.write_text(
            json.dumps(
                {
                    "version": 1,
                    "generated_at": "2026-12-14T10:00:00Z",
                    "orca": {"runs_listed": 0, "worktrees_listed": 0},
                    "counts": compute_counts(entries),
                    "runs": entries,
                }
            )
        )
        for name in ("ORCA_AGENT_SESSION_ID", "ORCA_TERMINAL_HANDLE"):
            monkeypatch.delenv(name, raising=False)
        monkeypatch.setenv("SHIM_LOG", str(self.shims))
        monkeypatch.setenv("PATH", f"{bin_dir}{os.pathsep}{os.environ['PATH']}")
        monkeypatch.setenv("HOME", str(self.home))
        monkeypatch.setenv("XDG_STATE_HOME", str(self.home / ".local" / "state"))
        monkeypatch.setenv("SUPERCLAUDE_RUN_LEDGER", str(ledger))
        monkeypatch.setenv("ORCA_CLI_COMMAND", str(exe))
        monkeypatch.setenv("FAKE_ORCA_LOG", str(self.log))
        self.k = 0

    @property
    def sweeps(self) -> Path:
        return self.root / ".dev" / "sweeps"

    def tick(self):
        """One engine tick of the real sweep in a real worker process (the clock is the host's)."""
        from superclaude.cli.sweep import module as sweep_module

        self.k += 1
        moment = datetime.now(timezone.utc) + timedelta(seconds=400 * self.k)
        return run_tick(
            self.root,
            specs=[sweep_module.SPEC],
            refs=REAL_REFS,
            state_home=self.xdg,
            now=lambda: moment,
        )

    def attempt(self, at: datetime):
        """The worker's own routine for one module at a pinned clock, in this process."""
        from superclaude.cli.engine.worker import run_attempt
        from superclaude.cli.sweep import module as sweep_module

        return run_attempt(
            sweep_module.SPEC,
            sweep_module.MODULE,
            key=state.root_key(self.root),
            root=self.root,
            state_home=self.xdg,
            retry=False,
            deadline_cap=time.monotonic() + 60,
            clock=lambda: at,
        )

    def record(self):
        path = state.module_state_path(state.root_key(self.root), "sweep", self.xdg)
        return state.read_module_state(path)[0]

    def pairs(self) -> list[str]:
        """The names of the report pairs (``*-sweep*.md`` and ``*-sweep*.json``) in the report folder."""
        if not self.sweeps.exists():
            return []
        return sorted(p.name for p in self.sweeps.iterdir() if "-sweep" in p.name)

    def latest(self) -> dict:
        return json.loads((self.sweeps / "latest.json").read_text())

    def break_project_folder(self) -> None:
        """Make the sweep's Claude project folder unreadable: the ask scan is then incomplete."""
        key = re.sub(r"[^A-Za-z0-9]", "-", str(self.root))
        folder = self.home / ".claude" / "projects"
        folder.mkdir(parents=True)
        (folder / key).write_text("not a folder")


@pytest.fixture
def real(tmp_path, monkeypatch):
    lab = RealSweepLab(tmp_path, monkeypatch)
    yield lab
    # a sweep tick starts no model: none of the shims ran, and every Orca call is an allowed read
    assert not lab.shims.exists(), lab.shims.read_text()
    if lab.log.exists():
        for line in lab.log.read_text().splitlines():
            probes.check_orca_argv(tuple(json.loads(line)))


def status_of(result) -> tuple[str, str | None]:
    [row] = result.modules
    return row["status"], row["reason_code"]


def test_a_quiet_tick_ends_success_and_moves_the_complete_scan_stamp(real):
    first = real.tick()
    pairs, stamp = real.pairs(), real.record().last_complete_scan_at
    first_latest = real.latest()
    time.sleep(1.1)  # the stamp has a resolution of one second

    second = real.tick()

    assert status_of(first) == ("success", None) == status_of(second)
    assert len(pairs) == 2  # the first tick published one report and its json
    assert real.pairs() == pairs  # the second published no new pair
    assert real.record().last_complete_scan_at > stamp  # and still moved the stamp
    # latest.json was rewritten in place and names the first pair
    latest = real.latest()
    assert latest["observed_at"] > first_latest["observed_at"]
    assert latest["report_path"] == first_latest["report_path"]


def test_a_publication_just_under_1800_seconds_old_is_quiet_and_exactly_1800_is_not(
    real,
):
    t0 = datetime.now(timezone.utc).replace(microsecond=0)
    assert real.attempt(t0).status == "success"
    assert len(real.pairs()) == 2

    just_under = real.attempt(t0 + timedelta(seconds=1799))
    assert just_under.status == "success" and len(real.pairs()) == 2  # still quiet

    at_limit = real.attempt(t0 + timedelta(seconds=1800))
    assert at_limit.status == "success" and len(real.pairs()) == 4  # a new pair


def test_a_quiet_tick_whose_report_is_gone_publishes_a_new_pair(real):
    real.tick()
    Path(real.latest()["report_path"]).unlink()
    # a pair is named by the second, so the new one differs from the old
    time.sleep(1.1)

    result = real.tick()

    assert status_of(result) == ("success", None)
    assert Path(real.latest()["report_path"]).is_file()
    assert len(real.pairs()) == 3  # the old json, and the new report and json


def test_a_tick_with_incomplete_coverage_ends_degraded_and_keeps_the_stamp_even_when_quiet(
    real,
):
    real.tick()
    stamp = real.record().last_complete_scan_at
    real.break_project_folder()
    time.sleep(1.1)

    # the scan changed (a source is unread): a new pair, and not complete
    changed = real.tick()
    pairs = real.pairs()
    # the same incomplete scan again: quiet
    quiet = real.tick()

    assert status_of(changed) == ("degraded", "coverage_incomplete")
    assert status_of(quiet) == ("degraded", "coverage_incomplete")
    assert len(pairs) == 4 and real.pairs() == pairs
    assert real.record().last_complete_scan_at == stamp


def test_a_quiet_tick_whose_latest_file_cannot_be_written_ends_degraded_and_keeps_the_stamp(
    real,
):
    real.tick()
    stamp = real.record().last_complete_scan_at
    pairs = real.pairs()
    (real.sweeps / "latest.json").unlink()
    # a folder in its place: the in-place write fails
    (real.sweeps / "latest.json").mkdir()
    time.sleep(1.1)

    result = real.tick()

    assert status_of(result) == ("degraded", "latest_not_written")
    assert real.pairs() == pairs  # the tick was quiet: no new pair
    assert real.record().last_complete_scan_at == stamp
