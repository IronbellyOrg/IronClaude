"""Tests for the ask format check hook (issue 1298, design section 3.5).

The script is run for real with ``bash``, one JSON payload on stdin, ``HOME`` in ``tmp_path`` and a
``PATH`` that holds only links to the tools it uses plus a stub ``superclaude`` that records its
arguments and stdin and answers with canned JSON.
"""

from __future__ import annotations

import json
import os
import re
import shutil
import subprocess
from pathlib import Path

import pytest

from tests.hooks.git_mode import assert_git_executable

HOOK = (
    Path(__file__).resolve().parents[2]
    / "src/superclaude/hooks/scripts/ask-format-check.sh"
)
BASH = shutil.which("bash") or "bash"
TOOLS = ["cat", "stat", "mkdir", "mv", "rm", "jq", "timeout", "head", "realpath"]

GOOD = {
    "result": "valid",
    "findings": [],
    "first_line": "DECISION NEEDED: Which order should the release use?",
    "blocks": 1,
    "refusal": "",
}
BAD = {
    "result": "invalid",
    "findings": [{"id": "T1", "hard": True, "text": "the Category line is missing"}],
    "first_line": "DECISION NEEDED: Which order should the release use?",
    "blocks": 1,
    "refusal": "ask-format: this question does not match the ask block. Failed checks: T1: the Category line is missing.",
}
SOFT = {
    "result": "valid",
    "findings": [{"id": "W1", "hard": False, "text": "the block is not last"}],
    "first_line": "DECISION NEEDED: Which order should the release use?",
    "blocks": 1,
    "refusal": "",
}
UNAVAILABLE = {
    "result": "unavailable",
    "findings": [],
    "first_line": "",
    "blocks": 0,
    "refusal": "",
}
MARKED = "Notes first.\n\nDECISION NEEDED: Which order should the release use?\nCategory: open-decision"
ORCA_ASK = "orca orchestration ask --question 'DECISION NEEDED: Which order?' --timeout-ms 1500000"


class Run:
    """The result of one hook run plus the stub's records."""

    def __init__(self, done, home: Path, stub: Path):
        self.done = done
        self.out = done.stdout.decode()
        self.home = home
        self.stub = stub

    @property
    def called(self) -> bool:
        return (self.stub / "calls").exists()

    @property
    def calls(self) -> list[str]:
        return (self.stub / "calls").read_text().splitlines()

    @property
    def stub_stdin(self) -> str:
        return (self.stub / "stdin").read_text()

    @property
    def log(self) -> list[dict]:
        path = self.home / ".claude/state/ask-check/log.jsonl"
        if not path.exists():
            return []
        return [json.loads(line) for line in path.read_text().splitlines()]

    @property
    def json(self) -> dict:
        return json.loads(self.out)


def _bin(tmp_path: Path, *, jq: bool = True, stub: bool = True) -> Path:
    bindir = tmp_path / "bin"
    bindir.mkdir(exist_ok=True)
    for tool in TOOLS:
        if tool == "jq" and not jq:
            continue
        found = shutil.which(tool)
        assert found, tool
        link = bindir / tool
        if not link.exists():
            link.symlink_to(found)
    if stub:
        script = bindir / "superclaude"
        script.write_text(
            "#!/bin/bash\n"
            'printf \'%s\\n\' "$*" >> "$STUB_DIR/calls"\n'
            'cat > "$STUB_DIR/stdin"\n'
            'cat "$STUB_DIR/reply"\n'
            'exit "${STUB_RC:-0}"\n'
        )
        script.chmod(0o755)
    return bindir


def run(
    tmp_path: Path,
    event: str | None,
    payload,
    *,
    reply: dict | None = None,
    mode: str | None = None,
    mode_file: str | None = None,
    jq: bool = True,
    stub: bool = True,
    stub_rc: int = 0,
    home_files: dict[str, str] | None = None,
) -> Run:
    home = tmp_path / "home"
    home.mkdir(parents=True, exist_ok=True)
    stubdir = tmp_path / "stub"
    stubdir.mkdir(exist_ok=True)
    (stubdir / "reply").write_text(json.dumps(reply if reply is not None else GOOD))
    if mode_file is not None:
        state = home / ".claude/state/ask-check"
        state.mkdir(parents=True, exist_ok=True)
        (state / "mode").write_text(mode_file + "\n")
    for rel, text in (home_files or {}).items():
        target = home / rel
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_text(text)
    env = {
        "HOME": str(home),
        "PATH": str(_bin(tmp_path, jq=jq, stub=stub)),
        "STUB_DIR": str(stubdir),
        "STUB_RC": str(stub_rc),
    }
    if mode is not None:
        env["SUPERCLAUDE_ASK_CHECK"] = mode
    stdin = payload if isinstance(payload, bytes) else json.dumps(payload).encode()
    args = [BASH, str(HOOK)] + ([event] if event else [])
    done = subprocess.run(args, input=stdin, capture_output=True, env=env, timeout=15)
    assert done.returncode == 0
    return Run(done, home, stubdir)


