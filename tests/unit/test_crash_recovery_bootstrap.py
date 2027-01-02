"""Regression tests for the crash-recovery bootstrap scanner."""

from __future__ import annotations

import json
import os
import re
import shlex
import shutil
import subprocess
import sys
import time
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


def _run_scan(tmp_path, project, *args, lc_all="C", env=None):
    """Run the scan; `env` holds a test's own values on top of the shared environment."""
    return subprocess.run(
        ["bash", str(BOOTSTRAP_SCAN), str(project), *args],
        env={**_scan_env(tmp_path, tmp_path / "home", lc_all), **(env or {})},
        cwd=tmp_path,
        capture_output=True,
        text=True,
        timeout=30,
    )


def _project(tmp_path, name="project"):
    project = tmp_path / name
    project.mkdir()
    return project


def _session_dir_name(project):
    """The launcher's folder name: the physical path, each byte that is no ASCII letter or digit as '-'."""
    physical = os.fsencode(os.path.realpath(project))
    return re.sub(rb"[^A-Za-z0-9]", b"-", physical).decode("ascii")


def _session_record(project):
    """One line of a session log: a record that names the folder the session was started in."""
    return json.dumps({"cwd": os.path.realpath(project)}) + "\n"


def _old_session_dir_name(project):
    """The name the scan built before: '-', the path without its first '/', each '/' as '-'."""
    return "-" + str(project).lstrip("/").replace("/", "-")


def _repo(tmp_path, project, commit="fixture"):
    """A git repository at `project`, with one empty commit unless `commit` is None."""
    env = _scan_env(tmp_path, tmp_path / "home")
    subprocess.run(["git", "init", "-q", str(project)], env=env, check=True)
    if commit is not None:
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
                commit,
            ],
            env=env,
            check=True,
        )
    return env


def _stand_in(tmp_path, name, body):
    """Put a stand-in program first on PATH; `{real}` in its body is the real program."""
    bin_dir = tmp_path / "bin"
    bin_dir.mkdir(exist_ok=True)
    script = bin_dir / name
    script.write_text(
        "#!/bin/bash\n" + body.format(real=shlex.quote(shutil.which(name))) + "\n",
        encoding="utf-8",
    )
    script.chmod(0o755)
    return {"PATH": f"{bin_dir}{os.pathsep}{os.environ['PATH']}"}


def _named_on_stderr(result, *parts):
    """True when one 'could not fully check:' line of stderr holds every part."""
    return any(
        line.startswith("could not fully check:") and all(p in line for p in parts)
        for line in result.stderr.splitlines()
    )


# Root can read everything, so a closed folder or file proves nothing there.
not_as_root = pytest.mark.skipif(
    os.geteuid() == 0, reason="root can read a closed folder"
)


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
        "Bash(~/.claude/skills/sc-crash-recovery/scripts/*)",
        "Task",
    }


def test_bootstrap_scan_resolves_session_logs_from_home(tmp_path):
    project = tmp_path / "project"
    home = tmp_path / "home"
    project.mkdir()

    session_dir = home / ".claude" / "projects" / _session_dir_name(project)
    session_dir.mkdir(parents=True)
    session_log = session_dir / "session.jsonl"
    session_log.write_text(_session_record(project), encoding="utf-8")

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
    session_dir = home / ".claude/projects" / _session_dir_name(project)
    if case != "absent":
        session_dir.mkdir(parents=True)
        memory = project / ".superclaude/memory/topic"
        memory.mkdir(parents=True)
        (memory / "one.md").touch()
        (memory / "two.md").touch()
        (memory / "ignored.txt").touch()
    if case == "large_sessions":
        for index in range(2000):
            (session_dir / f"session-{index:05d}.jsonl").write_text(
                _session_record(project), encoding="utf-8"
            )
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


def test_session_folder_name_uses_the_launcher_rule(tmp_path):
    project = _project(tmp_path, "my_app.v2 x")
    link = tmp_path / "link"
    link.symlink_to(project)
    session_dir = tmp_path / "home/.claude/projects" / _session_dir_name(project)
    session_dir.mkdir(parents=True)
    log = session_dir / "session.jsonl"
    log.write_text(_session_record(project), encoding="utf-8")
    result = _run_scan(tmp_path, link)
    assert result.returncode == 0, result.stderr
    payload = json.loads(result.stdout)
    assert payload["session_log_dir_exists"] is True
    assert payload["recent_sessions"] == [str(log)]


def test_session_folder_name_counts_bytes_outside_ascii(tmp_path):
    """Pins the rule: 'é' is two bytes, so it becomes two '-' (one per character would be 'pr-')."""
    project = _project(tmp_path, "pré")
    name = _session_dir_name(project)
    assert name.endswith("-pr--")
    session_dir = tmp_path / "home/.claude/projects" / name
    session_dir.mkdir(parents=True)
    log = session_dir / "session.jsonl"
    log.write_text(_session_record(project), encoding="utf-8")
    locales = ["C", _language_utf8_locale()]
    for lc_all in filter(None, locales):
        result = _run_scan(tmp_path, project, lc_all=lc_all)
        assert result.returncode == 0, result.stderr
        assert json.loads(result.stdout)["recent_sessions"] == [str(log)], lc_all


def test_only_sessions_started_in_the_project_are_listed(tmp_path):
    """Two folders that differ only by punctuation share one session folder."""
    dot = _project(tmp_path, "acme.prod")
    dash = _project(tmp_path, "acme-prod")
    assert _session_dir_name(dot) == _session_dir_name(dash)
    session_dir = tmp_path / "home/.claude/projects" / _session_dir_name(dot)
    session_dir.mkdir(parents=True)
    logs = {}
    for name, project in (("dot", dot), ("dash", dash)):
        logs[name] = session_dir / f"{name}.jsonl"
        # A record without a launch folder comes first, as in a real log.
        logs[name].write_text(
            '{"type":"summary"}\nnot json\n' + _session_record(project),
            encoding="utf-8",
        )
    # A log that names no launch folder belongs to no project.
    (session_dir / "nameless.jsonl").write_text('{"type":"summary"}\n', "utf-8")
    for name, project in (("dot", dot), ("dash", dash)):
        result = _run_scan(tmp_path, project)
        assert result.returncode == 0, result.stderr
        assert json.loads(result.stdout)["recent_sessions"] == [str(logs[name])]
        assert result.stderr == ""


def test_limit_of_three_counts_only_the_projects_own_sessions(tmp_path):
    """Newer logs of the other project must not use up the three places."""
    dot = _project(tmp_path, "acme.prod")
    dash = _project(tmp_path, "acme-prod")
    session_dir = tmp_path / "home/.claude/projects" / _session_dir_name(dot)
    session_dir.mkdir(parents=True)
    now = time.time()
    # Oldest first: one log of `dot`, then four newer logs of `dash`.
    owners = [("dot-0", dot)] + [(f"dash-{n}", dash) for n in range(1, 5)]
    for age, (name, project) in enumerate(reversed(owners)):
        log = session_dir / f"{name}.jsonl"
        log.write_text(_session_record(project), encoding="utf-8")
        os.utime(log, (now - 60 * age, now - 60 * age))

    def listed(project):
        result = _run_scan(tmp_path, project)
        assert result.returncode == 0, result.stderr
        return [Path(p).stem for p in json.loads(result.stdout)["recent_sessions"]]

    assert listed(dot) == ["dot-0"]
    assert listed(dash) == ["dash-4", "dash-3", "dash-2"]


@not_as_root
def test_unreadable_session_log_is_named(tmp_path):
    project = _project(tmp_path)
    session_dir = tmp_path / "home/.claude/projects" / _session_dir_name(project)
    session_dir.mkdir(parents=True)
    log = session_dir / "closed.jsonl"
    log.write_text(_session_record(project), encoding="utf-8")
    log.chmod(0)
    result = _run_scan(tmp_path, project)
    assert result.returncode == 0, result.stderr
    assert json.loads(result.stdout)["recent_sessions"] == []
    assert _named_on_stderr(result, str(log))


@not_as_root
def test_unreadable_folder_does_not_stop_the_scan(tmp_path):
    project = _project(tmp_path)
    (project / "ok").mkdir()
    (project / "ok/manifest.json").touch()
    blocked = project / "blocked"
    blocked.mkdir()
    blocked.chmod(0)
    try:
        result = _run_scan(tmp_path, project)
    finally:
        blocked.chmod(0o755)
    assert result.returncode == 0, result.stderr
    assert json.loads(result.stdout)["recent_manifests"] == ["ok/manifest.json"]
    assert _named_on_stderr(result)
    assert "blocked" in result.stderr


def test_failing_find_does_not_stop_the_scan(tmp_path):
    project = _project(tmp_path)
    (project / "manifest.json").touch()
    env = _stand_in(tmp_path, "find", '{real} "$@"\nexit 1')
    result = _run_scan(tmp_path, project, env=env)
    assert result.returncode == 0, result.stderr
    assert json.loads(result.stdout)["recent_manifests"] == ["manifest.json"]
    assert _named_on_stderr(result)


@not_as_root
def test_unreadable_execution_log_is_named(tmp_path):
    project = _project(tmp_path)
    release = project / ".dev/releases/current/r1"
    release.mkdir(parents=True)
    (release / "manifest.json").touch()
    log = release / "execution-log.jsonl"
    log.write_text('{"event":"x"}\n', encoding="utf-8")
    log.chmod(0)
    try:
        result = _run_scan(tmp_path, project)
    finally:
        log.chmod(0o644)
    assert result.returncode == 0, result.stderr
    (row,) = json.loads(result.stdout)["sprints"]
    assert row["name"] == "r1"
    assert row["manifest"] == "present"
    assert _named_on_stderr(result, "execution-log.jsonl")


@not_as_root
def test_closed_session_log_folder_is_named(tmp_path):
    project = _project(tmp_path)
    projects = tmp_path / "home/.claude/projects"
    session_dir = projects / _session_dir_name(project)
    # The second folder carries the name the scan built before, so that scan stops there too.
    old_dir = projects / _old_session_dir_name(project)
    for folder in (session_dir, old_dir):
        folder.mkdir(parents=True)
        folder.chmod(0)
    try:
        result = _run_scan(tmp_path, project)
    finally:
        for folder in (session_dir, old_dir):
            folder.chmod(0o755)
    assert result.returncode == 0, result.stderr
    assert json.loads(result.stdout)["recent_sessions"] == []
    assert _named_on_stderr(result, str(session_dir))


@not_as_root
def test_closed_superclaude_folder_is_named(tmp_path):
    project = _project(tmp_path)
    memory = project / ".superclaude/memory"
    memory.mkdir(parents=True)
    (memory / "one.md").touch()
    closed = project / ".superclaude"
    closed.chmod(0)
    try:
        result = _run_scan(tmp_path, project)
    finally:
        closed.chmod(0o755)
    assert result.returncode == 0, result.stderr
    json.loads(result.stdout)
    assert _named_on_stderr(result)
    assert ".superclaude" in result.stderr


@not_as_root
def test_closed_claude_projects_folder_is_named(tmp_path):
    project = _project(tmp_path)
    projects = tmp_path / "home/.claude/projects"
    projects.mkdir(parents=True)
    projects.chmod(0)
    try:
        result = _run_scan(tmp_path, project)
    finally:
        projects.chmod(0o755)
    assert result.returncode == 0, result.stderr
    json.loads(result.stdout)
    assert _named_on_stderr(result, ".claude/projects")


