518fd6f575096d2ca65992c707a2c85176563112
Review one task for spec compliance.

Task brief: 
## Task 2: Change the advice text to "run without --keep-home" in `src/superclaude/cli/eval/disk_budget.py` and `docs/eval/retention.md`, and write the pull request notes

Depends on: Task 1

Audit finding C-0515. `DISK_BUDGET_RETENTION_ADVICE` in `src/superclaude/cli/eval/disk_budget.py` says "and/or pass --keep-home False on the next invocation". `--keep-home` is a plain switch of `eval run` (`is_flag=True` in `src/superclaude/cli/eval/commands.py`), so the command refuses the word `False` after it. `docs/eval/retention.md`, section "Disk-budget breach advice", quotes the same text, and `tests/cli/eval/test_retention_policy.py` fails when the two differ.

First add `test_advice_gives_no_value_to_a_plain_flag` to `tests/cli/eval/test_disk_budget.py`: it imports the Click command `eval_run` from `superclaude.cli.eval.commands` and `DISK_BUDGET_RETENTION_ADVICE`, and for every option of the command that is a plain switch (`is_flag` true) and every spelling of that option asserts that the advice does not contain that spelling followed by white space and `True` or `False`. It also asserts that `--keep-home` is among the spellings checked, so the test cannot pass on an empty list. Run only this test and save the failing output.

Then replace the words "pass --keep-home False on the next invocation" by "run without --keep-home on the next invocation" in the constant, and make the same replacement in the quoted text in `docs/eval/retention.md`. Change nothing else in the constant or in the document. The comment above the constant stays true and is not edited.

Write `./artifacts/pr-notes.md` for the pull request text. It holds one line for each of the audit findings C-0424 and C-0515 saying what changed, the lines `Refs IronbellyOrg/IronClaude#1830` and `Refs IronbellyOrg/IronClaude#1763`, and one line naming what is not done (a run that goes over the budget and ends before the next measurement still exits 0).

Acceptance criteria:
- `./artifacts/t2-red.log` holds the output of `uv run pytest tests/cli/eval/test_disk_budget.py -q -k test_advice_gives_no_value_to_a_plain_flag` taken before the text change, showing the test failing.
- `./artifacts/t2-green.log` holds the output of `uv run pytest tests/cli/eval/test_disk_budget.py tests/cli/eval/test_retention_policy.py -q` after the change, with every test passing (tests that file already skips stay skipped).
- The advice still contains `disk-budget exceeded`, `--max-disk-mb`, `--keep-home` and `docs/eval/retention.md`, and `docs/eval/retention.md` contains the constant's text byte for byte.
- `src/superclaude/cli/eval/commands.py`, which prints the constant in `eval run`, is not edited.
- `./artifacts/pr-notes.md` exists and holds the two finding lines, the two `Refs` lines and the line about what is not done.
- Before the commit, `uv run pytest tests/cli/eval -q`, `make lint` and `uv run ruff format --check src/ tests/` pass, and `git status --porcelain --untracked-files=all` lists, outside `.dev/`, only the three files under Constraints. If the full run or `make lint` fails only in files outside those three, edit nothing, record the failure in `./artifacts/pr-notes.md` and stop for the coordinator.
(AC ids: T2.AC1..T2.ACk, the bullets under 'Acceptance criteria:' in order.)

Global constraints: 
## Constraints

- Only these files change: `src/superclaude/cli/eval/disk_budget.py`, `tests/cli/eval/test_disk_budget.py`, `docs/eval/retention.md`. Evidence goes under `./artifacts/`.
- `src/superclaude/cli/eval/commands.py`, `src/superclaude/cli/eval/coverage.py` and `tests/cli/eval/test_retention_policy.py` are not edited.
- `_compute_usage` keeps its name, its signature and its only caller `_poll_loop`. It still counts regular files only and does not follow links.
- No real evaluation run and no model call.
- The machine is busy: while building, run only the test files a task names (`uv run pytest <file> -q`). The full `uv run pytest tests/cli/eval -q`, `make lint` and `uv run ruff format --check src/ tests/` run once, before the commit.
- Not part of this plan: a run that goes over the budget and ends before the next measurement still exits 0.
- Use `uv` for every Python command.

