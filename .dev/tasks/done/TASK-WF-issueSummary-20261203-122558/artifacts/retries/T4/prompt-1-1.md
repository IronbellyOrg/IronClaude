c2d466373f831f4dd42442441eaf41f95fedf725
Review one task for spec compliance.

Task brief: 
## Task 4: Add the table test for the validity matrix

Depends on: Task 2

In `tests/sweep/test_classify.py` add one parametrized table test `test_contract_problems_table` over `contract_problems`, using small `ContractRecord` and `OrcaObservation` builders already present in that file or `tests/sweep/conftest.py`. Rows: one good contract per status word that agrees with its Orca outcome (`succeeded` with `succeeded`, `partial` with `succeeded`, `failed` with `failed`, `blocked` with `failed`); the authorized-commit exception (`succeeded` with Orca `failed` and a `body_text` first line starting `worker_status: succeeded; commit not made`) accepted; `succeeded` with Orca `failed` and `body_text` present without the marker flagged; and one flagged row for each failure: every one of the seven keys missing in turn, an unknown status word, an absent status, blocked with an empty and with a missing question, `failed` with Orca `succeeded`, `blocked` with Orca `succeeded`, `partial` with Orca `failed`. Also include rows that must not be flagged: no Orca row, Orca outcome `in_progress`, `succeeded` with Orca `failed` and `body_text` None (outcome evidence unavailable), `keys_present=None`, and a `succeeded` contract with empty `reason` and `blocked_question` values but all seven keys present.

Acceptance criteria:
- Good and exception rows return `()`; every failure row returns at least one reason naming the failed check.
- The test fails if any of the four checks is removed from `contract_problems`, which the failure rows each exercise.
- `uv run pytest tests/sweep -q` passes in full, including the unchanged valid-classification tests.

AC ids:
T4.AC1: Good and exception rows return `()`; every failure row returns at least one reason naming the failed check.
T4.AC2: The test fails if any of the four checks is removed from `contract_problems`, which the failure rows each exercise.
T4.AC3: `uv run pytest tests/sweep -q` passes in full, including the unchanged valid-classification tests.
Global constraints: 
## Constraints

