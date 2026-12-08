e56f9a8f5ddfb850a71b4a2885a7cd622617e2f8
Review one task for spec compliance.

Task brief: (Task 2 of the plan; AC ids T2.AC1, T2.AC2, ... in order of the Acceptance criteria list)
## Task 2: Add Implement to the three closed Status tables

Depends on: Task 1

Edit `src/superclaude/cli/issue_watch/predicates.py`: `ALLOWED_STATUSES` (line 300) becomes `("Research", "Spec", "Plan", "Implement", "Debug")`. Edit `src/superclaude/cli/issue_watch/launch.py`: `STAGE_OF_STATUS` (line 40) gets `"Implement": "implement"`, `PROMPT_PATTERN` (line 33) gets `implement` in its `--stage` alternation and the `ValueError` text of `build_claim_prompt` (line 133) names Implement. Edit `src/superclaude/cli/issue_pipeline/complete.py`: `END_STATUS` (line 55) gets `"Implement": "In review"`. Do not touch `GOVERNED_LEVELS_ALLOWED`. Update the tests that enumerate four Statuses: `tests/issue_watch/test_predicates.py` (lines 479 to 491), `tests/issue_watch/test_launch.py` (line 72), `tests/issue_pipeline/test_complete.py` (lines 157 to 165), `tests/issue_watch/test_cycle.py` (line 2779) and `tests/issue_watch/test_cli.py` (line 993).

Acceptance criteria:
- `project_check` accepts a live item at Implement; `build_claim_prompt(9, "Implement", "Full")` returns `/sc:issue --claim 9 --pipeline full --stage implement`, which fullmatches `PROMPT_PATTERN`; `launch_argv` still refuses any other prompt.
- `test_the_end_status_table_is_keyed_by_exactly_the_allowed_statuses` passes with five keys and a succeeded run at Implement moves the Status to In review.
- Callers keep working: `cycle._examine` and `cycle._revalidate` (through `project_check`), `cycle.py:1149` (`build_claim_prompt`), `cycle.py:1449` (`PROMPT_PATTERN`), `complete.complete` and `tests/commands/test_issue_command.py` (lines 131 and 152).
- `uv run pytest tests/issue_watch/test_predicates.py tests/issue_watch/test_launch.py tests/issue_pipeline/test_complete.py -q` passes.

Global constraints:
## Constraints

- Every Project write stays with the coordinator under the issue's grant row. The launched agent only writes closed files under `.dev/issues/<N>/`; it never posts, labels or edits a Project field.
- Approval, assignment, trigger-label, approval-label and edit checks (`predicates.approval_of`, `predicates.is_intended_owner`, `predicates.unchanged_since`, `cycle._revalidate`) are not weakened. A person's comment or edit after the first approval still voids it (`edited_after_approval`); a re-run then needs a new approval and the design note says so.
- The ship gate `GOVERNED_LEVELS_ALLOWED` in `src/superclaude/cli/issue_watch/launch.py` is not changed. The file holds `True` (opened 2026-11-25); the summary's `False` is out of date. Implement obeys the same gate as the other Statuses.
- A missing or ambiguous tasklist stops the run with outcome `blocked`; no task selects a tasklist by name pattern, date or guess.
- Edit only under `src/superclaude/`, `plugins/superclaude/hooks/`, `tests/` and `docs/`. The `.claude/` copies are produced by `make sync-dev`.
- Automated checks use fake `gh` and Orca runners (the `World` helper of `tests/issue_pipeline/test_complete.py`, the `gh_world` fixture of `tests/issue_watch/test_cycle.py`, the harness of `tests/hooks/test_launch_level_guard.py`); no live issue or Project is touched.
- Coverage of the issue's acceptance criteria: Implement trigger and source Statuses (Tasks 2 to 6, 8), Full from Research, Spec, Plan and Implement (Tasks 8, 9, 11, 14), Full + Submit (Tasks 8, 9), Worktree to In review (Tasks 8, 10, 14), move out of In review (Tasks 6, 12, 14), in-session go-ahead (Tasks 9, 11, 12, 14). Findings: B1 to B3 in Tasks 3 and 6; B4 in Tasks 5, 6, 11; B5 and B6 in Tasks 8, 9, 14; B7 in Task 9; B8 and B9 in Task 8; B10 in Task 12; F-01 in Tasks 9 and 14; F-02 in Tasks 8, 9 and 14; F-03 in Task 12; F-04 in Task 6; F-05 in Tasks 9 and 14; F-06 in Task 13.
Start sha: e56f9a8f5ddfb850a71b4a2885a7cd622617e2f8
Diff against the start snapshot:
diff --git a/src/superclaude/cli/issue_pipeline/complete.py b/src/superclaude/cli/issue_pipeline/complete.py
index fa7d80432..09f1bdafb 100644
--- a/src/superclaude/cli/issue_pipeline/complete.py
+++ b/src/superclaude/cli/issue_pipeline/complete.py
@@ -50,12 +50,13 @@ PAGE_CAP = 5
 
 OUTCOMES = ("succeeded", "failed", "blocked", "partial")
 
