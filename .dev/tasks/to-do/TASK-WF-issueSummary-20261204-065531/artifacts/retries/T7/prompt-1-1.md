3974d222d8bac0b90a494daa20c0aa971eb53019
Review one task for spec compliance.

Task brief: ## Task 7: Attach a kept copy to its own row only, and keep failed, blocked and conflicting copies from finishing

Depends on: Task 5

In `src/superclaude/cli/sweep/classify.py` make four changes. In `_contract_for` (line 663) first return the contract whose `kept_dispatch` equals `orca.dispatch`, if any; in the rest of the function (the `named` match by folder, path or text, and the final `under` fallback) ignore every contract that has `kept_dispatch` set, so a kept copy of another dispatch can never be attached through a worktree or a path, and a kept copy cannot add to `len(under)` of a row that has its own original. In `_rule_finished` (line 359), for a contract with `kept_dispatch` set require `contract.kept_dispatch == orca.dispatch`, a `worker_status` of `succeeded` or `partial`, and an Orca outcome equal to `_STATUS_OUTCOME[contract.worker_status]` (so Orca `failed` with a `succeeded` copy, and Orca `partial` with any kept copy, are not finished); a kept `failed` or `blocked` copy never gives `finished`; the evidence string says `parsed kept copy <path>`. The first branch of `_rule_finished` (a guard-refused Orca body, lines 361 to 365) is unchanged: it finishes a row before the contract is read and its evidence names the guard rule. A guard-refused row has no contract, so no kept copy is read for it (src/superclaude/core/WORKER-CONTRACT.md line 327; B3). In `classify` (line 457), when a kept copy disagrees with a settled Orca outcome add the new note constant `NOTE_KEPT_CONFLICT` (text starting `conflict: kept copy`) and force the row to could not determine with `_force_unknown`, as `NOTE_INCONSISTENT` is handled; no commit-refused exemption applies to a kept copy (stricter than `contract_problems` for originals, flagged for the owner), and a kept `partial` copy with Orca `partial` is treated as such a conflict because the source is silent on it. Originals keep today's rules unchanged.

Extend `tests/sweep/test_classify.py` (its `contract(...)` helper at line 157 passes `**kw`, so `kept_dispatch=` can be passed): a kept `succeeded` copy with Orca `succeeded` is finished with the kept-copy evidence; kept `partial` with Orca `succeeded` is finished with the partial note; kept `partial` with Orca `partial` is a conflict row; kept `failed` with Orca `failed` is not finished; kept `blocked` is not finished; Orca `failed` with a kept `succeeded` copy is could not determine with `NOTE_KEPT_CONFLICT`; an Orca-settled row with no contract is not finished; an original `failed` contract with Orca `failed` is still finished; two rows in one worktree each attach only their own dispatch's kept copy; a row whose worktree is the sweep root and that has no copy of its own attaches none of the other dispatches' copies and keeps its own original; a guard-refused row with no contract is finished by the guard rule and no kept copy is read for it; a kept `blocked` copy with Orca outcome `failed` is classified `blocked_contract` (waiting) by rule 1 and is not finished (B3, NB-1); a kept `blocked` copy with Orca outcome `succeeded` is could not determine with `NOTE_KEPT_CONFLICT` (NB-1).

