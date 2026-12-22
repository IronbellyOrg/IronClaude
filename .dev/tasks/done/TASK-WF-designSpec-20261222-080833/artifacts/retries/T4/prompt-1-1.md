36ed3b410bb96b56c5f5efa8e330fb39e7d64723
Review one task for spec compliance.

Task brief: ## Task 4: Accept the regraded status without making it a standing blocker

Covers: REQ-1454001, REQ-1454005

Source section: `./source.md` section 4.3 and 4.4 (rule 4). File: `src/superclaude/skills/sc-workflow-protocol/scripts/remediate.py`; tests in `tests/skills/test_workflow_remediation.py`.

Change `_PRIOR_STATUSES` (line 1320) to `("resolved", "open", "regressed", "regraded")`. Extract the prior-line check V10 from `repeat_count` (lines 1383-1393) into a function `_check_prior_lines(priors, review_label)` that refuses with `E-REMEDIATE-REPEAT` when a prior line lacks a prior id or has a status outside the four, with a message that keeps the prefix `prior line needs a prior id and status` (pinned by `tests/skills/test_workflow_remediation.py:3296`) and ends `resolved, open, regressed or regraded`; `repeat_count` calls it. In `repeat_count` the `standing` loop (lines 1400-1408) counts only `open` and `regressed` as standing, so a `regraded` prior needs no `repeat_of` link; the coverage and "names nothing" checks (lines 1413-1436) still apply to a `regraded` id. The signature of `repeat_count` does not change; its only caller is `_cmd_route` (line 180). `_PRIOR_STATUSES` reaches `repeat_count` and `_cmd_route` only. Leave `src/superclaude/cli/review/findings.py` untouched (its `PRIOR_STATUSES` stays three). Copy `remediate.py` to its plugin twin.

Tests: `test_repeat_count_accepts_regraded_prior_and_does_not_make_it_standing` (a card with prior `{"prior": "F1", "status": "regraded"}` and no `repeat_of` link gives `(0, [])` and no refusal) and `test_prior_status_lists_differ_only_by_regraded` (asserts `rm._PRIOR_STATUSES == findings.PRIOR_STATUSES + ("regraded",)` with `findings` imported from `superclaude.cli.review.findings`). Existing repeat tests (`test_cli_route_same_blocker_escalates_with_review`, `test_cli_route_repeat_*`) stay green.

Acceptance criteria:
- Both new tests pass; the first fails on the unchanged file because V10 refuses the status.
- A prior line with a status outside the four still raises `E-REMEDIATE-REPEAT`, and `findings.py` is byte-identical to its state before the task.
- Every existing `repeat_count` and `_cmd_route` test passes; the twin test for `remediate.py` passes.
- Start state: none, launch path unchanged: src/superclaude/skills/sc-workflow-protocol/scripts/remediate.py:1320

