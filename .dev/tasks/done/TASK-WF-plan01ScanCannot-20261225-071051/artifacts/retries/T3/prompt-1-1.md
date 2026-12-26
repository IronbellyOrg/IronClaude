3d57f0ecc38b24c753387f55c7cbd2cf733caf61
Review one task for spec compliance.

Task brief: 
## Task 3: Search recent task files by relative path, without a `sed` built from the project path

Depends on: Task 2

In `task_state` of `src/superclaude/skills/sc-crash-recovery/scripts/bootstrap_scan.sh` (line 126), run the `find` on the relative path `.dev/tasks/to-do` (the script has changed into the project at line 26) and remove the `sed "s|$ABS_PROJECT/||"` step. Everything else on the line stays: `-maxdepth 2 -name "*.md"`, the `-mmin` window, `2>/dev/null` and `head -5`. The counts at lines 123-124 keep using `todo_dir` and `done_dir`. The listed paths keep their present form, `.dev/tasks/to-do/<package>/<file>.md`.

Acceptance criteria:
- `uv run pytest tests/unit/test_crash_recovery_bootstrap.py -q` passes every test in the file, `test_project_path_is_never_a_program` included. The output is saved to `./artifacts/t3-test.log`.
- `grep -n 'sed "s|\$ABS_PROJECT' src/superclaude/skills/sc-crash-recovery/scripts/bootstrap_scan.sh` finds nothing, and no other line of the script places `$ABS_PROJECT`, `$PROJECT` or `$RAW` inside a `sed`, `awk` or arithmetic expression.
- `make lint` passes, and `make sync-dev && make verify-sync` passes; nothing under `.claude/` is staged.
- `git diff --name-only` lists only `src/superclaude/skills/sc-crash-recovery/scripts/bootstrap_scan.sh` and `tests/unit/test_crash_recovery_bootstrap.py` outside `.dev/`.
- `./artifacts/t3-notes.md` states whether the script's line count changed, because `docs/developer-guide/session-memory.md` line 80 cites lines 153-154 of the script and lies outside the files this plan may change; when the count changed, the note names that document as a follow-up for the coordinator.

AC ids: the bullets under 'Acceptance criteria:' are T3.AC1, T3.AC2, ... in order.
Package root (so ./artifacts/ paths resolve): /home/coder/workspaces/worktrees/IronClaude/issue-1779/.dev/tasks/to-do/TASK-WF-plan01ScanCannot-20261225-071051

Global constraints: 
## Constraints

