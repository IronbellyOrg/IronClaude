414251567616763c6522706cc3b87d720d7130ab
Review one task for spec compliance.

Task brief: 
## Task 2: Use the launcher's folder name rule and recognise every repository

Depends on: Task 1

In `src/superclaude/skills/sc-crash-recovery/scripts/bootstrap_scan.sh`:

- Folder name (line 37): take the physical path with `pwd -P` and build the name with shell parameter expansion that replaces every byte that is not an ASCII letter or digit with `-` (the script already runs under `LC_ALL=C`, line 10). No `echo` and no `sed` on the path. Update the comment of line 36. `ABS_PROJECT` (line 33) and the reported `path` stay as they are.
- `git_state` (lines 78-90): the project is a repository when `.git` exists as a file or a folder, or when `git rev-parse --is-inside-work-tree` prints `true`. With no `.git` there, a failing `rev-parse` is silent only when git's whole message is the plain-folder one, `fatal: not a git repository (or any of the parent directories): .git` (or the one git prints at a filesystem boundary, which starts `fatal: not a git repository (or any parent up to mount point `; from general git knowledge, not run). Any other message stays on stderr, the scan adds the line `could not fully check: git repository check in <path>`, and `git` stays `{"is_repo": false}` (F3). The `git status` and `git diff` calls get `-- .` so they count the scanned folder only, like the `ls-files` call. The `git status` call stops hiding its errors: when it fails, git's own message stays on stderr, the scan adds the line `could not fully check: git status in <path>`, and the scan still exits 0 with `is_repo` true (`dirty_files` stays a number; the stderr line is what says the count is not known). The `git log` call keeps hiding its errors, because a repository with no commits is normal. Every git call in the scan passes `-c core.fsmonitor=false`.

Acceptance criteria:
- `test_session_folder_name_uses_the_launcher_rule`, `test_bootstrap_scan_resolves_session_logs_from_home`, `test_bootstrap_scan_empty_and_large_inventories`, `test_worktree_and_subfolder_are_repositories`, `test_refused_repository_is_named_from_a_subfolder` (F3), `test_failing_git_status_is_named` (F5) and `test_planted_git_program_is_not_run` pass.
- The guard tests `test_plain_folder_is_not_a_repository`, `test_repository_without_commits` and `test_stderr_is_empty_when_nothing_is_wrong` still pass, and so do the tests of sub-issue 1.
- The scan holds no git call without `-c core.fsmonitor=false`, and no `safe.directory`.
- Output of the test run saved to `./artifacts/t2-test.log`.
- Start state: none, reads no runtime id at start: src/superclaude/skills/sc-crash-recovery/scripts/bootstrap_scan.sh:12

AC ids: the bullets under 'Acceptance criteria:' are T2.AC1, T2.AC2, ... in order.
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

Start sha: 414251567616763c6522706cc3b87d720d7130ab
Diff against the start snapshot: 
diff --git a/src/superclaude/skills/sc-crash-recovery/scripts/bootstrap_scan.sh b/src/superclaude/skills/sc-crash-recovery/scripts/bootstrap_scan.sh
index 94c5e2fff..1e21fb30b 100755
--- a/src/superclaude/skills/sc-crash-recovery/scripts/bootstrap_scan.sh
+++ b/src/superclaude/skills/sc-crash-recovery/scripts/bootstrap_scan.sh
@@ -33,10 +33,17 @@ cd "$PROJECT"
 ABS_PROJECT="$(pwd)"
 PROJECT_NAME="$(basename "$ABS_PROJECT")"
 
-# Encode cwd for ~/.claude/projects/ lookup: leading slash dropped, then '/' -> '-'.
-ENCODED_CWD="-$(echo "$ABS_PROJECT" | sed 's|^/||; s|/|-|g')"
+# Session log folder under ~/.claude/projects/, by the launcher's rule: the physical path,
+# every byte that is not an ASCII letter or digit replaced by '-' (bytes, because of LC_ALL=C).
+PHYSICAL_PROJECT="$(pwd -P)"
+ENCODED_CWD="${PHYSICAL_PROJECT//[^a-zA-Z0-9]/-}"
 SESSION_DIR="$HOME/.claude/projects/$ENCODED_CWD"
 
