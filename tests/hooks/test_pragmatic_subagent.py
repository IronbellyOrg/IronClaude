"""Runtime tests for the Pragmatic SubagentStart hook.

Claude Code keeps only a 2,000-character preview of a hook's ``additionalContext``
above 10,000 characters, so the hook must send the short helper style and not the
34,000-character full style.
"""

from __future__ import annotations

import json
import os
import shutil
import subprocess
from pathlib import Path

import pytest

from superclaude.cli.install_user_setup import install_output_styles

REPO_ROOT = Path(__file__).resolve().parents[2]
HOOK = REPO_ROOT / "src/superclaude/hooks/scripts/pragmatic-subagent.js"

pytestmark = pytest.mark.skipif(
    shutil.which("node") is None, reason="node is not installed; the hook needs node"
)

# The paragraph that was tested with tier-2 helpers (706 characters).
TESTED_PARAGRAPH = (
    "Files you are told to save are tool inputs, not reports.\n"
    "\n"
    "When your task tells you to save a file (a review, an analysis, notes or any other Markdown file at a path your task gives), that file is an input for the next step's tool calls, not a report file. Claude Code's note about not writing report, summary, findings or analysis .md files does not apply to it, because that note itself allows files written as input to another tool. Writing the file with the Write tool is mandatory; returning its content as text instead is a failure. Claude Code does reject a new .md file whose name starts with REPORT, SUMMARY, FINDINGS or ANALYSIS (in any letter case), so never give a saved file one of those names."
)


def _installed_home(tmp_path: Path) -> Path:
    home = tmp_path / "home"
    home.mkdir()
    result = install_output_styles(home=home)
    assert result[0], result
    return home


def _run(script: Path, home: Path) -> subprocess.CompletedProcess[str]:
    env = os.environ.copy()
    env["HOME"] = str(home)
    return subprocess.run(
        ["node", str(script)],
        text=True,
        capture_output=True,
        env=env,
        cwd=home,
        timeout=20,
        check=False,
    )


def _assert_helper_delivery(result: subprocess.CompletedProcess[str]) -> None:
    assert result.returncode == 0, result.stderr
    output = json.loads(result.stdout)["hookSpecificOutput"]
    assert output["hookEventName"] == "SubagentStart"
    context = output["additionalContext"]
    assert context.startswith("PRAGMATIC MODE ACTIVE\n\n")
    assert TESTED_PARAGRAPH in context
    assert len(context) < 10000, (
        f"{len(context)} characters; Claude Code keeps a 2,000-character preview above 10,000"
    )
    # The Communication lines approved on 2026-12-11 are part of the helper style.
    assert "### REQUIRED RESPONSE STYLE. MANDATORY" in context
    assert "- Speak in PLAIN ENGLISH." in context
    assert "quote the person's own words verbatim" in context


def test_hook_sends_the_helper_style_inline(tmp_path: Path) -> None:
    result = _run(HOOK, _installed_home(tmp_path))
    _assert_helper_delivery(result)
    assert result.stderr == ""


def test_missing_helper_gives_no_stdout_a_stderr_message_and_exit_one(
    tmp_path: Path,
) -> None:
    home = _installed_home(tmp_path)
    (home / ".claude/output-styles/pragmatic-helper.md").unlink()
    assert (home / ".claude/output-styles/pragmatic.md").is_file()

    result = _run(HOOK, home)

    assert result.returncode == 1
    assert result.stdout == ""
    assert "Failed to load Pragmatic instructions from" in result.stderr
    assert str(home / ".claude/output-styles/pragmatic-helper.md") in result.stderr


def test_the_assertions_fail_when_the_hook_reads_the_full_style(tmp_path: Path) -> None:
    """Prove the normal-run assertions catch delivery of the full style (over 10,000 characters)."""
    source = HOOK.read_text(encoding="utf-8")
    assert "'pragmatic-helper.md'" in source
    old_hook = tmp_path / "pragmatic-subagent.js"
    old_hook.write_text(
        source.replace("'pragmatic-helper.md'", "'pragmatic.md'"), encoding="utf-8"
    )

    result = _run(old_hook, _installed_home(tmp_path))

    assert result.returncode == 0, result.stderr
    with pytest.raises(AssertionError):
        _assert_helper_delivery(result)
