"""Free tests of the paid suite's mechanics (issue 980): no session starts, nothing is spent."""

from __future__ import annotations

import inspect
import json
import os
import re
import subprocess
from datetime import datetime, timedelta, timezone
from pathlib import Path

import pytest

from tests.paid import harness, overlay, timing
from tests.paid.harness import HarnessError, Orca


def git(repo: Path, *args: str) -> None:
    subprocess.run(["git", *args], cwd=repo, check=True, capture_output=True)


@pytest.fixture
def repo(tmp_path):
    r = tmp_path / "repo"
    for rel, text in {
        "src/superclaude/core/WORKER-CONTRACT.md": "v1",
        "src/superclaude/a.py": "a",
        "tests/t.py": "t",
        ".gitignore": ".claude/*\n",
    }.items():
        (r / rel).parent.mkdir(parents=True, exist_ok=True)
        (r / rel).write_text(text)
    git(r, "init", "-q", "-b", "base")
    git(r, "-c", "user.name=t", "-c", "user.email=t@t", "add", "-A")
    git(r, "-c", "user.name=t", "-c", "user.email=t@t", "commit", "-q", "-m", "base")
    git(r, "checkout", "-q", "-b", "work")
    (r / "src/superclaude/core/WORKER-CONTRACT.md").write_text("v2")  # changed
    (r / "src/superclaude/new.py").write_text("new")  # untracked
    (r / ".claude").mkdir()
    (r / ".claude/skill.md").write_text("synced")  # git-ignored sync-dev output
    (r / ".claude/settings.local.json").write_text("private")
    return r


def test_the_listing_is_changed_plus_untracked_plus_sync_dev_files(repo):
    got = overlay.listing(repo, "base", run_sync=False)
    assert got == [
        ".claude/skill.md",
        "src/superclaude/core/WORKER-CONTRACT.md",
        "src/superclaude/new.py",
    ]  # a.py and t.py are unchanged; the private settings file is never copied


def test_copy_verify_and_install(repo, tmp_path):
    files = overlay.listing(repo, "base", run_sync=False)
    dest = tmp_path / "scratch"
    recorded = overlay.copy_overlay(repo, dest, files)
    overlay.verify_overlay(repo, dest, recorded, files)
    config = tmp_path / "config"
    installed = overlay.install_core(repo, config, files)
    assert installed == {"WORKER-CONTRACT.md": overlay.sha256_of(repo / files[1])}
    assert (config / "WORKER-CONTRACT.md").read_text() == "v2"


def test_a_different_set_or_hash_stops_the_run(repo, tmp_path):
    files = overlay.listing(repo, "base", run_sync=False)
    dest = tmp_path / "scratch"
    recorded = overlay.copy_overlay(repo, dest, files)
    with pytest.raises(overlay.OverlayError, match="set differs"):
        overlay.verify_overlay(
            repo, dest, recorded, files + ["src/superclaude/late.py"]
        )
    (repo / "src/superclaude/new.py").write_text("edited after the copy")
    with pytest.raises(overlay.OverlayError, match="hash differs"):
        overlay.verify_overlay(repo, dest, recorded, files)


def test_nothing_outside_core_is_installed(repo, tmp_path):
    assert overlay.install_core(repo, tmp_path / "c", ["src/superclaude/new.py"]) == {}


def test_orca_failures_are_harness_errors():
    ok = Orca(lambda a: (0, json.dumps({"ok": True, "result": {"x": 1}})))
    assert ok.call("a", "b") == {"x": 1}
    for reply in [(1, "{}"), (0, "not json"), (0, json.dumps({"ok": False}))]:
        with pytest.raises(HarnessError):
            Orca(lambda a, r=reply: r).call("a", "b")


def test_reply_parsing_finds_nested_keys_and_run_ids():
    obj = {
        "outer": [{"terminal": {"handle": "term_1"}}],
        "run": {"id": "run_abcdef123456"},
    }
    assert harness.find_key(obj, "handle") == "term_1"
    assert harness.find_key(obj, "missing") is None
    assert harness.run_id_of({"x": ["no", "nothing"]}) is None


def test_env_prefix_isolates_home_and_keeps_xdg(tmp_path):
    p = harness.env_prefix(Path("/real"), tmp_path / "iso", {"XDG_STATE_HOME": "/s"})
    assert f"HOME={tmp_path / 'iso'}" in p
    assert "XDG_STATE_HOME=/s" in p and "XDG_CONFIG_HOME=/real/.config" in p


