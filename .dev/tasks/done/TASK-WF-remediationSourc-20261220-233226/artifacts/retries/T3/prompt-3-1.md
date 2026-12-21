bca82e26825317a6d9da697e0223046a42379e5c
Review one task for spec compliance.

Task brief: ## Task 3: Add the policy label cases to tests/sweep/test_classify.py

Covers: REQ-1363001

Depends on: Task 2

In `tests/sweep/test_classify.py`, directly after `test_policy_of_is_independent_of_the_class` (line 461), add a new parametrized test, `test_policy_of_follows_the_contract_freeze_exemption`, that builds each row with the existing `row()` and `contract()` helpers and asserts `policy_of(case_row)`. Spell out every case as its own parameter with a readable id; do not loop over a list inside the test. Cases that expect None: `failed` with reason `E-NO-SOURCE`, `E-SOURCE-MISSING`, `E-LEGACY` and `E-PLAN-NOT-REVIEWED`; `blocked` with command `/sc:implement x` and reason `E-PLAN-NOT-REVIEWED`, `E-NO-SOURCE`, `E-SOURCE-MISSING` and `E-LEGACY`; `blocked` with command `/sc:implement x` and a `blocked_question` that names `E-PLAN-NOT-REVIEWED` with no reason. Cases that expect `"frozen"`: `failed` with reason `E-NO-RULING`, `E-HALT-QA` and `E-NO-TASKS`; `blocked` with command `/sc:implement x` and reason `E-NO-RULING` and `E-HALT-QA`; `failed` with reason `E-NO-SOURCE E-QA-FAIL`; `blocked` with command `/sc:implement x` and reason `E-PLAN-NOT-REVIEWED E-QA-FAIL`; `blocked` with command `/sc:implement x` and reason `E-RESUME-NEEDED` (the existing behaviour, pinned as unchanged). Leave the existing parameters at lines 453 to 455 untouched as the controls.

Acceptance criteria:
- The new test holds the cases listed above as separate parameters: nine cases that expect None and eight that expect `"frozen"` (seven that must stay frozen plus the pinned `E-RESUME-NEEDED` case), and the existing parameters at lines 453 to 455 are unchanged.
- Run against the current code (Tasks 1 and 2 applied), every case passes: `uv run pytest tests/sweep/test_classify.py -q -k test_policy_of_follows_the_contract_freeze_exemption` passes.
- No production file is edited in this task.
Global constraints: 
- Edit only `src/superclaude/cli/sweep/classify.py` and `tests/sweep/test_classify.py`. Do not edit `src/superclaude/core/WORKER-CONTRACT.md`, `src/superclaude/cli/sweep/report.py`, `contract.py`, `models.py`, anything under `src/superclaude/cli/coord_watch/` or `src/superclaude/cli/observe/`, any documentation file, or any pipeline or dispatch wiring. The `policy` value set stays `frozen` or none, so those consumers need no change.
- The exemption is narrow and compares whole tokens by equality against the four codes `E-NO-SOURCE`, `E-SOURCE-MISSING`, `E-LEGACY` and `E-PLAN-NOT-REVIEWED` (`src/superclaude/core/WORKER-CONTRACT.md`, line 355). Never match by substring. `E-NO-RULING`, `E-HALT-QA`, `E-NO-TASKS` and every other code stay frozen, and the `E-RESUME-NEEDED` behaviour does not change.
- A record that names an exempt code and a freezing code, for example `E-NO-SOURCE E-QA-FAIL`, stays frozen. A blocked `/sc:implement` record that names no code at all stays frozen (the control at `tests/sweep/test_classify.py`, line 455).
- Run Python and tests only through `uv run`. Task-owned evidence goes under `./artifacts/` in this package. The read-only probe `.dev/troubleshoot/bug-sweep-labels-refused-implement-briefs-20261220222645/artifacts/probe_policy.py` and its pre-fix output `probe_before.txt` and `probe_before_ref.txt` in the same folder already exist; do not edit them.
- The review of the finished change (post-execution reflect and the pull request reviewers) must include both files listed above.
Start sha: bca82e26825317a6d9da697e0223046a42379e5c
Diff against the start snapshot: diff --git a/tests/sweep/test_classify.py b/tests/sweep/test_classify.py
index 2d7fcce5b..9e989e9f6 100644
--- a/tests/sweep/test_classify.py
+++ b/tests/sweep/test_classify.py
@@ -462,6 +462,123 @@ def test_policy_of_is_independent_of_the_class(case_row, expected):
     assert policy_of(case_row) == expected
 
 