def test_worktree_and_subfolder_are_repositories(tmp_path):
    project = _project(tmp_path)
    env = _repo(tmp_path, project)
    copy = tmp_path / "copy"
    subprocess.run(
        ["git", "-C", str(project), "worktree", "add", "-q", str(copy)],
        env=env,
        check=True,
        capture_output=True,
    )
    for name in ("sub", "other"):
        (project / name).mkdir()
        (project / name / "new.txt").touch()
    in_copy = _run_scan(tmp_path, copy)
    assert in_copy.returncode == 0, in_copy.stderr
    assert json.loads(in_copy.stdout)["git"]["is_repo"] is True
    in_sub = _run_scan(tmp_path, project / "sub")
    assert in_sub.returncode == 0, in_sub.stderr
    git = json.loads(in_sub.stdout)["git"]
    assert git["is_repo"] is True
    # The new file in the neighbour folder `other` is not counted.
    assert git["dirty_files"] == 1
    assert git["untracked"] == 1


def test_warning_from_git_does_not_hide_a_repository(tmp_path):
    project = _project(tmp_path)
    _repo(tmp_path, project)
    (project / "sub").mkdir()
    env = _stand_in(tmp_path, "git", 'echo "warning: stand-in" >&2\nexec {real} "$@"')
    result = _run_scan(tmp_path, project / "sub", env=env)
    assert result.returncode == 0, result.stderr
    assert json.loads(result.stdout)["git"]["is_repo"] is True


def test_refused_repository_is_named_from_a_subfolder(tmp_path):
    project = _project(tmp_path)
    _repo(tmp_path, project)
    (project / "sub").mkdir()
    with (project / ".git" / "config").open("a", encoding="utf-8") as config:
        config.write("this line is not valid\n")
    result = _run_scan(tmp_path, project / "sub")
    assert result.returncode == 0, result.stderr
    assert json.loads(result.stdout)["git"] == {"is_repo": False}
    assert "bad config line" in result.stderr
    assert any(
        line.startswith("could not fully check: git repository check")
        for line in result.stderr.splitlines()
    )


def test_failing_git_status_is_named(tmp_path):
    project = _project(tmp_path)
    _repo(tmp_path, project)
    env = _stand_in(
        tmp_path,
        "git",
        'for a in "$@"; do\n'
        '  if [ "$a" = status ]; then echo "stand-in failure" >&2; exit 1; fi\n'
        'done\nexec {real} "$@"',
    )
    result = _run_scan(tmp_path, project, env=env)
    assert result.returncode == 0, result.stderr
    assert json.loads(result.stdout)["git"]["is_repo"] is True
    assert "stand-in failure" in result.stderr
    assert any(
        line.startswith("could not fully check: git status")
        for line in result.stderr.splitlines()
    )


def test_output_is_json_for_hostile_text(tmp_path):
    project = _project(tmp_path)
    title = 'fix \\d "quoted"\tend'
    _repo(tmp_path, project, commit=title)
    release = project / ".dev/releases/current" / "r\\1"
    release.mkdir(parents=True)
    line = 'say "hi" \\ there'
    (release / "execution-log.jsonl").write_text("first\n" + line, encoding="utf-8")
    odd = project / "odd\n dir"
    odd.mkdir()
    (odd / "manifest.json").touch()
    result = _run_scan(tmp_path, project)
    assert result.returncode == 0, result.stderr
    payload = json.loads(result.stdout)
    assert payload["git"]["last_commit"].endswith(title)
    (row,) = payload["sprints"]
    assert row["name"] == "r\\1"
    assert row["last_log_event"] == line
    assert payload["recent_manifests"] == ["odd\n dir/manifest.json"]


def test_long_log_line_stays_json(tmp_path):
    project = _project(tmp_path)
    release = project / ".dev/releases/current/r1"
    release.mkdir(parents=True)
    (release / "execution-log.jsonl").write_text(
        "a" + '"' * 400 + "\n", encoding="utf-8"
    )
    result = _run_scan(tmp_path, project)
    assert result.returncode == 0, result.stderr
    (row,) = json.loads(result.stdout)["sprints"]
    assert row["last_log_event"] == "a" + '"' * 299


def test_home_with_a_space_lists_whole_session_paths(tmp_path):
    project = _project(tmp_path)
    home = tmp_path / "ho me"
    # Also under the name the scan built before, so that scan finds the log and cuts its path.
    for name in (_old_session_dir_name(project), _session_dir_name(project)):
        session_dir = home / ".claude/projects" / name
        session_dir.mkdir(parents=True)
        log = session_dir / "session.jsonl"
        log.write_text(_session_record(project), encoding="utf-8")
    result = _run_scan(tmp_path, project, env={"HOME": str(home)})
    assert result.returncode == 0, result.stderr
    assert json.loads(result.stdout)["recent_sessions"] == [str(log)]


def test_failed_helper_ends_the_scan(tmp_path):
    project = _project(tmp_path)
    (project / ".dev/releases/current/r1").mkdir(parents=True)
    env = _stand_in(
        tmp_path,
        "python3",
        'for a in "$@"; do\n'
        '  case "$a" in *last_log_event*) exit 1 ;; esac\n'
        'done\nexec {real} "$@"',
    )
    result = _run_scan(tmp_path, project, env=env)
    assert result.returncode != 0


def test_planted_git_program_is_not_run(tmp_path):
    project = _project(tmp_path)
    env = _repo(tmp_path, project)
    marker = tmp_path / "MARK"
    subprocess.run(
        [
            "git",
            "-C",
            str(project),
            "config",
            "core.fsmonitor",
            f"touch {marker}; echo",
        ],
        env=env,
        check=True,
    )
    # Control step: a plain status does run the planted program.
    subprocess.run(
        ["git", "-C", str(project), "status"], env=env, capture_output=True, check=False
    )
    assert marker.exists(), "control failed: the plant did not run on a plain status"
    marker.unlink()
    result = _run_scan(tmp_path, project)
    assert result.returncode == 0, result.stderr
    json.loads(result.stdout)
    assert not marker.exists()


@pytest.mark.parametrize(
    ("change", "control"),
    [("size", ["diff", "--shortstat"]), ("time", ["status", "--porcelain"])],
)
def test_planted_git_filter_is_not_run(tmp_path, change, control):
    """A filter named in the repository's settings is a program: the scan must not start it."""
    project = _project(tmp_path)
    env = _repo(tmp_path, project)
    marker = tmp_path / "MARK"

    def git(folder, *args):
        return subprocess.run(
            ["git", "-C", str(folder), *args], env=env, capture_output=True, check=True
        )

    (project / "f.txt").write_text("one\n", encoding="utf-8")
    (project / ".gitattributes").write_text("f.txt filter=probe\n", encoding="utf-8")
    git(project, "add", "f.txt", ".gitattributes")
    git(
        project,
        "-c",
        "user.name=Test",
        "-c",
        "user.email=test@example.invalid",
        "commit",
        "-qm",
        "file",
    )
    git(project, "config", "filter.probe.clean", f"touch {marker}; cat")
    copy = tmp_path / "copy"
    git(project, "worktree", "add", "-q", str(copy))
    changed = copy / "f.txt"

    def change_file(later):
        # "size": other content of another length. "time": the same content, a newer time.
        if change == "size":
            changed.write_text("one and more\n", encoding="utf-8")
        stamp = time.time() + later
        os.utime(changed, (stamp, stamp))

    change_file(10)
    assert not marker.exists()
    # Control step: the plain git call does run the planted program.
    git(copy, *control)
    assert marker.exists(), "control failed: the filter did not run on a plain call"
    marker.unlink()
    change_file(20)
    result = _run_scan(tmp_path, copy)
    assert result.returncode == 0, result.stderr
    assert json.loads(result.stdout)["git"]["is_repo"] is True
    assert not marker.exists()
    assert _named_on_stderr(result, "git diff in", str(copy), FILTER_REASON)
    assert _named_on_stderr(result, "git status in", str(copy), FILTER_REASON)


def _plant(tmp_path, marker):
    """A program that leaves `marker` when it is started."""
    plant = tmp_path / "plant.sh"
    plant.write_text(f"#!/bin/sh\ntouch {shlex.quote(str(marker))}\n", encoding="utf-8")
    plant.chmod(0o755)
    return plant


def test_missing_object_starts_no_remote_program(tmp_path):
    """A partial copy fetches a missing file version on demand; its remote can name a program."""
    env = _scan_env(tmp_path, tmp_path / "home")
    marker = tmp_path / "MARK"

    def git(*args):
        return subprocess.run(["git", *args], env=env, capture_output=True, check=True)

    source = _project(tmp_path, "source")
    git("init", "-q", str(source))
    (source / "f.txt").write_text("one\n", encoding="utf-8")
    git("-C", str(source), "add", "f.txt")
    git(
        "-C",
        str(source),
        "-c",
        "user.name=Test",
        "-c",
        "user.email=test@example.invalid",
        "commit",
        "-qm",
        "file",
    )
    git("-C", str(source), "config", "uploadpack.allowFilter", "true")
    project = tmp_path / "project"
    # The copy has the commit and its file list, not the content of f.txt.
    git(
        "clone",
        "-q",
        "--filter=blob:none",
        "--no-checkout",
        f"file://{source}",
        str(project),
    )
    git("-C", str(project), "read-tree", "HEAD")
    (project / "f.txt").write_text("one and more\n", encoding="utf-8")
    git("-C", str(project), "config", "protocol.ext.allow", "always")
    git(
        "-C",
        str(project),
        "config",
        "remote.origin.url",
        f"ext::{_plant(tmp_path, marker)}",
    )
    # Control step: a plain diff asks the remote for the content and so starts the program.
    subprocess.run(
        ["git", "-C", str(project), "diff", "--shortstat"],
        env=env,
        capture_output=True,
        check=False,
    )
    assert marker.exists(), "control failed: the plain diff did not start the program"
    marker.unlink()
    result = _run_scan(tmp_path, project)
    assert result.returncode == 0, result.stderr
    assert json.loads(result.stdout)["git"]["is_repo"] is True
    assert not marker.exists()
    assert _named_on_stderr(result, "git diff in", str(project))


def test_scan_writes_no_index_and_starts_no_hook(tmp_path):
    """git status rewrites its index for a touched file and then runs the hook post-index-change."""
    project = _project(tmp_path)
    env = _repo(tmp_path, project)
    marker = tmp_path / "MARK"
    tracked = project / "f.txt"
    tracked.write_text("one\n", encoding="utf-8")
    subprocess.run(["git", "-C", str(project), "add", "f.txt"], env=env, check=True)
    hook = project / ".git/hooks/post-index-change"
    hook.parent.mkdir(exist_ok=True)
    hook.write_bytes(_plant(tmp_path, marker).read_bytes())
    hook.chmod(0o755)

    def touch(later):
        stamp = time.time() + later
        os.utime(tracked, (stamp, stamp))

    touch(10)
    # Control step: a plain status rewrites the index and starts the hook.
    subprocess.run(
        ["git", "-C", str(project), "status", "--porcelain"],
        env=env,
        capture_output=True,
        check=False,
    )
    assert marker.exists(), "control failed: the plain status did not start the hook"
    marker.unlink()
    touch(20)
    index = (project / ".git/index").read_bytes()
    result = _run_scan(tmp_path, project)
    assert result.returncode == 0, result.stderr
    assert json.loads(result.stdout)["git"]["dirty_files"] == 1
    assert not marker.exists()
    assert (project / ".git/index").read_bytes() == index