AC ids (source order):
T4.AC1: Both new tests pass; the first fails on the unchanged file because V10 refuses the status.
T4.AC2: A prior line with a status outside the four still raises `E-REMEDIATE-REPEAT`, and `findings.py` is byte-identical to its state before the task.
T4.AC3: Every existing `repeat_count` and `_cmd_route` test passes; the twin test for `remediate.py` passes.
T4.AC4: Start state: none, launch path unchanged: src/superclaude/skills/sc-workflow-protocol/scripts/remediate.py:1320
Global constraints: ## Constraints
- Keep the owner's stop of 2026-12-14 exactly as it is: route row R0, `mark --review-fail` writing `review_verdict: FAIL`, the gate refusal and the `/sc:implement` refusal. The proposal to replace the stop with a handoff (Option 3B in `./source.md` section 5) is an open owner decision (D-1) that Task 7 records in `refs/remediation.md`; no task builds it. No task changes `route`, `_gate_package` or `gate` in `remediate.py`.
- Keep the blocking categories Decision, Missing and Safety, the cap of 3 fix cycles and `contract_version: "1.1"`. A `Blocking (Safety):` finding is never regraded or downgraded. No key is added to any `return-contract.yaml`.
- `./source.md` section "Revision 1" wins over the earlier sections of that file where they differ: it fixes the state where route row R1 decides alone (Task 6), the front-matter `slug:` line in `changed_sections` (Task 1), the final-review brief (Task 8) and the Safety lookup (Task 5).
- Edit product files only under `src/superclaude/`, `plugins/superclaude/` and `tests/`. Anything under `.claude/` is a generated mirror: never edit it by hand and never stage it. Evidence a task owns goes under `./artifacts/` of this package.
- Every task that edits a file of `src/superclaude/skills/sc-workflow-protocol/` (or `managed-workspace.md`, the shared review prompt) copies the changed file byte for byte to its twin under `plugins/superclaude/` in the same task, because byte-equality tests (`tests/skills/test_workflow_remediation.py` near lines 2974 and 3630, `tests/commands/test_workflow_command.py` near lines 84 and 93) fail on any difference. `src/superclaude/agents/reflect-reviewer.md` has no plugin twin and none is created.
- Files outside the issue's allowed paths (the workflow skill folder and the three test files `tests/skills/test_workflow_remediation.py`, `tests/skills/test_plan_gate.py`, `tests/agents/test_workflow_reviser_readonly.py`) are: the plugin twins, `src/superclaude/templates/workflow/00_mdtm_template_simple_task.md`, and everything in Phase 5 and Task 14. Decision D-3 of `./source.md` is given by the owner's approval of this plan: the approval request names D-3 and waits for the owner's own go. Without that go, stop before Task 1 and report: every skill-folder edit needs its plugin twin, and the twin tests fail without it.
- Word-for-word texts that tasks insert are in `./artifacts/required-texts.md`, sections T-R1 to T-R7. Insert them unchanged.
- Open owner decisions that stay open and are not decided by any task: D-1 replace the stop with a handoff; D-2 accept that a rule-2 finding takes a Medium pass and a final review, so "passes with notes" is not delivered as worded; D-4 the narrower after-merge definition; D-5 a separate sweep issue for the stale "cap of 2 fix cycles" line (the line is left alone; it is pinned verbatim in 14 files). Two consequences of D-2 are stated here for the owner: a `regraded` prior is not standing, so a blocker that already repeated is not stopped by row R0; and a regraded blocker whose route prints `none` (the Medium pass already used, or `--medium` 0) is only listed under `unresolved`, not repaired.
- Full test runs: run `make test` once, alone, in the background, wait on that process with a bounded wait, and keep only its summary line and its failure lines under `./artifacts/` (never the whole verbose log). Fix a red gate by fixing the environment first: `make sync-dev`, `uv sync --extra dev`, and `chmod 755` on scripts that git records as 755. A failure that remains is shown to fail identically on a clean checkout of `origin/integration` and is named in the evidence file.
- The recorded first-review runs named in `./source.md` section 7 call live models and are not run by this plan; Task 14 creates their suite files and the coordinator runs them.
- Run every Python command with `uv run`.
Start sha: 36ed3b410bb96b56c5f5efa8e330fb39e7d64723
Diff against the start snapshot: diff --git a/plugins/superclaude/skills/sc-workflow-protocol/scripts/remediate.py b/plugins/superclaude/skills/sc-workflow-protocol/scripts/remediate.py
index f7beded61..c52e5f434 100644
--- a/plugins/superclaude/skills/sc-workflow-protocol/scripts/remediate.py
+++ b/plugins/superclaude/skills/sc-workflow-protocol/scripts/remediate.py
@@ -1418,7 +1418,26 @@ def _check_current_card(
     return finds, priors
 
 
-_PRIOR_STATUSES = ("resolved", "open", "regressed")
+# ``regraded`` is the one status this script adds to the shared reader's three
+# (``superclaude.cli.review.findings.PRIOR_STATUSES``): a Simple plan's re-review may demote a
+# prior blocker whose only defect is test method; a test pins the difference.
+_PRIOR_STATUSES = ("resolved", "open", "regressed", "regraded")
+
+
+def _check_prior_lines(priors, review_label):
+    """V10: every prior line needs a prior id and one of the four statuses."""
+    for n, obj in priors:
+        pid = obj.get("prior")
+        if (
+            not isinstance(pid, str)
+            or not pid
+            or obj.get("status") not in _PRIOR_STATUSES
+        ):
+            _fail(
+                "E-REMEDIATE-REPEAT",
+                f"{review_label} line {n}: prior line needs a prior id and status "
+                "resolved, open, regressed or regraded",
+            )
 
 
 def _structured(text):
@@ -1481,17 +1500,7 @@ def repeat_count(
     def refuse(msg):
         _fail("E-REMEDIATE-REPEAT", msg)
 
-    for n, obj in priors:  # V10: the prior lines the shared checker would accept
-        pid = obj.get("prior")
-        if (
-            not isinstance(pid, str)
-            or not pid
-            or obj.get("status") not in _PRIOR_STATUSES
-        ):
-            refuse(
-                f"{review_label} line {n}: prior line needs a prior id and status "
-                "resolved, open or regressed"
-            )
+    _check_prior_lines(priors, review_label)  # V10
     links = [
         (obj.get("id"), obj["repeat_of"].split(":", 1)[1])
         for _, obj in finds
@@ -1500,7 +1509,7 @@ def repeat_count(
     linked = {x for _, x in links}
     standing = {}
     for _, obj in priors:
-        if obj["status"] != "resolved":
+        if obj["status"] in ("open", "regressed"):  # resolved and regraded stand for nothing
             standing[obj["prior"]] = obj["status"]
             if obj["prior"] not in linked:
                 refuse(
diff --git a/src/superclaude/skills/sc-workflow-protocol/scripts/remediate.py b/src/superclaude/skills/sc-workflow-protocol/scripts/remediate.py
index f7beded61..c52e5f434 100644
--- a/src/superclaude/skills/sc-workflow-protocol/scripts/remediate.py
+++ b/src/superclaude/skills/sc-workflow-protocol/scripts/remediate.py
@@ -1418,7 +1418,26 @@ def _check_current_card(
     return finds, priors
 
 
-_PRIOR_STATUSES = ("resolved", "open", "regressed")
+# ``regraded`` is the one status this script adds to the shared reader's three
+# (``superclaude.cli.review.findings.PRIOR_STATUSES``): a Simple plan's re-review may demote a
+# prior blocker whose only defect is test method; a test pins the difference.
+_PRIOR_STATUSES = ("resolved", "open", "regressed", "regraded")
+
+
+def _check_prior_lines(priors, review_label):
+    """V10: every prior line needs a prior id and one of the four statuses."""
+    for n, obj in priors:
+        pid = obj.get("prior")
+        if (
+            not isinstance(pid, str)
+            or not pid
+            or obj.get("status") not in _PRIOR_STATUSES
+        ):
+            _fail(
+                "E-REMEDIATE-REPEAT",
+                f"{review_label} line {n}: prior line needs a prior id and status "
+                "resolved, open, regressed or regraded",
+            )
 
 
 def _structured(text):
@@ -1481,17 +1500,7 @@ def repeat_count(
     def refuse(msg):
         _fail("E-REMEDIATE-REPEAT", msg)
 
-    for n, obj in priors:  # V10: the prior lines the shared checker would accept
-        pid = obj.get("prior")
-        if (
-            not isinstance(pid, str)
-            or not pid
-            or obj.get("status") not in _PRIOR_STATUSES
-        ):
-            refuse(
-                f"{review_label} line {n}: prior line needs a prior id and status "
-                "resolved, open or regressed"
-            )
+    _check_prior_lines(priors, review_label)  # V10
     links = [
         (obj.get("id"), obj["repeat_of"].split(":", 1)[1])
         for _, obj in finds
@@ -1500,7 +1509,7 @@ def repeat_count(
     linked = {x for _, x in links}
     standing = {}
     for _, obj in priors:
-        if obj["status"] != "resolved":
+        if obj["status"] in ("open", "regressed"):  # resolved and regraded stand for nothing
             standing[obj["prior"]] = obj["status"]
             if obj["prior"] not in linked:
                 refuse(
diff --git a/tests/skills/test_workflow_remediation.py b/tests/skills/test_workflow_remediation.py
index c07fcfb49..6d945b4d3 100644
--- a/tests/skills/test_workflow_remediation.py
+++ b/tests/skills/test_workflow_remediation.py
@@ -3446,6 +3446,26 @@ def test_repeat_prior_line_with_a_bad_status_is_refused():
         )
 
 
+def test_repeat_count_accepts_regraded_prior_and_does_not_make_it_standing():
+    # a regraded prior needs no repeat_of link and is neither open nor regressed
+    before = _card([_fl("F1")])
+    review = _card([_fl("F2"), _pl("F1", "regraded")])
+    assert _count(review, before) == (0, [])
+    # a status outside the four is still refused, and the message names regraded
+    _refused_count(
+        _card([_fl("F2"), _pl("F1", "maybe")]),
+        before,
+        f"REVIEW.md line {_FIRST_LINE + 1}: prior line needs a prior id and status "
+        "resolved, open, regressed or regraded",
+    )
+
+
+def test_prior_status_lists_differ_only_by_regraded():
+    from superclaude.cli.review import findings
+
+    assert rm._PRIOR_STATUSES == findings.PRIOR_STATUSES + ("regraded",)
+
+
 def test_repeat_link_missing_for_an_open_prior_is_refused():
     _refused_count(
         _card([_fl("F2"), _pl("F1")]),

Codegraph context
index_state: fresh
checked_at: 2026-12-22T14:58:42Z
worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-1454
projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-1454
call codegraph only when index_state: fresh, never to widen scope
Q2b dependents (Grep and Read floor plus codegraph; context only):
- repeat_count (remediate.py): one production caller, _cmd_route (its signature and return value are unchanged). The inline V10 loop became a call to the new _check_prior_lines with the same message prefix; only the closing words of the message now name regraded.
- _PRIOR_STATUSES is read only by _check_prior_lines and the standing loop of repeat_count; no other module imports it. findings.py (superclaude.cli.review.findings) is untouched and keeps its three statuses PRIOR_STATUSES; a test pins that the two lists differ only by regraded.
- The standing loop now skips a regraded prior (neither open nor regressed), so a regraded prior needs no repeat_of link.
- Plugin twin plugins/superclaude/skills/sc-workflow-protocol/scripts/remediate.py is byte-equal.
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
