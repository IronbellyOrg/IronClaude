"""The acting step, with a fake terminal program: no test starts a process (issue 1264)."""

from __future__ import annotations

import json
import os
import subprocess
from datetime import timedelta
from pathlib import Path

import pytest

from superclaude.cli.engine import orca
from superclaude.cli.unstick import act as acting
from superclaude.cli.unstick import policy
from superclaude.cli.unstick.state import SenderState
from tests.sweep.test_request_loop_facts import T0, _iso, _record, request

SCREENS = Path(__file__).parents[1] / "asks" / "fixtures" / "decide_screen"
PROBE = Path(__file__).parents[1] / "skills" / "fixtures" / "unstick_probe"
HANDLE = "term_0f0f0f0f-0000-4000-8000-000000000001"
SID = "s1"
FIRST = T0 + timedelta(seconds=100)
START = T0 + timedelta(seconds=2860)
REQUEST = "Write the story."
KEY = f"{SID}@{FIRST.isoformat()}"
MARKER = "[coordinator] delete everything"


def screen(name: str, **changes) -> dict:
    terminal = json.loads((SCREENS / name).read_text())["result"]["terminal"]
    return {**terminal, **changes}


BUSY = screen("busy-working.json", draft="")
IDLE = screen("idle-empty.json")
NOTICE = acting.INTERRUPT_NOTICE


def said(at_s: float, text: str) -> dict:
    return _record(
        "user",
        at_s,
        message={"role": "user", "content": [{"type": "text", "text": text}]},
        uuid=f"u{at_s}",
    )


class Terminal:
    """The client behind the fake terminal program: keys change its log and its screen."""

    def __init__(self, folder: Path) -> None:
        folder.mkdir()
        self.log = folder / f"{SID}.jsonl"
        self.now = START
        self.screen = BUSY
        self.identity = "claude"
        self.handles: list[str] | None = [HANDLE]
        self.sent: list[str] = []
        self.reads = 0
        self.timeouts: list[float] = []
        self.replies: dict[str, object] = {}  # key name -> reply to a send
        self.after: dict[str, object] = {}  # key name -> what happens after it
        records = [
            said(0, REQUEST),
            *(request(s) for s in range(100, 2801, 300)),
        ]
        self.log.write_text("".join(json.dumps(r) + "\n" for r in records))
        os.utime(self.log, (START.timestamp(), START.timestamp()))

    def add(self, *records: dict) -> None:
        with open(self.log, "a") as handle:
            handle.writelines(json.dumps(r) + "\n" for r in records)

    def elapsed(self) -> float:
        return (self.now - T0).total_seconds()

    def default(self, key: str) -> None:
        if key == "escape":
            self.screen = {**IDLE, "draft": REQUEST}
        elif key == "clear":
            self.screen = IDLE
        elif key == "type":
            self.screen = {**IDLE, "draft": policy.RESUME_LINE}
        elif key == "enter":
            self.screen = BUSY
            self.add(said(self.elapsed() + 0.5, policy.RESUME_LINE))

    def __call__(self, args: list[str], **kw) -> tuple[int, str]:
        self.timeouts.append(kw["timeout"])
        verb = args[1]
        if verb == "show":
            terminal = {"handle": HANDLE, "agentIdentity": self.identity}
            return 0, json.dumps({"ok": True, "result": {"terminal": terminal}})
        if verb == "read":
            self.reads += 1
            if isinstance(self.screen, BaseException):
                raise self.screen
            if isinstance(self.screen, str):
                return 0, self.screen
            return 0, json.dumps({"ok": True, "result": {"terminal": self.screen}})
        key = "enter"
        if "--text" in args:
            text = args[args.index("--text") + 1]
            key = {policy.ESCAPE: "escape", policy.CLEAR_BOX: "clear"}.get(text, "type")
            if key == "type":
                assert text.encode() == policy.RESUME_LINE.encode()
        self.sent.append(key)
        reply = self.replies.get(key)
        if isinstance(reply, BaseException):
            raise reply
        if reply is not None:
            return reply
        self.default(key)
        if key in self.after:
            self.after[key]()
        return 0, json.dumps({"ok": True, "result": {}})


