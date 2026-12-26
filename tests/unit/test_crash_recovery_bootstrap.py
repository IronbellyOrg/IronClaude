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
        "Bash(git status *)",
        "Bash(git ls-files *)",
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


def test_git_prompt_turns_fsmonitor_off():
    assert (
        "Pass `-c core.fsmonitor=false` to every git command you run."
        in _investigator_prompt("4. git-state")
    )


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


def test_git_prompt_checks_for_a_filter_first():
    prompt = _investigator_prompt("4. git-state")
    check = (
        "git -c core.fsmonitor=false -C '<PROJECT_PATH>' config --name-only "
        "--get-regexp '^filter\\..*\\.(clean|process)$'"
    )
    assert check in prompt
    assert prompt.index(check) < prompt.index("status --short")
    assert "run no other git command" in prompt


def test_git_prompt_fetches_nothing_and_writes_no_index():
    assert (
        "Set `GIT_NO_LAZY_FETCH=1` and `GIT_OPTIONAL_LOCKS=0` in the environment of "
        "every git command you run, and pass `-c core.hooksPath=/dev/null "
        "-c diff.autoRefreshIndex=false` to each."
    ) in _investigator_prompt("4. git-state")


def test_git_prompt_enters_no_nested_repository_and_checks_no_signature():
    prompt = _investigator_prompt("4. git-state")
    assert (
        "Pass `-c submodule.recurse=false -c log.showSignature=false` to each as well."
        in prompt
    )
    for command in ("status --short", "diff --stat", "diff --stat --staged"):
        assert f"{command} --ignore-submodules=all\n" in prompt, command


def test_sessions_prompt_reads_only_the_listed_logs():
    assert (
        "Read only the session files listed above and never list the folder yourself: "
        "it can hold the sessions of another project."
        in _investigator_prompt("2. claude-sessions")
    )
