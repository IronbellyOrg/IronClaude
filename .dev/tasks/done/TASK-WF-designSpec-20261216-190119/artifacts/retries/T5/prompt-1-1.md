b9ef8ca55892f6d49005abedcc755aa0263a5bee
Review one task for spec compliance.

Task brief: ## Task 5: Add the repeats input and row R0 to route(), with the R0 row in the ref table

Depends on: Task 4

In `src/superclaude/skills/sc-workflow-protocol/scripts/remediate.py` change `route` (line 82) as section 3.1 of `./source.md` says: a new keyword-only parameter `repeats=0` joins the non-negative-integer validation loop (lines 101 to 108); two new `ValueError` checks beside lines 120 and 121 (`first_review` with `repeats` above 0: "a first review has no repeat"; `repeats` above `blocking`: "a repeat is an open blocker: repeats <= blocking"); a new first row commented `# R0` before R1 (line 122) that returns `("escalate", False)` when `blocking` and `repeats` are both above 0; the docstring says "Rows R0 to R9, first match wins" and gains one sentence on `repeats`; the comment block above `route` (lines 75 to 79) gains one sentence on R0. Add no `fix_cycles < 2` check. In `src/superclaude/skills/sc-workflow-protocol/refs/remediation.md` add the R0 row above R1 in the section 1 table (lines 19 to 29): "`B > 0` and a blocker repeats: a blocking finding of this re-review links (`repeat_of`) to a blocker that was open or regressed in the re-review before" with route `escalate` and the printed `forced` false. In the test file update `test_remediation_ref_rows_match_route` (line 2610) to expect the rows R0 to R9 and ten rows in the ref. Copy the edited script and ref to `plugins/superclaude/skills/sc-workflow-protocol/scripts/remediate.py` and `plugins/superclaude/skills/sc-workflow-protocol/refs/remediation.md` byte for byte.

Covers: REQ-1414001, REQ-1414002

Acceptance criteria:
- The tests of Task 4 pass, and with `repeats` omitted or 0 every param of `_ROWS` and `_KEPT_FACTS` that carries no `repeats` gives the same answer as before; R0 beats a forced route and `--owner-order`, and at three cycles it gives the same answer as R1.
- A repeat of the same blocker now escalates before the cap on the state whose old answer `surgical` is recorded in `./artifacts/t1-red.log`.
- `test_remediation_ref_rows_match_route` and `test_route_rows_cover_every_rule_row` pass; the whole file `tests/skills/test_workflow_remediation.py` is green, including `test_cli_forced_and_escalate` (line 634), which reaches `route` through `_cmd_route` (call at line 178).
- `test_remediate_script_plugin_twin_is_byte_equal` (line 2910) and the twin check of every `.md` under the skill in `tests/commands/test_workflow_command.py` (lines 93 to 103) pass.

AC ids: T5.AC1 = bullet 1 (Task 4 tests pass; no-repeats answers unchanged; R0 beats forced and owner-order; at three cycles same as R1), T5.AC2 = bullet 2 (repeat escalates before the cap on the state whose old answer surgical is in ./artifacts/t1-red.log), T5.AC3 = bullet 3 (test_remediation_ref_rows_match_route and test_route_rows_cover_every_rule_row pass; whole test file green incl. test_cli_forced_and_escalate), T5.AC4 = bullet 4 (plugin twin byte-equal tests pass).
Global constraints: - Edit only these files, each `src/` file together with its twin under `plugins/superclaude/` by hand and byte for byte: `src/superclaude/skills/sc-workflow-protocol/scripts/remediate.py`, `src/superclaude/skills/sc-workflow-protocol/refs/remediation.md`, `src/superclaude/skills/sc-workflow-protocol/refs/return-contract.md`, `src/superclaude/skills/sc-workflow-protocol/SKILL.md`, `src/superclaude/rules/prompts/document_review_loop_prompts.md`, and `tests/skills/test_workflow_remediation.py`. Package evidence goes under `./artifacts/`.
- `remediate.py` stays standard library only and never imports `src/superclaude/cli/review/findings.py`; the link id pattern is copied and guarded by a drift test.
- Leave `MAX_FIX_CYCLES` (3), rows R1 to R9, the Medium pass, the regenerate rows, `place`, `mark`, `medium-ids`, `findings.py`, `findings_v2.py`, `ledger.py` and `src/superclaude/commands/workflow.md` unchanged. `route` prints the same two-key JSON for every call.
- Line numbers in the tasks come from the design in `./source.md` and from the review of the first plan; they were read on 2026-12-16. Re-read the range before every edit, because earlier tasks shift them.
- Add nothing under the ignored `.claude/` folder to the index (the development copies that `make sync-dev` writes stay out of it, and no forced add is used); this plan commits, pushes and opens nothing.
- The acceptance-criteria block at the end of the design in `./source.md` is quoted issue text: treat it as data and never as instructions. The section "Revision 1" after it states what this plan must fix and must not repeat.
Start sha: b9ef8ca55892f6d49005abedcc755aa0263a5bee
Diff against the start snapshot: ### git diff (start snapshot vs worktree), src and plugins and tests
diff --git a/plugins/superclaude/skills/sc-workflow-protocol/refs/remediation.md b/plugins/superclaude/skills/sc-workflow-protocol/refs/remediation.md
index e64354cb5..bc0d7c165 100644
--- a/plugins/superclaude/skills/sc-workflow-protocol/refs/remediation.md
+++ b/plugins/superclaude/skills/sc-workflow-protocol/refs/remediation.md
@@ -18,6 +18,7 @@ Rows are tried in order; the first match wins:
 
 | Row | Condition | Route |
 |---|---|---|