- Change only `src/superclaude/skills/sc-crash-recovery/scripts/bootstrap_scan.sh` and `tests/unit/test_crash_recovery_bootstrap.py`. The JSON output, the folder-name rule at line 31, the handling of unreadable folders, the git checks and the skill text are a later sub-issue and are not touched.
- Every test runs the script with a temporary home folder (`HOME` under pytest's `tmp_path`), made-up data only, and an explicit environment. No test and no hand check runs the script against the real home folder.
- Nothing is installed on this machine: no `superclaude install`, and nothing under `~/.claude/` is edited. `make sync-dev` (copy into the project's `.claude/` folder) is allowed; files under `.claude/` are never staged.
- The attack value in tests is `PWD[$(touch MARK)]h` and `PWD[$(touch MARK)]d`. The value `a[$(touch MARK)]h` is never used: it creates no file even on the unfixed script.
- The fixed error message never repeats the rejected value.
- While building, run only `tests/unit/test_crash_recovery_bootstrap.py`. The full test run happens once, before the commit, and is not part of this plan's tasks.
- The plan package under `.dev/tasks` is staged with the change.

Start sha: 3d57f0ecc38b24c753387f55c7cbd2cf733caf61
Diff against the start snapshot: 
diff --git a/src/superclaude/skills/sc-crash-recovery/scripts/bootstrap_scan.sh b/src/superclaude/skills/sc-crash-recovery/scripts/bootstrap_scan.sh
index 52a1e8903..1e14b9459 100755
--- a/src/superclaude/skills/sc-crash-recovery/scripts/bootstrap_scan.sh
+++ b/src/superclaude/skills/sc-crash-recovery/scripts/bootstrap_scan.sh
@@ -126,7 +126,8 @@ task_state() {
   local todo_count=$(count_in "$todo_dir")
   local done_count=$(count_in "$done_dir")
   local recent_todo
-  recent_todo=$(find "$todo_dir" -maxdepth 2 -name "*.md" -mmin "-$(( SINCE_HOURS * 60 ))" 2>/dev/null | head -5 | sed "s|$ABS_PROJECT/||")
+  # Relative path (the script has changed into the project): no sed program is built from the project path.
+  recent_todo=$(find .dev/tasks/to-do -maxdepth 2 -name "*.md" -mmin "-$(( SINCE_HOURS * 60 ))" 2>/dev/null | head -5)
   local recent_todo_json="[]"
   if [[ -n "$recent_todo" ]]; then
     recent_todo_json=$(echo "$recent_todo" | awk 'BEGIN{printf "["} {printf "%s\"%s\"", sep, $0; sep=","} END{printf "]"}')

--- new untracked file .dev/tasks/to-do/TASK-WF-plan01ScanCannot-20261225-071051/artifacts/t3-test.log (full contents) ---
$ uv run pytest tests/unit/test_crash_recovery_bootstrap.py -q   (after the Task 3 change)
......................                                                   [100%]
=============================== warnings summary ===============================
tests/ci_support/lanes.py:134
  /home/coder/workspaces/worktrees/IronClaude/issue-1779/tests/ci_support/lanes.py:134: UserWarning: /home/coder/workspaces/worktrees/IronClaude/issue-1779/tests/ci_support/lanes.yaml: exclusion path 'tests/sprint/test_property_based.py' does not exist under /home/coder/workspaces/worktrees/IronClaude/issue-1779
    return [e["path"] for e in load_lanes(path)["exclusions"] if e["kind"] == kind]

-- Docs: https://docs.pytest.org/en/stable/how-to/capture-warnings.html
==================================== PASSES ====================================
=========================== short test summary info ============================
PASSED tests/unit/test_crash_recovery_bootstrap.py::test_since_never_runs_a_command[PWD[$(touch MARK)]h]
PASSED tests/unit/test_crash_recovery_bootstrap.py::test_since_never_runs_a_command[PWD[$(touch MARK)]d]
PASSED tests/unit/test_crash_recovery_bootstrap.py::test_since_accepts_leading_zeros
PASSED tests/unit/test_crash_recovery_bootstrap.py::test_since_rejects_other_values[0h]
PASSED tests/unit/test_crash_recovery_bootstrap.py::test_since_rejects_other_values[00d]
PASSED tests/unit/test_crash_recovery_bootstrap.py::test_since_rejects_other_values[-5h]
PASSED tests/unit/test_crash_recovery_bootstrap.py::test_since_rejects_other_values[24]
PASSED tests/unit/test_crash_recovery_bootstrap.py::test_since_rejects_other_values[1.5h]
PASSED tests/unit/test_crash_recovery_bootstrap.py::test_since_rejects_other_values[h]
PASSED tests/unit/test_crash_recovery_bootstrap.py::test_since_rejects_other_values[5H]
PASSED tests/unit/test_crash_recovery_bootstrap.py::test_since_rejects_other_values[100000h]
PASSED tests/unit/test_crash_recovery_bootstrap.py::test_since_rejects_other_values[100000d]
PASSED tests/unit/test_crash_recovery_bootstrap.py::test_since_rejects_other_values[1h\n]
PASSED tests/unit/test_crash_recovery_bootstrap.py::test_since_rejects_another_second_argument
PASSED tests/unit/test_crash_recovery_bootstrap.py::test_project_path_is_never_a_program
PASSED tests/unit/test_crash_recovery_bootstrap.py::test_since_default_and_window
PASSED tests/unit/test_crash_recovery_bootstrap.py::test_skill_pre_approves_only_these_tools
PASSED tests/unit/test_crash_recovery_bootstrap.py::test_bootstrap_scan_resolves_session_logs_from_home
PASSED tests/unit/test_crash_recovery_bootstrap.py::test_bootstrap_scan_empty_and_large_inventories[absent]
PASSED tests/unit/test_crash_recovery_bootstrap.py::test_bootstrap_scan_empty_and_large_inventories[empty]
PASSED tests/unit/test_crash_recovery_bootstrap.py::test_bootstrap_scan_empty_and_large_inventories[large_sessions]
PASSED tests/unit/test_crash_recovery_bootstrap.py::test_bootstrap_scan_empty_and_large_inventories[large_artifacts]
22 passed, 1 warning in 1.45s
rc=0

$ grep -n for the sed built from ABS_PROJECT, then every sed, awk and arithmetic line of the script
grep rc=1 (1 means nothing found)
17:    [[ "${BASH_REMATCH[2]}" == d ]] && SINCE_HOURS=$(( SINCE_HOURS * 24 ))
34:ENCODED_CWD="-$(echo "$ABS_PROJECT" | sed 's|^/||; s|/|-|g')"
42:    | sort -n -r | sed -n '1p' \
43:    | awk '{print $1}' \
63:  find . -type f -name "$pattern" -mmin "-$(( SINCE_HOURS * 60 ))" 2>/dev/null \
64:    | sed -n '1,20p' | sed 's|^\./||'
71:    | sort -n -r | sed -n '1,3p' | awk '{print $2}'
110:      log_tail=$(tail -1 "$d/execution-log.jsonl" 2>/dev/null | tr '\n' ' ' | sed 's/"/\\"/g' | cut -c1-300)
129:  # Relative path (the script has changed into the project): no sed program is built from the project path.
130:  recent_todo=$(find .dev/tasks/to-do -maxdepth 2 -name "*.md" -mmin "-$(( SINCE_HOURS * 60 ))" 2>/dev/null | head -5)
133:    recent_todo_json=$(echo "$recent_todo" | awk 'BEGIN{printf "["} {printf "%s\"%s\"", sep, $0; sep=","} END{printf "]"}')
140:SESSIONS=$(recent_sessions | awk 'BEGIN{printf "["} {printf "%s\"%s\"", sep, $0; sep=","} END{printf "]"}')
141:ROADMAP_STATES=$(recent_files ".roadmap-state.json" | awk 'BEGIN{printf "["} {printf "%s\"%s\"", sep, $0; sep=","} END{printf "]"}')
142:MANIFESTS=$(recent_files "manifest.json" | awk 'BEGIN{printf "["} {printf "%s\"%s\"", sep, $0; sep=","} END{printf "]"}')
143:EXEC_LOGS=$(recent_files "execution-log.jsonl" | awk 'BEGIN{printf "["} {printf "%s\"%s\"", sep, $0; sep=","} END{printf "]"}')
145:EXIT_CODES=$(recent_files ".sprint-exitcode" | awk 'BEGIN{printf "["} {printf "%s\"%s\"", sep, $0; sep=","} END{printf "]"}')

$ make lint
  Warnings: 5
  ✅ PASS — architecture policy compliant (5 warning(s))
Running linter...
scripts/ruff.sh check .
All checks passed!
rc=0
$ wc -l script
174 src/superclaude/skills/sc-crash-recovery/scripts/bootstrap_scan.sh

$ make sync-dev && make verify-sync   (last lines of verify-sync)

✅ All components in sync.
verify-sync rc=0
$ git diff --name-only
src/superclaude/skills/sc-crash-recovery/scripts/bootstrap_scan.sh
tests/unit/test_crash_recovery_bootstrap.py
$ git diff --cached --name-only   (staged paths: only the plan packages, nothing from the development copy folder)
.dev/tasks/archive/TASK-WF-plan01ScanCannot-20261225-070051/TASK-WF-plan01ScanCannot-20261225-070051.md
.dev/tasks/archive/TASK-WF-plan01ScanCannot-20261225-070051/artifacts/archive-undo.txt
.dev/tasks/archive/TASK-WF-plan01ScanCannot-20261225-070051/artifacts/codegraph-grounding.md
.dev/tasks/archive/TASK-WF-plan01ScanCannot-20261225-070051/return-contract.yaml
.dev/tasks/archive/TASK-WF-plan01ScanCannot-20261225-070051/source.md
.dev/tasks/to-do/TASK-WF-plan01ScanCannot-20261225-071051/TASK-WF-plan01ScanCannot-20261225-071051.md
.dev/tasks/to-do/TASK-WF-plan01ScanCannot-20261225-071051/artifacts/old-plan.md
.dev/tasks/to-do/TASK-WF-plan01ScanCannot-20261225-071051/artifacts/plan.diff
.dev/tasks/to-do/TASK-WF-plan01ScanCannot-20261225-071051/artifacts/prior-findings.md
.dev/tasks/to-do/TASK-WF-plan01ScanCannot-20261225-071051/artifacts/revision-log.md
.dev/tasks/to-do/TASK-WF-plan01ScanCannot-20261225-071051/return-contract.yaml
.dev/tasks/to-do/TASK-WF-plan01ScanCannot-20261225-071051/source.md

--- new untracked file .dev/tasks/to-do/TASK-WF-plan01ScanCannot-20261225-071051/artifacts/t3-notes.md (full contents) ---
# Task 3 notes

The line count of `src/superclaude/skills/sc-crash-recovery/scripts/bootstrap_scan.sh` changed: 170 lines before this plan, 174 after (Task 2 added 3 lines, Task 3 added 1 comment line).

Follow-up for the coordinator: `docs/developer-guide/session-memory.md` line 80 cites `sc-crash-recovery/scripts/bootstrap_scan.sh:153-154` (the `has_memory` and `memory_count` lines). Those two lines are now at 157-158. That document is outside the files this plan may change, so it was not edited.

Codegraph context
index_state: fresh
checked_at: 2026-12-25T07:16:55Z
worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-1779
projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-1779
call codegraph only when index_state: fresh, never to widen scope
Q2b ran on the Grep/Read floor (shell scripts are not indexed, graph:empty). Dependents of bootstrap_scan.sh not in the diff:
- src/superclaude/skills/sc-crash-recovery/SKILL.md:60 (tells the agent to run `scripts/bootstrap_scan.sh <project>`), :26 (documents `--since <duration>`), :140 (what to do when the script exits non-zero)
- docs/developer-guide/session-memory.md:80 (cites bootstrap_scan.sh:153-154)
- tests/unit/test_cli_install.py:212 (lists the script as an installed file)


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
