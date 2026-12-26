"""The ``/sc:handoff`` command file (issues 1399 and 1402)."""

from __future__ import annotations

import re
from pathlib import Path

from superclaude.cli.install_commands import list_available_commands

ROOT = Path(__file__).resolve().parents[2]
COMMAND = ROOT / "src/superclaude/commands/handoff.md"


def text() -> str:
    return COMMAND.read_text(encoding="utf-8")


def section(name: str) -> str:
    body = text()
    start = body.index(f"\n## {name}\n") + len(f"\n## {name}\n")
    nxt = re.search(r"\n## ", body[start:])
    return body[start : start + nxt.start()] if nxt else body[start:]


def test_the_file_opens_with_frontmatter_and_the_name_is_the_file_name():
    body = text()
    assert body.startswith("---\n")
    head = body.split("\n---\n", 1)[0]
    keys = dict(line.split(":", 1) for line in head.splitlines()[1:] if ":" in line)
    assert keys["name"].strip() == "handoff" == COMMAND.stem
    for key in ("description", "category", "complexity"):
        assert keys[key].strip()


def test_the_prompt_section_has_at_most_three_non_blank_lines():
    lines = [ln for ln in section("Prompt").splitlines() if ln.strip()]
    assert 1 <= len(lines) <= 3


def test_the_command_names_the_session_log_the_output_and_the_credential_rule():
    body = text()
    assert "/sc:handoff <session-log-path> [--output <file>]" in body
    assert "session log" in body
    assert ".dev/handoffs/<log file name>.md" in body
    prompt = section("Prompt")
    assert "Never copy a token, password, key or credential" in prompt
    assert "State only what the log shows" in prompt
    for needed in (
        "goal and current status",
        "decisions made",
        "files and branches",
        "commands and tests",
        "open problems",
        "next steps",
    ):
        assert needed in prompt


def test_the_command_activates_the_skill_and_has_no_unattended_mode():
    body = text()
    assert "## Activation" in body
    assert "Skill sc:handoff-protocol" in section("Activation")
    assert "## Unattended mode" not in body


def test_the_prompt_is_the_three_lines_that_keep_the_log_out_of_the_session():
    lines = [ln for ln in section("Prompt").splitlines() if ln.strip()]
    assert lines == [
        "Do not open or read the session log yourself: follow the Activation section, "
        "which hands the log to the handoff skill and its helper program, and relay "
        "only the result line it prints.",
        "The handoff document it writes for the agent that will resume this work "
        "holds, concisely and in order of importance: the goal and current status, "
        "the decisions made and why, the files and branches touched, the commands and "
        "tests run with their results, the open problems, and the exact next steps.",
        "State only what the log shows. Never copy a token, password, key or "
        "credential into the document: name where one is used, never its value.",
    ]


def test_the_boundaries_name_the_run_folder():
    assert "`.handoff-runs/`" in section("Boundaries")


def test_no_source_tree_path_is_named():
    assert "src/superclaude/" not in text()


def test_the_install_listing_sees_the_command():
    assert "handoff" in list_available_commands()
