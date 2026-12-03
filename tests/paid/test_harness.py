"""Free tests of the paid suite's mechanics (issue 980): no session starts, nothing is spent."""

from __future__ import annotations

import json
import subprocess
from datetime import datetime, timezone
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
