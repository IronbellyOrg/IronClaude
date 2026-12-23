"""Runtime tests for SubagentStart policy injection."""

from __future__ import annotations

import json
import os
import shutil
import subprocess
import time
from pathlib import Path

import pytest

REPO_ROOT = Path(__file__).resolve().parents[2]
HOOK = REPO_ROOT / "src/superclaude/hooks/scripts/freshness-subagent-start.sh"
POLICY = REPO_ROOT / "src/superclaude/core/BASH_INSPECTION_POLICY.md"


def _install_policy(home: Path) -> None:
    claude_dir = home / ".claude"
    claude_dir.mkdir(parents=True, exist_ok=True)
    (claude_dir / POLICY.name).write_text(POLICY.read_text(encoding="utf-8"))


def _run_hook(home: Path, payload: str) -> subprocess.CompletedProcess[str]:
    env = os.environ.copy()
    env["HOME"] = str(home)
    return subprocess.run(
        ["bash", str(HOOK)],
        input=payload,
        text=True,
        capture_output=True,
        env=env,
        cwd=home,  # the repo's own .claude/agents must not leak into the project lookup
        timeout=20,  # a loaded CI runner can take over 2 s; the lock test asserts its own bound
        check=False,
    )


def test_subagent_start_injects_policy_and_increments_counter(tmp_path):
    _install_policy(tmp_path)
    result = _run_hook(tmp_path, json.dumps({"session_id": "sess-1"}))

    assert result.returncode == 0
    output = json.loads(result.stdout)
    hook_output = output["hookSpecificOutput"]
    assert hook_output["hookEventName"] == "SubagentStart"
    assert hook_output["additionalContext"] == POLICY.read_text(encoding="utf-8")
    counter = tmp_path / ".claude/state/bg-agents/sess-1.txt"
    assert counter.read_text().strip() == "1"


def test_subagent_start_missing_policy_fails_open(tmp_path):
    result = _run_hook(tmp_path, json.dumps({"session_id": "sess-2"}))

    assert result.returncode == 0
    assert result.stdout == ""
    counter = tmp_path / ".claude/state/bg-agents/sess-2.txt"
    assert counter.read_text().strip() == "1"


def test_subagent_start_malformed_input_still_fails_open(tmp_path):
    _install_policy(tmp_path)
    result = _run_hook(tmp_path, "{not-json")

    assert result.returncode == 0
    output = json.loads(result.stdout)
    assert output["hookSpecificOutput"]["hookEventName"] == "SubagentStart"
    counter = tmp_path / ".claude/state/bg-agents/unknown.txt"
    assert counter.read_text().strip() == "1"


@pytest.mark.skipif(shutil.which("flock") is None, reason="flock utility unavailable")
def test_subagent_start_lock_contention_is_bounded(tmp_path):
    fcntl = pytest.importorskip("fcntl")
    _install_policy(tmp_path)
    lock_path = tmp_path / ".claude/state/bg-agents/sess-lock.txt.lock"
    lock_path.parent.mkdir(parents=True, exist_ok=True)

    with lock_path.open("w") as lock_file:
        fcntl.flock(lock_file, fcntl.LOCK_EX | fcntl.LOCK_NB)
        started = time.monotonic()
        result = _run_hook(tmp_path, json.dumps({"session_id": "sess-lock"}))
        elapsed = time.monotonic() - started

    assert result.returncode == 0
    assert elapsed < 1
    output = json.loads(result.stdout)
    assert output["hookSpecificOutput"]["hookEventName"] == "SubagentStart"


def test_subagent_start_registration_is_synchronous_without_bash_counter():
    hooks_path = REPO_ROOT / "src/superclaude/hooks/hooks.json"
    hooks = json.loads(hooks_path.read_text(encoding="utf-8"))["hooks"]

    subagent_hook = next(
        hook
        for registration in hooks["SubagentStart"]
        for hook in registration["hooks"]
        if hook["command"] == "~/.claude/hooks/freshness-subagent-start.sh"
    )
    assert "async" not in subagent_hook
    # No Bash counter hook: only the UV-only gate, the Orca worktree agent gate,
    # the detached-background gate (issue 1599) and the per-job identity adapter
    # are registered for Bash. Any other Bash PreToolUse hook must be added here
    # on purpose.
    bash_commands = {
        hook["command"]
        for registration in hooks.get("PreToolUse", [])
        if registration.get("matcher") == "Bash"
        for hook in registration["hooks"]
    }
    assert bash_commands == {
        "~/.claude/hooks/block-bare-python.sh",
        "~/.claude/hooks/require-orca-worktree-agent.sh",
        "~/.claude/hooks/block-detached-background.sh",
        "~/.claude/hooks/launch-job-identity.sh",
    }


# --- skip rule (issue 769): no second policy copy when CLAUDE.md already carries it ---

