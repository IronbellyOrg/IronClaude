"""One pattern for ``--repo`` in every script that takes it (issue 1777, part 4)."""

from __future__ import annotations

import os
import re
import subprocess
import sys
from pathlib import Path

import pytest

SCRIPTS = (
    Path(__file__).resolve().parents[2]
    / "src/superclaude/skills/sc-issue-protocol/scripts"
)

# script -> the arguments that go with --repo, enough to reach its check
COMMANDS = {
    "issue_criteria": ["extract", "--number", "1", "--out", "criteria.md"],
    "estimate_lookup": ["classify", "--in", "run.md", "--root", "."],
    "fetch_candidates": ["--out", "out"],
    "find_related_comment": ["--issue", "1", "--description", "d.md"],
    "precedent_lookup": ["find", "--root", ".", "--ref", "HEAD", "--issue", "1"],
    "clickup_claim": ["--issue-url", "u", "--issue-number", "1"],
    "orca_worktree": ["prompt", "--template", "t", "--level", "full"],
    "issue_prepare": ["--issue", "1"],
}
TAIL = {"precedent_lookup": ["--out", "p.md"]}
TAIL["orca_worktree"] = ["--number", "1", "--out", "prompt.md"]


@pytest.mark.parametrize(
    "bad", ["example.com/owner/repo", "../..", "owner/..", "owner/."]
)
@pytest.mark.parametrize("name", sorted(COMMANDS))
def test_a_bad_repository_is_refused_before_any_process(name, bad, tmp_path):
    bin_dir = tmp_path / "bin"
    bin_dir.mkdir()
    started = tmp_path / "started"
    for tool in ("gh", "git", "orca", "jq"):
        fake = bin_dir / tool
        fake.write_text(f"#!/bin/sh\necho {tool} >> '{started}'\nexit 1\n")
        fake.chmod(0o755)
    env = {**os.environ, "PATH": f"{bin_dir}{os.pathsep}{os.environ['PATH']}"}
    env["HOME"] = str(tmp_path)
    args = [*COMMANDS[name], "--repo", bad, *TAIL.get(name, [])]
    done = subprocess.run(
        [sys.executable, "-B", str(SCRIPTS / f"{name}.py"), *args],
        cwd=tmp_path,
        env=env,
        capture_output=True,
        text=True,
        timeout=60,
    )
    assert done.returncode != 0
    assert "repo" in (done.stdout + done.stderr)
    assert not started.exists(), started.read_text()


def test_every_script_holds_the_same_pattern():
    found = {}
    for name in COMMANDS:
        source = (SCRIPTS / f"{name}.py").read_text(encoding="utf-8")
        match = re.search(r'^(?:_REPO|REPO_RE) = re\.compile\(r"(.*)"\)$', source, re.M)
        assert match, name
        found[name] = match[1]
    assert set(found.values()) == {found["issue_prepare"]}, found
    pattern = re.compile(found["issue_prepare"])
    for good in ("IronbellyOrg/IronClaude", "Acme/.github", "Acme/_x", "Acme/-x"):
        assert pattern.fullmatch(good), good
    assert not pattern.fullmatch("Acme/" + "x" * 101)