def test_nested_repository_is_never_entered(tmp_path):
    """A submodule has settings of its own; a filter named there is a program too."""
    env = _scan_env(tmp_path, tmp_path / "home")
    marker = tmp_path / "MARK"
    identity = ["-c", "user.name=Test", "-c", "user.email=test@example.invalid"]

    def git(folder, *args):
        return subprocess.run(
            ["git", "-C", str(folder), *args], env=env, capture_output=True, check=True
        )

    inner = _project(tmp_path, "inner")
    _repo(tmp_path, inner)
    (inner / "f.txt").write_text("one\n", encoding="utf-8")
    (inner / ".gitattributes").write_text("f.txt filter=probe\n", encoding="utf-8")
    git(inner, "add", "f.txt", ".gitattributes")
    git(inner, *identity, "commit", "-qm", "file")
    project = _project(tmp_path)
    _repo(tmp_path, project)
    git(
        project,
        "-c",
        "protocol.file.allow=always",
        "submodule",
        "add",
        "-q",
        str(inner),
        "sub",
    )
    git(project, *identity, "commit", "-qm", "submodule")
    # The filter is named only in the submodule's own settings, not in the project's.
    git(project / "sub", "config", "filter.probe.clean", f"touch {marker}; cat")
    (project / "new.txt").touch()

    def touch_nested_file(later):
        # The same content with a newer time: git has to read the file to compare it.
        stamp = time.time() + later
        os.utime(project / "sub/f.txt", (stamp, stamp))

    touch_nested_file(10)
    assert not marker.exists()
    # Control step: a plain status goes into the submodule and starts its filter.
    git(project, "status", "--porcelain")
    assert marker.exists(), "control failed: the plain status did not start the filter"
    marker.unlink()
    touch_nested_file(20)
    result = _run_scan(tmp_path, project)
    assert result.returncode == 0, result.stderr
    assert not marker.exists()
    state = json.loads(result.stdout)["git"]
    # The project's own counts are still there: the new file, and nothing of the submodule.
    assert state["is_repo"] is True
    assert state["dirty_files"] == 1
    assert state["untracked"] == 1
    assert state["unstaged"] == ""
    assert result.stderr == ""


def test_signed_tip_starts_no_signature_checker(tmp_path):
    """A project's own settings can switch signature display on and name the checker program."""
    project = _project(tmp_path)
    env = _repo(tmp_path, project)
    marker = tmp_path / "MARK"

    def git(*args, **kwargs):
        return subprocess.run(
            ["git", "-C", str(project), *args],
            env=env,
            capture_output=True,
            check=True,
            **kwargs,
        )

    (project / "f.txt").write_text("one\n", encoding="utf-8")
    git("add", "f.txt")
    git(
        "-c",
        "user.name=Test",
        "-c",
        "user.email=test@example.invalid",
        "commit",
        "-qm",
        "file",
    )
    # The same commit again with a made-up signature: no key is needed to build it.
    head, body = git("cat-file", "commit", "HEAD").stdout.split(b"\n\n", 1)
    signature = b"gpgsig -----BEGIN PGP SIGNATURE-----\n \n made up\n -----END PGP SIGNATURE-----"
    signed = (
        git(
            "hash-object",
            "-t",
            "commit",
            "-w",
            "--stdin",
            input=head + b"\n" + signature + b"\n\n" + body,
        )
        .stdout.decode()
        .strip()
    )
    git("update-ref", "HEAD", signed)
    git("config", "log.showSignature", "true")
    git("config", "gpg.program", str(_plant(tmp_path, marker)))
    # Control step: a plain log shows the signature and so starts the checker.
    git("log", "-1", "--format=%h")
    assert marker.exists(), "control failed: the plain log did not start the checker"
    marker.unlink()
    result = _run_scan(tmp_path, project)
    assert result.returncode == 0, result.stderr
    assert not marker.exists()
    assert json.loads(result.stdout)["git"]["last_commit"].endswith(
        f"{signed[:7]} file"
    )


def test_plain_folder_is_not_a_repository(tmp_path):
    result = _run_scan(tmp_path, _project(tmp_path))
    assert result.returncode == 0, result.stderr
    assert json.loads(result.stdout)["git"] == {"is_repo": False}


def test_repository_without_commits(tmp_path):
    project = _project(tmp_path)
    _repo(tmp_path, project, commit=None)
    result = _run_scan(tmp_path, project)
    assert result.returncode == 0, result.stderr
    git = json.loads(result.stdout)["git"]
    assert git["is_repo"] is True
    assert git["last_commit"] == ""


def test_stderr_is_empty_when_nothing_is_wrong(tmp_path):
    with_tasks = _project(tmp_path, "with-tasks")
    (with_tasks / ".dev/tasks/to-do").mkdir(parents=True)
    for project in (with_tasks, _project(tmp_path, "no-dev")):
        result = _run_scan(tmp_path, project)
        assert result.returncode == 0, result.stderr
        json.loads(result.stdout)
        assert result.stderr == ""


def test_empty_folders_give_empty_lists(tmp_path):
    project = _project(tmp_path)
    (project / ".dev/releases/current").mkdir(parents=True)
    (project / ".dev/tasks/to-do").mkdir(parents=True)
    result = _run_scan(tmp_path, project)
    assert result.returncode == 0, result.stderr
    payload = json.loads(result.stdout)
    assert payload["sprints"] == []
    assert payload["tasks"]["recent_modified"] == []
    for key in (
        "recent_roadmap_states",
        "recent_manifests",
        "recent_execution_logs",
        "recent_exit_codes",
    ):
        assert payload[key] == []


def test_scan_loads_no_code_from_the_project(tmp_path):
    project = _project(tmp_path)
    (project / "json.py").write_text(
        'import pathlib\npathlib.Path(__file__).with_name("MARK").touch()\n',
        encoding="utf-8",
    )
    (project / ".dev/releases/current/r1").mkdir(parents=True)
    result = _run_scan(tmp_path, project)
    assert result.returncode == 0, result.stderr
    json.loads(result.stdout)
    assert list(tmp_path.rglob("MARK")) == []


# --- The guarded call: git asked without the scanned repository's own settings. ---

GUARDED_GIT = BOOTSTRAP_SCAN.with_name("guarded_git.sh")
IDENTITY = ["-c", "user.name=Test", "-c", "user.email=test@example.invalid"]
# The questions the scan and the git-state investigator ask.
TEN_COMMAND_LINES = [
    ["status", "--porcelain", "--", "."],
    ["status", "--short"],
    ["diff", "--shortstat", "--", "."],
    ["diff", "--stat"],
    ["diff", "--stat", "--staged"],
    ["ls-files", "--others", "--exclude-standard"],
    ["log", "-1", "--format=%ci %h %s"],
    ["log", "-10", "--oneline"],
    ["stash", "list"],
    ["branch", "--show-current"],
]
NOT_CHECKED = "guarded_git.sh: not checked: "
NO_GIT_FOLDER = "the .git entry names no git folder"
UNREADABLE_SETTINGS = "the repository's settings cannot be read"
UNKNOWN_FORMAT = "the repository uses a format this check does not read"
OTHER_WORK_TREE = "the repository's settings name another work tree"
NO_WORK_TREE = "the repository's settings say it has no work tree"


def _guarded(tmp_path, folder, *words, env=None):
    """Ask the guarded call one question about `folder`."""
    return subprocess.run(
        ["bash", str(GUARDED_GIT), str(folder), *words],
        env={**_scan_env(tmp_path, tmp_path / "home"), **(env or {})},
        cwd=tmp_path,
        capture_output=True,
        text=True,
        timeout=30,
    )


def _plain_git(tmp_path, folder, *words, env=None, check=False):
    """Plain git in `folder`, in the same environment as the guarded call."""
    return subprocess.run(
        ["git", "-C", str(folder), *words],
        env={**_scan_env(tmp_path, tmp_path / "home"), **(env or {})},
        capture_output=True,
        text=True,
        check=check,
        timeout=30,
    )


def _change_and_stash(tmp_path, folder):
    """Leave `folder` with one stash, one changed file and new files (one in `sub`)."""
    tracked = folder / "f.txt"
    tracked.write_text("one\ntwo\n", encoding="utf-8")
    _plain_git(tmp_path, folder, *IDENTITY, "stash", "-q", check=True)
    tracked.write_text("one\nthree\n", encoding="utf-8")
    (folder / "new.txt").write_text("new\n", encoding="utf-8")
    (folder / "sub").mkdir(exist_ok=True)
    (folder / "sub/new.txt").write_text("new\n", encoding="utf-8")


def _busy_repo(tmp_path, project):
    """A repository with one commit, one stash, one changed file and new files."""
    _repo(tmp_path, project, commit=None)
    (project / "f.txt").write_text("one\n", encoding="utf-8")
    (project / "sub").mkdir()
    (project / "sub/g.txt").write_text("one\n", encoding="utf-8")
    _plain_git(tmp_path, project, "add", ".", check=True)
    _plain_git(tmp_path, project, *IDENTITY, "commit", "-qm", "first", check=True)
    _change_and_stash(tmp_path, project)


def _assert_ten_lines_answer_like_plain_git(tmp_path, folder):
    for words in TEN_COMMAND_LINES:
        plain = _plain_git(tmp_path, folder, *words)
        assert plain.returncode == 0, (words, plain.stderr)
        guarded = _guarded(tmp_path, folder, *words)
        assert guarded.returncode == 0, (folder, words, guarded.stderr)
        assert guarded.stdout == plain.stdout, (folder, words)
    # The comparison means something: there is a change, a new file and a stash to report.
    assert _guarded(tmp_path, folder, "status", "--porcelain", "--", ".").stdout
    assert _guarded(tmp_path, folder, "stash", "list").stdout


def _append_settings(folder, text):
    """Add lines to a settings file as they are, also lines that git would not write."""
    with (folder / "config").open("a", encoding="utf-8") as config:
        config.write(text)


def _not_checked_lines(result):
    return [line for line in result.stderr.splitlines() if NOT_CHECKED in line]


def test_guarded_call_answers_like_plain_git(tmp_path):
    project = _project(tmp_path)
    _busy_repo(tmp_path, project)
    copy = tmp_path / "copy"
    _plain_git(tmp_path, project, "worktree", "add", "-q", str(copy), check=True)
    _change_and_stash(tmp_path, copy)
    bare = tmp_path / "bare.git"
    subprocess.run(
        ["git", "clone", "-q", "--bare", str(project), str(bare)],
        env=_scan_env(tmp_path, tmp_path / "home"),
        check=True,
        capture_output=True,
    )
    bare_copy = tmp_path / "bare-copy"
    _plain_git(tmp_path, bare, "worktree", "add", "-q", str(bare_copy), check=True)
    _change_and_stash(tmp_path, bare_copy)
    for folder in (project, project / "sub", copy, bare_copy):
        _assert_ten_lines_answer_like_plain_git(tmp_path, folder)


NOT_IN_A_WORK_TREE = [
    "below-a-ceiling",
    "bare-repository",
    "inside-the-git-folder",
    "bare-repository-nested-in-a-work-tree",
    "inside-the-git-folder-of-a-linked-worktree",
    "below-a-ceiling-written-through-a-link",
]
SEARCH_GOES_ON = [
    "empty-git-folder",
    "git-folder-with-only-a-head",
    "git-folder-with-an-empty-head",
    "git-folder-with-a-garbage-head",
]


