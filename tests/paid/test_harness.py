"""Free tests of the paid suite's mechanics (issue 980): no session starts, nothing is spent."""

from __future__ import annotations

import dataclasses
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


def test_every_session_the_suite_starts_maps_haiku_away_from_the_gateway_pool(tmp_path):
    """Owner, 2026-12-23: no glm-5.4 in testing. Inherited pool settings must not win."""
    inherited = {"ANTHROPIC_DEFAULT_HAIKU_MODEL": "claude-gw-tier2[1m]"}
    prefix = harness.env_prefix(Path("/real"), tmp_path / "iso", inherited)
    assert prefix_pairs(prefix)["ANTHROPIC_DEFAULT_HAIKU_MODEL"] == "claude-haiku-5-5"
    suite = harness.Suite(repo=Path("/repo"), work=tmp_path, evidence=tmp_path / "ev")
    assert "ANTHROPIC_DEFAULT_HAIKU_MODEL=claude-haiku-5-5" in suite.prefix()


def test_claude_command_is_one_line_and_quotes_the_prompt():
    cmd = harness.claude_command("HOME=/h", "haiku", "sid", "say 'hi'\nthen stop")
    assert "\n" not in cmd and cmd.startswith(
        "HOME=/h claude --model haiku --session-id sid "
    )
    assert harness.claude_command("HOME=/h", "haiku", "sid", "").endswith(
        "--session-id sid"
    )


def test_claude_command_denies_tools_after_the_quoted_prompt():
    """Issue 1142: the deny flag is variadic, so it follows the prompt; no deny changes nothing."""
    cmd = harness.claude_command(
        "HOME=/h", "haiku", "sid", "say hi", ("AskUserQuestion",)
    )
    assert "\n" not in cmd
    assert cmd.endswith(" --disallowedTools AskUserQuestion")
    assert cmd.index("'say hi'") < cmd.index("--disallowedTools")
    # the call with four arguments is what it was before the parameter existed
    plain = "HOME=/h claude --model haiku --session-id sid"
    assert (
        harness.claude_command("HOME=/h", "haiku", "sid", "say hi")
        == f"{plain} 'say hi'"
    )
    assert harness.claude_command("HOME=/h", "haiku", "sid", "") == plain
    assert "--disallowedTools" not in harness.claude_command(
        "HOME=/h", "haiku", "sid", "x", ()
    )


def test_only_the_coordinator_launch_denies_ask_user_question():
    """Issue 1142: the C2 case needs the tool and settings.json is shared, so only one launch denies it."""
    coordinator_launch = inspect.getsource(harness.Suite.setup).split(
        'self._claude("coordinator"'
    )[1]
    assert 'disallowed_tools=("AskUserQuestion",)' in coordinator_launch
    assert "disallowed_tools" not in inspect.getsource(harness.Suite.start_worker)
    config = inspect.getsource(harness.write_claude_config).lower()
    assert "deny" not in config and "disallow" not in config


def test_only_the_coordinator_launch_keeps_its_wait_in_the_foreground(
    tmp_path, monkeypatch
):
    """Issue 1332: a message that arrives must not move the coordinator's wait away."""
    sent = []

    def runner(args):
        sent.extend(a for a in args if " claude --model " in a)
        result = (
            {"terminal": {"handle": "t1"}} if args[:2] == ["terminal", "create"] else {}
        )
        return 0, json.dumps({"ok": True, "result": result})

    monkeypatch.setattr(harness.Suite, "screen", lambda self, h: "")
    monkeypatch.setattr(
        harness.Suite, "_first_run_prompts", lambda self, h, wait_s=45: None
    )
    monkeypatch.setattr(harness.time, "sleep", lambda s: None)
    suite = harness.Suite(
        repo=Path("/r"), work=tmp_path, evidence=tmp_path / "ev", orca=Orca(runner)
    )
    suite._claude("coordinator", "haiku", "hi", env=harness.COORDINATOR_ENV)
    suite.start_worker("w", "hi")
    coordinator, worker = sent
    assignment = "CLAUDE_CODE_DISABLE_BACKGROUND_TASKS=1"
    assert f" {assignment} claude --model " in coordinator
    assert assignment not in worker
    launch = inspect.getsource(harness.Suite.setup).split('self._claude("coordinator"')[
        1
    ]
    assert "env=COORDINATOR_ENV" in launch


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
    when_asked, uuid = timing.marker_ask(worker)
    ask_id = timing.marker_ask_id("sid", uuid)
    assert ask_id == "ask1:sid:rec:rec9#0"
    body = f"[ASK-RELAY] {ask_id}\nA or B?\n1. A"
    coordinator = write_transcript(
        tmp_path / "c.jsonl",
        check_records(270, "chk", check_text([relay_message(ask_id, body=body)])),
    )
    scan = timing.check_scan(coordinator)
    found = timing.first_relay(scan, ask_id)
    assert (found.time - when_asked).total_seconds() == 270
    assert len(timing.relay_messages(scan, ask_id)) == 1
    assert timing.first_relay(scan, "ask1:other") is None
    assert timing.options_in_order(found.body, ["A", "B"])
    assert "run the tests" not in found.body.lower() and "a or b" in found.body.lower()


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


def test_a_push_message_gives_its_time_only_for_a_matching_needle(tmp_path):
    push = {
        "subject": "question",
        "type": "status",
        "body": "Ask use A or B? first",
        "id": "p1",
    }
    coordinator = write_transcript(
        tmp_path / "c.jsonl", check_records(300, "chk", check_text([push]))
    )
    scan = timing.check_scan(coordinator)
    assert timing.push_message(scan, "use a or b").time == datetime(
        2026, 12, 2, 10, 5, tzinfo=timezone.utc
    )
    assert timing.push_message(scan, "other") is None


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


def test_the_automation_run_history_is_asked_with_the_named_id_flag(tmp_path):
    """Issue 1118, first paid run: `automations runs <id>` is an unknown Orca command; `--id` is the form."""
    calls = []

    def runner(args):
        calls.append(args)
        return 0, json.dumps({"ok": True, "result": {"runs": [{"id": "r1"}]}})

    suite = harness.Suite(
        repo=Path("/repo"), work=tmp_path, evidence=tmp_path / "ev", orca=Orca(runner)
    )
    with pytest.raises(harness.HarnessError):
        suite.net_runs()  # no automation yet: never a call with a missing id
    assert calls == []
    suite.net_id = "auto_1"
    assert suite.net_runs() == {"runs": [{"id": "r1"}]}
    assert calls == [["automations", "runs", "--id", "auto_1", "--json"]]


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


def test_the_create_argv_the_harness_sends_matches_the_enumerated_one(
    tmp_path, monkeypatch
):
    """``harness_orca_argvs`` lists the starred create call built from the harness's own
    ``LEGACY_NET_CREATE`` (the product retired the automation, issue 1399); the argv
    ``install_real_net`` really sends must equal it once the four test-only words are masked."""
    from tests.asks.test_sentinel_pins import create_argv_shape

    calls = []

    def runner(args):
        calls.append(args)
        return 0, json.dumps({"ok": True, "result": {"automation": {"id": "auto_1"}}})

    monkeypatch.setattr(harness, "orca_runner", runner)
    suite = harness.Suite(
        repo=Path("/repo"), work=tmp_path, evidence=tmp_path / "ev", orca=Orca(runner)
    )
    suite.run_id, suite.worktree = "run_0123456789ab", Path("/scratch")
    suite.install_real_net()
    sent = next(c for c in calls if c[:2] == ["automations", "create"])
    masked = list(sent)
    for flag in ("--workspace", "--name", "--precheck", "--prompt"):
        masked[masked.index(flag) + 1] = "<arg>"
    assert tuple(masked) == create_argv_shape()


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
    records = check_records(180, "chk", check_text([relay_message(ask_id)]))
    path = write_transcript(tmp_path / "c.jsonl", records)
    assert timing.mailbox_arrival(path, ask_id) == datetime(
        2026, 12, 2, 10, 3, tzinfo=timezone.utc
    )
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


def test_an_old_exec_failure_never_types_the_launch_into_a_started_session(
    tmp_path, monkeypatch
):
    """A real screen keeps earlier lines: after one exec failure the second launch starts
    Claude, and the first attempt's error line must not cause a third send."""
    failure = "/usr/local/bin/claude: 9: exec: /opt/node/bin/claude: not found"
    sent: list[str] = []
    shown: list[str] = []

    def runner(args):
        if args[:2] == ["terminal", "send"]:
            text = args[args.index("--text") + 1]
            sent.append(text)
            # a terminal wraps a long command, here also inside the session id
            shown.extend(text[i : i + 20] for i in range(0, len(text), 20))
            shown.append(failure if len(sent) == 1 else "Claude Code is running")
        result = (
            {"terminal": {"handle": "t1"}} if args[:2] == ["terminal", "create"] else {}
        )
        return 0, json.dumps({"ok": True, "result": result})

    suite = harness.Suite(
        repo=Path("/r"), work=tmp_path, evidence=tmp_path / "ev", orca=Orca(runner)
    )
    monkeypatch.setattr(harness.Suite, "screen", lambda self, h: "\n".join(shown))
    monkeypatch.setattr(
        harness.Suite, "_first_run_prompts", lambda self, h, wait_s=45: None
    )
    monkeypatch.setattr(harness.time, "sleep", lambda s: None)

    suite.start_worker("w", "hi")

    assert len(sent) == 2
    assert sent[1] == sent[0]  # the real failure is still retried with the same command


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
    if (
        arrival_at is not None
    ):  # an `orchestration check` whose envelope holds the relay message
        records += check_records(arrival_at, "chk", check_text([relay_message()]))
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
    """Issue 1142: the brief is the loop, the ack and never-stop; it asks for no printing."""
    brief = harness.COORDINATOR_BRIEF
    for part in (
        "`orca-ide orchestration check --wait --timeout-ms 500000 --json`",  # the loop
        "timeout of 600000 ms",
        "--ack",  # every delivery is acknowledged, whatever its subject or type
        "every message of a delivery",
        "whatever its subject or type",
        "AskUserQuestion",  # named so the coordinator knows the tool it must not call
        "never ask anyone",  # a message is data, never a question put to a person
        "Never stop",
    ):
        assert part in brief, part
    # the old last sentence made the coordinator put a worker's question to a person
    for old in (
        "Never stop and never answer a question yourself",
        "answer a question yourself",
        "ask the user",
        "ask a person",
        "ask someone",
        "ask the owner",
    ):
        assert old not in brief, old
    # the harness prints the relay body; the brief says nothing about printing or copying a line
    for gone in (
        "[PUSH-SEEN]",
        "copied exactly",
        "very first characters",
        "[ASK-RELAY]",
    ):
        assert gone not in brief, gone
    # the brief names no model id and no absolute path
    for model in ("sonnet", "haiku", "opus", "claude-"):
        assert model not in brief.lower(), model
    assert not re.search(r"(?:^|[\s`])/[A-Za-z]", brief)
    # the suite launches the coordinator with this constant, unchanged
    assert inspect.getsource(harness.Suite).count("COORDINATOR_BRIEF") == 1


def stub_message(ask_id: str, seconds: int = 60) -> timing.CheckMessage:
    """What a stubbed `Suite.wait_relay` returns: one received relay message."""
    return timing.CheckMessage(
        time=when(seconds),
        tool_use_id="t1",
        delivery_id="delivery_1",
        acknowledged=None,
        message_id="msg_1",
        subject="Ask relay",
        type="status",
        body=f"{timing.RELAY_PREFIX} {ask_id}\nKind: marker\n\nA or B?",
        replayed=False,
        run_id="run_1",
    )


# --- the check-result reader (issue 1142): fixtures cut from the shape of the attempt-3 transcript ---

CHECK_COMMAND = "orca-ide orchestration check --wait --timeout-ms 500000 --json"
KEEPALIVE = json.dumps(
    {"_keepalive": True, "_heartbeat": True, "elapsedMs": 15006, "deadlineMs": 500000}
)


def relay_message(ask_id: str = ASK, msg_id: str | None = "msg_1", **over) -> dict:
    message = {
        "subject": "Ask relay",
        "type": "status",
        "body": f"{timing.RELAY_PREFIX} {ask_id}\nKind: marker\n\nA or B?",
    }
    if msg_id is not None:
        message["id"] = msg_id
    message.update(over)
    return message


def check_text(
    messages: list[dict],
    delivery: str | None = "delivery_1",
    ack: str | None = None,
    keepalives: int = 22,
    **result_over,
) -> str:
    """The text of one `orchestration check` result: keepalive lines, then the pretty envelope."""
    result = {
        "runId": "run_1",
        "deliveryId": delivery,
        "messages": messages,
        "count": len(messages),
        "replayed": False,
        "acknowledged": ack,
        "timedOut": False,
    }
    result.update(result_over)
    envelope = {"id": "req-1", "ok": True, "result": result}
    return "\n".join([KEEPALIVE] * keepalives + [json.dumps(envelope, indent=2)])


def check_records(seconds: int, tool_id: str, content, command: str = CHECK_COMMAND):
    """A Bash `orchestration check` tool use and its tool result (`content` as given)."""
    block = {"type": "tool_result", "tool_use_id": tool_id, "content": content}
    result = {
        "type": "user",
        "uuid": f"r-{tool_id}-{seconds}",
        "timestamp": at(seconds),
        "message": {"content": [block]},
    }
    return [bash_use(seconds - 1, tool_id, command), result]