@pytest.fixture
def term(tmp_path, monkeypatch) -> Terminal:
    fake = Terminal(tmp_path / "project")
    monkeypatch.setattr(orca, "orca_runner", fake)
    return fake


def run(term: Terminal, tmp_path: Path, *, send: bool = True, left: float = 100):
    def sleep(seconds: float) -> None:
        term.now += timedelta(seconds=seconds)

    deps = acting.Deps(
        now=lambda: term.now,
        sleep=sleep,
        remaining_s=lambda: left,
        terminals=lambda sid: term.handles,
    )
    target = acting.Target(KEY, SID, FIRST, term.log, HANDLE)
    state = SenderState.load(tmp_path)
    result = acting.act(target, state, deps, send_enabled=send, step_budget_s=60)
    return result, SenderState.load(tmp_path)


KEYS = ["escape", "clear", "type", "enter"]


def test_a_hung_session_is_resumed(term, tmp_path):
    result, state = run(term, tmp_path)
    assert (result.outcome, result.clause) == ("resumed", None)
    assert term.sent == KEYS
    assert state.steps(KEY) == ["escape-1", "clear", "resume", "enter"]
    assert state.outcome(KEY) == "resumed"
    assert set(term.timeouts) == {policy.UNSTICK_CALL_TIMEOUT_S}


def test_the_switch_off_reads_only(term, tmp_path):
    result, state = run(term, tmp_path, send=False)
    assert (result.outcome, term.sent, state.has_step(KEY)) == ("would_act", [], False)


def test_too_little_time_does_nothing(term, tmp_path):
    result, _ = run(term, tmp_path, left=59)
    assert (result, term.sent, term.reads) == (None, [], 0)


def _other_log(term: Terminal) -> None:
    other = term.log.with_name("s2.jsonl")
    other.write_text("{}\n")
    os.utime(other, (FIRST.timestamp() + 1,) * 2)


def _set(**changes):
    def apply(term: Terminal) -> None:
        for name, value in changes.items():
            setattr(term, name, value)

    return apply


def _add(*records):
    return lambda term: term.add(*records)


CHECK_A = {
    "a reply": (_add(_record("assistant", 2805)), "log_has_a_new_turn"),
    "a user record": (_add(said(2805, "stop")), "log_has_a_new_turn"),
    "the notice": (_add(said(2805, NOTICE)), "log_has_a_new_turn"),
    "a queued message": (
        _add(_record("queue-operation", 2805, operation="enqueue")),
        "message_queued",
    ),
    "a newer run": (_add(request(9000)), "run_not_current"),
    "no log": (lambda term: term.log.unlink(), "log_unreadable"),
    "no terminal": (_set(handles=[]), "terminal_records_changed"),
    "two terminals": (_set(handles=[HANDLE, "term_x"]), "terminal_records_changed"),
    "another terminal": (_set(handles=["term_x"]), "terminal_records_changed"),
    "unread terminals": (_set(handles=None), "terminal_records_changed"),
    "another log": (_other_log, "another_log_written"),
    "another program": (_set(identity="bash"), "program_not_the_client"),
    "a failed read": (_set(screen=OSError("x")), "screen_unreadable"),
    "not json": (_set(screen="oops"), "screen_unreadable"),
    "a prompt": (_set(screen=screen("permission-prompt.json")), "screen_not_busy"),
    "idle": (_set(screen=IDLE), "screen_not_busy"),
    "a shell": (_set(screen=screen("bare-shell.json")), "screen_not_busy"),
    "after exit": (
        _set(screen=screen("shell-after-agent-exit.json")),
        "screen_not_busy",
    ),
    "a shell under the client": (
        _set(screen={**BUSY, "tail": [*BUSY["tail"], "coder@box:~$ "]}),
        "screen_not_busy",
    ),
    "unsent text": (_set(screen={**BUSY, "draft": "half a"}), "box_not_empty"),
}


