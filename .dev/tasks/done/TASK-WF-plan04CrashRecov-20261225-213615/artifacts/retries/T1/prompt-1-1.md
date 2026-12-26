5f7d05ecd8af4516aee868cbe98619e3cc9eb036
Review one task for spec compliance.

Task brief: 
## Task 1: Add the failing tests and the guard tests for the scan

In `tests/unit/test_crash_recovery_bootstrap.py`, add a small helper that gives the session log folder name by the launcher's rule (the physical path of the project, every byte that is not an ASCII letter or digit replaced by `-`; the rule of `src/superclaude/skills/ccsession-tag/scan_sessions.py` line 44), and use it in the two places that build the name today (lines 196 and 248). Then add the tests below. They use `_scan_env`, `_run_scan` and `_project`; a test that needs another home folder or another `PATH` passes its own values on top of `_scan_env`. Git repositories are made as in `test_bootstrap_scan_empty_and_large_inventories` (lines 227-244), with the same environment.

Tests that must fail on the unchanged scan:

- `test_session_folder_name_uses_the_launcher_rule`: a project folder named `my_app.v2 x`, and a link to it; the session log folder under the temporary home is named by the helper from the physical path. The scan is run on the link. `session_log_dir_exists` is true and `recent_sessions` holds the log's full path.
- `test_unreadable_folder_does_not_stop_the_scan` (skipped for root): the project holds `ok/manifest.json` and a folder `blocked` with mode 000 (mode restored at the end). Exit 0, `recent_manifests` holds `ok/manifest.json`, stderr holds a line that starts `could not fully check:`, and stderr names the folder `blocked`.
- `test_failing_find_does_not_stop_the_scan`: a stand-in `find` placed first on `PATH` that runs the real `find` with the same arguments and then exits 1 (this works for any user). Exit 0, `recent_manifests` still holds the project's manifest, and stderr holds a `could not fully check:` line.
- `test_unreadable_execution_log_is_named` (skipped for root): `.dev/releases/current/r1/execution-log.jsonl` with mode 000 beside a readable `manifest.json`. Exit 0, stdout parses as JSON, the sprint row `r1` is present with `manifest` equal to `present`, and stderr holds a `could not fully check:` line that names the log file.
- `test_closed_session_log_folder_is_named` (skipped for root): the session log folder under the temporary home has mode 000. Exit 0, `recent_sessions` is an empty list, and stderr holds a `could not fully check:` line that names that folder. The test also creates the folder under the name today's scan builds (`-`, then the path without its first `/`, each `/` replaced by `-`) and closes it the same way, so the unchanged scan stops there; both modes are restored at the end, and only the helper's folder is asserted (F1).
- `test_closed_superclaude_folder_is_named` (skipped for root): the project holds `.superclaude/memory/one.md` and `.superclaude` has mode 000 (mode restored at the end). Exit 0, stdout parses as JSON, and stderr names `.superclaude` and holds a `could not fully check:` line. The unchanged scan stops at this folder (F2).
- `test_closed_claude_projects_folder_is_named` (skipped for root): `.claude/projects` under the temporary home has mode 000 (mode restored at the end). Exit 0, stdout parses as JSON, and stderr holds a `could not fully check:` line that names `.claude/projects`. The unchanged scan prints nothing on stderr (F6).
- `test_worktree_and_subfolder_are_repositories`: a repository with one commit, a linked working copy of it (`git worktree add`), and a subfolder `sub` beside a folder `other`; one new file in each of `sub` and `other`. The scan of the linked working copy and the scan of `sub` both give `git.is_repo` true; for `sub`, `git.dirty_files` and `git.untracked` are both 1 (the file in `other` is not counted).
- `test_refused_repository_is_named_from_a_subfolder`: a repository with a subfolder `sub`, then an invalid line added to `.git/config`, and the scan run on `sub`. Exit 0, stdout parses as JSON, `git` equals `{"is_repo": false}`, and stderr holds git's message and a line that starts `could not fully check: git repository check`. The unchanged scan prints nothing on stderr (F3).
- `test_failing_git_status_is_named`: a repository with one commit, and a stand-in `git` placed first on `PATH` that prints `stand-in failure` on stderr and exits 1 when one of its arguments is `status`, and otherwise runs the real `git` with the same arguments. Exit 0, stdout parses as JSON, `git.is_repo` is true, and stderr holds `stand-in failure` and a line that starts `could not fully check: git status`. The unchanged scan prints nothing on stderr (F5).
- `test_output_is_json_for_hostile_text`: a repository whose last commit title holds `\d`, a double quote and a tab; a sprint folder under `.dev/releases/current` whose name holds a backslash, with an `execution-log.jsonl` whose last line holds a backslash and a double quote and has no line end; and a `manifest.json` under a folder whose name holds a line end and a space. Exit 0, stdout parses as JSON, `git.last_commit` ends with the exact title, the sprint row's `name` and `last_log_event` equal the folder name and the log line, and `recent_manifests` holds the exact relative path.
- `test_long_log_line_stays_json`: the last line of an `execution-log.jsonl` is `a` and then 400 double quotes. Exit 0, stdout parses as JSON, and `last_log_event` is `a` and then 299 double quotes. The unchanged scan's cut leaves a lone backslash, so its stdout does not parse (F4).
- `test_home_with_a_space_lists_whole_session_paths`: the temporary home folder is named `ho me`. `recent_sessions` holds the full path of the session log. The log is written under both folder names, the helper's and today's (as in the closed-folder test), so the unchanged scan finds it and cuts its path at the space; only the helper's path is asserted, and no other test uses today's name (F1).
- `test_failed_helper_ends_the_scan`: a stand-in `python3` placed first on `PATH` that exits 1 when its arguments hold `last_log_event` and otherwise runs the real `python3` with the same arguments; the project has one sprint folder. The scan exits non-zero.
- `test_planted_git_program_is_not_run`: a repository whose `core.fsmonitor` setting is `touch <marker>; echo`. Control step first, as in `tests/sweep/test_git_config_hole.py` lines 92-96: a plain `git status` in that repository creates the marker (the test fails with "control failed" when it does not; it is never skipped), and the marker is removed. Then the scan runs and the marker does not exist afterwards. The probe recorded in `./artifacts/codegraph-grounding.md` shows that the installed git (2.47.3) runs the planted program, so the control step passes on this machine.