Acceptance criteria:
T7.AC1: Each case above passes in `uv run pytest tests/sweep/test_classify.py -q` and no existing test in that file changes.
T7.AC2: No kept copy can be attached to a row of another dispatch through `_contract_for`, and `_rule_finished` has no path that gives `finished` from a kept copy whose dispatch differs from the row's.
T7.AC3: `src/superclaude/cli/sweep/classify.py` has no code path that gives `finished` from the Orca outcome without a parsed contract, other than the existing guard-refused branch.
Global constraints: - Scope is the six items of the source: the `contract keep` command with its receipt, the `--check` gate, the ignore rule, the sweep fallback with its trust checks, the coordinator rule text, and the live check on a new Run. Not in scope: recovering the 194 contracts already lost on the measured Run (those rows stay "could not determine"), and reading removed worktrees' transcripts as a second proof.
- Route: this plan was built through `/sc:workflow` from the issue summary. The summary's own route line names `/sc:design`, and the saved issue names `/sc:workflow`; no design document exists, so every design choice is stated inside a task, and the owner decisions below are listed for confirmation.
- Reading of "the sweep writes no file": the sweep writes no file except the reports it already publishes under `.dev/sweeps/` (the report, its JSON pair, `latest.json` and the history trim), and the new fallback writes nothing. The issue's acceptance wording is literally unmeetable by any sweep run, so this is the plan's reading and is flagged for the owner.
- The sweep stays read-only apart from that publication. New string constants in `src/superclaude/cli/sweep/probes.py` must not equal any verb in `FORBIDDEN_VERBS` of `tests/sweep/test_probes_allowlist.py` (the test `test_probes_source_holds_no_write_verb_even_as_a_string` checks every string constant of the file).
- Only the coordinator writes a kept copy. The key is the dispatch id taken from Orca, never from the contract file; the Run id is also taken from Orca. No kept copy is ever written under `.dev/issues/` or `.dev/tasks/`; files a plan task writes under its own `./artifacts/` folder are plan artifacts and are not kept copies.
- Existing behaviour stays: `probes._read_contracts` keeps its positional signature (tests call it as `_read_contracts(rows, (root,), now, sources[, budget])`); a worktree-gone contract with no kept-copy folder still yields the source row `unscanned: worktree removed: contract gone`; a live original always wins over a copy; the guard-refused rule of `_rule_finished` is unchanged.
- New text in `src/superclaude/core/WORKER-CONTRACT.md` names the installed CLI (`superclaude contract keep`) and no `src/superclaude/...` path, because that file is installed into other projects. The sentence at line 292 and the guard sentence at line 293 stay byte-identical.
- Files under `.claude/` are generated copies and are never edited; edit only under `src/superclaude/`, `tests/`, `docs/memory/` if a skill writes there, and the repository root file `.gitignore`.
- Decisions this plan makes and flags for the owner: the slack between `dispatch_ended` and `kept_at` (Task 6 stops blocked until the owner states it); the reading of "writes no file" above; a kept `partial` copy with an Orca outcome of `partial` is treated as a conflict (the source is silent, Task 7); a child that was never admitted, or a discarded experiment, has no kept copy and is exempt from keep and `--check` (Task 9); and a second Orca Run for the live check, which the executor never creates and only the owner decides in chat (Task 10; src/superclaude/core/WORKER-CONTRACT.md lines 95 to 99 allow one Run per project, B2).
Start sha: 3974d222d8bac0b90a494daa20c0aa971eb53019
Diff against the start snapshot: diff --git a/src/superclaude/cli/sweep/classify.py b/src/superclaude/cli/sweep/classify.py
index 3d1ef4a54..526ae0ff6 100644
--- a/src/superclaude/cli/sweep/classify.py
+++ b/src/superclaude/cli/sweep/classify.py
@@ -77,6 +77,7 @@ NOTE_ORIGIN_RUN_NOT_CONFIRMED = "origin unknown: Run not confirmed"
 NOTE_ORIGIN_TAB_MAP = "origin unknown: tab map unreadable"
 NOTE_DUPLICATE_DISPATCH = "conflict: duplicate Dispatch rows disagree"
 NOTE_INCONSISTENT = "conflict: inconsistent observation"
+NOTE_KEPT_CONFLICT = "conflict: kept copy disagrees with the Orca outcome"
 NOTE_WC13 = "WC-13 violation, review"
 NOTE_ASK_COORDINATOR = "blocked contract under ask the coordinator; may be re-running"
 NOTE_ORCA_NOT_OBSERVED = "blocked contract; Orca state not observed"
@@ -356,6 +357,45 @@ def _rule_working(row: SessionRow, ctx: SweepContext) -> Classification | None:
     return None
 
 