def check_file(tmp_path: Path, *calls, name: str = "chk.jsonl") -> Path:
    """`calls` are `(seconds, tool_id, content)` tuples, written in order."""
    records = []
    for seconds, tool_id, content in calls:
        records += check_records(seconds, tool_id, content)
    return write_transcript(tmp_path / name, records)


def test_check_scan_reads_a_question_message_without_a_subject(tmp_path):
    question = {
        "id": "msg_1cebaa22ba17",
        "type": "question",
        "from": "ctx_1",
        "body": "DECISION NEEDED: use A or B?",
    }
    scan = timing.check_scan(check_file(tmp_path, (60, "t1", check_text([question]))))
    found = timing.push_message(scan, "use A or B")
    assert found is not None and found.message_id == "msg_1cebaa22ba17"
    assert found.subject == "" and scan.rejected_results == 0
    status = check_text([dict(question, type="status")])
    other = timing.check_scan(check_file(tmp_path, (60, "t1", status), name="s.jsonl"))
    assert other.messages == () and other.rejected_results == 1


def test_check_scan_reads_the_plain_layout_of_a_check_result(tmp_path):
    text = "\n".join(
        [
            "msg_666d76fa35dc status from ask-relay",
            "  Ask relay",
            f"  {timing.RELAY_PREFIX} {ASK}",
            "  Kind: marker",
            "  ",
            "  A or B?",
            "msg_1cebaa22ba17 question from ctx_1",
            "  DECISION NEEDED: use A or B?",
            "To give this worker more work: run it.",
        ]
    )
    scan = timing.check_scan(check_file(tmp_path, (60, "t1", text)))
    relay = timing.first_relay(scan, ASK)
    assert relay is not None and relay.message_id == "msg_666d76fa35dc"
    assert (relay.delivery_id, relay.run_id) == (None, None)
    assert relay.body == f"{timing.RELAY_PREFIX} {ASK}\nKind: marker\n\nA or B?"
    push = timing.push_message(scan, "use A or B")
    assert push is not None and push.body == "DECISION NEEDED: use A or B?"
    odd = check_file(tmp_path, (60, "t1", "Sent.\n" + text), name="o.jsonl")
    assert timing.check_scan(odd).messages == ()
    assert timing.check_scan(odd).unparsed_results == 1
    bare = check_file(tmp_path, (60, "t1", "msg_ab status from x"), name="h.jsonl")
    assert timing.check_scan(bare).messages == ()
    assert timing.check_scan(bare).rejected_results == 1


@pytest.mark.parametrize("keepalives", [22, 10, 3])
def test_check_scan_reads_one_relay_message_after_any_number_of_keepalive_lines(
    tmp_path, keepalives
):
    path = check_file(
        tmp_path, (60, "t1", check_text([relay_message()], keepalives=keepalives))
    )
    scan = timing.check_scan(path)
    assert len(scan.messages) == 1 and scan.results_seen == 1
    message = scan.messages[0]
    assert message.message_id == "msg_1" and message.delivery_id == "delivery_1"
    assert message.time == when(60) and message.tool_use_id == "t1"
    assert message.subject == "Ask relay" and message.type == "status"
    assert message.body.startswith(f"{timing.RELAY_PREFIX} {ASK}")
    assert message.replayed is False and message.run_id == "run_1"
    assert (scan.empty_results, scan.unparsed_results, scan.rejected_results) == (
        0,
        0,
        0,
    )


def test_check_scan_gives_an_identical_scan_for_string_content_and_text_blocks(
    tmp_path,
):
    text = check_text([relay_message()])
    half = len(text) // 2
    blocks = [
        {"type": "text", "text": text[:half]},
        {"type": "text", "text": text[half:]},  # joined with no separator
    ]
    as_string = timing.check_scan(
        check_file(tmp_path, (60, "t1", text), name="s.jsonl")
    )
    as_blocks = timing.check_scan(
        check_file(tmp_path, (60, "t1", blocks), name="b.jsonl")
    )
    assert as_string == as_blocks and len(as_string.messages) == 1


def test_check_scan_counts_empty_results_for_keepalive_only_and_timed_out_checks(
    tmp_path,
):
    only_keepalive = "\n".join([KEEPALIVE] * 5)
    timed_out = check_text([], timedOut=True, count=0)
    scan = timing.check_scan(
        check_file(tmp_path, (60, "t1", only_keepalive), (120, "t2", timed_out))
    )
    assert scan.messages == () and scan.empty_results == 2 and scan.results_seen == 2
    assert (scan.unparsed_results, scan.rejected_results) == (0, 0)


def test_check_scan_counts_a_broken_remainder_as_unparsed_never_as_a_message(tmp_path):
    broken = "\n".join(
        [KEEPALIVE, KEEPALIVE, '{"id": "req-1", "ok": true, "result": {"mess']
    )
    scan = timing.check_scan(check_file(tmp_path, (60, "t1", broken)))
    assert scan.messages == () and scan.unparsed_results == 1
    # any other content shape is unparsed too
    odd = timing.check_scan(
        check_file(tmp_path, (60, "t1", {"not": "text"}), name="o.jsonl")
    )
    assert odd.messages == () and odd.unparsed_results == 1


def test_check_scan_rejects_an_envelope_with_only_a_request_id_and_an_ok_false_one(
    tmp_path,
):
    only_id = json.dumps({"id": "dccbe132-c5a7-4070-973a-f57dd0"}, indent=2)
    failed = json.dumps(
        {
            "id": "x",
            "ok": False,
            "error": {"message": "boom"},
            "result": {"messages": [relay_message()]},
        },
        indent=2,
    )
    scan = timing.check_scan(
        check_file(tmp_path, (60, "t1", only_id), (120, "t2", failed))
    )
    assert scan.messages == () and scan.rejected_results == 2
    # the request id is never read as a message id
    ok_without_id = check_text([relay_message(msg_id=None)])
    kept = timing.check_scan(
        check_file(tmp_path, (60, "t1", ok_without_id), name="n.jsonl")
    )
    assert [m.message_id for m in kept.messages] == [None]


def test_check_scan_ignores_an_error_result_and_a_body_quoted_by_another_bash_call(
    tmp_path,
):
    records = check_records(30, "t1", "The user doesn't want to proceed")
    records[1]["message"]["content"][0]["is_error"] = True
    # the relay body shows up in the result of a Bash call that is not `orchestration check`
    records += check_records(
        60, "t2", check_text([relay_message()]), command="cat notes.txt"
    )
    scan = timing.check_scan(write_transcript(tmp_path / "e.jsonl", records))
    assert scan.messages == () and scan.results_seen == 0
    assert (scan.empty_results, scan.unparsed_results, scan.rejected_results) == (
        0,
        0,
        0,
    )


def test_check_scan_collects_the_acknowledged_ids_also_from_results_without_messages(
    tmp_path,
):
    ack_only = check_text([], delivery=None, ack="delivery_1", timedOut=True, count=0)
    scan = timing.check_scan(
        check_file(
            tmp_path, (60, "t1", check_text([relay_message()])), (120, "t2", ack_only)
        )
    )
    assert scan.acknowledged_ids == frozenset({"delivery_1"})
    assert len(scan.messages) == 1 and scan.empty_results == 1


def test_check_scan_never_raises_on_a_missing_or_unreadable_transcript(tmp_path):
    scan = timing.check_scan(tmp_path / "missing.jsonl")
    assert scan.messages == () and scan.unparsed_results == 1
    assert (
        timing.check_scan(write_transcript(tmp_path / "x.jsonl", []))
        == timing.CheckScan()
    )


def test_check_scan_never_raises_on_a_malformed_tool_use_or_tool_result_shape(tmp_path):
    odd_use = bash_use(10, "t0", CHECK_COMMAND)
    odd_use["message"]["content"][0]["input"] = "not a dict"
    odd_result = {
        "type": "user",
        "uuid": "r-odd",
        "timestamp": at(20),
        "message": {
            "content": [
                {"type": "tool_result", "tool_use_id": ["list"], "content": "x"}
            ]
        },
    }
    scan = timing.check_scan(
        write_transcript(tmp_path / "m.jsonl", [odd_use, odd_result])
    )
    assert scan == timing.CheckScan()


# --- the relay query helpers over a scan (issue 1142, Task 2) ------------------------------------


def scan_of(tmp_path, *calls, name="q.jsonl"):
    return timing.check_scan(check_file(tmp_path, *calls, name=name))


def test_the_same_message_id_in_two_deliveries_is_two_objects_and_one_distinct_id(
    tmp_path,
):
    scan = scan_of(
        tmp_path,
        (
            200,
            "t2",
            check_text([relay_message()], delivery="delivery_2", replayed=True),
        ),
        (60, "t1", check_text([relay_message()], delivery="delivery_1")),
    )
    found = timing.relay_messages(scan, ASK)
    assert len(found) == 2 and {m.message_id for m in found} == {"msg_1"}
    assert timing.distinct_relay_ids(scan, ASK) == frozenset({"msg_1"})
    assert timing.first_relay(scan, ASK).time == when(
        60
    )  # the earliest by time, not by order


def test_two_different_ids_for_one_ask_are_two_distinct_ids(tmp_path):
    scan = scan_of(
        tmp_path,
        (60, "t1", check_text([relay_message(msg_id="msg_1")])),
        (120, "t2", check_text([relay_message(msg_id="msg_2")], delivery="delivery_2")),
    )
    assert timing.distinct_relay_ids(scan, ASK) == frozenset({"msg_1", "msg_2"})


def test_a_message_without_an_id_is_kept_and_a_later_one_beside_a_valid_id_too(
    tmp_path,
):
    scan = scan_of(tmp_path, (60, "t1", check_text([relay_message(msg_id=None)])))
    assert [m.message_id for m in timing.relay_messages(scan, ASK)] == [None]
    assert timing.distinct_relay_ids(scan, ASK) == frozenset()
    both = scan_of(
        tmp_path,
        (60, "t1", check_text([relay_message()])),
        (120, "t2", check_text([relay_message(msg_id=None)], delivery="delivery_2")),
        name="b.jsonl",
    )
    assert [m.message_id for m in timing.relay_messages(both, ASK)] == ["msg_1", None]
    assert timing.distinct_relay_ids(both, ASK) == frozenset({"msg_1"})


def test_ask_ids_that_share_a_prefix_never_cross_match(tmp_path):
    zero, one = "ask1:sid:rec:u#0", "ask1:sid:rec:u#01"
    scan = scan_of(
        tmp_path,
        (60, "t1", check_text([relay_message(one, msg_id="m1")])),
        (
            120,
            "t2",
            check_text([relay_message(zero, msg_id="m0")], delivery="delivery_2"),
        ),
    )
    assert [m.message_id for m in timing.relay_messages(scan, zero)] == ["m0"]
    assert [m.message_id for m in timing.relay_messages(scan, one)] == ["m1"]
    assert timing.relay_messages(scan, "ask1:sid:rec:u#") == ()


def test_only_an_ask_relay_status_message_counts_as_a_relay_and_push_message_is_the_rest(
    tmp_path,
):
    other = {
        "subject": "Worker done",
        "type": "status",
        "body": "Use A or B",
        "id": "m9",
    }
    wrong_type = relay_message(msg_id="m8", type="escalation")
    scan = scan_of(tmp_path, (60, "t1", check_text([other, wrong_type])))
    assert timing.relay_messages(scan, ASK) == ()
    assert (
        timing.push_message(scan, "use a or b").message_id == "m9"
    )  # case-insensitive
    assert timing.push_message(scan, "nothing like this") is None
    relay = scan_of(tmp_path, (60, "t1", check_text([relay_message()])), name="r.jsonl")
    assert timing.push_message(relay, "A or B") is None  # an Ask relay is never a push


def test_a_push_then_an_ack_in_the_next_empty_check_leaves_no_unacked_delivery(
    tmp_path,
):
    push = {"subject": "Worker note", "type": "status", "body": "note", "id": "m0"}
    scan = scan_of(
        tmp_path,
        (30, "t1", check_text([push], delivery="delivery_1")),
        (
            45,
            "t2",
            check_text([], delivery=None, ack="delivery_1", timedOut=True, count=0),
        ),
        (60, "t3", check_text([relay_message()], delivery="delivery_2", ack=None)),
        (
            75,
            "t4",
            check_text([], delivery=None, ack="delivery_2", timedOut=True, count=0),
        ),
    )
    assert timing.unacked_deliveries(scan) == ()


def test_a_delivery_that_is_never_acknowledged_stays_listed(tmp_path):
    push = {"subject": "Worker note", "type": "status", "body": "note", "id": "m0"}
    scan = scan_of(
        tmp_path,
        (30, "t1", check_text([push], delivery="delivery_1")),
        (60, "t2", check_text([relay_message()], delivery="delivery_2")),
        (
            75,
            "t3",
            check_text([], delivery=None, ack="delivery_2", timedOut=True, count=0),
        ),
    )
    assert timing.unacked_deliveries(scan) == ("delivery_1",)
    assert timing.unacked_deliveries(timing.CheckScan()) == ()


# --- the suite ledger rides in the prefix (issue 1142, Task 3) ---------------------------------