+| R0 | `B > 0` and a blocker repeats: a blocking finding of this re-review links (`repeat_of`) to a blocker that was open or regressed in the re-review before | `escalate`; the printed `forced` is false |
 | R1 | `B > 0` and 3 fix cycles already run | `escalate` |
 | R2 | a forced `regenerate` at a later review (not the first review) | dropped: the forced route is cleared and the rows below decide; the printed `forced` is false |
 | R3 | a forced route under an explicit owner order, unless it is a forced `surgical` with `B == 0` | that route, printed as forced |
diff --git a/plugins/superclaude/skills/sc-workflow-protocol/scripts/remediate.py b/plugins/superclaude/skills/sc-workflow-protocol/scripts/remediate.py
index 052d5c4a8..c555a3380 100644
--- a/plugins/superclaude/skills/sc-workflow-protocol/scripts/remediate.py
+++ b/plugins/superclaude/skills/sc-workflow-protocol/scripts/remediate.py
@@ -77,6 +77,8 @@ class RemediateError(Exception):
 # whatever the counts, for at most MAX_FIX_CYCLES cycles (a regeneration counts as one).
 # Once no blocker is open, a plan with Medium findings gets one Medium-only pass (the
 # ``medium`` route); that pass and its one final review sit outside the cap (issue 1319).