+def _kept_conflict(
+    contract: ContractRecord | None, orca: OrcaObservation | None
+) -> bool:
+    """A kept copy whose status disagrees with a settled Orca outcome (issue 954).
+
+    Stricter than ``contract_problems`` for originals: no commit-refused exemption applies, and
+    a kept ``partial`` copy beside Orca ``partial`` counts too (the source is silent on it).
+    """
+    if contract is None or contract.kept_dispatch is None or not _settled(orca):
+        return False
+    assert orca is not None
+    expected = _STATUS_OUTCOME.get(contract.worker_status or "")
+    return expected is not None and orca.outcome != expected
+
+
+def _finished_by_kept_copy(
+    orca: OrcaObservation | None, contract: ContractRecord
+) -> Classification | None:
+    """Finished from a kept copy: only its own dispatch, status succeeded or partial, outcome agrees.
+
+    A kept ``failed`` or ``blocked`` copy never finishes a row, and Orca's outcome alone never does.
+    """
+    status = contract.worker_status
+    if (
+        orca is None
+        or not _settled(orca)
+        or contract.kept_dispatch != orca.dispatch
+        or status not in ("succeeded", "partial")
+        or orca.outcome != _STATUS_OUTCOME[status]
+    ):
+        return None
+    evidence = (
+        f"Orca outcome {orca.outcome}; parsed kept copy {contract.path} "
+        f"worker_status {status}"
+    )
+    notes = (NOTE_PARTIAL,) if status == "partial" else ()
+    return _classification(C_FINISHED, "finished", evidence, None, notes)
+
+
 def _rule_finished(row: SessionRow, ctx: SweepContext) -> Classification | None:
     orca, contract = row.orca, row.contract
     if orca is not None and orca.body_text is not None:
@@ -363,6 +403,8 @@ def _rule_finished(row: SessionRow, ctx: SweepContext) -> Classification | None:
         if lines and lines[0].startswith(_GUARD_REFUSED):
             evidence = f"Orca body_text first line starts with {_GUARD_REFUSED}"
             return _classification(C_FINISHED, "finished", evidence)
+    if contract is not None and contract.kept_dispatch is not None:
+        return _finished_by_kept_copy(orca, contract)
     if (
         _settled(orca)
         and orca is not None
@@ -474,6 +516,8 @@ def classify(row: SessionRow, ctx: SweepContext) -> Classification:
     ):  # a note only: the class, rule and evidence stay as the rules gave them
         notes.append(f"{NOTE_INVALID_CONTRACT} " + "; ".join(problems))
     result = replace(result, notes=_unique(notes))
+    if _kept_conflict(row.contract, row.orca):
+        result = _force_unknown(result, (NOTE_KEPT_CONFLICT,))
     if row.transcript_readable is False:
         result = _force_unknown(result, (NOTE_TRANSCRIPT_UNREADABLE,))
     return result
@@ -666,6 +710,12 @@ def _contract_for(
     all_rows: list[OrcaObservation],
 ) -> ContractRecord | None:
     """DESIGN names no key between a contract and its row; see the final report."""
+    # A kept copy belongs to exactly one dispatch. Its own comes first; every other kept copy is
+    # ignored below, so a copy can never be attached through a worktree, a path or a folder.
+    for kept in contracts:
+        if kept.kept_dispatch is not None and kept.kept_dispatch == orca.dispatch:
+            return kept
+    contracts = tuple(c for c in contracts if c.kept_dispatch is None)
     texts = [t for t in (orca.task_spec_text, orca.body_text) if t]
     # A report folder named in the text (``--report-dir <folder>``) names its contract.
     folders = {f for t in texts for f in report_folders(t, orca.worktree_path)}
diff --git a/tests/sweep/test_classify.py b/tests/sweep/test_classify.py
index c5236ac29..9aac88562 100644
--- a/tests/sweep/test_classify.py
+++ b/tests/sweep/test_classify.py
@@ -2352,3 +2352,176 @@ def test_b5_no_type_is_redeclared_from_superclaude_contracts():
         models and contracts
     )  # both sides found, so an empty intersection means something
     assert models & contracts == set()