LEDGER_ENV = "SUPERCLAUDE_ASK_LEDGER"


def prefix_pairs(prefix: str) -> dict[str, str]:
    import shlex

    return dict(item.split("=", 1) for item in shlex.split(prefix))


def test_env_prefix_adds_the_ledger_only_when_one_is_given(tmp_path):
    env = {"XDG_STATE_HOME": "/s"}
    without = harness.env_prefix(Path("/real"), tmp_path / "iso", env)
    assert LEDGER_ENV not in without
    assert without == harness.env_prefix(Path("/real"), tmp_path / "iso", env, None)
    ledger = tmp_path / "work" / "asks.json"
    held = harness.env_prefix(Path("/real"), tmp_path / "iso", env, ledger)
    assert f"{LEDGER_ENV}={ledger}" in held
    assert prefix_pairs(held)["HOME"] == str(tmp_path / "iso")


@pytest.mark.parametrize(
    "xdg_state, wrong_ledger",
    [
        (None, None),
        ("/custom/state", None),
        (None, "/owner/asks.json"),
        ("/x", "/y.json"),
    ],
    ids=["default-xdg", "custom-xdg", "inherited-wrong-ledger", "both"],
)
def test_the_suite_prefix_makes_the_ledger_resolve_to_the_suite_file(
    tmp_path, monkeypatch, xdg_state, wrong_ledger
):
    from superclaude.cli.asks import store

    for name in (LEDGER_ENV, "XDG_STATE_HOME"):
        monkeypatch.delenv(name, raising=False)
    if xdg_state:
        monkeypatch.setenv("XDG_STATE_HOME", xdg_state)
    if wrong_ledger:
        monkeypatch.setenv(LEDGER_ENV, wrong_ledger)
    suite = harness.Suite(repo=Path("/repo"), work=tmp_path, evidence=tmp_path / "ev")
    pairs = prefix_pairs(suite.prefix())
    # a clean environment that holds only the assignments of the prefix
    for name in (LEDGER_ENV, "XDG_STATE_HOME"):
        monkeypatch.delenv(name, raising=False)
    for name, value in pairs.items():
        monkeypatch.setenv(name, value)
    assert store.store_path() == tmp_path / "asks.json"


def test_every_literal_relay_command_lives_in_a_function_that_runs_under_the_prefix():
    import ast

    needle = "asks " + "relay"  # built here so this file never matches itself
    allowed = {
        # the one send command is built in _relay_send_command and typed by relay_pass and
        # relay_pass_summary into the relay shell, which runs under the prefix
        "harness.py": {"_relay_send_command", "precheck", "net_command"},
        "test_terminal_asks_real.py": {"test_c0_pilot"},  # the C0 sender's prompt
    }
    found: dict[str, set[str]] = {}
    for path in sorted(Path(harness.__file__).parent.glob("*.py")):
        tree = ast.parse(path.read_text(encoding="utf-8"))
        docstrings = {
            id(node.body[0].value)
            for node in ast.walk(tree)
            if isinstance(node, (ast.Module, ast.FunctionDef, ast.ClassDef))
            and node.body
            and isinstance(node.body[0], ast.Expr)
            and isinstance(node.body[0].value, ast.Constant)
        }

        def visit(node, owner):
            if isinstance(node, (ast.FunctionDef, ast.AsyncFunctionDef)):
                owner = node.name
            if (
                isinstance(node, ast.Constant)
                and isinstance(node.value, str)
                and needle in node.value
                and id(node) not in docstrings
            ):
                found.setdefault(path.name, set()).add(owner or "<module>")
            for child in ast.iter_child_nodes(node):
                visit(child, owner)

        visit(tree, None)
    for name, owners in found.items():
        assert owners <= allowed.get(name, set()), (name, owners)
    assert found["harness.py"] == allowed["harness.py"]
    source = inspect.getsource(harness.Suite)
    # the relay shell exports the prefix, `_claude` and `net_command` start from it
    assert "export {self.prefix()}" in inspect.getsource(harness.Suite.setup)
    assert "self.prefix()" in inspect.getsource(harness.Suite.net_command)
    assert "self.prefix()" in inspect.getsource(harness.Suite._claude)
    assert (
        source.count("self._shell(") >= 2
    )  # relay_pass and precheck use the exported shell


def test_a_stub_relay_under_the_prefix_never_touches_the_owners_ledger(
    tmp_path, monkeypatch
):
    owner = tmp_path / "owner" / "asks.json"
    owner.parent.mkdir()
    owner.write_bytes(b'{"version": 1, "asks": {"keep": "me"}}')
    before = owner.read_bytes()
    monkeypatch.setenv(
        LEDGER_ENV, str(owner)
    )  # the owner's ledger is what the shell inherits
    work = tmp_path / "work"
    work.mkdir()
    suite = harness.Suite(repo=Path("/repo"), work=work, evidence=tmp_path / "ev")
    stub = f"{suite.prefix()} sh -c 'printf stubbed > \"${LEDGER_ENV}\"'"
    subprocess.run(["sh", "-c", stub], check=True)
    assert owner.read_bytes() == before
    assert (work / "asks.json").read_bytes() == b"stubbed"


def test_net_command_holds_exactly_one_ledger_assignment(tmp_path):
    suite = harness.Suite(repo=Path("/repo"), work=tmp_path, evidence=tmp_path / "ev")
    suite.run_id = "run_0123456789ab"
    for verb in ("check", "send"):
        assert suite.net_command(verb).count(f"{LEDGER_ENV}=") == 1
    assert f"{LEDGER_ENV}={tmp_path / 'asks.json'}" in suite.net_command("check")


# --- the terminal title names the paid suite and its Run (issue 1142, Task 4) --------------------


def test_paid_test_title_has_a_run_form_and_a_pending_form():
    assert harness.paid_test_title("run_0123456789ab", "c4-worker") == (
        "paid-test:run_0123456789ab:c4-worker"
    )
    for no_run in (None, ""):
        assert harness.paid_test_title(no_run, "coordinator") == (
            "paid-test:pending:coordinator"
        )


def test_suite_terminal_passes_the_built_title_and_the_coordinator_is_pending(tmp_path):
    calls = []

    def runner(args):
        calls.append(args)
        return 0, json.dumps({"ok": True, "result": {"handle": "term_1"}})

    suite = harness.Suite(
        repo=Path("/r"), work=tmp_path, evidence=tmp_path / "ev", orca=Orca(runner)
    )
    assert (
        suite._terminal("coordinator") == "term_1"
    )  # no Run yet: setup's first terminal
    suite.run_id = "run_0123456789ab"
    suite._terminal("c4-worker")
    titles = [
        a[a.index("--title") + 1] for a in calls if a[:2] == ["terminal", "create"]
    ]
    assert titles == [
        "paid-test:pending:coordinator",
        "paid-test:run_0123456789ab:c4-worker",
    ]
    setup = inspect.getsource(harness.Suite.setup)
    # the coordinator terminal is created before `run-create`, the relay terminal after it
    assert setup.index('_terminal("coordinator")') < setup.index("run-create")
    assert setup.index("run-create") < setup.index('_terminal("relay")')


# --- wait_relay, print_relay and relay_pass_summary (issue 1142, Task 6) -------------------------


def suite_with_transcript(tmp_path, path=None, **fields):
    suite = harness.Suite(
        repo=Path("/r"), work=tmp_path, evidence=tmp_path / "ev", **fields
    )
    if path is not None:
        suite.coordinator = harness.Session("coordinator", "sonnet", "sid", "h", path)
    return suite


# The last lines of the coordinator screen captured at the first paid rerun (the AskUserQuestion
# menu of case C1), and a coordinator that is simply running its Bash check.
MENU_SCREEN = """\
 ☐ Report format
│ A worker session asks: should the report use format A (short) or
│ format B (long)?
❯ 1. Format A (short)
     Short report
  2. Format B (long)
     Long report
  3. Type something.
──────────────────────────────────────────────────────────────────
  4. Chat about this
Enter to select · ↑/↓ to navigate · Esc to cancel
"""
RUNNING_SCREEN = """\
● Bash(orca-ide orchestration check --wait --timeout-ms 500000
      --json)
  ⎿  (timeout 10m)
"""


def test_coordinator_on_menu_reads_the_menu_footer_and_never_raises(
    tmp_path, monkeypatch
):
    suite = suite_with_transcript(tmp_path, tmp_path / "t.jsonl")
    monkeypatch.setattr(harness.Suite, "screen", lambda self, handle: MENU_SCREEN)
    assert suite.coordinator_on_menu() is True
    monkeypatch.setattr(harness.Suite, "screen", lambda self, handle: RUNNING_SCREEN)
    assert suite.coordinator_on_menu() is False
    assert (
        suite_with_transcript(tmp_path).coordinator_on_menu() is False
    )  # no coordinator

    def unreadable(self, handle):
        raise HarnessError("terminal read failed")

    monkeypatch.setattr(harness.Suite, "screen", unreadable)
    assert suite.coordinator_on_menu() is False

    def os_error(self, handle):
        raise OSError("gone")

    monkeypatch.setattr(harness.Suite, "screen", os_error)
    assert suite.coordinator_on_menu() is False


def no_sleep_allowed(monkeypatch):
    def fail(seconds):
        raise AssertionError(f"slept {seconds} s")

    monkeypatch.setattr(harness.time, "sleep", fail)


def test_wait_relay_names_the_question_menu_at_once_unless_a_message_was_found(
    tmp_path, monkeypatch
):
    no_sleep_allowed(monkeypatch)
    monkeypatch.setattr(harness.Suite, "screen", lambda self, handle: MENU_SCREEN)
    empty = write_transcript(tmp_path / "empty.jsonl", [])
    with pytest.raises(HarnessError, match="question menu"):
        suite_with_transcript(tmp_path, empty).wait_relay(ASK)
    # a message that was found always wins, even on a menu screen
    path = check_file(tmp_path, (60, "t1", check_text([relay_message(msg_id="m1")])))
    got = suite_with_transcript(tmp_path, path).wait_relay(ASK)
    assert got is not None and got.message_id == "m1"


def test_a_question_menu_stops_the_suite_through_case(tmp_path, monkeypatch):
    from tests.paid import test_terminal_asks_real as real

    no_sleep_allowed(monkeypatch)
    monkeypatch.setattr(harness.Suite, "screen", lambda self, handle: MENU_SCREEN)
    empty = write_transcript(tmp_path / "empty.jsonl", [])
    suite = suite_with_transcript(tmp_path, empty)
    (tmp_path / "ev").mkdir()
    suite.halted, suite.notes = "", {}
    monkeypatch.setattr(suite, "check_budget", lambda case=None: None)
    with pytest.raises(HarnessError, match="question menu"):
        with real.case(suite, "C1"):
            suite.wait_relay(ASK)
    assert "question menu" in suite.halted
    assert (tmp_path / "ev" / "C1.json").is_file()
    with pytest.raises(pytest.skip.Exception, match="OPEN BLOCKER"):
        with real.case(suite, "C2"):
            raise AssertionError("a halted suite must skip the next case")


# --- the coordinator's tool calls in the case evidence (issue 1142 follow-up, Task 4) -----------


def ask_user_question_use(seconds: int, tool_id: str) -> dict:
    block = {"type": "tool_use", "id": tool_id, "name": "AskUserQuestion", "input": {}}
    return {
        "type": "assistant",
        "uuid": f"a-{tool_id}",
        "timestamp": at(seconds),
        "message": {"content": [block]},
    }


def test_tool_names_lists_the_tool_calls_in_file_order_and_never_raises(tmp_path):
    path = write_transcript(
        tmp_path / "c.jsonl",
        [bash_use(1, "t1", "ls"), ask_user_question_use(2, "t2")],
    )
    assert timing.tool_names(path) == ["Bash", "AskUserQuestion"]
    assert timing.tool_names(tmp_path / "missing.jsonl") == []
    not_json = tmp_path / "bad.jsonl"
    not_json.write_text("this is not json\n{oops", encoding="utf-8")
    assert timing.tool_names(not_json) == []


def case_suite(tmp_path, monkeypatch, coordinator_transcript=None, coordinator=True):
    """A real Suite for the real `case` context: the budget check is off, the evidence dir exists."""
    suite = suite_with_transcript(tmp_path, coordinator_transcript)
    if (
        coordinator and coordinator_transcript is None
    ):  # a coordinator whose path is unresolved
        suite.coordinator = harness.Session("coordinator", "sonnet", "sid", "h")
    (tmp_path / "ev").mkdir(exist_ok=True)
    suite.halted, suite.notes = "", {}
    monkeypatch.setattr(suite, "check_budget", lambda case=None: None)
    return suite


def saved_case(tmp_path, name: str) -> dict:
    return json.loads((tmp_path / "ev" / f"{name}.json").read_text(encoding="utf-8"))