def stop_payload(text: str, *, active: bool = False) -> dict:
    return {
        "hook_event_name": "Stop",
        "session_id": "sess-1",
        "stop_hook_active": active,
        "last_assistant_message": text,
    }


def tool_payload(name: str, tool_input: dict) -> dict:
    return {
        "hook_event_name": "PreToolUse",
        "session_id": "sess-1",
        "tool_name": name,
        "tool_input": tool_input,
    }


BASH_ASK = tool_payload("Bash", {"command": ORCA_ASK})
FILE_BLOCK = (
    "DECISION NEEDED: Which order should the release use?\nCategory: open-decision\n"
)


# --- the script itself ----------------------------------------------------------------------------


def test_the_script_is_executable_and_stored_as_755():
    assert_git_executable(HOOK)
    assert os.access(HOOK, os.X_OK)


def test_the_script_never_writes_the_mode_file_and_never_names_enforce_as_a_default():
    text = HOOK.read_text()
    assert not re.search(r'>>?\s*"?\$\{?ASK_MODE_FILE', text)
    assert "ASK_MODE=enforce" not in text
    assert "ASK_MODE=warn" in text


def test_the_heuristic_keyword_list_equals_the_list_of_the_requirement():
    match = re.search(
        r"^ASK_CHECK_HEURISTIC_KEYWORDS='([^']*)'$", HOOK.read_text(), re.M
    )
    assert match
    assert match.group(1).split("|") == [
        "should I",
        "do you want",
        "which",
        "approve",
        "confirm",
        "your call",
        "decision",
        "OQ",
    ]


# --- mode -----------------------------------------------------------------------------------------


def test_the_default_mode_with_no_state_file_and_no_variable_is_warn(tmp_path):
    done = run(tmp_path, "pre-tool", BASH_ASK, reply=BAD)
    assert done.log[0]["mode"] == "warn"
    assert done.json["hookSpecificOutput"]["additionalContext"].startswith(
        "ask-format:"
    )


@pytest.mark.parametrize(
    ("variable", "mode_file", "expected"),
    [
        ("log", None, "log"),
        ("warn", None, "warn"),
        ("enforce", None, "enforce"),
        ("nonsense", None, "log"),
        (None, "log", "log"),
        (None, "enforce", "enforce"),
        (None, "nonsense", "log"),
        ("warn", "enforce", "warn"),
    ],
)
def test_the_mode_resolver_order(tmp_path, variable, mode_file, expected):
    done = run(
        tmp_path, "pre-tool", BASH_ASK, reply=BAD, mode=variable, mode_file=mode_file
    )
    assert done.log[0]["mode"] == expected


@pytest.mark.parametrize("variable", [None, "warn", "enforce", "log"])
def test_the_mode_file_holding_off_wins_over_everything(tmp_path, variable):
    done = run(
        tmp_path, "pre-tool", BASH_ASK, reply=BAD, mode=variable, mode_file="off"
    )
    assert done.out == "" and not done.called and done.log == []


def test_the_variable_off_ends_the_run_before_anything(tmp_path):
    done = run(tmp_path, "pre-tool", BASH_ASK, reply=BAD, mode="off")
    assert done.out == "" and not done.called and done.log == []


def test_a_symlinked_mode_file_is_unreadable_and_means_log(tmp_path):
    home = tmp_path / "home"
    state = home / ".claude/state/ask-check"
    state.mkdir(parents=True)
    (tmp_path / "elsewhere").write_text("enforce\n")
    (state / "mode").symlink_to(tmp_path / "elsewhere")
    done = run(tmp_path, "pre-tool", BASH_ASK, reply=BAD)
    assert done.log[0]["mode"] == "log"
    assert done.out == ""


