"""The engine job: the switch, one checkout, one candidate per tick (issue 1264)."""

from __future__ import annotations

import copy
import json
import subprocess
import time
from dataclasses import replace
from datetime import timedelta
from pathlib import Path

import pytest

from superclaude.cli.coord_watch import target
from superclaude.cli.engine import orca
from superclaude.cli.engine.contract import ModuleContext, ModuleOutput
from superclaude.cli.unstick import module as unstick
from superclaude.cli.unstick import record
from superclaude.cli.unstick.state import FILE_NAME, SenderState
from tests.sweep.test_request_loop_facts import _record

from .scans import NOW, log, scan, terminals
from .test_act import BUSY, HANDLE, IDLE, KEY, KEYS, REQUEST, SID, Terminal


def checkout(folder: Path) -> Path:
    (folder / ".git").mkdir(parents=True)
    return folder.resolve()


@pytest.fixture
def lab(tmp_path, monkeypatch):
    return Lab(tmp_path, monkeypatch)


class Lab:
    def __init__(self, tmp_path: Path, monkeypatch) -> None:
        self.term = Terminal(tmp_path / "project")
        monkeypatch.setattr(orca, "orca_runner", self.term)
        xdg = tmp_path / "xdg"
        tabs = xdg / "ccsession" / "orca-tabs"
        tabs.mkdir(parents=True)
        (tabs / "p0").write_text(f"{SID}\n/somewhere\n{HANDLE}\n")
        monkeypatch.setenv("XDG_STATE_HOME", str(xdg))
        monkeypatch.delenv(unstick.SWITCH, raising=False)
        self.env = monkeypatch
        self.main = checkout(tmp_path / "ws" / "main")
        self.state_dir = tmp_path / "engine"
        self.output = scan(log(path=self.term.log), tab_map=terminals(HANDLE))
        self.module = unstick.UnstickModule()
        self.module.now = lambda: self.term.now

        def sleep(seconds: float) -> None:
            self.term.now += timedelta(seconds=seconds)

        self.module.sleep = sleep

    def switch(self, value: object = None) -> None:
        self.env.setenv(unstick.SWITCH, str(self.main if value is None else value))

    def tick(
        self, output=..., *, root: Path | None = None, left: float | None = None
    ) -> ModuleOutput:
        output = self.output if output is ... else output
        upstream = {}
        if output is not None:
            upstream["sweep"] = ModuleOutput(True, {"sweep": output}, None, 0)
        left = unstick.SPEC.timeout_s if left is None else left
        ctx = ModuleContext(
            now=NOW,
            deadline=time.monotonic() + left,
            root=root or self.main,
            state_dir=self.state_dir,
            params={},
            upstream=upstream,
        )
        raw = self.module.gather(ctx)
        rows = self.module.process(self.module.ingest(raw, ctx), ctx)
        return self.module.output(rows, ctx)

    def state(self) -> SenderState:
        return SenderState.load(self.state_dir)


def outcome(got: ModuleOutput) -> str:
    assert got.ok and got.exit_code == 0
    return got.payload["outcome"]


def test_the_first_tick_marks_and_the_second_acts_once(lab):
    lab.switch()
    assert outcome(lab.tick()) == "no_candidate"
    assert (lab.term.sent, lab.state().record().stepped) == ([], frozenset())
    assert lab.state().record().marks == {KEY: True}
    assert outcome(lab.tick()) == "resumed"
    assert lab.term.sent == KEYS
    for _ in range(3):
        assert outcome(lab.tick()) == "no_candidate"
    assert lab.term.sent == KEYS


@pytest.mark.parametrize("value", [None, "", "1", "ws/main", "/srv/other/main"])
def test_without_this_checkouts_path_nothing_is_sent(lab, value):
    if value is not None:
        lab.switch(value)
    lab.tick()
    got = lab.tick()
    assert (outcome(got), got.payload["clause"]) == ("would_act", None)
    assert (lab.term.sent, lab.state().record().stepped) == ([], frozenset())


def test_one_value_switches_on_one_project(lab, tmp_path):
    other = checkout(tmp_path / "ws" / "other")
    lab.switch()
    assert (unstick.may_send(lab.main), unstick.may_send(other)) == (True, False)


def test_a_worktree_checkout_and_an_unknown_project_never_send(lab, tmp_path):
    tree = tmp_path / "ws" / "tree"
    tree.mkdir()
    (lab.main / ".git" / "worktrees" / "tree").mkdir(parents=True)
    (tree / ".git").write_text(f"gitdir: {lab.main}/.git/worktrees/tree\n")
    bare = tmp_path / "bare"
    bare.mkdir()
    for value in (lab.main, tree, bare):
        lab.switch(value)
        assert not unstick.may_send(tree)
        assert not unstick.may_send(bare)