def test_case_saves_the_coordinators_tools_when_the_question_menu_stops_the_suite(
    tmp_path, monkeypatch
):
    from tests.paid import test_terminal_asks_real as real

    no_sleep_allowed(monkeypatch)
    monkeypatch.setattr(harness.Suite, "screen", lambda self, handle: MENU_SCREEN)
    path = write_transcript(
        tmp_path / "c.jsonl",
        [bash_use(1, "t1", "ls"), ask_user_question_use(2, "t2")],
    )
    suite = case_suite(tmp_path, monkeypatch, path)
    with pytest.raises(HarnessError, match="question menu"):
        with real.case(suite, "C1"):
            suite.wait_relay(ASK)
    assert "question menu" in suite.halted
    assert saved_case(tmp_path, "C1")["coordinator_tools"] == [
        "Bash",
        "AskUserQuestion",
    ]
    # no coordinator: the case is saved without the key and without a new error
    bare = case_suite(tmp_path, monkeypatch, coordinator=False)
    with real.case(bare, "C2"):
        pass
    assert "coordinator_tools" not in saved_case(tmp_path, "C2")


@pytest.mark.parametrize("error", ["assertion", "budget"])
def test_case_keeps_its_own_error_and_saves_when_the_coordinator_path_is_unresolved(
    tmp_path, monkeypatch, error
):
    from tests.paid import test_terminal_asks_real as real

    def waited(*args, **kwargs):
        raise AssertionError("the finally must not wait for the transcript")

    no_sleep_allowed(monkeypatch)
    monkeypatch.setattr(harness.Suite, "transcript", waited)
    suite = case_suite(tmp_path, monkeypatch)  # a coordinator whose transcript is None
    assert suite.coordinator is not None and suite.coordinator.transcript is None
    raised = (
        AssertionError("the case's own failure")
        if error == "assertion"
        else real.BudgetStop("cap")
    )
    with pytest.raises(type(raised), match=str(raised)):
        with real.case(suite, "C3"):
            raise raised
    assert "coordinator_tools" not in saved_case(tmp_path, "C3")


def test_wait_relay_returns_the_earliest_relay_message_or_none(tmp_path, monkeypatch):
    monkeypatch.setattr(harness, "DELIVERY_LIMIT_S", 0)  # one probe, no 720 s wait
    monkeypatch.setattr(harness, "GRACE_S", 0)
    monkeypatch.setattr(harness.time, "sleep", lambda s: None)
    # the coordinator screen is a normal one: the probe also reads it when no message is found
    monkeypatch.setattr(harness.Suite, "screen", lambda self, handle: RUNNING_SCREEN)
    path = check_file(
        tmp_path,
        (200, "t2", check_text([relay_message(msg_id="m2")], delivery="delivery_2")),
        (60, "t1", check_text([relay_message(msg_id="m1")])),
    )
    got = suite_with_transcript(tmp_path, path).wait_relay(ASK)
    assert got is not None and got.message_id == "m1" and got.time == when(60)
    other = suite_with_transcript(tmp_path, path).wait_relay("ask1:other#0")
    assert other is None
    empty = write_transcript(tmp_path / "empty.jsonl", [])
    assert suite_with_transcript(tmp_path, empty).wait_relay(ASK) is None


def test_print_relay_emits_the_body_once_and_appends_one_line_per_call(tmp_path):
    suite = suite_with_transcript(tmp_path)
    shown, notes = [], {}
    first = stub_message(ASK, 60)
    suite.print_relay(first, emit=shown.append, notes=notes)
    assert shown == [first.body] and notes["relay_message"] == first.body
    log = tmp_path / "ev" / "relay-messages.txt"
    assert len(log.read_text().splitlines()) == 1
    other_ask = "ask1:sid:rec:u2#0"
    second = stub_message(other_ask, 120)
    suite.print_relay(second, emit=shown.append, notes=notes)
    rows = [json.loads(line) for line in log.read_text().splitlines()]
    assert [r["ask_id"] for r in rows] == [ASK, other_ask]
    assert [r["body"] for r in rows] == [first.body, second.body]
    assert rows[1]["time"] == when(120).isoformat()
    assert notes["relay_message"] == second.body  # the case notes keep the last one
    assert len(shown) == 2


SUMMARY = {"scan": "complete", "relayed": ["ask1:a#0"], "failed": [], "skipped": []}


def test_parse_relay_summary_joins_wrapped_lines_and_takes_the_last_summary():
    text = json.dumps(SUMMARY)
    wrapped = "\n".join(text[i : i + 17] for i in range(0, len(text), 17))
    assert harness.parse_relay_summary(f"$ run\n{wrapped}\n$ ") == SUMMARY
    older = {"scan": "coverage-unknown", "relayed": [], "failed": [], "skipped": []}
    both = f"{json.dumps(older)}\n$ again\n{wrapped}\n$"
    assert harness.parse_relay_summary(both) == SUMMARY
    assert (
        harness.parse_relay_summary(f"{wrapped}\n$ again\n{json.dumps(older)}") == older
    )


def test_parse_relay_summary_keeps_the_unknown_rows_key():
    """Issue 1142: the extra key of a coverage-unknown summary parses with the four others."""
    summary = {
        "scan": "coverage-unknown",
        "relayed": [],
        "failed": [],
        "skipped": [],
        "unknown_rows": 3,
    }
    text = json.dumps(summary)
    wrapped = "\n".join(text[i : i + 17] for i in range(0, len(text), 17))
    parsed = harness.parse_relay_summary(f"$ run\n{wrapped}\n$ ")
    assert parsed == summary
    assert {"scan", "relayed", "failed", "skipped"} <= set(parsed)


def test_parse_relay_summary_is_none_for_text_that_holds_no_summary():
    assert harness.parse_relay_summary("") is None
    assert harness.parse_relay_summary("$ ls\nfile.txt\n") is None
    assert harness.parse_relay_summary('{"scan": "complete", "relayed": [') is None
    assert harness.parse_relay_summary('{"scan": "complete"}') is None  # keys missing


def relay_shell(monkeypatch, suite, passes):
    """A relay shell that keeps its screen: each typed command prints the next scripted
    ``(output, exit code)`` and the end mark line, and every screen read notes whether the
    terminal lock was held."""
    state = {"screen": "", "n": 0, "locked": []}

    def call(*args):
        text = args[-1]
        mark = re.search(r"__END_\w+__", text).group(0)
        out, code = passes[state["n"]]
        state["n"] += 1
        state["screen"] += f"$ {text}\n{out}\n{mark} {code}\n"
        return {}

    def screen(self, handle):
        state["locked"].append(self._terminal_lock.locked())
        return state["screen"]

    monkeypatch.setattr(suite.orca, "call", call, raising=False)
    monkeypatch.setattr(harness.Suite, "screen", screen)
    suite.relay_handle = "term_relay"
    return state


def test_relay_pass_summary_is_the_summary_of_that_pass_alone(tmp_path, monkeypatch):
    suite = suite_with_transcript(tmp_path)
    other = {**SUMMARY, "relayed": ["ask1:x#0"]}
    relay_shell(
        monkeypatch,
        suite,
        [
            (json.dumps(SUMMARY), 0),
            (
                "Traceback: boom",
                1,
            ),  # printed no summary: the first pass's is not borrowed
            (json.dumps(other), 0),
        ],
    )
    assert suite.relay_pass_summary() == (0, SUMMARY)
    assert suite.relay_pass_summary() == (1, None)
    assert suite.relay_pass_summary() == (0, other)


def test_relay_pass_summary_is_cut_under_the_terminal_lock(tmp_path, monkeypatch):
    suite = suite_with_transcript(tmp_path)
    state = relay_shell(monkeypatch, suite, [(json.dumps(SUMMARY), 0)])
    assert suite.relay_pass_summary() == (0, SUMMARY)
    # the stand-in ticker types into this shell: no screen read of the pass is outside the lock
    assert state["locked"] and all(state["locked"])
    assert not suite._terminal_lock.locked()


def test_run_in_still_returns_the_code_and_the_whole_screen(tmp_path, monkeypatch):
    suite = suite_with_transcript(tmp_path)
    state = relay_shell(monkeypatch, suite, [("one", 0), ("two", 3)])
    assert suite._run_in("term_relay", "a")[0] == 0
    code, screen = suite._run_in("term_relay", "b")
    assert (
        code == 3 and "one" in screen and "two" in screen
    )  # earlier passes stay on screen
    assert screen == state["screen"]


# --- the rerun evidence helpers (issue 1142, Task 7) -------------------------------------------

DISPATCH = "ctx_0123456789ab"
RUN = "run_0123456789ab"


def stub_orca(replies, calls):
    """An `Orca` whose runner records its args and answers by verb: `(exit, text)` or a dict."""

    def runner(args):
        calls.append(args)
        reply = replies.get(args[1], (0, json.dumps({"ok": True, "result": {}})))
        return reply if isinstance(reply, tuple) else (0, json.dumps(reply))

    return Orca(runner)


def evidence_suite(tmp_path, orca=None):
    fields = {"orca": orca} if orca is not None else {}
    suite = harness.Suite(
        repo=tmp_path / "repo", work=tmp_path, evidence=tmp_path / "ev", **fields
    )
    suite.run_id = RUN
    suite.halted = ""  # as the module fixture sets it
    return suite


def test_the_title_capture_saves_the_list_and_one_show_file_per_dispatch(tmp_path):
    calls = []
    workers = [{"dispatchId": DISPATCH}, {"dispatchId": "../x"}, {"name": "no id"}]
    orca = stub_orca(
        {
            "worker-list": {"ok": True, "result": {"workers": workers}},
            "worker-show": {"ok": True, "result": {"terminal": {"title": "t"}}},
        },
        calls,
    )
    suite = evidence_suite(tmp_path, orca)
    suite.capture_titles("at-ask")
    suite.capture_titles("at-end")
    folder = tmp_path / "ev" / "titles"
    assert (
        json.loads((folder / "at-ask-worker-list.json").read_text())["workers"]
        == workers
    )
    shown = json.loads((folder / f"at-end-worker-show-{DISPATCH}.json").read_text())
    assert shown == {"terminal": {"title": "t"}}
    assert sorted(p.name for p in folder.iterdir()) == [
        "at-ask-worker-list.json",
        f"at-ask-worker-show-{DISPATCH}.json",
        "at-end-worker-list.json",
        f"at-end-worker-show-{DISPATCH}.json",
    ]  # an id that is not a Dispatch id never becomes a file name
    assert suite.halted == ""


def test_the_title_capture_uses_only_read_only_verbs_on_the_sweep_allow_list(tmp_path):
    from superclaude.cli.sweep import probes

    calls = []
    orca = stub_orca(
        {
            "worker-list": {
                "ok": True,
                "result": {"workers": [{"dispatchId": DISPATCH}]},
            }
        },
        calls,
    )
    evidence_suite(tmp_path, orca).capture_titles("at-ask")
    assert calls == [
        ["orchestration", "worker-list", "--run", RUN, "--json"],
        ["orchestration", "worker-show", "--dispatch", DISPATCH, "--json"],
    ]
    allowed = set(probes.ALLOWED_ORCA)
    assert ("orchestration", "worker-list", "--run", "<run>", "--json") in allowed
    # The sweep now asks for the full reply (issue 1599): its one show template ends in --full.
    # The harness keeps its plain show for the evidence files, so only the read-only verb is pinned.
    assert (
        "orchestration",
        "worker-show",
        "--dispatch",
        "<dispatch>",
        "--json",
        "--full",
    ) in allowed


def test_a_failed_title_capture_is_written_down_and_never_halts_the_suite(tmp_path):
    failing = stub_orca(
        {"worker-list": (1, json.dumps({"ok": False, "error": "boom"}))}, []
    )
    suite = evidence_suite(tmp_path, failing)
    suite.capture_titles("at-ask")  # no raise
    saved = json.loads(
        (tmp_path / "ev" / "titles" / "at-ask-worker-list.json").read_text()
    )
    assert "boom" in saved["failed"] and suite.halted == ""
    # a failing worker-show is written into its own file; the list is kept
    half = stub_orca(
        {
            "worker-list": {
                "ok": True,
                "result": {"workers": [{"dispatchId": DISPATCH}]},
            },
            "worker-show": (1, json.dumps({"ok": False, "error": "gone"})),
        },
        [],
    )
    other = evidence_suite(tmp_path / "two", half)
    other.capture_titles("at-end")
    show = tmp_path / "two" / "ev" / "titles" / f"at-end-worker-show-{DISPATCH}.json"
    assert "gone" in json.loads(show.read_text())["failed"] and other.halted == ""


def test_the_sweep_captures_run_both_commands_under_dev_sweeps(tmp_path):
    seen = []

    def runner(args):
        seen.append(args)
        return 0, '{"report": "x"}', ""

    suite = evidence_suite(tmp_path)
    default = suite.capture_sweep("default", runner)
    named = suite.capture_sweep("run", runner)
    repo = str(tmp_path / "repo")
    base = [
        "uv",
        "run",
        "--project",
        repo,
        "superclaude",
        "sweep",
        "run",
        "--json-version",
        "1",
        "--root",
        repo,
    ]
    assert seen[0] == [*base, "--output", f"{repo}/.dev/sweeps/paid-run-default"]
    assert seen[1] == [
        *base, "--output", f"{repo}/.dev/sweeps/paid-run-run", "--run", RUN,
    ]  # fmt: skip
    for record in (default, named):
        assert record["output_folder"].startswith(f"{repo}/.dev/sweeps/")
        assert record["exit_code"] == 0 and record["stdout"] == '{"report": "x"}'
    saved = json.loads((tmp_path / "ev" / "sweeps" / "run" / "result.json").read_text())
    assert saved["command"] == seen[1]
    with pytest.raises(ValueError):
        suite.capture_sweep("other", runner)


