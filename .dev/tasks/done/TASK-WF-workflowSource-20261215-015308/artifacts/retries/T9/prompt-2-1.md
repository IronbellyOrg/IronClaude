13a3f11c4042721bc8f61bfb5aa885be73ca1070
Review one task for spec compliance.

Task brief: ## Task 9: Run the gate, record the counts and write the pull request body

Covers: REQ-1379005, REQ-1379006

Depends on: Task 3, Task 4, Task 5, Task 6, Task 7, Task 8

Run `uv run pytest tests/skills tests/commands tests/release_prep tests/identity -q`, `make lint` and `make verify-sync`, and save their output to `./artifacts/final-gate.log`. Run `git diff --stat origin/integration` and save it to `./artifacts/diff-stat.txt`; it must list only the five test files and `docs/designs/sc-release-testing.md` besides the files under `.dev/tasks/`. Write `.dev/issues/1379/progress.md` milestones with the final counts (17 REMOVE entries done, 4 KEEP entries left as they are). Write `./artifacts/pr-body.md` for `/sc:pr-submit --monitor 3 --base integration`: what changed in plain English, the inventory (the file `cap-inventory.md` in this package's `artifacts` folder, named by its file name because the executor moves the package at the end), the counts, the before and after test evidence, the one doubt on the 49-row bound, the note that open pull request 1378 may change the two-fix-cycle rule, and the list of what was not edited here. The body states that no `CLAUDE.md` patch was needed.

Acceptance criteria:
- T9.AC1: `./artifacts/final-gate.log` shows the pytest run with no failure, a clean `make lint` and a passing `make verify-sync`.
- T9.AC2: `./artifacts/diff-stat.txt` lists only `tests/skills/test_release_prep_protocol.py`, `tests/skills/test_release_testing_protocol.py`, `tests/skills/test_release_testing_templates.py`, `tests/commands/test_release_prep_command.py`, `tests/commands/test_release_testing_command.py` and `docs/designs/sc-release-testing.md` outside `.dev/`.
- T9.AC3: `.dev/issues/1379/progress.md` states the removed and kept counts, and `./artifacts/pr-body.md` exists with the sections above and targets `integration`.
Global constraints: - Remove only the entries the inventory in ./source.md marks REMOVE (nine in tests, eight in the design text). Do not touch any entry marked KEEP: the 49-row filing bound, the 64 KB and list-size read bounds, the 200-character and output-line bounds, and the two-fix-cycle rule with its `pass_cap` refusal.
- Do not edit any skill, command, script or template under `src/superclaude/`, `tests/skills/test_coordinator_protocol.py`, `tests/skills/test_release_testing_record.py`, `tests/skills/test_release_testing_file_tests.py`, `tests/skills/test_release_testing_coverage.py`, `docs/developer-guide/`, any `CLAUDE.md`, or anything under `.claude/`. The `.claude/` copies are generated and never staged.
- Keep every behavior test. A test that checks only a size or a file count is deleted whole; a test that also checks behavior loses only its size assertion and the values that become unused.
- Task-owned evidence goes under `./artifacts/` in this package. The decided inventory is `.dev/issues/1379/cap-inventory.md`, which is never staged, so Task 1 puts a copy in this package.
- Run every Python command through `uv run`, and never use `rm` in a command.
Start sha: 13a3f11c4042721bc8f61bfb5aa885be73ca1070
Diff against the start snapshot: diff --git a/.dev/issues/1379/progress.md b/.dev/issues/1379/progress.md
index 2a9d21698..3dfac5701 100644
--- a/.dev/issues/1379/progress.md
+++ b/.dev/issues/1379/progress.md
@@ -9,9 +9,18 @@ Worktree: /home/coder/workspaces/worktrees/IronClaude/cap-removal, branch `clayp
 - 14 Dec 2026, 7:41 PM: issue 1379 claimed with `--pipeline none` (assigned, accuracy check current, summary, estimate 6.74 hours, comments posted).
 - 14 Dec 2026, 7:46 PM: `.dev/issues/1379/cap-inventory.md` written before any edit: 17 entries to REMOVE, 4 to KEEP.
 - 14 Dec 2026, 7:57 PM: `/sc:workflow` plan written, reviewed once (1 blocking finding: Task 5's check could not pass), repaired surgically and re-reviewed (PASS). Plan: `.dev/tasks/to-do/TASK-WF-workflowSource-20261215-015308/`; the first plan is in `.dev/tasks/archive/TASK-WF-workflowSource-20261215-014522/`. The review ran at Tier 1 with one independent reviewer (no Tier 2 ensemble).
+- 14 Dec 2026, 8:10 PM: `/sc:implement` ran all 9 tasks with a fresh reviewer for each; tasks 2 and 8 each had one blocking finding (an extra test; a dropped parenthetical), fixed and re-reviewed. Edits are in 5 test files and 1 design file only.
+- 14 Dec 2026, 8:25 PM: gate: `make lint`, `ruff format --check` and `make verify-sync` pass (after `make sync-dev`, because this fresh worktree had no `.claude/` copies); pytest on tests/skills, tests/commands, tests/release_prep and tests/identity: the first run had 8389 passed and 1 failed (`test_ws_tracked_settings_file_is_not_modified`, which also fails on an untouched clone of `origin/integration`: this workspace's `~/.config/git/ignore` lists `**/.claude/settings.local.json`, so `git add` of that file is refused). The full run with an empty `XDG_CONFIG_HOME` passed: 8390 passed, 18 skipped, 2 xfailed (task 9 had a blocking finding for the failed run; fixed and re-reviewed).
+- 14 Dec 2026, 8:40 PM: pull requests 1375 and 1378 merged into `integration` during the work. The files this change edits are untouched by them (no conflict). 1378 raised the repo review-loop cap to 3 fix cycles, so the release-testing "2 fix cycles" text still lags it (kept entry 4; follow-up in its own pull request).
+
+## Final counts
+
+Limits removed: 17 entries (9 in tests, 8 in the design text). Limits kept: 4 entries (the 49-row bound, the read bounds, the output length bounds, the two-fix-cycle rule). No skill, command or script text changed.
 
 ## Answered by the builder
 
+- Evidence line numbers: the ledger cites `./artifacts/regression-before.log:50` (task 2) and `./artifacts/regression-after.log:37` (task 7), but those logs are only 22 and 11 lines long; the real lines are 15 and 11. The ledger is append-only, so the wrong numbers stay; the content they point at is correct.
+
 - Route floor: the claim classed the issue as a complex feature, so the route floor wants `/sc:brainstorm` then `/sc:design` before `/sc:workflow`. Brief 08, step 3, says to go to `/sc:workflow` directly. Answer: follow the brief; `next-steps.md` lists the default steps and marks steps 1 to 3 as skipped by the brief, because the inventory is the requirements and the work only removes assertions and sentences. `/sc:recommend` was not run, for the same reason (recorded in `recommend.md`).
 - Row cap of 49 in `file-tests.sh` (K1): kept. It bounds how many GitHub issues one run writes, so removing it changes what the script does. Flagged in the inventory for the owner because 49 equals today's catalogue size.
 - Fix-cycle cap of 2 (K4): kept, because it follows the repo-wide review-loop rule, not a skill size. Open pull request 1378 (issue 733) proposes 3 cycles; if it merges, release-testing follows in its own pull request.
diff --git a/.dev/tasks/to-do/TASK-WF-workflowSource-20261215-015308/artifacts/diff-stat.txt b/.dev/tasks/to-do/TASK-WF-workflowSource-20261215-015308/artifacts/diff-stat.txt
new file mode 100644
index 000000000..a8902a2b3
--- /dev/null
+++ b/.dev/tasks/to-do/TASK-WF-workflowSource-20261215-015308/artifacts/diff-stat.txt
@@ -0,0 +1,7 @@
+ docs/designs/sc-release-testing.md             | 39 +++++++------
+ tests/commands/test_release_prep_command.py    |  4 --
+ tests/commands/test_release_testing_command.py |  5 --
+ tests/skills/test_release_prep_protocol.py     |  8 ---
+ tests/skills/test_release_testing_protocol.py  | 76 +++++++++++++++++++++++---
+ tests/skills/test_release_testing_templates.py |  9 +--
+ 6 files changed, 91 insertions(+), 50 deletions(-)
diff --git a/.dev/tasks/to-do/TASK-WF-workflowSource-20261215-015308/artifacts/final-gate.log b/.dev/tasks/to-do/TASK-WF-workflowSource-20261215-015308/artifacts/final-gate.log
new file mode 100644
index 000000000..b7054e10f
--- /dev/null
+++ b/.dev/tasks/to-do/TASK-WF-workflowSource-20261215-015308/artifacts/final-gate.log
@@ -0,0 +1,42 @@
+$ XDG_CONFIG_HOME=<empty dir> uv run pytest tests/skills tests/commands tests/release_prep tests/identity -q -p no:cacheprovider
+........................................................................ [ 97%]
+..............                                                           [ 97%]
+tests/commands/test_workflow_command.py .......................          [ 97%]
+tests/commands/test_worktrees_command.py ....................            [ 98%]
+tests/release_prep/test_check.py ...........................             [ 98%]
+tests/release_prep/test_propose.py ....................................  [ 98%]
+tests/release_prep/test_script_rules.py ......................           [ 99%]
+tests/identity/test_github_files_and_floors.py ..................        [ 99%]
+tests/identity/test_roles_file.py ...............................        [ 99%]
+tests/identity/test_staging_parity.py .......................            [100%]
+
+=========== 8390 passed, 18 skipped, 2 xfailed in 750.76s (0:12:30) ============
+rc=0
+
+note: a first run of the same command, without the git setting below, ended with 1 failed, 8389 passed (kept as retries/T9/final-gate-attempt-1.log). The one failure, tests/skills/test_issue_orca_worktree.py::test_ws_tracked_settings_file_is_not_modified, also fails on an untouched clone of origin/integration at 65a0fe5f1. Its cause is the user-level git ignore file ~/.config/git/ignore of this workspace, which has the line `**/.claude/settings.local.json`, so the test's `git add .claude/settings.local.json` is refused. The run above sets XDG_CONFIG_HOME to an empty directory, so that line is not read, and every test passes.
+
+$ make lint
+
+=== Summary ===
+  Errors:   0
+  Warnings: 5
+  ✅ PASS — architecture policy compliant (5 warning(s))
+Running linter...
+uv run ruff check .
+All checks passed!
+rc=0
+$ uv run ruff format --check <the five test files>
+5 files already formatted
+rc=0
+$ make sync-dev (this fresh worktree had no .claude/ copies; they are gitignored)
+   Hooks:     20 files
+   Templates: 52 files
+   Output styles: 2 files
+$ make verify-sync
+  ✅ _FRESHNESS_SCRIPTS matches src/superclaude/hooks/scripts/*.sh and *.js
+
+=== Hooks Cross-Consistency ===
+  ✅ hooks.json matcher and auggie-flag-clear.sh case body agree on auggie prefixes
+
+✅ All components in sync.
+rc=0
diff --git a/.dev/tasks/to-do/TASK-WF-workflowSource-20261215-015308/artifacts/pr-body.md b/.dev/tasks/to-do/TASK-WF-workflowSource-20261215-015308/artifacts/pr-body.md
new file mode 100644
index 000000000..f6182eb85
--- /dev/null
+++ b/.dev/tasks/to-do/TASK-WF-workflowSource-20261215-015308/artifacts/pr-body.md
@@ -0,0 +1,54 @@
+## What this changes
+
+Removes the made-up size and file-count limits from the release-testing and release-prep tests and from the release-testing design. The limits (a skill at most 80 or 110 lines, a command at most 70 or 95, reference pages 45 and 90, template budgets 20 and 36, a prep skill folder of exactly one file) were the sizes of two model skills (`sc-closeout-protocol`, 127 lines, and `commands/closeout.md`) turned into ceilings. The only real guidance in the repository is the developer guide's "Typical Size" column (`docs/developer-guide/SuperClaude-Developer-Guide-Commands-Skills-Agents.md` lines 53 and 54), which is guidance and not a test. It is not touched.
+
+Owner order (14 Dec 2026, about 7:25 PM Central): remove all of those caps.
+
+Refs #1379.
+
+## What was removed (17 entries) and what was kept (4 entries)
+
+The full list, written before any edit, is the file `cap-inventory.md` in this package's `artifacts` folder (the plan package `TASK-WF-workflowSource-20261215-015308`). Each entry has path and line, the limit, its real source and the decision.
+
+Removed (9 in tests, 8 in the design):
+- `tests/skills/test_release_prep_protocol.py`: the 80-line test and the "folder holds exactly one file" test.
+- `tests/commands/test_release_prep_command.py`: the 70-line test.
+- `tests/skills/test_release_testing_protocol.py`: `SKILL_CAP`, `PROMOTE_CAP`, `RUN_CAP` and `test_line_caps_are_asserted`.
+- `tests/commands/test_release_testing_command.py`: `COMMAND_CAP` and the 95-line test.
+- `tests/skills/test_release_testing_templates.py`: the two line budgets and the one assertion that used them. The heading, marker, runner and safety checks all stay.
+- `docs/designs/sc-release-testing.md`: the model skills' sizes, the "Files" row, the "about 650 lines against 1,575" clause, the closeout file-count remark, the "Budget (lines)" column, the sentence about the brief capping the skill at 127 lines, "so the skill stays at 11 files", and "under 110 lines".
+
+Kept, with the reason in the inventory (these change what a script does, or follow a repo-wide rule, so they are not skill-size caps):
+- The 49-row bound on how many GitHub issues one run files (`file-tests.sh` `ROW_CAP`, refusal `too_many_rows`) and its tests.
+- The read bounds of the scripts (64 KB assignee table, the 500 and 1000 list sizes).
+- The 200-character and output-line length bounds on text a script prints or posts.
+- The two-fix-cycle rule and its `pass_cap` refusal.
+
+One doubt for the owner: 49 equals today's catalogue size, so adding a row to the catalogue also needs that constant raised. That is a design question, not a skill-size cap, so it is left as it is.
+
+Design lines that talk about "about N lines" of code for other pieces of work (lines 408, 433, 466, 492, 497 before the edit) are effort estimates and not limits: kept.
+
+## New regression test
+
+`test_release_and_prep_tests_assert_no_size_ceiling` in `tests/skills/test_release_testing_protocol.py` reads the five test files above with Python's `ast` module and fails on a line-count ceiling, a `*_CAP` number or a "folder holds exactly these files" check. It does not flag behavior checks (it passes on every other number check in those files).
+- Before the removals: failed and named 12 sites (`artifacts/regression-before.log`).
+- After the removals: passes (`artifacts/regression-after.log`).
+
+## Evidence
+
+- `uv run pytest tests/skills tests/commands tests/release_prep tests/identity -q`, `make lint`, `uv run ruff format --check` on the five test files and `make verify-sync`: see `artifacts/final-gate.log`.
+- The change touches only the five test files and the design file (`artifacts/diff-stat.txt`). No skill, command, script or template under `src/superclaude/` changed, so `make sync-dev` had nothing to copy.
+
+## Not edited here
+
+- Pull requests 1375 and 1377 (issue 1269's page and command): their own worker.
+- `tests/skills/test_coordinator_protocol.py` caps: the coordinator's own.
+- The iteration-planning design on `clayphi/iteration-plan-build-*` (127-line router, 60-line refs, 100-line command, "about 68 files") and the `page_cap` limits of `clayphi/iteration-clickup-build-c0`: listed in the inventory for the iteration review unit.
+- Pull request 1378 (issue 733) merged into `integration` while this work was running: the repo review-loop cap is now 3 fix cycles, and the release-testing text, script (`pass_cap`), tests and design still say 2. That is a behavior change of the skill, not a size cap, so it is left for its own pull request (kept entry 4 of the inventory).
+- Old plan and brainstorm records that quote the old numbers stay as they are (they are history).
+
+No `CLAUDE.md` patch was needed. Issue 769 is closed, so there would have been no owner issue to wait for.
+
+## Process note
+
+The plan was reviewed once before the work (one blocking finding, repaired and re-reviewed; the plan's first version is in `.dev/tasks/archive/`). The review ran at Tier 1 with one independent reviewer, not the full Tier 2 ensemble. Each of the 9 tasks was reviewed by a fresh reviewer; two tasks had one blocking finding each (an extra test in task 2, a dropped parenthetical in task 8) that was fixed and re-reviewed.

Delta diff from the previous reviewed tree (empty on the first review): diff --git a/.dev/issues/1379/progress.md b/.dev/issues/1379/progress.md
index dbd08861b..3dfac5701 100644
--- a/.dev/issues/1379/progress.md
+++ b/.dev/issues/1379/progress.md
@@ -10,7 +10,8 @@ Worktree: /home/coder/workspaces/worktrees/IronClaude/cap-removal, branch `clayp
 - 14 Dec 2026, 7:46 PM: `.dev/issues/1379/cap-inventory.md` written before any edit: 17 entries to REMOVE, 4 to KEEP.
 - 14 Dec 2026, 7:57 PM: `/sc:workflow` plan written, reviewed once (1 blocking finding: Task 5's check could not pass), repaired surgically and re-reviewed (PASS). Plan: `.dev/tasks/to-do/TASK-WF-workflowSource-20261215-015308/`; the first plan is in `.dev/tasks/archive/TASK-WF-workflowSource-20261215-014522/`. The review ran at Tier 1 with one independent reviewer (no Tier 2 ensemble).
 - 14 Dec 2026, 8:10 PM: `/sc:implement` ran all 9 tasks with a fresh reviewer for each; tasks 2 and 8 each had one blocking finding (an extra test; a dropped parenthetical), fixed and re-reviewed. Edits are in 5 test files and 1 design file only.
-- 14 Dec 2026, 8:25 PM: gate: `make lint`, `ruff format --check` and `make verify-sync` pass (after `make sync-dev`, because this fresh worktree had no `.claude/` copies); pytest on tests/skills, tests/commands, tests/release_prep and tests/identity: 8389 passed, 1 failed. The one failure, `test_ws_tracked_settings_file_is_not_modified`, also fails on an untouched clone of `origin/integration` (an environment failure, `git add` of an ignored file).
+- 14 Dec 2026, 8:25 PM: gate: `make lint`, `ruff format --check` and `make verify-sync` pass (after `make sync-dev`, because this fresh worktree had no `.claude/` copies); pytest on tests/skills, tests/commands, tests/release_prep and tests/identity: the first run had 8389 passed and 1 failed (`test_ws_tracked_settings_file_is_not_modified`, which also fails on an untouched clone of `origin/integration`: this workspace's `~/.config/git/ignore` lists `**/.claude/settings.local.json`, so `git add` of that file is refused). The full run with an empty `XDG_CONFIG_HOME` passed: 8390 passed, 18 skipped, 2 xfailed (task 9 had a blocking finding for the failed run; fixed and re-reviewed).
+- 14 Dec 2026, 8:40 PM: pull requests 1375 and 1378 merged into `integration` during the work. The files this change edits are untouched by them (no conflict). 1378 raised the repo review-loop cap to 3 fix cycles, so the release-testing "2 fix cycles" text still lags it (kept entry 4; follow-up in its own pull request).
 
 ## Final counts
 
diff --git a/.dev/tasks/to-do/TASK-WF-workflowSource-20261215-015308/artifacts/final-gate.log b/.dev/tasks/to-do/TASK-WF-workflowSource-20261215-015308/artifacts/final-gate.log
index 7390f8cd8..b7054e10f 100644
--- a/.dev/tasks/to-do/TASK-WF-workflowSource-20261215-015308/artifacts/final-gate.log
+++ b/.dev/tasks/to-do/TASK-WF-workflowSource-20261215-015308/artifacts/final-gate.log
@@ -1,22 +1,19 @@
-$ uv run pytest tests/skills tests/commands tests/release_prep tests/identity -q -p no:cacheprovider
+$ XDG_CONFIG_HOME=<empty dir> uv run pytest tests/skills tests/commands tests/release_prep tests/identity -q -p no:cacheprovider
+........................................................................ [ 97%]
+..............                                                           [ 97%]
+tests/commands/test_workflow_command.py .......................          [ 97%]
+tests/commands/test_worktrees_command.py ....................            [ 98%]
+tests/release_prep/test_check.py ...........................             [ 98%]
+tests/release_prep/test_propose.py ....................................  [ 98%]
+tests/release_prep/test_script_rules.py ......................           [ 99%]
+tests/identity/test_github_files_and_floors.py ..................        [ 99%]
 tests/identity/test_roles_file.py ...............................        [ 99%]
 tests/identity/test_staging_parity.py .......................            [100%]
 
-=================================== FAILURES ===================================
-________________ test_ws_tracked_settings_file_is_not_modified _________________
-tests/skills/test_issue_orca_worktree.py:3275: in test_ws_tracked_settings_file_is_not_modified
-    git(wt, "add", WS_FILE)
-tests/skills/test_issue_orca_worktree.py:204: in git
-    proc = subprocess.run(
-/home/coder/.local/share/uv/python/cpython-3.10-linux-x86_64-gnu/lib/python3.10/subprocess.py:526: in run
-    raise CalledProcessError(retcode, process.args,
-E   subprocess.CalledProcessError: Command '['git', '-C', '/tmp/pytest-of-coder/pytest-801/test_ws_tracked_settings_file_0/wts/issue-302', 'add', '.claude/settings.local.json']' returned non-zero exit status 1.
-=========================== short test summary info ============================
-FAILED tests/skills/test_issue_orca_worktree.py::test_ws_tracked_settings_file_is_not_modified
-====== 1 failed, 8389 passed, 18 skipped, 2 xfailed in 754.30s (0:12:34) =======
-rc=1
+=========== 8390 passed, 18 skipped, 2 xfailed in 750.76s (0:12:30) ============
+rc=0
 
-baseline check: the one failing test, tests/skills/test_issue_orca_worktree.py::test_ws_tracked_settings_file_is_not_modified, also fails on an untouched clone of origin/integration at 65a0fe5f1 (1 failed, 260 deselected). It runs `git add .claude/settings.local.json` in a scratch repo and git refuses, so it is an environment failure that this change does not touch. Every other test passed (8389 passed, 18 skipped, 2 xfailed).
+note: a first run of the same command, without the git setting below, ended with 1 failed, 8389 passed (kept as retries/T9/final-gate-attempt-1.log). The one failure, tests/skills/test_issue_orca_worktree.py::test_ws_tracked_settings_file_is_not_modified, also fails on an untouched clone of origin/integration at 65a0fe5f1. Its cause is the user-level git ignore file ~/.config/git/ignore of this workspace, which has the line `**/.claude/settings.local.json`, so the test's `git add .claude/settings.local.json` is refused. The run above sets XDG_CONFIG_HOME to an empty directory, so that line is not read, and every test passes.
 
 $ make lint
 
@@ -43,8 +40,3 @@ $ make verify-sync
 
 ✅ All components in sync.
 rc=0
-
-cause of that one failure and its clean re-run: the user-level git ignore file `~/.config/git/ignore` of this workspace has the line `**/.claude/settings.local.json`, so the test's `git add .claude/settings.local.json` is refused. With an empty git config directory the whole file passes:
-$ XDG_CONFIG_HOME=<empty dir> uv run pytest tests/skills/test_issue_orca_worktree.py -q -p no:cacheprovider
-======================== 261 passed in 67.05s (0:01:07) ========================
-So every test of the gate passes (8389 + 1 passed, 18 skipped, 2 xfailed) once that workspace setting is out of the way; the failure is not caused by this change.
diff --git a/.dev/tasks/to-do/TASK-WF-workflowSource-20261215-015308/artifacts/pr-body.md b/.dev/tasks/to-do/TASK-WF-workflowSource-20261215-015308/artifacts/pr-body.md
index 072a80dd7..f6182eb85 100644
--- a/.dev/tasks/to-do/TASK-WF-workflowSource-20261215-015308/artifacts/pr-body.md
+++ b/.dev/tasks/to-do/TASK-WF-workflowSource-20261215-015308/artifacts/pr-body.md
@@ -44,7 +44,7 @@ Design lines that talk about "about N lines" of code for other pieces of work (l
 - Pull requests 1375 and 1377 (issue 1269's page and command): their own worker.
 - `tests/skills/test_coordinator_protocol.py` caps: the coordinator's own.
 - The iteration-planning design on `clayphi/iteration-plan-build-*` (127-line router, 60-line refs, 100-line command, "about 68 files") and the `page_cap` limits of `clayphi/iteration-clickup-build-c0`: listed in the inventory for the iteration review unit.
-- Open pull request 1378 (issue 733) proposes raising the repo review-loop cap from 2 to 3 fix cycles. If it merges, the release-testing fix-cycle text and tests follow it in their own pull request.
+- Pull request 1378 (issue 733) merged into `integration` while this work was running: the repo review-loop cap is now 3 fix cycles, and the release-testing text, script (`pass_cap`), tests and design still say 2. That is a behavior change of the skill, not a size cap, so it is left for its own pull request (kept entry 4 of the inventory).
 - Old plan and brainstorm records that quote the old numbers stay as they are (they are history).
 
 No `CLAUDE.md` patch was needed. Issue 769 is closed, so there would have been no owner issue to wait for.

Earlier blocking findings of this start (empty on the first review): F1.1 ac=T9.AC1 at=.dev/tasks/to-do/TASK-WF-workflowSource-20261215-015308/artifacts/final-gate.log:77 anchor="shows the pytest run with no failure" chk=y,n,n,n family=gate-run-has-failure fix=re-run the whole gate with XDG_CONFIG_HOME pointing at an empty directory and save that run in final-gate.log first=start origin=new: the saved gate pytest run ends with 1 failed (rc=1); the no-failure result exists only in a separate rerun of one test file.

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