def test_spending_the_margin_still_reaches_the_first_escape(lab):
    lab.switch()
    lab.tick()
    left = unstick.SPEC.timeout_s - unstick.UNSTICK_MARGIN_S + 0.5
    assert outcome(lab.tick(left=left)) == "resumed"


def test_too_little_time_leaves_the_candidate_for_the_next_tick(lab):
    lab.switch()
    lab.tick()
    short = unstick.UNSTICK_STEP_BUDGET_S - 1
    assert outcome(lab.tick(left=short)) == "no_time"
    assert lab.state().record().stepped == frozenset()
    assert outcome(lab.tick()) == "resumed"


@pytest.mark.parametrize("output", [None, {}, {"rows": "none"}])
def test_a_missing_or_unusable_sweep_output_gives_no_candidate(lab, output):
    lab.switch()
    lab.tick()
    assert outcome(lab.tick(output)) == "no_sweep"
    assert lab.term.sent == []


def test_a_degraded_scan_is_used_row_by_row(lab):
    lab.switch()
    lab.output["ask_coverage"]["complete"] = False
    lab.tick()
    assert outcome(lab.tick()) == "resumed"


def test_a_row_whose_own_log_was_not_read_is_no_candidate(lab):
    lab.switch()
    lab.output["rows"][0]["detail"]["request_loop"]["log_complete"] = False
    lab.tick()
    assert outcome(lab.tick()) == "no_candidate"
    assert lab.term.sent == []


def test_an_incident_a_crash_left_open_is_closed_and_nothing_is_sent(lab):
    lab.switch()
    lab.state().record_step(KEY, SID, "escape-1", NOW)
    assert outcome(lab.tick()) == "no_candidate"
    assert lab.state().outcome(KEY) == "interrupted_not_resumed"
    assert lab.term.sent == []


def test_a_damaged_state_file_stops_the_job_and_stays(lab):
    lab.switch()
    lab.state_dir.mkdir()
    (lab.state_dir / FILE_NAME).write_text("{")
    got = lab.tick()
    assert (outcome(got), got.reason) == ("state_damaged", "state_damaged")
    assert (lab.state_dir / FILE_NAME).read_text() == "{"
    assert lab.term.sent == []


def test_a_failed_first_check_is_named_and_holds_no_screen_text(lab):
    lab.switch()
    lab.tick()
    lab.term.screen = {**lab.term.screen, "draft": "secret words"}
    got = lab.tick()
    assert got.payload == {
        "outcome": "not_sent",
        "row_id": lab.output["rows"][0]["row_id"],
        "clause": "box_not_empty",
    }
    assert replace(got, payload=None) == ModuleOutput(True, None, None, 0)


def test_one_candidate_is_acted_on_per_tick(lab):
    second = copy.deepcopy(lab.output["rows"][0])
    second["row_id"] = "transcript:s2"
    second["detail"]["request_loop"]["session_id"] = "s2"
    lab.output["rows"].append(second)
    lab.switch()
    lab.tick()
    assert outcome(lab.tick()) == "resumed"
    assert lab.term.sent == KEYS
    assert len(lab.state().record().stepped) == 1
    assert lab.state().record().failed == frozenset()  # s2 was not tried


@pytest.mark.parametrize("kind", ["worktree", "unknown", "other project"])
def test_a_tick_from_another_folder_sends_nothing(lab, tmp_path, kind):
    root = tmp_path / "ws" / "elsewhere"
    if kind == "other project":
        root = checkout(root)
    else:
        root.mkdir()
    if kind == "worktree":
        (lab.main / ".git" / "worktrees" / "elsewhere").mkdir(parents=True)
        (root / ".git").write_text(f"gitdir: {lab.main}/.git/worktrees/elsewhere\n")
    lab.switch()
    lab.tick(root=root)
    assert outcome(lab.tick(root=root)) == "would_act"
    assert lab.term.sent == []


def test_a_tick_without_a_scan_forgets_the_marks(lab):
    lab.switch()
    lab.tick()
    lab.tick(None)
    assert outcome(lab.tick()) == "no_candidate"


RUN = "run_0123456789ab"
MARKER = "secret marker words"


