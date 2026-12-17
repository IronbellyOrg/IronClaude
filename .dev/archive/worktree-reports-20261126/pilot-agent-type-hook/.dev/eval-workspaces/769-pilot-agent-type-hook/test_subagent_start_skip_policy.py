"""Test matrix for the proposed freshness-subagent-start.sh (skip the duplicate policy copy).

Runs the script at HOOK (default: freshness-subagent-start.new.sh next to this file)
as a subprocess with a throwaway HOME. Payloads use the shape recorded from a live
Claude Code 2.1.332 session (raw/subagent-start-payloads.jsonl).
"""

from __future__ import annotations

import json
import os
import subprocess
from pathlib import Path

import pytest

HERE = Path(__file__).resolve().parent
HOOK = Path(os.environ.get("HOOK_UNDER_TEST", HERE / "freshness-subagent-start.new.sh"))
REPO_ROOT = HERE.parents[2]
POLICY = REPO_ROOT / "src/superclaude/core/BASH_INSPECTION_POLICY.md"
IMPORT_LINE = "@BASH_INSPECTION_POLICY.md"


def _payload(agent_type, session="sess-1"):
    p = {
        "session_id": session,
        "transcript_path": "/tmp/t.jsonl",
        "cwd": "/tmp",
        "prompt_id": "p",
        "agent_id": "a1",
        "hook_event_name": "SubagentStart",
    }
    if agent_type is not ...:
        p["agent_type"] = agent_type
    return json.dumps(p)


def _home(tmp_path, *, import_line=True, policy=True, claude_md=None, agents=None):
    claude = tmp_path / ".claude"
    (claude / "agents").mkdir(parents=True)
    if policy:
        (claude / POLICY.name).write_text(POLICY.read_text(encoding="utf-8"))
    if claude_md is None:
        claude_md = f"# User rules\n\n{IMPORT_LINE}\n\nMore text\n" if import_line else "# User rules\n"
    (claude / "CLAUDE.md").write_text(claude_md)
    for name, text in (agents or {}).items():
        (claude / "agents" / f"{name}.md").write_text(text)
    return tmp_path


def _run(home, payload):
    env = {**os.environ, "HOME": str(home)}
    r = subprocess.run(["bash", str(HOOK)], input=payload, text=True, capture_output=True,
                       env=env, timeout=60, check=False)  # generous: shared hosts can be heavily loaded
    assert r.returncode == 0, r.stderr
    return r


def _is_full_copy(r):
    out = json.loads(r.stdout)["hookSpecificOutput"]
    assert out["hookEventName"] == "SubagentStart"
    assert out["additionalContext"] == POLICY.read_text(encoding="utf-8")
    return True


def _counter(home, session="sess-1"):
    return (home / ".claude/state/bg-agents" / f"{session}.txt").read_text().strip()


AGENT_PLAIN = "---\nname: x\ntools: Read\n---\n\nBody\n"
AGENT_OMIT = "---\nname: x\nomitClaudeMd: true\ntools: Read\n---\n\nBody\n"


def test_general_purpose_with_import_prints_nothing(tmp_path):
    h = _home(tmp_path)
    r = _run(h, _payload("general-purpose"))
    assert r.stdout == ""
    assert _counter(h) == "1"  # counter still increments


def test_general_purpose_without_import_prints_full_copy(tmp_path):
    h = _home(tmp_path, import_line=False)
    assert _is_full_copy(_run(h, _payload("general-purpose")))


def test_general_purpose_without_claude_md_prints_full_copy(tmp_path):
    h = _home(tmp_path)
    (h / ".claude/CLAUDE.md").unlink()
    assert _is_full_copy(_run(h, _payload("general-purpose")))


def test_import_only_inside_a_sentence_does_not_count(tmp_path):
    h = _home(tmp_path, claude_md=f"see {IMPORT_LINE} for details\n")
    assert _is_full_copy(_run(h, _payload("general-purpose")))


def test_custom_agent_listed_without_omit_prints_nothing(tmp_path):
    h = _home(tmp_path, agents={"confidence-calibrator": AGENT_PLAIN})
    assert _run(h, _payload("confidence-calibrator")).stdout == ""