- Issue 792 scope only: add no module, no worker_done receiver, no duplicate-finish or identity-quarantine check, no PR, branch or regression field, and no new owner-maintained file.
- Keep the safeguards of `_contract` in `src/superclaude/cli/sweep/probes.py`: safe YAML load, path check, size limit, stable read and project scope.
- An unread contract (no ContractRecord, the group added by issue 1036) stays distinct from a parsed invalid one.
- Contract preservation after a worktree is gone belongs to issue 954 and is not taken on here.
- No live Orca run; the work is reader evidence, classification, report wiring and tests.
Start sha: c2d466373f831f4dd42442441eaf41f95fedf725
Diff against the start snapshot: 
diff --git a/tests/sweep/test_classify.py b/tests/sweep/test_classify.py
index 29b1a6825..c5236ac29 100644
--- a/tests/sweep/test_classify.py
+++ b/tests/sweep/test_classify.py
@@ -27,6 +27,7 @@ from superclaude.cli.sweep.classify import (
     RULES,
     classify,
     classify_all,
+    contract_problems,
     mark_shared_packages,
     package_state,
     policy_of,
@@ -37,6 +38,7 @@ from superclaude.cli.sweep.models import (
     CLASSES,
     PACKAGE_STATES,
     SAFE_VALUES,
+    WC4_KEYS,
     AskEvidence,
     ContractRecord,
     OrcaObservation,
@@ -93,6 +95,7 @@ N_TRANSCRIPT = "unscanned: transcript not readable"
 N_CONTRACT = "unscanned: contract not readable"
 N_PARTIAL = "partial: usable not yet judged"
 N_NO_CONTRACT = "no contract read for this row; finished needs a parsed contract"
+N_INVALID = "invalid contract:"
 
 UTC = timezone.utc
 HOUR = timedelta(hours=1)
@@ -750,6 +753,168 @@ def test_rule1_without_orca_row_declines_unless_ruling_halt(now):
     assert "Ruling halt E-HALT-QA; no Orca row" in halted.evidence
 
 
+# --- Contract validity (WC-4 keys, WC-5 outcome mapping) -----------------------------------
+
+ALL_KEYS = tuple(sorted(WC4_KEYS))
+COMMIT_NOT_MADE = "worker_status: succeeded; commit not made"
+
+
+def checked(status, question="q", **kw) -> ContractRecord:
+    """A contract the reader built: key presence was observed (all seven keys)."""
+    kw.setdefault("keys_present", ALL_KEYS)
+    return contract(status, blocked_question=question, **kw)
+
+
+def _missing_key_cases():
+    for key in WC4_KEYS:
+        present = tuple(sorted(set(WC4_KEYS) - {key}))
+        yield pytest.param(
+            checked("succeeded", keys_present=present),
+            None,
+            f"missing keys {key}",
+            id=f"missing-{key}",
+        )
+
+
+@pytest.mark.parametrize(
+    "cont, observed, expected",
+    [
+        # valid: each status word with the Orca outcome WC-5 maps it to
+        pytest.param(
+            checked("succeeded"), orca(outcome="succeeded"), None, id="ok-succeeded"
+        ),
+        pytest.param(
+            checked("partial"), orca(outcome="succeeded"), None, id="ok-partial"
+        ),
+        pytest.param(checked("failed"), orca(outcome="failed"), None, id="ok-failed"),
+        pytest.param(checked("blocked"), orca(outcome="failed"), None, id="ok-blocked"),
+        # all seven keys present, conditional values empty: still valid
+        pytest.param(
+            checked("succeeded", question=None, reason=None),
+            orca(outcome="succeeded"),
+            None,
+            id="ok-empty-conditional-values",
+        ),
+        # WC-5 exception: an authorized commit was refused after a succeeded run
+        pytest.param(
+            checked("succeeded"),
+            orca(outcome="failed", body_text=f"{COMMIT_NOT_MADE}: hook refused\nmore"),
+            None,
+            id="ok-commit-not-made",
+        ),
+        # evidence that is unavailable never raises a flag
+        pytest.param(checked("succeeded"), None, None, id="ok-no-orca-row"),
+        pytest.param(
+            checked("succeeded"), orca(outcome="in_progress"), None, id="ok-in-progress"
+        ),
+        pytest.param(checked("succeeded"), orca(), None, id="ok-no-outcome"),
+        pytest.param(
+            checked("succeeded"),
+            orca(outcome="failed"),
+            None,
+            id="ok-body-text-unavailable",
+        ),
+        pytest.param(
+            checked("failed"), orca(outcome="partial"), None, id="ok-orca-partial"
+        ),
+        # key presence not observed (a record not built by the reader): nothing to validate
+        pytest.param(
+            contract("running"), orca(outcome="failed"), None, id="ok-keys-not-observed"
+        ),
+        pytest.param(
+            contract("blocked"), None, None, id="ok-keys-not-observed-blocked"
+        ),
+        # flagged: a key is missing (each of the seven in turn)
+        *_missing_key_cases(),
+        # flagged: worker_status is not one of the four words
+        pytest.param(
+            checked("running"), None, "worker_status is not one of", id="bad-status"
+        ),
+        pytest.param(
+            checked(None), None, "worker_status is not one of", id="absent-status"
+        ),
+        pytest.param(
+            checked("Succeeded"), None, "worker_status is not one of", id="status-case"
+        ),
+        # flagged: blocked without a question (empty, whitespace, absent)
+        pytest.param(
+            checked("blocked", question=""),
+            None,
+            "empty blocked_question",
+            id="blocked-empty",
+        ),
+        pytest.param(
+            checked("blocked", question="  \n"),
+            None,
+            "empty blocked_question",
+            id="blocked-blank",
+        ),
+        pytest.param(
+            checked("blocked", question=None),
+            None,
+            "empty blocked_question",
+            id="blocked-absent",
+        ),
+        # flagged: the status disagrees with the settled Orca outcome
+        pytest.param(
+            checked("failed"),
+            orca(outcome="succeeded"),
+            "disagrees with Orca outcome",
+            id="failed-vs-succeeded",
+        ),
+        pytest.param(
+            checked("blocked"),
+            orca(outcome="succeeded"),
+            "disagrees with Orca outcome",
+            id="blocked-vs-succeeded",
+        ),
+        pytest.param(
+            checked("partial"),
+            orca(outcome="failed"),
+            "disagrees with Orca outcome",
+            id="partial-vs-failed",
+        ),
+        pytest.param(
+            checked("succeeded"),
+            orca(outcome="failed", body_text="worker_done: ordinary failure"),
+            "disagrees with Orca outcome",
+            id="succeeded-vs-failed-no-marker",
+        ),
+        pytest.param(
+            checked("succeeded"),
+            orca(outcome="failed", body_text=""),
+            "disagrees with Orca outcome",
+            id="succeeded-vs-failed-empty-body",
+        ),
+    ],
+)
+def test_contract_problems_table(cont, observed, expected):
+    problems = contract_problems(cont, observed)
+
+    if expected is None:
+        assert problems == ()
+    else:
+        assert problems and expected in " | ".join(problems)
+
+
+def test_an_invalid_contract_keeps_its_class_and_gains_the_note(now):
+    unobserved = classify(row(contract=contract("blocked", reason="q")), make_ctx(now))
+    invalid = classify(
+        row(contract=contract("blocked", reason="q", keys_present=ALL_KEYS)),
+        make_ctx(now),
+    )
+
+    assert (invalid.class_name, invalid.rule, invalid.evidence) == (
+        unobserved.class_name,
+        unobserved.rule,
+        unobserved.evidence,
+    )
+    assert not any(n.startswith(N_INVALID) for n in unobserved.notes)
+    assert [n for n in invalid.notes if n.startswith(N_INVALID)] == [
+        f"{N_INVALID} worker_status blocked with an empty blocked_question"
+    ]
+
+
 @pytest.mark.parametrize(
     "observed, policy, reason, why",
     [

Codegraph context
index_state: fresh
checked_at: 2026-12-03T12:30:39Z
worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-792
projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-792
call codegraph only when index_state: fresh, never to widen scope
Dependents of changed symbols not in the touched set (Q2b): the diff only adds tests and imports (contract_problems from src/superclaude/cli/sweep/classify.py, WC4_KEYS from src/superclaude/cli/sweep/models.py, both unchanged by this task). No source symbol is changed, so there are no dependents to reach. The function under test, contract_problems, is defined at src/superclaude/cli/sweep/classify.py (read it to check the table rows against the code).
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