_IMPORT = "@BASH_INSPECTION_POLICY.md\n"
_MISSING = object()
_PLAIN_AGENT = "---\nname: my-agent\ndescription: x\n---\n\nbody\n"


def _home(tmp_path, *, claude_md=_IMPORT, agents=None, policy=True):
    claude_dir = tmp_path / ".claude"
    claude_dir.mkdir(parents=True, exist_ok=True)
    if policy:
        _install_policy(tmp_path)
    if claude_md is not None:
        (claude_dir / "CLAUDE.md").write_text(claude_md)
    for name, text in (agents or {}).items():
        (claude_dir / "agents").mkdir(parents=True, exist_ok=True)
        (claude_dir / "agents" / f"{name}.md").write_text(text)
    return tmp_path


def _payload(agent_type, session="s", cwd=None):
    data = {"session_id": session}
    if agent_type is not _MISSING:
        data["agent_type"] = agent_type
    if cwd is not None:
        data["cwd"] = str(cwd)
    return json.dumps(data)


def _assert_outcome(result, home, *, full, session="s"):
    assert result.returncode == 0
    if full:
        context = json.loads(result.stdout)["hookSpecificOutput"]["additionalContext"]
        assert context == POLICY.read_text(encoding="utf-8")
    else:
        assert result.stdout == ""
    assert (home / f".claude/state/bg-agents/{session}.txt").read_text().strip() == "1"


def _agent_with(line):
    return f"---\nname: my-agent\n{line}\n---\n\nbody\n"


_SKIP_CASES = [
    pytest.param("general-purpose", _IMPORT, {}, id="general-purpose-with-import"),
    pytest.param("my-agent", _IMPORT, {"my-agent": _PLAIN_AGENT}, id="custom-no-omit"),
    pytest.param(
        "my-agent",
        _IMPORT,
        {"my-agent": _agent_with("omitClaudeMd: false")},
        id="custom-omit-false",
    ),
    pytest.param(
        "my-agent",
        _IMPORT,
        {"my-agent": "---\nname: my-agent\n---\n\nomitClaudeMd: true\n"},
        id="omit-text-only-in-body",
    ),
]

_FULL_COPY_CASES = [
    pytest.param("general-purpose", None, {}, id="gp-no-claude-md"),
    pytest.param("general-purpose", "# notes\n", {}, id="gp-claude-md-without-import"),
    pytest.param(
        "general-purpose",
        "see @BASH_INSPECTION_POLICY.md for details\n",
        {},
        id="gp-import-inside-sentence",
    ),
    pytest.param(
        "my-agent",
        _IMPORT,
        {"my-agent": _agent_with("omitClaudeMd: true")},
        id="custom-omit-true",
    ),
    pytest.param(
        "my-agent",
        _IMPORT,
        {"my-agent": _agent_with("omitClaudeMd: yes")},
        id="custom-omit-yes",
    ),
    pytest.param(
        "my-agent",
        _IMPORT,
        {"my-agent": _agent_with("omitClaudeMd:")},
        id="custom-omit-empty",
    ),
    pytest.param(
        "my-agent",
        _IMPORT,
        {"my-agent": "---\n  name: my-agent\n  omitClaudeMd: true\n---\n\nbody\n"},
        id="custom-omit-indented",
    ),
    pytest.param(
        "my-agent",
        _IMPORT,
        {"my-agent": '---\nname: my-agent\n"omitClaudeMd": true\n---\n\nbody\n'},
        id="custom-omit-quoted-key",
    ),
    pytest.param(
        "my-agent",
        _IMPORT,
        {"my-agent": _agent_with("omitclaudemd: true")},
        id="custom-omit-lowercase-key",
    ),
    pytest.param(
        "my-agent",
        _IMPORT,
        {"my-agent": _agent_with("{omitClaudeMd: true}")},
        id="custom-omit-flow-style",
    ),
    pytest.param(
        "general-purpose",
        _IMPORT,
        {"general-purpose": _agent_with("omitClaudeMd: true")},
        id="gp-agent-file-omits",
    ),
    pytest.param(
        "my-agent", _IMPORT, {"my-agent": "body only\n"}, id="custom-no-frontmatter"
    ),
    pytest.param(
        "my-agent",
        _IMPORT,
        {"my-agent": "---\nname: my-agent\nbody\n"},
        id="custom-unclosed-frontmatter",
    ),
    pytest.param("my-agent", _IMPORT, {}, id="custom-without-agent-file"),
    pytest.param("Explore", _IMPORT, {"Explore": _PLAIN_AGENT}, id="explore"),
    pytest.param("Plan", _IMPORT, {"Plan": _PLAIN_AGENT}, id="plan"),
]


@pytest.mark.parametrize(("agent_type", "claude_md", "agents"), _SKIP_CASES)
def test_policy_copy_is_skipped_when_claude_md_carries_it(
    tmp_path, agent_type, claude_md, agents
):
    home = _home(tmp_path, claude_md=claude_md, agents=agents)
    _assert_outcome(_run_hook(home, _payload(agent_type)), home, full=False)