+# Name on stderr a place that could not be read; the scan goes on.
+could_not_check() {
+  printf 'could not fully check: %s\n' "$1" >&2
+}
+
 # Helper: print most-recent mtime in a tree as ISO-ish or "" if none.
 mtime_of() {
   local dir="$1"
@@ -74,19 +81,41 @@ recent_sessions() {
     | sort -n -r | sed -n '1,3p' | awk '{print $2}'
 }
 
-# Git state, if repo.
+# Git state, if repo. Every git call turns core.fsmonitor off: that setting names a program
+# that git status would run. The counts cover the scanned folder only (-- .).
 git_state() {
-  if [[ -d "$ABS_PROJECT/.git" ]]; then
-    local dirty unstaged untracked last_commit
-    dirty=$(git -C "$ABS_PROJECT" status --porcelain 2>/dev/null | wc -l | tr -d ' ')
-    unstaged=$(git -C "$ABS_PROJECT" diff --shortstat 2>/dev/null | tr -d '\n')
-    untracked=$(git -C "$ABS_PROJECT" ls-files --others --exclude-standard 2>/dev/null | wc -l | tr -d ' ')
-    last_commit=$(git -C "$ABS_PROJECT" log -1 --format='%ci %h %s' 2>/dev/null | head -1)
-    printf '{"is_repo":true,"dirty_files":%s,"untracked":%s,"unstaged":"%s","last_commit":"%s"}' \
-      "$dirty" "$untracked" "${unstaged//\"/\\\"}" "${last_commit//\"/\\\"}"
-  else
-    printf '{"is_repo":false}'
+  local g=(git -c core.fsmonitor=false -C "$ABS_PROJECT")
+  local answer message dirty unstaged untracked last_commit
+  if [[ ! -e "$ABS_PROJECT/.git" ]]; then
+    # A subfolder of a repository has no .git of its own: ask git. The answer is read from
+    # stdout alone, so a warning beside it does not hide a repository.
+    if ! answer=$("${g[@]}" rev-parse --is-inside-work-tree 2>/dev/null); then
+      message=$("${g[@]}" rev-parse --is-inside-work-tree 2>&1 >/dev/null) || true
+      case "$message" in
+        'fatal: not a git repository (or any of the parent directories): .git') ;;
+        'fatal: not a git repository (or any parent up to mount point '*) ;;
+        *)
+          printf '%s\n' "$message" >&2
+          could_not_check "git repository check in $ABS_PROJECT"
+          ;;
+      esac
+      printf '{"is_repo":false}'
+      return 0
+    fi
+    if [[ "$answer" != true ]]; then
+      printf '{"is_repo":false}'
+      return 0
+    fi
   fi
+  # git's own message stays on stderr; the added line says the count is not known.
+  dirty=$("${g[@]}" status --porcelain -- . | wc -l; exit "${PIPESTATUS[0]}") \
+    || could_not_check "git status in $ABS_PROJECT"
+  unstaged=$("${g[@]}" diff --shortstat -- . 2>/dev/null | tr -d '\n') || true
+  untracked=$("${g[@]}" ls-files --others --exclude-standard 2>/dev/null | wc -l) || true
+  # No commits yet is normal, so this one stays silent.
+  last_commit=$("${g[@]}" log -1 --format='%ci %h %s' 2>/dev/null | sed -n '1p') || true
+  printf '{"is_repo":true,"dirty_files":%s,"untracked":%s,"unstaged":"%s","last_commit":"%s"}' \
+    "$dirty" "$untracked" "${unstaged//\"/\\\"}" "${last_commit//\"/\\\"}"
 }
 
 # Sprint state: for each .dev/releases/current/* with a manifest, summarize.
diff --git a/tests/unit/test_crash_recovery_bootstrap.py b/tests/unit/test_crash_recovery_bootstrap.py
index b048c7ecb..ce2cbe874 100644
--- a/tests/unit/test_crash_recovery_bootstrap.py
+++ b/tests/unit/test_crash_recovery_bootstrap.py
@@ -499,6 +499,16 @@ def test_worktree_and_subfolder_are_repositories(tmp_path):
     assert git["untracked"] == 1
 
 
+def test_warning_from_git_does_not_hide_a_repository(tmp_path):
+    project = _project(tmp_path)
+    _repo(tmp_path, project)
+    (project / "sub").mkdir()
+    env = _stand_in(tmp_path, "git", 'echo "warning: stand-in" >&2\nexec {real} "$@"')
+    result = _run_scan(tmp_path, project / "sub", env=env)
+    assert result.returncode == 0, result.stderr
+    assert json.loads(result.stdout)["git"]["is_repo"] is True
+
+
 def test_refused_repository_is_named_from_a_subfolder(tmp_path):
     project = _project(tmp_path)
     _repo(tmp_path, project)