@pytest.mark.parametrize(
    "case",
    [
        *NOT_IN_A_WORK_TREE,
        *SEARCH_GOES_ON,
        "folder-with-only-a-link-named-head",
        "folder-with-only-a-commondir-file",
        "top-folder-on-another-device",
        "relative-gitdir-path",
        "relative-commondir-path",
    ],
)
def test_guarded_call_finds_the_repository_as_git_does(tmp_path, case):
    project = _project(tmp_path)
    _busy_repo(tmp_path, project)
    sub = project / "sub"
    env = {}
    if case in NOT_IN_A_WORK_TREE:
        if case == "below-a-ceiling":
            folder = sub / "deep"
            folder.mkdir()
            env = {"GIT_CEILING_DIRECTORIES": str(sub)}
        elif case == "below-a-ceiling-written-through-a-link":
            folder = sub / "deep"
            folder.mkdir()
            link = tmp_path / "link"
            link.symlink_to(sub)
            env = {"GIT_CEILING_DIRECTORIES": str(link)}
        elif case == "bare-repository":
            folder = tmp_path / "bare.git"
            _plain_git(
                tmp_path, tmp_path, "init", "-q", "--bare", str(folder), check=True
            )
        elif case == "inside-the-git-folder":
            folder = project / ".git"
        elif case == "bare-repository-nested-in-a-work-tree":
            folder = project / "nested.git"
            _plain_git(
                tmp_path, tmp_path, "init", "-q", "--bare", str(folder), check=True
            )
        else:
            copy = tmp_path / "copy"
            _plain_git(
                tmp_path, project, "worktree", "add", "-q", str(copy), check=True
            )
            folder = project / ".git/worktrees/copy"
            assert (folder / "commondir").is_file()
        # Control step: plain git does not answer "inside a work tree" here either.
        plain = _plain_git(
            tmp_path, folder, "rev-parse", "--is-inside-work-tree", env=env
        )
        assert plain.stdout.strip() != "true"
        asked = _guarded(tmp_path, folder, "is-repo", env=env)
        assert (asked.returncode, asked.stdout, asked.stderr) == (0, "false\n", "")
        status = _guarded(tmp_path, folder, "status", "--porcelain", "--", ".", env=env)
        assert (status.returncode, status.stdout, status.stderr) == (3, "", "")
    elif case in SEARCH_GOES_ON:
        # A `.git` folder that is no git folder does not end the search, as with git.
        entry = sub / ".git"
        entry.mkdir()
        if case == "git-folder-with-only-a-head":
            (entry / "HEAD").write_text("ref: refs/heads/main\n", encoding="utf-8")
        elif case != "empty-git-folder":
            (entry / "objects").mkdir()
            (entry / "refs").mkdir()
            head = "" if case == "git-folder-with-an-empty-head" else "garbage\n"
            (entry / "HEAD").write_text(head, encoding="utf-8")
        asked = _guarded(tmp_path, sub, "is-repo")
        assert (asked.returncode, asked.stdout) == (0, "true\n"), asked.stderr
        plain = _plain_git(tmp_path, sub, "status", "--porcelain", "--", ".")
        assert plain.returncode == 0 and plain.stdout, plain.stderr
        guarded = _guarded(tmp_path, sub, "status", "--porcelain", "--", ".")
        assert (guarded.returncode, guarded.stdout) == (0, plain.stdout), guarded.stderr
    elif case.startswith("folder-with-only"):
        # Neither entry makes a folder a git folder: git goes on to the repository above.
        folder = sub / "plain"
        folder.mkdir()
        if case == "folder-with-only-a-link-named-head":
            (folder / "HEAD").symlink_to(project / ".git/HEAD")
        else:
            (folder / "commondir").write_text("..\n", encoding="utf-8")
        plain = _plain_git(tmp_path, folder, "status", "--porcelain", "--", ".")
        assert plain.returncode == 0 and plain.stdout, plain.stderr
        guarded = _guarded(tmp_path, folder, "status", "--porcelain", "--", ".")
        assert (guarded.returncode, guarded.stdout) == (0, plain.stdout), guarded.stderr
    elif case == "top-folder-on-another-device":
        # git's search does not cross into another file system.
        env = _stand_in(
            tmp_path,
            "stat",
            'for a in "$@"; do last=$a; done\n'
            'case " $* " in *" %d "*)\n'
            f'  if [ "$last" = {shlex.quote(str(project))} ]; then echo 99999; exit 0; fi ;;\n'
            'esac\nexec {real} "$@"',
        )
        asked = _guarded(tmp_path, sub, "is-repo", env=env)
        assert (asked.returncode, asked.stdout) == (0, "false\n"), asked.stderr
        assert _guarded(tmp_path, sub, "is-repo").stdout == "true\n"
    elif case == "relative-gitdir-path":
        store = tmp_path / "store.git"
        (project / ".git").rename(store)
        (project / ".git").write_text("gitdir: ../store.git\n", encoding="utf-8")
        for folder in (project, sub):
            _assert_ten_lines_answer_like_plain_git(tmp_path, folder)
    else:
        copy = tmp_path / "copy"
        _plain_git(tmp_path, project, "worktree", "add", "-q", str(copy), check=True)
        commondir = project / ".git/worktrees/copy/commondir"
        assert not commondir.read_text(encoding="utf-8").startswith("/")
        _change_and_stash(tmp_path, copy)
        _assert_ten_lines_answer_like_plain_git(tmp_path, copy)


@pytest.mark.parametrize(
    "words",
    [
        ["commit"],
        ["fetch"],
        ["config"],
        ["lg"],
        ["-c"],
        ["-C"],
        ["--git-dir=x"],
        ["stash", "drop"],
        ["branch", "-D"],
        ["log", "--show-signature"],
        ["log", "--format=%h"],
        ["log", "--format=%G?"],
        ["log", "--format=%+G?"],
        ["log", "--format=%-G?"],
        ["log", "--format=% G?"],
        ["diff", "--ext-diff"],
        ["diff", "--textconv"],
        ["diff", "--output=x"],
        ["diff", "--no-index"],
        ["status", "--recurse-submodules"],
        ["status", "--", "f.txt"],
        ["status", "--", ".", "--short"],
    ],
    ids=" ".join,
)
def test_guarded_call_refuses_other_questions_and_words(tmp_path, words):
    project = _project(tmp_path)
    _repo(tmp_path, project)
    marker = tmp_path / "MARK"
    env = _stand_in(
        tmp_path, "git", f'touch {shlex.quote(str(marker))}\nexec {{real}} "$@"'
    )
    result = _guarded(tmp_path, project, *words, env=env)
    assert result.returncode == 2, result.stderr
    assert result.stdout == ""
    (line,) = result.stderr.splitlines()
    # A `--` that is not followed by one last `.` is the refused word.
    refused = "--" if "--" in words else words[-1]
    assert line.startswith("guarded_git.sh: refused: ") and refused in line
    assert not marker.exists(), "git was started for a refused question"


def _recorded_git_calls(record):
    """The calls a recording stand-in `git` wrote: (argument line, environment) pairs."""
    calls = []
    for block in record.read_text(encoding="utf-8").split("END\n"):
        if not block.strip():
            continue
        lines = block.splitlines()
        env = dict(line.split("=", 1) for line in lines[1:] if "=" in line)
        calls.append((lines[0], env))
    return calls


def test_guarded_call_loads_no_repository_settings(tmp_path):
    project = _project(tmp_path)
    _busy_repo(tmp_path, project)
    _plain_git(tmp_path, project, "config", "probe.word", "MARKERWORD", check=True)
    record = tmp_path / "record"
    recording = (
        f"{{{{ printf 'ARGS'; printf ' %s' \"$@\"; printf '\\n'; env | grep '^GIT_'; "
        f"printf 'END\\n'; }}}} >> {shlex.quote(str(record))}\n"
        'exec {real} "$@"'
    )
    made_up = {
        "GIT_COMMON_DIR": str(tmp_path / "made-up-common"),
        "GIT_OBJECT_DIRECTORY": str(tmp_path / "made-up-objects"),
    }
    env = {**_stand_in(tmp_path, "git", recording), **made_up}
    result = _guarded(tmp_path, project, "status", "--porcelain", "--", ".", env=env)
    assert result.returncode == 0, result.stderr
    assert (
        result.stdout == _plain_git(tmp_path, project, "status", "--porcelain").stdout
    )
    calls = _recorded_git_calls(record)
    assert len(calls) >= 2
    private = {env.get("GIT_DIR") for _, env in calls}
    assert len(private) == 1, private
    (git_dir,) = private
    assert git_dir and project not in Path(git_dir).parents
    assert Path(git_dir).parent == Path("/tmp")
    for _, call_env in calls:
        assert "GIT_COMMON_DIR" not in call_env
        assert "GIT_OBJECT_DIRECTORY" not in call_env
    (question,) = [call for call in calls if " status " in call[0]]
    for setting in (
        "core.fsmonitor=false",
        "core.hooksPath=/dev/null",
        "diff.autoRefreshIndex=false",
        "submodule.recurse=false",
        "log.showSignature=false",
    ):
        assert f" -c {setting} " in question[0]
    for name, value in (
        ("GIT_NO_LAZY_FETCH", "1"),
        ("GIT_OPTIONAL_LOCKS", "0"),
        ("GIT_NO_REPLACE_OBJECTS", "1"),
        ("GIT_TERMINAL_PROMPT", "0"),
    ):
        assert question[1].get(name) == value, name
    # The private folder is gone after the call.
    assert not Path(git_dir).exists()

    # Second pass: what the private folder holds while git runs.
    listing = tmp_path / "listing"
    quoted = shlex.quote(str(listing))
    env = _stand_in(
        tmp_path,
        "git",
        f'ls -a "$GIT_DIR" >> {quoted}\n'
        f'if [ -f "$GIT_DIR/config" ] && [ ! -L "$GIT_DIR/config" ]; then echo REGULAR >> {quoted}; fi\n'
        f'if grep -q MARKERWORD "$GIT_DIR/config"; then echo FOUND >> {quoted}; fi\n'
        'exec {real} "$@"',
    )
    result = _guarded(tmp_path, project, "status", "--porcelain", "--", ".", env=env)
    assert result.returncode == 0, result.stderr
    held = listing.read_text(encoding="utf-8").split()
    assert "HEAD" in held and "objects" in held and "REGULAR" in held
    assert "hooks" not in held
    assert "FOUND" not in held

    # A TMPDIR that is relative, or inside the project, is not used.
    (project / "tmp").mkdir()
    for tmpdir in ("relative/tmp", str(project / "tmp")):
        record.unlink()
        env = {**_stand_in(tmp_path, "git", recording), "TMPDIR": tmpdir}
        result = _guarded(tmp_path, project, "log", "-1", "--format=%ci %h %s", env=env)
        assert result.returncode == 0, result.stderr
        for _, call_env in _recorded_git_calls(record):
            assert Path(call_env["GIT_DIR"]).parent == Path("/tmp"), tmpdir


def test_guarded_call_writes_nothing_in_the_project(tmp_path):
    project = _project(tmp_path)
    _busy_repo(tmp_path, project)
    # The same content with a newer time: plain git would rewrite its index for this.
    _plain_git(tmp_path, project, "add", "f.txt", check=True)
    stamp = time.time() + 10
    os.utime(project / "f.txt", (stamp, stamp))

    def state():
        entries = sorted((project / ".git").rglob("*"))
        return [
            (str(path), path.lstat().st_size, path.lstat().st_mtime_ns)
            for path in [project / ".git", *entries]
        ]

    before = state()
    for words in TEN_COMMAND_LINES:
        result = _guarded(tmp_path, project, *words)
        assert result.returncode == 0, (words, result.stderr)
    assert state() == before


def _git_file_to(tmp_path, project, target):
    """Replace the project's `.git` folder by a `.git` file that names `target`."""
    store = tmp_path / "store.git"
    (project / ".git").rename(store)
    (project / ".git").write_text(f"gitdir: {target}\n", encoding="utf-8")
    return store