-# The end Status of each allowed Status (owner decision of 2026-11-19: all four pipelines end
-# at In review). An exception is a one-line change here.
+# The end Status of each allowed Status (owner decision of 2026-11-19: all pipelines end
+# at In review; Implement joined in issue 891). An exception is a one-line change here.
 END_STATUS: dict[str, str] = {
     "Research": "In review",
     "Spec": "In review",
     "Plan": "In review",
+    "Implement": "In review",
     "Debug": "In review",
 }
 
diff --git a/src/superclaude/cli/issue_watch/launch.py b/src/superclaude/cli/issue_watch/launch.py
index 448fb6bc2..3809d6c8a 100644
--- a/src/superclaude/cli/issue_watch/launch.py
+++ b/src/superclaude/cli/issue_watch/launch.py
@@ -33,7 +33,7 @@ MAX_ISSUE_NUMBER = 999_999_999
 PROMPT_PATTERN = re.compile(
     r"^/sc:issue --claim [1-9][0-9]{0,8}"
     r" --pipeline (?:none|worktree|full(?: --submit)?)"
-    r" --stage (?:research|spec|plan|debug)$"
+    r" --stage (?:research|spec|plan|implement|debug)$"
 )
 """Every prompt ``build_claim_prompt`` can return, and nothing else."""
 
@@ -41,6 +41,7 @@ STAGE_OF_STATUS = {
     "Research": "research",
     "Spec": "spec",
     "Plan": "plan",
+    "Implement": "implement",
     "Debug": "debug",
 }
 """The stage word the claim runs for each allowed Project Status (R23)."""
@@ -130,7 +131,7 @@ def build_claim_prompt(n: object, status: object, pipeline: object) -> str:
     if type(n) is not int or not 1 <= n <= MAX_ISSUE_NUMBER:
         raise ValueError("issue number must be an int in 1..999999999")
     if not isinstance(status, str) or status not in STAGE_OF_STATUS:
-        raise ValueError("status must be Research, Spec, Plan or Debug")
+        raise ValueError("status must be Research, Spec, Plan, Implement or Debug")
     if pipeline is not None and (
         not isinstance(pipeline, str) or pipeline not in PIPELINE_ARGS
     ):
diff --git a/src/superclaude/cli/issue_watch/predicates.py b/src/superclaude/cli/issue_watch/predicates.py
index 8b92bfe4c..780db1fae 100644
--- a/src/superclaude/cli/issue_watch/predicates.py
+++ b/src/superclaude/cli/issue_watch/predicates.py
@@ -297,7 +297,7 @@ def unchanged_since(
     return None
 
 
-ALLOWED_STATUSES: tuple[str, ...] = ("Research", "Spec", "Plan", "Debug")
+ALLOWED_STATUSES: tuple[str, ...] = ("Research", "Spec", "Plan", "Implement", "Debug")
 
 
 def project_check(items: Iterable[ProjectItem], project_id: str) -> str | None:
diff --git a/tests/issue_watch/test_cli.py b/tests/issue_watch/test_cli.py
index 1b578078b..e9150b31e 100644
--- a/tests/issue_watch/test_cli.py
+++ b/tests/issue_watch/test_cli.py
@@ -990,7 +990,7 @@ def _launched_like(n: int, state: str, reason: str, **over: object) -> Entry:
     )
 
 