def test_the_script_does_not_write_the_mode_file(tmp_path):
    done = run(tmp_path, "pre-tool", BASH_ASK, reply=BAD)
    assert not (done.home / ".claude/state/ask-check/mode").exists()


# --- what each mode prints ------------------------------------------------------------------------


def test_warn_prints_the_context_for_a_bad_pretool_block_and_never_denies(tmp_path):
    done = run(tmp_path, "pre-tool", BASH_ASK, reply=BAD, mode="warn")
    out = done.json["hookSpecificOutput"]
    assert out["hookEventName"] == "PreToolUse"
    assert out["additionalContext"].startswith("ask-format:")
    assert "permissionDecision" not in out and "decision" not in done.json
    assert done.calls == ["asks check --stdin --source bash"]


def test_a_good_block_prints_nothing_in_every_mode(tmp_path):
    for mode in ("log", "warn", "enforce"):
        done = run(tmp_path / mode, "pre-tool", BASH_ASK, reply=GOOD, mode=mode)
        assert done.out == "", mode
        assert done.log[0]["result"] == "valid"


def test_log_mode_only_logs(tmp_path):
    done = run(tmp_path, "pre-tool", BASH_ASK, reply=BAD, mode="log")
    assert done.out == ""
    assert done.log[0]["result"] == "invalid" and done.log[0]["findings"] == ["T1"]


def test_enforce_denies_a_hard_pretool_finding_and_the_reason_starts_ask_format(
    tmp_path,
):
    done = run(tmp_path, "pre-tool", BASH_ASK, reply=BAD, mode="enforce")
    out = done.json["hookSpecificOutput"]
    assert out["permissionDecision"] == "deny"
    assert out["permissionDecisionReason"].startswith("ask-format:")


def test_enforce_only_warns_for_a_soft_finding(tmp_path):
    done = run(tmp_path, "pre-tool", BASH_ASK, reply=SOFT, mode="enforce")
    out = done.json["hookSpecificOutput"]
    assert "permissionDecision" not in out
    assert out["additionalContext"].startswith("ask-format:")


def test_warn_prints_a_context_for_a_soft_finding(tmp_path):
    done = run(tmp_path, "pre-tool", BASH_ASK, reply=SOFT, mode="warn")
    assert "W1" in done.json["hookSpecificOutput"]["additionalContext"]


@pytest.mark.parametrize("mode", ["log", "warn"])
def test_stop_with_a_bad_block_only_logs_in_log_and_warn(tmp_path, mode):
    done = run(tmp_path, "stop", stop_payload(MARKED), reply=BAD, mode=mode)
    assert done.out == ""
    assert done.calls == ["asks check --stdin --source stop"]
    assert done.log[0]["event"] == "stop" and done.log[0]["result"] == "invalid"


def test_stop_with_a_bad_block_in_off_mode_does_nothing(tmp_path):
    done = run(tmp_path, "stop", stop_payload(MARKED), reply=BAD, mode="off")
    assert done.out == "" and not done.called and done.log == []


def test_enforce_blocks_a_stop_with_a_hard_finding_once(tmp_path):
    done = run(tmp_path, "stop", stop_payload(MARKED), reply=BAD, mode="enforce")
    assert done.json["decision"] == "block"
    assert done.json["reason"].startswith("ask-format:")


@pytest.mark.parametrize("mode", ["off", "log", "warn", "enforce"])
def test_a_stop_with_stop_hook_active_true_and_a_bad_block_never_blocks_in_any_mode(
    tmp_path, mode
):
    done = run(
        tmp_path, "stop", stop_payload(MARKED, active=True), reply=BAD, mode=mode
    )
    assert done.out == ""
    if mode == "off":
        assert not done.called and done.log == []
    else:  # the flag never skips the check in off-free modes: the ask is still checked and logged
        assert done.calls == ["asks check --stdin --source stop"]
        assert done.log[0]["result"] == "invalid"


@pytest.mark.parametrize("mode", ["off", "log", "warn", "enforce"])
def test_stop_with_a_good_block_prints_nothing(tmp_path, mode):
    done = run(tmp_path, "stop", stop_payload(MARKED), reply=GOOD, mode=mode)
    assert done.out == ""
    assert done.called is (mode != "off")