Start sha: 518fd6f575096d2ca65992c707a2c85176563112
Diff against the start snapshot: 
diff --git a/docs/eval/retention.md b/docs/eval/retention.md
index 372314338..f6c57679a 100644
--- a/docs/eval/retention.md
+++ b/docs/eval/retention.md
@@ -135,7 +135,7 @@ Before exiting with code 2 the Phase 4 dispatcher emits this verbatim
 string to stderr:
 
 ```text
-disk-budget exceeded: the run was aborted to protect the host filesystem. The run directory, summary.{md,json}, junit.xml, per-eval artifacts for finished evals, and disk_budget_exceeded.json side-car are retained for forensic inspection. Raise --max-disk-mb (or set to 0 to disable the budget) and/or pass --keep-home False on the next invocation; see docs/eval/retention.md for the full OPS-003 retention policy.
+disk-budget exceeded: the run was aborted to protect the host filesystem. The run directory, summary.{md,json}, junit.xml, per-eval artifacts for finished evals, and disk_budget_exceeded.json side-car are retained for forensic inspection. Raise --max-disk-mb (or set to 0 to disable the budget) and/or run without --keep-home on the next invocation; see docs/eval/retention.md for the full OPS-003 retention policy.
 ```
 
 The advice text is pinned in
diff --git a/src/superclaude/cli/eval/disk_budget.py b/src/superclaude/cli/eval/disk_budget.py
index 08140078a..e8927e53c 100644
--- a/src/superclaude/cli/eval/disk_budget.py
+++ b/src/superclaude/cli/eval/disk_budget.py
@@ -153,8 +153,8 @@ DISK_BUDGET_RETENTION_ADVICE: str = (
     "The run directory, summary.{md,json}, junit.xml, per-eval artifacts for "
     "finished evals, and disk_budget_exceeded.json side-car are retained for "
     "forensic inspection. "
-    "Raise --max-disk-mb (or set to 0 to disable the budget) and/or pass "
-    "--keep-home False on the next invocation; see docs/eval/retention.md "
+    "Raise --max-disk-mb (or set to 0 to disable the budget) and/or run "
+    "without --keep-home on the next invocation; see docs/eval/retention.md "
     "for the full OPS-003 retention policy."
 )
 
diff --git a/tests/cli/eval/test_disk_budget.py b/tests/cli/eval/test_disk_budget.py
index 03a775361..e60878d38 100644
--- a/tests/cli/eval/test_disk_budget.py
+++ b/tests/cli/eval/test_disk_budget.py
@@ -26,6 +26,7 @@ from __future__ import annotations
 
 import json
 import os
+import re
 import threading
 import time
 from pathlib import Path
