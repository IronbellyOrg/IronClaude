"""A hanging ``git`` or ``gh`` is a failure, not a wait (issue 1777, part 4)."""

from __future__ import annotations

import importlib.util
import os
import sys
import time
from pathlib import Path

import pytest

SCRIPTS = (
    Path(__file__).resolve().parents[2]
    / "src/superclaude/skills/sc-issue-protocol/scripts"
)


def load(name: str):
    spec = importlib.util.spec_from_file_location(
        f"_timeouts_{name}", SCRIPTS / f"{name}.py"
    )
    module = importlib.util.module_from_spec(spec)
    sys.modules[spec.name] = module  # dataclasses look their module up
    spec.loader.exec_module(module)
    return module


def hanging(tmp_path: Path, monkeypatch, tool: str) -> Path:
    """Put a fake ``tool`` first on PATH that records its pid and sleeps."""
    bin_dir = tmp_path / "bin"
    bin_dir.mkdir()
    pid = tmp_path / "pid"
    fake = bin_dir / tool
    fake.write_text(f"#!/bin/sh\necho $$ > '{pid}'\nexec sleep 20\n")
    fake.chmod(0o755)
    monkeypatch.setenv("PATH", f"{bin_dir}{os.pathsep}{os.environ['PATH']}")
    return pid


def test_a_hanging_issue_read_is_a_failed_read(tmp_path, monkeypatch):
    module = load("issue_criteria")
    monkeypatch.setattr(module, "GH_TIMEOUT", 0.5)
    hanging(tmp_path, monkeypatch, "gh")
    with pytest.raises(module.CriteriaError, match="timed out"):
        module._fetch_body("Acme/widgets", 1)


def test_a_hanging_origin_read_is_no_origin(tmp_path, monkeypatch):
    module = load("origin_repo")
    monkeypatch.setattr(module, "GIT_TIMEOUT", 0.5)
    hanging(tmp_path, monkeypatch, "git")
    with pytest.raises(module.ClaimError, match="timed out"):
        module.read_origin()


@pytest.mark.parametrize("broken", ["hanging", "missing"])
def test_the_trial_report_fails_when_git_cannot_answer(
    broken, tmp_path, monkeypatch, capsys
):
    module = load("jev_trial")
    monkeypatch.setattr(module, "GIT_TIMEOUT", 0.5)
    if broken == "hanging":
        hanging(tmp_path, monkeypatch, "git")
    else:
        monkeypatch.setenv("PATH", str(tmp_path))
    assert module.main(["report"]) == 1
    out = capsys.readouterr().out
    assert out.startswith("report failed: error_") and "recorded" not in out


def test_a_hanging_extract_is_killed_and_leaves_nothing(tmp_path, monkeypatch):
    module = load("eval_allowed_files")
    monkeypatch.setattr(module, "EXTRACT_TIMEOUT", 0.5)
    pid = hanging(tmp_path, monkeypatch, "git")
    started = time.monotonic()
    with pytest.raises(module.EvalRefusal) as caught:
        module.extract_checkout("0" * 40, tmp_path / "dest", tmp_path)
    assert time.monotonic() - started < 10
    assert caught.value.code.startswith("extract-failed:")
    assert not (tmp_path / "dest").exists()
    with pytest.raises(ProcessLookupError):
        os.kill(int(pid.read_text()), 0)