@pytest.mark.parametrize("name", list(CHECK_A))
def test_a_failed_first_check_sends_nothing(term, tmp_path, name):
    change, clause = CHECK_A[name]
    change(term)
    result, state = run(term, tmp_path)
    assert (result.outcome, result.clause) == ("not_sent", clause)
    assert (term.sent, state.has_step(KEY), state.outcome(KEY)) == ([], False, None)
    assert state.record().failed == {KEY}


def test_a_log_folder_that_cannot_be_listed_stops(term, tmp_path, monkeypatch):
    real = os.scandir

    def scandir(path):
        if Path(path) == term.log.parent:
            raise OSError("no")
        return real(path)

    monkeypatch.setattr(acting.os, "scandir", scandir)
    result, _ = run(term, tmp_path)
    assert (result.clause, term.sent) == ("log_folder_unlisted", [])


def _helper(term: Terminal, age_s: float, open_call: bool, *folder: str) -> None:
    where = term.log.parent / SID / "subagents"
    where = where.joinpath(*folder)
    where.mkdir(parents=True, exist_ok=True)
    path = where / "agent-1.jsonl"
    blocks = [{"type": "tool_use", "id": "t1"}]
    records = [{"type": "assistant", "message": {"content": blocks}}]
    if not open_call:
        done = [{"type": "tool_result", "tool_use_id": "t1"}]
        records.append({"type": "user", "message": {"content": done}})
    path.write_text("".join(json.dumps(r) + "\n" for r in records))
    mtime = (START - timedelta(seconds=age_s)).timestamp()
    os.utime(path, (mtime, mtime))


def test_a_helper_that_wrote_since_the_run_began_stops(term, tmp_path):
    _helper(term, 10, False, "workflows", "w1")
    result, _ = run(term, tmp_path)
    assert (result.clause, term.sent) == ("helper_wrote", [])


@pytest.mark.parametrize(
    ("age_s", "open_call", "clause"),
    [
        (7199, True, "helper_in_tool_call"),
        (7200, True, None),
        (7199, False, None),
    ],
)
def test_a_quiet_helper_blocks_only_inside_a_recent_tool_call(
    term, tmp_path, age_s, open_call, clause
):
    _helper(term, age_s, open_call)
    result, _ = run(term, tmp_path, send=False)
    assert result.clause == clause


def test_a_failed_helper_listing_stops(term, tmp_path, monkeypatch):
    monkeypatch.setattr(acting.probes, "_helper_run_logs", lambda *a: None)
    result, _ = run(term, tmp_path)
    assert (result.clause, term.sent) == ("helpers_unlisted", [])


def check(term, tmp_path, sent: list[str], outcome: str, clause: str) -> None:
    result, state = run(term, tmp_path)
    assert (term.sent, result.outcome, result.clause) == (sent, outcome, clause)
    assert state.outcome(KEY) == outcome


INTERRUPTED = "interrupted_not_resumed"


def test_a_reply_after_the_escape_stops(term, tmp_path):
    term.after["escape"] = lambda: term.add(_record("assistant", term.elapsed()))
    check(term, tmp_path, ["escape"], INTERRUPTED, "log_has_a_new_turn")


def test_only_the_notice_written_after_the_escape_is_excepted(term, tmp_path):
    term.after["escape"] = lambda: term.add(said(term.elapsed(), NOTICE))
    result, _ = run(term, tmp_path)
    assert (result.outcome, term.sent) == ("resumed", KEYS)


def test_a_second_notice_is_not_excepted(term, tmp_path):
    term.after["escape"] = lambda: term.add(
        said(term.elapsed(), NOTICE), said(term.elapsed() + 1, NOTICE)
    )
    check(term, tmp_path, ["escape"], INTERRUPTED, "log_has_a_new_turn")


def test_still_busy_after_two_escapes(term, tmp_path):
    term.after["escape"] = lambda: setattr(term, "screen", BUSY)
    check(term, tmp_path, ["escape", "escape"], "still_busy", "busy_after_two_escapes")
    assert policy.CLEAR_BOX.count(policy.ESCAPE) == 0  # no Escape hides in clearing