@@ -388,6 +389,28 @@ def test_poller_survives_a_vanished_folder_and_still_reports_a_later_breach(
         poller.stop()
 
 
+# ---------------------------------------------------------------------------
+# The breach advice must be something the command accepts (C-0515)
+# ---------------------------------------------------------------------------
+
+
+def test_advice_gives_no_value_to_a_plain_flag() -> None:
+    """No plain switch of ``eval run`` is followed by ``True`` or ``False``."""
+    from superclaude.cli.eval.commands import eval_run
+    from superclaude.cli.eval.disk_budget import DISK_BUDGET_RETENTION_ADVICE
+
+    spellings = [
+        spelling
+        for param in eval_run.params
+        if getattr(param, "is_flag", False)
+        for spelling in (*param.opts, *param.secondary_opts)
+    ]
+    assert "--keep-home" in spellings
+    for spelling in spellings:
+        pattern = re.escape(spelling) + r"\s+(True|False)\b"
+        assert not re.search(pattern, DISK_BUDGET_RETENTION_ADVICE), spelling
+
+
 # ---------------------------------------------------------------------------
 # BreachDetail dataclass
 # ---------------------------------------------------------------------------

--- output of: git diff --stat 518fd6f575096d2ca65992c707a2c85176563112 -- src/superclaude/cli/eval/orchestrator.py src/superclaude/cli/eval/commands.py (nothing between this line and the end line means no change) ---
--- end ---

--- untracked file, full contents: .dev/tasks/to-do/TASK-WF-plan03DiskBudget-20261225-132520/artifacts/t2-red.log ---
$ uv run pytest tests/cli/eval/test_disk_budget.py -q -k test_advice_gives_no_value_to_a_plain_flag   (test added, advice text unchanged)
F                                                                        [100%]
=================================== FAILURES ===================================
__________________ test_advice_gives_no_value_to_a_plain_flag __________________
tests/cli/eval/test_disk_budget.py:411: in test_advice_gives_no_value_to_a_plain_flag
    assert not re.search(pattern, DISK_BUDGET_RETENTION_ADVICE), spelling
E   AssertionError: --keep-home
E   assert not <re.Match object; span=(307, 324), match='--keep-home False'>
E    +  where <re.Match object; span=(307, 324), match='--keep-home False'> = <function search at 0x795999149580>('\\-\\-keep\\-home\\s+(True|False)\\b', 'disk-budget exceeded: the run was aborted to protect the host filesystem. The run directory, summary.{md,json}, junit...nd/or pass --keep-home False on the next invocation; see docs/eval/retention.md for the full OPS-003 retention policy.')
E    +    where <function search at 0x795999149580> = re.search
=============================== warnings summary ===============================
tests/ci_support/lanes.py:134
  /home/coder/workspaces/worktrees/IronClaude/issue-1763/tests/ci_support/lanes.py:134: UserWarning: /home/coder/workspaces/worktrees/IronClaude/issue-1763/tests/ci_support/lanes.yaml: exclusion path 'tests/sprint/test_property_based.py' does not exist under /home/coder/workspaces/worktrees/IronClaude/issue-1763
    return [e["path"] for e in load_lanes(path)["exclusions"] if e["kind"] == kind]

-- Docs: https://docs.pytest.org/en/stable/how-to/capture-warnings.html
=========================== short test summary info ============================
FAILED tests/cli/eval/test_disk_budget.py::test_advice_gives_no_value_to_a_plain_flag
1 failed, 35 deselected, 1 warning in 1.67s
rc=1

--- untracked file, full contents: .dev/tasks/to-do/TASK-WF-plan03DiskBudget-20261225-132520/artifacts/t2-green.log ---
$ uv run pytest tests/cli/eval/test_disk_budget.py tests/cli/eval/test_retention_policy.py -q   (after the text change)
........................................s.                               [100%]
=============================== warnings summary ===============================
tests/ci_support/lanes.py:134
  /home/coder/workspaces/worktrees/IronClaude/issue-1763/tests/ci_support/lanes.py:134: UserWarning: /home/coder/workspaces/worktrees/IronClaude/issue-1763/tests/ci_support/lanes.yaml: exclusion path 'tests/sprint/test_property_based.py' does not exist under /home/coder/workspaces/worktrees/IronClaude/issue-1763
    return [e["path"] for e in load_lanes(path)["exclusions"] if e["kind"] == kind]

-- Docs: https://docs.pytest.org/en/stable/how-to/capture-warnings.html
41 passed, 1 skipped, 1 warning in 3.44s
rc=0

--- untracked file, full contents: .dev/tasks/to-do/TASK-WF-plan03DiskBudget-20261225-132520/artifacts/pr-notes.md ---
# Pull request notes for sub-issue 1830 (disk budget watcher)

- C-0424: the disk budget watcher of `superclaude eval run` now measures the run folder with `os.walk` and reads each file with one guarded `os.lstat` call, so a folder that vanishes during a measurement is skipped and the watcher keeps running and still reports a later run that is over the budget.
- C-0515: the advice printed after a breach now says "run without --keep-home on the next invocation" in place of "pass --keep-home False", which the command refuses; `docs/eval/retention.md` quotes the same new text.
- Not done: a run that goes over the budget and ends before the next measurement still exits 0. That is unchanged.
- Every other finding of the audit: out of scope for this run, stays recorded in issue 1703.

Refs IronbellyOrg/IronClaude#1830
Refs IronbellyOrg/IronClaude#1763

--- untracked file, full contents: .dev/tasks/to-do/TASK-WF-plan03DiskBudget-20261225-132520/artifacts/t2-full.log ---
$ uv run pytest tests/cli/eval -q
........................................................................ [  5%]
........................................................................ [ 10%]
........................................................................ [ 15%]
........................................................................ [ 20%]
........................................................................ [ 25%]
........................................................................ [ 30%]
........................................................................ [ 35%]
........................s.s............................................. [ 41%]
........................................................................ [ 46%]
........................................................................ [ 51%]
........................................................................ [ 56%]
........................................................................ [ 61%]
................s....................................................... [ 66%]
........................................................................ [ 71%]
........................................................................ [ 76%]
.........................................s.............................. [ 82%]
........................................................................ [ 87%]
........................................................................ [ 92%]
........................................................................ [ 97%]
...................................                                      [100%]
=============================== warnings summary ===============================
tests/ci_support/lanes.py:134
  /home/coder/workspaces/worktrees/IronClaude/issue-1763/tests/ci_support/lanes.py:134: UserWarning: /home/coder/workspaces/worktrees/IronClaude/issue-1763/tests/ci_support/lanes.yaml: exclusion path 'tests/sprint/test_property_based.py' does not exist under /home/coder/workspaces/worktrees/IronClaude/issue-1763
    return [e["path"] for e in load_lanes(path)["exclusions"] if e["kind"] == kind]

-- Docs: https://docs.pytest.org/en/stable/how-to/capture-warnings.html
1399 passed, 4 skipped, 1 warning in 27.11s
rc=0

--- untracked file, full contents: .dev/tasks/to-do/TASK-WF-plan03DiskBudget-20261225-132520/artifacts/t2-lint.log ---
$ make lint
🔍 Checking architecture policy compliance...

=== Check 1/2: Bidirectional Command ↔ Skill Links ===
  ✅ [Check 1]: adversarial → sc-adversarial-protocol
  ✅ [Check 1]: auggie-review → sc-auggie-review-protocol
  ✅ [Check 1]: brainstorm → sc-brainstorm-protocol
  ✅ [Check 1]: cleanup-audit → sc-cleanup-audit-protocol
  ✅ [Check 1]: cli-eval → sc-cli-eval-protocol
  ✅ [Check 1]: closeout → sc-closeout-protocol
  ✅ [Check 1]: coordinator → sc-coordinator-protocol
  ✅ [Check 1]: decide → sc-decide-protocol
  ✅ [Check 1]: git → sc-git-protocol
  ✅ [Check 1]: graph → sc-graph-protocol
  ✅ [Check 1]: handoff → sc-handoff-protocol
  ✅ [Check 1]: impact → sc-impact-protocol
  ✅ [Check 1]: implement → sc-implement-protocol
  ✅ [Check 1]: init-lite → sc-init-lite-protocol
  ✅ [Check 1]: issue → sc-issue-protocol
  ✅ [Check 1]: iteration-clickup → sc-iteration-clickup-protocol
  ✅ [Check 1]: iteration-plan → sc-iteration-plan-protocol
  ✅ [Check 1]: pm → sc-pm-protocol
  ✅ [Check 1]: post-release → sc-post-release-protocol
  ✅ [Check 1]: pr-submit → sc-pr-submit-protocol
  ✅ [Check 1]: recommend → sc-recommend (utility skill; no -protocol suffix)
  ✅ [Check 1]: reflect → sc-reflect-protocol
  ✅ [Check 1]: release-pipeline → sc-release-pipeline-protocol
  ✅ [Check 1]: release-prep → sc-release-prep-protocol
  ✅ [Check 1]: release-split → sc-release-split-protocol
  ✅ [Check 1]: release-testing → sc-release-testing-protocol
  ✅ [Check 1]: release → sc-release-protocol
  ✅ [Check 1]: spec-panel-stoprule → sc-spec-panel-stoprule-protocol
  ✅ [Check 1]: swarm-wizard → sc-swarm-wizard-protocol
  ✅ [Check 1]: sweep → sc-sweep-protocol
  ✅ [Check 1]: task → sc-task-protocol
  ✅ [Check 1]: troubleshoot → sc-troubleshoot-protocol
  ✅ [Check 1]: validate-tests → sc-validate-tests-protocol
  ✅ [Check 1]: workflow → sc-workflow-protocol
  ✅ [Check 2]: sc-adversarial-protocol ← adversarial.md
  ✅ [Check 2]: sc-auggie-review-protocol ← auggie-review.md
  ✅ [Check 2]: sc-brainstorm-protocol ← brainstorm.md
  ✅ [Check 2]: sc-cleanup-audit-protocol ← cleanup-audit.md
  ✅ [Check 2]: sc-cli-eval-protocol ← cli-eval.md
  ✅ [Check 2]: sc-closeout-protocol ← closeout.md
  ✅ [Check 2]: sc-coordinator-protocol ← coordinator.md
  ✅ [Check 2]: sc-decide-protocol ← decide.md
  ✅ [Check 2]: sc-git-protocol ← git.md
  ✅ [Check 2]: sc-graph-protocol ← graph.md
  ✅ [Check 2]: sc-handoff-protocol ← handoff.md
  ✅ [Check 2]: sc-impact-protocol ← impact.md
  ✅ [Check 2]: sc-implement-protocol ← implement.md
  ✅ [Check 2]: sc-init-lite-protocol ← init-lite.md
  ✅ [Check 2]: sc-issue-protocol ← issue.md
  ✅ [Check 2]: sc-iteration-clickup-protocol ← iteration-clickup.md
  ✅ [Check 2]: sc-iteration-plan-protocol ← iteration-plan.md
  ✅ [Check 2]: sc-pm-protocol ← pm.md
  ✅ [Check 2]: sc-post-release-protocol ← post-release.md
  ✅ [Check 2]: sc-pr-submit-protocol ← pr-submit.md
  ✅ [Check 2]: sc-reflect-protocol ← reflect.md
  ✅ [Check 2]: sc-release-pipeline-protocol ← release-pipeline.md
  ✅ [Check 2]: sc-release-prep-protocol ← release-prep.md
  ✅ [Check 2]: sc-release-protocol ← release.md
  ✅ [Check 2]: sc-release-split-protocol ← release-split.md
  ✅ [Check 2]: sc-release-testing-protocol ← release-testing.md
  ✅ [Check 2]: sc-spec-panel-stoprule-protocol ← spec-panel-stoprule.md
  ✅ [Check 2]: sc-swarm-wizard-protocol ← swarm-wizard.md
  ✅ [Check 2]: sc-sweep-protocol ← sweep.md
  ✅ [Check 2]: sc-task-protocol ← task.md
  ✅ [Check 2]: sc-troubleshoot-protocol ← troubleshoot.md
  ✅ [Check 2]: sc-validate-tests-protocol ← validate-tests.md
  ✅ [Check 2]: sc-workflow-protocol ← workflow.md

=== Check 3/4: Command Size Limits ===
  ⚠️  WARN [Check 3]: brainstorm.md (214 lines, warn threshold 200)
  ⚠️  WARN [Check 3]: reflect.md (315 lines, warn threshold 200)
  ⚠️  WARN [Check 3]: spec-panel-stoprule.md (496 lines, warn threshold 200)
  ⚠️  WARN [Check 3]: spec-panel.md (488 lines, warn threshold 200)
  ⚠️  WARN [Check 3]: troubleshoot.md (226 lines, warn threshold 200)

=== Check 6: Activation Section Present (for paired commands) ===
  ✅ [Check 6]: adversarial.md has ## Activation
  ✅ [Check 6]: auggie-review.md has ## Activation
  ✅ [Check 6]: brainstorm.md has ## Activation
  ✅ [Check 6]: cleanup-audit.md has ## Activation
  ✅ [Check 6]: cli-eval.md has ## Activation
  ✅ [Check 6]: closeout.md has ## Activation
  ✅ [Check 6]: coordinator.md has ## Activation
  ✅ [Check 6]: decide.md has ## Activation
  ✅ [Check 6]: git.md has ## Activation
  ✅ [Check 6]: graph.md has ## Activation
  ✅ [Check 6]: handoff.md has ## Activation
  ✅ [Check 6]: impact.md has ## Activation
  ✅ [Check 6]: implement.md has ## Activation
  ✅ [Check 6]: init-lite.md has ## Activation
  ✅ [Check 6]: issue.md has ## Activation
  ✅ [Check 6]: iteration-clickup.md has ## Activation
  ✅ [Check 6]: iteration-plan.md has ## Activation
  ✅ [Check 6]: pm.md has ## Activation
  ✅ [Check 6]: post-release.md has ## Activation
  ✅ [Check 6]: pr-submit.md has ## Activation
  ✅ [Check 6]: reflect.md has ## Activation
  ✅ [Check 6]: release-pipeline.md has ## Activation
  ✅ [Check 6]: release-prep.md has ## Activation
  ✅ [Check 6]: release.md has ## Activation
  ✅ [Check 6]: release-split.md has ## Activation
  ✅ [Check 6]: release-testing.md has ## Activation
  ✅ [Check 6]: spec-panel-stoprule.md has ## Activation
  ✅ [Check 6]: swarm-wizard.md has ## Activation
  ✅ [Check 6]: sweep.md has ## Activation
  ✅ [Check 6]: task.md has ## Activation
  ✅ [Check 6]: troubleshoot.md has ## Activation
  ✅ [Check 6]: validate-tests.md has ## Activation
  ✅ [Check 6]: workflow.md has ## Activation

=== Check 8: Skill Frontmatter Completeness ===
  ✅ [Check 8]: sc-adversarial-protocol frontmatter complete
  ✅ [Check 8]: sc-auggie-review-protocol frontmatter complete
  ✅ [Check 8]: sc-brainstorm-protocol frontmatter complete
  ✅ [Check 8]: sc-cleanup-audit-protocol frontmatter complete
  ✅ [Check 8]: sc-cli-eval-protocol frontmatter complete
  ✅ [Check 8]: sc-closeout-protocol frontmatter complete
  ✅ [Check 8]: sc-coordinator-protocol frontmatter complete
  ✅ [Check 8]: sc-decide-protocol frontmatter complete
  ✅ [Check 8]: sc-git-protocol frontmatter complete
  ✅ [Check 8]: sc-graph-protocol frontmatter complete
  ✅ [Check 8]: sc-handoff-protocol frontmatter complete
  ✅ [Check 8]: sc-impact-protocol frontmatter complete
  ✅ [Check 8]: sc-implement-protocol frontmatter complete
  ✅ [Check 8]: sc-init-lite-protocol frontmatter complete
  ✅ [Check 8]: sc-issue-protocol frontmatter complete
  ✅ [Check 8]: sc-iteration-clickup-protocol frontmatter complete
  ✅ [Check 8]: sc-iteration-plan-protocol frontmatter complete
  ✅ [Check 8]: sc-pm-protocol frontmatter complete
  ✅ [Check 8]: sc-post-release-protocol frontmatter complete
  ✅ [Check 8]: sc-pr-submit-protocol frontmatter complete
  ✅ [Check 8]: sc-reflect-protocol frontmatter complete
  ✅ [Check 8]: sc-release-pipeline-protocol frontmatter complete
  ✅ [Check 8]: sc-release-prep-protocol frontmatter complete
  ✅ [Check 8]: sc-release-protocol frontmatter complete
  ✅ [Check 8]: sc-release-split-protocol frontmatter complete
  ✅ [Check 8]: sc-release-testing-protocol frontmatter complete
  ✅ [Check 8]: sc-spec-panel-stoprule-protocol frontmatter complete
  ✅ [Check 8]: sc-swarm-wizard-protocol frontmatter complete
  ✅ [Check 8]: sc-sweep-protocol frontmatter complete
  ✅ [Check 8]: sc-task-protocol frontmatter complete
  ✅ [Check 8]: sc-troubleshoot-protocol frontmatter complete
  ✅ [Check 8]: sc-validate-tests-protocol frontmatter complete
  ✅ [Check 8]: sc-workflow-protocol frontmatter complete

=== Check 9: Protocol Naming Consistency ===
  ✅ [Check 9]: sc:adversarial-protocol ends in -protocol
  ✅ [Check 9]: sc:auggie-review-protocol ends in -protocol
  ✅ [Check 9]: sc:brainstorm-protocol ends in -protocol
  ✅ [Check 9]: sc:cleanup-audit-protocol ends in -protocol
  ✅ [Check 9]: sc:cli-eval-protocol ends in -protocol
  ✅ [Check 9]: sc:closeout-protocol ends in -protocol
  ✅ [Check 9]: sc:coordinator-protocol ends in -protocol
  ✅ [Check 9]: sc:decide-protocol ends in -protocol
  ✅ [Check 9]: sc:git-protocol ends in -protocol
  ✅ [Check 9]: sc:graph-protocol ends in -protocol
  ✅ [Check 9]: sc:handoff-protocol ends in -protocol
  ✅ [Check 9]: sc:impact-protocol ends in -protocol
  ✅ [Check 9]: sc:implement-protocol ends in -protocol
  ✅ [Check 9]: sc:init-lite-protocol ends in -protocol
  ✅ [Check 9]: sc:issue-protocol ends in -protocol
  ✅ [Check 9]: sc:iteration-clickup-protocol ends in -protocol
  ✅ [Check 9]: sc:iteration-plan-protocol ends in -protocol
  ✅ [Check 9]: sc:pm-protocol ends in -protocol
  ✅ [Check 9]: sc:post-release-protocol ends in -protocol
  ✅ [Check 9]: sc:pr-submit-protocol ends in -protocol
  ✅ [Check 9]: sc:reflect-protocol ends in -protocol
  ✅ [Check 9]: sc:release-pipeline-protocol ends in -protocol
  ✅ [Check 9]: sc:release-prep-protocol ends in -protocol
  ✅ [Check 9]: sc:release-protocol ends in -protocol
  ✅ [Check 9]: sc:release-split-protocol ends in -protocol
  ✅ [Check 9]: sc:release-testing-protocol ends in -protocol
  ✅ [Check 9]: sc:spec-panel-stoprule-protocol ends in -protocol
  ✅ [Check 9]: sc:swarm-wizard-protocol ends in -protocol
  ✅ [Check 9]: sc:sweep-protocol ends in -protocol
  ✅ [Check 9]: sc:task-protocol ends in -protocol
  ✅ [Check 9]: sc:troubleshoot-protocol ends in -protocol
  ✅ [Check 9]: sc:validate-tests-protocol ends in -protocol
  ✅ [Check 9]: sc:workflow-protocol ends in -protocol

=== Check 10: Workspace Suffix Blocklist ===
  ✅ [Check 10]: no *-workspace directories under .claude/skills/

=== Check 11: Contract Constant Anti-Duplication (Contract #5 + #8) ===
  ✅ [Check 11]: no contract-constant duplications

=== Checks 5/7: NEEDS DESIGN (skipped) ===
  ℹ️  Check 5 (inline protocol detection) — pending design
  ℹ️  Check 7 (activation references correct skill) — pending design

=== Summary ===
  Errors:   0
  Warnings: 5
  ✅ PASS — architecture policy compliant (5 warning(s))
Running linter...
scripts/ruff.sh check .
All checks passed!
rc=0

--- untracked file, full contents: .dev/tasks/to-do/TASK-WF-plan03DiskBudget-20261225-132520/artifacts/t2-format.log ---
$ uv run ruff format --check src/ tests/
2480 files already formatted
rc=0

--- untracked file, full contents: .dev/tasks/to-do/TASK-WF-plan03DiskBudget-20261225-132520/artifacts/t2-status.log ---
$ git status --porcelain --untracked-files=all   (lines outside .dev/ only)
 M docs/eval/retention.md
 M src/superclaude/cli/eval/disk_budget.py
 M tests/cli/eval/test_disk_budget.py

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
