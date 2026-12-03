d40480c3760b19853028ae37621104559bd62a0d
Review one task for spec compliance.

Task brief: 
## Task 2: Add contract validity checks and a flagged note in the classify flow

Depends on: Task 1

In `src/superclaude/cli/sweep/classify.py` add `NOTE_INVALID_CONTRACT` (prefix text `invalid contract:`) and a pure helper `contract_problems(contract: ContractRecord, orca: OrcaObservation | None) -> tuple[str, ...]` returning one short reason per failed check, in this order: missing keys (only when `keys_present` is not None; text lists the missing names), `worker_status` not one of `succeeded`, `partial`, `failed`, `blocked` (including an absent value), `worker_status` is `blocked` with an empty `blocked_question`, and outcome disagreement. The seven-key rule checks presence only; it never requires `blocked_question` or `reason` to be nonempty except the blocked rule above. Outcome agreement follows WC-5 in `src/superclaude/core/WORKER-CONTRACT.md`: expected Orca outcome is `failed` for `failed` and `blocked`, `succeeded` for `succeeded` and `partial`. Compare only when `orca` is not None and `orca.outcome` is `succeeded` or `failed`; no Orca row, no outcome or an unsettled outcome is never a disagreement. Exception (WC-5, `src/superclaude/core/WORKER-CONTRACT.md` line 62): `worker_status` `succeeded` with Orca outcome `failed` is allowed only when the first line of the Orca row's `body_text` (`OrcaObservation.body_text` in `src/superclaude/cli/sweep/models.py`) starts with `worker_status: succeeded; commit not made`. When `body_text` is None the outcome evidence is unavailable and no outcome flag is raised; when the marker is absent but `body_text` is present, `succeeded` with Orca `failed` is flagged. Call the helper from `classify` (the function at the seam where `notes=_unique(notes)` is applied) so that the joined contract's problems are added to the row's notes as `NOTE_INVALID_CONTRACT` followed by the reasons. The class, rule and evidence of the row do not change: `_blocked_contract`, `_rule_finished`, `_health` and `_result` behave exactly as before.

Acceptance criteria:
- `contract_problems` returns `()` for a complete contract whose status agrees with the Orca outcome, and for a contract with `keys_present=None`.
- It returns a reason for each of: one missing key, an unknown status word, blocked with an empty question, `failed` with Orca `succeeded`, `blocked` with Orca `succeeded`, and `partial` with Orca `failed`.
- `succeeded` with Orca `failed` returns `()` when the `body_text` first line starts with `worker_status: succeeded; commit not made` (WC-5) or when `body_text` is None; with `body_text` present but lacking the marker it returns an outcome reason.
- A row whose contract is valid classifies identically to before; an invalid contract keeps its class and gains the note. The existing tests in `tests/sweep/test_classify.py` pass unchanged.
- A contract with no Orca row, or with outcome `in_progress`, produces no outcome reason.

AC ids:
T2.AC1: `contract_problems` returns `()` for a complete contract whose status agrees with the Orca outcome, and for a contract with `keys_present=None`.
T2.AC2: It returns a reason for each of: one missing key, an unknown status word, blocked with an empty question, `failed` with Orca `succeeded`, `blocked` with Orca `succeeded`, and `partial` with Orca `failed`.
T2.AC3: `succeeded` with Orca `failed` returns `()` when the `body_text` first line starts with `worker_status: succeeded; commit not made` (WC-5) or when `body_text` is None; with `body_text` present but lacking the marker it returns an outcome reason.
T2.AC4: A row whose contract is valid classifies identically to before; an invalid contract keeps its class and gains the note. The existing tests in `tests/sweep/test_classify.py` pass unchanged.
T2.AC5: A contract with no Orca row, or with outcome `in_progress`, produces no outcome reason.
Global constraints: 
## Constraints

