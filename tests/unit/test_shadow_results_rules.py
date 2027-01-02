"""`.dev/decide/shadow/` has the always-staged rule of `.dev/tasks/` (issue 917)."""

from __future__ import annotations

import subprocess
from pathlib import Path

from tests.conftest import dev_ignore_target

ROOT = Path(__file__).resolve().parents[2]


def test_the_results_file_is_not_ignored():
    where, path = dev_ignore_target(ROOT, ".dev/decide/shadow/dev/issue-1-x.jsonl")
    done = subprocess.run(
        ["git", "check-ignore", "-v", path], cwd=where, capture_output=True, text=True
    )
    assert (done.returncode, done.stdout) == (1, "")


def test_the_installed_rule_text_names_the_folder_next_to_the_tasks():
    # The owner (2026-12-23) keeps the sentence out of this project's own CLAUDE.md.
    name = "src/superclaude/core/CLAUDE.md"
    lines = (ROOT / name).read_text(encoding="utf-8").splitlines()
    rule = [x for x in lines if "always staged" in x.lower() and ".dev/tasks/" in x]
    assert any(".dev/decide/shadow/" in x for x in rule), name
