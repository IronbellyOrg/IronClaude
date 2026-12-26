e93224cd65671e1af3149c9cd76a4c7c55f4299e
Review one task for spec compliance.

Task brief: 
## Task 3: Build every string and list of the output with one JSON helper

Depends on: Task 2

In `src/superclaude/skills/sc-crash-recovery/scripts/bootstrap_scan.sh`:

- Add one helper `to_json`: `python3 -I -c '<short program>' "$@"`. It reads NUL-ended strings on stdin and prints a JSON list of them; with key names as arguments it prints a list of objects, one per group of fields, with the keys in the order given. It drops only the one empty piece after the last NUL, turns bytes that are not valid UTF-8 into the replacement character, and exits non-zero when the number of fields does not divide by the number of keys. A two-line `json_str` wraps it for one value.
- Replace every pasted string and every hand-built list with the helper: the error text of line 28; `project`, `path` and `session_log_dir` of the final block; the four `awk` list builders of lines 143-148 and the one of line 136; `unstaged` and `last_commit` of `git_state` (the quote escaping of line 86 goes, or text would be escaped twice); and the rows of `sprints_state` (one helper call for all rows with the keys `name`, `exit_code`, `manifest`, `last_log_event`, so the number of Python starts does not grow with the project; the quote escaping of line 113 goes; the log tail is cut to 300 bytes first and encoded afterwards).
- Paths travel NUL-ended through pipes into the helper, never through a shell variable: `recent_files` (lines 64-68), `recent_sessions` (lines 71-75, which today cuts a path at its first space) and the recent-tasks search of `task_state` (line 133) use `find` with NUL endings. Every limit on a list (20, 3 and 5 entries) is applied by a step that reads all its input (`sed -z -n`), never by `head`, which can close the pipe while `find` still writes.
- `count_in` and `count_md_in` (lines 50-61) print one fixed character per file and count those, so a file name with a line end counts once. `mtime_of` (lines 41-48) prints the time only, without the path.
- Every piece that uses the helper is assigned to a variable before the final block (for example `GIT=$(git_state)`), and a function returns non-zero when a helper call inside it failed, so the scan ends non-zero. Git failures inside `git_state` stay tolerated as in Task 2. `python3` missing is the same case: the scan ends non-zero.
- Numbers and true/false values stay unquoted as today.

Acceptance criteria:
- `test_output_is_json_for_hostile_text`, `test_long_log_line_stays_json`, `test_home_with_a_space_lists_whole_session_paths` and `test_failed_helper_ends_the_scan` pass.
- The guard tests `test_scan_loads_no_code_from_the_project` and `test_empty_folders_give_empty_lists` still pass; `test_project_path_is_never_a_program` and `test_bootstrap_scan_empty_and_large_inventories` (2000 entries, lists capped at 20 and 3) still pass within the 30 second limit of the test helper.
- For one made-up project, the keys of the output and their order, at the top level and inside `git`, `tasks`, `most_recent_mtimes` and each `sprints` row, are the same before and after this task (compared in a test or with a saved before and after output under `./artifacts/`).
- The scan holds no `awk` list builder, no quote escaping with `sed` or `${...//\"/...}`, and every `python3` call has `-I`.
- Output of the test run saved to `./artifacts/t3-test.log`.
- Start state: none, reads no runtime id at start: src/superclaude/skills/sc-crash-recovery/scripts/bootstrap_scan.sh:12

AC ids: the bullets under 'Acceptance criteria:' are T3.AC1, T3.AC2, ... in order.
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

Start sha: e93224cd65671e1af3149c9cd76a4c7c55f4299e
Diff against the start snapshot: 
diff --git a/src/superclaude/skills/sc-crash-recovery/scripts/bootstrap_scan.sh b/src/superclaude/skills/sc-crash-recovery/scripts/bootstrap_scan.sh
index 1e21fb30b..49186fc74 100755
--- a/src/superclaude/skills/sc-crash-recovery/scripts/bootstrap_scan.sh
+++ b/src/superclaude/skills/sc-crash-recovery/scripts/bootstrap_scan.sh
@@ -9,6 +9,30 @@ set -euo pipefail
 # In a language locale such as en_US.UTF-8, [0-9] also matches full-width and superscript digits.
 export LC_ALL=C
 
