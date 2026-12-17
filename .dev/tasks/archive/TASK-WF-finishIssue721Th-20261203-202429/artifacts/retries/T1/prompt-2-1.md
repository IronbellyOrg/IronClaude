c7cb368dfcf70333a39aa2b96337527177a47f81
Review one task for spec compliance.

Task brief: 
## Task 1: Record that the acceptance values are not applicable

Edit `.dev/estimation/policy.json`: for the three objects `acceptance_margin`, `confusion_cap` and `minimum_evaluable_coverage` (all id O-9), keep `owner_value` and `illustration` as they are and add the key `status` with the exact text `not applicable: no earlier estimator, owner decision 3 Dec 2026`. Append one line to `.dev/estimation/policy-hash.txt` in its form `<sha256 of the new policy.json> <reason>` with the reason `O-9 not applicable, owner decision 3 Dec 2026` (read how `check_policy` in `src/superclaude/cli/estimate/build_dataset.py` computes and compares the hash, which is the hash of the raw bytes of the file, and compute the new hash the same way; never edit an earlier line). Leave `.dev/estimation/preregistration.draft.json` untouched: its three acceptance objects have no note or status field, and the status text above is recorded in `policy.json` and in the status document of Task 6.

After this edit the committed snapshot `4ee616f7a807` records the old policy hash, so `estimate_table.build` and `table.run` refuse it (`src/superclaude/cli/estimate/estimate_table.py:86-92`, `table.py:679-685`) and the tests pinned to it fail until Task 6 re-points them: `tests/estimate/test_estimate_table.py`, `tests/estimate/test_table.py`, `tests/cli/test_estimate_registered.py::test_estimate_table_is_repeatable_and_matches_stored`, and possibly `tests/estimate/test_estimator_status.py` and `tests/skills/test_issue_estimate_lookup.py`. That is expected and is not a reason to stop.

Acceptance criteria:
- T1.AC1: `.dev/estimation/policy.json` is valid JSON, holds the exact status text on the three O-9 objects and changes nothing else.
- T1.AC2: `check_policy` in `src/superclaude/cli/estimate/build_dataset.py` accepts the new `policy.json` against the last line of `.dev/estimation/policy-hash.txt` (run `uv run pytest tests/estimate/test_build_dataset.py -q`, and a one-line call of `check_policy` on `.dev/estimation`).
- T1.AC3: The failures named above are the only new failures of `uv run pytest tests/estimate tests/cli/test_estimate_registered.py -q` compared with `origin/integration` (two tests of `tests/cli/eval/test_claude_process_adapter.py` already fail for lack of `ruff` and are not in this run); the output is saved in `./artifacts/task1-expected-failures.txt`.
Global constraints: 
## Constraints

- The owner's brief is `.dev/issues/721/owner-wrapup-1.md`; its decisions are final and are restated in the tasks. Owner values: floor 3, primary idle threshold 900 seconds, clock end `merge`, range quantiles p25 and p75, no extra allowance (`allowance_form` `total_share` with `allowance` 0), simple versus medium line recomputed from the rebuilt data (4 hours unless the data moves it). Acceptance margin, confusion cap and minimum evaluable coverage (id O-9) are "not applicable: no earlier estimator, owner decision 3 Dec 2026". Do not build `superclaude estimate backtest`.
- Work on the branch `clayphi/issue-721-wrapup` (already created from `origin/integration`). Never commit to `integration`, `master` or `main`. Never merge. Never force-push. Never add a remote. Push and the pull request are made by the coordinator session with `/sc:pr-submit --monitor 3`, not by a task. After the pull request is open and its reviews are handled, the coordinator (not a task) writes `.dev/issues/721/result.md` as `owner-wrapup-1.md` asks under "Report back": the new coverage counts, the final values, what the table says for the classes that now have a figure, anything the code refused, and the pull request link. Task 3, Task 4 and Task 9 leave the figures for that report in their evidence files.
- Use UV for every Python run (`uv run pytest`, `uv run python -I`, `uv run superclaude ...`). No network call is needed or allowed in this plan (`rebuild` is offline).
- Commit nothing from a non-public repository: everything under `.dev/estimation/local/` stays ignored by `.dev/estimation/.gitignore`. Public and non-public records stay in their own folders as the snapshot rules say.
- Edit skill text only under `src/superclaude/skills/sc-issue-protocol/`; run `make sync-dev` then `make verify-sync` after a skill text change. The dev copies that `make sync-dev` writes under `.claude/` are never staged and `git add -f` is never used.
- `.dev/tasks/` is always staged with `git add .dev/tasks` when a commit is made. Commit messages end with the line `Co-Authored-By: Claude Code <noreply@anthropic.com>`. Untracked `.dev/issues/` and `.dev/reflect/` files may stay untracked.
- Order matters: `policy.json` is edited before the dataset is rebuilt (a snapshot records the policy hash and `estimate build-table` refuses a mismatch), and `data/estimate-table.json` is rebuilt after the last edit of `refs/estimate.md` (its header holds the definitions hash and the lookup refuses a table whose hash differs).
- Snapshot names: `4af79006e845` is the first snapshot (it holds `survey.json`, `survey-local.json`, `raw/` and `transcript-intervals.jsonl`, and is the input of the rebuild); `4ee616f7a807` is the old rebuilt dataset (the one the old counts 7, 16 and 32 of its 55 public records come from, and the one several tests name). The rebuild writes a third snapshot, called the new snapshot below, and its id is read from the command output.
Start sha: c7cb368dfcf70333a39aa2b96337527177a47f81
Diff against the start snapshot: 
diff --git a/.dev/estimation/policy-hash.txt b/.dev/estimation/policy-hash.txt
index 16f42daef..8fdb59761 100644
--- a/.dev/estimation/policy-hash.txt
+++ b/.dev/estimation/policy-hash.txt
@@ -1 +1,2 @@
 449217e2938f42861f2bdaddd2d27a6ea727891c6227e606f7707f12fa3be780 initial freeze