+IMPLEMENT = "/sc:implement x"
+
+
+@pytest.mark.parametrize(
+    "case_row, expected",
+    [
+        pytest.param(
+            row(contract=contract("failed", reason="E-NO-SOURCE")),
+            None,
+            id="failed-no-source",
+        ),
+        pytest.param(
+            row(contract=contract("failed", reason="E-SOURCE-MISSING")),
+            None,
+            id="failed-source-missing",
+        ),
+        pytest.param(
+            row(contract=contract("failed", reason="E-LEGACY")),
+            None,
+            id="failed-legacy",
+        ),
+        pytest.param(
+            row(contract=contract("failed", reason="E-PLAN-NOT-REVIEWED")),
+            None,
+            id="failed-plan-not-reviewed",
+        ),
+        pytest.param(
+            row(
+                contract=contract(
+                    "blocked", command=IMPLEMENT, reason="E-PLAN-NOT-REVIEWED"
+                )
+            ),
+            None,
+            id="blocked-implement-plan-not-reviewed",
+        ),
+        pytest.param(
+            row(contract=contract("blocked", command=IMPLEMENT, reason="E-NO-SOURCE")),
+            None,
+            id="blocked-implement-no-source",
+        ),
+        pytest.param(
+            row(
+                contract=contract(
+                    "blocked", command=IMPLEMENT, reason="E-SOURCE-MISSING"
+                )
+            ),
+            None,
+            id="blocked-implement-source-missing",
+        ),
+        pytest.param(
+            row(contract=contract("blocked", command=IMPLEMENT, reason="E-LEGACY")),
+            None,
+            id="blocked-implement-legacy",
+        ),
+        pytest.param(
+            row(
+                contract=contract(
+                    "blocked", command=IMPLEMENT, blocked_question="E-PLAN-NOT-REVIEWED"
+                )
+            ),
+            None,
+            id="blocked-implement-question-names-plan-not-reviewed",
+        ),
+        pytest.param(
+            row(contract=contract("failed", reason="E-NO-RULING")),
+            "frozen",
+            id="failed-no-ruling",
+        ),
+        pytest.param(
+            row(contract=contract("failed", reason="E-HALT-QA")),
+            "frozen",
+            id="failed-halt-qa",
+        ),
+        pytest.param(
+            row(contract=contract("failed", reason="E-NO-TASKS")),
+            "frozen",
+            id="failed-no-tasks",
+        ),
+        pytest.param(
+            row(contract=contract("blocked", command=IMPLEMENT, reason="E-NO-RULING")),
+            "frozen",
+            id="blocked-implement-no-ruling",
+        ),
+        pytest.param(
+            row(contract=contract("blocked", command=IMPLEMENT, reason="E-HALT-QA")),
+            "frozen",
+            id="blocked-implement-halt-qa",
+        ),
+        pytest.param(
+            row(contract=contract("failed", reason="E-NO-SOURCE E-QA-FAIL")),
+            "frozen",
+            id="failed-exempt-code-beside-a-freezing-code",
+        ),
+        pytest.param(
+            row(
+                contract=contract(
+                    "blocked", command=IMPLEMENT, reason="E-PLAN-NOT-REVIEWED E-QA-FAIL"
+                )
+            ),
+            "frozen",
+            id="blocked-implement-exempt-code-beside-a-freezing-code",
+        ),
+        pytest.param(
+            row(
+                contract=contract(
+                    "blocked", command=IMPLEMENT, reason="E-RESUME-NEEDED"
+                )
+            ),
+            "frozen",
+            id="blocked-implement-resume-needed-unchanged",
+        ),
+    ],
+)
+def test_policy_of_follows_the_contract_freeze_exemption(case_row, expected):
+    assert policy_of(case_row) == expected
+
+
 FULL_WORKING = dict(
     liveness_verdict="live",
     status="dispatched",

Codegraph context
index_state: fresh
checked_at: 2026-12-20T23:38:02Z
worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-1363
projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-1363
call codegraph only when index_state: fresh, never to widen scope
Task 3 adds a new test only; no production symbol changed, so Q2b lists no dependents.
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