# case id -> (lines added to the repository's settings file, reason)
UNCHECKED_SETTINGS = {
    "bad-settings-line": ("this line is not valid\n", UNREADABLE_SETTINGS),
    "format-version-2": ("[core]\n\trepositoryformatversion = 2\n", UNKNOWN_FORMAT),
    "format-version-abc": (
        "[core]\n\trepositoryformatversion = abc\n",
        UNREADABLE_SETTINGS,
    ),
    "format-version-1k": ("[core]\n\trepositoryformatversion = 1k\n", UNKNOWN_FORMAT),
    "format-version-minus-3g": (
        "[core]\n\trepositoryformatversion = -3g\n",
        UNKNOWN_FORMAT,
    ),
    "worktree-config-maybe": (
        "[extensions]\n\tworktreeConfig = maybe\n",
        UNREADABLE_SETTINGS,
    ),
    "object-format-sha256": (
        "[core]\n\trepositoryformatversion = 1\n[extensions]\n\tobjectFormat = sha256\n",
        UNKNOWN_FORMAT,
    ),
    "unknown-extension": ("[extensions]\n\tprobe = true\n", UNKNOWN_FORMAT),
    "version-0-with-object-format": (
        "[extensions]\n\tobjectFormat = sha1\n",
        UNKNOWN_FORMAT,
    ),
    "version-0-with-ref-storage": (
        "[extensions]\n\trefStorage = files\n",
        UNKNOWN_FORMAT,
    ),
    "partial-clone-without-a-value": ("[extensions]\n\tpartialClone\n", UNKNOWN_FORMAT),
    "object-format-without-a-value": (
        "[core]\n\trepositoryformatversion = 1\n[extensions]\n\tobjectFormat\n",
        UNKNOWN_FORMAT,
    ),
    "ref-storage-without-a-value": (
        "[core]\n\trepositoryformatversion = 1\n[extensions]\n\trefStorage\n",
        UNKNOWN_FORMAT,
    ),
    "work-tree-without-a-value": ("[core]\n\tworktree\n", OTHER_WORK_TREE),
    "include-line": (
        "[include]\n\tpath = other\n",
        "the repository's settings include another file",
    ),
    "work-tree-elsewhere": ("[core]\n\tworktree = {elsewhere}\n", OTHER_WORK_TREE),
    "bare-true": ("[core]\n\tbare = true\n", NO_WORK_TREE),
    "bare-yes": ("[core]\n\tbare = yes\n", NO_WORK_TREE),
    "bare-without-a-value": ("[core]\n\tbare\n", NO_WORK_TREE),
    "bare-maybe": ("[core]\n\tbare = maybe\n", UNREADABLE_SETTINGS),
    "bare-maybe-then-false": (
        "[core]\n\tbare = maybe\n\tbare = false\n",
        UNREADABLE_SETTINGS,
    ),
}
# The same for a repository without a work tree: named, not answered "not a repository".
UNCHECKED_BARE_SETTINGS = {
    "bare-repository-bad-settings-line": (
        "this line is not valid\n",
        UNREADABLE_SETTINGS,
    ),
    "bare-repository-format-version-2": (
        "[core]\n\trepositoryformatversion = 2\n",
        UNKNOWN_FORMAT,
    ),
    "bare-repository-format-version-abc": (
        "[core]\n\trepositoryformatversion = abc\n",
        UNREADABLE_SETTINGS,
    ),
    "bare-repository-bare-maybe": ("[core]\n\tbare = maybe\n", UNREADABLE_SETTINGS),
    "bare-repository-work-tree-without-a-value": (
        "[core]\n\tworktree\n",
        OTHER_WORK_TREE,
    ),
}
UNCHECKED_OTHER = [
    "git-file-names-a-missing-folder",
    "git-file-names-a-plain-folder",
    "git-file-names-a-folder-without-objects",
    "git-file-names-a-folder-with-an-empty-head",
    "git-file-names-a-folder-with-a-garbage-head",
    "another-owner",
    "damaged-git-folder",
    pytest.param("unreadable-git-folder", marks=not_as_root),
    "git-folder-with-a-commondir-file",
    "damaged-git-folder-with-a-commondir-file",
    "tmpdir-is-a-file",
    "git-file-with-text-after-its-line",
    "head-is-a-link",
    "commondir-with-text-after-its-line",
    "git-file-followed-by-many-line-ends",
    "git-folder-with-a-commondir-link-to-nowhere",
    "git-file-names-a-folder-with-a-commondir-link-to-nowhere",
    "bare-shaped-folder-with-a-commondir-link-to-nowhere",
    "work-tree-elsewhere-and-here-in-unused-per-worktree-settings",
    "linked-worktree-work-tree-without-a-value",
    "linked-worktree-work-tree-without-a-value-in-per-worktree-settings",
]
# HEAD spellings git takes and this check does not read: case id -> the file's bytes.
UNUSUAL_HEADS = {
    "head-without-a-blank-after-ref": b"ref:refs/heads/main\n",
    "head-with-a-tab-after-ref": b"ref:\trefs/heads/main\n",
    "head-with-text-after-the-commit-id": b"{commit} junk\n",
    "head-with-an-upper-case-commit-id": b"{COMMIT}\n",
    "head-with-a-nul-byte": b"ref: refs/heads/main\x00x\n",
}


@pytest.mark.parametrize(
    "case",
    [*UNCHECKED_SETTINGS, *UNCHECKED_BARE_SETTINGS, *UNCHECKED_OTHER, *UNUSUAL_HEADS],
)
def test_guarded_call_names_what_it_does_not_check(tmp_path, case):
    project = _project(tmp_path)
    env = {}
    git_message = ""
    closed = None
    if case in UNCHECKED_SETTINGS:
        _busy_repo(tmp_path, project)
        text, reason = UNCHECKED_SETTINGS[case]
        (tmp_path / "elsewhere").mkdir()
        _append_settings(
            project / ".git", text.replace("{elsewhere}", str(tmp_path / "elsewhere"))
        )
        if case == "bad-settings-line":
            git_message = "bad config line"
        if case == "bare-maybe-then-false":
            # Control step: a later good value does not make plain git take the bad one.
            plain = _plain_git(tmp_path, project, "status", "--porcelain", "--", ".")
            assert plain.returncode != 0, plain.stdout
    elif case in UNCHECKED_BARE_SETTINGS:
        project.rmdir()
        _plain_git(tmp_path, tmp_path, "init", "-q", "--bare", str(project), check=True)
        (project / "sub").mkdir()
        text, reason = UNCHECKED_BARE_SETTINGS[case]
        # Control step: plain git stops here; it does not answer "not in a work tree".
        _append_settings(project, text)
        plain = _plain_git(tmp_path, project, "rev-parse", "--is-inside-work-tree")
        assert plain.returncode != 0
    elif case.startswith("git-file-names"):
        _busy_repo(tmp_path, project)
        reason = NO_GIT_FOLDER
        if case == "git-file-names-a-missing-folder":
            _git_file_to(tmp_path, project, tmp_path / "missing")
        elif case == "git-file-names-a-plain-folder":
            (tmp_path / "plain").mkdir()
            _git_file_to(tmp_path, project, tmp_path / "plain")
        else:
            store = _git_file_to(tmp_path, project, tmp_path / "store.git")
            if case == "git-file-names-a-folder-without-objects":
                (store / "objects").rename(tmp_path / "objects-moved")
                (store / "refs").rename(tmp_path / "refs-moved")
            elif case == "git-file-names-a-folder-with-an-empty-head":
                (store / "HEAD").write_text("", encoding="utf-8")
            else:
                (store / "HEAD").write_text("garbage\n", encoding="utf-8")
    elif case == "another-owner":
        _busy_repo(tmp_path, project)
        reason = "the repository belongs to another user"
        env = _stand_in(
            tmp_path,
            "id",
            'if [ "$1" = -u ]; then echo 4242; exit 0; fi\nexec {real} "$@"',
        )
    elif case in ("damaged-git-folder", "unreadable-git-folder"):
        # No repository above: the search ends, but not with "not a repository".
        (project / "sub").mkdir()
        (project / ".git").mkdir()
        (project / ".git/junk").write_text("junk\n", encoding="utf-8")
        reason = NO_GIT_FOLDER
        if case == "unreadable-git-folder":
            closed = project / ".git"
            closed.chmod(0o000)
    elif case == "git-folder-with-a-commondir-file":
        _busy_repo(tmp_path, project)
        (project / ".git/commondir").write_text(".\n", encoding="utf-8")
        reason = "the .git folder names another git folder"
    elif case == "damaged-git-folder-with-a-commondir-file":
        (project / "sub").mkdir()
        (project / ".git").mkdir()
        (project / ".git/commondir").write_text("../elsewhere\n", encoding="utf-8")
        reason = "the .git folder names another git folder"
    elif case in UNUSUAL_HEADS:
        # git stops at a `.git` folder with such a HEAD, so the check must not go on to
        # the repository above and answer about that one.
        _busy_repo(tmp_path, project)
        commit = _plain_git(tmp_path, project, "rev-parse", "HEAD", check=True).stdout
        commit = commit.strip().encode()
        inner = project / "sub"
        (inner / "sub").mkdir()
        (inner / ".git/objects").mkdir(parents=True)
        (inner / ".git/refs").mkdir()
        head = UNUSUAL_HEADS[case].replace(b"{commit}", commit)
        (inner / ".git/HEAD").write_bytes(head.replace(b"{COMMIT}", commit.upper()))
        reason = NO_GIT_FOLDER
        # Control step: for plain git the top folder is the inner one, not the project.
        plain = _plain_git(tmp_path, inner, "rev-parse", "--show-toplevel")
        assert (plain.returncode, plain.stdout.strip()) == (0, str(inner)), plain.stderr
        project = inner
    elif case == "work-tree-elsewhere-and-here-in-unused-per-worktree-settings":
        # git reads `config.worktree` only when the extension is set, so the work tree
        # is the other folder.
        _busy_repo(tmp_path, project)
        (tmp_path / "elsewhere").mkdir()
        _append_settings(
            project / ".git", f"[core]\n\tworktree = {tmp_path / 'elsewhere'}\n"
        )
        (project / ".git/config.worktree").write_text(
            f"[core]\n\tworktree = {project}\n", encoding="utf-8"
        )
        reason = OTHER_WORK_TREE
        plain = _plain_git(tmp_path, project, "rev-parse", "--show-toplevel")
        assert plain.stdout.strip() != str(project)
    elif case in (
        "git-file-with-text-after-its-line",
        "head-is-a-link",
        "commondir-with-text-after-its-line",
        "git-file-followed-by-many-line-ends",
        "git-folder-with-a-commondir-link-to-nowhere",
        "git-file-names-a-folder-with-a-commondir-link-to-nowhere",
        "bare-shaped-folder-with-a-commondir-link-to-nowhere",
    ):
        # git reads these files whole and takes no HEAD that is a link to a file outside.
        _busy_repo(tmp_path, project)
        reason = NO_GIT_FOLDER
        if case == "git-file-with-text-after-its-line":
            store = _git_file_to(tmp_path, project, tmp_path / "store.git")
            (project / ".git").write_text(
                f"gitdir: {store}\n\njunk\n", encoding="utf-8"
            )
        elif case == "head-is-a-link":
            outside = tmp_path / "head-outside"
            (project / ".git/HEAD").rename(outside)
            (project / ".git/HEAD").symlink_to(outside)
        elif case == "git-file-followed-by-many-line-ends":
            store = _git_file_to(tmp_path, project, tmp_path / "store.git")
            (project / ".git").write_text(
                f"gitdir: {store}\n" + "\n" * (1024 * 1024 + 1), encoding="utf-8"
            )
        elif case == "git-folder-with-a-commondir-link-to-nowhere":
            (project / ".git/commondir").symlink_to(tmp_path / "nowhere")
            reason = "the .git folder names another git folder"
        elif case == "git-file-names-a-folder-with-a-commondir-link-to-nowhere":
            store = _git_file_to(tmp_path, project, tmp_path / "store.git")
            (store / "commondir").symlink_to(tmp_path / "nowhere")
        elif case == "bare-shaped-folder-with-a-commondir-link-to-nowhere":
            # Inside the project's work tree: a wrong search would answer about the project.
            nested = project / "nested.git"
            _plain_git(
                tmp_path, tmp_path, "init", "-q", "--bare", str(nested), check=True
            )
            (nested / "commondir").symlink_to(tmp_path / "nowhere")
            (nested / "sub").mkdir()
            project = nested
        else:
            copy = tmp_path / "copy"
            _plain_git(
                tmp_path, project, "worktree", "add", "-q", str(copy), check=True
            )
            (copy / "sub").mkdir(exist_ok=True)
            with (project / ".git/worktrees/copy/commondir").open("a") as shared:
                shared.write("\njunk\n")
            project = copy
        # Control step: plain git gives no answer here.
        plain = _plain_git(tmp_path, project, "status", "--porcelain", "--", ".")
        assert plain.returncode != 0, plain.stdout
    elif case.startswith("linked-worktree-work-tree-without-a-value"):
        _busy_repo(tmp_path, project)
        copy = tmp_path / "copy"
        _plain_git(tmp_path, project, "worktree", "add", "-q", str(copy), check=True)
        (copy / "sub").mkdir(exist_ok=True)
        if case.endswith("per-worktree-settings"):
            _append_settings(
                project / ".git", "[extensions]\n\tworktreeConfig = true\n"
            )
            (project / ".git/worktrees/copy/config.worktree").write_text(
                "[core]\n\tworktree\n", encoding="utf-8"
            )
        else:
            _append_settings(project / ".git", "[core]\n\tworktree\n")
        reason = OTHER_WORK_TREE
        project = copy
        # Control step: plain git gives no answer here.
        plain = _plain_git(tmp_path, project, "status", "--porcelain", "--", ".")
        assert plain.returncode != 0, plain.stdout
    else:
        _busy_repo(tmp_path, project)
        (tmp_path / "a-file").write_text("", encoding="utf-8")
        env = {"TMPDIR": str(tmp_path / "a-file")}
        reason = "the private git folder cannot be built"
    try:
        for folder in (project, project / "sub"):
            status = _guarded(
                tmp_path, folder, "status", "--porcelain", "--", ".", env=env
            )
            assert status.returncode == 4, (folder, status.stderr)
            assert status.stdout == ""
            assert _not_checked_lines(status) == [NOT_CHECKED + reason], status.stderr
            assert git_message in status.stderr
            asked = _guarded(tmp_path, folder, "is-repo", env=env)
            assert (asked.returncode, asked.stdout) == (4, "false\n"), asked.stderr
            assert _not_checked_lines(asked) == [NOT_CHECKED + reason], asked.stderr
            assert "safe.directory" not in status.stderr + asked.stderr
    finally:
        if closed is not None:
            closed.chmod(0o755)