--- new untracked file .dev/tasks/to-do/TASK-WF-plan04CrashRecov-20261225-213615/artifacts/t2-test.log (full contents) ---
.............................FFFFFF....FFFF......                        [100%]
=================================== FAILURES ===================================
________________ test_unreadable_folder_does_not_stop_the_scan _________________
tests/unit/test_crash_recovery_bootstrap.py:388: in test_unreadable_folder_does_not_stop_the_scan
    assert result.returncode == 0, result.stderr
E   AssertionError: 
E   assert 1 == 0
E    +  where 1 = CompletedProcess(args=['bash', '/home/coder/workspaces/worktrees/IronClaude/issue-1779/src/superclaude/skills/sc-crash...n.sh', '/tmp/pytest-of-coder/pytest-1661/test_unreadable_folder_does_no0/project'], returncode=1, stdout='', stderr='').returncode
___________________ test_failing_find_does_not_stop_the_scan ___________________
tests/unit/test_crash_recovery_bootstrap.py:399: in test_failing_find_does_not_stop_the_scan
    assert result.returncode == 0, result.stderr
E   AssertionError: 
E   assert 1 == 0
E    +  where 1 = CompletedProcess(args=['bash', '/home/coder/workspaces/worktrees/IronClaude/issue-1779/src/superclaude/skills/sc-crash...n.sh', '/tmp/pytest-of-coder/pytest-1661/test_failing_find_does_not_sto0/project'], returncode=1, stdout='', stderr='').returncode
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
E    +  where 1 = CompletedProcess(args=['bash', '/home/coder/workspaces/worktrees/IronClaude/issue-1779/src/superclaude/skills/sc-crash...n.sh', '/tmp/pytest-of-coder/pytest-1661/test_closed_session_log_folder0/project'], returncode=1, stdout='', stderr='').returncode
___________________ test_closed_superclaude_folder_is_named ____________________
tests/unit/test_crash_recovery_bootstrap.py:456: in test_closed_superclaude_folder_is_named
    assert result.returncode == 0, result.stderr
E   AssertionError: 
E   assert 1 == 0
E    +  where 1 = CompletedProcess(args=['bash', '/home/coder/workspaces/worktrees/IronClaude/issue-1779/src/superclaude/skills/sc-crash...n.sh', '/tmp/pytest-of-coder/pytest-1661/test_closed_superclaude_folder0/project'], returncode=1, stdout='', stderr='').returncode
_________________ test_closed_claude_projects_folder_is_named __________________
tests/unit/test_crash_recovery_bootstrap.py:474: in test_closed_claude_projects_folder_is_named
    assert _named_on_stderr(result, ".claude/projects")