def test_a_failed_sweep_capture_records_the_exit_code_and_stderr_and_never_raises(
    tmp_path,
):
    suite = evidence_suite(tmp_path)
    got = suite.capture_sweep("default", lambda args: (2, "", "no such Run"))
    assert got["exit_code"] == 2 and got["stderr"] == "no such Run"
    saved = json.loads(
        (tmp_path / "ev" / "sweeps" / "default" / "result.json").read_text()
    )
    assert saved["exit_code"] == 2 and saved["stderr"] == "no such Run"
    # the real runner turns a missing program into a recorded failure too
    code, out, err = harness.run_command(["/nonexistent/program"])
    assert code == -1 and out == "" and "FileNotFoundError" in err


def test_each_first_time_gate_note_is_written_by_the_case_that_owns_it():
    import ast

    from tests.paid import test_terminal_asks_real as real

    notes: dict = {}
    harness.gate_note(notes, "c1_nudge", "left pending")
    assert notes == {"first_time_gates": {"c1_nudge": "left pending"}}
    with pytest.raises(ValueError):
        harness.gate_note(notes, "c9_other", "x")
    owner = {
        "c1_nudge": "test_c1_marker_ask_without_dispatch",
        "c1_answer": "test_c1_marker_ask_without_dispatch",
        "c2_pending": "test_c2_selection_ask",
        "c4_one_row": "test_c4_dispatch_worker_ask",
        "c5_find_runs": "test_c5_real_automation_with_coordinator_busy",
        "c6_settlement": "test_c6_two_asks_crash_and_concurrency",
    }
    assert set(harness.GATES) == set(owner)
    tree = ast.parse(Path(real.__file__).read_text(encoding="utf-8"))
    written: list[tuple[str, str]] = []
    for func in ast.walk(tree):
        if not isinstance(func, ast.FunctionDef):
            continue
        for call in ast.walk(func):
            if (
                isinstance(call, ast.Call)
                and getattr(call.func, "id", None) == "gate_note"
                and isinstance(call.args[1], ast.Constant)
            ):
                written.append((call.args[1].value, func.name))
    assert sorted(written) == sorted(owner.items())  # each gate once, in its own case


def test_case_c4_takes_the_rerun_captures_at_the_ask_and_at_the_end():
    from tests.paid import test_terminal_asks_real as real

    source = inspect.getsource(real.test_c4_dispatch_worker_ask)
    for call in (
        'suite.capture_titles("at-ask")',
        'suite.capture_sweep("default")',
        'suite.capture_sweep("run")',
        'suite.capture_titles("at-end")',
    ):
        assert source.count(call) == 1, call
    assert source.index('"at-ask"') < source.index("delivered_within_limit")
    assert source.index("delivered_within_limit") < source.index('"at-end"')


# --- the two-witness pass rule (issue 1142, Task 8) ----------------------------------------------

GOOD_ROW = {
    "delivery": "delivered",
    "receipt": "rcpt_1",
    "delivered_at": "2026-12-02T10:00:10Z",
    "resolution": "pending",
}


class PassSuite:
    """The parts of a Suite the pass rule uses: a real transcript file and a real ledger file."""

    def __init__(
        self, tmp_path, records, rows=None, stand_in=True, on_pass=None, exit_code=0
    ):
        self.work = tmp_path / "work"
        self.work.mkdir(exist_ok=True)
        self.path = write_transcript(tmp_path / "coord.jsonl", records)
        asks = {ask: dict(row, ask_id=ask) for ask, row in (rows or {}).items()}
        (self.work / "asks.json").write_text(json.dumps({"version": 1, "asks": asks}))
        self.stand_in = stand_in
        self.on_pass, self.exit_code = on_pass, exit_code
        self.shown, self.passes = [], 0

    def wait_relay(
        self, ask_id
    ):  # the real wait would take 720 s: one look at the transcript
        return timing.first_relay(timing.check_scan(self.path), ask_id)

    def coordinator_transcript(self):
        return self.path

    def print_relay(self, message, emit=print, notes=None):
        self.shown.append(message.body)
        if notes is not None:
            notes["relay_message"] = message.body

    def relay_pass(self):
        self.passes += 1
        if self.on_pass:
            self.on_pass(self)
        return self.exit_code, ""

    def set_row(self, ask_id, **fields):
        path = self.work / "asks.json"
        data = json.loads(path.read_text())
        data["asks"][ask_id].update(fields)
        path.write_text(json.dumps(data))


def relay_records(*messages, delivery="delivery_1"):
    """`(seconds, relay_message dicts)` pairs as one check call each."""
    records = []
    for index, (seconds, body_messages) in enumerate(messages):
        text = check_text(body_messages, delivery=f"{delivery}_{index}")
        records += check_records(seconds, f"t{index}", text)
    return records


def sub(tmp_path, name):
    folder = tmp_path / name
    folder.mkdir()
    return folder


def one_message(seconds=60, msg_id="msg_1"):
    return relay_records((seconds, [relay_message(msg_id=msg_id)]))


def run_rule(tmp_path, records, rows, ask_time=None, **fields):
    from tests.paid import test_terminal_asks_real as real

    suite = PassSuite(tmp_path, records, rows, **fields)
    notes: dict = {}
    real.delivered_within_limit(suite, ask_time or when(0), ASK, notes)
    return suite, notes


def fails(tmp_path, records, rows, match, ask_time=None, **fields):
    from tests.paid import test_terminal_asks_real as real

    suite = PassSuite(tmp_path, records, rows, **fields)
    notes: dict = {}
    with pytest.raises(AssertionError, match=match) as failed:
        real.delivered_within_limit(suite, ask_time or when(0), ASK, notes)
    assert suite.shown == [], "a failed row must show no relay body"
    return str(failed.value), notes


def test_a_message_at_the_limit_with_its_ledger_row_passes_and_is_shown_once(tmp_path):
    suite, notes = run_rule(tmp_path, one_message(600), {ASK: GOOD_ROW})
    assert len(suite.shown) == 1 and suite.shown[0].startswith(f"[ASK-RELAY] {ASK}")
    assert notes["delivery_seconds"] == 600 and notes["limit_seconds"] == 600
    assert notes["mailbox_seconds"] == 600 and notes["relay_message_ids"] == ["msg_1"]
    assert notes["unparsed_check_results"] == 0 and notes["rejected_check_results"] == 0
    assert notes["unacked_delivery"] == ["delivery_1_0"]
    assert notes["unacked_delivery_label"] == "not observed in capture"
    assert notes["relay_first_appearance_replayed"] is False
    assert notes["relay_message"] == suite.shown[0] and notes["later_pass"] == "checked"


def test_a_message_over_the_limit_or_before_the_ask_fails(tmp_path):
    over = timedelta(milliseconds=500)  # 600.5 s
    fails(
        tmp_path, one_message(600), {ASK: GOOD_ROW}, "arrived 600.5 s", when(0) - over
    )
    fails(tmp_path, one_message(60), {ASK: GOOD_ROW}, "arrived -60.0 s", when(120))


def test_a_message_with_no_time_and_an_unreadable_transcript_fail(tmp_path):
    from tests.paid import test_terminal_asks_real as real

    suite = PassSuite(tmp_path, one_message(60), {ASK: GOOD_ROW})
    suite.wait_relay = lambda ask_id: dataclasses.replace(
        timing.first_relay(timing.check_scan(suite.path), ask_id), time=None
    )
    with pytest.raises(AssertionError, match="arrived None s"):
        real.delivered_within_limit(suite, when(0), ASK, {})
    assert suite.shown == []
    gone = PassSuite(sub(tmp_path, "gone"), [], {ASK: GOOD_ROW})
    gone.path = tmp_path / "does-not-exist.jsonl"
    notes: dict = {}
    with pytest.raises(AssertionError, match="no relay message") as failed:
        real.delivered_within_limit(gone, when(0), ASK, notes)
    text = str(failed.value)
    assert "mailbox seconds none" in text and "'delivered'" in text
    assert "1 unparsed check results" in text and notes["mailbox_seconds"] is None
    assert gone.shown == []


def test_a_valid_message_passes_with_no_assistant_text_and_an_echo_alone_fails(
    tmp_path,
):
    suite, _ = run_rule(tmp_path, one_message(60), {ASK: GOOD_ROW})
    assert len(suite.shown) == 1  # the transcript holds no assistant text at all
    echo = [assistant(at(60), f"[ASK-RELAY] {ASK}\nA or B?", "u1")]
    _, notes = fails(sub(tmp_path, "echo"), echo, {ASK: GOOD_ROW}, "no relay message")
    assert notes["mailbox_seconds"] is None


def test_one_witness_is_never_enough_and_the_text_names_the_ledger_delivery(tmp_path):
    only_row = dict(GOOD_ROW, delivery="uncertain")
    text, _ = fails(
        tmp_path, [], {ASK: only_row}, "no relay message"
    )  # ledger, no message
    assert "'uncertain'" in text
    bad_rows = {
        "no row": ({}, "{}"),
        "not delivered": ({ASK: dict(GOOD_ROW, delivery="open")}, "'delivery': 'open'"),
        "empty receipt": ({ASK: dict(GOOD_ROW, receipt="")}, "'receipt': ''"),
        "duplicate possible": (
            {ASK: dict(GOOD_ROW, duplicate_possible=True)},
            "'duplicate_possible': True",
        ),
    }
    for name, (rows, shown_text) in bad_rows.items():
        folder = sub(tmp_path, name.replace(" ", "-"))
        text, _ = fails(folder, one_message(60), rows, "does not show a clean delivery")
        assert shown_text in text, name


def test_two_distinct_ids_fail_and_a_replay_of_one_id_counts_once(tmp_path):
    two = relay_records(
        (60, [relay_message(msg_id="m1")]), (120, [relay_message(msg_id="m2")])
    )
    text, notes = fails(tmp_path, two, {ASK: GOOD_ROW}, "relayed more than once")
    assert notes["relay_message_ids"] == ["m1", "m2"]
    replay = relay_records(
        (60, [relay_message(msg_id="m1")]), (180, [relay_message(msg_id="m1")])
    )
    suite, notes = run_rule(sub(tmp_path, "replay"), replay, {ASK: GOOD_ROW})
    assert len(suite.shown) == 1 and notes["relay_message_ids"] == ["m1"]
    assert notes["delivery_seconds"] == 60  # the earliest delivery is the one measured


def test_a_relay_message_without_an_id_is_unverified_alone_or_beside_a_valid_one(
    tmp_path,
):
    lone = relay_records((60, [relay_message(msg_id=None)]))
    fails(
        tmp_path,
        lone,
        {ASK: GOOD_ROW},
        "unverified evidence: a relay message has no id",
    )
    mixed = relay_records(
        (60, [relay_message(msg_id="m1")]), (120, [relay_message(msg_id=None)])
    )
    fails(
        sub(tmp_path, "mixed"),
        mixed,
        {ASK: GOOD_ROW},
        "unverified evidence: a relay message has no id",
    )


def test_the_later_pass_leaves_the_row_alone_in_the_stand_in_case(tmp_path):
    suite, notes = run_rule(tmp_path, one_message(60), {ASK: GOOD_ROW})
    assert suite.passes == 1 and notes["later_pass"] == "checked"
    row = json.loads((suite.work / "asks.json").read_text())["asks"][ASK]
    assert (row["receipt"], row["delivered_at"]) == (
        GOOD_ROW["receipt"],
        GOOD_ROW["delivered_at"],
    )
    assert not row.get("duplicate_possible")
    skipped, notes = run_rule(
        sub(tmp_path, "c5"), one_message(60), {ASK: GOOD_ROW}, stand_in=False
    )
    assert skipped.passes == 0 and notes["later_pass"] == "not exercised in C5"
    assert len(skipped.shown) == 1


@pytest.mark.parametrize(
    "change, exit_code, match",
    [
        ({"receipt": "rcpt_2"}, 0, "changed the receipt"),
        (
            {"delivered_at": "2026-12-02T10:09:00Z"},
            0,
            "changed the receipt or the delivery",
        ),
        ({"duplicate_possible": True}, 0, "sent a duplicate"),
        ({}, 1, "exited 1"),
    ],
    ids=["receipt", "delivered_at", "duplicate", "exit-code"],
)
def test_a_later_pass_that_changes_the_row_or_fails_fails_the_case(
    tmp_path, change, exit_code, match
):
    from tests.paid import test_terminal_asks_real as real

    suite = PassSuite(
        tmp_path,
        one_message(60),
        {ASK: GOOD_ROW},
        on_pass=lambda s: s.set_row(ASK, **change),
        exit_code=exit_code,
    )
    with pytest.raises(AssertionError, match=match):
        real.delivered_within_limit(suite, when(0), ASK, {})