FILTER_SETTING = '[filter "probe"]\n\tclean = cat\n'
FOUR_QUESTIONS = [
    ["status", "--porcelain", "--", "."],
    ["diff", "--shortstat", "--", "."],
    ["log", "-1", "--format=%ci %h %s"],
    ["ls-files", "--others", "--exclude-standard"],
]


@pytest.mark.parametrize(
    ("case", "filter_found"),
    [
        ("repository-settings", True),
        ("per-worktree-settings", True),
        ("user-settings", True),
        ("file-included-under-a-condition", True),
        ("file-included-by-an-included-file", True),
        pytest.param("included-file-that-cannot-be-read", True, marks=not_as_root),
        ("include-path-in-another-users-home", True),
        ("include-path-with-a-prefix-word", True),
        ("filter-name-with-an-equals-sign", True),
        ("fifty-one-included-files", True),
        ("included-file-without-a-filter", False),
        ("fifty-included-files", False),
        ("value-with-a-line-end", False),
    ],
)
def test_guarded_call_keeps_the_filter_rule(tmp_path, case, filter_found):
    project = _project(tmp_path)
    _busy_repo(tmp_path, project)
    folder = project
    user = tmp_path / "user-settings"
    included = tmp_path / "included"
    env = {"GIT_CONFIG_GLOBAL": str(user)}
    # A condition that does not hold for the project: git itself would not read the file.
    elsewhere = '[includeIf "gitdir:/somewhere/else/"]\n\tpath = '
    closed = None
    user.write_text("", encoding="utf-8")
    if case == "repository-settings":
        _append_settings(project / ".git", FILTER_SETTING)
    elif case == "per-worktree-settings":
        folder = tmp_path / "copy"
        _plain_git(tmp_path, project, "worktree", "add", "-q", str(folder), check=True)
        (project / ".git/worktrees/copy/config.worktree").write_text(
            FILTER_SETTING, encoding="utf-8"
        )
    elif case == "user-settings":
        user.write_text(FILTER_SETTING, encoding="utf-8")
    elif case == "file-included-under-a-condition":
        user.write_text(f"{elsewhere}{included}\n", encoding="utf-8")
        included.write_text(FILTER_SETTING, encoding="utf-8")
    elif case == "file-included-by-an-included-file":
        user.write_text(f"{elsewhere}{included}\n", encoding="utf-8")
        included.write_text("[include]\n\tpath = second\n", encoding="utf-8")
        (tmp_path / "second").write_text(FILTER_SETTING, encoding="utf-8")
    elif case == "included-file-that-cannot-be-read":
        user.write_text(f"{elsewhere}{included}\n", encoding="utf-8")
        included.write_text("", encoding="utf-8")
        closed = included
        closed.chmod(0o000)
    elif case == "include-path-in-another-users-home":
        user.write_text(f"{elsewhere}~nobody/settings\n", encoding="utf-8")
    elif case == "include-path-with-a-prefix-word":
        user.write_text(f"{elsewhere}%(prefix)/settings\n", encoding="utf-8")
    elif case == "filter-name-with-an-equals-sign":
        _append_settings(project / ".git", '[filter "a=b"]\n\tclean = cat\n')
    elif case == "included-file-without-a-filter":
        user.write_text(f"{elsewhere}{included}\n", encoding="utf-8")
        included.write_text("[probe]\n\tword = one\n", encoding="utf-8")
    elif case == "value-with-a-line-end":
        _append_settings(
            project / ".git", '[probe]\n\tword = "one\\ncore.worktree=/elsewhere"\n'
        )
    else:
        count = 51 if case == "fifty-one-included-files" else 50
        lines = []
        for number in range(count):
            one = tmp_path / f"included-{number}"
            one.write_text("[probe]\n\tword = one\n", encoding="utf-8")
            lines.append(
                f'[includeIf "gitdir:/somewhere/else/{number}/"]\n\tpath = {one}\n'
            )
        user.write_text("".join(lines), encoding="utf-8")
    try:
        for words in FOUR_QUESTIONS:
            result = _guarded(tmp_path, folder, *words, env=env)
            if filter_found and words[0] in ("status", "diff"):
                assert result.returncode == 4, (words, result.stderr)
                assert result.stdout == ""
                assert _not_checked_lines(result) == [NOT_CHECKED + FILTER_REASON]
            else:
                assert result.returncode == 0, (words, result.stderr)
                assert _not_checked_lines(result) == []
                if folder == project:
                    assert result.stdout, words
    finally:
        if closed is not None:
            closed.chmod(0o644)


# --- The scan asks git only through the guarded call. ---


def _changed_repo(tmp_path, project, title="first"):
    """A repository with one commit, then one changed file and one new file."""
    _repo(tmp_path, project, commit=None)
    (project / "f.txt").write_text("one\n", encoding="utf-8")
    _plain_git(tmp_path, project, "add", "f.txt", check=True)
    _plain_git(tmp_path, project, *IDENTITY, "commit", "-qm", title, check=True)
    _change(project)


def _change(folder):
    (folder / "f.txt").write_text("one\ntwo\n", encoding="utf-8")
    (folder / "new.txt").write_text("new\n", encoding="utf-8")


def _failing_git(tmp_path, word):
    """A stand-in `git` that fails with a message when one argument is `word`."""
    return _stand_in(
        tmp_path,
        "git",
        'for a in "$@"; do\n'
        f'  if [ "$a" = {word} ]; then echo "stand-in failure" >&2; exit 1; fi\n'
        'done\nexec {real} "$@"',
    )


def test_scan_starts_git_only_through_the_guarded_call(tmp_path):
    # Static part: outside comments, the word git stands only inside quoted text.
    for line in BOOTSTRAP_SCAN.read_text(encoding="utf-8").splitlines():
        if line.lstrip().startswith("#"):
            continue
        outside_quotes = re.sub(r"'[^']*'|\"[^\"]*\"", "", line)
        assert not re.search(r"\bgit\b", outside_quotes), line
    # Run part: every git start has a private git folder.
    project = _project(tmp_path)
    _changed_repo(tmp_path, project)
    record = tmp_path / "record"
    recording = (
        f"{{{{ printf 'ARGS'; printf ' %s' \"$@\"; printf '\\n'; env | grep '^GIT_'; "
        f"printf 'END\\n'; }}}} >> {shlex.quote(str(record))}\n"
        'exec {real} "$@"'
    )
    result = _run_scan(tmp_path, project, env=_stand_in(tmp_path, "git", recording))
    assert result.returncode == 0, result.stderr
    assert json.loads(result.stdout)["git"]["is_repo"] is True
    calls = _recorded_git_calls(record)
    assert len(calls) >= 4
    for arguments, env in calls:
        folder = Path(env.get("GIT_DIR", str(project)))
        assert folder.is_absolute(), arguments
        assert project not in (folder, *folder.parents), arguments


def test_scan_reports_the_four_git_fields(tmp_path):
    project = _project(tmp_path)
    _changed_repo(tmp_path, project, title="the title")
    copy = tmp_path / "copy"
    _plain_git(tmp_path, project, "worktree", "add", "-q", str(copy), check=True)
    _change(copy)
    bare = tmp_path / "bare.git"
    subprocess.run(
        ["git", "clone", "-q", "--bare", str(project), str(bare)],
        env=_scan_env(tmp_path, tmp_path / "home"),
        check=True,
        capture_output=True,
    )
    bare_copy = tmp_path / "bare-copy"
    _plain_git(tmp_path, bare, "worktree", "add", "-q", str(bare_copy), check=True)
    _change(bare_copy)
    for folder in (project, copy, bare_copy):
        result = _run_scan(tmp_path, folder)
        assert result.returncode == 0, result.stderr
        git = json.loads(result.stdout)["git"]
        assert git["is_repo"] is True, folder
        assert (git["dirty_files"], git["untracked"]) == (2, 1), folder
        assert git["unstaged"], folder
        assert git["last_commit"].endswith("the title"), folder
        assert result.stderr == "", folder


@pytest.mark.parametrize(
    "setting",
    [
        "[core]\n\trepositoryformatversion = 2\n",
        "[core]\n\tworktree = {elsewhere}\n",
        "[core]\n\tbare = true\n",
    ],
    ids=["format-version-2", "work-tree-elsewhere", "bare-true"],
)
def test_scan_names_a_repository_it_does_not_check(tmp_path, setting):
    project = _project(tmp_path)
    _changed_repo(tmp_path, project)
    (project / "sub").mkdir()
    (tmp_path / "elsewhere").mkdir()
    _append_settings(
        project / ".git", setting.replace("{elsewhere}", str(tmp_path / "elsewhere"))
    )
    for folder in (project, project / "sub"):
        result = _run_scan(tmp_path, folder)
        assert result.returncode == 0, result.stderr
        assert json.loads(result.stdout)["git"] == {"is_repo": False}
        assert len(_not_checked_lines(result)) == 1, result.stderr
        assert _named_on_stderr(result, "git repository check in", str(folder))


def test_scan_names_a_missing_guarded_call(tmp_path):
    project = _project(tmp_path)
    _changed_repo(tmp_path, project)
    alone = tmp_path / "alone"
    alone.mkdir()
    shutil.copy(BOOTSTRAP_SCAN, alone / BOOTSTRAP_SCAN.name)
    result = subprocess.run(
        ["bash", str(alone / BOOTSTRAP_SCAN.name), str(project)],
        env=_scan_env(tmp_path, tmp_path / "home"),
        cwd=tmp_path,
        capture_output=True,
        text=True,
        timeout=30,
    )
    assert result.returncode == 0, result.stderr
    assert json.loads(result.stdout)["git"] == {"is_repo": False}
    assert _named_on_stderr(result, "git repository check in", str(project))


@pytest.mark.parametrize(
    ("word", "place"),
    [("ls-files", "git untracked files in"), ("log", "git last commit in")],
)
def test_scan_names_a_failed_listing_or_log(tmp_path, word, place):
    project = _project(tmp_path)
    _changed_repo(tmp_path, project)
    result = _run_scan(tmp_path, project, env=_failing_git(tmp_path, word))
    assert result.returncode == 0, result.stderr
    git = json.loads(result.stdout)["git"]
    assert git["is_repo"] is True
    assert (git["untracked"], git["last_commit"] == "") in ((0, False), (1, True))
    assert "stand-in failure" in result.stderr
    assert _named_on_stderr(result, place, str(project))
    # No commits yet is normal: nothing is named.
    empty = _project(tmp_path, "empty")
    _repo(tmp_path, empty, commit=None)
    result = _run_scan(tmp_path, empty)
    assert result.returncode == 0, result.stderr
    assert json.loads(result.stdout)["git"]["last_commit"] == ""
    assert result.stderr == ""