def test_claude_command_is_one_line_and_quotes_the_prompt():
    cmd = harness.claude_command("HOME=/h", "haiku", "sid", "say 'hi'\nthen stop")
    assert "\n" not in cmd and cmd.startswith(
        "HOME=/h claude --model haiku --session-id sid "
    )
    assert harness.claude_command("HOME=/h", "haiku", "sid", "").endswith(
        "--session-id sid"
    )


def test_claude_config_trusts_the_worktree_and_allows_orca(tmp_path):
    harness.write_claude_config(tmp_path, Path("/wt"))
    state = json.loads((tmp_path / ".claude.json").read_text())
    assert state["projects"]["/wt"]["hasTrustDialogAccepted"] is True
    allow = json.loads((tmp_path / ".claude/settings.json").read_text())["permissions"][
        "allow"
    ]
    assert "Bash(orca-ide:*)" in allow


def write_transcript(path: Path, records: list[dict]) -> Path:
    path.write_text("\n".join(json.dumps(r) for r in records))
    return path


def assistant(ts: str, text: str, uuid: str = "u1") -> dict:
    return {
        "type": "assistant",
        "uuid": uuid,
        "timestamp": ts,
        "message": {"content": [{"type": "text", "text": text}]},
    }


def test_delivery_time_comes_from_the_two_transcripts(tmp_path):
    worker = write_transcript(
        tmp_path / "w.jsonl",
        [
            assistant(
                "2026-12-02T10:00:00Z", "hi\nDECISION NEEDED: A or B?\nA: x", "rec9"
            )
        ],
    )
    when, uuid = timing.marker_ask(worker)
    ask_id = timing.marker_ask_id("sid", uuid)
    assert ask_id == "ask1:sid:rec:rec9#0"
    coordinator = write_transcript(
        tmp_path / "c.jsonl",
        [assistant("2026-12-02T10:04:30Z", f"[ASK-RELAY] {ask_id}\nA or B?\n1. A")],
    )
    assert timing.delivery_seconds(when, coordinator, ask_id) == 270
    assert timing.relay_count(coordinator, ask_id) == 1
    assert timing.delivery_seconds(when, coordinator, "ask1:other") is None
    assert timing.options_in_order(timing.relay_text(coordinator, ask_id), ["A", "B"])
    assert not timing.suggestion_relayed(coordinator, "run the tests")
    assert timing.suggestion_relayed(coordinator, "a or b")


def test_a_selection_gives_its_labels_in_array_order(tmp_path):
    record = {
        "type": "assistant",
        "timestamp": "2026-12-02T10:00:00Z",
        "message": {
            "content": [
                {
                    "type": "tool_use",
                    "id": "toolu_1",
                    "name": "AskUserQuestion",
                    "input": {
                        "questions": [
                            {"options": [{"label": "Red"}, {"label": "Blue"}]}
                        ]
                    },
                }
            ]
        },
    }
    when, tool_id, labels = timing.selection_ask(
        write_transcript(tmp_path / "s.jsonl", [record])
    )
    assert (tool_id, labels) == ("toolu_1", ["Red", "Blue"])
    assert when == datetime(2026, 12, 2, 10, 0, tzinfo=timezone.utc)
    assert timing.selection_ask_id("sid", tool_id) == "ask1:sid:tu:toolu_1"


def test_a_push_line_gives_its_time_only_for_a_matching_needle(tmp_path):
    coordinator = write_transcript(
        tmp_path / "c.jsonl",
        [
            assistant(
                "2026-12-02T10:05:00Z", "[PUSH-SEEN] question Ask use A or B? first"
            )
        ],
    )
    assert timing.push_seen(coordinator, "use a or b") == datetime(
        2026, 12, 2, 10, 5, tzinfo=timezone.utc
    )
    assert timing.push_seen(coordinator, "other") is None