@pytest.mark.parametrize("mode", ["log", "warn", "enforce"])
@pytest.mark.parametrize("active", [False, True])
def test_subagent_stop_never_blocks(tmp_path, mode, active):
    payload = {
        "hook_event_name": "SubagentStop",
        "session_id": "sess-1",
        "agent_type": "general-purpose",
        "stop_hook_active": active,
        "last_assistant_message": MARKED,
    }
    done = run(tmp_path, "subagent-stop", payload, reply=BAD, mode=mode)
    assert done.out == ""
    assert done.calls == ["asks check --stdin --source subagent-stop"]
    assert done.log[0]["agent_type"] == "general-purpose"


def test_a_helper_stop_without_a_marker_is_not_checked(tmp_path):
    payload = {
        "hook_event_name": "SubagentStop",
        "session_id": "sess-1",
        "agent_type": "general-purpose",
        "last_assistant_message": "Done. Should I carry on? Which one do you want?",
    }
    done = run(tmp_path, "subagent-stop", payload, reply=BAD, mode="warn")
    assert not done.called and done.out == "" and done.log == []


# --- the cheap filter and the unmarked heuristic ---------------------------------------------------


def test_a_stop_with_no_marker_never_starts_the_stub(tmp_path):
    done = run(tmp_path, "stop", stop_payload("All done, nothing to ask."), reply=BAD)
    assert not done.called and done.out == "" and done.log == []


def test_the_unmarked_heuristic_writes_a_log_line_only(tmp_path):
    text = (
        "I changed two files.\n\nShould I merge it now, or do you want a review first?"
    )
    done = run(tmp_path, "stop", stop_payload(text), reply=BAD, mode="enforce")
    assert done.out == "" and not done.called
    assert len(done.log) == 1
    row = done.log[0]
    assert row["result"] == "heuristic" and row["findings"] == []
    assert row["first_line"] == "Should I merge it now, or do you want a review first?"


@pytest.mark.parametrize(
    "text",
    [
        "Is this fine?",
        "Done.\nWhich file did I change?\nNothing else.\nAll good.\nBye.",
        "should I carry on",
    ],
)
def test_the_heuristic_needs_a_question_mark_and_a_keyword_in_the_last_three_lines(
    tmp_path, text
):
    done = run(tmp_path, "stop", stop_payload(text))
    assert done.log == []


def test_a_normal_tool_call_is_filtered_before_jq_and_the_stub(tmp_path):
    payload = tool_payload("Bash", {"command": "ls -la"})
    done = run(tmp_path, "pre-tool", payload, reply=BAD, jq=False)
    assert done.out == "" and not done.called and done.log == []


def test_a_bash_call_without_orchestration_ask_is_never_checked_even_with_a_marker_text(
    tmp_path,
):
    payload = tool_payload("Bash", {"command": "echo 'DECISION NEEDED: x'"})
    done = run(tmp_path, "pre-tool", payload, reply=BAD)
    assert not done.called and done.out == "" and done.log == []


def test_an_orchestration_command_that_is_not_an_ask_is_not_checked(tmp_path):
    payload = tool_payload("Bash", {"command": "orca orchestration worker-list --json"})
    done = run(tmp_path, "pre-tool", payload, reply=BAD)
    assert not done.called


# --- the tools --------------------------------------------------------------------------------------


def test_bash_orchestration_ask_good_and_bad(tmp_path):
    good = run(tmp_path / "g", "pre-tool", BASH_ASK, reply=GOOD)
    assert good.out == "" and good.stub_stdin == ORCA_ASK
    bad = run(tmp_path / "b", "pre-tool", BASH_ASK, reply=BAD)
    assert "ask-format:" in bad.json["hookSpecificOutput"]["additionalContext"]


def test_a_command_with_command_substitution_is_passed_as_text_and_never_run(tmp_path):
    canary = tmp_path / "canary"
    command = f'orca orchestration ask --question "$(touch {canary})"'
    done = run(
        tmp_path, "pre-tool", tool_payload("Bash", {"command": command}), reply=BAD
    )
    assert not canary.exists()
    assert done.stub_stdin == command


def test_ask_user_question_with_an_option_lacking_a_description(tmp_path):
    questions = {
        "questions": [
            {
                "question": "Push the merge now?",
                "header": "Push",
                "multiSelect": False,
                "options": [{"label": "Yes"}, {"label": "No", "description": "stay"}],
            }
        ]
    }
    done = run(
        tmp_path, "pre-tool", tool_payload("AskUserQuestion", questions), reply=BAD
    )
    assert done.calls == ["asks check --stdin --source ask-user"]
    assert json.loads(done.stub_stdin) == questions
    assert "ask-format:" in done.json["hookSpecificOutput"]["additionalContext"]


