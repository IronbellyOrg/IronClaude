c02775a466f3329428c645fa1fee0e455be58a4a
Review one task for spec compliance.

Task brief: 
## Task 4: Keep scanning past a place that cannot be read, and name it

Depends on: Task 3

In `src/superclaude/skills/sc-crash-recovery/scripts/bootstrap_scan.sh`:

- The six `find` calls (in `mtime_of`, `count_in`, `count_md_in`, `recent_files`, `recent_sessions` and `task_state`) and the three file reads of `sprints_state` (lines 107, 109 and 113) stop hiding their errors. When one of them fails, the program's own message stays on stderr, the scan adds one line `could not fully check: <path>` (the folder that was searched, or the file that was read), keeps what was found, and goes on. The status of `find` is read from the pipeline (`PIPESTATUS`); a failed helper call still ends the scan non-zero (Task 3).
- The line names the searched folder; the program's own message beside it names the blocked folder inside it. One blocked folder can therefore be named by more than one line, because several searches walk the project.
- If `~/.claude` or `~/.claude/projects` exists but cannot be entered, the scan prints one `could not fully check: <path>` line for it.
- The recent-tasks search of `task_state` runs only when `.dev/tasks/to-do` exists, so a project without that folder prints nothing on stderr.
- stdout stays pure JSON: every message of this task goes to stderr. The exit status stays 0 for every case of this task.
- Update the header comment (lines 2-6) with one line that says what stderr holds.

Acceptance criteria:
- `test_unreadable_folder_does_not_stop_the_scan`, `test_failing_find_does_not_stop_the_scan`, `test_unreadable_execution_log_is_named`, `test_closed_session_log_folder_is_named`, `test_closed_superclaude_folder_is_named` (F2) and `test_closed_claude_projects_folder_is_named` (F6) pass (the five that need a closed folder or file are skipped when run as root; `test_failing_find_does_not_stop_the_scan` runs for any user).
- `test_stderr_is_empty_when_nothing_is_wrong` still passes, also for a project without `.dev`.
- `test_failed_helper_ends_the_scan` still passes: a failed helper is not turned into a `could not fully check:` line. So exit 0 always means that stdout is one valid JSON object: every scan test that sees exit 0 also parses stdout.
- Every scan test of Task 1 now passes, and so do the tests of sub-issue 1. Output of the run of the whole file saved to `./artifacts/t4-test.log`.
- Start state: none, reads no runtime id at start: src/superclaude/skills/sc-crash-recovery/scripts/bootstrap_scan.sh:12

AC ids: the bullets under 'Acceptance criteria:' are T4.AC1, T4.AC2, ... in order.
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

Start sha: c02775a466f3329428c645fa1fee0e455be58a4a
Diff against the start snapshot: 
diff --git a/src/superclaude/skills/sc-crash-recovery/scripts/bootstrap_scan.sh b/src/superclaude/skills/sc-crash-recovery/scripts/bootstrap_scan.sh
index 49186fc74..e748add80 100755
--- a/src/superclaude/skills/sc-crash-recovery/scripts/bootstrap_scan.sh
+++ b/src/superclaude/skills/sc-crash-recovery/scripts/bootstrap_scan.sh
@@ -4,6 +4,8 @@
 #
 # Outputs JSON to stdout. No network, no writes. Designed to run in <2s
 # so the orchestrator can decide which investigators to spawn.
+# stderr: for each place that could not be read, the failing program's own message
+# and one line "could not fully check: <place>"; the scan goes on and still exits 0.
 
 set -euo pipefail
 # In a language locale such as en_US.UTF-8, [0-9] also matches full-width and superscript digits.
@@ -68,41 +70,67 @@ could_not_check() {
   printf 'could not fully check: %s\n' "$1" >&2
 }
 