def test_omit_claude_md_true_prints_full_copy(tmp_path):
    h = _home(tmp_path, agents={"audit-scanner": AGENT_OMIT})
    assert _is_full_copy(_run(h, _payload("audit-scanner")))


@pytest.mark.parametrize("value", ["false", "False-ish", '"true"', "yes", ""])
def test_omit_claude_md_values(tmp_path, value):
    text = f"---\nname: x\nomitClaudeMd: {value}\n---\nBody\n"
    h = _home(tmp_path, agents={"x": text})
    r = _run(h, _payload("x"))
    if value == "false":
        assert r.stdout == ""
    else:  # anything but a plain false is a doubt: keep the copy
        assert _is_full_copy(r)


def test_omit_text_in_body_is_ignored(tmp_path):
    text = "---\nname: x\n---\n\nomitClaudeMd: true is documented here\n"
    h = _home(tmp_path, agents={"x": text})
    assert _run(h, _payload("x")).stdout == ""


def test_agent_file_without_frontmatter_prints_full_copy(tmp_path):
    h = _home(tmp_path, agents={"x": "No frontmatter here\n"})
    assert _is_full_copy(_run(h, _payload("x")))


def test_unclosed_frontmatter_prints_full_copy(tmp_path):
    h = _home(tmp_path, agents={"x": "---\nname: x\n"})
    assert _is_full_copy(_run(h, _payload("x")))


@pytest.mark.parametrize("builtin", ["Explore", "Plan"])
def test_explore_and_plan_keep_the_copy_even_with_agent_file(tmp_path, builtin):
    h = _home(tmp_path, agents={builtin: AGENT_PLAIN})
    assert _is_full_copy(_run(h, _payload(builtin)))


def test_unknown_type_prints_full_copy(tmp_path):
    h = _home(tmp_path)
    assert _is_full_copy(_run(h, _payload("no-such-agent")))


@pytest.mark.parametrize("odd", ["", None, 7, ["general-purpose"], "../CLAUDE", "a/b", ".hidden", "plug:rev", "a b"])
def test_odd_agent_type_prints_full_copy(tmp_path, odd):
    h = _home(tmp_path, agents={"hidden": AGENT_PLAIN})
    assert _is_full_copy(_run(h, _payload(odd)))


def test_missing_agent_type_prints_full_copy(tmp_path):
    h = _home(tmp_path)
    assert _is_full_copy(_run(h, _payload(...)))


@pytest.mark.parametrize("bad", ["not json", "", "[]", "null", '"general-purpose"'])
def test_malformed_or_non_object_input_prints_full_copy(tmp_path, bad):
    h = _home(tmp_path)
    assert _is_full_copy(_run(h, bad))
    assert _counter(h, "unknown") == "1"


def test_missing_policy_file_fails_open_silently(tmp_path):
    h = _home(tmp_path, policy=False)
    r = _run(h, _payload("general-purpose"))
    assert r.stdout == ""
    assert _counter(h) == "1"


def test_counter_increments_on_every_call(tmp_path):
    h = _home(tmp_path)
    for _ in range(3):
        _run(h, _payload("general-purpose"))
    assert _counter(h) == "3"


# Real payloads recorded from a live session: the types arrive as written below.
RECORDED = HERE / "raw/subagent-start-payloads.jsonl"


@pytest.mark.skipif(not RECORDED.exists(), reason="no recorded payloads")
def test_recorded_live_payloads(tmp_path):
    agents = {"confidence-calibrator": AGENT_PLAIN, "rf-qa": AGENT_PLAIN, "Explore": AGENT_PLAIN, "Plan": AGENT_PLAIN}
    h = _home(tmp_path, agents=agents)
    seen = {}
    for line in RECORDED.read_text().splitlines():
        p = json.loads(line)
        seen[p["agent_type"]] = _run(h, line).stdout != ""
    assert seen == {
        "general-purpose": False,
        "confidence-calibrator": False,
        "rf-qa": False,
        "Explore": True,
        "Plan": True,
    }