def test_a_bash_orchestration_ask_gives_its_time_and_tool_use_id(tmp_path):
    def bash(command):
        return {
            "type": "assistant",
            "timestamp": "2026-12-02T10:00:00Z",
            "message": {
                "content": [
                    {
                        "type": "tool_use",
                        "id": "toolu_9",
                        "name": "Bash",
                        "input": {"command": command},
                    }
                ]
            },
        }

    path = write_transcript(
        tmp_path / "b.jsonl",
        [bash("ls"), bash("orca-ide orchestration ask --question 'q?'")],
    )
    when, tool_id = timing.bash_ask(path)
    assert tool_id == "toolu_9" and when.year == 2026
    assert (
        timing.bash_ask(
            write_transcript(
                tmp_path / "n.jsonl", [bash("orca-ide orchestration ask --resume m")]
            )
        )
        is None
    )


def test_the_real_net_command_uses_the_isolated_home_ledger_and_run(tmp_path):
    suite = harness.Suite(repo=Path("/repo"), work=tmp_path, evidence=tmp_path / "ev")
    suite.run_id = "run_0123456789ab"
    check = suite.net_command("check")
    assert (
        f"HOME={tmp_path / 'home'}" in check
        and "--check --run run_0123456789ab" in check
    )
    assert f"SUPERCLAUDE_ASK_LEDGER={tmp_path / 'asks.json'}" in check
    assert suite.net_command("send").endswith("--send --run run_0123456789ab")


def test_the_throwaway_automation_is_created_unique_and_removed(tmp_path, monkeypatch):
    calls = []

    def runner(args):
        calls.append(args)
        if args[:2] == ["automations", "create"]:
            return 0, json.dumps(
                {"ok": True, "result": {"automation": {"id": "auto_1"}}}
            )
        if args[:2] == ["automations", "list"]:
            listed = (
                []
                if ["automations", "remove", "auto_1", "--json"] in calls
                else [{"id": "auto_1", "name": "x"}]
            )
            return 0, json.dumps({"ok": True, "result": {"automations": listed}})
        return 0, json.dumps({"ok": True, "result": {}})

    monkeypatch.setattr(harness, "orca_runner", runner)
    suite = harness.Suite(
        repo=Path("/repo"), work=tmp_path, evidence=tmp_path / "ev", orca=Orca(runner)
    )
    suite.run_id, suite.worktree = "run_0123456789ab", Path("/scratch")
    assert suite.install_real_net() == "auto_1"
    create = next(c for c in calls if c[:2] == ["automations", "create"])
    name = create[create.index("--name") + 1]
    assert name.startswith("ironclaude-ask-net-c5-") and name != "ironclaude-ask-net"
    assert (
        "path:/scratch" in create
        and "--run run_0123456789ab" in create[create.index("--precheck") + 1]
    )
    assert suite.remove_net() is True and suite.net_id is None


def test_the_launch_retry_ignores_the_wrapper_warning(tmp_path):
    """A live-session screen that only says "ccsession-orca not found" must not resend the command."""
    import re

    pattern = r"exec: \S*claude: not found"
    warning = "claude: ccsession-orca not found, starting claude without session naming"
    failure = "/usr/local/bin/claude: 10: exec: /opt/nvm/versions/node/v24/bin/claude: not found"
    assert re.search(pattern, warning) is None
    assert re.search(pattern, failure) is not None


def test_mailbox_arrival_is_the_tool_result_not_the_printed_line(tmp_path):
    ask_id = "ask1:sid:rec:u#0"
    result = {
        "type": "user",
        "timestamp": "2026-12-02T10:03:00Z",
        "message": {
            "content": [
                {
                    "type": "tool_result",
                    "content": f'{{"subject": "Ask relay", "body": "[ASK-RELAY] {ask_id}"}}',
                }
            ]
        },
    }
    path = write_transcript(tmp_path / "c.jsonl", [result])
    assert timing.mailbox_arrival(path, ask_id) == datetime(
        2026, 12, 2, 10, 3, tzinfo=timezone.utc
    )
    assert timing.relay_count(path, ask_id) == 0  # nothing printed: not a relay
    assert timing.mailbox_arrival(path, "ask1:other") is None