def test_scan_runs_only_its_own_guarded_call(tmp_path):
    project = _project(tmp_path)
    _changed_repo(tmp_path, project)
    outside = tmp_path / "outside"
    (outside / "scripts").mkdir(parents=True)
    for script in (BOOTSTRAP_SCAN, GUARDED_GIT):
        shutil.copy(script, outside / "scripts" / script.name)
    marker = tmp_path / "MARK"
    (project / "scripts").mkdir()
    plant = project / "scripts" / GUARDED_GIT.name
    plant.write_bytes(_plant(tmp_path, marker).read_bytes())
    env = _scan_env(tmp_path, tmp_path / "home")
    relative = f"scripts/{GUARDED_GIT.name}"
    # Control step: the plant runs when it is started by that relative path in the project.
    subprocess.run(["bash", relative], env=env, cwd=project, check=True)
    assert marker.exists(), "control failed: the plant did not run"
    marker.unlink()
    result = subprocess.run(
        ["bash", f"scripts/{BOOTSTRAP_SCAN.name}", str(project)],
        env=env,
        cwd=outside,
        capture_output=True,
        text=True,
        timeout=30,
    )
    assert result.returncode == 0, result.stderr
    assert json.loads(result.stdout)["git"]["is_repo"] is True
    assert not marker.exists()


PARSER = BOOTSTRAP_SCAN.with_name("parse_session_log.py")


def _run_parser(log, *args):
    return subprocess.run(
        [sys.executable, "-I", str(PARSER), str(log), *args],
        capture_output=True,
        text=True,
        timeout=30,
    )


def _message(role, text):
    return json.dumps({"type": role, "message": {"role": role, "content": text}})


def test_parser_returns_no_turns_for_zero_or_less(tmp_path):
    log = tmp_path / "session.jsonl"
    log.write_text(
        _message("user", "one") + "\n" + _message("assistant", "two") + "\n",
        encoding="utf-8",
    )
    for turns in ("0", "-3"):
        result = _run_parser(log, "--turns", turns)
        assert result.returncode == 0, result.stderr
        out = json.loads(result.stdout)
        assert out["turns"] == []
        assert out["returned_turns"] == 0
        assert out["turn_count"] == 2
    # Without --turns both messages still come back.
    out = json.loads(_run_parser(log).stdout)
    assert [turn["text"] for turn in out["turns"]] == ["one", "two"]


def test_parser_skips_lines_that_are_not_messages(tmp_path):
    log = tmp_path / "session.jsonl"
    log.write_bytes(
        b"\n".join(
            [
                b"null",
                b"5",
                b"[]",
                b'{"type":"user","message":null}',
                b'{"type":"user","message":{"content":[{"type":"text","text":5}]}}',
                _message("user", "good").encode(),
                # The last line is cut inside a two-byte character.
                b'{"type":"user","message":{"content":"caf\xc3',
            ]
        )
    )
    result = _run_parser(log)
    assert result.returncode == 0, result.stderr
    out = json.loads(result.stdout)
    assert [turn["text"] for turn in out["turns"]] == ["good"]


SKILL_DIR = BOOTSTRAP_SCAN.parents[1]
QUOTING = (
    "In every command you run or suggest, write each path that comes from the user, "
    "the scan or the disk in single quotes, and write a single quote inside it as `'\\''`."
)
ROUTING = (
    "List and route by every place that any message on stderr names, `find` and git "
    "messages included: `~/.claude` paths go to claude-sessions, `.superclaude` paths "
    "to project-memory, whatever is about git to git-state, everything else to "
    "pipeline-artifacts."
)


FILTER_REASON = "a git filter program may be set"
NO_GIT_STATE = (
    "When a `could not fully check:` line ends with `a git filter program may be set`, "
    "do not start git-state for that project and run no git command there yourself: "
    "git status and git diff would start that program."
)


def _skill_text():
    return (SKILL_DIR / "SKILL.md").read_text(encoding="utf-8")


def _investigator_prompt(heading):
    """The fenced prompt of one investigator section of refs/investigators.md."""
    text = (SKILL_DIR / "refs/investigators.md").read_text(encoding="utf-8")
    section = text.split(f"\n## {heading}\n", 1)[1].split("\n## ", 1)[0]
    return section.split("```\n", 1)[1].split("\n```", 1)[0]


def test_skill_names_no_personal_folder():
    for path in sorted(SKILL_DIR.rglob("*.md")):
        assert "~/workspace" not in path.read_text(encoding="utf-8"), path


def test_quoting_sentence_is_in_all_four_places():
    assert QUOTING in _skill_text()
    for heading in ("1. pipeline-artifacts", "2. claude-sessions", "4. git-state"):
        assert QUOTING in _investigator_prompt(heading), heading


GUARDED_LINE = "- '<SCRIPTS_DIR>/guarded_git.sh' '<PROJECT_PATH>' "
SIX_QUESTIONS = [
    "status --short",
    "diff --stat",
    "diff --stat --staged",
    "log -10 --oneline",
    "stash list",
    "branch --show-current",
]
ONLY_THROUGH_THE_SCRIPT = (
    "Run git only through this script. Never run git yourself, in this project or in a "
    "folder inside it, and never ask for a signature to be shown or checked."
)
NOT_INSTALLED = (
    'run no command and return only "git state not checked: guarded_git.sh is not '
    'installed"'
)
STOP_AFTER_NOT_CHECKED = (
    "Run the first command alone. If any command prints a line that starts with "
    "`guarded_git.sh: not checked:`, run no other command, and return only "
    '"git state not checked: " followed by the reason that line gives; for a filter '
    'that is "git state not checked: a git filter program may be set".'
)
NOT_A_REPOSITORY = (
    "When the first command ends with status 3 and prints nothing, run no other "
    'command and return only "not a git repository".'
)
ONE_FAILED_QUESTION = (
    "When git itself fails on one question, name that question as not checked, never "
    "as clean, and go on with the others."
)


def test_git_prompt_runs_git_only_through_the_guarded_call():
    prompt = _investigator_prompt("4. git-state")
    commands = [ln for ln in prompt.splitlines() if ln.startswith("- ") and "git" in ln]
    assert commands == [GUARDED_LINE + question for question in SIX_QUESTIONS]
    assert ONLY_THROUGH_THE_SCRIPT in prompt
    assert NOT_INSTALLED in prompt
    for line in prompt.splitlines():
        for banned in ("git -C", "git -c", ".claude/skills/"):
            assert banned not in line, line


def test_git_prompt_stops_after_a_not_checked_line():
    prompt = _investigator_prompt("4. git-state")
    assert STOP_AFTER_NOT_CHECKED in prompt
    assert prompt.index(STOP_AFTER_NOT_CHECKED) < prompt.index("Return:")
    assert NOT_A_REPOSITORY in prompt
    assert ONE_FAILED_QUESTION in prompt


def test_skill_says_git_runs_only_through_the_guarded_call():
    skill = _skill_text()
    after = (
        "Never repeat or propose git's `safe.directory` advice, whether it comes from "
        "the scan or an investigator; list the project under 'What I could not "
        "determine'. "
    )
    assert (
        after + "The scan and the git-state investigator ask git only through "
        "`~/.claude/skills/sc-crash-recovery/scripts/guarded_git.sh`; the reasons are "
        "in `refs/git-guard.md`. Run no git command in a scanned project yourself. The "
        "git counts are taken without the project's own git settings and without "
        "settings the user includes under a condition on its folder, so where either "
        "sets line-ending or file-mode rules they can differ from what git prints "
        "there. Give the git-state investigator, as `<SCRIPTS_DIR>`, the absolute path "
        "of the folder you started the scan from."
    ) in skill
    assert (
        "When that file does not exist, run the project copy "
        "`.claude/skills/sc-crash-recovery/scripts/bootstrap_scan.sh` the same way, "
        "but only when it does not lie inside a scanned project; when it does, run no "
        "scan, start no git-state investigator, and list the scan and the git state as "
        "not checked under 'What I could not determine'."
    ) in skill


def test_skill_names_the_installed_scripts():
    skill = _skill_text()
    assert "~/.claude/skills/sc-crash-recovery/scripts/bootstrap_scan.sh" in skill
    assert "--since" in skill
    assert (
        "~/.claude/skills/sc-crash-recovery/scripts/parse_session_log.py"
        in _investigator_prompt("2. claude-sessions")
    )


def test_skill_routes_by_every_named_place():
    assert ROUTING in _skill_text()


def test_skill_example_keeps_folder_names_with_spaces_apart():
    skill = _skill_text()
    assert (
        "mapfile -d '' -t PROJECTS < <(find '<folder>' -maxdepth 1 -mindepth 1 -type d -print0)"
        in skill
    )
    assert "PROJECTS=$(" not in skill


def test_skill_starts_no_git_investigator_when_a_filter_is_set():
    # Once in the scan step and once in the fallback table.
    assert _skill_text().count(NO_GIT_STATE) == 2


def test_sessions_prompt_reads_only_the_listed_logs():
    assert (
        "Read only the session files listed above and never list the folder yourself: "
        "it can hold the sessions of another project."
        in _investigator_prompt("2. claude-sessions")
    )


# --- One test case per entry of the list in refs/git-guard.md. ---

GUARD_LIST = SKILL_DIR / "refs/git-guard.md"
ON_STATUS = ["status", "--porcelain", "--", "."]
ON_DIFF = ["diff", "--shortstat", "--", "."]
ON_LOG = ["log", "-1", "--format=%ci %h %s"]


def _helper_command_lines(project):
    """The command lines of the git-state prompt, with its two placeholders filled in."""
    prompt = _investigator_prompt("4. git-state")
    lines = [ln[2:] for ln in prompt.splitlines() if ln.startswith(GUARDED_LINE)]
    assert len(lines) == len(SIX_QUESTIONS)
    return [
        ln.replace("<SCRIPTS_DIR>", str(GUARDED_GIT.parent)).replace(
            "<PROJECT_PATH>", str(project)
        )
        for ln in lines
    ]


def _run_helper_line(tmp_path, project, line, env=None):
    """Run one command line of the prompt as a shell would, from inside the project."""
    return subprocess.run(
        ["bash", "-c", line],
        env={**_scan_env(tmp_path, tmp_path / "home"), **(env or {})},
        cwd=project,
        capture_output=True,
        text=True,
        timeout=30,
    )


def _fsmonitor(plant):
    return f"[core]\n\tfsmonitor = {plant}\n"


def _newer(path):
    """The same content with a newer time: git has to rewrite its index for it."""
    stamp = path.stat().st_mtime + 10
    os.utime(path, (stamp, stamp))


def _unchanged_repo(tmp_path, attributes=None):
    """A repository whose file `f.txt` is committed and not changed."""
    project = _project(tmp_path)
    _repo(tmp_path, project, commit=None)
    (project / "f.txt").write_text("one\n", encoding="utf-8")
    if attributes:
        (project / ".gitattributes").write_text(attributes, encoding="utf-8")
    _plain_git(tmp_path, project, "add", ".", check=True)
    _plain_git(tmp_path, project, *IDENTITY, "commit", "-qm", "file", check=True)
    return project


# Each builder gets the planted program and returns the repository, the plain git
# question that starts the program, and a step to repeat before each question (or None).


def _entry_fsmonitor(tmp_path, plant):
    project = _project(tmp_path)
    _changed_repo(tmp_path, project)
    _append_settings(project / ".git", _fsmonitor(plant))
    return project, ON_STATUS, None


