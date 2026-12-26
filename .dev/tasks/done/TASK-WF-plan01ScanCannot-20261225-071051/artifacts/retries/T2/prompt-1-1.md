76793a3f082f449da496994e2a97978c0ab5ab87
Review one task for spec compliance.

Task brief: 
## Task 2: Check the `--since` value against one pattern before any use

Depends on: Task 1

In `src/superclaude/skills/sc-crash-recovery/scripts/bootstrap_scan.sh`, replace the option block at lines 12-19:

- When the second argument is empty or absent, keep 72 hours.
- When the second argument is exactly `--since`, take the third argument, with an absent or empty one meaning `72h`, and match it with `[[ "$RAW" =~ ^0*([1-9][0-9]{0,4})([hd])$ ]]`. On a match set `SINCE_HOURS` from the first group (times 24 for `d`), so the arithmetic at lines 16, 60 and 126 only ever sees digits. On no match print one fixed line on stderr (for example `bootstrap_scan.sh: --since needs a whole number from 1 to 99999 followed by h or d, for example 72h`) and `exit 2`. The line never contains the rejected value.
- When the second argument is anything else (for example `--since=24h`), print the same line and `exit 2`.
- The check stays above the project-folder test at line 21 and above the `cd` at line 26.
- Update the usage comment at line 3 to name the accepted form.

Behaviour change to keep: a value without a unit, such as `24`, used to fall back to 72 hours silently and now stops with the message.

Acceptance criteria:
- `uv run pytest tests/unit/test_crash_recovery_bootstrap.py -q` passes `test_since_never_runs_a_command` (both forms), `test_since_accepts_leading_zeros`, `test_since_rejects_other_values`, `test_since_rejects_another_second_argument` and `test_since_default_and_window`; the three earlier tests still pass. The output is saved to `./artifacts/t2-test.log`.
- In the script, no text from the command line reaches `$(( ))` or `-mmin` without passing the pattern: `SINCE_HOURS` is assigned only from the constant 72 or from the pattern's first group.
- The stderr line for a refused value is the same for every refused value and for a wrong second argument.
- Start state: none, reads no runtime id at start: src/superclaude/skills/sc-crash-recovery/scripts/bootstrap_scan.sh:10

AC ids: the bullets under 'Acceptance criteria:' are T2.AC1, T2.AC2, ... in order.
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

Start sha: 76793a3f082f449da496994e2a97978c0ab5ab87
Diff against the start snapshot: 
diff --git a/src/superclaude/skills/sc-crash-recovery/scripts/bootstrap_scan.sh b/src/superclaude/skills/sc-crash-recovery/scripts/bootstrap_scan.sh
index 6e39f5f11..52a1e8903 100755
--- a/src/superclaude/skills/sc-crash-recovery/scripts/bootstrap_scan.sh
+++ b/src/superclaude/skills/sc-crash-recovery/scripts/bootstrap_scan.sh
@@ -1,6 +1,6 @@
 #!/usr/bin/env bash
 # bootstrap_scan.sh — fast read-only signal inventory for one project.
-# Usage: bootstrap_scan.sh <project-path> [--since 72h]
+# Usage: bootstrap_scan.sh <project-path> [--since <1-99999>h|<1-99999>d]   (default 72h)
 #
 # Outputs JSON to stdout. No network, no writes. Designed to run in <2s
 # so the orchestrator can decide which investigators to spawn.
@@ -9,13 +9,16 @@ set -euo pipefail
 
 PROJECT="${1:-$(pwd)}"
 SINCE_HOURS=72
-if [[ "${2:-}" == "--since" ]]; then
+if [[ -n "${2:-}" ]]; then
   RAW="${3:-72h}"
-  case "$RAW" in
-    *h) SINCE_HOURS="${RAW%h}" ;;
-    *d) SINCE_HOURS=$(( ${RAW%d} * 24 )) ;;
-    *)  SINCE_HOURS=72 ;;
-  esac
+  # Only digits from this pattern reach arithmetic: any other text could run a command there.
+  if [[ "$2" == "--since" && "$RAW" =~ ^0*([1-9][0-9]{0,4})([hd])$ ]]; then
+    SINCE_HOURS="${BASH_REMATCH[1]}"
+    [[ "${BASH_REMATCH[2]}" == d ]] && SINCE_HOURS=$(( SINCE_HOURS * 24 ))
+  else
+    echo "bootstrap_scan.sh: --since needs a whole number from 1 to 99999 followed by h or d, for example 72h" >&2
+    exit 2
+  fi
 fi
 
 if [[ ! -d "$PROJECT" ]]; then

--- new untracked file .dev/tasks/to-do/TASK-WF-plan01ScanCannot-20261225-071051/artifacts/t2-test.log (full contents) ---
$ uv run pytest tests/unit/test_crash_recovery_bootstrap.py -q   (after the Task 2 change)
..............F.......                                                   [100%]
=================================== FAILURES ===================================
_____________________ test_project_path_is_never_a_program _____________________
=============================== warnings summary ===============================
tests/ci_support/lanes.py:134
  /home/coder/workspaces/worktrees/IronClaude/issue-1779/tests/ci_support/lanes.py:134: UserWarning: /home/coder/workspaces/worktrees/IronClaude/issue-1779/tests/ci_support/lanes.yaml: exclusion path 'tests/sprint/test_property_based.py' does not exist under /home/coder/workspaces/worktrees/IronClaude/issue-1779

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
PASSED tests/unit/test_crash_recovery_bootstrap.py::test_since_default_and_window
PASSED tests/unit/test_crash_recovery_bootstrap.py::test_skill_pre_approves_only_these_tools
PASSED tests/unit/test_crash_recovery_bootstrap.py::test_bootstrap_scan_resolves_session_logs_from_home
PASSED tests/unit/test_crash_recovery_bootstrap.py::test_bootstrap_scan_empty_and_large_inventories[absent]
PASSED tests/unit/test_crash_recovery_bootstrap.py::test_bootstrap_scan_empty_and_large_inventories[empty]
PASSED tests/unit/test_crash_recovery_bootstrap.py::test_bootstrap_scan_empty_and_large_inventories[large_sessions]
PASSED tests/unit/test_crash_recovery_bootstrap.py::test_bootstrap_scan_empty_and_large_inventories[large_artifacts]
FAILED tests/unit/test_crash_recovery_bootstrap.py::test_project_path_is_never_a_program
1 failed, 21 passed, 1 warning in 1.78s
rc=1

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