def test_the_launch_retry_resends_only_on_the_real_exec_failure(tmp_path, monkeypatch):
    """Drive Suite._claude itself: the wrapper warning sends once, the exec failure resends."""
    sends = []

    def runner(args):
        sends.append(args)
        result = (
            {"terminal": {"handle": "t1"}} if args[:2] == ["terminal", "create"] else {}
        )
        return 0, json.dumps({"ok": True, "result": result})

    def make(screens):
        suite = harness.Suite(
            repo=Path("/r"), work=tmp_path, evidence=tmp_path / "ev", orca=Orca(runner)
        )
        shown = iter(screens)
        monkeypatch.setattr(
            harness.Suite, "screen", lambda self, h: next(shown, screens[-1])
        )
        monkeypatch.setattr(
            harness.Suite, "_first_run_prompts", lambda self, h, wait_s=45: None
        )
        monkeypatch.setattr(harness.time, "sleep", lambda s: None)
        return suite

    warning = "claude: ccsession-orca not found, starting claude without session naming"
    failure = "/usr/local/bin/claude: 10: exec: /opt/nvm/v24/bin/claude: not found"
    sends.clear()
    make([warning]).start_worker("w", "hi")
    # worker start sends the launch once on a warning-only screen
    assert sum(1 for a in sends if a[:2] == ["terminal", "send"]) == 1
    sends.clear()
    make([failure, warning]).start_worker("w", "hi")
    assert sum(1 for a in sends if a[:2] == ["terminal", "send"]) == 2
    sends.clear()
    make([failure]).start_worker("w", "hi")  # never recovers: stops after 3 tries
    assert sum(1 for a in sends if a[:2] == ["terminal", "send"]) == 3
    assert harness.LAUNCH_FAILED.search(failure) and not harness.LAUNCH_FAILED.search(
        warning
    )


def test_automation_sessions_join_the_budget_once(tmp_path, monkeypatch):
    home = tmp_path / "home"
    suite = harness.Suite(
        repo=Path("/r"), work=tmp_path / "w", evidence=tmp_path / "ev"
    )
    suite.worktree = Path("/scratch/wt")
    folder = home / ".claude" / "projects" / "-scratch-wt"
    folder.mkdir(parents=True)
    suite.net_installed_at = 1000.0
    old, new = folder / "old.jsonl", folder / "new.jsonl"
    old.write_text("{}")
    new.write_text("{}")
    import os

    os.utime(old, (900, 900))
    os.utime(new, (2000, 2000))
    monkeypatch.setattr(harness.Path, "home", classmethod(lambda cls: home))
    assert [s.session_id for s in suite.adopt_automation_sessions()] == ["new"]
    assert suite.sessions[0].transcript == new and suite.sessions[0].handle == ""
    assert suite.adopt_automation_sessions() == []  # never twice


def test_the_budget_window_starts_before_the_automation_is_created(
    tmp_path, monkeypatch
):
    """Issue 1118 finding 4: a first run that writes before the create reply returns still counts."""
    clock = [1000.0]
    home = tmp_path / "home"
    folder = home / ".claude" / "projects" / "-scratch"
    folder.mkdir(parents=True)

    def runner(args):
        if args[:2] == ["automations", "create"]:
            clock[0] = (
                1005.0  # the create call takes 5 s; the first run writes during it
            )
            for name, mtime in (("between", 1002.0), ("old", 900.0)):
                (folder / f"{name}.jsonl").write_text("{}")
                os.utime(folder / f"{name}.jsonl", (mtime, mtime))
            return 0, json.dumps(
                {"ok": True, "result": {"automation": {"id": "auto_1"}}}
            )
        return 0, json.dumps({"ok": True, "result": {}})

    monkeypatch.setattr(harness.time, "time", lambda: clock[0])
    monkeypatch.setattr(harness.Path, "home", classmethod(lambda cls: home))
    suite = harness.Suite(
        repo=Path("/repo"), work=tmp_path, evidence=tmp_path / "ev", orca=Orca(runner)
    )
    suite.run_id, suite.worktree = "run_0123456789ab", Path("/scratch")
    suite.install_real_net()
    assert harness.NET_START_SKEW_S == 30
    assert suite.net_installed_at == 1000.0 - harness.NET_START_SKEW_S  # not 1005.0
    adopted = [s.session_id for s in suite.adopt_automation_sessions()]
    # the transcript written during the create call is adopted (the old code, which took the time
    # after create, would have dropped it); one older than the start minus the margin is not
    assert adopted == ["between"]


