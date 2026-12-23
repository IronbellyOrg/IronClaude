"""The ``dev-evidence-guard`` pre-commit hook, run as pre-commit runs it."""

from __future__ import annotations

import os
import re
import shutil
import subprocess
import sys

import yaml

from .cli_repo import ROOT, repo_fixture  # noqa: F401  (the ``repo`` fixture)

SCRIPT = ROOT / "scripts/precommit_dev_evidence_guard.sh"
PKG = ".dev/tasks/to-do/pkg/artifacts"


def _hook():
    return subprocess.run([str(SCRIPT)], capture_output=True, text=True)


def test_the_hook_is_registered_after_the_mirror_hook_for_dev_paths_only():
    config = yaml.safe_load((ROOT / ".pre-commit-config.yaml").read_text())
    hooks = [hook for repo in config["repos"] for hook in repo["hooks"]]
    ids = [hook["id"] for hook in hooks]
    at = ids.index("dev-evidence-guard")
    assert ids[at - 1] == "block-claude-generated-mirrors"
    hook = hooks[at]
    assert (hook["language"], hook["pass_filenames"]) == ("script", False)
    assert ROOT / hook["entry"] == SCRIPT
    assert os.access(SCRIPT, os.X_OK)
    assert re.search(hook["files"], f"{PKG}/t1.log")
    for other in ("src/a.py", "docs/.dev/a.log", ".devcontainer/a"):
        assert not re.search(hook["files"], other), other


def test_a_bulky_log_is_refused_and_its_summary_allowed(repo, tmp_path, monkeypatch):
    # An older `superclaude` first on PATH, which would allow everything, is not used.
    stale = tmp_path / "bin/superclaude"
    stale.parent.mkdir()
    stale.write_text("#!/bin/sh\nexit 0\n")
    stale.chmod(0o755)
    monkeypatch.setenv("PATH", f"{stale.parent}{os.pathsep}{os.environ['PATH']}")

    log = repo.write(f"{PKG}/t1.log", ("x" * 99 + "\n") * 4096)  # 400 KiB
    repo.git("add", ".dev/tasks")
    done = _hook()
    assert done.returncode == 1, done.stderr
    assert done.stdout.startswith(f"EVIDENCE-E1: {PKG}/t1.log ")
    assert "xxx" not in done.stdout + done.stderr

    repo.git("rm", "-q", "--cached", f"{PKG}/t1.log")
    summary = repo.run(
        "capture", "--kind", "command", "--owner", "pkg", "--out", f"{PKG}/t1.md",
        "--", sys.executable, "-c", f"print(open({str(log)!r}).read())",
    )  # fmt: skip
    assert summary.exit_code == 0, summary.output
    log.unlink()
    repo.git("add", ".dev/tasks")
    assert repo.git("diff", "--cached", "--name-only") == f"{PKG}/t1.md"
    done = _hook()
    assert (done.returncode, done.stdout) == (0, ""), done.stderr


def test_a_check_that_cannot_decide_blocks(repo):
    shutil.rmtree(repo.home / ".claude")  # no copy of the rules anywhere
    done = _hook()
    assert done.returncode == 2
    assert "E-EVIDENCE-POLICY-MISSING" in done.stderr
    assert "the commit is blocked" in done.stderr
    assert "uv sync" not in done.stderr


def test_a_checkout_without_its_own_environment_blocks(repo, tmp_path, monkeypatch):
    # No lock file and no `.venv`: the hook installs nothing and never falls back to
    # a `superclaude` on PATH, which might be old and allow everything.
    copy = tmp_path / "checkout/scripts" / SCRIPT.name
    copy.parent.mkdir(parents=True)
    shutil.copy2(SCRIPT, copy)
    stale = tmp_path / "bin/superclaude"
    stale.parent.mkdir()
    stale.write_text("#!/bin/sh\nexit 0\n")
    stale.chmod(0o755)
    monkeypatch.setenv("PATH", f"{stale.parent}{os.pathsep}{os.environ['PATH']}")
    done = subprocess.run([str(copy)], capture_output=True, text=True)
    assert done.returncode == 2, done.stderr
    assert "the commit is blocked" in done.stderr
    assert f"Run uv sync in {copy.parents[1].resolve()}," in done.stderr
    assert "make install" not in done.stderr
    assert sorted(x.name for x in copy.parents[1].iterdir()) == ["scripts"]