+# The functions below run inside $( ), where a failing pipeline does not end the script.
+# Each reads the status of find from PIPESTATUS: when find failed, its own message is on
+# stderr, the searched folder is named, what was found is kept and the scan goes on.
+# A failed to_json makes the function return non-zero, which ends the scan at its assignment.
+
 # Helper: print most-recent mtime in a tree as ISO-ish or nothing if none.
 mtime_of() {
   local dir="$1" newest
   [[ -d "$dir" ]] || return 0
-  newest=$(find "$dir" -type f -printf '%T@\n' 2>/dev/null | sort -n -r | sed -n '1p') || true
+  newest=$(find "$dir" -type f -printf '%T@\n' | sort -n -r | sed -n '1p'; exit "${PIPESTATUS[0]}") \
+    || could_not_check "$dir"
   [[ -z "$newest" ]] || date -u -d "@$newest" +"%Y-%m-%dT%H:%M:%SZ"
 }
 
 # One fixed character per file, so a file name with a line end counts once.
 count_in() {
-  local dir="$1"
+  local dir="$1" count
   [[ -d "$dir" ]] || { echo 0; return; }
-  find "$dir" -type f -printf 'x' 2>/dev/null | wc -c
+  count=$(find "$dir" -type f -printf 'x' | wc -c; exit "${PIPESTATUS[0]}") \
+    || could_not_check "$dir"
+  echo "$count"
 }
 
 # Count markdown memory files (*.md) anywhere under a directory.
 count_md_in() {
-  local dir="$1"
+  local dir="$1" count
   [[ -d "$dir" ]] || { echo 0; return; }
-  find "$dir" -type f -name '*.md' -printf 'x' 2>/dev/null | wc -c
+  count=$(find "$dir" -type f -name '*.md' -printf 'x' | wc -c; exit "${PIPESTATUS[0]}") \
+    || could_not_check "$dir"
+  echo "$count"
 }
 
 # Find pipeline state files newer than SINCE_HOURS, anywhere under project: a JSON list, at most 20.
 # Paths stay NUL-ended from find to to_json; sed reads all its input, so find never gets a closed pipe.
 recent_files() {
-  local pattern="$1"
-  find . -type f -name "$pattern" -mmin "-$(( SINCE_HOURS * 60 ))" -printf '%P\0' 2>/dev/null \
+  local pattern="$1" status
+  find . -type f -name "$pattern" -mmin "-$(( SINCE_HOURS * 60 ))" -printf '%P\0' \
     | sed -z -n '1,20p' | to_json
+  status=("${PIPESTATUS[@]}")
+  (( status[0] == 0 )) || could_not_check "$ABS_PROJECT"
+  (( status[1] == 0 && status[2] == 0 ))
 }
 
 # Recent claude session logs for this cwd, last 3 by mtime: a JSON list of full paths.
 recent_sessions() {
-  [[ -d "$SESSION_DIR" ]] || { printf '[]'; return 0; }
-  find "$SESSION_DIR" -maxdepth 1 -type f -name "*.jsonl" -printf '%T@ %p\0' 2>/dev/null \
+  local parent status
+  if [[ ! -d "$SESSION_DIR" ]]; then
+    # A parent folder that exists but cannot be entered hides the session logs: name it.
+    for parent in "$HOME/.claude" "$HOME/.claude/projects"; do
+      if [[ -d "$parent" && ! -x "$parent" ]]; then
+        could_not_check "$parent"
+      fi
+    done
+    printf '[]'
+    return 0
+  fi
+  find "$SESSION_DIR" -maxdepth 1 -type f -name "*.jsonl" -printf '%T@ %p\0' \
     | sort -z -n -r | sed -z -n '1,3{s/^[^ ]* //;p}' | to_json
+  status=("${PIPESTATUS[@]}")
+  (( status[0] == 0 )) || could_not_check "$SESSION_DIR"
+  (( status[1] == 0 && status[2] == 0 && status[3] == 0 ))
 }
 
 # Git state, if repo. Every git call turns core.fsmonitor off: that setting names a program
@@ -144,6 +172,11 @@ git_state() {
     "$dirty" "$untracked" "$unstaged_json" "$last_commit_json"
 }
 