@pytest.mark.parametrize(("agent_type", "claude_md", "agents"), _FULL_COPY_CASES)
def test_policy_copy_is_kept_when_the_skip_rule_does_not_hold(
    tmp_path, agent_type, claude_md, agents
):
    home = _home(tmp_path, claude_md=claude_md, agents=agents)
    _assert_outcome(_run_hook(home, _payload(agent_type)), home, full=True)


@pytest.mark.parametrize(
    "agent_type",
    [
        "",
        None,
        5,
        ["general-purpose"],
        "../CLAUDE",
        "a/b",
        ".hidden",
        "plug:rev",
        "a b",
        "general-purpose\n",
        _MISSING,
    ],
    ids=[
        "empty",
        "null",
        "number",
        "list",
        "dotdot-path",
        "slash",
        "leading-dot",
        "colon",
        "space",
        "trailing-newline",
        "missing-key",
    ],
)
def test_odd_agent_type_keeps_the_policy_copy(tmp_path, agent_type):
    home = _home(tmp_path)
    _assert_outcome(_run_hook(home, _payload(agent_type)), home, full=True)


@pytest.mark.parametrize(
    "raw",
    ["not json", "", "[]", "null", '"general-purpose"'],
    ids=["not-json", "empty", "array", "null", "string"],
)
def test_malformed_input_keeps_the_policy_copy_and_counts_as_unknown(tmp_path, raw):
    home = _home(tmp_path)
    _assert_outcome(_run_hook(home, raw), home, full=True, session="unknown")


def test_missing_policy_file_prints_nothing_but_still_counts(tmp_path):
    home = _home(tmp_path, policy=False)
    _assert_outcome(_run_hook(home, _payload("general-purpose")), home, full=False)


def test_counter_increments_on_every_call_whatever_the_hook_prints(tmp_path):
    # Counts only: it must hold for the skip and the full-copy path alike.
    home = _home(tmp_path)
    counter = home / ".claude/state/bg-agents/s.txt"
    for expected, agent_type in enumerate(["general-purpose", "Explore", "Plan"], 1):
        assert _run_hook(home, _payload(agent_type)).returncode == 0
        assert counter.read_text().strip() == str(expected)


# --- project agent files win over the global one: keep the copy (PR 1146 review) ---


def _project_agent(tmp_path, text, name="my-agent"):
    project = tmp_path / "work" / "proj"
    (project / ".claude" / "agents").mkdir(parents=True)
    (project / ".claude" / "agents" / f"{name}.md").write_text(text)
    return project


@pytest.mark.parametrize(
    "project_text",
    [_agent_with("omitClaudeMd: true"), _PLAIN_AGENT],
    ids=["project-omits", "project-plain"],
)
def test_project_agent_file_keeps_the_policy_copy(tmp_path, project_text):
    home = _home(tmp_path / "home", agents={"my-agent": _PLAIN_AGENT})
    project = _project_agent(tmp_path, project_text)
    result = _run_hook(home, _payload("my-agent", cwd=project))
    _assert_outcome(result, home, full=True)


def test_project_agent_file_in_a_parent_directory_keeps_the_policy_copy(tmp_path):
    home = _home(tmp_path / "home", agents={"my-agent": _PLAIN_AGENT})
    project = _project_agent(tmp_path, _agent_with("omitClaudeMd: true"))
    sub = project / "src" / "pkg"
    sub.mkdir(parents=True)
    _assert_outcome(_run_hook(home, _payload("my-agent", cwd=sub)), home, full=True)


def test_project_agent_file_of_another_name_does_not_block_the_skip(tmp_path):
    home = _home(tmp_path / "home", agents={"my-agent": _PLAIN_AGENT})
    project = _project_agent(tmp_path, _PLAIN_AGENT, name="other-agent")
    _assert_outcome(
        _run_hook(home, _payload("my-agent", cwd=project)), home, full=False
    )


def test_cwd_ending_in_a_newline_keeps_the_policy_copy(tmp_path):
    home = _home(tmp_path / "home", agents={"my-agent": _PLAIN_AGENT})
    project = tmp_path / "work" / "proj\n"
    (project / ".claude" / "agents").mkdir(parents=True)
    (project / ".claude" / "agents" / "my-agent.md").write_text(
        _agent_with("omitClaudeMd: true")
    )
    _assert_outcome(_run_hook(home, _payload("my-agent", cwd=project)), home, full=True)


def test_relative_cwd_keeps_the_policy_copy(tmp_path):
    home = _home(tmp_path / "home", agents={"my-agent": _PLAIN_AGENT})
    _assert_outcome(
        _run_hook(home, _payload("my-agent", cwd="work/proj")), home, full=True
    )