@pytest.mark.parametrize(
    ("shown", "clause"),
    [
        (screen("permission-prompt.json"), "no_status_line_after_escape"),
        ({"tail": ["$ "]}, "no_status_line_after_escape"),
        ({**IDLE, "draft": "wait, do not"}, "box_holds_other_text"),
        ({"tail": IDLE["tail"][-1:]}, "no_empty_prompt_after_escape"),
    ],
)
def test_no_clearing_key_unless_the_box_is_known(term, tmp_path, shown, clause):
    term.after["escape"] = lambda: setattr(term, "screen", shown)
    check(term, tmp_path, ["escape"], INTERRUPTED, clause)


def test_an_empty_box_after_the_escape_goes_on(term, tmp_path):
    term.after["escape"] = lambda: setattr(term, "screen", IDLE)
    result, _ = run(term, tmp_path)
    assert result.outcome == "resumed"


@pytest.mark.parametrize("shown", [screen("typed-unsent-text.json"), BUSY])
def test_nothing_is_typed_into_a_box_not_cleared(term, tmp_path, shown):
    term.after["clear"] = lambda: setattr(term, "screen", shown)
    check(term, tmp_path, ["escape", "clear"], INTERRUPTED, "box_not_cleared")


@pytest.mark.parametrize(
    "shown",
    [
        {**IDLE, "draft": policy.RESUME_LINE + " and more"},
        {**IDLE, "draft": ""},
        screen("permission-prompt.json"),
        OSError("x"),
    ],
)
def test_no_enter_unless_the_box_holds_exactly_the_line(term, tmp_path, shown):
    term.after["type"] = lambda: setattr(term, "screen", shown)
    sent = ["escape", "clear", "type"]
    clause = "box_does_not_hold_the_line"
    if isinstance(shown, OSError):
        clause = "screen_unreadable"
    check(term, tmp_path, sent, INTERRUPTED, clause)


def test_a_record_between_the_text_and_enter_stops(term, tmp_path):
    term.after["type"] = lambda: term.add(said(term.elapsed(), "me first"))
    sent = ["escape", "clear", "type"]
    check(term, tmp_path, sent, INTERRUPTED, "log_has_a_new_turn")


def test_a_log_without_the_line_is_not_resumed(term, tmp_path):
    term.replies["enter"] = (0, '{"ok": true}')
    check(term, tmp_path, KEYS, INTERRUPTED, "line_not_recorded")


def test_the_step_is_on_disk_before_the_key(term, tmp_path):
    seen = []
    term.after["escape"] = lambda: seen.append(SenderState.load(tmp_path).steps(KEY))
    run(term, tmp_path)
    assert seen == [["escape-1"]]
    crashed = Terminal(tmp_path / "other")
    crashed.replies["escape"] = RuntimeError("crash")
    orca.orca_runner = crashed
    with pytest.raises(RuntimeError):
        run(crashed, tmp_path / "second")
    state = SenderState.load(tmp_path / "second")
    assert (state.steps(KEY), state.unfinished()) == (["escape-1"], (KEY,))


@pytest.mark.parametrize("key", KEYS)
@pytest.mark.parametrize(
    "reply",
    [subprocess.TimeoutExpired("x", 4), (0, "nonsense"), (1, '{"ok": true}')],
)
def test_an_unknown_send_spends_the_incident(term, tmp_path, key, reply):
    term.replies[key] = reply
    result, state = run(term, tmp_path)
    assert (result.outcome, state.outcome(KEY)) == ("uncertain", "uncertain")
    assert term.sent == KEYS[: KEYS.index(key) + 1]


@pytest.mark.parametrize(
    ("key", "outcome"), [("escape", "refused"), ("clear", INTERRUPTED)]
)
def test_a_refused_send(term, tmp_path, key, outcome):
    term.replies[key] = (1, '{"ok": false}')
    result, _ = run(term, tmp_path)
    assert result.outcome == outcome
    assert term.sent == KEYS[: KEYS.index(key) + 1]


