"""``TranscriptTail.turn_ended_ts``: the log shows a turn that ended with nothing pending
(issue 1699). Record shapes are the ones Claude Code writes."""

from __future__ import annotations

import json
from datetime import datetime, timedelta, timezone

import pytest

from superclaude.cli.sweep import probes

NOW = datetime(2026, 11, 8, 12, 0, tzinfo=timezone.utc)
ENDED = NOW - timedelta(minutes=5)


def _record(kind: str, at: datetime = ENDED, **extra) -> dict:
    stamp = at.strftime("%Y-%m-%dT%H:%M:%S.000Z")
    base = {"type": kind, "timestamp": stamp, "sessionId": "s1", "uuid": "u1"}
    return {**base, **extra}


def said(stop: str = "end_turn", at: datetime = ENDED, **extra) -> dict:
    return _record("assistant", at, message={"stop_reason": stop}, **extra)


def call(name: str, call_id: str = "toolu_1", **given) -> dict:
    block = {"type": "tool_use", "id": call_id, "name": name, "input": given}
    return _record("assistant", message={"stop_reason": "tool_use", "content": [block]})


def result(value=None, call_id: str = "toolu_0", **block) -> dict:
    content = [{"type": "tool_result", "tool_use_id": call_id, **block}]
    return _record("user", message={"content": content}, toolUseResult=value)


def notice(job: str, body: str = "<status>completed</status>") -> str:
    return (
        f"<task-notification>\n<task-id>{job}</task-id>\n{body}\n</task-notification>"
    )


def as_user(text: str) -> dict:
    return _record("user", message={"content": text})


def as_queue(text: str) -> dict:
    return _record("queue-operation", operation="enqueue", content=text)


def as_attachment(text: str) -> dict:
    attachment = {"type": "queued_command", "prompt": text}
    return _record("attachment", attachment=attachment)


SHELL = result({"backgroundTaskId": "b1"})
AGENT = result({"status": "async_launched", "agentId": "a1"})
RESUME = result({"success": True, "resumedAgentId": "a1"})
MONITOR = result({"taskId": "m1", "timeoutMs": 1000, "persistent": False})
PERSISTENT = result({"taskId": "m1", "timeoutMs": 1000, "persistent": True})
EVENT = as_queue(notice("m1", "<summary>Monitor event</summary><event>line</event>"))
EXPIRED = as_queue(
    notice("m1", "<event>[Monitor expired after 30m with 1 event]</event>")
)
STOP = call("TaskStop", "toolu_9", task_id="b1")
STOPPED = result({"task_id": "b1"}, "toolu_9")


def _refused(text: str) -> dict:
    return result(None, "toolu_9", is_error=True, content=text)


CASES = {
    "an ended turn": ([said()], True),
    "a turn in a tool call": ([said("tool_use")], False),
    "a later user record": ([said(), as_user("go on")], False),
    "a later sidechain record": ([said(), said("tool_use", isSidechain=True)], True),
    "a pending shell job": ([SHELL, said()], False),
    "a finished shell job": ([SHELL, as_user(notice("b1")), said()], True),
    "a pending background agent": ([AGENT, said()], False),
    "a team member": (
        [result({"status": "teammate_spawned", "agent_id": "t@x"}), said()],
        False,
    ),
    "a resumed agent": ([AGENT, as_queue(notice("a1")), RESUME, said()], False),
    "a resumed agent that ended": (
        [AGENT, as_queue(notice("a1")), RESUME, as_queue(notice("a1")), said()],
        True,
    ),
    "a monitor with an ordinary event": ([MONITOR, EVENT, said()], False),
    "a persistent monitor": ([PERSISTENT, EVENT, said()], False),
    "an expired monitor": ([MONITOR, EXPIRED, said()], True),
    "a stopped job": ([SHELL, STOP, STOPPED, said()], True),
    "a job already over": (
        [SHELL, STOP, _refused("Task b1 is not running (status: completed)"), said()],
        True,
    ),
    "a rejected stop": (
        [SHELL, STOP, _refused("The user rejected this"), said()],
        False,
    ),
    "a user notification": ([SHELL, as_user(notice("b1")), said()], True),
    "a queued notification": ([SHELL, as_queue(notice("b1")), said()], True),
    "an attached notification": ([SHELL, as_attachment(notice("b1")), said()], True),
    "a status quoted in an event": (
        [MONITOR, as_queue(notice("m1", "<event><status>x</status></event>")), said()],
        False,
    ),
    "an event quoting the expiry words": (
        [
            MONITOR,
            as_queue(notice("m1", "<event>x <event>[Monitor expired after</event>")),
            said(),
        ],
        False,
    ),
    "a scheduled wakeup": ([call("ScheduleWakeup"), result(), said()], False),
    "a cron": ([call("CronCreate"), result(), said()], False),
    "a fired scheduled task": (
        [_record("system", subtype="scheduled_task_fire"), said()],
        False,
    ),
    "a worker start": (
        [call("Bash", command="orca orchestration worker-start --x"), result(), said()],
        False,
    ),
    "pending agents at the turn end": (
        [
            said(),
            _record("system", subtype="turn_duration", pendingBackgroundAgentCount=1),
        ],
        False,
    ),
}