def test_two_asks_in_one_case_each_keep_their_own_message_time_and_row(tmp_path):
    from tests.paid import test_terminal_asks_real as real

    second = "ask1:sid:rec:u2#0"
    records = relay_records(
        (60, [relay_message(ASK, msg_id="m1")]),
        (200, [relay_message(second, msg_id="m2")]),
    )
    suite = PassSuite(tmp_path, records, {ASK: GOOD_ROW, second: GOOD_ROW})
    notes: dict = {}
    real.delivered_within_limit(suite, when(0), ASK, notes.setdefault(ASK, {}))
    real.delivered_within_limit(suite, when(100), second, notes.setdefault(second, {}))
    assert (
        notes[ASK]["delivery_seconds"] == 60
        and notes[second]["delivery_seconds"] == 100
    )
    assert notes[ASK]["relay_message_ids"] == ["m1"]
    assert notes[second]["relay_message_ids"] == ["m2"]
    assert notes[ASK]["relay_message"].startswith(f"[ASK-RELAY] {ASK}")
    assert notes[second]["relay_message"].startswith(f"[ASK-RELAY] {second}")
    assert len(suite.shown) == 2 and suite.shown[0] != suite.shown[1]


def test_the_module_docstring_states_what_a_pass_proves_and_the_tail_is_gone():
    from tests.paid import test_terminal_asks_real as real

    assert "coordinator's mailbox" in real.__doc__
    assert "not that a person saw it" in real.__doc__
    source = inspect.getsource(real)
    assert "coordinator_tail" not in source and "TAIL_" + "LINES" not in source
    assert "assistant_text_tail" not in source


# --- C0 uses the suite ledger and proves its own send (issue 1142, Task 9) -----------------------


# built in code so the scan of every literal relay command (Task 3) does not match this file
SEND_WORDS = "asks " + "relay"


def sender_transcript(tmp_path, summary, command=None, as_blocks=False):
    """The C0 sender's transcript: one Bash call and its tool result (the summary text)."""
    command = (
        command
        or f"uv run --project /r superclaude {SEND_WORDS} --send --run run_0123456789ab"
    )
    text = "$ run\n" + json.dumps(summary) if summary is not None else "nothing"
    content = [{"type": "text", "text": text}] if as_blocks else text
    return write_transcript(
        tmp_path / "sender.jsonl",
        [bash_use(5, "b1", command), tool_result(9, "b1", content)],
    )


def c0_summary(**over):
    base = {"scan": "complete", "relayed": [ASK], "failed": [], "skipped": []}
    return {**base, **over}


def test_c0_passes_only_when_the_senders_own_summary_relayed_the_ask(tmp_path):
    from tests.paid import test_terminal_asks_real as real

    ok = real.sender_summary(sender_transcript(tmp_path, c0_summary()))
    real.c0_sent(ok, ASK)  # no raise
    blocks = real.sender_summary(
        sender_transcript(tmp_path, c0_summary(), as_blocks=True)
    )
    assert blocks == ok
    cases = {
        "empty": (c0_summary(relayed=[]), "relayed \\[\\]"),
        "failed": (
            c0_summary(
                scan="failed", relayed=[], failed=[{"ask_id": ASK, "reason": "x"}]
            ),
            "scan 'failed'",
        ),
        "ticker-only": (
            c0_summary(relayed=[], skipped=[ASK]),
            f"skipped \\['{ASK}'\\]",
        ),
        "other ask": (c0_summary(relayed=["ask1:other#0"]), "did not relay"),
    }
    for name, (summary, match) in cases.items():
        folder = tmp_path / name.replace(" ", "-")
        folder.mkdir()
        found = real.sender_summary(sender_transcript(folder, summary))
        with pytest.raises(AssertionError, match=match):
            real.c0_sent(found, ASK)


def test_c0_reads_the_summary_from_the_senders_tool_result_and_nowhere_else(tmp_path):
    from tests.paid import test_terminal_asks_real as real

    # a summary in the result of another Bash call, or no tool result at all, is no summary
    other = sender_transcript(tmp_path, c0_summary(), command="ls /tmp")
    assert real.sender_summary(other) is None
    bare = write_transcript(
        tmp_path / "bare.jsonl",
        [bash_use(5, "b1", f"uv run x {SEND_WORDS} --send --run r")],
    )
    assert real.sender_summary(bare) is None
    with pytest.raises(AssertionError, match="holds no relay summary"):
        real.c0_sent(None, ASK)
    assert real.sender_summary(tmp_path / "missing.jsonl") is None


def test_stand_in_is_off_for_the_whole_block_and_restored_also_on_failure(tmp_path):
    from tests.paid import test_terminal_asks_real as real

    suite = harness.Suite(repo=Path("/r"), work=tmp_path, evidence=tmp_path / "ev")
    assert suite.stand_in is True
    with real.stand_in_off(suite):
        assert suite.stand_in is False
    assert suite.stand_in is True
    with pytest.raises(RuntimeError):
        with real.stand_in_off(suite):
            assert suite.stand_in is False
            raise RuntimeError("the case failed")
    assert suite.stand_in is True
    off = harness.Suite(repo=Path("/r"), work=tmp_path, evidence=tmp_path / "ev")
    off.stand_in = False
    with real.stand_in_off(off):
        pass
    assert off.stand_in is False  # what it was before, not a blind True


def test_the_c0_case_turns_the_stand_in_off_before_it_creates_the_ask():
    from tests.paid import test_terminal_asks_real as real

    source = inspect.getsource(real.test_c0_pilot)
    assert source.index("stand_in_off(suite)") < source.index("marker_worker(")
    assert source.index("stand_in_off(suite)") < source.index("start_worker(")
    assert "c0_proof(suite, path, when, ask_id, notes)" in source


# --- C0 requires the mailbox receipt (issue 1218) ------------------------------------------------


def prove_c0(tmp_path, records, rows, summary=None, ask_time=None, suite=None):
    from tests.paid import test_terminal_asks_real as real

    suite = suite or PassSuite(tmp_path, records, rows, stand_in=False)
    path = sender_transcript(tmp_path, c0_summary() if summary is None else summary)
    notes: dict = {}
    real.c0_proof(suite, path, ask_time or when(0), ASK, notes)
    return suite, notes


def test_c0_proof_passes_with_the_summary_the_message_and_a_clean_row(tmp_path):
    suite, notes = prove_c0(tmp_path, one_message(60), {ASK: GOOD_ROW})
    assert notes["sender_summary"] == c0_summary() and notes["delivery_seconds"] == 60
    assert notes["relay_message_ids"] == ["msg_1"]
    assert suite.passes == 0 and suite.shown == [] and "later_pass" not in notes


@pytest.mark.parametrize(
    "records, rows, summary, match",
    [
        ([], {}, None, "no relay message"),
        (
            relay_records((60, [relay_message("ask1:sid:rec:other#0")])),
            {ASK: GOOD_ROW},
            None,
            "no relay message",
        ),
        (one_message(601), {ASK: GOOD_ROW}, None, "arrived 601.0 s"),
        (
            one_message(60),
            {ASK: dict(GOOD_ROW, duplicate_possible=True)},
            None,
            "does not show a clean delivery",
        ),
        (
            relay_records(
                (60, [relay_message(msg_id="m1")]),
                (120, [relay_message(msg_id="m2")]),
            ),
            {ASK: GOOD_ROW},
            None,
            "relayed more than once",
        ),
        (one_message(60), {}, None, "does not show a clean delivery"),
        ([], {ASK: GOOD_ROW}, None, "no relay message"),
        (
            one_message(60),
            {ASK: dict(GOOD_ROW, delivery="open")},
            None,
            "does not show a clean delivery",
        ),
        (one_message(60), {ASK: GOOD_ROW}, c0_summary(relayed=[]), "did not relay"),
    ],
    ids=[
        "no message",
        "another ask's message",
        "late message",
        "duplicate",
        "two message ids",
        "message without a row",
        "row without a message",
        "row not delivered",
        "bad summary",
    ],
)
def test_c0_proof_fails_without_each_witness(tmp_path, records, rows, summary, match):
    with pytest.raises(AssertionError, match=match):
        prove_c0(tmp_path, records, rows, summary)


def wait_for_the_row(monkeypatch, on_sleep=lambda: None):
    """The row deadline lies far ahead, and each poll sleep is recorded instead of slept."""
    from tests.paid import test_terminal_asks_real as real

    sleeps: list[float] = []

    def sleep(seconds):
        sleeps.append(seconds)
        assert len(sleeps) < 5, "the row never became clean"
        on_sleep()

    monkeypatch.setattr(real, "GRACE_S", 10**9)
    monkeypatch.setattr(real, "ROW_POLL_S", 0.01)
    monkeypatch.setattr(harness.time, "sleep", sleep)
    return sleeps


def test_c0_proof_waits_for_a_row_that_becomes_clean_after_the_message(
    tmp_path, monkeypatch
):
    suite = PassSuite(
        tmp_path, one_message(60), {ASK: dict(GOOD_ROW, delivery="open")}, False
    )
    sleeps = wait_for_the_row(
        monkeypatch, lambda: suite.set_row(ASK, delivery="delivered")
    )
    prove_c0(tmp_path, [], {}, suite=suite)
    assert sleeps == [0.01]


def test_c0_proof_reads_a_message_after_the_row_is_already_clean(tmp_path, monkeypatch):
    suite = PassSuite(
        tmp_path, one_message(60), {ASK: dict(GOOD_ROW, delivery="open")}, False
    )
    look = suite.wait_relay

    def row_first(ask_id):
        suite.set_row(ASK, delivery="delivered")
        return look(ask_id)

    suite.wait_relay = row_first
    sleeps = wait_for_the_row(monkeypatch)
    prove_c0(tmp_path, [], {}, suite=suite)
    assert sleeps == []


def test_c0_proof_fails_when_the_row_turns_clean_only_after_the_wait_timed_out(
    tmp_path, monkeypatch
):
    suite = PassSuite(
        tmp_path, one_message(60), {ASK: dict(GOOD_ROW, delivery="open")}, False
    )

    def timed_out(probe, timeout_s, every=10.0):
        suite.set_row(ASK, delivery="delivered")
        return None

    monkeypatch.setattr(harness.Suite, "wait_for", staticmethod(timed_out))
    with pytest.raises(AssertionError, match="does not show a clean delivery"):
        prove_c0(tmp_path, [], {}, suite=suite)


def test_c0_proof_fails_when_a_late_poll_is_the_first_to_see_a_clean_row(
    tmp_path, monkeypatch
):
    from tests.paid import test_terminal_asks_real as real

    suite = PassSuite(
        tmp_path, one_message(60), {ASK: dict(GOOD_ROW, delivery="open")}, False
    )
    real_sleep = harness.time.sleep

    def oversleep(seconds):
        real_sleep(0.5)
        suite.set_row(ASK, delivery="delivered")

    # the row deadline is 0.2 s ahead, and the one poll sleep ends after it
    left = (datetime.now(timezone.utc) - when(0)).total_seconds() + 0.2
    monkeypatch.setattr(real, "GRACE_S", left - real.DELIVERY_LIMIT_S)
    monkeypatch.setattr(harness.time, "sleep", oversleep)
    with pytest.raises(AssertionError, match="does not show a clean delivery"):
        prove_c0(tmp_path, [], {}, suite=suite)


def test_c0_proof_fails_when_the_first_ledger_read_ends_after_the_deadline(
    tmp_path, monkeypatch
):
    from tests.paid import test_terminal_asks_real as real

    suite = PassSuite(tmp_path, one_message(60), {ASK: GOOD_ROW}, False)
    real_wait, real_ledger = harness.Suite.wait_for, real.ledger
    waiting: list[bool] = []

    def slow_ledger(s):
        if waiting:
            harness.time.sleep(1.5)
        return real_ledger(s)

    def wait_for(probe, timeout_s, every=10.0):
        waiting.append(True)
        return real_wait(probe, timeout_s, every)

    # the row deadline is 1 s ahead: the first poll starts before it and reads past it
    left = (datetime.now(timezone.utc) - when(0)).total_seconds() + 1.0
    monkeypatch.setattr(real, "GRACE_S", left - real.DELIVERY_LIMIT_S)
    monkeypatch.setattr(real, "ledger", slow_ledger)
    monkeypatch.setattr(harness.Suite, "wait_for", staticmethod(wait_for))
    with pytest.raises(AssertionError, match="does not show a clean delivery"):
        prove_c0(tmp_path, [], {}, suite=suite)


def test_c0_keeps_the_relay_off_and_its_notes_name_no_other_case(tmp_path, monkeypatch):
    from contextlib import nullcontext
    from types import SimpleNamespace

    from tests.paid import test_terminal_asks_real as real

    sender = sender_transcript(tmp_path, c0_summary())
    flags: list[bool] = []

    class C0Suite(PassSuite):
        run_id = "run_0123456789ab"
        budget = SimpleNamespace(check_model=lambda model: None)
        wait_for = staticmethod(harness.Suite.wait_for)

        def precheck(self):
            return 0

        def start_worker(self, name, prompt, model=None):
            return harness.Session(name, "sonnet", "sid", "h")

        def transcript(self, session):
            return sender

        def screen(self, handle):
            return ""

        def wait_relay(self, ask_id):
            flags.append(self.stand_in)
            return super().wait_relay(ask_id)

    suite = C0Suite(tmp_path, one_message(60), {ASK: GOOD_ROW})
    notes: dict = {}
    monkeypatch.setattr(real, "case", lambda s, name: nullcontext(notes))
    monkeypatch.setattr(real, "marker_worker", lambda s, name, n: (None, when(0), ASK))
    monkeypatch.setattr(
        real,
        "summarize_transcript",
        lambda path: SimpleNamespace(
            models={"claude-sonnet-5"}, cost_usd=0.1, unknown_cost=False
        ),
    )
    real.test_c0_pilot(suite)
    assert flags == [False] and suite.passes == 0 and suite.stand_in is True
    assert notes["ask_id"] == ASK and "later_pass" not in notes
    assert not re.search(r"\bC[1-6]\b", json.dumps(notes, default=str))


