"""Regression tests for the crash-recovery bootstrap scanner."""

from __future__ import annotations

import json
import os
import subprocess
from datetime import datetime
from pathlib import Path

import pytest

REPO_ROOT = Path(__file__).resolve().parents[2]
BOOTSTRAP_SCAN = (
    REPO_ROOT
    / "src"
    / "superclaude"
    / "skills"
    / "sc-crash-recovery"
    / "scripts"
    / "bootstrap_scan.sh"
)


# The one stderr line every refused --since value gets.
REFUSAL = (
    "bootstrap_scan.sh: --since needs a whole number from 1 to 99999 "
    "followed by h or d, for example 72h\n"
)


def _scan_env(tmp_path, home, lc_all="C"):
    """An explicit environment: nothing of the real session reaches the script."""
    return {
        "PATH": os.environ["PATH"],
        "HOME": str(home),
        "LC_ALL": lc_all,
        "GIT_CONFIG_NOSYSTEM": "1",
        "GIT_CONFIG_GLOBAL": os.devnull,
        "GIT_CEILING_DIRECTORIES": str(tmp_path),
    }


def _run_scan(tmp_path, project, *args, lc_all="C"):
    return subprocess.run(
        ["bash", str(BOOTSTRAP_SCAN), str(project), *args],
        env=_scan_env(tmp_path, tmp_path / "home", lc_all),
        cwd=tmp_path,
        capture_output=True,
        text=True,
        timeout=30,
    )


def _project(tmp_path, name="project"):
    project = tmp_path / name
    project.mkdir()
    return project


def _language_utf8_locale():
    """An installed UTF-8 language locale (not C.UTF-8), or None."""
    names = subprocess.run(
        ["locale", "-a"], capture_output=True, text=True, check=False
    ).stdout.split()
    for name in names:
        low = name.lower()
        if low.endswith(("utf8", "utf-8")) and not low.startswith(("c.", "posix")):
            return name
    return None


@pytest.mark.parametrize("value", ["PWD[$(touch MARK)]h", "PWD[$(touch MARK)]d"])
def test_since_never_runs_a_command(tmp_path, value):
    result = _run_scan(tmp_path, _project(tmp_path), "--since", value)
    assert list(tmp_path.rglob("MARK")) == []
    assert result.returncode == 2
    assert result.stdout == ""
    assert "touch" not in result.stderr


def test_since_accepts_leading_zeros(tmp_path):
    project = _project(tmp_path)
    for value, hours in [
        ("08h", 8),
        ("010h", 10),
        ("09d", 216),
        ("99999d", 2399976),
        ("3d", 72),
    ]:
        result = _run_scan(tmp_path, project, "--since", value)
        assert result.returncode == 0, (value, result.stderr)
        assert json.loads(result.stdout)["since_hours"] == hours


@pytest.mark.parametrize(
    "value",
    ["0h", "00d", "-5h", "24", "1.5h", "h", "5H", "100000h", "100000d", "1h\n"],
)
def test_since_rejects_other_values(tmp_path, value):
    result = _run_scan(tmp_path, _project(tmp_path), "--since", value)
    assert result.returncode == 2
    assert result.stdout == ""
    assert len(result.stderr.splitlines()) == 1
    # One fixed line for every value, so it cannot repeat the rejected value.
    assert result.stderr == REFUSAL


def test_since_rejects_another_second_argument(tmp_path):
    result = _run_scan(tmp_path, _project(tmp_path), "--since=24h")
    assert result.returncode == 2
    assert result.stdout == ""
    assert len(result.stderr.splitlines()) == 1
    assert result.stderr == REFUSAL


@pytest.mark.parametrize("args", [("",), ("", "24h"), ("", "", "24h")])
def test_since_rejects_an_empty_second_argument(tmp_path, args):
    result = _run_scan(tmp_path, _project(tmp_path), *args)
    assert result.returncode == 2
    assert result.stdout == ""
    assert result.stderr == REFUSAL


@pytest.mark.parametrize("value", ["\uff11h", "\uff13d", "\u00b2h"])
def test_since_rejects_other_digits_in_a_language_locale(tmp_path, value):
    """[0-9] matches full-width and superscript digits in a locale such as en_US.UTF-8."""
    locale_name = _language_utf8_locale()
    if locale_name is None:
        pytest.skip("no UTF-8 language locale is installed")
    result = _run_scan(
        tmp_path, _project(tmp_path), "--since", value, lc_all=locale_name
    )
    assert result.returncode == 2
    assert result.stdout == ""
    assert result.stderr == REFUSAL


def test_project_path_is_never_a_program(tmp_path):
    project = _project(tmp_path, "a|b|;e touch MARK #")
    task = project / ".dev/tasks/to-do/pkg/task.md"
    task.parent.mkdir(parents=True)
    task.write_text("task\n", encoding="utf-8")
    result = _run_scan(tmp_path, project, "--since", "72h")
    assert list(tmp_path.rglob("MARK")) == []
    assert result.returncode == 0, result.stderr
    assert json.loads(result.stdout)["tasks"]["recent_modified"] == [
        ".dev/tasks/to-do/pkg/task.md"
    ]