def test_ask_user_question_with_two_questions_passes_both_to_the_check(tmp_path):
    two = {
        "questions": [
            {
                "question": f"Question {n}?",
                "header": "H",
                "multiSelect": False,
                "options": [],
            }
            for n in (1, 2)
        ]
    }
    done = run(tmp_path, "pre-tool", tool_payload("AskUserQuestion", two), reply=BAD)
    assert len(json.loads(done.stub_stdin)["questions"]) == 2


@pytest.mark.parametrize(
    "content",
    [
        "\ufeff---\nask_format: 1\n---\n\n## In plain words\n\n" + FILE_BLOCK,
        "---\nask_format: 2\n---\n\n## In plain words\n\n" + FILE_BLOCK,
        "---\nask_format: 1\n---\n\n" + FILE_BLOCK,
    ],
    ids=["after-a-byte-order-mark", "unknown-version", "no-plain-words-section"],
)
def test_write_with_the_opt_in_is_checked_as_a_write(tmp_path, content):
    payload = tool_payload(
        "Write", {"file_path": "/work/holds/hold.md", "content": content}
    )
    done = run(tmp_path, "pre-tool", payload, reply=BAD)
    assert done.calls == ["asks check --stdin --source write"]
    sent = json.loads(done.stub_stdin)
    assert sent == {"file_path": "/work/holds/hold.md", "content": content}
    assert "ask-format:" in done.json["hookSpecificOutput"]["additionalContext"]


def test_a_write_without_the_opt_in_or_a_marker_is_not_checked(tmp_path):
    payload = tool_payload(
        "Write", {"file_path": "/work/notes.md", "content": "# notes\n"}
    )
    done = run(tmp_path, "pre-tool", payload, reply=BAD)
    assert not done.called and done.out == ""


def test_edit_with_a_unique_old_string_is_checked_as_an_edit(tmp_path):
    edit = {
        "file_path": "/work/holds/hold.md",
        "old_string": "PLACEHOLDER",
        "new_string": "---\nask_format: 1\n---\n" + FILE_BLOCK,
    }
    done = run(tmp_path, "pre-tool", tool_payload("Edit", edit), reply=BAD)
    assert done.calls == ["asks check --stdin --source edit"]
    # no working directory in the payload: the root is empty, so the check opens no file
    assert json.loads(done.stub_stdin) == {**edit, "root": ""}
    assert "ask-format:" in done.json["hookSpecificOutput"]["additionalContext"]


def test_a_field_only_edit_of_an_existing_ask_file_is_checked(tmp_path):
    target = tmp_path / "hold.md"
    target.write_text("---\nask_format: 1\n---\n\n" + FILE_BLOCK)
    edit = {
        "file_path": str(target),
        "old_string": "open-decision",
        "new_string": "invalid",
    }
    payload = {**tool_payload("Edit", edit), "cwd": str(tmp_path)}
    done = run(tmp_path, "pre-tool", payload, reply=BAD)
    assert done.calls == ["asks check --stdin --source edit"]
    # the session's working directory goes to the check as the root the target must lie in
    assert json.loads(done.stub_stdin) == {**edit, "root": str(tmp_path)}


def test_a_field_only_edit_is_probed_when_the_working_directory_is_the_filesystem_root(
    tmp_path,
):
    target = tmp_path / "hold.md"
    target.write_text("---\nask_format: 1\n---\n\n" + FILE_BLOCK)
    edit = {"file_path": str(target), "old_string": "fact", "new_string": "x"}
    payload = {**tool_payload("Edit", edit), "cwd": "/"}
    done = run(tmp_path, "pre-tool", payload, reply=BAD)
    assert done.calls == ["asks check --stdin --source edit"]


def test_a_field_only_edit_outside_the_working_directory_is_not_probed(tmp_path):
    work = tmp_path / "work"
    work.mkdir()
    target = tmp_path / "outside.md"
    target.write_text("---\nask_format: 1\n---\n\n" + FILE_BLOCK)
    edit = {"file_path": str(target), "old_string": "fact", "new_string": "x"}
    payload = {**tool_payload("Edit", edit), "cwd": str(work)}
    done = run(tmp_path, "pre-tool", payload, reply=BAD)
    assert not done.called and done.out == "" and done.log == []