def test_an_outstanding_bash_call_needs_its_tool_use_and_no_result(tmp_path):
    def tool_use(tid, cmd):
        return {
            "type": "assistant",
            "message": {
                "content": [
                    {
                        "type": "tool_use",
                        "id": tid,
                        "name": "Bash",
                        "input": {"command": cmd},
                    }
                ]
            },
        }

    result = {
        "type": "user",
        "message": {
            "content": [{"type": "tool_result", "tool_use_id": "t1", "content": "ok"}]
        },
    }
    running = write_transcript(tmp_path / "a.jsonl", [tool_use("t1", "sleep 240")])
    assert timing.outstanding_bash(running, "sleep 240") == "t1"
    done = write_transcript(tmp_path / "b.jsonl", [tool_use("t1", "sleep 240"), result])
    assert timing.outstanding_bash(done, "sleep 240") is None
    typed_only = write_transcript(
        tmp_path / "c.jsonl", [assistant("2026-12-02T10:00:00Z", "run sleep 240")]
    )
    assert (
        timing.outstanding_bash(typed_only, "sleep 240") is None
    )  # a prompt is not a tool use
    # the needle must be the command (or one command of a `&&` / `;` chain), not a substring
    for command in ("echo sleep 240", "sleep 2400", "printf 'sleep 240'"):
        other = write_transcript(tmp_path / "d.jsonl", [tool_use("t1", command)])
        assert timing.outstanding_bash(other, "sleep 240") is None, command
    for command in (
        "  sleep 240  ",
        "sleep 240 && echo done",
        "cd x && sleep 240",
        "echo go; sleep 240; echo done",
    ):
        other = write_transcript(tmp_path / "e.jsonl", [tool_use("t1", command)])
        assert timing.outstanding_bash(other, "sleep 240") == "t1", command


# --- C5 busy window (issue 1118, finding 3): the verdict and its evidence, free of paid spend ---

BASE = datetime(2026, 12, 2, 10, 0, 0, tzinfo=timezone.utc)
SLEEP = timing.busy_command("/tmp/busy-flag")
ASK = "ask1:sid:rec:u1#0"


def at(seconds: int) -> str:
    """A transcript timestamp `seconds` after the base time."""
    return (BASE + timedelta(seconds=seconds)).strftime("%Y-%m-%dT%H:%M:%SZ")


def when(seconds: int) -> datetime:
    return BASE + timedelta(seconds=seconds)


def bash_use(seconds: int, tool_id: str, command: str) -> dict:
    block = {
        "type": "tool_use",
        "id": tool_id,
        "name": "Bash",
        "input": {"command": command},
    }
    return {
        "type": "assistant",
        "uuid": f"a-{tool_id}",
        "timestamp": at(seconds),
        "message": {"content": [block]},
    }


def tool_result(seconds: int, tool_id: str, content: str = "ok") -> dict:
    block = {"type": "tool_result", "tool_use_id": tool_id, "content": content}
    return {
        "type": "user",
        "uuid": f"r-{tool_id}-{seconds}",
        "timestamp": at(seconds),
        "message": {"content": [block]},
    }


def busy_transcript(tmp_path, result_at=540, arrival_at=541) -> Path:
    """The coordinator runs the sleep at 0 s; its result and the relay message come back later."""
    records = [bash_use(0, "sl", SLEEP)]
    if result_at is not None:
        records.append(tool_result(result_at, "sl"))
    if arrival_at is not None:
        records.append(tool_result(arrival_at, "chk", f"Ask relay {ASK}"))
    return write_transcript(tmp_path / "busy.jsonl", records)


def busy_verdict_of(path: Path, delivered_s: int | None, row=True):
    """`busy_verdict` over a transcript and a ledger row whose `delivered_at` is `delivered_s`."""
    ledger_row = None
    if row:
        ledger_row = {} if delivered_s is None else {"delivered_at": at(delivered_s)}
    return timing.busy_verdict(*timing.busy_facts(path, SLEEP, ASK, ledger_row))


def test_busy_when_the_relay_was_sent_inside_the_sleep_and_read_after_it(tmp_path):
    path = busy_transcript(tmp_path)
    busy, why = busy_verdict_of(path, 100)
    assert busy, why
    # the margin boundary: 419 s plus the 120 s margin is still before the 540 s result
    assert busy_verdict_of(path, 419)[0] is True
    assert timing.BUSY_MARGIN_S == 120