class Coordinator:
    """The Run list, the origin read and the report send, in front of the fake terminal."""

    def __init__(self, lab: Lab, monkeypatch) -> None:
        self.term = lab.term
        self.runs = [{"id": RUN, "objective": "COORD-main"}]
        self.lookup: object = None  # a raised error or a reply instead of the Run list
        self.reply: object = (0, '{"ok": true}')
        self.messages: list[dict] = []
        monkeypatch.setattr(orca, "orca_runner", self)

        def git(argv, **kw):
            url = "https://github.com/IronbellyOrg/main.git\n"
            return subprocess.CompletedProcess(argv, 0, url, "")

        monkeypatch.setattr(target.subprocess, "run", git)

    def __call__(self, args: list[str], **kw) -> tuple[int, str]:
        if args[:2] == ["orchestration", "run-list"]:
            if isinstance(self.lookup, BaseException):
                raise self.lookup
            reply = {"ok": True, "result": {"runs": self.runs}}
            return self.lookup or (0, json.dumps(reply))
        if args[:2] == ["orchestration", "send"]:
            self.messages.append(dict(zip(args[2::2], args[3::2])))
            if isinstance(self.reply, BaseException):
                raise self.reply
            return self.reply
        return self.term(args, **kw)


@pytest.fixture
def mail(lab, monkeypatch) -> Coordinator:
    return Coordinator(lab, monkeypatch)


def entries(lab: Lab) -> list[dict]:
    path = lab.state_dir / record.FILE_NAME
    if not path.exists():
        return []
    return [json.loads(line) for line in path.read_text().splitlines()]


def ticks(lab: Lab, count: int) -> None:
    for _ in range(count):
        lab.tick()


def test_one_line_and_one_message_per_outcome_and_none_later(lab, mail):
    lab.switch()
    ticks(lab, 4)
    (entry,) = entries(lab)
    assert (entry["outcome"], entry["escapes"], entry["typed"]) == ("resumed", 1, True)
    assert (entry["row_id"], entry["kind"], entry["incident"]) == (
        lab.output["rows"][0]["row_id"],
        "unknown",
        KEY,
    )
    assert [s["step"] for s in entry["steps"]] == [
        "escape-1",
        "clear",
        "resume",
        "enter",
    ]
    (sent,) = mail.messages
    assert sent["--to"] == f"run:{RUN}"
    assert sent["--subject"].startswith("[UNSTICK] resumed ")


def test_still_busy_is_reported_and_no_key_is_ever_sent_again(lab, mail):
    lab.term.after["escape"] = lambda: setattr(lab.term, "screen", BUSY)
    lab.switch()
    ticks(lab, 12)
    assert lab.term.sent == ["escape", "escape"]
    assert [e["outcome"] for e in entries(lab)] == ["still_busy"]
    assert len(mail.messages) == 1


@pytest.mark.parametrize(
    "reply", [subprocess.TimeoutExpired("x", 4), (0, "nonsense"), (1, '{"ok": false}')]
)
def test_a_message_is_sent_once_whatever_comes_back(lab, mail, reply):
    mail.reply = reply
    lab.switch()
    ticks(lab, 5)
    assert len(mail.messages) == 1


def test_no_run_sends_nothing_and_keeps_the_record(lab, mail):
    mail.runs = []
    lab.switch()
    ticks(lab, 3)
    assert mail.messages == [] and len(entries(lab)) == 1
    mail.runs = [{"id": RUN, "objective": "COORD-main"}]
    ticks(lab, 2)
    assert mail.messages == []  # it stayed in the record and the report only


def test_an_unreadable_lookup_keeps_the_message_owed_and_never_stops_the_keys(
    lab, mail
):
    mail.lookup = (1, "no")
    lab.switch()
    ticks(lab, 2)
    assert lab.term.sent == KEYS and mail.messages == []
    ticks(lab, 3)
    mail.lookup = None
    ticks(lab, 2)
    assert len(mail.messages) == 1


def test_one_line_per_failed_check_and_one_message_per_incident(lab, mail):
    lab.term.screen = {**lab.term.screen, "draft": MARKER}
    lab.switch()
    ticks(lab, 6)
    assert [(e["outcome"], e["clause"]) for e in entries(lab)] == [
        ("not_sent", "box_not_empty")
    ]
    lab.term.identity = "bash"
    ticks(lab, 3)
    assert [e["clause"] for e in entries(lab)] == [
        "box_not_empty",
        "program_not_the_client",
    ]
    assert len(mail.messages) == 1
    assert lab.term.sent == []


def test_with_the_switch_off_the_record_is_written_and_nothing_is_ever_owed(lab, mail):
    lab.term.screen = {**lab.term.screen, "draft": "x"}
    ticks(lab, 4)
    assert [e["outcome"] for e in entries(lab)] == ["not_sent"]
    lab.switch()
    ticks(lab, 2)
    assert mail.messages == [] and lab.term.sent == []