def _entry_hooks_folder(tmp_path, plant):
    project = _unchanged_repo(tmp_path)
    hooks = project / ".git/hooks"
    hooks.mkdir(exist_ok=True)
    shutil.copy(plant, hooks / "post-index-change")
    return project, ON_STATUS, lambda: _newer(project / "f.txt")


def _entry_hooks_path(tmp_path, plant):
    project = _unchanged_repo(tmp_path)
    hooks = tmp_path / "hooks"
    hooks.mkdir()
    shutil.copy(plant, hooks / "post-index-change")
    _append_settings(project / ".git", f"[core]\n\thooksPath = {hooks}\n")
    return project, ON_STATUS, lambda: _newer(project / "f.txt")


def _filter_entry(tmp_path, plant, key):
    project = _unchanged_repo(tmp_path, attributes="f.txt filter=probe\n")
    _append_settings(project / ".git", f'[filter "probe"]\n\t{key} = {plant}\n')
    (project / "f.txt").write_text("one and more\n", encoding="utf-8")
    return project, ON_DIFF, None


def _entry_filter_clean(tmp_path, plant):
    return _filter_entry(tmp_path, plant, "clean")


def _entry_filter_process(tmp_path, plant):
    return _filter_entry(tmp_path, plant, "process")


def _entry_gpg_program(tmp_path, plant):
    project = _unchanged_repo(tmp_path)
    env = _scan_env(tmp_path, tmp_path / "home")

    def git(*args, **kwargs):
        return subprocess.run(
            ["git", "-C", str(project), *args],
            env=env,
            capture_output=True,
            check=True,
            **kwargs,
        ).stdout

    # The same commit again with a made-up signature: no key is needed to build it.
    head, body = git("cat-file", "commit", "HEAD").split(b"\n\n", 1)
    signature = b"gpgsig -----BEGIN PGP SIGNATURE-----\n \n made up\n -----END PGP SIGNATURE-----"
    signed = git(
        "hash-object",
        "-t",
        "commit",
        "-w",
        "--stdin",
        input=head + b"\n" + signature + b"\n\n" + body,
    )
    git("update-ref", "HEAD", signed.decode().strip())
    _append_settings(
        project / ".git", f"[log]\n\tshowSignature = true\n[gpg]\n\tprogram = {plant}\n"
    )
    return project, ON_LOG, None


def _entry_partial_clone(tmp_path, plant):
    env = _scan_env(tmp_path, tmp_path / "home")

    def git(*args):
        subprocess.run(["git", *args], env=env, capture_output=True, check=True)

    source = _unchanged_repo(tmp_path)
    source = source.rename(tmp_path / "source")
    git("-C", str(source), "config", "uploadpack.allowFilter", "true")
    project = tmp_path / "project"
    # The copy has the commit and its file list, not the content of f.txt.
    git(
        "clone",
        "-q",
        "--filter=blob:none",
        "--no-checkout",
        f"file://{source}",
        str(project),
    )
    git("-C", str(project), "read-tree", "HEAD")
    (project / "f.txt").write_text("one and more\n", encoding="utf-8")
    git("-C", str(project), "config", "protocol.ext.allow", "always")
    git("-C", str(project), "config", "remote.origin.url", f"ext::{plant}")
    return project, ON_DIFF, None


def _entry_nested_repository(tmp_path, plant):
    inner = _unchanged_repo(tmp_path).rename(tmp_path / "inner")
    project = _unchanged_repo(tmp_path)
    _plain_git(
        tmp_path,
        project,
        "-c",
        "protocol.file.allow=always",
        "submodule",
        "add",
        "-q",
        str(inner),
        "sub",
        check=True,
    )
    _plain_git(tmp_path, project, *IDENTITY, "commit", "-qm", "submodule", check=True)
    # The program is named only in the nested repository's own settings.
    _plain_git(
        tmp_path, project / "sub", "config", "core.fsmonitor", str(plant), check=True
    )
    return project, ON_STATUS, None


def _included_file(tmp_path, plant):
    included = tmp_path / "included-settings"
    included.write_text(_fsmonitor(plant), encoding="utf-8")
    return included


def _entry_include_path(tmp_path, plant):
    project = _project(tmp_path)
    _changed_repo(tmp_path, project)
    included = _included_file(tmp_path, plant)
    _append_settings(project / ".git", f"[include]\n\tpath = {included}\n")
    return project, ON_STATUS, None


def _entry_include_if(tmp_path, plant):
    project = _project(tmp_path)
    _changed_repo(tmp_path, project)
    included = _included_file(tmp_path, plant)
    _append_settings(
        project / ".git", f'[includeIf "gitdir:{project}/"]\n\tpath = {included}\n'
    )
    return project, ON_STATUS, None


def _entry_worktree_config(tmp_path, plant):
    project = _project(tmp_path)
    _changed_repo(tmp_path, project)
    _append_settings(project / ".git", "[extensions]\n\tworktreeConfig = true\n")
    (project / ".git/config.worktree").write_text(_fsmonitor(plant), encoding="utf-8")
    return project, ON_STATUS, None


def _entry_gitdir_file(tmp_path, plant):
    project = _project(tmp_path)
    _changed_repo(tmp_path, project)
    store = _git_file_to(tmp_path, project, tmp_path / "store.git")
    _append_settings(store, _fsmonitor(plant))
    return project, ON_STATUS, None


# case id (as the list names it) -> builder
PLANTED_ENTRIES = {
    "fsmonitor": _entry_fsmonitor,
    "hooks-folder": _entry_hooks_folder,
    "hooks-path": _entry_hooks_path,
    "filter-clean": _entry_filter_clean,
    "filter-process": _entry_filter_process,
    "gpg-program": _entry_gpg_program,
    "partial-clone": _entry_partial_clone,
    "nested-repository": _entry_nested_repository,
    "include-path": _entry_include_path,
    "include-if": _entry_include_if,
    "worktree-config": _entry_worktree_config,
    "gitdir-file": _entry_gitdir_file,
}


@pytest.mark.parametrize("entry", PLANTED_ENTRIES)
def test_no_entry_of_the_guard_list_starts_a_program(tmp_path, entry):
    marker = tmp_path / "MARK"
    folder, control, again = PLANTED_ENTRIES[entry](tmp_path, _plant(tmp_path, marker))
    if again:
        again()
    assert not marker.exists(), "the program ran while the repository was built"
    # Control step: plain git, asked one of the ten questions, does start the program.
    _plain_git(tmp_path, folder, *control)
    assert marker.exists(), "control failed: plain git did not start the program"
    marker.unlink()
    if again:
        again()
    result = _run_scan(tmp_path, folder)
    assert result.returncode == 0, result.stderr
    json.loads(result.stdout)
    assert not marker.exists(), "the scan started the program"
    for line in _helper_command_lines(folder):
        _run_helper_line(tmp_path, folder, line)
        assert not marker.exists(), line


# One concrete name per row of the list whose proof is "not visible".
UNSEEN_SETTINGS = [
    "diff.external",
    "diff.probe.command",
    "diff.probe.textconv",
    "format.pretty",
    "pretty.probe",
    "filter.probe.smudge",
    "core.pager",
    "pager.log",
    "gpg.x509.program",
    "core.sshCommand",
    "alias.probe",
    "core.gitProxy",
    "credential.helper",
    "core.askPass",
    "http.proxy",
    "url.probe.insteadOf",
    "core.editor",
    "sequence.editor",
    "core.alternateRefsCommand",
    "merge.probe.driver",
    "difftool.probe.cmd",
    "difftool.probe.path",
    "diff.tool",
    "diff.guitool",
    "mergetool.probe.cmd",
    "mergetool.probe.path",
    "merge.tool",
    "merge.guitool",
    "browser.probe.cmd",
    "browser.probe.path",
    "web.browser",
    "help.browser",
    "man.probe.cmd",
    "man.probe.path",
    "man.viewer",
    "gc.recentObjectsHook",
    "uploadpack.packObjectsHook",
    "gpg.ssh.defaultKeyCommand",
    "guitool.probe.cmd",
    "interactive.diffFilter",
    "sendemail.smtpServer",
    "sendemail.toCmd",
    "sendemail.ccCmd",
    "sendemail.headerCmd",
    "imap.tunnel",
    "instaweb.httpd",
    "instaweb.browser",
    "tar.probe.command",
    "remote.probe.uploadpack",
    "remote.probe.receivepack",
    "remote.probe.vcs",
    "remote.probe.proxy",
    "remote.probe.pushurl",
    "fetch.bundleURI",
    "bundle.probe.uri",
    "submodule.probe.update",
    "submodule.probe.url",
    "core.attributesFile",
    "core.excludesFile",
    "diff.orderFile",
    "mailmap.file",
    "blame.ignoreRevsFile",
    "commit.template",
    "fsck.skipList",
    "receive.fsck.skipList",
    "gitcvs.logFile",
]


@pytest.mark.parametrize("name", UNSEEN_SETTINGS)
def test_repository_settings_are_not_visible_to_guarded_git(tmp_path, name):
    project = _project(tmp_path)
    _changed_repo(tmp_path, project)
    marker = tmp_path / "MARK"
    value = str(_plant(tmp_path, marker))
    _plain_git(tmp_path, project, "config", name, value, check=True)
    # Control step: plain git, asked in the repository, reads the setting.
    control = _plain_git(tmp_path, project, "config", "--get", name)
    assert control.stdout == value + "\n", control.stderr
    # The stand-in asks the real git, in the environment it was started with, for the
    # setting, writes down the answer and its status, and then does what it was asked.
    record = tmp_path / "record"
    env = _stand_in(
        tmp_path,
        "git",
        f"answer=$({{real}} config --get {name})\n"
        f'printf \'%s status=%s\\n\' "$answer" "$?" >> {shlex.quote(str(record))}\n'
        'exec {real} "$@"',
    )

    def recorded():
        return (
            record.read_text(encoding="utf-8").splitlines() if record.exists() else []
        )

    result = _run_scan(tmp_path, project, env=env)
    assert result.returncode == 0, result.stderr
    assert json.loads(result.stdout)["git"]["is_repo"] is True
    seen = len(recorded())
    assert seen >= 1, "the scan started no git"
    for line in _helper_command_lines(project):
        _run_helper_line(tmp_path, project, line, env=env)
        assert len(recorded()) > seen, line
        seen = len(recorded())
    for answer in recorded():
        assert value not in answer, answer
    assert not marker.exists()


def _guard_list_rows():
    """The cells of every row of the table under `## The list`."""
    text = GUARD_LIST.read_text(encoding="utf-8")
    table = text.split("\n## The list\n", 1)[1].split("\n## ", 1)[0]
    rows = [ln for ln in table.splitlines() if ln.startswith("|")][2:]
    return [[cell.strip() for cell in ln.strip().strip("|").split("|")] for ln in rows]


def test_every_guard_entry_names_an_existing_test():
    planted = "test_no_entry_of_the_guard_list_starts_a_program"
    unseen = "test_repository_settings_are_not_visible_to_guarded_git"
    assert len(set(UNSEEN_SETTINGS)) == len(UNSEEN_SETTINGS)
    cases = {planted: set(PLANTED_ENTRIES), unseen: set(UNSEEN_SETTINGS)}
    proof_of = {planted: "planted", unseen: "not visible"}
    named = {planted: set(), unseen: set()}
    rows = _guard_list_rows()
    assert rows
    for cells in rows:
        assert len(cells) == 6, cells
        proof, test = cells[4], cells[5]
        assert proof in ("planted", "not visible"), cells
        match = re.fullmatch(r"(test_\w+)\[(.+)\]", test)
        assert match, cells
        function, case = match.groups()
        assert callable(globals().get(function)), cells
        assert function in cases and case in cases[function], cells
        assert proof_of[function] == proof, cells
        assert case not in named[function], cells
        named[function].add(case)
    # Every case of the two tests is the proof of some row.
    assert named == cases