+# JSON for NUL-ended strings on stdin: a list of strings, or with key names as arguments
+# a list of objects, one per group of fields. -I: no code is loaded from the project folder.
+to_json() {
+  python3 -I -c '
+import json, sys
+keys = sys.argv[1:]
+parts = sys.stdin.buffer.read().split(b"\0")
+if parts[-1] == b"":
+    parts.pop()
+items = [part.decode("utf-8", "replace") for part in parts]
+if keys:
+    if len(items) % len(keys):
+        sys.exit(1)
+    items = [dict(zip(keys, items[i:i + len(keys)])) for i in range(0, len(items), len(keys))]
+json.dump(items, sys.stdout)
+' "$@"
+}
+
+# JSON for one string.
+json_str() {
+  local list
+  list=$(printf '%s\0' "$1" | to_json) && list=${list#\[} && printf '%s' "${list%\]}"
+}
+
 PROJECT="${1:-$(pwd)}"
 SINCE_HOURS=72
 # Count, not emptiness: an empty second argument is refused like any other.
@@ -25,7 +49,7 @@ if (( $# >= 2 )); then
 fi
 
 if [[ ! -d "$PROJECT" ]]; then
-  echo "{\"error\":\"project path not found\",\"path\":\"$PROJECT\"}" >&2
+  printf '{"error":"project path not found","path":%s}\n' "$(json_str "$PROJECT")" >&2
   exit 2
 fi
 
@@ -44,48 +68,48 @@ could_not_check() {
   printf 'could not fully check: %s\n' "$1" >&2
 }
 
-# Helper: print most-recent mtime in a tree as ISO-ish or "" if none.
+# Helper: print most-recent mtime in a tree as ISO-ish or nothing if none.
 mtime_of() {
-  local dir="$1"
-  [[ -d "$dir" ]] || { echo ""; return; }
-  find "$dir" -type f -printf '%T@ %p\n' 2>/dev/null \
-    | sort -n -r | sed -n '1p' \
-    | awk '{print $1}' \
-    | xargs -I{} date -u -d "@{}" +"%Y-%m-%dT%H:%M:%SZ" 2>/dev/null || echo ""
+  local dir="$1" newest
+  [[ -d "$dir" ]] || return 0
+  newest=$(find "$dir" -type f -printf '%T@\n' 2>/dev/null | sort -n -r | sed -n '1p') || true
+  [[ -z "$newest" ]] || date -u -d "@$newest" +"%Y-%m-%dT%H:%M:%SZ"
 }
 
+# One fixed character per file, so a file name with a line end counts once.
 count_in() {
   local dir="$1"
   [[ -d "$dir" ]] || { echo 0; return; }
-  find "$dir" -type f 2>/dev/null | wc -l | tr -d ' '
+  find "$dir" -type f -printf 'x' 2>/dev/null | wc -c
 }
 
 # Count markdown memory files (*.md) anywhere under a directory.
 count_md_in() {
   local dir="$1"
   [[ -d "$dir" ]] || { echo 0; return; }
-  find "$dir" -type f -name '*.md' 2>/dev/null | wc -l | tr -d ' '
+  find "$dir" -type f -name '*.md' -printf 'x' 2>/dev/null | wc -c
 }
 
-# Find pipeline state files newer than SINCE_HOURS, anywhere under project.
+# Find pipeline state files newer than SINCE_HOURS, anywhere under project: a JSON list, at most 20.
+# Paths stay NUL-ended from find to to_json; sed reads all its input, so find never gets a closed pipe.
 recent_files() {
   local pattern="$1"
-  find . -type f -name "$pattern" -mmin "-$(( SINCE_HOURS * 60 ))" 2>/dev/null \
-    | sed -n '1,20p' | sed 's|^\./||'
+  find . -type f -name "$pattern" -mmin "-$(( SINCE_HOURS * 60 ))" -printf '%P\0' 2>/dev/null \
+    | sed -z -n '1,20p' | to_json
 }
 
-# Recent claude session logs for this cwd, last 3 by mtime.
+# Recent claude session logs for this cwd, last 3 by mtime: a JSON list of full paths.
 recent_sessions() {
-  [[ -d "$SESSION_DIR" ]] || return 0
-  find "$SESSION_DIR" -maxdepth 1 -type f -name "*.jsonl" -printf '%T@ %p\n' 2>/dev/null \
-    | sort -n -r | sed -n '1,3p' | awk '{print $2}'
+  [[ -d "$SESSION_DIR" ]] || { printf '[]'; return 0; }
+  find "$SESSION_DIR" -maxdepth 1 -type f -name "*.jsonl" -printf '%T@ %p\0' 2>/dev/null \
+    | sort -z -n -r | sed -z -n '1,3{s/^[^ ]* //;p}' | to_json
 }
 
 # Git state, if repo. Every git call turns core.fsmonitor off: that setting names a program
 # that git status would run. The counts cover the scanned folder only (-- .).
 git_state() {
   local g=(git -c core.fsmonitor=false -C "$ABS_PROJECT")
-  local answer message dirty unstaged untracked last_commit
+  local answer message dirty unstaged untracked last_commit unstaged_json last_commit_json
   if [[ ! -e "$ABS_PROJECT/.git" ]]; then
     # A subfolder of a repository has no .git of its own: ask git. The answer is read from
     # stdout alone, so a warning beside it does not hide a repository.
@@ -114,20 +138,22 @@ git_state() {
   untracked=$("${g[@]}" ls-files --others --exclude-standard 2>/dev/null | wc -l) || true
   # No commits yet is normal, so this one stays silent.
   last_commit=$("${g[@]}" log -1 --format='%ci %h %s' 2>/dev/null | sed -n '1p') || true
-  printf '{"is_repo":true,"dirty_files":%s,"untracked":%s,"unstaged":"%s","last_commit":"%s"}' \
-    "$dirty" "$untracked" "${unstaged//\"/\\\"}" "${last_commit//\"/\\\"}"
+  unstaged_json=$(json_str "$unstaged") || return 1
+  last_commit_json=$(json_str "$last_commit") || return 1
+  printf '{"is_repo":true,"dirty_files":%s,"untracked":%s,"unstaged":%s,"last_commit":%s}' \
+    "$dirty" "$untracked" "$unstaged_json" "$last_commit_json"
 }
 
 # Sprint state: for each .dev/releases/current/* with a manifest, summarize.
+# One to_json call for all rows, so the number of python starts does not grow with the project.
 sprints_state() {
   local base="$ABS_PROJECT/.dev/releases/current"
   [[ -d "$base" ]] || { echo "[]"; return; }
-  local first=1
-  printf '['
+  local d name exit_code log_tail manifest_status state_sentinel
   for d in "$base"/*/; do
     [[ -d "$d" ]] || continue
-    local name exit_code log_tail manifest_status state_sentinel
-    name=$(basename "$d")
+    name=${d%/}
+    name=${name##*/}
     exit_code=""
     # Reads .sprint-exitcode from .dev/sprint-state/<release-name>/ (post-FU-001)
     # with fallback to in-release path for legacy archives.
@@ -139,58 +165,62 @@ sprints_state() {
     fi
     log_tail=""
     if [[ -f "$d/execution-log.jsonl" ]]; then
-      log_tail=$(tail -1 "$d/execution-log.jsonl" 2>/dev/null | tr '\n' ' ' | sed 's/"/\\"/g' | cut -c1-300)
+      # Cut to 300 bytes first; to_json encodes afterwards (a cut character becomes U+FFFD).
+      log_tail=$(tail -n 1 -- "$d/execution-log.jsonl" 2>/dev/null | tr -d '\000' | tr '\n' ' ' | cut -b1-300) || true
     fi
     manifest_status=""
     [[ -f "$d/manifest.json" ]] && manifest_status="present"
-    [[ $first -eq 0 ]] && printf ','
-    printf '{"name":"%s","exit_code":"%s","manifest":"%s","last_log_event":"%s"}' \
-      "$name" "$exit_code" "$manifest_status" "$log_tail"
-    first=0
-  done
-  printf ']'
+    printf '%s\0' "$name" "$exit_code" "$manifest_status" "$log_tail"
+  done | to_json name exit_code manifest last_log_event
 }
 
 # MDTM task state.
 task_state() {
   local todo_dir="$ABS_PROJECT/.dev/tasks/to-do"
   local done_dir="$ABS_PROJECT/.dev/tasks/done"
-  local todo_count=$(count_in "$todo_dir")
-  local done_count=$(count_in "$done_dir")
-  local recent_todo
-  # Relative path (the script has changed into the project): no sed program is built from the project path.
-  recent_todo=$(find .dev/tasks/to-do -maxdepth 2 -name "*.md" -mmin "-$(( SINCE_HOURS * 60 ))" 2>/dev/null | head -5)
-  local recent_todo_json="[]"
-  if [[ -n "$recent_todo" ]]; then
-    recent_todo_json=$(echo "$recent_todo" | awk 'BEGIN{printf "["} {printf "%s\"%s\"", sep, $0; sep=","} END{printf "]"}')
-  fi
+  local todo_count done_count recent_todo_json
+  todo_count=$(count_in "$todo_dir")
+  done_count=$(count_in "$done_dir")
+  # Relative path (the script has changed into the project): no program is built from the project path.
+  # A missing folder is normal, so find's status is not read here: only a failed to_json counts.
+  recent_todo_json=$(
+    find .dev/tasks/to-do -maxdepth 2 -name "*.md" -mmin "-$(( SINCE_HOURS * 60 ))" -print0 2>/dev/null \
+      | sed -z -n '1,5p' | to_json
+    exit "${PIPESTATUS[2]}"
+  ) || return 1
   printf '{"todo_count":%s,"done_count":%s,"recent_modified":%s}' \
     "$todo_count" "$done_count" "$recent_todo_json"
 }
 
-# Build JSON output.
-SESSIONS=$(recent_sessions | awk 'BEGIN{printf "["} {printf "%s\"%s\"", sep, $0; sep=","} END{printf "]"}')
-ROADMAP_STATES=$(recent_files ".roadmap-state.json" | awk 'BEGIN{printf "["} {printf "%s\"%s\"", sep, $0; sep=","} END{printf "]"}')
-MANIFESTS=$(recent_files "manifest.json" | awk 'BEGIN{printf "["} {printf "%s\"%s\"", sep, $0; sep=","} END{printf "]"}')
-EXEC_LOGS=$(recent_files "execution-log.jsonl" | awk 'BEGIN{printf "["} {printf "%s\"%s\"", sep, $0; sep=","} END{printf "]"}')
+# Build JSON output. Every piece that uses to_json is assigned here: a failed helper ends the scan.
+PROJECT_NAME_JSON=$(json_str "$PROJECT_NAME")
+ABS_PROJECT_JSON=$(json_str "$ABS_PROJECT")
+SESSION_DIR_JSON=$(json_str "$SESSION_DIR")
+SESSIONS=$(recent_sessions)
+GIT=$(git_state)
+SPRINTS=$(sprints_state)
+TASKS=$(task_state)
+ROADMAP_STATES=$(recent_files ".roadmap-state.json")
+MANIFESTS=$(recent_files "manifest.json")
+EXEC_LOGS=$(recent_files "execution-log.jsonl")
 # recent_files uses find -name so new state_dir paths (.dev/sprint-state/**/.sprint-exitcode) are picked up automatically post-FU-001
-EXIT_CODES=$(recent_files ".sprint-exitcode" | awk 'BEGIN{printf "["} {printf "%s\"%s\"", sep, $0; sep=","} END{printf "]"}')
+EXIT_CODES=$(recent_files ".sprint-exitcode")
 
 cat <<JSON
 {
-  "project": "$PROJECT_NAME",
-  "path": "$ABS_PROJECT",
+  "project": $PROJECT_NAME_JSON,
+  "path": $ABS_PROJECT_JSON,
   "since_hours": $SINCE_HOURS,
-  "session_log_dir": "$SESSION_DIR",
+  "session_log_dir": $SESSION_DIR_JSON,
   "session_log_dir_exists": $([[ -d "$SESSION_DIR" ]] && echo true || echo false),
   "recent_sessions": $SESSIONS,
   "has_dev": $([[ -d "$ABS_PROJECT/.dev" ]] && echo true || echo false),
   "has_docs": $([[ -d "$ABS_PROJECT/docs" ]] && echo true || echo false),
   "has_memory": $([[ -d "$ABS_PROJECT/.superclaude/memory" ]] && echo true || echo false),
   "memory_count": $(count_md_in "$ABS_PROJECT/.superclaude/memory"),
-  "git": $(git_state),
-  "sprints": $(sprints_state),
-  "tasks": $(task_state),
+  "git": $GIT,
+  "sprints": $SPRINTS,
+  "tasks": $TASKS,
   "recent_roadmap_states": $ROADMAP_STATES,
   "recent_manifests": $MANIFESTS,
   "recent_execution_logs": $EXEC_LOGS,

--- new untracked file .dev/tasks/to-do/TASK-WF-plan04CrashRecov-20261225-213615/artifacts/t3-test.log (full contents) ---
.............................FFFFFF..............                        [100%]
=================================== FAILURES ===================================
________________ test_unreadable_folder_does_not_stop_the_scan _________________
tests/unit/test_crash_recovery_bootstrap.py:388: in test_unreadable_folder_does_not_stop_the_scan
    assert result.returncode == 0, result.stderr
E   AssertionError: 
E   assert 1 == 0
E    +  where 1 = CompletedProcess(args=['bash', '/home/coder/workspaces/worktrees/IronClaude/issue-1779/src/superclaude/skills/sc-crash...n.sh', '/tmp/pytest-of-coder/pytest-1666/test_unreadable_folder_does_no0/project'], returncode=1, stdout='', stderr='').returncode
___________________ test_failing_find_does_not_stop_the_scan ___________________
tests/unit/test_crash_recovery_bootstrap.py:399: in test_failing_find_does_not_stop_the_scan
    assert result.returncode == 0, result.stderr
E   AssertionError: 
E   assert 1 == 0
E    +  where 1 = CompletedProcess(args=['bash', '/home/coder/workspaces/worktrees/IronClaude/issue-1779/src/superclaude/skills/sc-crash...n.sh', '/tmp/pytest-of-coder/pytest-1666/test_failing_find_does_not_sto0/project'], returncode=1, stdout='', stderr='').returncode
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
E    +  where 1 = CompletedProcess(args=['bash', '/home/coder/workspaces/worktrees/IronClaude/issue-1779/src/superclaude/skills/sc-crash...n.sh', '/tmp/pytest-of-coder/pytest-1666/test_closed_session_log_folder0/project'], returncode=1, stdout='', stderr='').returncode
___________________ test_closed_superclaude_folder_is_named ____________________
tests/unit/test_crash_recovery_bootstrap.py:456: in test_closed_superclaude_folder_is_named
    assert result.returncode == 0, result.stderr
E   AssertionError: 
E   assert 1 == 0
E    +  where 1 = CompletedProcess(args=['bash', '/home/coder/workspaces/worktrees/IronClaude/issue-1779/src/superclaude/skills/sc-crash...n.sh', '/tmp/pytest-of-coder/pytest-1666/test_closed_superclaude_folder0/project'], returncode=1, stdout='', stderr='').returncode
_________________ test_closed_claude_projects_folder_is_named __________________
tests/unit/test_crash_recovery_bootstrap.py:474: in test_closed_claude_projects_folder_is_named
    assert _named_on_stderr(result, ".claude/projects")
E   assert False
E    +  where False = _named_on_stderr(CompletedProcess(args=['bash', '/home/coder/workspaces/worktrees/IronClaude/issue-1779/src/superclaude/skills/sc-crash...    "dev_research":         "",\n    "docs":                 "",\n    "claudedocs":           ""\n  }\n}\n', stderr=''), '.claude/projects')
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
6 failed, 43 passed, 1 warning in 11.98s
=== named tests of Task 3 ===
============================= test session starts ==============================
platform linux -- Python 3.11.15, pytest-9.2.0, pluggy-1.7.0 -- /home/coder/workspaces/worktrees/IronClaude/issue-1779/.venv/bin/python
SuperClaude: 6.5.0
rootdir: /home/coder/workspaces/worktrees/IronClaude/issue-1779
configfile: pyproject.toml
plugins: superclaude-6.5.0, anyio-4.16.0
collecting ... collected 49 items / 38 deselected / 11 selected
tests/unit/test_crash_recovery_bootstrap.py::test_project_path_is_never_a_program PASSED [  9%]
tests/unit/test_crash_recovery_bootstrap.py::test_bootstrap_scan_empty_and_large_inventories[absent] PASSED [ 18%]
tests/unit/test_crash_recovery_bootstrap.py::test_bootstrap_scan_empty_and_large_inventories[empty] PASSED [ 27%]
tests/unit/test_crash_recovery_bootstrap.py::test_bootstrap_scan_empty_and_large_inventories[large_sessions] PASSED [ 36%]
tests/unit/test_crash_recovery_bootstrap.py::test_bootstrap_scan_empty_and_large_inventories[large_artifacts] PASSED [ 45%]
tests/unit/test_crash_recovery_bootstrap.py::test_output_is_json_for_hostile_text PASSED [ 54%]
tests/unit/test_crash_recovery_bootstrap.py::test_long_log_line_stays_json PASSED [ 63%]
tests/unit/test_crash_recovery_bootstrap.py::test_home_with_a_space_lists_whole_session_paths PASSED [ 72%]
tests/unit/test_crash_recovery_bootstrap.py::test_failed_helper_ends_the_scan PASSED [ 81%]
tests/unit/test_crash_recovery_bootstrap.py::test_empty_folders_give_empty_lists PASSED [ 90%]
tests/unit/test_crash_recovery_bootstrap.py::test_scan_loads_no_code_from_the_project PASSED [100%]
=============================== warnings summary ===============================
tests/ci_support/lanes.py:134
  /home/coder/workspaces/worktrees/IronClaude/issue-1779/tests/ci_support/lanes.py:134: UserWarning: /home/coder/workspaces/worktrees/IronClaude/issue-1779/tests/ci_support/lanes.yaml: exclusion path 'tests/sprint/test_property_based.py' does not exist under /home/coder/workspaces/worktrees/IronClaude/issue-1779
    return [e["path"] for e in load_lanes(path)["exclusions"] if e["kind"] == kind]
-- Docs: https://docs.pytest.org/en/stable/how-to/capture-warnings.html
================= 11 passed, 38 deselected, 1 warning in 3.75s =================

--- new untracked file .dev/tasks/to-do/TASK-WF-plan04CrashRecov-20261225-213615/artifacts/t3-keys-before.txt (full contents) ---
project: str
path: str
since_hours: int
session_log_dir: str
session_log_dir_exists: bool
recent_sessions: list of str (1)
has_dev: bool
has_docs: bool
has_memory: bool
memory_count: int
git: object {is_repo, dirty_files, untracked, unstaged, last_commit}
sprints: list of objects {name, exit_code, manifest, last_log_event}
tasks: object {todo_count, done_count, recent_modified}
recent_roadmap_states: list of empty (0)
recent_manifests: list of str (1)
recent_execution_logs: list of str (1)
recent_exit_codes: list of str (1)
most_recent_mtimes: object {dev_releases_current, dev_tasks_to_do, dev_research, docs, claudedocs}

--- new untracked file .dev/tasks/to-do/TASK-WF-plan04CrashRecov-20261225-213615/artifacts/t3-keys-after.txt (full contents) ---
project: str
path: str
since_hours: int
session_log_dir: str
session_log_dir_exists: bool
recent_sessions: list of str (1)
has_dev: bool
has_docs: bool
has_memory: bool
memory_count: int
git: object {is_repo, dirty_files, untracked, unstaged, last_commit}
sprints: list of objects {name, exit_code, manifest, last_log_event}
tasks: object {todo_count, done_count, recent_modified}
recent_roadmap_states: list of empty (0)
recent_manifests: list of str (1)
recent_execution_logs: list of str (1)
recent_exit_codes: list of str (1)
most_recent_mtimes: object {dev_releases_current, dev_tasks_to_do, dev_research, docs, claudedocs}

--- new untracked file .dev/tasks/to-do/TASK-WF-plan04CrashRecov-20261225-213615/artifacts/t3-keys.py (full contents) ---
"""Run the scan on one made-up project (scratch home) and print its JSON keys in order.

usage: keys.py <out-file>
"""

import json
import os
import pathlib
import subprocess
import sys
import tempfile

SCAN = "/home/coder/workspaces/worktrees/IronClaude/issue-1779/src/superclaude/skills/sc-crash-recovery/scripts/bootstrap_scan.sh"
with tempfile.TemporaryDirectory(prefix="keys1841.") as tmp:
    tmp = pathlib.Path(tmp)
    home = tmp / "home"
    project = tmp / "project"
    release = project / ".dev/releases/current/r1"
    release.mkdir(parents=True)
    (release / "manifest.json").write_text("{}\n")
    (release / "execution-log.jsonl").write_text('{"event":"done"}\n')
    (release / ".sprint-exitcode").write_text("0\n")
    task = project / ".dev/tasks/to-do/pkg/task.md"
    task.parent.mkdir(parents=True)
    task.write_text("task\n")
    (project / "docs").mkdir()
    (project / "docs/a.md").write_text("a\n")
    env = {
        "PATH": os.environ["PATH"],
        "HOME": str(home),
        "LC_ALL": "C",
        "GIT_CONFIG_NOSYSTEM": "1",
        "GIT_CONFIG_GLOBAL": os.devnull,
        "GIT_CEILING_DIRECTORIES": str(tmp),
    }
    subprocess.run(["git", "init", "-q", str(project)], env=env, check=True)
    subprocess.run(
        ["git", "-C", str(project), "-c", "user.name=Test", "-c", "user.email=test@example.invalid",
         "commit", "--allow-empty", "-qm", "fixture"],
        env=env, check=True,
    )
    name = "".join(c if c.isascii() and c.isalnum() else "-" for c in os.path.realpath(project))
    session_dir = home / ".claude/projects" / name
    session_dir.mkdir(parents=True)
    (session_dir / "s.jsonl").write_text("{}\n")
    result = subprocess.run(
        ["bash", SCAN, str(project)], env=env, cwd=tmp, capture_output=True, text=True, check=True
    )
    payload = json.loads(result.stdout, object_pairs_hook=lambda pairs: pairs)


def shape(pairs):
    out = []
    for key, value in pairs:
        if isinstance(value, list) and value and isinstance(value[0], tuple):
            out.append(f"{key}: object {{{', '.join(k for k, _ in value)}}}")
        elif isinstance(value, list) and value and isinstance(value[0], list):
            out.append(f"{key}: list of objects {{{', '.join(k for k, _ in value[0])}}}")
        elif isinstance(value, list):
            kinds = sorted({type(v).__name__ for v in value}) or ["empty"]
            out.append(f"{key}: list of {'/'.join(kinds)} ({len(value)})")
        else:
            out.append(f"{key}: {type(value).__name__}")
    return out


pathlib.Path(sys.argv[1]).write_text("\n".join(shape(payload)) + "\n")
print(pathlib.Path(sys.argv[1]).read_text())

--- context from the parent (not part of the diff) ---
Codegraph run state: index_state=fresh access=mcp checked_at=2026-12-25T21:43:30Z worktree_root=/home/coder/workspaces/worktrees/IronClaude/issue-1779 (shell files are not indexed: graph:unsupported-language; the floor Grep/Read was used).
Q2b dependents: the diff changes the functions of bootstrap_scan.sh (`mtime_of`, `count_in`, `count_md_in`, `recent_files`, `recent_sessions`, `git_state`, `sprints_state`, `task_state`) and adds `to_json` and `json_str`. Grep finds no other file that sources or calls them; the readers of the scan's output are SKILL.md and refs/investigators.md of the skill (text, changed in Task 6) and tests/unit/test_crash_recovery_bootstrap.py.
./artifacts/t3-test.log holds two runs: first the whole test file (the 6 tests that still fail there belong to Task 4: places that cannot be read), then, after the line "=== named tests of Task 3 ===", a verbose run of the tests this task's acceptance criteria name.
./artifacts/t3-keys-before.txt and ./artifacts/t3-keys-after.txt hold the keys of the scan's output, in order, for one made-up project (scratch home), before and after this task; `diff` of the two files prints nothing. The script that made them is /tmp/impl1779/keys.py (not part of the change).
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