E   assert False
E    +  where False = _named_on_stderr(CompletedProcess(args=['bash', '/home/coder/workspaces/worktrees/IronClaude/issue-1779/src/superclaude/skills/sc-crash...    "dev_research":         "",\n    "docs":                 "",\n    "claudedocs":           ""\n  }\n}\n', stderr=''), '.claude/projects')
_____________________ test_output_is_json_for_hostile_text _____________________
tests/unit/test_crash_recovery_bootstrap.py:561: in test_output_is_json_for_hostile_text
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
tests/unit/test_crash_recovery_bootstrap.py:578: in test_long_log_line_stays_json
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
tests/unit/test_crash_recovery_bootstrap.py:593: in test_home_with_a_space_lists_whole_session_paths
    assert json.loads(result.stdout)["recent_sessions"] == [str(log)]
E   AssertionError: assert ['/tmp/pytest..._lists_w0/ho'] == ['/tmp/pytest...ession.jsonl']
E     
E     At index 0 diff: '/tmp/pytest-of-coder/pytest-1661/test_home_with_a_space_lists_w0/ho' != '/tmp/pytest-of-coder/pytest-1661/test_home_with_a_space_lists_w0/ho me/.claude/projects/-tmp-pytest-of-coder-pytest-1661-test-home-with-a-space-lists-w0-project/session.jsonl'
E     Use -v to get more diff
_______________________ test_failed_helper_ends_the_scan _______________________
tests/unit/test_crash_recovery_bootstrap.py:607: in test_failed_helper_ends_the_scan
    assert result.returncode != 0
E   assert 0 != 0
E    +  where 0 = CompletedProcess(args=['bash', '/home/coder/workspaces/worktrees/IronClaude/issue-1779/src/superclaude/skills/sc-crash...    "dev_research":         "",\n    "docs":                 "",\n    "claudedocs":           ""\n  }\n}\n', stderr='').returncode
=============================== warnings summary ===============================
tests/ci_support/lanes.py:134
  /home/coder/workspaces/worktrees/IronClaude/issue-1779/tests/ci_support/lanes.py:134: UserWarning: /home/coder/workspaces/worktrees/IronClaude/issue-1779/tests/ci_support/lanes.yaml: exclusion path 'tests/sprint/test_property_based.py' does not exist under /home/coder/workspaces/worktrees/IronClaude/issue-1779
    return [e["path"] for e in load_lanes(path)["exclusions"] if e["kind"] == kind]

-- Docs: https://docs.pytest.org/en/stable/how-to/capture-warnings.html
=========================== short test summary info ============================
FAILED tests/unit/test_crash_recovery_bootstrap.py::test_unreadable_folder_does_not_stop_the_scan
FAILED tests/unit/test_crash_recovery_bootstrap.py::test_failing_find_does_not_stop_the_scan
FAILED tests/unit/test_crash_recovery_bootstrap.py::test_unreadable_execution_log_is_named
FAILED tests/unit/test_crash_recovery_bootstrap.py::test_closed_session_log_folder_is_named
FAILED tests/unit/test_crash_recovery_bootstrap.py::test_closed_superclaude_folder_is_named
FAILED tests/unit/test_crash_recovery_bootstrap.py::test_closed_claude_projects_folder_is_named
FAILED tests/unit/test_crash_recovery_bootstrap.py::test_output_is_json_for_hostile_text
FAILED tests/unit/test_crash_recovery_bootstrap.py::test_long_log_line_stays_json
FAILED tests/unit/test_crash_recovery_bootstrap.py::test_home_with_a_space_lists_whole_session_paths
FAILED tests/unit/test_crash_recovery_bootstrap.py::test_failed_helper_ends_the_scan
10 failed, 39 passed, 1 warning in 3.53s
=== named tests of Task 2 ===
============================= test session starts ==============================
platform linux -- Python 3.11.15, pytest-9.2.0, pluggy-1.7.0 -- /home/coder/workspaces/worktrees/IronClaude/issue-1779/.venv/bin/python
SuperClaude: 6.5.0
rootdir: /home/coder/workspaces/worktrees/IronClaude/issue-1779
configfile: pyproject.toml
plugins: superclaude-6.5.0, anyio-4.16.0
collecting ... collected 49 items / 13 deselected / 36 selected
tests/unit/test_crash_recovery_bootstrap.py::test_since_never_runs_a_command[PWD[$(touch MARK)]h] PASSED [  2%]
tests/unit/test_crash_recovery_bootstrap.py::test_since_never_runs_a_command[PWD[$(touch MARK)]d] PASSED [  5%]
tests/unit/test_crash_recovery_bootstrap.py::test_since_accepts_leading_zeros PASSED [  8%]
tests/unit/test_crash_recovery_bootstrap.py::test_since_rejects_other_values[0h] PASSED [ 11%]
tests/unit/test_crash_recovery_bootstrap.py::test_since_rejects_other_values[00d] PASSED [ 13%]
tests/unit/test_crash_recovery_bootstrap.py::test_since_rejects_other_values[-5h] PASSED [ 16%]
tests/unit/test_crash_recovery_bootstrap.py::test_since_rejects_other_values[24] PASSED [ 19%]
tests/unit/test_crash_recovery_bootstrap.py::test_since_rejects_other_values[1.5h] PASSED [ 22%]
tests/unit/test_crash_recovery_bootstrap.py::test_since_rejects_other_values[h] PASSED [ 25%]
tests/unit/test_crash_recovery_bootstrap.py::test_since_rejects_other_values[5H] PASSED [ 27%]
tests/unit/test_crash_recovery_bootstrap.py::test_since_rejects_other_values[100000h] PASSED [ 30%]
tests/unit/test_crash_recovery_bootstrap.py::test_since_rejects_other_values[100000d] PASSED [ 33%]
tests/unit/test_crash_recovery_bootstrap.py::test_since_rejects_other_values[1h\n] PASSED [ 36%]
tests/unit/test_crash_recovery_bootstrap.py::test_since_rejects_another_second_argument PASSED [ 38%]
tests/unit/test_crash_recovery_bootstrap.py::test_since_rejects_an_empty_second_argument[args0] PASSED [ 41%]
tests/unit/test_crash_recovery_bootstrap.py::test_since_rejects_an_empty_second_argument[args1] PASSED [ 44%]
tests/unit/test_crash_recovery_bootstrap.py::test_since_rejects_an_empty_second_argument[args2] PASSED [ 47%]
tests/unit/test_crash_recovery_bootstrap.py::test_since_rejects_other_digits_in_a_language_locale[\uff11h] PASSED [ 50%]
tests/unit/test_crash_recovery_bootstrap.py::test_since_rejects_other_digits_in_a_language_locale[\uff13d] PASSED [ 52%]
tests/unit/test_crash_recovery_bootstrap.py::test_since_rejects_other_digits_in_a_language_locale[\xb2h] PASSED [ 55%]
tests/unit/test_crash_recovery_bootstrap.py::test_project_path_is_never_a_program PASSED [ 58%]
tests/unit/test_crash_recovery_bootstrap.py::test_since_default_and_window PASSED [ 61%]
tests/unit/test_crash_recovery_bootstrap.py::test_bootstrap_scan_resolves_session_logs_from_home PASSED [ 63%]
tests/unit/test_crash_recovery_bootstrap.py::test_bootstrap_scan_empty_and_large_inventories[absent] PASSED [ 66%]
tests/unit/test_crash_recovery_bootstrap.py::test_bootstrap_scan_empty_and_large_inventories[empty] PASSED [ 69%]
tests/unit/test_crash_recovery_bootstrap.py::test_bootstrap_scan_empty_and_large_inventories[large_sessions] PASSED [ 72%]
tests/unit/test_crash_recovery_bootstrap.py::test_bootstrap_scan_empty_and_large_inventories[large_artifacts] PASSED [ 75%]
tests/unit/test_crash_recovery_bootstrap.py::test_session_folder_name_uses_the_launcher_rule PASSED [ 77%]
tests/unit/test_crash_recovery_bootstrap.py::test_worktree_and_subfolder_are_repositories PASSED [ 80%]
tests/unit/test_crash_recovery_bootstrap.py::test_warning_from_git_does_not_hide_a_repository PASSED [ 83%]
tests/unit/test_crash_recovery_bootstrap.py::test_refused_repository_is_named_from_a_subfolder PASSED [ 86%]
tests/unit/test_crash_recovery_bootstrap.py::test_failing_git_status_is_named PASSED [ 88%]
tests/unit/test_crash_recovery_bootstrap.py::test_planted_git_program_is_not_run PASSED [ 91%]
tests/unit/test_crash_recovery_bootstrap.py::test_plain_folder_is_not_a_repository PASSED [ 94%]
tests/unit/test_crash_recovery_bootstrap.py::test_repository_without_commits PASSED [ 97%]
tests/unit/test_crash_recovery_bootstrap.py::test_stderr_is_empty_when_nothing_is_wrong PASSED [100%]
=============================== warnings summary ===============================
tests/ci_support/lanes.py:134
  /home/coder/workspaces/worktrees/IronClaude/issue-1779/tests/ci_support/lanes.py:134: UserWarning: /home/coder/workspaces/worktrees/IronClaude/issue-1779/tests/ci_support/lanes.yaml: exclusion path 'tests/sprint/test_property_based.py' does not exist under /home/coder/workspaces/worktrees/IronClaude/issue-1779
    return [e["path"] for e in load_lanes(path)["exclusions"] if e["kind"] == kind]
-- Docs: https://docs.pytest.org/en/stable/how-to/capture-warnings.html
================= 36 passed, 13 deselected, 1 warning in 3.84s =================

--- context from the parent (not part of the diff) ---
Codegraph run state: index_state=fresh access=mcp checked_at=2026-12-25T21:43:30Z worktree_root=/home/coder/workspaces/worktrees/IronClaude/issue-1779 (shell files are not indexed: graph:unsupported-language; the floor Grep/Read was used).
Q2b dependents: the diff changes `ENCODED_CWD`, `SESSION_DIR` and `git_state` and adds `could_not_check`, all inside bootstrap_scan.sh. Grep finds no other file that sources or calls these; the readers of the scan's output are src/superclaude/skills/sc-crash-recovery/SKILL.md and refs/investigators.md (text, changed in Task 6) and tests/unit/test_crash_recovery_bootstrap.py.
./artifacts/t2-test.log holds two runs: first the whole test file (the 10 tests that still fail there belong to Tasks 3 and 4: JSON helper and unreadable places), then, after the line "=== named tests of Task 2 ===", a verbose run of the tests this task's acceptance criteria name.


Delta diff from the previous reviewed tree (empty on the first review): 
diff --git a/src/superclaude/skills/sc-crash-recovery/scripts/bootstrap_scan.sh b/src/superclaude/skills/sc-crash-recovery/scripts/bootstrap_scan.sh
index f880dfaa0..1e21fb30b 100755
--- a/src/superclaude/skills/sc-crash-recovery/scripts/bootstrap_scan.sh
+++ b/src/superclaude/skills/sc-crash-recovery/scripts/bootstrap_scan.sh
@@ -85,10 +85,12 @@ recent_sessions() {
 # that git status would run. The counts cover the scanned folder only (-- .).
 git_state() {
   local g=(git -c core.fsmonitor=false -C "$ABS_PROJECT")
-  local message dirty unstaged untracked last_commit
+  local answer message dirty unstaged untracked last_commit
   if [[ ! -e "$ABS_PROJECT/.git" ]]; then
-    # A subfolder of a repository has no .git of its own: ask git.
-    if ! message=$("${g[@]}" rev-parse --is-inside-work-tree 2>&1); then
+    # A subfolder of a repository has no .git of its own: ask git. The answer is read from
+    # stdout alone, so a warning beside it does not hide a repository.
+    if ! answer=$("${g[@]}" rev-parse --is-inside-work-tree 2>/dev/null); then
+      message=$("${g[@]}" rev-parse --is-inside-work-tree 2>&1 >/dev/null) || true
       case "$message" in
         'fatal: not a git repository (or any of the parent directories): .git') ;;
         'fatal: not a git repository (or any parent up to mount point '*) ;;
@@ -100,7 +102,7 @@ git_state() {
       printf '{"is_repo":false}'
       return 0
     fi
-    if [[ "$message" != true ]]; then
+    if [[ "$answer" != true ]]; then
       printf '{"is_repo":false}'
       return 0
     fi
diff --git a/tests/unit/test_crash_recovery_bootstrap.py b/tests/unit/test_crash_recovery_bootstrap.py
index b048c7ecb..ce2cbe874 100644
--- a/tests/unit/test_crash_recovery_bootstrap.py
+++ b/tests/unit/test_crash_recovery_bootstrap.py
@@ -499,6 +499,16 @@ def test_worktree_and_subfolder_are_repositories(tmp_path):
     assert git["untracked"] == 1
 
 
+def test_warning_from_git_does_not_hide_a_repository(tmp_path):
+    project = _project(tmp_path)
+    _repo(tmp_path, project)
+    (project / "sub").mkdir()
+    env = _stand_in(tmp_path, "git", 'echo "warning: stand-in" >&2\nexec {real} "$@"')
+    result = _run_scan(tmp_path, project / "sub", env=env)
+    assert result.returncode == 0, result.stderr
+    assert json.loads(result.stdout)["git"]["is_repo"] is True
+
+
 def test_refused_repository_is_named_from_a_subfolder(tmp_path):
     project = _project(tmp_path)
     _repo(tmp_path, project)


Earlier blocking findings of this start (empty on the first review): 
F1.1 sev=blocking trigger=B4 ac=scope at=src/superclaude/skills/sc-crash-recovery/scripts/bootstrap_scan.sh:103 anchor="or when `git rev-parse --is-inside-work-tree` prints `true`" chk=n,n,n,y family=revparse-stderr-merged fix=on a successful rev-parse, take the last line of the captured text as the answer (repository when it is `true`) and print any lines before it to stderr; or capture stdout alone for the success test covers="the project is a repository when `.git` exists as a file or a folder, or when `git rev-parse --is-inside-work-tree` prints `true`" first=start origin=new: Line 91 captures git's error stream together with its answer (`2>&1`), and line 103 then demands that the whole captured text equals `true`. When git succeeds, prints `true` and also prints a warning, the captured text is the warning plus `true`. A subfolder of a real repository is then reported as `{"is_repo":false}`, and the warning is swallowed with no `could not fully check:` line. Reasoned from the code, not run. No test in the file covers a successful rev-parse that also warns.


Saved-probe re-check hit locations (may be empty): 
probe-1-1.md family revparse-stderr-merged, re-run on the current tree:
src/superclaude/skills/sc-crash-recovery/scripts/bootstrap_scan.sh:93
src/superclaude/skills/sc-crash-recovery/scripts/bootstrap_scan.sh:105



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
