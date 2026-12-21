2562e4b45d4a8572685678a539f1d1a6fc83c849
Review one task for spec compliance.

Task brief: ## Task 4: Add the rule 4 waiting explanation cases to tests/sweep/test_classify.py

Covers: REQ-1363001

Depends on: Task 1

In `tests/sweep/test_classify.py`, directly after `test_resume_needed_alone_is_not_a_frozen_plan` (line 444), add two tests built the same way as that test (a `row()` with a `failed` `contract()` and no Orca row, classified with `make_ctx(now)`). The first, parametrized over `E-NO-SOURCE`, `E-SOURCE-MISSING`, `E-LEGACY` and `E-PLAN-NOT-REVIEWED`, asserts that `classify(...)` returns class `UNKNOWN` and not rule `waiting_signal` kind `b`, so the "frozen plan: contract worker_status failed with STOP code" explanation is gone. The second, parametrized over `E-NO-RULING`, `E-HALT-QA` and `E-NO-SOURCE E-QA-FAIL`, asserts the row is still `WAITING` with rule `waiting_signal` and waiting kind `b` and that its evidence starts with "frozen plan". The existing `test_rule_4_waiting_b` case at line 425 stays as it is.

Acceptance criteria:
- The first new test covers the four exempt codes and the second covers the three codes that must stay frozen, each as a separate parameter.
- Name the two new tests `test_rule_4_does_not_explain_a_refusal_as_a_frozen_plan` and `test_rule_4_still_explains_a_freezing_code_as_a_frozen_plan`; `uv run pytest tests/sweep/test_classify.py -q -k "rule_4 or resume_needed"` passes.
- No production file is edited in this task.
Global constraints: 
- Edit only `src/superclaude/cli/sweep/classify.py` and `tests/sweep/test_classify.py`. Do not edit `src/superclaude/core/WORKER-CONTRACT.md`, `src/superclaude/cli/sweep/report.py`, `contract.py`, `models.py`, anything under `src/superclaude/cli/coord_watch/` or `src/superclaude/cli/observe/`, any documentation file, or any pipeline or dispatch wiring. The `policy` value set stays `frozen` or none, so those consumers need no change.
- The exemption is narrow and compares whole tokens by equality against the four codes `E-NO-SOURCE`, `E-SOURCE-MISSING`, `E-LEGACY` and `E-PLAN-NOT-REVIEWED` (`src/superclaude/core/WORKER-CONTRACT.md`, line 355). Never match by substring. `E-NO-RULING`, `E-HALT-QA`, `E-NO-TASKS` and every other code stay frozen, and the `E-RESUME-NEEDED` behaviour does not change.
- A record that names an exempt code and a freezing code, for example `E-NO-SOURCE E-QA-FAIL`, stays frozen. A blocked `/sc:implement` record that names no code at all stays frozen (the control at `tests/sweep/test_classify.py`, line 455).
- Run Python and tests only through `uv run`. Task-owned evidence goes under `./artifacts/` in this package. The read-only probe `.dev/troubleshoot/bug-sweep-labels-refused-implement-briefs-20261220222645/artifacts/probe_policy.py` and its pre-fix output `probe_before.txt` and `probe_before_ref.txt` in the same folder already exist; do not edit them.
- The review of the finished change (post-execution reflect and the pull request reviewers) must include both files listed above.
Start sha: 2562e4b45d4a8572685678a539f1d1a6fc83c849
Diff against the start snapshot: diff --git a/tests/sweep/test_classify.py b/tests/sweep/test_classify.py
index 9e989e9f6..5930b90a2 100644
--- a/tests/sweep/test_classify.py
+++ b/tests/sweep/test_classify.py
@@ -447,6 +447,41 @@ def test_resume_needed_alone_is_not_a_frozen_plan(now):
     assert policy_of(failed) is None
 
 
+@pytest.mark.parametrize(
+    "code",
+    [
+        pytest.param("E-NO-SOURCE", id="no-source"),
+        pytest.param("E-SOURCE-MISSING", id="source-missing"),
+        pytest.param("E-LEGACY", id="legacy"),
+        pytest.param("E-PLAN-NOT-REVIEWED", id="plan-not-reviewed"),
+    ],
+)
+def test_rule_4_does_not_explain_a_refusal_as_a_frozen_plan(now, code):
+    refused = row(contract=contract("failed", reason=code))
+    cls = classify(refused, make_ctx(now))
+    assert cls.class_name == UNKNOWN
+    assert not (cls.rule == "waiting_signal" and cls.waiting_kind == "b")
+
+
+@pytest.mark.parametrize(
+    "reason",
+    [
+        pytest.param("E-NO-RULING", id="no-ruling"),
+        pytest.param("E-HALT-QA", id="halt-qa"),
+        pytest.param("E-NO-SOURCE E-QA-FAIL", id="exempt-code-beside-a-freezing-code"),
+    ],
+)
+def test_rule_4_still_explains_a_freezing_code_as_a_frozen_plan(now, reason):
+    frozen = row(contract=contract("failed", reason=reason))
+    cls = classify(frozen, make_ctx(now))
+    assert (cls.rule, cls.class_name, cls.waiting_kind) == (
+        "waiting_signal",
+        WAITING,
+        "b",
+    )
+    assert cls.evidence.startswith("frozen plan")
+
+
 @pytest.mark.parametrize(
     "case_row, expected",
     [

Codegraph context
index_state: fresh
checked_at: 2026-12-20T23:38:02Z
worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-1363
projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-1363
call codegraph only when index_state: fresh, never to widen scope
Task 4 adds new tests only; no production symbol changed, so Q2b lists no dependents.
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