def test_a_field_only_edit_without_a_working_directory_is_not_probed(tmp_path):
    target = tmp_path / "hold.md"
    target.write_text("---\nask_format: 1\n---\n\n" + FILE_BLOCK)
    edit = {"file_path": str(target), "old_string": "fact", "new_string": "x"}
    done = run(tmp_path, "pre-tool", tool_payload("Edit", edit), reply=BAD)
    assert not done.called and done.out == "" and done.log == []


def test_an_edit_of_a_file_that_is_not_an_ask_file_is_not_checked(tmp_path):
    target = tmp_path / "notes.md"
    target.write_text("# notes\n")
    edit = {"file_path": str(target), "old_string": "notes", "new_string": "n"}
    done = run(tmp_path, "pre-tool", tool_payload("Edit", edit), reply=BAD)
    assert not done.called and done.out == "" and done.log == []


def test_an_edit_without_jq_is_not_checked_and_not_logged(tmp_path):
    target = tmp_path / "hold.md"
    target.write_text("---\nask_format: 1\n---\n\n" + FILE_BLOCK)
    edit = {"file_path": str(target), "old_string": "fact", "new_string": "x"}
    done = run(tmp_path, "pre-tool", tool_payload("Edit", edit), reply=BAD, jq=False)
    assert not done.called and done.out == "" and done.log == []


def test_edit_with_an_ambiguous_old_string_is_unavailable_and_prints_nothing(tmp_path):
    edit = {
        "file_path": "/work/holds/hold.md",
        "old_string": "x",
        "new_string": "ask_format: 1\n" + FILE_BLOCK,
    }
    done = run(tmp_path, "pre-tool", tool_payload("Edit", edit), reply=UNAVAILABLE)
    assert done.out == ""
    assert done.log[0]["result"] == "unavailable"


# --- fail open and the log ---------------------------------------------------------------------------


def test_with_superclaude_absent_from_the_path_it_exits_0_and_logs_unavailable(
    tmp_path,
):
    done = run(tmp_path, "pre-tool", BASH_ASK, reply=BAD, stub=False, mode="enforce")
    assert done.out == ""
    assert [row["result"] for row in done.log] == ["unavailable"]


def test_a_non_zero_exit_of_the_check_is_unavailable(tmp_path):
    done = run(tmp_path, "pre-tool", BASH_ASK, reply=BAD, stub_rc=3, mode="enforce")
    assert done.out == "" and done.log[0]["result"] == "unavailable"


def test_an_unusable_answer_of_the_check_is_unavailable(tmp_path):
    done = run(tmp_path, "pre-tool", BASH_ASK, reply={"nothing": 1}, mode="enforce")
    assert done.out == "" and done.log[0]["result"] == "unavailable"


def test_without_jq_it_logs_unavailable_by_hand_and_prints_nothing(tmp_path):
    done = run(tmp_path, "pre-tool", BASH_ASK, reply=BAD, jq=False, mode="enforce")
    assert done.out == "" and not done.called
    (row,) = done.log
    assert row["result"] == "unavailable" and row["event"] == "pre-tool"
    assert row["mode"] == "enforce"


def test_an_unreadable_payload_is_unavailable(tmp_path):
    done = run(tmp_path, "pre-tool", b"DECISION NEEDED: not json", reply=BAD)
    assert done.out == "" and not done.called
    assert done.log[0]["result"] == "unavailable"


def test_a_payload_that_is_not_an_object_is_unavailable(tmp_path):
    done = run(tmp_path, "pre-tool", b'["DECISION NEEDED:"]', reply=BAD)
    assert done.log[0]["result"] == "unavailable"


def test_the_event_comes_from_the_payload_when_no_argument_is_given(tmp_path):
    done = run(tmp_path, None, stop_payload(MARKED), reply=BAD)
    assert done.calls == ["asks check --stdin --source stop"]
    done = run(
        tmp_path / "x", None, tool_payload("Bash", {"command": ORCA_ASK}), reply=BAD
    )
    assert done.calls == ["asks check --stdin --source bash"]


def test_an_unknown_event_exits_quietly(tmp_path):
    done = run(tmp_path, "nonsense", BASH_ASK, reply=BAD)
    assert done.out == "" and not done.called and done.log == []