Guard tests, which pass before and after the fix:

- `test_plain_folder_is_not_a_repository`: `git` equals `{"is_repo": false}`.
- `test_repository_without_commits`: after `git init` only, exit 0, `git.is_repo` is true and `git.last_commit` is an empty string.
- `test_stderr_is_empty_when_nothing_is_wrong`: a readable project with a `.dev/tasks/to-do` folder and no session log folder, and a second readable project with no `.dev` folder (F6); for each, exit 0 and stderr is empty.
- `test_empty_folders_give_empty_lists`: with an empty `.dev/releases/current` and an empty `.dev/tasks/to-do`, `sprints`, `tasks.recent_modified` and the four `recent_` lists of state files equal `[]`.
- `test_scan_loads_no_code_from_the_project`: the project holds a `json.py` that creates a file `MARK`; after the scan no `MARK` exists under `tmp_path`.

Save the output of the first run of the whole test file on the unchanged scan to `./artifacts/t1-failing-run.log`. That run is not made as root, where the closed-folder test is skipped (F1).

Acceptance criteria:
- The tests above exist in `tests/unit/test_crash_recovery_bootstrap.py` under the names above, and each uses only a temporary home folder.
- `./artifacts/t1-failing-run.log` shows the two existing tests with a changed folder-name expectation (`test_bootstrap_scan_resolves_session_logs_from_home` and the non-`absent` cases of `test_bootstrap_scan_empty_and_large_inventories`) failing because the scan looks under a folder name that keeps `_`.
- The same log shows each test of the first list failing for the finding's own reason: the log folder not found (launcher rule), the scan stopping (unreadable folder, failing `find`, closed session log folder, closed `.superclaude` folder (F2)), the place not named on stderr (unreadable execution log, closed `~/.claude/projects` (F6)), `is_repo` false or the neighbour's file counted (working copy and subfolder), a refused repository not named on stderr (F3), a failing `git status` not named on stderr (F5), stdout not parsing or a value changed (hostile text, long log line), a path cut at the space (home with a space), and the marker present (planted git program).
- The log or the task notes say that `test_failed_helper_ends_the_scan` fails for another cause than a finding (the unchanged scan calls no helper, so it exits 0) and does not count as proof.
- The five guard tests pass on the unchanged scan, and so do the tests of sub-issue 1 (the `--since` tests, `test_project_path_is_never_a_program`, `test_since_default_and_window`).

AC ids: the bullets under 'Acceptance criteria:' are T1.AC1, T1.AC2, ... in order.
Package root (so ./artifacts/ paths resolve): /home/coder/workspaces/worktrees/IronClaude/issue-1779/.dev/tasks/to-do/TASK-WF-plan04CrashRecov-20261225-213615

Global constraints: 
## Constraints

- Change only these files: `src/superclaude/skills/sc-crash-recovery/scripts/bootstrap_scan.sh`, `src/superclaude/skills/sc-crash-recovery/scripts/parse_session_log.py`, `src/superclaude/skills/sc-crash-recovery/SKILL.md`, `src/superclaude/skills/sc-crash-recovery/refs/investigators.md` and `tests/unit/test_crash_recovery_bootstrap.py`. No file is added to or removed from the skill (`tests/unit/test_cli_install.py` lists its files by name).
- Line numbers in this plan are those of the files before this plan's changes. The Source gives older numbers for `bootstrap_scan.sh` (from before sub-issue 1 was merged); the current ones are in `./artifacts/codegraph-grounding.md`.
- The JSON the scan prints keeps every key, the order of the keys and the type of every value (top level: `project`, `path`, `since_hours`, `session_log_dir`, `session_log_dir_exists`, `recent_sessions`, `has_dev`, `has_docs`, `has_memory`, `memory_count`, `git`, `sprints`, `tasks`, `recent_roadmap_states`, `recent_manifests`, `recent_execution_logs`, `recent_exit_codes`, `most_recent_mtimes`). White space inside the JSON may change. The reported `path` stays the value of `pwd` as today.
- The work of sub-issue 1 stays: the `--since` check (lines 12-25) runs before every use of the value, and every test already in `tests/unit/test_crash_recovery_bootstrap.py` keeps passing. Only the two pinned folder-name expectations (lines 196 and 248) and the expected tool list (lines 173-188) are changed, as the Source asks; no other existing test is removed or weakened.
- Every test runs the scripts with a temporary home folder under pytest's `tmp_path` and made-up data, through the existing helpers `_scan_env`, `_run_scan` and `_project` (the shared short environment of sub-issue 1). No test and no hand check runs the scan or the parser against the real home folder or real session logs.
- Nothing is installed on this machine: no `superclaude install`. `make sync-dev` (copy into the project's `.claude/` folder) is allowed; files under `.claude/` are never staged.
- The scan stays read-only: no temporary file, no write. It never passes `safe.directory` to git. Every `python3` call in the scan uses `-I`.
- The scan already needs GNU `find` and `date`; GNU `sort -z` and `sed -z` may be used. macOS support is out of scope.
- Out of scope, as in the Source: other git settings that can run programs (such as a clean filter), how Claude Code names the folder of a very long path or of a path with accented letters, and the two documents outside the skill that cite line numbers of the scan.
- Lines pinned by other tests are not edited: in `SKILL.md` the line that starts "- **No artifacts found anywhere**" (line 128) and the line that starts "The synthesis output should " (line 120); in `refs/investigators.md` the six git lines 111-116. The description line of `SKILL.md` (line 3) is not edited either.
- A test that needs a folder or file the current user cannot read is skipped when the tests run as root (root can read everything).
- While building, run only `tests/unit/test_crash_recovery_bootstrap.py` (named tests, then the whole file), plus the two skill test files named in Task 6. The full test run happens once, before the commit, and is not part of this plan's tasks.
- The plan package under `.dev/tasks` is staged with the change.

Start sha: 5f7d05ecd8af4516aee868cbe98619e3cc9eb036
Diff against the start snapshot: 
diff --git a/tests/unit/test_crash_recovery_bootstrap.py b/tests/unit/test_crash_recovery_bootstrap.py
index 225828686..b048c7ecb 100644
--- a/tests/unit/test_crash_recovery_bootstrap.py
+++ b/tests/unit/test_crash_recovery_bootstrap.py
@@ -4,6 +4,9 @@ from __future__ import annotations
 
 import json
 import os
+import re
+import shlex
+import shutil
 import subprocess
 from datetime import datetime
 from pathlib import Path
@@ -41,10 +44,11 @@ def _scan_env(tmp_path, home, lc_all="C"):
     }
 
 