def test_since_default_and_window(tmp_path):
    project = _project(tmp_path)
    for args in [(), ("--since",), ("--since", "")]:
        result = _run_scan(tmp_path, project, *args)
        assert result.returncode == 0, result.stderr
        assert json.loads(result.stdout)["since_hours"] == 72
    manifest = project / "manifest.json"
    manifest.touch()
    two_hours_back = manifest.stat().st_mtime - 2 * 3600
    os.utime(manifest, (two_hours_back, two_hours_back))
    inside = json.loads(_run_scan(tmp_path, project, "--since", "3h").stdout)
    outside = json.loads(_run_scan(tmp_path, project, "--since", "1h").stdout)
    assert inside["recent_manifests"] == ["manifest.json"]
    assert outside["recent_manifests"] == []


def test_skill_pre_approves_only_these_tools():
    """A new allowed-tools entry lets more run without a permission prompt."""
    skill = BOOTSTRAP_SCAN.parents[1] / "SKILL.md"
    front = skill.read_text(encoding="utf-8").split("---", 2)[1]
    (line,) = [ln for ln in front.splitlines() if ln.startswith("allowed-tools:")]
    assert set(line.removeprefix("allowed-tools:").strip().split(", ")) == {
        "Read",
        "Glob",
        "Grep",
        "Bash(ls *)",
        "Bash(wc *)",
        "Bash(cat *)",
        "Bash(head *)",
        "Bash(tail *)",
        "Bash(stat *)",
        "Bash(git status *)",
        "Bash(git ls-files *)",
        "Bash(~/.claude/skills/sc-crash-recovery/scripts/*)",
        "Bash(~/workspace/IronClaude/.claude/skills/sc-crash-recovery/scripts/*)",
        "Task",
    }


def test_bootstrap_scan_resolves_session_logs_from_home(tmp_path):
    project = tmp_path / "project"
    home = tmp_path / "home"
    project.mkdir()

    encoded_cwd = "-" + str(project.resolve()).lstrip("/").replace("/", "-")
    session_dir = home / ".claude" / "projects" / encoded_cwd
    session_dir.mkdir(parents=True)
    session_log = session_dir / "session.jsonl"
    session_log.write_text("{}\n", encoding="utf-8")

    env = _scan_env(tmp_path, home)
    result = subprocess.run(
        [str(BOOTSTRAP_SCAN), str(project)],
        env=env,
        capture_output=True,
        text=True,
        timeout=30,
    )

    assert result.returncode == 0, result.stderr
    payload = json.loads(result.stdout)
    assert payload["session_log_dir"] == str(session_dir)
    assert payload["session_log_dir_exists"] is True
    assert payload["recent_sessions"] == [str(session_log)]


@pytest.mark.parametrize(
    "case", ["absent", "empty", "large_sessions", "large_artifacts"]
)
def test_bootstrap_scan_empty_and_large_inventories(tmp_path, case):
    project = tmp_path / "project"
    home = tmp_path / "home"
    project.mkdir()
    home.mkdir()
    env = _scan_env(tmp_path, home)
    subprocess.run(["git", "init", "-q", str(project)], env=env, check=True)
    subprocess.run(
        [
            "git",
            "-C",
            str(project),
            "-c",
            "user.name=Test",
            "-c",
            "user.email=test@example.invalid",
            "commit",
            "--allow-empty",
            "-qm",
            "fixture",
        ],
        env=env,
        check=True,
    )
    session_dir = (
        home
        / ".claude/projects"
        / ("-" + str(project.resolve()).lstrip("/").replace("/", "-"))
    )
    if case != "absent":
        session_dir.mkdir(parents=True)
        memory = project / ".superclaude/memory/topic"
        memory.mkdir(parents=True)
        (memory / "one.md").touch()
        (memory / "two.md").touch()
        (memory / "ignored.txt").touch()
    if case == "large_sessions":
        for index in range(2000):
            (session_dir / f"session-{index:05d}.jsonl").touch()
    if case == "large_artifacts":
        for index in range(2000):
            artifact = project / ".dev/research" / f"artifact-{index:05d}"
            artifact.mkdir(parents=True)
            for name in (
                "manifest.json",
                ".roadmap-state.json",
                "execution-log.jsonl",
                ".sprint-exitcode",
            ):
                (artifact / name).touch()

    result = subprocess.run(
        ["bash", str(BOOTSTRAP_SCAN), str(project)],
        env=env,
        capture_output=True,
        text=True,
        timeout=30,
    )
    assert result.returncode == 0, result.stderr
    payload = json.loads(result.stdout)
    assert payload["git"]["is_repo"] is True
    assert payload["session_log_dir_exists"] is (case != "absent")
    assert len(payload["recent_sessions"]) == (3 if case == "large_sessions" else 0)
    assert payload["has_memory"] is (case != "absent")
    assert payload["memory_count"] == (0 if case == "absent" else 2)
    if case == "large_artifacts":
        for key in (
            "recent_manifests",
            "recent_roadmap_states",
            "recent_execution_logs",
            "recent_exit_codes",
        ):
            assert len(payload[key]) == 20
        datetime.strptime(
            payload["most_recent_mtimes"]["dev_research"], "%Y-%m-%dT%H:%M:%SZ"
        )