@pytest.mark.parametrize(("records", "ended"), CASES.values(), ids=CASES)
def test_turn_end_from_the_log(sweep_root, records, ended):
    raw = "".join(json.dumps(r) + "\n" for r in records).encode()

    tail = probes.read_transcript_tail(sweep_root.transcript(raw=raw))

    assert tail.turn_ended_ts == (ENDED if ended else None)


def _lines(records) -> bytes:
    return "".join(json.dumps(r) + "\n" for r in records).encode()


def _helper_log(transcript, helper: str, records=()) -> None:
    folder = transcript.parent / transcript.stem / "subagents"
    folder.mkdir(parents=True, exist_ok=True)
    marked = [{**r, "isSidechain": True} for r in records]
    (folder / f"agent-{helper}.jsonl").write_bytes(_lines(marked))


MAIN = [AGENT, as_user(notice("a1")), said()]


def _log(sweep_root, monkeypatch, main=MAIN, now=NOW):
    monkeypatch.setattr(probes, "_utcnow", lambda: now)
    return sweep_root.transcript(raw=_lines(main))


@pytest.mark.parametrize(("helper", "ended"), [("a1", True), ("nested", False)])
def test_a_helper_log_the_main_log_never_names_is_pending(
    sweep_root, monkeypatch, helper, ended
):
    path = _log(sweep_root, monkeypatch)
    _helper_log(path, helper)

    tail = probes.read_transcript_tail(path)

    assert tail.turn_ended_ts == (ENDED if ended else None)


DONE = as_attachment(notice("b1"))
A2 = [result({"status": "async_launched", "agentId": "a2"}), as_user(notice("a2"))]
RESUME_A2 = result({"success": True, "resumedAgentId": "a2"})

# main log records added before the reply, helper logs, whether the turn counts as ended
HELPER_JOBS = {
    "an unreported shell job": ([], {"a1": [SHELL]}, False),
    "an unreported monitor": ([], {"a1": [MONITOR]}, False),
    "an end in the helper log": ([], {"a1": [SHELL, DONE]}, True),
    "an end in the main log": ([as_queue(notice("b1"))], {"a1": [SHELL]}, True),
    "a stop in the helper log": ([], {"a1": [SHELL, STOP, STOPPED]}, True),
    "an end in a second helper log": (A2, {"a1": [SHELL], "a2": [DONE]}, True),
    "a helper resumed by a helper": (A2, {"a1": [A2[0], RESUME_A2]}, False),
    "a wakeup in a helper log": ([], {"a1": [call("ScheduleWakeup")]}, False),
}


@pytest.mark.parametrize(
    ("extra", "helpers", "ended"), HELPER_JOBS.values(), ids=HELPER_JOBS
)
def test_jobs_a_helper_started_count(sweep_root, monkeypatch, extra, helpers, ended):
    main = [*MAIN[:-1], *extra, said()]
    path = _log(sweep_root, monkeypatch, main)
    for helper, records in helpers.items():
        _helper_log(path, helper, records)

    tail = probes.read_transcript_tail(path)

    assert tail.turn_ended_ts == (ENDED if ended else None)