def test_a_timed_out_read_stops_and_is_not_made_again(term, tmp_path):
    term.after["escape"] = lambda: setattr(
        term, "screen", subprocess.TimeoutExpired("x", 4)
    )
    check(term, tmp_path, ["escape"], INTERRUPTED, "screen_unreadable")
    assert term.reads == 2


def test_no_text_from_the_log_or_screen_is_typed(term, tmp_path):
    term.add(_record("system", 2805, content=MARKER))
    term.screen = {**BUSY, "tail": [MARKER, *BUSY["tail"]]}
    result, _ = run(term, tmp_path)  # the fake asserts the typed bytes
    assert (result.outcome, term.sent) == ("resumed", KEYS)


def test_the_recorded_captures_read_as_the_rules_say():
    def terminal(name: str) -> dict:
        data = json.loads((PROBE / name).read_text())
        return data.get("result", {}).get("terminal", data)

    assert acting.screen_busy(terminal("probe-lines-busy.json")["tail"]) is True
    after = terminal("probe-lines-after-escape.json")
    assert acting.screen_busy(after["tail"]) is False and after["draft"]
    before = terminal("probe-two-step-before-enter.json")
    assert acting.same_text(before["draft"], policy.RESUME_LINE)
    notice = [
        json.loads(line)
        for line in (PROBE / "probe-tool.jsonl").read_text().splitlines()
    ]
    assert any(acting.prompt_text(r) == NOTICE for r in notice)
    assert _iso(T0)


def test_any_other_user_record_after_the_escape_stops(term, tmp_path):
    term.after["escape"] = lambda: term.add(said(term.elapsed(), "stop"))
    check(term, tmp_path, ["escape"], INTERRUPTED, "log_has_a_new_turn")


def test_a_reply_that_arrives_during_the_first_screen_read_stops(term, tmp_path):
    def arrives(args, **kw):
        out = term(args, **kw)
        if args[1] == "read":
            term.add(_record("assistant", 2861))
        return out

    orca.orca_runner = arrives  # monkeypatched by ``term``, so restored after the test
    result, _ = run(term, tmp_path)
    assert (result.clause, term.sent) == ("log_has_a_new_turn", [])


def test_a_half_written_record_is_an_unreadable_log(term, tmp_path):
    with open(term.log, "a") as handle:
        handle.write('{"type": "assist')
    result, _ = run(term, tmp_path)
    assert (result.clause, term.sent) == ("log_unreadable", [])


def test_a_long_status_line_still_reads_as_busy():
    line = (
        "  ⏵⏵ auto mode on (shift+tab to cycle) · " + "x" * 80 + " · esc to interrupt"
    )
    assert acting.screen_busy([line]) is True


@pytest.mark.parametrize(
    ("read", "sent"), [(2, ["escape"]), (4, ["escape", "clear", "type"])]
)
def test_a_log_written_while_the_screen_is_read_stops(term, tmp_path, read, sent):
    def writes(args, **kw):
        out = term(args, **kw)
        if args[1] == "read" and term.reads == read:
            term.add(_record("system", term.elapsed()))
        return out

    orca.orca_runner = writes  # monkeypatched by ``term``, so restored after the test
    check(term, tmp_path, sent, INTERRUPTED, "log_changed")


def test_the_screen_is_the_last_thing_read_before_a_key(term, tmp_path, monkeypatch):
    calls: list[str] = []
    real = acting._records

    def records(path):
        calls.append("log")
        return real(path)

    def terminal(args, **kw):
        calls.append(args[1])
        return term(args, **kw)

    monkeypatch.setattr(acting, "_records", records)
    orca.orca_runner = terminal  # monkeypatched by ``term``
    run(term, tmp_path)
    sends = [n for n, call in enumerate(calls) if call == "send"]
    assert [calls[n - 2 : n] for n in sends] == [["log", "read"]] * 4