-@pytest.mark.parametrize("status", ["Research", "Spec", "Plan", "Debug"])
+@pytest.mark.parametrize("status", ["Research", "Spec", "Plan", "Implement", "Debug"])
 @pytest.mark.parametrize("pipeline", [None, "Worktree", "Full", "Full Submit"])
 def test_status_retry_command_is_valid_for_each_status_and_pipeline__r23(
     config, status, pipeline
diff --git a/tests/issue_watch/test_cycle.py b/tests/issue_watch/test_cycle.py
index 7531b62e0..ced7abe83 100644
--- a/tests/issue_watch/test_cycle.py
+++ b/tests/issue_watch/test_cycle.py
@@ -2776,7 +2776,7 @@ def test_an_unreadable_issue_skips_and_the_next_one_is_still_examined__fr007_fr0
     )
 
 
-@pytest.mark.parametrize("status", ["Research", "Spec", "Plan", "Debug"])
+@pytest.mark.parametrize("status", ["Research", "Spec", "Plan", "Implement", "Debug"])
 def test_the_prompt_sent_names_the_stage_of_the_issues_status__r23(
     tmp_path, tmp_state, gh_world, status
 ):
diff --git a/tests/issue_watch/test_launch.py b/tests/issue_watch/test_launch.py
index 59921b8d9..853313527 100644
--- a/tests/issue_watch/test_launch.py
+++ b/tests/issue_watch/test_launch.py
@@ -69,7 +69,7 @@ _LEVEL_TEXT = {
 }
 
 
-@pytest.mark.parametrize("status", ["Research", "Spec", "Plan", "Debug"])
+@pytest.mark.parametrize("status", ["Research", "Spec", "Plan", "Implement", "Debug"])
 @pytest.mark.parametrize("pipeline", [None, "None", "Worktree", "Full", "Full Submit"])
 def test_r23_prompt_for_each_status_crossed_with_each_pipeline_value(status, pipeline):
     """R23: the prompt names the level and the stage, and the pattern pins it."""
diff --git a/tests/issue_watch/test_predicates.py b/tests/issue_watch/test_predicates.py
index ff8fd7dfd..6c39e84f1 100644
--- a/tests/issue_watch/test_predicates.py
+++ b/tests/issue_watch/test_predicates.py
@@ -476,9 +476,9 @@ def item(
     return ProjectItem(is_archived=archived, project_id=project_id, status_name=status)
 
 
-@pytest.mark.parametrize("status", ["Research", "Spec", "Plan", "Debug"])
+@pytest.mark.parametrize("status", ["Research", "Spec", "Plan", "Implement", "Debug"])
 def test_fr007_one_live_item_in_an_allowed_status_passes(status) -> None:
-    """R22: exactly one live item at Research, Spec, Plan or Debug passes."""
+    """R22: exactly one live item at Research, Spec, Plan, Implement or Debug passes."""
     assert project_check([item(status=status)], PROJECT_ID) is None
 
 

Codegraph context: index_state: fresh, checked_at: 2026-11-29T14:09:04Z, worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-891, projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-891. Call codegraph only when index_state: fresh, never to widen scope. Q2b: dependents listed in the Q2b section below, if any.
Q2b (Grep floor, \b<symbol>\b): dependents of ALLOWED_STATUSES, STAGE_OF_STATUS, END_STATUS, PROMPT_PATTERN outside the diff: src/superclaude/cli/issue_watch/cycle.py (1 use of PROMPT_PATTERN), tests/commands/test_issue_command.py (2 uses).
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