+# Print a small state file without white space; name it when it cannot be read.
+read_exit_code() {
+  tr -d '[:space:]' < "$1" || could_not_check "$1"
+}
+
 # Sprint state: for each .dev/releases/current/* with a manifest, summarize.
 # One to_json call for all rows, so the number of python starts does not grow with the project.
 sprints_state() {
@@ -159,14 +192,15 @@ sprints_state() {
     # with fallback to in-release path for legacy archives.
     state_sentinel="$ABS_PROJECT/.dev/sprint-state/$name/.sprint-exitcode"
     if [[ -f "$state_sentinel" ]]; then
-      exit_code=$(tr -d '[:space:]' < "$state_sentinel" 2>/dev/null || echo "")
+      exit_code=$(read_exit_code "$state_sentinel")
     elif [[ -f "$d/.sprint-exitcode" ]]; then
-      exit_code=$(tr -d '[:space:]' < "$d/.sprint-exitcode" 2>/dev/null || echo "")
+      exit_code=$(read_exit_code "${d}.sprint-exitcode")
     fi
     log_tail=""
     if [[ -f "$d/execution-log.jsonl" ]]; then
       # Cut to 300 bytes first; to_json encodes afterwards (a cut character becomes U+FFFD).
-      log_tail=$(tail -n 1 -- "$d/execution-log.jsonl" 2>/dev/null | tr -d '\000' | tr '\n' ' ' | cut -b1-300) || true
+      log_tail=$(tail -n 1 -- "${d}execution-log.jsonl" | tr -d '\000' | tr '\n' ' ' | cut -b1-300; exit "${PIPESTATUS[0]}") \
+        || could_not_check "${d}execution-log.jsonl"
     fi
     manifest_status=""
     [[ -f "$d/manifest.json" ]] && manifest_status="present"
@@ -178,16 +212,20 @@ sprints_state() {
 task_state() {
   local todo_dir="$ABS_PROJECT/.dev/tasks/to-do"
   local done_dir="$ABS_PROJECT/.dev/tasks/done"
-  local todo_count done_count recent_todo_json
+  local todo_count done_count status recent_todo_json="[]"
   todo_count=$(count_in "$todo_dir")
   done_count=$(count_in "$done_dir")
   # Relative path (the script has changed into the project): no program is built from the project path.
-  # A missing folder is normal, so find's status is not read here: only a failed to_json counts.
-  recent_todo_json=$(
-    find .dev/tasks/to-do -maxdepth 2 -name "*.md" -mmin "-$(( SINCE_HOURS * 60 ))" -print0 2>/dev/null \
-      | sed -z -n '1,5p' | to_json
-    exit "${PIPESTATUS[2]}"
-  ) || return 1
+  # Only when the folder exists, so a project without it prints nothing on stderr.
+  if [[ -d .dev/tasks/to-do ]]; then
+    recent_todo_json=$(
+      find .dev/tasks/to-do -maxdepth 2 -name "*.md" -mmin "-$(( SINCE_HOURS * 60 ))" -print0 \
+        | sed -z -n '1,5p' | to_json
+      status=("${PIPESTATUS[@]}")
+      (( status[0] == 0 )) || could_not_check "$todo_dir"
+      (( status[1] == 0 && status[2] == 0 ))
+    ) || return 1
+  fi
   printf '{"todo_count":%s,"done_count":%s,"recent_modified":%s}' \
     "$todo_count" "$done_count" "$recent_todo_json"
 }
diff --git a/tests/unit/test_crash_recovery_bootstrap.py b/tests/unit/test_crash_recovery_bootstrap.py
index ce2cbe874..3be233c45 100644
--- a/tests/unit/test_crash_recovery_bootstrap.py
+++ b/tests/unit/test_crash_recovery_bootstrap.py
@@ -631,6 +631,7 @@ def test_planted_git_program_is_not_run(tmp_path):
     marker.unlink()
     result = _run_scan(tmp_path, project)
     assert result.returncode == 0, result.stderr
+    json.loads(result.stdout)
     assert not marker.exists()
 
 
@@ -656,6 +657,7 @@ def test_stderr_is_empty_when_nothing_is_wrong(tmp_path):
     for project in (with_tasks, _project(tmp_path, "no-dev")):
         result = _run_scan(tmp_path, project)
         assert result.returncode == 0, result.stderr
+        json.loads(result.stdout)
         assert result.stderr == ""
 
 
@@ -686,4 +688,5 @@ def test_scan_loads_no_code_from_the_project(tmp_path):
     (project / ".dev/releases/current/r1").mkdir(parents=True)
     result = _run_scan(tmp_path, project)
     assert result.returncode == 0, result.stderr
+    json.loads(result.stdout)
     assert list(tmp_path.rglob("MARK")) == []

--- new untracked file .dev/tasks/to-do/TASK-WF-plan04CrashRecov-20261225-213615/artifacts/t4-test.log (full contents) ---
.................................................                        [100%]
=============================== warnings summary ===============================
tests/ci_support/lanes.py:134
  /home/coder/workspaces/worktrees/IronClaude/issue-1779/tests/ci_support/lanes.py:134: UserWarning: /home/coder/workspaces/worktrees/IronClaude/issue-1779/tests/ci_support/lanes.yaml: exclusion path 'tests/sprint/test_property_based.py' does not exist under /home/coder/workspaces/worktrees/IronClaude/issue-1779
    return [e["path"] for e in load_lanes(path)["exclusions"] if e["kind"] == kind]

-- Docs: https://docs.pytest.org/en/stable/how-to/capture-warnings.html
49 passed, 1 warning in 9.93s
=== every test, verbose ===
============================= test session starts ==============================
platform linux -- Python 3.11.15, pytest-9.2.0, pluggy-1.7.0 -- /home/coder/workspaces/worktrees/IronClaude/issue-1779/.venv/bin/python
SuperClaude: 6.5.0
rootdir: /home/coder/workspaces/worktrees/IronClaude/issue-1779
configfile: pyproject.toml
plugins: superclaude-6.5.0, anyio-4.16.0
collecting ... collected 49 items
tests/unit/test_crash_recovery_bootstrap.py::test_since_never_runs_a_command[PWD[$(touch MARK)]h] PASSED [  2%]
tests/unit/test_crash_recovery_bootstrap.py::test_since_never_runs_a_command[PWD[$(touch MARK)]d] PASSED [  4%]
tests/unit/test_crash_recovery_bootstrap.py::test_since_accepts_leading_zeros PASSED [  6%]
tests/unit/test_crash_recovery_bootstrap.py::test_since_rejects_other_values[0h] PASSED [  8%]
tests/unit/test_crash_recovery_bootstrap.py::test_since_rejects_other_values[00d] PASSED [ 10%]
tests/unit/test_crash_recovery_bootstrap.py::test_since_rejects_other_values[-5h] PASSED [ 12%]
tests/unit/test_crash_recovery_bootstrap.py::test_since_rejects_other_values[24] PASSED [ 14%]
tests/unit/test_crash_recovery_bootstrap.py::test_since_rejects_other_values[1.5h] PASSED [ 16%]
tests/unit/test_crash_recovery_bootstrap.py::test_since_rejects_other_values[h] PASSED [ 18%]
tests/unit/test_crash_recovery_bootstrap.py::test_since_rejects_other_values[5H] PASSED [ 20%]
tests/unit/test_crash_recovery_bootstrap.py::test_since_rejects_other_values[100000h] PASSED [ 22%]
tests/unit/test_crash_recovery_bootstrap.py::test_since_rejects_other_values[100000d] PASSED [ 24%]
tests/unit/test_crash_recovery_bootstrap.py::test_since_rejects_other_values[1h\n] PASSED [ 26%]
tests/unit/test_crash_recovery_bootstrap.py::test_since_rejects_another_second_argument PASSED [ 28%]
tests/unit/test_crash_recovery_bootstrap.py::test_since_rejects_an_empty_second_argument[args0] PASSED [ 30%]
tests/unit/test_crash_recovery_bootstrap.py::test_since_rejects_an_empty_second_argument[args1] PASSED [ 32%]
tests/unit/test_crash_recovery_bootstrap.py::test_since_rejects_an_empty_second_argument[args2] PASSED [ 34%]
tests/unit/test_crash_recovery_bootstrap.py::test_since_rejects_other_digits_in_a_language_locale[\uff11h] PASSED [ 36%]
tests/unit/test_crash_recovery_bootstrap.py::test_since_rejects_other_digits_in_a_language_locale[\uff13d] PASSED [ 38%]
tests/unit/test_crash_recovery_bootstrap.py::test_since_rejects_other_digits_in_a_language_locale[\xb2h] PASSED [ 40%]
tests/unit/test_crash_recovery_bootstrap.py::test_project_path_is_never_a_program PASSED [ 42%]
tests/unit/test_crash_recovery_bootstrap.py::test_since_default_and_window PASSED [ 44%]
tests/unit/test_crash_recovery_bootstrap.py::test_skill_pre_approves_only_these_tools PASSED [ 46%]
tests/unit/test_crash_recovery_bootstrap.py::test_bootstrap_scan_resolves_session_logs_from_home PASSED [ 48%]
tests/unit/test_crash_recovery_bootstrap.py::test_bootstrap_scan_empty_and_large_inventories[absent] PASSED [ 51%]
tests/unit/test_crash_recovery_bootstrap.py::test_bootstrap_scan_empty_and_large_inventories[empty] PASSED [ 53%]
tests/unit/test_crash_recovery_bootstrap.py::test_bootstrap_scan_empty_and_large_inventories[large_sessions] PASSED [ 55%]
tests/unit/test_crash_recovery_bootstrap.py::test_bootstrap_scan_empty_and_large_inventories[large_artifacts] PASSED [ 57%]
tests/unit/test_crash_recovery_bootstrap.py::test_session_folder_name_uses_the_launcher_rule PASSED [ 59%]
tests/unit/test_crash_recovery_bootstrap.py::test_unreadable_folder_does_not_stop_the_scan PASSED [ 61%]
tests/unit/test_crash_recovery_bootstrap.py::test_failing_find_does_not_stop_the_scan PASSED [ 63%]
tests/unit/test_crash_recovery_bootstrap.py::test_unreadable_execution_log_is_named PASSED [ 65%]
tests/unit/test_crash_recovery_bootstrap.py::test_closed_session_log_folder_is_named PASSED [ 67%]
tests/unit/test_crash_recovery_bootstrap.py::test_closed_superclaude_folder_is_named PASSED [ 69%]
tests/unit/test_crash_recovery_bootstrap.py::test_closed_claude_projects_folder_is_named PASSED [ 71%]
tests/unit/test_crash_recovery_bootstrap.py::test_worktree_and_subfolder_are_repositories PASSED [ 73%]
tests/unit/test_crash_recovery_bootstrap.py::test_warning_from_git_does_not_hide_a_repository PASSED [ 75%]
tests/unit/test_crash_recovery_bootstrap.py::test_refused_repository_is_named_from_a_subfolder PASSED [ 77%]
tests/unit/test_crash_recovery_bootstrap.py::test_failing_git_status_is_named PASSED [ 79%]
tests/unit/test_crash_recovery_bootstrap.py::test_output_is_json_for_hostile_text PASSED [ 81%]
tests/unit/test_crash_recovery_bootstrap.py::test_long_log_line_stays_json PASSED [ 83%]
tests/unit/test_crash_recovery_bootstrap.py::test_home_with_a_space_lists_whole_session_paths PASSED [ 85%]
tests/unit/test_crash_recovery_bootstrap.py::test_failed_helper_ends_the_scan PASSED [ 87%]
tests/unit/test_crash_recovery_bootstrap.py::test_planted_git_program_is_not_run PASSED [ 89%]
tests/unit/test_crash_recovery_bootstrap.py::test_plain_folder_is_not_a_repository PASSED [ 91%]
tests/unit/test_crash_recovery_bootstrap.py::test_repository_without_commits PASSED [ 93%]
tests/unit/test_crash_recovery_bootstrap.py::test_stderr_is_empty_when_nothing_is_wrong PASSED [ 95%]
tests/unit/test_crash_recovery_bootstrap.py::test_empty_folders_give_empty_lists PASSED [ 97%]
tests/unit/test_crash_recovery_bootstrap.py::test_scan_loads_no_code_from_the_project PASSED [100%]
=============================== warnings summary ===============================
tests/ci_support/lanes.py:134
  /home/coder/workspaces/worktrees/IronClaude/issue-1779/tests/ci_support/lanes.py:134: UserWarning: /home/coder/workspaces/worktrees/IronClaude/issue-1779/tests/ci_support/lanes.yaml: exclusion path 'tests/sprint/test_property_based.py' does not exist under /home/coder/workspaces/worktrees/IronClaude/issue-1779
    return [e["path"] for e in load_lanes(path)["exclusions"] if e["kind"] == kind]
-- Docs: https://docs.pytest.org/en/stable/how-to/capture-warnings.html
======================== 49 passed, 1 warning in 9.17s =========================

--- context from the parent (not part of the diff) ---
Codegraph run state: index_state=fresh access=mcp checked_at=2026-12-25T21:43:30Z worktree_root=/home/coder/workspaces/worktrees/IronClaude/issue-1779 (shell files are not indexed: graph:unsupported-language; the floor Grep/Read was used).
Q2b dependents: the diff changes functions of bootstrap_scan.sh (`mtime_of`, `count_in`, `count_md_in`, `recent_files`, `recent_sessions`, `sprints_state`, `task_state`) and adds `read_exit_code`. Grep finds no other file that sources or calls them; the readers of the scan's stderr and output are SKILL.md and refs/investigators.md of the skill (text, changed in Task 6) and tests/unit/test_crash_recovery_bootstrap.py.
The test file change of this task: three tests that saw exit 0 without parsing stdout now parse it (acceptance criterion 3).
./artifacts/t4-test.log holds the run of the whole test file after this task (run as user id 1000, not root; no test skipped).
Line numbers you cite must be line numbers of the files on disk (read them in the checkout), not line numbers of this prompt.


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