+63aa3d1ed379cd14cac52433938965fbbcd5fbd5934335c8e86f3556849cf8b5 O-9 not applicable, owner decision 3 Dec 2026
diff --git a/.dev/estimation/policy.json b/.dev/estimation/policy.json
index c0f943e62..7f4939ae6 100644
--- a/.dev/estimation/policy.json
+++ b/.dev/estimation/policy.json
@@ -74,19 +74,22 @@
     "id": "O-9",
     "owner_value": true,
     "illustration": null,
-    "reason": "no source proposes a value"
+    "reason": "no source proposes a value",
+    "status": "not applicable: no earlier estimator, owner decision 3 Dec 2026"
   },
   "confusion_cap": {
     "id": "O-9",
     "owner_value": true,
     "illustration": null,
-    "reason": "no source proposes a value"
+    "reason": "no source proposes a value",
+    "status": "not applicable: no earlier estimator, owner decision 3 Dec 2026"
   },
   "minimum_evaluable_coverage": {
     "id": "O-9",
     "owner_value": true,
     "illustration": null,
-    "reason": "no source proposes a value"
+    "reason": "no source proposes a value",
+    "status": "not applicable: no earlier estimator, owner decision 3 Dec 2026"
   },
   "exclusion_reasons": [
     "no-claim-comment",

diff --git a/.dev/tasks/to-do/TASK-WF-finishIssue721Th-20261203-202429/artifacts/task1-expected-failures.txt b/.dev/tasks/to-do/TASK-WF-finishIssue721Th-20261203-202429/artifacts/task1-expected-failures.txt
new file mode 100644
index 000000000..fa68d210a
--- /dev/null
+++ b/.dev/tasks/to-do/TASK-WF-finishIssue721Th-20261203-202429/artifacts/task1-expected-failures.txt
@@ -0,0 +1,22 @@
+Task 1: expected failures after the policy.json edit, compared with origin/integration
+command (both runs): uv run pytest tests/estimate tests/cli/test_estimate_registered.py -q -rfE
+
+== Baseline (origin/integration state of the two policy files)
+How: the two files were restored from git show HEAD:<path> for this run only; git diff HEAD origin/integration is empty for .dev/estimation/policy.json, .dev/estimation/policy-hash.txt, tests/estimate, tests/cli/test_estimate_registered.py and src/superclaude/cli/estimate, so HEAD is the origin/integration state of everything these tests read. The edited files were put back afterwards (policy.json sha256 63aa3d1ed379...).
+============================= 343 passed in 4.95s ==============================
+
+== After the Task 1 edit
+FAILED tests/estimate/test_table.py::test_the_promoted_table_rebuilds_the_stored_snapshot_files_byte_for_byte
+FAILED tests/cli/test_estimate_registered.py::test_estimate_table_is_repeatable_and_matches_stored
+ERROR tests/estimate/test_estimate_table.py::test_two_builds_are_byte_identical
+ERROR tests/estimate/test_estimate_table.py::test_every_figure_of_every_class_matches_the_snapshot_table
+ERROR tests/estimate/test_estimate_table.py::test_header_has_exactly_the_listed_fields
+ERROR tests/estimate/test_estimate_table.py::test_no_class_is_marked_thin - s...
+ERROR tests/estimate/test_estimate_table.py::test_written_file_holds_no_record_or_private_name[#\\d]
+ERROR tests/estimate/test_estimate_table.py::test_written_file_holds_no_record_or_private_name[record_key]
+ERROR tests/estimate/test_estimate_table.py::test_written_file_holds_no_record_or_private_name[IronbellyOrg(?:/|__)(?!IronClaude(?![A-Za-z0-9_.-]))]
+ERROR tests/estimate/test_estimate_table.py::test_written_file_holds_no_record_or_private_name[\\.dev/estimation/local]
+=================== 2 failed, 333 passed, 8 errors in 4.06s ====================
+
+== Comparison
+Baseline: 343 tests, 0 failures, 0 errors. After: 333 passed + 2 failed + 8 errors = 343 tests. The 10 non-passing tests are exactly the ones the task names (tests/estimate/test_table.py, tests/cli/test_estimate_registered.py::test_estimate_table_is_repeatable_and_matches_stored, and the setup of the built fixture in tests/estimate/test_estimate_table.py): all pinned to snapshot 4ee616f7a807, whose manifest records the old policy hash (src/superclaude/cli/estimate/estimate_table.py:86-92, table.py:679-685). No other test changed state. Task 6 re-points them.


Codegraph context
index_state: fresh
checked_at: 2026-12-03T20:32:18Z
worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-721
projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-721
call codegraph only when index_state: fresh, never to widen scope
Q2b: ran on the Grep/Read floor; the diff changes data files only (policy.json, policy-hash.txt, a saved test output), no source symbol, so there is no dependent outside the touched set. The tests that read policy.json (check_policy) are named in the task text.

Delta diff from the previous reviewed tree (empty on the first review): diff --git a/.dev/tasks/to-do/TASK-WF-finishIssue721Th-20261203-202429/artifacts/task1-expected-failures.txt b/.dev/tasks/to-do/TASK-WF-finishIssue721Th-20261203-202429/artifacts/task1-expected-failures.txt
index a0668cbc5..fa68d210a 100644
--- a/.dev/tasks/to-do/TASK-WF-finishIssue721Th-20261203-202429/artifacts/task1-expected-failures.txt
+++ b/.dev/tasks/to-do/TASK-WF-finishIssue721Th-20261203-202429/artifacts/task1-expected-failures.txt
@@ -1,40 +1,22 @@
-tests/estimate/test_estimate_table.py:61: in built
-    et.run(SNAPSHOT, COMMIT, out, DEFINITIONS)
-src/superclaude/cli/estimate/estimate_table.py:131: in run
-    result = build(snapshot, source_commit, definitions)
-src/superclaude/cli/estimate/estimate_table.py:90: in build
-    raise EstimateTableError(
-E   superclaude.cli.estimate.estimate_table.EstimateTableError: /home/coder/workspaces/worktrees/IronClaude/issue-721/.dev/estimation/dataset/4ee616f7a807: the manifest does not match policy.json or the folder name
-_ ERROR at setup of test_written_file_holds_no_record_or_private_name[IronbellyOrg(?:/|__)(?!IronClaude(?![A-Za-z0-9_.-]))] _
-tests/estimate/test_estimate_table.py:61: in built
-    et.run(SNAPSHOT, COMMIT, out, DEFINITIONS)
-src/superclaude/cli/estimate/estimate_table.py:131: in run
-    result = build(snapshot, source_commit, definitions)
-src/superclaude/cli/estimate/estimate_table.py:90: in build
-    raise EstimateTableError(
-E   superclaude.cli.estimate.estimate_table.EstimateTableError: /home/coder/workspaces/worktrees/IronClaude/issue-721/.dev/estimation/dataset/4ee616f7a807: the manifest does not match policy.json or the folder name
-_ ERROR at setup of test_written_file_holds_no_record_or_private_name[\\.dev/estimation/local] _
-tests/estimate/test_estimate_table.py:61: in built
-    et.run(SNAPSHOT, COMMIT, out, DEFINITIONS)
-src/superclaude/cli/estimate/estimate_table.py:131: in run
-    result = build(snapshot, source_commit, definitions)
-src/superclaude/cli/estimate/estimate_table.py:90: in build
-    raise EstimateTableError(
-E   superclaude.cli.estimate.estimate_table.EstimateTableError: /home/coder/workspaces/worktrees/IronClaude/issue-721/.dev/estimation/dataset/4ee616f7a807: the manifest does not match policy.json or the folder name
-=================================== FAILURES ===================================
-___ test_the_promoted_table_rebuilds_the_stored_snapshot_files_byte_for_byte ___
-tests/estimate/test_table.py:911: in test_the_promoted_table_rebuilds_the_stored_snapshot_files_byte_for_byte
-    tb.run(folder)
-src/superclaude/cli/estimate/table.py:683: in run
-    raise TableError(
-E   superclaude.cli.estimate.table.TableError: /tmp/pytest-of-coder/pytest-101/test_the_promoted_table_rebuil0/estimation/dataset/4ee616f7a807: the manifest does not match policy.json or the folder name
-_____________ test_estimate_table_is_repeatable_and_matches_stored _____________
-tests/cli/test_estimate_registered.py:59: in test_estimate_table_is_repeatable_and_matches_stored
-    assert result.exit_code == 0, result.output
-E   AssertionError: 
-E   assert 1 == 0
-E    +  where 1 = <Result TableError('/tmp/pytest-of-coder/pytest-101/test_estimate_table_is_repeata0/estimation/dataset/4ee616f7a807: the manifest does not match policy.json or the folder name')>.exit_code
-=========================== short test summary info ============================
+Task 1: expected failures after the policy.json edit, compared with origin/integration
+command (both runs): uv run pytest tests/estimate tests/cli/test_estimate_registered.py -q -rfE
+
+== Baseline (origin/integration state of the two policy files)
+How: the two files were restored from git show HEAD:<path> for this run only; git diff HEAD origin/integration is empty for .dev/estimation/policy.json, .dev/estimation/policy-hash.txt, tests/estimate, tests/cli/test_estimate_registered.py and src/superclaude/cli/estimate, so HEAD is the origin/integration state of everything these tests read. The edited files were put back afterwards (policy.json sha256 63aa3d1ed379...).
+============================= 343 passed in 4.95s ==============================
+
+== After the Task 1 edit
 FAILED tests/estimate/test_table.py::test_the_promoted_table_rebuilds_the_stored_snapshot_files_byte_for_byte
 FAILED tests/cli/test_estimate_registered.py::test_estimate_table_is_repeatable_and_matches_stored
-=================== 2 failed, 333 passed, 8 errors in 5.61s ====================
+ERROR tests/estimate/test_estimate_table.py::test_two_builds_are_byte_identical
+ERROR tests/estimate/test_estimate_table.py::test_every_figure_of_every_class_matches_the_snapshot_table
+ERROR tests/estimate/test_estimate_table.py::test_header_has_exactly_the_listed_fields
+ERROR tests/estimate/test_estimate_table.py::test_no_class_is_marked_thin - s...
+ERROR tests/estimate/test_estimate_table.py::test_written_file_holds_no_record_or_private_name[#\\d]
+ERROR tests/estimate/test_estimate_table.py::test_written_file_holds_no_record_or_private_name[record_key]
+ERROR tests/estimate/test_estimate_table.py::test_written_file_holds_no_record_or_private_name[IronbellyOrg(?:/|__)(?!IronClaude(?![A-Za-z0-9_.-]))]
+ERROR tests/estimate/test_estimate_table.py::test_written_file_holds_no_record_or_private_name[\\.dev/estimation/local]
+=================== 2 failed, 333 passed, 8 errors in 4.06s ====================
+
+== Comparison
+Baseline: 343 tests, 0 failures, 0 errors. After: 333 passed + 2 failed + 8 errors = 343 tests. The 10 non-passing tests are exactly the ones the task names (tests/estimate/test_table.py, tests/cli/test_estimate_registered.py::test_estimate_table_is_repeatable_and_matches_stored, and the setup of the built fixture in tests/estimate/test_estimate_table.py): all pinned to snapshot 4ee616f7a807, whose manifest records the old policy hash (src/superclaude/cli/estimate/estimate_table.py:86-92, table.py:679-685). No other test changed state. Task 6 re-points them.
Earlier blocking findings of this start (empty on the first review): F1.1 sev=blocking trigger=B1 ac=T1.AC3 at=.dev/tasks/to-do/TASK-WF-finishIssue721Th-20261203-202429/artifacts/task1-expected-failures.txt:40 anchor="the only new failures of `uv run pytest tests/estimate tests/cli/test_estimate_registered.py -q` compared with `origin/integration`" chk=y,n,n,n family=T1.AC3-baseline fix=add the `origin/integration` baseline result of the same command (or its failure list) to the artifact so "new" failures can be established first=A1 origin=new: The artifact is a filtered excerpt that shows no baseline. Its summary line says "2 failed, 333 passed, 8 errors", but only 3 of the 8 error blocks appear. Nothing shows that the 2 failures and 8 errors are all new rather than already present on `origin/integration`.
Saved-probe re-check hit locations (may be empty): .dev/tasks/to-do/TASK-WF-finishIssue721Th-20261203-202429/artifacts/task1-expected-failures.txt:1
.dev/tasks/to-do/TASK-WF-finishIssue721Th-20261203-202429/artifacts/task1-expected-failures.txt:4
.dev/tasks/to-do/TASK-WF-finishIssue721Th-20261203-202429/artifacts/task1-expected-failures.txt:5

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