-def _run_scan(tmp_path, project, *args, lc_all="C"):
+def _run_scan(tmp_path, project, *args, lc_all="C", env=None):
+    """Run the scan; `env` holds a test's own values on top of the shared environment."""
     return subprocess.run(
         ["bash", str(BOOTSTRAP_SCAN), str(project), *args],
-        env=_scan_env(tmp_path, tmp_path / "home", lc_all),
+        env={**_scan_env(tmp_path, tmp_path / "home", lc_all), **(env or {})},
         cwd=tmp_path,
         capture_output=True,
         text=True,
@@ -58,6 +62,69 @@ def _project(tmp_path, name="project"):
     return project
 
 
+def _session_dir_name(project):
+    """The launcher's folder name: the physical path, each byte that is no ASCII letter or digit as '-'."""
+    physical = os.fsencode(os.path.realpath(project))
+    return re.sub(rb"[^A-Za-z0-9]", b"-", physical).decode("ascii")
+
+
+def _old_session_dir_name(project):
+    """The name the scan built before: '-', the path without its first '/', each '/' as '-'."""
+    return "-" + str(project).lstrip("/").replace("/", "-")
+
+
+def _repo(tmp_path, project, commit="fixture"):
+    """A git repository at `project`, with one empty commit unless `commit` is None."""
+    env = _scan_env(tmp_path, tmp_path / "home")
+    subprocess.run(["git", "init", "-q", str(project)], env=env, check=True)
+    if commit is not None:
+        subprocess.run(
+            [
+                "git",
+                "-C",
+                str(project),
+                "-c",
+                "user.name=Test",
+                "-c",
+                "user.email=test@example.invalid",
+                "commit",
+                "--allow-empty",
+                "-qm",
+                commit,
+            ],
+            env=env,
+            check=True,
+        )
+    return env
+
+
+def _stand_in(tmp_path, name, body):
+    """Put a stand-in program first on PATH; `{real}` in its body is the real program."""
+    bin_dir = tmp_path / "bin"
+    bin_dir.mkdir(exist_ok=True)
+    script = bin_dir / name
+    script.write_text(
+        "#!/bin/bash\n" + body.format(real=shlex.quote(shutil.which(name))) + "\n",
+        encoding="utf-8",
+    )
+    script.chmod(0o755)
+    return {"PATH": f"{bin_dir}{os.pathsep}{os.environ['PATH']}"}
+
+
+def _named_on_stderr(result, *parts):
+    """True when one 'could not fully check:' line of stderr holds every part."""
+    return any(
+        line.startswith("could not fully check:") and all(p in line for p in parts)
+        for line in result.stderr.splitlines()
+    )
+
+
+# Root can read everything, so a closed folder or file proves nothing there.
+not_as_root = pytest.mark.skipif(
+    os.geteuid() == 0, reason="root can read a closed folder"
+)
+
+
 def _language_utf8_locale():
     """An installed UTF-8 language locale (not C.UTF-8), or None."""
     names = subprocess.run(
@@ -193,8 +260,7 @@ def test_bootstrap_scan_resolves_session_logs_from_home(tmp_path):
     home = tmp_path / "home"
     project.mkdir()
 
-    encoded_cwd = "-" + str(project.resolve()).lstrip("/").replace("/", "-")
-    session_dir = home / ".claude" / "projects" / encoded_cwd
+    session_dir = home / ".claude" / "projects" / _session_dir_name(project)
     session_dir.mkdir(parents=True)
     session_log = session_dir / "session.jsonl"
     session_log.write_text("{}\n", encoding="utf-8")
@@ -242,11 +308,7 @@ def test_bootstrap_scan_empty_and_large_inventories(tmp_path, case):
         env=env,
         check=True,
     )
-    session_dir = (
-        home
-        / ".claude/projects"
-        / ("-" + str(project.resolve()).lstrip("/").replace("/", "-"))
-    )
+    session_dir = home / ".claude/projects" / _session_dir_name(project)
     if case != "absent":
         session_dir.mkdir(parents=True)
         memory = project / ".superclaude/memory/topic"
@@ -294,3 +356,324 @@ def test_bootstrap_scan_empty_and_large_inventories(tmp_path, case):
         datetime.strptime(
             payload["most_recent_mtimes"]["dev_research"], "%Y-%m-%dT%H:%M:%SZ"
         )
+
+
+def test_session_folder_name_uses_the_launcher_rule(tmp_path):
+    project = _project(tmp_path, "my_app.v2 x")
+    link = tmp_path / "link"
+    link.symlink_to(project)
+    session_dir = tmp_path / "home/.claude/projects" / _session_dir_name(project)
+    session_dir.mkdir(parents=True)
+    log = session_dir / "session.jsonl"
+    log.write_text("{}\n", encoding="utf-8")
+    result = _run_scan(tmp_path, link)
+    assert result.returncode == 0, result.stderr
+    payload = json.loads(result.stdout)
+    assert payload["session_log_dir_exists"] is True
+    assert payload["recent_sessions"] == [str(log)]
+
+
+@not_as_root
+def test_unreadable_folder_does_not_stop_the_scan(tmp_path):
+    project = _project(tmp_path)
+    (project / "ok").mkdir()
+    (project / "ok/manifest.json").touch()
+    blocked = project / "blocked"
+    blocked.mkdir()
+    blocked.chmod(0)
+    try:
+        result = _run_scan(tmp_path, project)
+    finally:
+        blocked.chmod(0o755)
+    assert result.returncode == 0, result.stderr
+    assert json.loads(result.stdout)["recent_manifests"] == ["ok/manifest.json"]
+    assert _named_on_stderr(result)
+    assert "blocked" in result.stderr
+
+
+def test_failing_find_does_not_stop_the_scan(tmp_path):
+    project = _project(tmp_path)
+    (project / "manifest.json").touch()
+    env = _stand_in(tmp_path, "find", '{real} "$@"\nexit 1')
+    result = _run_scan(tmp_path, project, env=env)
+    assert result.returncode == 0, result.stderr
+    assert json.loads(result.stdout)["recent_manifests"] == ["manifest.json"]
+    assert _named_on_stderr(result)
+
+
+@not_as_root
+def test_unreadable_execution_log_is_named(tmp_path):
+    project = _project(tmp_path)
+    release = project / ".dev/releases/current/r1"
+    release.mkdir(parents=True)
+    (release / "manifest.json").touch()
+    log = release / "execution-log.jsonl"
+    log.write_text('{"event":"x"}\n', encoding="utf-8")
+    log.chmod(0)
+    try:
+        result = _run_scan(tmp_path, project)
+    finally:
+        log.chmod(0o644)
+    assert result.returncode == 0, result.stderr
+    (row,) = json.loads(result.stdout)["sprints"]
+    assert row["name"] == "r1"
+    assert row["manifest"] == "present"
+    assert _named_on_stderr(result, "execution-log.jsonl")
+
+
+@not_as_root
+def test_closed_session_log_folder_is_named(tmp_path):
+    project = _project(tmp_path)
+    projects = tmp_path / "home/.claude/projects"
+    session_dir = projects / _session_dir_name(project)
+    # The second folder carries the name the scan built before, so that scan stops there too.
+    old_dir = projects / _old_session_dir_name(project)
+    for folder in (session_dir, old_dir):
+        folder.mkdir(parents=True)
+        folder.chmod(0)
+    try:
+        result = _run_scan(tmp_path, project)
+    finally:
+        for folder in (session_dir, old_dir):
+            folder.chmod(0o755)
+    assert result.returncode == 0, result.stderr
+    assert json.loads(result.stdout)["recent_sessions"] == []
+    assert _named_on_stderr(result, str(session_dir))
+
+
+@not_as_root
+def test_closed_superclaude_folder_is_named(tmp_path):
+    project = _project(tmp_path)
+    memory = project / ".superclaude/memory"
+    memory.mkdir(parents=True)
+    (memory / "one.md").touch()
+    closed = project / ".superclaude"
+    closed.chmod(0)
+    try:
+        result = _run_scan(tmp_path, project)
+    finally:
+        closed.chmod(0o755)
+    assert result.returncode == 0, result.stderr
+    json.loads(result.stdout)
+    assert _named_on_stderr(result)
+    assert ".superclaude" in result.stderr
+
+
+@not_as_root
+def test_closed_claude_projects_folder_is_named(tmp_path):
+    project = _project(tmp_path)
+    projects = tmp_path / "home/.claude/projects"
+    projects.mkdir(parents=True)
+    projects.chmod(0)
+    try:
+        result = _run_scan(tmp_path, project)
+    finally:
+        projects.chmod(0o755)
+    assert result.returncode == 0, result.stderr
+    json.loads(result.stdout)
+    assert _named_on_stderr(result, ".claude/projects")
+
+
+def test_worktree_and_subfolder_are_repositories(tmp_path):
+    project = _project(tmp_path)
+    env = _repo(tmp_path, project)
+    copy = tmp_path / "copy"
+    subprocess.run(
+        ["git", "-C", str(project), "worktree", "add", "-q", str(copy)],
+        env=env,
+        check=True,
+        capture_output=True,
+    )
+    for name in ("sub", "other"):
+        (project / name).mkdir()
+        (project / name / "new.txt").touch()
+    in_copy = _run_scan(tmp_path, copy)
+    assert in_copy.returncode == 0, in_copy.stderr
+    assert json.loads(in_copy.stdout)["git"]["is_repo"] is True
+    in_sub = _run_scan(tmp_path, project / "sub")
+    assert in_sub.returncode == 0, in_sub.stderr
+    git = json.loads(in_sub.stdout)["git"]
+    assert git["is_repo"] is True
+    # The new file in the neighbour folder `other` is not counted.
+    assert git["dirty_files"] == 1
+    assert git["untracked"] == 1
+
+
+def test_refused_repository_is_named_from_a_subfolder(tmp_path):
+    project = _project(tmp_path)
+    _repo(tmp_path, project)
+    (project / "sub").mkdir()
+    with (project / ".git" / "config").open("a", encoding="utf-8") as config:
+        config.write("this line is not valid\n")
+    result = _run_scan(tmp_path, project / "sub")
+    assert result.returncode == 0, result.stderr
+    assert json.loads(result.stdout)["git"] == {"is_repo": False}
+    assert "bad config line" in result.stderr
+    assert any(
+        line.startswith("could not fully check: git repository check")
+        for line in result.stderr.splitlines()
+    )
+
+
+def test_failing_git_status_is_named(tmp_path):
+    project = _project(tmp_path)
+    _repo(tmp_path, project)
+    env = _stand_in(
+        tmp_path,
+        "git",
+        'for a in "$@"; do\n'
+        '  if [ "$a" = status ]; then echo "stand-in failure" >&2; exit 1; fi\n'
+        'done\nexec {real} "$@"',
+    )
+    result = _run_scan(tmp_path, project, env=env)
+    assert result.returncode == 0, result.stderr
+    assert json.loads(result.stdout)["git"]["is_repo"] is True
+    assert "stand-in failure" in result.stderr
+    assert any(
+        line.startswith("could not fully check: git status")
+        for line in result.stderr.splitlines()
+    )
+
+
+def test_output_is_json_for_hostile_text(tmp_path):
+    project = _project(tmp_path)
+    title = 'fix \\d "quoted"\tend'
+    _repo(tmp_path, project, commit=title)
+    release = project / ".dev/releases/current" / "r\\1"
+    release.mkdir(parents=True)
+    line = 'say "hi" \\ there'
+    (release / "execution-log.jsonl").write_text("first\n" + line, encoding="utf-8")
+    odd = project / "odd\n dir"
+    odd.mkdir()
+    (odd / "manifest.json").touch()
+    result = _run_scan(tmp_path, project)
+    assert result.returncode == 0, result.stderr
+    payload = json.loads(result.stdout)
+    assert payload["git"]["last_commit"].endswith(title)
+    (row,) = payload["sprints"]
+    assert row["name"] == "r\\1"
+    assert row["last_log_event"] == line
+    assert payload["recent_manifests"] == ["odd\n dir/manifest.json"]
+
+
+def test_long_log_line_stays_json(tmp_path):
+    project = _project(tmp_path)
+    release = project / ".dev/releases/current/r1"
+    release.mkdir(parents=True)
+    (release / "execution-log.jsonl").write_text(
+        "a" + '"' * 400 + "\n", encoding="utf-8"
+    )
+    result = _run_scan(tmp_path, project)
+    assert result.returncode == 0, result.stderr
+    (row,) = json.loads(result.stdout)["sprints"]
+    assert row["last_log_event"] == "a" + '"' * 299
+
+
+def test_home_with_a_space_lists_whole_session_paths(tmp_path):
+    project = _project(tmp_path)
+    home = tmp_path / "ho me"
+    # Also under the name the scan built before, so that scan finds the log and cuts its path.
+    for name in (_old_session_dir_name(project), _session_dir_name(project)):
+        session_dir = home / ".claude/projects" / name
+        session_dir.mkdir(parents=True)
+        log = session_dir / "session.jsonl"
+        log.write_text("{}\n", encoding="utf-8")
+    result = _run_scan(tmp_path, project, env={"HOME": str(home)})
+    assert result.returncode == 0, result.stderr
+    assert json.loads(result.stdout)["recent_sessions"] == [str(log)]
+
+
+def test_failed_helper_ends_the_scan(tmp_path):
+    project = _project(tmp_path)
+    (project / ".dev/releases/current/r1").mkdir(parents=True)
+    env = _stand_in(
+        tmp_path,
+        "python3",
+        'for a in "$@"; do\n'
+        '  case "$a" in *last_log_event*) exit 1 ;; esac\n'
+        'done\nexec {real} "$@"',
+    )
+    result = _run_scan(tmp_path, project, env=env)
+    assert result.returncode != 0
+
+
+def test_planted_git_program_is_not_run(tmp_path):
+    project = _project(tmp_path)
+    env = _repo(tmp_path, project)
+    marker = tmp_path / "MARK"
+    subprocess.run(
+        [
+            "git",
+            "-C",
+            str(project),
+            "config",
+            "core.fsmonitor",
+            f"touch {marker}; echo",
+        ],
+        env=env,
+        check=True,
+    )
+    # Control step: a plain status does run the planted program.
+    subprocess.run(
+        ["git", "-C", str(project), "status"], env=env, capture_output=True, check=False
+    )
+    assert marker.exists(), "control failed: the plant did not run on a plain status"
+    marker.unlink()
+    result = _run_scan(tmp_path, project)
+    assert result.returncode == 0, result.stderr
+    assert not marker.exists()
+
+
+def test_plain_folder_is_not_a_repository(tmp_path):
+    result = _run_scan(tmp_path, _project(tmp_path))
+    assert result.returncode == 0, result.stderr
+    assert json.loads(result.stdout)["git"] == {"is_repo": False}
+
+
+def test_repository_without_commits(tmp_path):
+    project = _project(tmp_path)
+    _repo(tmp_path, project, commit=None)
+    result = _run_scan(tmp_path, project)
+    assert result.returncode == 0, result.stderr
+    git = json.loads(result.stdout)["git"]
+    assert git["is_repo"] is True
+    assert git["last_commit"] == ""
+
+
+def test_stderr_is_empty_when_nothing_is_wrong(tmp_path):
+    with_tasks = _project(tmp_path, "with-tasks")
+    (with_tasks / ".dev/tasks/to-do").mkdir(parents=True)
+    for project in (with_tasks, _project(tmp_path, "no-dev")):
+        result = _run_scan(tmp_path, project)
+        assert result.returncode == 0, result.stderr
+        assert result.stderr == ""
+
+
+def test_empty_folders_give_empty_lists(tmp_path):
+    project = _project(tmp_path)
+    (project / ".dev/releases/current").mkdir(parents=True)
+    (project / ".dev/tasks/to-do").mkdir(parents=True)
+    result = _run_scan(tmp_path, project)
+    assert result.returncode == 0, result.stderr
+    payload = json.loads(result.stdout)
+    assert payload["sprints"] == []
+    assert payload["tasks"]["recent_modified"] == []
+    for key in (
+        "recent_roadmap_states",
+        "recent_manifests",
+        "recent_execution_logs",
+        "recent_exit_codes",
+    ):
+        assert payload[key] == []
+
+
+def test_scan_loads_no_code_from_the_project(tmp_path):
+    project = _project(tmp_path)
+    (project / "json.py").write_text(
+        'import pathlib\npathlib.Path(__file__).with_name("MARK").touch()\n',
+        encoding="utf-8",
+    )
+    (project / ".dev/releases/current/r1").mkdir(parents=True)
+    result = _run_scan(tmp_path, project)
+    assert result.returncode == 0, result.stderr
+    assert list(tmp_path.rglob("MARK")) == []

--- new untracked file .dev/tasks/to-do/TASK-WF-plan04CrashRecov-20261225-213615/artifacts/t1-failing-run.log (full contents) ---
.......................F.FFFFFFFFFFFFFFFFFF.....                         [100%]
=================================== FAILURES ===================================
_____________ test_bootstrap_scan_resolves_session_logs_from_home ______________
tests/unit/test_crash_recovery_bootstrap.py:279: in test_bootstrap_scan_resolves_session_logs_from_home
    assert payload["session_log_dir"] == str(session_dir)
E   AssertionError: assert '/tmp/pytest-...es_s0-project' == '/tmp/pytest-...es-s0-project'
E     
E     Skipping 114 identical leading characters in diff, use -v to show
E     - -1646-test-bootstrap-scan-resolves-s0-project
E     ?           ^         ^    ^        ^
E     + -1646-test_bootstrap_scan_resolves_s0-project
E     ?           ^         ^    ^        ^
____________ test_bootstrap_scan_empty_and_large_inventories[empty] ____________
tests/unit/test_crash_recovery_bootstrap.py:344: in test_bootstrap_scan_empty_and_large_inventories
    assert payload["session_log_dir_exists"] is (case != "absent")
E   AssertionError: assert False is ('empty' != 'absent')
_______ test_bootstrap_scan_empty_and_large_inventories[large_sessions] ________
tests/unit/test_crash_recovery_bootstrap.py:344: in test_bootstrap_scan_empty_and_large_inventories
    assert payload["session_log_dir_exists"] is (case != "absent")
E   AssertionError: assert False is ('large_sessions' != 'absent')
_______ test_bootstrap_scan_empty_and_large_inventories[large_artifacts] _______
tests/unit/test_crash_recovery_bootstrap.py:344: in test_bootstrap_scan_empty_and_large_inventories
    assert payload["session_log_dir_exists"] is (case != "absent")
E   AssertionError: assert False is ('large_artifacts' != 'absent')
_______________ test_session_folder_name_uses_the_launcher_rule ________________
tests/unit/test_crash_recovery_bootstrap.py:372: in test_session_folder_name_uses_the_launcher_rule
    assert payload["session_log_dir_exists"] is True
E   assert False is True
________________ test_unreadable_folder_does_not_stop_the_scan _________________
tests/unit/test_crash_recovery_bootstrap.py:388: in test_unreadable_folder_does_not_stop_the_scan
    assert result.returncode == 0, result.stderr
E   AssertionError: 
E   assert 1 == 0
E    +  where 1 = CompletedProcess(args=['bash', '/home/coder/workspaces/worktrees/IronClaude/issue-1779/src/superclaude/skills/sc-crash...n.sh', '/tmp/pytest-of-coder/pytest-1646/test_unreadable_folder_does_no0/project'], returncode=1, stdout='', stderr='').returncode
___________________ test_failing_find_does_not_stop_the_scan ___________________
tests/unit/test_crash_recovery_bootstrap.py:399: in test_failing_find_does_not_stop_the_scan
    assert result.returncode == 0, result.stderr
E   AssertionError: 
E   assert 1 == 0
E    +  where 1 = CompletedProcess(args=['bash', '/home/coder/workspaces/worktrees/IronClaude/issue-1779/src/superclaude/skills/sc-crash...n.sh', '/tmp/pytest-of-coder/pytest-1646/test_failing_find_does_not_sto0/project'], returncode=1, stdout='', stderr='').returncode
____________________ test_unreadable_execution_log_is_named ____________________
tests/unit/test_crash_recovery_bootstrap.py:421: in test_unreadable_execution_log_is_named
    assert _named_on_stderr(result, "execution-log.jsonl")
E   assert False
E    +  where False = _named_on_stderr(CompletedProcess(args=['bash', '/home/coder/workspaces/worktrees/IronClaude/issue-1779/src/superclaude/skills/sc-crash...    "dev_research":         "",\n    "docs":                 "",\n    "claudedocs":           ""\n  }\n}\n', stderr=''), 'execution-log.jsonl')
___________________ test_closed_session_log_folder_is_named ____________________
tests/unit/test_crash_recovery_bootstrap.py:439: in test_closed_session_log_folder_is_named
    assert result.returncode == 0, result.stderr
E   AssertionError: 
E   assert 1 == 0
E    +  where 1 = CompletedProcess(args=['bash', '/home/coder/workspaces/worktrees/IronClaude/issue-1779/src/superclaude/skills/sc-crash...n.sh', '/tmp/pytest-of-coder/pytest-1646/test_closed_session_log_folder0/project'], returncode=1, stdout='', stderr='').returncode
___________________ test_closed_superclaude_folder_is_named ____________________
tests/unit/test_crash_recovery_bootstrap.py:456: in test_closed_superclaude_folder_is_named
    assert result.returncode == 0, result.stderr
E   AssertionError: 
E   assert 1 == 0
E    +  where 1 = CompletedProcess(args=['bash', '/home/coder/workspaces/worktrees/IronClaude/issue-1779/src/superclaude/skills/sc-crash...n.sh', '/tmp/pytest-of-coder/pytest-1646/test_closed_superclaude_folder0/project'], returncode=1, stdout='', stderr='').returncode
_________________ test_closed_claude_projects_folder_is_named __________________
tests/unit/test_crash_recovery_bootstrap.py:474: in test_closed_claude_projects_folder_is_named
    assert _named_on_stderr(result, ".claude/projects")
E   assert False
E    +  where False = _named_on_stderr(CompletedProcess(args=['bash', '/home/coder/workspaces/worktrees/IronClaude/issue-1779/src/superclaude/skills/sc-crash...    "dev_research":         "",\n    "docs":                 "",\n    "claudedocs":           ""\n  }\n}\n', stderr=''), '.claude/projects')
_________________ test_worktree_and_subfolder_are_repositories _________________
tests/unit/test_crash_recovery_bootstrap.py:492: in test_worktree_and_subfolder_are_repositories
    assert json.loads(in_copy.stdout)["git"]["is_repo"] is True
E   assert False is True
______________ test_refused_repository_is_named_from_a_subfolder _______________
tests/unit/test_crash_recovery_bootstrap.py:511: in test_refused_repository_is_named_from_a_subfolder
    assert "bad config line" in result.stderr
E   assert 'bad config line' in ''
E    +  where '' = CompletedProcess(args=['bash', '/home/coder/workspaces/worktrees/IronClaude/issue-1779/src/superclaude/skills/sc-crash...    "dev_research":         "",\n    "docs":                 "",\n    "claudedocs":           ""\n  }\n}\n', stderr='').stderr
_______________________ test_failing_git_status_is_named _______________________
tests/unit/test_crash_recovery_bootstrap.py:531: in test_failing_git_status_is_named
    assert "stand-in failure" in result.stderr
E   assert 'stand-in failure' in ''
E    +  where '' = CompletedProcess(args=['bash', '/home/coder/workspaces/worktrees/IronClaude/issue-1779/src/superclaude/skills/sc-crash...    "dev_research":         "",\n    "docs":                 "",\n    "claudedocs":           ""\n  }\n}\n', stderr='').stderr
_____________________ test_output_is_json_for_hostile_text _____________________
tests/unit/test_crash_recovery_bootstrap.py:551: in test_output_is_json_for_hostile_text
    payload = json.loads(result.stdout)
              ^^^^^^^^^^^^^^^^^^^^^^^^^
/home/coder/.local/share/uv/python/cpython-3.11.15-linux-x86_64-gnu/lib/python3.11/json/__init__.py:346: in loads
    return _default_decoder.decode(s)
           ^^^^^^^^^^^^^^^^^^^^^^^^^^
/home/coder/.local/share/uv/python/cpython-3.11.15-linux-x86_64-gnu/lib/python3.11/json/decoder.py:337: in decode
    obj, end = self.raw_decode(s, idx=_w(s, 0).end())
               ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
/home/coder/.local/share/uv/python/cpython-3.11.15-linux-x86_64-gnu/lib/python3.11/json/decoder.py:353: in raw_decode
    obj, end = self.scan_once(s, idx)
               ^^^^^^^^^^^^^^^^^^^^^^
E   json.decoder.JSONDecodeError: Invalid \escape: line 12 column 123 (char 583)
________________________ test_long_log_line_stays_json _________________________
tests/unit/test_crash_recovery_bootstrap.py:568: in test_long_log_line_stays_json
    (row,) = json.loads(result.stdout)["sprints"]
             ^^^^^^^^^^^^^^^^^^^^^^^^^
/home/coder/.local/share/uv/python/cpython-3.11.15-linux-x86_64-gnu/lib/python3.11/json/__init__.py:346: in loads
    return _default_decoder.decode(s)
           ^^^^^^^^^^^^^^^^^^^^^^^^^^
/home/coder/.local/share/uv/python/cpython-3.11.15-linux-x86_64-gnu/lib/python3.11/json/decoder.py:337: in decode
    obj, end = self.raw_decode(s, idx=_w(s, 0).end())
               ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
/home/coder/.local/share/uv/python/cpython-3.11.15-linux-x86_64-gnu/lib/python3.11/json/decoder.py:353: in raw_decode
    obj, end = self.scan_once(s, idx)
               ^^^^^^^^^^^^^^^^^^^^^^
E   json.decoder.JSONDecodeError: Invalid control character at: line 13 column 379 (char 864)
_______________ test_home_with_a_space_lists_whole_session_paths _______________
tests/unit/test_crash_recovery_bootstrap.py:583: in test_home_with_a_space_lists_whole_session_paths
    assert json.loads(result.stdout)["recent_sessions"] == [str(log)]
E   AssertionError: assert ['/tmp/pytest..._lists_w0/ho'] == ['/tmp/pytest...ession.jsonl']
E     
E     At index 0 diff: '/tmp/pytest-of-coder/pytest-1646/test_home_with_a_space_lists_w0/ho' != '/tmp/pytest-of-coder/pytest-1646/test_home_with_a_space_lists_w0/ho me/.claude/projects/-tmp-pytest-of-coder-pytest-1646-test-home-with-a-space-lists-w0-project/session.jsonl'
E     Use -v to get more diff
_______________________ test_failed_helper_ends_the_scan _______________________
tests/unit/test_crash_recovery_bootstrap.py:597: in test_failed_helper_ends_the_scan
    assert result.returncode != 0
E   assert 0 != 0
E    +  where 0 = CompletedProcess(args=['bash', '/home/coder/workspaces/worktrees/IronClaude/issue-1779/src/superclaude/skills/sc-crash...    "dev_research":         "",\n    "docs":                 "",\n    "claudedocs":           ""\n  }\n}\n', stderr='').returncode
_____________________ test_planted_git_program_is_not_run ______________________
tests/unit/test_crash_recovery_bootstrap.py:624: in test_planted_git_program_is_not_run
    assert not marker.exists()
E   AssertionError: assert not True
E    +  where True = exists()
E    +    where exists = PosixPath('/tmp/pytest-of-coder/pytest-1646/test_planted_git_program_is_no0/MARK').exists
=============================== warnings summary ===============================
tests/ci_support/lanes.py:134
  /home/coder/workspaces/worktrees/IronClaude/issue-1779/tests/ci_support/lanes.py:134: UserWarning: /home/coder/workspaces/worktrees/IronClaude/issue-1779/tests/ci_support/lanes.yaml: exclusion path 'tests/sprint/test_property_based.py' does not exist under /home/coder/workspaces/worktrees/IronClaude/issue-1779
    return [e["path"] for e in load_lanes(path)["exclusions"] if e["kind"] == kind]

-- Docs: https://docs.pytest.org/en/stable/how-to/capture-warnings.html
=========================== short test summary info ============================
FAILED tests/unit/test_crash_recovery_bootstrap.py::test_bootstrap_scan_resolves_session_logs_from_home
FAILED tests/unit/test_crash_recovery_bootstrap.py::test_bootstrap_scan_empty_and_large_inventories[empty]
FAILED tests/unit/test_crash_recovery_bootstrap.py::test_bootstrap_scan_empty_and_large_inventories[large_sessions]
FAILED tests/unit/test_crash_recovery_bootstrap.py::test_bootstrap_scan_empty_and_large_inventories[large_artifacts]
FAILED tests/unit/test_crash_recovery_bootstrap.py::test_session_folder_name_uses_the_launcher_rule
FAILED tests/unit/test_crash_recovery_bootstrap.py::test_unreadable_folder_does_not_stop_the_scan
FAILED tests/unit/test_crash_recovery_bootstrap.py::test_failing_find_does_not_stop_the_scan
FAILED tests/unit/test_crash_recovery_bootstrap.py::test_unreadable_execution_log_is_named
FAILED tests/unit/test_crash_recovery_bootstrap.py::test_closed_session_log_folder_is_named
FAILED tests/unit/test_crash_recovery_bootstrap.py::test_closed_superclaude_folder_is_named
FAILED tests/unit/test_crash_recovery_bootstrap.py::test_closed_claude_projects_folder_is_named
FAILED tests/unit/test_crash_recovery_bootstrap.py::test_worktree_and_subfolder_are_repositories
FAILED tests/unit/test_crash_recovery_bootstrap.py::test_refused_repository_is_named_from_a_subfolder
FAILED tests/unit/test_crash_recovery_bootstrap.py::test_failing_git_status_is_named
FAILED tests/unit/test_crash_recovery_bootstrap.py::test_output_is_json_for_hostile_text
FAILED tests/unit/test_crash_recovery_bootstrap.py::test_long_log_line_stays_json
FAILED tests/unit/test_crash_recovery_bootstrap.py::test_home_with_a_space_lists_whole_session_paths
FAILED tests/unit/test_crash_recovery_bootstrap.py::test_failed_helper_ends_the_scan
FAILED tests/unit/test_crash_recovery_bootstrap.py::test_planted_git_program_is_not_run
19 failed, 29 passed, 1 warning in 3.56s

NOTE (written by the implementer, not pytest output): test_failed_helper_ends_the_scan fails here for another cause than a finding. The unchanged scan calls no python3 helper, so the stand-in python3 is never started and the scan exits 0. This failure does not count as proof of a fault.
NOTE: this run was made as user id 1000 (not root); no test was skipped.

--- context from the parent (not part of the diff) ---
Codegraph run state: index_state=fresh access=mcp checked_at=2026-12-25T21:43:30Z worktree_root=/home/coder/workspaces/worktrees/IronClaude/issue-1779
Q2b dependents: the diff changes the test helper `_run_scan` (one new optional keyword `env`) and adds test helpers. A repo-wide Grep for `test_crash_recovery_bootstrap`, `_session_dir_name` and `_old_session_dir_name` in Python and config files finds no user outside tests/unit/test_crash_recovery_bootstrap.py. No product file is changed by this task.
The scan under test, unchanged by this task: src/superclaude/skills/sc-crash-recovery/scripts/bootstrap_scan.sh (read it in the checkout). The launcher rule cited by the task: src/superclaude/skills/ccsession-tag/scan_sessions.py line 44.


Delta diff from the previous reviewed tree (empty on the first review): 
Earlier blocking findings of this start (empty on the first review): 
Saved-probe re-check hit locations (may be empty): 

Do not trust the implementer's report.

First mark each earlier blocking finding resolved, open or regressed from the diff. Then, for each AC, mark it met or unmet. Require citations: every AC you mark, met or unmet, carries a `path:line` or `Ti.ACk@path:line` citation, and an unmet mark lists the finding ids behind it. Do not return a verdict; the orchestrator computes it.

For every finding answer four questions, each yes or no:
1. ac-outcome-missing: is output an AC requires absent, or does it contradict the AC text, or does an evidence claim you could not verify have no evidence row?
2. false-claim: is a claim in delivered text or code false against live source, or does a recipe or instruction followed as written not do what the text says?
3. harmful-effect: does code or a recipe this task added or changed write, append, chmod or delete tracked or production data, mutate state outside the task's declared outputs, or expose a secret?
4. quoted-constraint-breach: does the diff violate a quoted plan constraint, out-of-scope, non-goal or non-negotiable item, or an explicit task instruction?

Anchor rule: cite exactly one anchor per yes. ac-outcome-missing: the quoted AC words. false-claim: the live-source path:line holding the contradicting text. harmful-effect: the diff line that is the write. quoted-constraint-breach: the quoted constraint or instruction text. A yes without a valid anchor does not block.

Write one line per finding:
F<k>.<j> ac=<Ti.ACk|scope> at=<path:line> anchor=<quoted text or path:line> chk=<amiss,false,harm,constraint as y/n> family=<id> fix=<text> [covers=<quoted AC clause or constraint>]: <text>
Do not write sev=, trigger=, first= or origin=; the orchestrator adds them. Write one status line per earlier blocking finding: F<m>.<j> resolved|open|regressed.

Inside /sc:implement this protocol's severity model governs this review and takes precedence over the session's output style and the copy of it injected into every subagent; only blocking findings may fail an attempt.

You are not given an adviser answer, brief, evidence file or troubleshoot report. Do not read the retry folders (legacy `.dev/implement/<slug>/retries/`, managed `<pkg>/artifacts/retries/`) or `.dev/troubleshoot/`. A citation into either makes the verdict `cannot-verify`.
The prior-findings slot above carries earlier blocking finding lines that the orchestrator copies byte for byte from `review-*.md` and `repair-*.md`; they reach you as prompt text, not as an evidence file. Do not read those folders to get them, and never cite the slot or the file it came from.