def test_not_busy_when_delivered_at_is_before_the_sleep_started(tmp_path):
    busy, why = busy_verdict_of(busy_transcript(tmp_path), -30)
    assert not busy and "before the busy step started" in why


def test_not_busy_when_the_margin_does_not_fit_before_the_sleep_result(tmp_path):
    path = busy_transcript(tmp_path)
    for delivered_s in (420, 421, 539):
        busy, why = busy_verdict_of(path, delivered_s)
        assert not busy and "margin does not fit" in why, delivered_s


def test_not_busy_when_the_mailbox_arrival_is_before_the_sleep_result(tmp_path):
    busy, why = busy_verdict_of(busy_transcript(tmp_path, arrival_at=500), 100)
    assert not busy and "mailbox arrival" in why and "before" in why


def test_an_undecided_busy_input_is_not_busy_with_a_reason(tmp_path):
    open_window = busy_transcript(tmp_path, result_at=None, arrival_at=None)
    busy, why = busy_verdict_of(open_window, 100)
    assert not busy and "no tool result yet" in why  # the window is open
    path = busy_transcript(tmp_path)
    for row in (False, True):  # no ledger row at all, and a row with no `delivered_at`
        busy, why = busy_verdict_of(path, None, row=row)
        assert not busy and "no `delivered_at`" in why
    no_arrival = busy_transcript(tmp_path, arrival_at=None)
    busy, why = busy_verdict_of(no_arrival, 100)
    assert not busy and "no mailbox arrival" in why
    no_sleep = write_transcript(tmp_path / "none.jsonl", [bash_use(0, "x", "ls")])
    busy, why = busy_verdict_of(no_sleep, 100)
    assert not busy and "no busy step" in why


def test_the_sleep_window_pairs_the_tool_use_and_result_by_id(tmp_path):
    records = [
        bash_use(0, "sl", SLEEP),
        bash_use(5, "other", "ls"),
        tool_result(10, "other"),  # another call's result must not close the sleep
        tool_result(540, "sl"),
    ]
    path = write_transcript(tmp_path / "w.jsonl", records)
    assert timing.bash_window(path, SLEEP) == (when(0), when(540))
    assert timing.bash_window(path, "ls") == (when(5), when(10))
    still_open = write_transcript(tmp_path / "o.jsonl", records[:3])
    assert timing.bash_window(still_open, SLEEP) == (when(0), None)
    assert timing.bash_window(path, "sleep 5") is None


def test_a_mailbox_only_c5_failure_still_records_the_busy_evidence(tmp_path):
    """The coordinator read the relay message but printed no `[ASK-RELAY]` line, so the case fails
    before its verdict; the evidence is still collected: no ledger row, so no `delivered_at`."""
    path = busy_transcript(tmp_path)
    got = timing.busy_evidence(path, SLEEP, ASK, None)
    assert got == {
        "busy_sleep_start": when(0).isoformat(),
        "busy_sleep_end": when(540).isoformat(),
        "busy_sleep_open": False,
        "delivered_at": None,
        "mailbox_arrival": when(541).isoformat(),
    }
    opened = timing.busy_evidence(
        busy_transcript(tmp_path, result_at=None, arrival_at=None), SLEEP, None, {}
    )
    assert opened["busy_sleep_open"] is True and opened["busy_sleep_end"] is None
    assert opened["mailbox_arrival"] is None and opened["delivered_at"] is None
    row = {"delivered_at": at(100)}
    assert timing.busy_evidence(path, SLEEP, ASK, row)["delivered_at"] == (
        when(100).isoformat()
    )


def test_the_busy_prompt_carries_the_sleep_and_the_bash_timeout():
    prompt = timing.busy_prompt("/tmp/flag")
    assert timing.busy_command("/tmp/flag") in prompt and "600000 ms" in prompt
    assert (
        "until [ -e /tmp/flag ]; do sleep 2; done" in prompt
    )  # a wait, never a bare `sleep N`
    assert timing.BUSY_TIMEOUT_MS == 600000  # the most the Bash tool allows


def test_c5_waits_until_just_after_the_next_five_minute_tick():
    assert timing.wait_after_tick_s(3000.0) == 5.0  # on a tick: 5 s later
    assert timing.wait_after_tick_s(3002.0) == 3.0
    assert timing.wait_after_tick_s(3100.0) == 205.0  # 5 s past the tick at 3300
    # the budget the comment states: sweep send by tick + 410 s, flag by + 545 s, under 600 s
    assert 300 + 110 + timing.BUSY_MARGIN_S + 15 < timing.BUSY_TIMEOUT_MS / 1000