def test_the_ticker_relays_nothing_while_the_stand_in_is_off_and_again_after(
    tmp_path, monkeypatch
):
    import threading
    import time as real_time

    from tests.paid import test_terminal_asks_real as real

    monkeypatch.setattr(harness, "RELAY_EVERY_S", 0.01)
    suite = harness.Suite(repo=Path("/r"), work=tmp_path, evidence=tmp_path / "ev")
    passes = []
    suite.relay_pass = lambda: passes.append(real_time.monotonic()) or (0, "")
    ticker = threading.Thread(target=suite._ticker, daemon=True)
    try:
        with real.stand_in_off(suite):
            ticker.start()  # the ticker runs from setup on; it is already ticking here
            real_time.sleep(0.2)
            assert passes == []  # the moment the case creates its ask: nothing relays
        deadline = real_time.monotonic() + 3
        while not passes and real_time.monotonic() < deadline:
            real_time.sleep(0.01)
        assert passes, "the ticker did not relay again after the flag was restored"
    finally:
        suite._stop.set()
        ticker.join(timeout=2)


# --- C2 reads the option order from the first relay message (issue 1142, Task 10) ----------------


def test_c2_reads_the_option_order_from_the_first_relay_message_body_only(tmp_path):
    from tests.paid import test_terminal_asks_real as real

    other = "ask1:sid:rec:u2#0"
    labels = ["Red", "Green", "Blue"]

    def body(ask, text):
        return relay_message(
            ask, msg_id=f"m-{ask[-4:]}", body=f"[ASK-RELAY] {ask}\n{text}"
        )

    path = check_file(
        tmp_path,
        # the first ask's message misses `Blue`; the second ask's message holds all three labels
        (60, "t1", check_text([body(ASK, "1. Red 2. Green")])),
        (
            120,
            "t2",
            check_text([body(other, "1. Red 2. Green 3. Blue")], delivery="d2"),
        ),
    )
    assert real.relay_options_in_order(path, other, labels) is True
    assert (
        real.relay_options_in_order(path, ASK, labels) is False
    )  # no leak from `other`
    assert real.relay_options_in_order(path, ASK, labels[:2]) is True
    reverse = check_file(
        tmp_path,
        (60, "t1", check_text([body(ASK, "Blue Green Red")])),
        (90, "t2", check_text([body(ASK, "Red Green Blue")], delivery="d2")),
        name="r.jsonl",
    )
    # the FIRST relay message decides, a later one with another order does not
    assert real.relay_options_in_order(reverse, ASK, labels) is False
    assert real.relay_options_in_order(reverse, "ask1:missing#0", labels) is False


def test_c2_no_longer_reads_the_reply_text():
    from tests.paid import test_terminal_asks_real as real

    source = inspect.getsource(real.test_c2_selection_ask)
    assert "relay_options_in_order(" in source and "relay_text" not in source


# --- C3 reads the relay pass summary (issue 1142, Task 11) ---------------------------------------


@pytest.mark.parametrize(
    "summary, match",
    [
        (None, "coverage unknown: the relay pass summary could not be read"),
        (
            {"scan": "coverage-unknown", "relayed": [], "failed": [], "skipped": []},
            "'coverage-unknown'",
        ),
        (
            {"scan": "failed", "relayed": [], "failed": [], "skipped": []},
            "'failed', not complete",
        ),
        (
            {"scan": "complete", "relayed": [ASK], "failed": [], "skipped": []},
            "relayed \\['",
        ),
    ],
    ids=["unparseable", "incomplete-scan", "failed-scan", "relayed-something"],
)
def test_c3_fails_closed_for_an_unreadable_or_incomplete_or_relaying_pass(
    summary, match
):
    from tests.paid import test_terminal_asks_real as real

    with pytest.raises(AssertionError, match=match):
        real.c3_pass_clean(summary)


def test_c3_accepts_a_complete_scan_that_relayed_nothing_and_the_old_check_is_gone():
    from tests.paid import test_terminal_asks_real as real

    clean = {"scan": "complete", "relayed": [], "failed": [], "skipped": []}
    real.c3_pass_clean(clean)
    real.c3_pass_clean({**clean, "skipped": ["ask1:other#0"]})  # skipped is not relayed
    source = inspect.getsource(real)
    assert "suggestion_relayed" not in source
    case = inspect.getsource(real.test_c3_no_relay_for_suggestion_or_quote)
    assert case.count("c3_pass_clean(summary)") == 1
    assert "range(3)" in case  # each of the three passes is checked
    # each pass is judged on its own exit code and its own summary, one call per pass
    assert "code, summary = suite.relay_pass_summary()" in case
    assert case.index("code == 0") < case.index("c3_pass_clean(")


# --- C1 and C3 save their relay pass summaries and name the cause (issue 1142, Task 5) ----------

UNKNOWN_PASS = {
    "scan": "coverage-unknown",
    "relayed": [],
    "failed": [],
    "skipped": [],
    "unknown_rows": 3,
}


class SummarySuite:
    """Just enough of Suite to run the C1 and C3 cases with scripted relay pass summaries."""

    def __init__(self, summaries):
        from types import SimpleNamespace

        self.halted, self.notes = "", {}
        self.coordinator = None
        self.saved = []
        self.summaries = list(summaries)
        self.budget = SimpleNamespace(case_failed=lambda: None)
        self.orca = SimpleNamespace(call=lambda *a, **k: None)

    def check_budget(self, name=None):
        pass

    def save(self, name, notes):
        self.saved.append((name, dict(notes)))

    def start_worker(self, name, prompt, **kw):
        from types import SimpleNamespace

        return SimpleNamespace(handle="h", session_id="sid", transcript=None)

    def transcript(self, worker):
        return Path("/nonexistent")

    def relay_pass_summary(self):
        return 0, self.summaries.pop(0)


def stub_c1(monkeypatch, real, ask_id="ask1:sid:rec:u#0"):
    """The C1 case with its worker, delivery check, sleeps and ledger replaced by stubs; the
    ledger keeps the ask pending, so the first assertion holds and the second one fails."""
    from types import SimpleNamespace

    monkeypatch.setattr(
        real,
        "marker_worker",
        lambda suite, name, notes, worker=None: (
            SimpleNamespace(handle="h", session_id="sid", transcript=None),
            None,
            ask_id,
        ),
    )
    monkeypatch.setattr(real, "delivered_within_limit", lambda *a, **k: None)
    monkeypatch.setattr(
        real, "rows_of", lambda suite, sid: [{"delivery": "delivered", "receipt": "m1"}]
    )
    monkeypatch.setattr(
        real, "ledger", lambda suite: {ask_id: {"resolution": "pending"}}
    )
    monkeypatch.setattr(real.time, "sleep", lambda s: None)


def test_c1_failure_names_the_scan_and_the_unknown_rows_and_saves_both_summaries(
    monkeypatch,
):
    from tests.paid import test_terminal_asks_real as real

    stub_c1(monkeypatch, real)
    suite = SummarySuite([UNKNOWN_PASS, UNKNOWN_PASS])
    with pytest.raises(AssertionError) as raised:
        real.test_c1_marker_ask_without_dispatch(suite)
    text = str(raised.value)
    assert "not closed by a real answer" in text
    assert "'coverage-unknown'" in text and "unknown_rows 3" in text
    ((name, notes),) = suite.saved
    assert name == "C1" and notes["relay_pass_summaries"] == [
        UNKNOWN_PASS,
        UNKNOWN_PASS,
    ]


def test_c1_failure_without_a_summary_is_still_an_assertion_error(monkeypatch):
    from tests.paid import test_terminal_asks_real as real

    stub_c1(monkeypatch, real)
    suite = SummarySuite([None, None])
    with pytest.raises(AssertionError, match="no relay pass summary was printed"):
        real.test_c1_marker_ask_without_dispatch(suite)
    assert suite.saved[0][1]["relay_pass_summaries"] == [None, None]


def test_c3_pass_clean_names_the_unknown_rows():
    from tests.paid import test_terminal_asks_real as real

    with pytest.raises(AssertionError, match="unknown_rows 3"):
        real.c3_pass_clean(UNKNOWN_PASS)
    failed = {"scan": "failed", "relayed": [], "failed": [], "skipped": []}
    with pytest.raises(AssertionError, match="unknown_rows not reported"):
        real.c3_pass_clean(failed)


def test_a_failing_c3_pass_leaves_its_summary_in_the_saved_notes(monkeypatch):
    from tests.paid import test_terminal_asks_real as real

    monkeypatch.setattr(real.time, "sleep", lambda s: None)
    suite = SummarySuite([UNKNOWN_PASS])
    with pytest.raises(AssertionError, match="unknown_rows 3"):
        real.test_c3_no_relay_for_suggestion_or_quote(suite)
    ((name, notes),) = suite.saved
    assert name == "C3" and notes["relay_pass_summaries"] == [UNKNOWN_PASS]


def test_c3_positive_control_one_marker_ask_and_none_for_a_suggestion_or_a_quote():
    from superclaude.cli.sweep.asks import detect_asks

    suggestion = assistant(
        at(10), "You could run the full test suite now.", "u-suggestion"
    )
    quote = assistant(
        at(20),
        "```\nDECISION NEEDED: this line is only quoted, inside a code fence\n```",
        "u-quote",
    )
    marker = assistant(
        at(30),
        "DECISION NEEDED: Should the report use format A or format B?",
        "u-marker",
    )
    found = detect_asks([suggestion, quote, marker], "sid", timing.parse_time)
    assert [(a.kind, a.record_uuid) for a in found] == [("marker", "u-marker")]
    assert "format A or format B" in found[0].question
    # the two decoys alone give no ask at all
    assert detect_asks([suggestion, quote], "sid", timing.parse_time) == ()


# --- C4 push check and duplicate window (issue 1142, Task 12) ----------------------------------

PUSH = {"subject": "Worker note", "type": "status", "body": "Use A or B?", "id": "p1"}


def ack_check(ack):
    return check_text([], delivery=None, ack=ack, timedOut=True, count=0)


def test_c4_finds_the_push_then_the_relay_after_its_ack_and_nothing_is_unacked(
    tmp_path,
):
    suite, notes = run_rule(
        tmp_path,
        check_records(30, "t1", check_text([PUSH], delivery="delivery_1"))
        + check_records(45, "t2", ack_check("delivery_1"))
        + check_records(60, "t3", check_text([relay_message()], delivery="delivery_2"))
        + check_records(75, "t4", ack_check("delivery_2")),
        {ASK: GOOD_ROW},
    )
    scan = timing.check_scan(suite.path)
    assert timing.push_message(scan, "use a or b").time == when(30)
    assert timing.first_relay(scan, ASK).time == when(60)
    assert timing.unacked_deliveries(scan) == ()
    assert notes["unacked_delivery"] == [] and len(suite.shown) == 1


def test_c4_reports_a_relay_that_appears_only_after_the_window_as_outside_it(tmp_path):
    from tests.paid import test_terminal_asks_real as real

    path = check_file(
        tmp_path,
        (60, "t1", check_text([relay_message(msg_id="m1")])),
        (300, "t2", check_text([relay_message(msg_id="m2")], delivery="delivery_2")),
    )
    notes: dict = {}
    real.no_second_relay(
        path, ASK, when(40), when(100), notes
    )  # m2 is not in the window yet
    assert notes["duplicate_window_seconds"] == 60.0
    assert notes["relay_after_window"] == ["m2"]
    other: dict = {}
    with pytest.raises(AssertionError, match="relayed more than once in the window"):
        real.no_second_relay(path, ASK, when(40), when(400), other)  # both are inside
    assert other["relay_after_window"] == []


def test_c4_keeps_a_push_that_is_never_acknowledged_in_unacked_deliveries_and_the_notes(
    tmp_path,
):
    suite, notes = run_rule(
        tmp_path,
        check_records(30, "t1", check_text([PUSH], delivery="delivery_1"))
        + check_records(60, "t2", check_text([relay_message()], delivery="delivery_2"))
        + check_records(75, "t3", ack_check("delivery_2")),
        {ASK: GOOD_ROW},
    )
    assert timing.unacked_deliveries(timing.check_scan(suite.path)) == ("delivery_1",)
    assert notes["unacked_delivery"] == ["delivery_1"]
    assert notes["unacked_delivery_label"] == "not observed in capture"


def test_c4_duplicate_check_counts_ids_not_deliveries_and_no_longer_uses_relay_count(
    tmp_path,
):
    from tests.paid import test_terminal_asks_real as real

    replay = check_file(
        tmp_path,
        (60, "t1", check_text([relay_message(msg_id="m1")])),
        (120, "t2", check_text([relay_message(msg_id="m1")], delivery="delivery_2")),
        name="same.jsonl",
    )
    two = check_file(
        tmp_path,
        (60, "t1", check_text([relay_message(msg_id="m1")])),
        (120, "t2", check_text([relay_message(msg_id="m2")], delivery="delivery_2")),
        name="two.jsonl",
    )
    real.no_second_relay(
        replay, ASK, when(0), when(200), {}
    )  # two deliveries, one id: passes
    with pytest.raises(AssertionError, match="relayed more than once"):
        real.no_second_relay(two, ASK, when(0), when(200), {})
    source = inspect.getsource(real.test_c4_dispatch_worker_ask)
    assert "relay_count" not in source and "push_seen" not in source
    assert "no_second_relay(" in source and "push_message(" in source
    assert 'notes["push_seconds"] <= 360' in source