+
+
+# --- Issue 954, Task 7: a kept copy belongs to its own row only, and only some copies finish -----------
+
+N_KEPT_CONFLICT = "conflict: kept copy disagrees with the Orca outcome"
+
+
+def kept(status: str | None, dispatch: str = "D1", **kw) -> ContractRecord:
+    path = f"/sweep-root/.dev/run-contracts/{dispatch}/return-contract.yaml"
+    return contract(status, path, kept_dispatch=dispatch, **kw)
+
+
+def settled(outcome: str, dispatch: str = "D1", **kw) -> OrcaObservation:
+    return orca(dispatch, status="completed", outcome=outcome, **kw)
+
+
+def test_kept_succeeded_with_orca_succeeded_is_finished_with_the_kept_copy_evidence(
+    now,
+):
+    cls = classify(
+        row(orca=settled("succeeded"), contract=kept("succeeded")), make_ctx(now)
+    )
+
+    assert (cls.class_name, cls.rule) == (FINISHED, "finished")
+    assert "parsed kept copy" in cls.evidence
+    assert "Orca outcome succeeded" in cls.evidence
+    assert N_KEPT_CONFLICT not in cls.notes
+
+
+def test_kept_partial_with_orca_succeeded_is_finished_with_the_partial_note(now):
+    cls = classify(
+        row(orca=settled("succeeded"), contract=kept("partial")), make_ctx(now)
+    )
+
+    assert (cls.class_name, cls.rule) == (FINISHED, "finished")
+    assert N_PARTIAL in cls.notes
+
+
+def test_kept_partial_with_orca_partial_is_a_conflict_row(now):
+    cls = classify(
+        row(orca=settled("partial"), contract=kept("partial")), make_ctx(now)
+    )
+
+    assert (cls.class_name, cls.rule) == (UNKNOWN, "fallback")
+    assert N_KEPT_CONFLICT in cls.notes
+
+
+def test_kept_failed_with_orca_failed_is_not_finished_and_not_a_conflict(now):
+    cls = classify(row(orca=settled("failed"), contract=kept("failed")), make_ctx(now))
+
+    assert cls.class_name != FINISHED
+    assert N_KEPT_CONFLICT not in cls.notes
+
+
+def test_a_kept_blocked_copy_with_orca_failed_waits_by_rule_1_and_is_not_finished(now):
+    cls = classify(row(orca=settled("failed"), contract=kept("blocked")), make_ctx(now))
+
+    assert (cls.class_name, cls.rule) == (WAITING, "blocked_contract")
+    assert N_KEPT_CONFLICT not in cls.notes
+
+
+def test_a_kept_blocked_copy_with_orca_succeeded_is_a_conflict_row(now):
+    cls = classify(
+        row(orca=settled("succeeded"), contract=kept("blocked")), make_ctx(now)
+    )
+
+    assert (cls.class_name, cls.rule) == (UNKNOWN, "fallback")
+    assert N_KEPT_CONFLICT in cls.notes
+
+
+def test_orca_failed_with_a_kept_succeeded_copy_is_could_not_determine_with_the_note(
+    now,
+):
+    # No commit-refused exemption applies to a kept copy (stricter than contract_problems).
+    cls = classify(
+        row(
+            orca=settled(
+                "failed", body_text="worker_status: succeeded; commit not made"
+            ),
+            contract=kept("succeeded"),
+        ),
+        make_ctx(now),
+    )
+
+    assert (cls.class_name, cls.rule) == (UNKNOWN, "fallback")
+    assert N_KEPT_CONFLICT in cls.notes
+
+
+def test_an_orca_settled_row_with_no_contract_is_not_finished(now):
+    cls = classify(row(orca=settled("succeeded")), make_ctx(now))
+
+    assert cls.class_name != FINISHED
+    assert N_NO_CONTRACT in cls.notes
+
+
+def test_an_original_failed_contract_with_orca_failed_is_still_finished(now):
+    cls = classify(
+        row(orca=settled("failed"), contract=contract("failed")), make_ctx(now)
+    )
+
+    assert (cls.class_name, cls.rule) == (FINISHED, "finished")
+    assert "parsed contract" in cls.evidence
+    assert "kept copy" not in cls.evidence
+
+
+def test_a_kept_copy_of_another_dispatch_never_finishes_a_row(now):
+    # _rule_finished compares the dispatch itself, whatever way the copy was attached.
+    cls = classify(
+        row(orca=settled("succeeded", "D1"), contract=kept("succeeded", "D9")),
+        make_ctx(now),
+    )
+
+    assert cls.class_name != FINISHED
+
+
+def test_a_guard_refused_row_with_no_contract_is_finished_by_the_guard_rule(now):
+    guarded = settled(
+        "failed", body_text="guard refused: no admitted contract\nmore text"
+    )
+
+    cls = classify(row(orca=guarded), make_ctx(now))
+
+    assert (cls.class_name, cls.rule) == (FINISHED, "finished")
+    assert "guard refused:" in cls.evidence
+    assert "kept copy" not in cls.evidence
+
+
+def test_two_rows_in_one_worktree_each_attach_only_their_own_kept_copy(now):
+    rows = (
+        settled("succeeded", "D1", worktree_path="/gone/wt"),
+        settled("succeeded", "D2", worktree_path="/gone/wt"),
+    )
+    copies = (kept("succeeded", "D1"), kept("succeeded", "D2"))
+
+    for order in (copies, copies[::-1]):
+        result = run(sweep_input(now, orca_rows=rows, contracts=order), make_ctx(now))
+
+        by = by_id(result)
+        assert by["orca:D1"].row.contract.kept_dispatch == "D1"
+        assert by["orca:D2"].row.contract.kept_dispatch == "D2"
+        assert by["orca:D1"].classification.class_name == FINISHED
+        assert by["orca:D2"].classification.class_name == FINISHED
+
+
+def test_a_row_with_no_copy_of_its_own_attaches_none_of_the_other_copies(now):
+    # Another dispatch's copy sits under the sweep root, which is also this row's worktree.
+    lone = settled("succeeded", "D1", worktree_path="/sweep-root")
+    other = kept("succeeded", "D2")
+
+    result = run(sweep_input(now, orca_rows=(lone,), contracts=(other,)), make_ctx(now))
+
+    only = by_id(result)["orca:D1"]
+    assert only.row.contract is None
+    assert only.classification.class_name != FINISHED
+    assert N_NO_CONTRACT in only.classification.notes
+
+
+def test_a_row_in_the_sweep_root_keeps_its_own_original_beside_other_copies(now):
+    lone = settled("succeeded", "D1", worktree_path="/sweep-root")
+    original = contract(
+        "succeeded", "/sweep-root/.dev/reports/run/return-contract.yaml"
+    )
+    other = kept("succeeded", "D2")
+
+    result = run(
+        sweep_input(now, orca_rows=(lone,), contracts=(other, original)),
+        make_ctx(now),
+    )
+
+    only = by_id(result)["orca:D1"]
+    assert only.row.contract is original
+    assert only.classification.class_name == FINISHED
+    assert "parsed contract" in only.classification.evidence


Codegraph context
index_state: fresh
checked_at: 2026-12-04T07:32:03Z
worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-954
projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-954
call codegraph only when index_state: fresh, never to widen scope
Q2b dependents not in the diff: _contract_for is called by classify_all (classify.py); _rule_finished is the "finished" rule of RULES; classify() is called by classify_all and by many tests. report.py reads the classification notes and coverage text unchanged (rendering them is Task 8). Rule order (classify.py RULES): rule 1 blocked_contract runs before rule 7 finished, so a kept blocked copy with a settled Orca outcome waits (rule 1) and is never finished; a guard-refused Orca body has no contract (src/superclaude/core/WORKER-CONTRACT.md line 327). The full tests/sweep and tests/cli/test_contract_keep.py run passes (artifact t7-tests.log).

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