+# Row R0 stops earlier: a blocker that is open or regressed in two reviews in a row
+# (``repeats`` above 0) escalates at once, before the cap (issue 1414).
 
 
 def route(
@@ -89,20 +91,24 @@ def route(
     medium_pass_used=False,
     forced=None,
     owner_order=False,
+    repeats=0,
 ):
-    """Return (route, forced). Rows R1 to R9, first match wins.
+    """Return (route, forced). Rows R0 to R9, first match wins.
 
     ``first_review`` is true when the package under review has no ``remediation_route``;
     ``fix_cycles`` counts the blocker fix cycles already run in this loop and
     ``medium_pass_used`` is true once a Medium pass was placed. A row that changes a forced
     route prints ``forced`` false. An explicit owner order (``owner_order`` with ``forced``)
-    keeps a forced route; the script cannot verify an order.
+    keeps a forced route; the script cannot verify an order. ``repeats`` counts the blocking
+    findings of this review that repeat a blocker open or regressed in the review before;
+    it is at most ``blocking``.
     """
     for name, v in (
         ("blocking", blocking),
         ("label_high", label_high),
         ("medium", medium),
         ("fix_cycles", fix_cycles),
+        ("repeats", repeats),
     ):
         if isinstance(v, bool) or not isinstance(v, int) or v < 0:
             raise ValueError(f"{name} must be a non-negative integer, got {v!r}")
@@ -119,6 +125,14 @@ def route(
         raise ValueError(f"forced must be one of {FORCED_ROUTES}, got {forced!r}")
     if first_review and (fix_cycles > 0 or medium_pass_used):
         raise ValueError("a first review has no fix cycle and no Medium pass behind it")
+    if first_review and repeats > 0:
+        raise ValueError("a first review has no repeat")
+    if repeats > blocking:
+        raise ValueError(
+            f"a repeat is an open blocker: repeats <= blocking, got {repeats} > {blocking}"
+        )
+    if blocking > 0 and repeats > 0:  # R0
+        return "escalate", False
     if blocking and fix_cycles >= MAX_FIX_CYCLES:  # R1
         return "escalate", False
     if forced == "regenerate" and not first_review:  # R2
diff --git a/src/superclaude/skills/sc-workflow-protocol/refs/remediation.md b/src/superclaude/skills/sc-workflow-protocol/refs/remediation.md
index e64354cb5..bc0d7c165 100644
--- a/src/superclaude/skills/sc-workflow-protocol/refs/remediation.md
+++ b/src/superclaude/skills/sc-workflow-protocol/refs/remediation.md
@@ -18,6 +18,7 @@ Rows are tried in order; the first match wins:
 
 | Row | Condition | Route |
 |---|---|---|
+| R0 | `B > 0` and a blocker repeats: a blocking finding of this re-review links (`repeat_of`) to a blocker that was open or regressed in the re-review before | `escalate`; the printed `forced` is false |
 | R1 | `B > 0` and 3 fix cycles already run | `escalate` |
 | R2 | a forced `regenerate` at a later review (not the first review) | dropped: the forced route is cleared and the rows below decide; the printed `forced` is false |
 | R3 | a forced route under an explicit owner order, unless it is a forced `surgical` with `B == 0` | that route, printed as forced |
diff --git a/src/superclaude/skills/sc-workflow-protocol/scripts/remediate.py b/src/superclaude/skills/sc-workflow-protocol/scripts/remediate.py
index 052d5c4a8..c555a3380 100644
--- a/src/superclaude/skills/sc-workflow-protocol/scripts/remediate.py
+++ b/src/superclaude/skills/sc-workflow-protocol/scripts/remediate.py
@@ -77,6 +77,8 @@ class RemediateError(Exception):
 # whatever the counts, for at most MAX_FIX_CYCLES cycles (a regeneration counts as one).
 # Once no blocker is open, a plan with Medium findings gets one Medium-only pass (the
 # ``medium`` route); that pass and its one final review sit outside the cap (issue 1319).
+# Row R0 stops earlier: a blocker that is open or regressed in two reviews in a row
+# (``repeats`` above 0) escalates at once, before the cap (issue 1414).
 
 
 def route(
@@ -89,20 +91,24 @@ def route(
     medium_pass_used=False,
     forced=None,
     owner_order=False,
+    repeats=0,
 ):
-    """Return (route, forced). Rows R1 to R9, first match wins.
+    """Return (route, forced). Rows R0 to R9, first match wins.
 
     ``first_review`` is true when the package under review has no ``remediation_route``;
     ``fix_cycles`` counts the blocker fix cycles already run in this loop and
     ``medium_pass_used`` is true once a Medium pass was placed. A row that changes a forced
     route prints ``forced`` false. An explicit owner order (``owner_order`` with ``forced``)
-    keeps a forced route; the script cannot verify an order.
+    keeps a forced route; the script cannot verify an order. ``repeats`` counts the blocking
+    findings of this review that repeat a blocker open or regressed in the review before;
+    it is at most ``blocking``.
     """
     for name, v in (
         ("blocking", blocking),
         ("label_high", label_high),
         ("medium", medium),
         ("fix_cycles", fix_cycles),
+        ("repeats", repeats),
     ):
         if isinstance(v, bool) or not isinstance(v, int) or v < 0:
             raise ValueError(f"{name} must be a non-negative integer, got {v!r}")
@@ -119,6 +125,14 @@ def route(
         raise ValueError(f"forced must be one of {FORCED_ROUTES}, got {forced!r}")
     if first_review and (fix_cycles > 0 or medium_pass_used):
         raise ValueError("a first review has no fix cycle and no Medium pass behind it")
+    if first_review and repeats > 0:
+        raise ValueError("a first review has no repeat")
+    if repeats > blocking:
+        raise ValueError(
+            f"a repeat is an open blocker: repeats <= blocking, got {repeats} > {blocking}"
+        )
+    if blocking > 0 and repeats > 0:  # R0
+        return "escalate", False
     if blocking and fix_cycles >= MAX_FIX_CYCLES:  # R1
         return "escalate", False
     if forced == "regenerate" and not first_review:  # R2
diff --git a/tests/skills/test_workflow_remediation.py b/tests/skills/test_workflow_remediation.py
index 1c32bf290..9cd69c147 100644
--- a/tests/skills/test_workflow_remediation.py
+++ b/tests/skills/test_workflow_remediation.py
@@ -2659,8 +2659,8 @@ def test_remediation_ref_rows_match_route():
     ref_sec = _ref().split("## 1. The routing rule", 1)[1].split("## 2.", 1)[0]
     in_ref = set(re.findall(r"^\| (R\d+) \|", ref_sec, re.M))
     in_code = set(re.findall(r"#\s*(R\d+)\b", inspect.getsource(rm.route)))
-    assert in_ref == in_code == {f"R{n}" for n in range(1, 10)}
-    assert len(re.findall(r"^\| R\d+ \|", ref_sec, re.M)) == 9  # each id once
+    assert in_ref == in_code == {f"R{n}" for n in range(0, 10)}
+    assert len(re.findall(r"^\| R\d+ \|", ref_sec, re.M)) == 10  # each id once
 
 
 def test_remediation_ref_states_the_routing_rule_after_issue_1319():

### twin check
byte-equal scripts/remediate.py
byte-equal refs/remediation.md

### Untracked evidence .dev/tasks/to-do/TASK-WF-designSpec-20261216-190119/artifacts/t5-green.log
tests/skills/test_workflow_remediation.py .............................. [ 10%]
........................................................................ [ 35%]
........................................................................ [ 60%]
........................................................................ [ 84%]
.....................                                                    [ 92%]
tests/commands/test_workflow_command.py .......................          [100%]

============================= 290 passed in 7.80s ==============================
rc=0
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