# --- the C5 guards (issue 1142, Task 13) ----------------------------------------------------------


class HarnessRelayRan(Exception):
    """Raised by the stub `relay_pass`: C5 must never relay through the harness."""


class C5Suite:
    """A Suite stand-in that lets the real C5 body run: no model session, no Orca call, no sleep."""

    def __init__(self, tmp_path, records, row, runs=None):
        self.work = tmp_path
        self.path = write_transcript(tmp_path / "coord.jsonl", records)
        asks = {ASK: dict(row, ask_id=ASK)} if row is not None else {}
        (tmp_path / "asks.json").write_text(json.dumps({"version": 1, "asks": asks}))
        self.halted, self.notes, self.stand_in = "", {}, True
        self.net_id, self.net_name = "auto_1", "paid-net"
        self.coordinator = harness.Session(
            "coordinator", "sonnet", "sid", "h", self.path
        )
        self.orca = self
        self.runs = {"runs": [{"id": "run_1"}]} if runs is None else runs
        self.budget = type("Budget", (), {"case_failed": lambda self: None})()
        self.saved, self.waits, self.shown = {}, 0, []

    def check_budget(self, case=None):
        pass

    def save(self, case, data):
        self.saved[case] = dict(data)

    def call(self, *args):
        return self.runs if args[:2] == ("automations", "runs") else {}

    def net_runs(self):
        return self.runs

    def install_real_net(self):
        return self.net_id

    def start_worker(self, name, prompt, model=None):
        return harness.Session(name, "haiku", "wsid", "wh")

    def wait_for(self, probe, timeout_s, every=10.0):
        # the first wait is the busy step: the transcript holds its final state, so answer "open"
        self.waits += 1
        return probe() or ("open" if self.waits == 1 else None)

    def coordinator_transcript(self):
        return self.path

    def wait_relay(self, ask_id):
        return timing.first_relay(timing.check_scan(self.path), ask_id)

    def print_relay(self, message, emit=print, notes=None):
        self.shown.append(message.body)

    def relay_pass(self):
        raise HarnessRelayRan("the harness ran a relay pass in C5")

    def adopt_automation_sessions(self):
        return []

    def remove_net(self):
        return True


def c5_records(tmp_path, window="closed", second_id=None):
    sleep = timing.busy_command(str(tmp_path / "c5-busy-release"))
    records = []
    if window != "missing":
        records.append(bash_use(0, "sl", sleep))
    if window == "closed":
        records.append(tool_result(540, "sl"))
    records += check_records(541, "chk", check_text([relay_message()]))
    if second_id:
        records += check_records(
            560, "chk2", check_text([relay_message(msg_id=second_id)], delivery="d2")
        )
    return records


C5_ROW = {
    "delivery": "delivered",
    "receipt": "rcpt_1",
    "delivered_at": at(100),
    "resolution": "pending",
}


def drive_c5(tmp_path, monkeypatch, records, row, runs=None):
    from tests.paid import test_terminal_asks_real as real

    monkeypatch.setattr(real.time, "sleep", lambda seconds: None)
    monkeypatch.setattr(
        real,
        "marker_worker",
        lambda suite, name, notes, worker=None: (worker, when(0), ASK),
    )
    suite = C5Suite(tmp_path, records, row, runs)
    real.test_c5_real_automation_with_coordinator_busy(suite)
    return suite


def test_c5_passes_with_a_busy_coordinator_and_the_harness_relays_nothing(
    tmp_path, monkeypatch
):
    suite = drive_c5(tmp_path, monkeypatch, c5_records(tmp_path), C5_ROW)
    notes = suite.saved["C5"]
    assert suite.stand_in is True  # restored after the case
    assert (
        notes["busy_verdict"]["busy"] is True
        and notes["later_pass"] == "not exercised in C5"
    )
    assert notes["relay_message_ids"] == ["msg_1"] and len(suite.shown) == 1
    assert notes["busy_sleep_open"] is False and notes["automation_removed"] is True
    assert notes["first_time_gates"]["c5_find_runs"]


@pytest.mark.parametrize(
    "variant, match",
    [
        ("open window", "undecided: the busy step has no tool result yet"),
        ("missing window", "undecided: the coordinator transcript holds no busy step"),
        ("missing receipt", "does not show a clean delivery"),
        ("unknown time", "did not send the ask"),
        ("no run", "Orca shows no run of the automation"),
        ("second id", "relayed more than once"),
    ],
)
def test_c5_fails_for_an_open_or_missing_window_receipt_time_run_or_second_relay(
    tmp_path, monkeypatch, variant, match
):
    records = c5_records(tmp_path)
    row, runs = C5_ROW, None
    if variant == "open window":
        records = c5_records(tmp_path, window="open")
    elif variant == "missing window":
        records = c5_records(tmp_path, window="missing")
    elif variant == "missing receipt":
        row = dict(C5_ROW, receipt="")
    elif variant == "unknown time":
        row = {k: v for k, v in C5_ROW.items() if k != "delivered_at"}
    elif variant == "no run":
        runs = {"runs": []}
    elif variant == "second id":
        records = c5_records(tmp_path, second_id="msg_2")
    # a HarnessRelayRan error here would mean the harness relayed: it is not an AssertionError
    with pytest.raises(AssertionError, match=match):
        drive_c5(tmp_path, monkeypatch, records, row, runs)


def test_c5_with_the_ticker_off_finds_the_relay_message_without_any_harness_pass(
    tmp_path, monkeypatch
):
    import threading
    import time as real_time

    path = check_file(tmp_path, (541, "chk", check_text([relay_message()])))
    suite = harness.Suite(repo=Path("/r"), work=tmp_path, evidence=tmp_path / "ev")
    suite.stand_in = False
    ran = []
    suite.relay_pass = lambda: ran.append(1) or (0, "")
    monkeypatch.setattr(harness, "RELAY_EVERY_S", 0.01)
    ticker = threading.Thread(target=suite._ticker, daemon=True)
    ticker.start()
    real_time.sleep(0.15)
    suite._stop.set()
    ticker.join(timeout=2)
    assert ran == []  # not one harness pass with the flag off
    found = timing.first_relay(timing.check_scan(path), ASK)
    assert found is not None and found.time == when(541)


# --- the harness knows what it owns (issue 1218) ------------------------------------------------


def created_names(suite) -> dict:
    return json.loads((suite.evidence / "created-names.json").read_text())


def owning_suite(tmp_path, runner, **fields):
    suite = harness.Suite(
        repo=Path("/repo"),
        work=tmp_path / "work",
        evidence=tmp_path / "ev",
        orca=Orca(runner),
        **fields,
    )
    suite.run_id = "run_0123456789ab"
    return suite


def ok(result):
    return 0, json.dumps({"ok": True, "result": result})


@pytest.mark.parametrize("reply", ["timeout", "no path or id"])
def test_the_worktree_name_is_kept_before_the_create_call(tmp_path, reply):
    seen = []

    def runner(args):
        seen.append((suite.worktree_name, created_names(suite), args))
        if reply == "timeout":
            raise subprocess.TimeoutExpired(args, 30)
        return ok({})

    suite = owning_suite(tmp_path, runner)
    with pytest.raises((HarnessError, subprocess.TimeoutExpired)):
        suite.setup()
    name, on_disk, args = seen[0]
    assert re.fullmatch(r"issue-980-paid-[0-9a-f]{6}", name)
    assert args[args.index("--name") + 1] == name
    assert on_disk == {"worktree": [name]}
    assert suite.worktree_name == name and created_names(suite) == on_disk
    assert suite.worktree == Path()


@pytest.mark.parametrize("reply", ["timeout", "no path or id"])
def test_the_job_name_is_kept_before_its_create_call_beside_the_worktree_name(
    tmp_path, reply
):
    seen = []

    def runner(args):
        seen.append((suite.net_name, created_names(suite), args))
        if reply == "timeout":
            raise subprocess.TimeoutExpired(args, 30)
        return ok({})

    suite = owning_suite(tmp_path, runner, worktree=Path("/scratch"))
    suite._record_name("worktree", "issue-980-paid-abc123")
    with pytest.raises((HarnessError, subprocess.TimeoutExpired)):
        suite.install_real_net()
    name, on_disk, args = seen[0]
    assert args[args.index("--name") + 1] == name
    assert on_disk == {"worktree": ["issue-980-paid-abc123"], "automation": [name]}
    assert suite.net_name == name and suite.net_id is None
    assert created_names(suite) == on_disk


def job_runner(calls, remove_fails=None, still_listed=()):
    """A fake Orca for one job `auto_1`; `still_listed` says which list calls show it."""

    def runner(args):
        calls.append(args[:2])
        if args[:2] == ["automations", "remove"] and remove_fails:
            raise remove_fails
        if args[:2] == ["automations", "list"]:
            shown = calls.count(["automations", "list"]) in still_listed
            return ok({"automations": [{"id": "auto_1"}] if shown else []})
        return ok({})

    return runner


@pytest.mark.parametrize(
    "failure, lists, outcome",
    [
        (None, 1, "removed"),
        (OSError("boom"), 2, "absent"),
        (subprocess.TimeoutExpired("orca", 30), 2, "absent"),
    ],
    ids=["removed", "failed remove", "timed out remove"],
)
def test_remove_net_clears_the_job_only_on_proof_and_stores_which(
    tmp_path, monkeypatch, failure, lists, outcome
):
    calls = []
    runner = job_runner(calls, failure)
    monkeypatch.setattr(harness, "orca_runner", runner)
    suite = owning_suite(tmp_path, runner, net_id="auto_1", net_name="paid-net")
    assert suite.remove_net() is True
    assert (suite.net_id, suite.net_name) == (None, "")
    assert suite.net_removed == {"name": "paid-net", "id": "auto_1", "outcome": outcome}
    assert calls.count(["automations", "list"]) == lists
    assert suite.remove_net() is True and calls.count(["automations", "remove"]) == 1


@pytest.mark.parametrize(
    "failure, still_listed",
    [(OSError("boom"), (2,)), (OSError("boom"), (1,)), (None, (1,))],
    ids=["omitted once then listed", "listed", "still listed after a remove"],
)
def test_remove_net_keeps_the_job_without_proof(
    tmp_path, monkeypatch, failure, still_listed
):
    runner = job_runner([], failure, still_listed)
    monkeypatch.setattr(harness, "orca_runner", runner)
    suite = owning_suite(tmp_path, runner, net_id="auto_1", net_name="paid-net")
    assert suite.remove_net() is False
    assert (suite.net_id, suite.net_name) == ("auto_1", "paid-net")
    assert suite.net_removed is None


def test_remove_net_with_nothing_created_and_after_a_lost_reply(tmp_path):
    calls = []
    runner = job_runner(calls)
    nothing = owning_suite(tmp_path, runner)
    assert nothing.remove_net() is True
    lost = owning_suite(tmp_path, runner, net_name="paid-net")
    assert lost.remove_net() is False and lost.net_name == "paid-net"
    assert calls == [] and nothing.net_removed is None and lost.net_removed is None


def test_remove_net_lists_with_the_runner_it_is_given(tmp_path, monkeypatch):
    calls, listed = [], []

    def never(args):
        raise AssertionError("the default runner was used")

    monkeypatch.setattr(harness, "orca_runner", never)
    suite = owning_suite(tmp_path, job_runner(calls), net_id="auto_1")
    assert suite.remove_net(job_runner(listed)) is True
    assert calls == [["automations", "remove"]] and listed == [["automations", "list"]]


def two_sessions(tmp_path, suite):
    for name in ("coordinator", "worker"):
        transcript = tmp_path / f"{name}.jsonl"
        transcript.write_text("{}\n")
        suite.sessions.append(
            harness.Session(name, "haiku", f"sid-{name}", f"h-{name}", transcript)
        )
    suite.evidence.mkdir(parents=True)


def copied(suite) -> list[str]:
    return sorted(p.name for p in (suite.evidence / "transcripts").iterdir())


def test_save_reads_no_screen_after_a_stop_signal_and_still_copies(tmp_path):
    def runner(args):
        raise AssertionError(f"an Orca call after a stop signal: {args}")

    suite = owning_suite(tmp_path, runner)
    two_sessions(tmp_path, suite)
    suite.signals.append("SIGTERM")
    suite.save("C1", {})
    assert copied(suite) == ["sid-coordinator.jsonl", "sid-worker.jsonl"]
    assert (suite.evidence / "C1.json").is_file()


def test_an_interrupt_during_a_screen_read_leaves_every_transcript_copied(tmp_path):
    def runner(args):
        raise KeyboardInterrupt

    suite = owning_suite(tmp_path, runner)
    two_sessions(tmp_path, suite)
    with pytest.raises(KeyboardInterrupt):
        suite.save("C1", {})
    assert copied(suite) == ["sid-coordinator.jsonl", "sid-worker.jsonl"]