def test_an_old_turn_with_a_helper_log_is_not_confirmed(sweep_root, monkeypatch):
    path = _log(sweep_root, monkeypatch, now=ENDED + timedelta(minutes=45))
    _helper_log(path, "a1", [SHELL, DONE])

    assert probes.read_transcript_tail(path).turn_ended_ts is None


def test_a_symlinked_helper_log_is_not_read(sweep_root, monkeypatch):
    path = _log(sweep_root, monkeypatch)
    _helper_log(path, "a1")
    link = path.parent / path.stem / "subagents" / "agent-a1.jsonl"
    link.unlink()
    elsewhere = sweep_root.base / "elsewhere.jsonl"
    elsewhere.write_bytes(_lines([SHELL, DONE]))
    link.symlink_to(elsewhere)

    assert probes.read_transcript_tail(path).turn_ended_ts is None


def test_the_time_running_out_in_a_helper_log_is_not_confirmed(sweep_root, monkeypatch):
    path = _log(sweep_root, monkeypatch)
    _helper_log(path, "a1", [SHELL, DONE])

    class Spent(probes.Budget):
        calls = 0

        def spent(self) -> bool:
            Spent.calls += 1
            return Spent.calls > len(MAIN)  # the main log is read, then the time ends

    tail = probes._transcript(path, None, Spent())[0]

    assert tail.turn_ended_ts is None
    assert Spent.calls == len(MAIN) + 1


def _cut_tail(
    sweep_root,
    monkeypatch,
    before_the_cut,
    now=NOW,
    budget=None,
    helper=None,
    helper_records=(),
):
    """A log whose first records lie before the cut of the read."""
    monkeypatch.setattr(probes, "_utcnow", lambda: now)
    filler = [result({"stdout": "x" * 200}) for _ in range(20)]
    records = [*before_the_cut, *filler, as_user("a person's words"), said()]
    raw = "".join(json.dumps(r) + "\n" for r in records).encode()
    path = sweep_root.transcript(raw=raw)
    if helper is not None:
        _helper_log(path, helper, helper_records)
    monkeypatch.setattr(probes, "TRANSCRIPT_TAIL", 1000)
    monkeypatch.setattr(probes, "TRANSCRIPT_CHUNK", 1000)
    tail = probes._transcript(path, None, budget)[0]
    assert not tail.tail_complete
    return tail.turn_ended_ts


@pytest.mark.parametrize(
    "start", [SHELL, call("CronCreate"), call("Bash", command="x worker-start y")]
)
def test_a_start_before_the_cut_of_a_cut_read_counts(sweep_root, monkeypatch, start):
    assert _cut_tail(sweep_root, monkeypatch, [start]) is None


def test_a_cut_read_with_nothing_before_the_cut_is_an_ended_turn(
    sweep_root, monkeypatch
):
    done = [SHELL, as_user(notice("b1"))]

    assert _cut_tail(sweep_root, monkeypatch, done) == ENDED


@pytest.mark.parametrize(("helper", "ended"), [("a1", True), ("nested", False)])
def test_a_cut_read_judges_helper_logs_against_the_whole_log(
    sweep_root, monkeypatch, helper, ended
):
    done = [AGENT, as_user(notice("a1"))]  # the helper is named before the cut only

    seen = _cut_tail(sweep_root, monkeypatch, done, helper=helper)

    assert seen == (ENDED if ended else None)


def test_a_cut_read_counts_a_job_a_helper_started(sweep_root, monkeypatch):
    done = [AGENT, as_user(notice("a1"))]

    seen = _cut_tail(sweep_root, monkeypatch, done, helper="a1", helper_records=[SHELL])

    assert seen is None


def test_a_cut_read_of_an_old_turn_is_not_confirmed(sweep_root, monkeypatch):
    later = ENDED + timedelta(minutes=45)

    assert _cut_tail(sweep_root, monkeypatch, [], now=later) is None


def test_a_cut_read_that_runs_out_of_time_is_not_confirmed(sweep_root, monkeypatch):
    class Spent(probes.Budget):
        calls = 0

        def spent(self) -> bool:
            Spent.calls += 1
            return Spent.calls > 5  # the tail is read, then the time ends

    assert _cut_tail(sweep_root, monkeypatch, [], budget=Spent()) is None
    assert Spent.calls > 5