def test_the_coordinator_brief_keeps_the_parts_the_relay_depends_on():
    """Issue 1118 (option a): a later edit cannot drop a part of the relay rule unseen."""
    brief = harness.COORDINATOR_BRIEF
    for part in (
        "`[ASK-RELAY] ask1:`",  # the first-line rule
        "as the very first characters of that reply",  # the reply-text-first rule
        "with no other text and no tool call before it",
        "--ack",  # acknowledged only after the reply text
        "only after that reply text is written",
        "`[PUSH-SEEN] <type> <subject> <first line of the body>`",  # every other message
        "`orca-ide orchestration check --wait --timeout-ms 500000 --json`",  # the loop
        "timeout of 600000 ms",
    ):
        assert part in brief, part
    # the brief names no model id and no absolute path, and the reply rule comes before the ack
    for model in ("sonnet", "haiku", "opus", "claude-"):
        assert model not in brief.lower(), model
    assert not re.search(r"(?:^|[\s`])/[A-Za-z]", brief)
    assert brief.index("very first characters") < brief.index("--ack")
    # the suite launches the coordinator with this constant, unchanged
    assert inspect.getsource(harness.Suite).count("COORDINATOR_BRIEF") == 1


# --- the coordinator tail of a missing `[ASK-RELAY]` line (issue 1118, Task 6) ---------------------


def test_the_assistant_text_tail_is_bounded_and_skips_everything_but_assistant_text(
    tmp_path,
):
    few = write_transcript(
        tmp_path / "few.jsonl",
        [
            assistant(at(0), "first\n\nsecond"),
            tool_result(5, "x", "not assistant text"),
        ],
    )
    assert timing.assistant_text_tail(few) == ["first", "second"]  # blank line skipped
    many = write_transcript(
        tmp_path / "many.jsonl",
        [assistant(at(i), f"line {i}", uuid=f"u{i}") for i in range(30)],
    )
    tail = timing.assistant_text_tail(many)
    assert len(tail) == timing.TAIL_LINES == 20
    assert tail[0] == "line 10" and tail[-1] == "line 29"  # the last 20, oldest first
    assert timing.assistant_text_tail(many, limit=3) == [
        "line 27",
        "line 28",
        "line 29",
    ]
    none = write_transcript(tmp_path / "none.jsonl", [tool_result(0, "x")])
    assert timing.assistant_text_tail(none) == []


def test_a_mailbox_arrival_without_a_printed_line_still_fails_and_shows_the_tail(
    tmp_path,
):
    """C1 as it failed: the message reached the mailbox, the coordinator never printed the line."""
    from tests.paid import test_terminal_asks_real as real

    path = write_transcript(
        tmp_path / "c.jsonl",
        [
            tool_result(300, "chk", f"Ask relay {ASK}"),
            assistant(at(301), "I read the message and summarised it for you.", "u1"),
        ],
    )

    class Stub:  # the suite's two methods the check uses; the real wait would take 720 s
        def wait_relay(self, ask_id):
            return False

        def coordinator_transcript(self):
            return path

    notes: dict = {}
    with pytest.raises(AssertionError) as failed:
        real.delivered_within_limit(Stub(), when(0), ASK, notes)
    text = str(failed.value)
    assert f"no [ASK-RELAY] line for {ASK}" in text
    assert "mailbox arrival 300.0 s" in text  # the arrival is still recorded
    assert "I read the message and summarised it for you." in text  # the tail
    assert notes["coordinator_tail"] == [
        "I read the message and summarised it for you."
    ]
    assert notes["mailbox_seconds"] == 300.0
    # a printed line passes the first check: the pass rule is unchanged
    ok = write_transcript(
        tmp_path / "ok.jsonl", [assistant(at(60), f"[ASK-RELAY] {ASK}\nA or B?")]
    )

    class Printed(Stub):
        def wait_relay(self, ask_id):
            return True

        def coordinator_transcript(self):
            return ok

    done: dict = {}
    real.delivered_within_limit(Printed(), when(0), ASK, done)
    assert "coordinator_tail" not in done and done["delivery_seconds"] == 60