def test_the_log_line_holds_only_ids_and_a_first_line_of_at_most_120_characters(
    tmp_path,
):
    long_first = "DECISION NEEDED: " + "word " * 80
    reply = {**BAD, "first_line": long_first}
    payload = {**tool_payload("Bash", {"command": ORCA_ASK}), "agent_type": "helper"}
    done = run(tmp_path, "pre-tool", payload, reply=reply)
    (row,) = done.log
    assert set(row) == {
        "ts",
        "event",
        "session_id",
        "agent_type",
        "mode",
        "result",
        "findings",
        "first_line",
    }
    assert row["findings"] == ["T1"]
    assert len(row["first_line"]) <= 120
    assert row["session_id"] == "sess-1" and row["agent_type"] == "helper"
    assert row["event"] == "pre-tool" and row["result"] == "invalid"
    raw = (done.home / ".claude/state/ask-check/log.jsonl").read_text()
    assert "Failed checks" not in raw and "Category line" not in raw
    assert re.fullmatch(r"\d{4}-\d\d-\d\dT\d\d:\d\d:\d\dZ", row["ts"])


def test_a_log_over_one_mebibyte_is_renamed_before_the_next_line(tmp_path):
    state = ".claude/state/ask-check/log.jsonl"
    done = run(
        tmp_path, "pre-tool", BASH_ASK, reply=BAD, home_files={state: "x" * 1_048_577}
    )
    old = done.home / ".claude/state/ask-check/log.jsonl.1"
    assert old.exists() and old.stat().st_size == 1_048_577
    assert len(done.log) == 1


def test_a_log_at_the_limit_is_not_renamed(tmp_path):
    line = json.dumps({"keep": "yes"})
    path = ".claude/state/ask-check/log.jsonl"
    done = run(
        tmp_path, "pre-tool", BASH_ASK, reply=BAD, home_files={path: line + "\n"}
    )
    assert not (done.home / ".claude/state/ask-check/log.jsonl.1").exists()
    assert len(done.log) == 2


def test_a_symlinked_log_is_never_written(tmp_path):
    home = tmp_path / "home"
    state = home / ".claude/state/ask-check"
    state.mkdir(parents=True)
    target = tmp_path / "target.jsonl"
    target.write_text("")
    (state / "log.jsonl").symlink_to(target)
    done = run(tmp_path, "pre-tool", BASH_ASK, reply=BAD)
    assert target.read_text() == "" and done.out != ""


# --- which Bash commands reach the checker (issue 1775, part 07; formerly 1822) ----------------------


@pytest.mark.parametrize(
    "command",
    ["orca orchestration task-list --json", "orca orchestration task-create --title x"],
)
def test_a_plain_task_command_starts_no_checker(tmp_path, command):
    payload = tool_payload("Bash", {"command": command})
    done = run(tmp_path, "pre-tool", payload, reply=BAD)
    assert not done.called and done.out == "" and done.log == []


def test_a_question_flag_without_the_word_ask_in_the_command_is_checked(tmp_path):
    payload = tool_payload(
        "Bash",
        {
            "command": "orca orchestration check --question x",
            "description": "list tasks",
        },
    )
    done = run(tmp_path, "pre-tool", payload, reply=BAD)
    assert done.called


@pytest.mark.parametrize(
    "command",
    [
        # no quote, no backslash and no --question: only the word ask can start the checker
        "orca orchestration ask",
        "orca orchestration\task",
        "orca orchestration\nask",
        "orca orchestration 'ask' --question x",
        "orca orchestration task-show --question x",
        "orca orchestration task-show --ques\"tion\" 'x'",
        # a real backslash and no quote: only the backslash can start the checker
        "orca orchestration task-show --ques\\tion x",
    ],
)
def test_a_command_that_may_hold_a_question_reaches_the_checker(tmp_path, command):
    payload = tool_payload("Bash", {"command": command})
    done = run(tmp_path, "pre-tool", payload, reply=BAD)
    assert done.called


@pytest.mark.parametrize("command", [ORCA_ASK, "echo start\n" + ORCA_ASK])
def test_an_orchestration_ask_keeps_its_printed_result(tmp_path, command):
    payload = tool_payload("Bash", {"command": command})
    good = run(tmp_path / "g", "pre-tool", payload, reply=GOOD)
    assert good.called and good.out == ""
    bad = run(tmp_path / "b", "pre-tool", payload, reply=BAD)
    assert "ask-format:" in bad.json["hookSpecificOutput"]["additionalContext"]