- Issue 792 scope only: add no module, no worker_done receiver, no duplicate-finish or identity-quarantine check, no PR, branch or regression field, and no new owner-maintained file.
- Keep the safeguards of `_contract` in `src/superclaude/cli/sweep/probes.py`: safe YAML load, path check, size limit, stable read and project scope.
- An unread contract (no ContractRecord, the group added by issue 1036) stays distinct from a parsed invalid one.
- Contract preservation after a worktree is gone belongs to issue 954 and is not taken on here.
- No live Orca run; the work is reader evidence, classification, report wiring and tests.
Start sha: d40480c3760b19853028ae37621104559bd62a0d
Diff against the start snapshot: 
diff --git a/src/superclaude/cli/sweep/classify.py b/src/superclaude/cli/sweep/classify.py
index 55bb3cdd0..3d1ef4a54 100644
--- a/src/superclaude/cli/sweep/classify.py
+++ b/src/superclaude/cli/sweep/classify.py
@@ -18,6 +18,7 @@ from .models import (
     PACKAGE_STATES,
     SHOW_CAP_REASON,
     TIME_BUDGET_REASON,
+    WC4_KEYS,
     Classification,
     ClassifiedRow,
     ContractRecord,
@@ -85,6 +86,9 @@ NOTE_TRANSCRIPT_UNREADABLE = "unscanned: transcript not readable"
 NOTE_CONTRACT_UNREADABLE = "unscanned: contract not readable"
 NOTE_PARTIAL = "partial: usable not yet judged"
 NOTE_NO_CONTRACT = "no contract read for this row; finished needs a parsed contract"
+# Prefix of the note a parsed contract that fails ``contract_problems`` adds to its row.
+# Must equal ``report.INVALID_CONTRACT``.
+NOTE_INVALID_CONTRACT = "invalid contract:"
 REASON_WORKTREE_UNREADABLE = "unscanned: worktree not readable"
 REASON_NOT_OBSERVABLE = (
     "report read, open PR and unmerged commits not observable"  # SPEC section 7
@@ -115,6 +119,65 @@ def _settled(orca: OrcaObservation | None) -> bool:
     return orca is not None and orca.outcome in _SETTLED_OUTCOMES
 
 
+# WC-5: the Orca outcome the worker reports for each worker_status word.
+_STATUS_OUTCOME = {
+    "succeeded": "succeeded",
+    "partial": "succeeded",
+    "failed": "failed",
+    "blocked": "failed",
+}
+# WC-5: after an authorized commit is refused or fails, the worker reports Orca ``failed``
+# with ``worker_status: succeeded`` and starts its done message with this sentence.
+_COMMIT_NOT_MADE = "worker_status: succeeded; commit not made"
+
+
+def contract_problems(
+    contract: ContractRecord, orca: OrcaObservation | None
+) -> tuple[str, ...]:
+    """What is wrong with a parsed worker contract (WC-4, WC-5); ``()`` when it is valid.
+
+    The reasons name only fixed words (a WC-4 key, a worker_status word, an Orca outcome),
+    never text copied from the contract file. A key counts as present even when its value is
+    empty. ``keys_present`` None means the record was not built by the contract reader (the
+    reader always sets it), so there is nothing to validate and the result is ``()``.
+    Outcome evidence that is unavailable (no Orca row, no settled outcome, no done message)
+    never raises a flag.
+    """
+    if contract.keys_present is None:
+        return ()
+    problems: list[str] = []
+    missing = [k for k in WC4_KEYS if k not in contract.keys_present]
+    if missing:
+        problems.append("missing keys " + ", ".join(missing))
+    status = contract.worker_status
+    if status not in _STATUS_OUTCOME:
+        problems.append("worker_status is not one of " + ", ".join(_STATUS_OUTCOME))
+        return tuple(problems)
+    if status == "blocked" and not (contract.blocked_question or "").strip():
+        problems.append("worker_status blocked with an empty blocked_question")
+    expected = _STATUS_OUTCOME[status]
+    if (
+        orca is not None
+        and orca.outcome in ("succeeded", "failed")
+        and (orca.outcome != expected)
+    ):
+        first = (
+            (orca.body_text.splitlines() or [""])[0]
+            if orca.body_text is not None
+            else None
+        )
+        commit_refused = (
+            status == "succeeded"
+            and orca.outcome == "failed"
+            and (first is None or first.startswith(_COMMIT_NOT_MADE))
+        )
+        if not commit_refused:
+            problems.append(
+                f"worker_status {status} disagrees with Orca outcome {orca.outcome}"
+            )
+    return tuple(problems)
+
+
 def _stop_codes(contract: ContractRecord) -> tuple[str, ...]:
     text = " ".join(t for t in (contract.reason, contract.blocked_question) if t)
     return tuple(dict.fromkeys(_STOP_CODE.findall(text)))
@@ -405,6 +468,11 @@ def classify(row: SessionRow, ctx: SweepContext) -> Classification:
         notes.append(NOTE_WC13)
     if row.last_activity is not None and row.last_activity > ctx.now:
         notes.append(NOTE_FUTURE)
+    problems = contract_problems(row.contract, row.orca) if row.contract else ()
+    if (
+        problems
+    ):  # a note only: the class, rule and evidence stay as the rules gave them
+        notes.append(f"{NOTE_INVALID_CONTRACT} " + "; ".join(problems))
     result = replace(result, notes=_unique(notes))
     if row.transcript_readable is False:
         result = _force_unknown(result, (NOTE_TRANSCRIPT_UNREADABLE,))

Codegraph context
index_state: fresh
checked_at: 2026-12-03T12:30:39Z
worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-792
projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-792
call codegraph only when index_state: fresh, never to widen scope
Dependents of changed symbols not in the touched set (Q2b, codegraph_callers on classify, confirmed by Grep): classify is called by classify_all in the same file and by tests under tests/sweep/ (33 callers); src/superclaude/cli/sweep/report.py reads Classification.notes only. The new note is added to a row's notes; no class, rule or evidence changes. The only existing test that failed was test_rule1_without_orca_row_declines_unless_ruling_halt, whose fixture built a blocked contract with its question in `reason` and no `blocked_question`; the task's change gives that fixture `blocked_question="q"` so its contract is valid and its asserted result is unchanged.
Delta diff from the previous reviewed tree (empty on the first review): 
diff --git a/src/superclaude/cli/sweep/classify.py b/src/superclaude/cli/sweep/classify.py
index 377e6ee2b..3d1ef4a54 100644
--- a/src/superclaude/cli/sweep/classify.py
+++ b/src/superclaude/cli/sweep/classify.py
@@ -138,15 +138,17 @@ def contract_problems(
 
     The reasons name only fixed words (a WC-4 key, a worker_status word, an Orca outcome),
     never text copied from the contract file. A key counts as present even when its value is
-    empty; ``keys_present`` None means key presence was not observed, so that check is skipped.
+    empty. ``keys_present`` None means the record was not built by the contract reader (the
+    reader always sets it), so there is nothing to validate and the result is ``()``.
     Outcome evidence that is unavailable (no Orca row, no settled outcome, no done message)
     never raises a flag.
     """
+    if contract.keys_present is None:
+        return ()
     problems: list[str] = []
-    if contract.keys_present is not None:
-        missing = [k for k in WC4_KEYS if k not in contract.keys_present]
-        if missing:
-            problems.append("missing keys " + ", ".join(missing))
+    missing = [k for k in WC4_KEYS if k not in contract.keys_present]
+    if missing:
+        problems.append("missing keys " + ", ".join(missing))
     status = contract.worker_status
     if status not in _STATUS_OUTCOME:
         problems.append("worker_status is not one of " + ", ".join(_STATUS_OUTCOME))
diff --git a/tests/sweep/test_classify.py b/tests/sweep/test_classify.py
index 49b3c087b..29b1a6825 100644
--- a/tests/sweep/test_classify.py
+++ b/tests/sweep/test_classify.py
@@ -737,10 +737,7 @@ def test_rule1_gate_policy_none_declines_and_a_wait_reaches_rule_4(now):
 
 
 def test_rule1_without_orca_row_declines_unless_ruling_halt(now):
-    plain = classify(
-        row(contract=contract("blocked", reason="q", blocked_question="q")),
-        make_ctx(now),
-    )
+    plain = classify(row(contract=contract("blocked", reason="q")), make_ctx(now))
     assert (plain.class_name, plain.notes) == (UNKNOWN, (N_NOT_OBSERVED,))
     halted = classify(
         row(contract=contract("blocked", reason="E-HALT-QA raised")), make_ctx(now)
Earlier blocking findings of this start (empty on the first review): 
F1.1 sev=blocking trigger=B1 ac=T2.AC4 at=tests/sweep/test_classify.py:740 anchor="The existing tests in `tests/sweep/test_classify.py` pass unchanged." chk=y,n,n,n family=ac4-test-edit fix=record this as a necessary deviation (the old fixture was invalid under the task's own blocked rule) first=A1 origin=new: One existing test fixture was edited, but AC4 says the existing tests pass unchanged.
Saved-probe re-check hit locations (may be empty): 
(none: the saved probe ac4-test-edit finds no hit)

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