def test_a_would_act_is_recorded_once_and_never_messaged(lab, mail):
    ticks(lab, 4)
    assert [e["outcome"] for e in entries(lab)] == ["would_act"]
    assert mail.messages == []


def test_an_incident_closed_after_a_crash_is_reported(lab, mail):
    lab.switch()
    lab.state().record_step(KEY, SID, "escape-1", NOW)
    ticks(lab, 2)
    (entry,) = entries(lab)
    assert (entry["outcome"], entry["typed"]) == ("interrupted_not_resumed", False)
    assert len(mail.messages) == 1 and lab.term.sent == []


def test_no_log_or_screen_text_reaches_the_record_or_the_message(lab, mail):
    lab.term.add(_record("system", 1905, content=MARKER))
    lab.term.screen = {**BUSY, "tail": [MARKER, *BUSY["tail"]]}
    lab.term.after["escape"] = lambda: setattr(
        lab.term, "screen", {**IDLE, "draft": MARKER}
    )
    lab.switch()
    lab.tick()
    got = lab.tick()
    written = (lab.state_dir / record.FILE_NAME).read_text()
    everything = written + json.dumps(mail.messages) + json.dumps(got.payload)
    assert "interrupted_not_resumed" in everything
    assert MARKER not in everything and REQUEST not in everything


@pytest.mark.parametrize(
    ("reply", "outcome_", "unknown", "typed"),
    [
        (subprocess.TimeoutExpired("x", 4), "uncertain", 1, False),
        ((1, '{"ok": false}'), "refused", 0, False),
    ],
)
def test_an_unknown_or_refused_first_escape_is_counted_as_not_confirmed(
    lab, mail, reply, outcome_, unknown, typed
):
    lab.term.replies["escape"] = reply
    lab.switch()
    ticks(lab, 6)
    (entry,) = entries(lab)
    assert (entry["outcome"], entry["escapes"], entry["escapes_unknown"]) == (
        outcome_,
        0,
        unknown,
    )
    assert entry["typed"] is typed
    (sent,) = mail.messages
    assert "Escapes sent: 0" in sent["--body"]


@pytest.mark.parametrize(
    ("reply", "typed", "words"),
    [
        (subprocess.TimeoutExpired("x", 4), None, "may have been typed"),
        ((1, '{"ok": false}'), False, "was not typed"),
    ],
)
def test_a_line_not_confirmed_is_not_reported_as_typed(lab, mail, reply, typed, words):
    lab.term.replies["type"] = reply
    lab.switch()
    ticks(lab, 3)
    (entry,) = entries(lab)
    assert entry["typed"] is typed
    assert words in mail.messages[0]["--body"]


def test_an_old_message_and_a_failing_lookup_do_not_stop_a_new_candidate(lab, mail):
    state = lab.state()
    state.incident("old@2026-01-01T00:00:00+00:00")["owed"].append({"row_id": "old"})
    state.save()
    mail.lookup = (1, "no")
    lab.switch()
    ticks(lab, 2)
    assert lab.term.sent == KEYS and mail.messages == []


def test_messages_are_looked_up_after_the_keys(lab, mail):
    order: list[str] = []

    def recorded(args, **kw):
        order.append(f"{args[0]} {args[1]}")
        return mail(args, **kw)

    orca.orca_runner = recorded  # monkeypatched by ``mail``, so restored after the test
    lab.switch()
    ticks(lab, 2)
    last_key = max(n for n, call in enumerate(order) if call == "terminal send")
    assert order.index("orchestration run-list") > last_key


def test_why_a_session_was_left_interrupted_is_recorded_and_told(lab, mail):
    lab.term.after["escape"] = lambda: setattr(
        lab.term, "screen", {**IDLE, "draft": "wait"}
    )
    lab.switch()
    ticks(lab, 3)
    (entry,) = entries(lab)
    assert (entry["outcome"], entry["clause"]) == (
        "interrupted_not_resumed",
        "box_holds_other_text",
    )
    assert "failed check box_holds_other_text" in mail.messages[0]["--body"]


def test_an_outcome_whose_report_line_failed_is_reported_on_a_later_tick(lab, mail):
    lab.term.after["escape"] = lambda: setattr(
        lab.term, "screen", {**IDLE, "draft": "wait"}
    )
    lab.switch()
    lab.tick()
    (lab.state_dir / record.FILE_NAME).mkdir()  # the append fails after the close
    with pytest.raises(OSError):
        lab.tick()
    (lab.state_dir / record.FILE_NAME).rmdir()
    ticks(lab, 3)
    (entry,) = entries(lab)
    assert (entry["outcome"], entry["clause"]) == (
        "interrupted_not_resumed",
        "box_holds_other_text",
    )
    assert len(mail.messages) == 1
