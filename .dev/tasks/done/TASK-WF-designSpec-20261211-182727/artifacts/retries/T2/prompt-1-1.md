253488bb4c9220a774ab701fac40c3fae97b3d07
Review one task for spec compliance.

Task brief: ## Task 2: Make mark_unknown keep a saved id and mark_spawn_error clear it

In `src/superclaude/cli/issue_watch/record.py` change `mark_unknown` (line 693): a malformed supplied id still raises `ValueError` first, as today; then, if the entry already holds an `operation_id`, that saved id is kept whatever the outcome supplies (None or a different valid id) and nothing raises on a difference; if the entry holds none, the supplied id is written as today. Change `mark_spawn_error` (line 794) so its `replace` also sets `operation_id=None`, because nothing was sent. Update both docstrings. Its one production caller of `mark_unknown` is `_launch` in `src/superclaude/cli/issue_watch/cycle.py` (line 1935), which Task 7 changes; the 11 other callers are tests, among them `_seed_unknown` in `tests/issue_watch/test_security_invariants.py:1224`, `_seed_unknown` in `tests/issue_watch/test_cycle.py:7427` and `_retry_rig` in `tests/issue_watch/test_crash_injection.py:394`, which seed a `pending` entry with no id and so still end `unknown` with the id they pass.

Acceptance criteria:
T2.AC1: New tests in `tests/issue_watch/test_record.py`: a saved id with None supplied keeps the saved id; a saved id with a different valid id supplied keeps the saved id and raises nothing; no saved id with a valid id supplied writes it; no saved id with None supplied stays None; a malformed supplied id raises `ValueError`; each case is followed by a store save and reload that returns an equal entry.
T2.AC2: A new test shows `mark_spawn_error` on a `pending` entry that holds an id ends `abandoned` with reason `spawn_error` and `operation_id` None.
T2.AC3: The existing tests `test_t6_unknown_outcome_keeps_the_operation_id_if_any__fr014` (`tests/issue_watch/test_record.py:1169`), `test_t7_spawn_error_abandons_a_pending_entry__fr013_fr014` (`:1182`) and the tests at `:2270-2290` pass unchanged, and the full `tests/issue_watch` suite is green.
Global constraints: ## Constraints

- Scope: Component B of the source design (its Stage 3, the build), its documentation changes (section 3.7) and the written procedure for the post-build smoke. Component A (the live-test harness) and Stage 2 (the owner's ruling `build`) are already delivered: the harness and evidence are in `.dev/issues/1062/live-test/`, and the three PASS rows and the `Ruling:` line are in `docs/designs/issue-watcher-live-test.md`. No task edits those files except the additive lines of Task 10 and the record entry and heading rename of Task 11.
- `AUTO_RETRY_ALLOWED` in `src/superclaude/cli/issue_watch/launch.py` stays False and `tests/issue_watch/test_auto_retry_gate.py` stays unedited and green.
- No config key, environment switch or toggle is added. `src/superclaude/cli/issue_watch/defaults.py` is not changed, `SCHEMA_VERSION` in `record.py` stays 3, and no reason is added to the closed audit reason table (`launch_unknown` already covers every `unknown` branch).
- Module boundaries stay as `tests/issue_watch/test_module_boundaries.py` has them: `launch.py` imports only `runner` and `_ORCA_CLIS` from `superclaude.cli.install_user_setup` besides the standard library, and `record.py` imports from `predicates` only.
- Python work uses `uv run` only (`uv run pytest tests/issue_watch -q`) and `make lint`. Each task writes its failing test first and ends with the suite green, except that Task 7 states when the suite turns green.
- A client-made operation id is observed behaviour with source support, not a promised Orca contract. The plan holds the post-build smoke as the last task (Task 11), which starts only after a run approval given in chat; no other task starts a real Orca session or touches the production cron. Task 10 writes its procedure only.
- Revert units: Tasks 1 and 2 revert alone. Tasks 3 and 4 revert together. Tasks 5 to 9 are one revert unit, because reverting only the launcher would leave saved ids that were never sent and `status` would print a replay for them.
Start sha: 253488bb4c9220a774ab701fac40c3fae97b3d07
Diff against the start snapshot: diff --git a/src/superclaude/cli/issue_watch/record.py b/src/superclaude/cli/issue_watch/record.py
index 3104d157b..db169b3be 100644
--- a/src/superclaude/cli/issue_watch/record.py
+++ b/src/superclaude/cli/issue_watch/record.py
@@ -694,13 +694,18 @@ def mark_launched(doc: StoreDoc, n: int, operation_id: str, now: datetime) -> St
 def mark_unknown(
     doc: StoreDoc, n: int, operation_id: str | None, now: datetime
 ) -> StoreDoc:
-    """T-6: ``pending`` to ``unknown``; keeps an ``operation_id`` if Orca gave one.
+    """T-6: ``pending`` to ``unknown``; keeps the entry's ``operation_id``.
 
     ``operation_id`` must be None or match ``OPERATION_ID_PATTERN``; anything
-    else raises ``ValueError`` (a saved store must always load again).
+    else raises ``ValueError`` (a saved store must always load again). An id
+    already saved on the entry is kept whatever is supplied (no error on a
+    difference); the supplied id is written only when the entry holds none.
     """
     if operation_id is not None and not valid_operation_id(operation_id):
         raise ValueError("operation_id must be None or match the operation-id pattern")
+    entry = doc.entries.get(n)
+    if entry is not None and entry.operation_id is not None:
+        operation_id = entry.operation_id
     return _pending_to(
         doc,
         n,
@@ -793,9 +798,18 @@ def mark_retry_outcome(
 
 
 def mark_spawn_error(doc: StoreDoc, n: int, now: datetime) -> StoreDoc:
-    """T-7: ``pending`` to ``abandoned`` ``spawn_error`` (OSError before the child)."""
+    """T-7: ``pending`` to ``abandoned`` ``spawn_error`` (OSError before the child).
+
+    Clears ``operation_id``: nothing was sent, so a saved id names no launch.
+    """
     return _pending_to(
-        doc, n, "spawn_error", now, state="abandoned", last_reason="spawn_error"
+        doc,
+        n,
+        "spawn_error",
+        now,
+        state="abandoned",
+        operation_id=None,
+        last_reason="spawn_error",
     )
 
 
diff --git a/tests/issue_watch/test_record.py b/tests/issue_watch/test_record.py
index b5f1c5d74..53de3bfae 100644
--- a/tests/issue_watch/test_record.py
+++ b/tests/issue_watch/test_record.py
@@ -2280,6 +2280,55 @@ def test_mark_unknown_keeps_none_or_a_safe_operation_id__fr015(good):
     assert ent(after).operation_id == good
 
 
+SAVED_ID = "1796995800123-0123456789abcdef0123456789abcdef"
+OTHER_ID = "1796995800456-fedcba9876543210fedcba9876543210"
+
+
+@pytest.mark.parametrize(
+    "saved, supplied, expected",
+    [
+        (SAVED_ID, None, SAVED_ID),
+        (SAVED_ID, OTHER_ID, SAVED_ID),
+        (None, SAVED_ID, SAVED_ID),
+        (None, None, None),
+    ],
+    ids=["saved-none", "saved-other", "unsaved-valid", "unsaved-none"],
+)
+def test_mark_unknown_keeps_a_saved_operation_id_and_stores_a_supplied_one_otherwise(
+    tmp_state, saved, supplied, expected
+):
+    before = doc_of(entry_raw(7, operation_id=saved))
+    after = record.mark_unknown(before, 7, supplied, NOW_B)
+    assert ent(after) == pending(
+        state="unknown",
+        operation_id=expected,
+        updated_at=NOW_B,
+        last_reason="launch_unknown",
+    )
+    tmp_state.save(after)
+    assert tmp_state.load().entries[7] == after.entries[7]
+
+
+@pytest.mark.parametrize("saved", [None, SAVED_ID])
+def test_mark_unknown_refuses_a_malformed_id_even_when_one_is_saved(saved):
+    doc = doc_of(entry_raw(7, operation_id=saved))
+    refused(lambda: record.mark_unknown(doc, 7, "op\n1", NOW_B), doc)
+
+
+def test_mark_spawn_error_clears_a_saved_operation_id(tmp_state):
+    before = doc_of(entry_raw(7, operation_id=SAVED_ID))
+    after = record.mark_spawn_error(before, 7, NOW_B)
+    assert ent(after) == pending(
+        state="abandoned",
+        operation_id=None,
+        updated_at=NOW_B,
+        last_reason="spawn_error",
+    )
+    assert before.entries[7].operation_id == SAVED_ID
+    tmp_state.save(after)
+    assert tmp_state.load().entries[7] == after.entries[7]
+
+
 @pytest.mark.parametrize("state, trigger", pairs(True, skip=("backoff",)))
 def test_every_transition_output_is_a_document_load_accepts__fr019(state, trigger):
     """A saved document must always load again, so each result must validate."""

Codegraph context
index_state: fresh
checked_at: 2026-12-11T18:31:23Z
worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-1062
projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-1062
call codegraph only when index_state: fresh, never to widen scope
Q2b dependents not in the diff (Grep floor, word-boundary search of src/ and tests/ for each changed symbol; files in the touched set are left out):
- symbol mark_unknown:
    src/superclaude/cli/issue_watch/cycle.py:1935:            self._set(record.mark_unknown(self.doc, c.n, outcome.operation_id, now))
    tests/issue_watch/test_first_run.py:359:    store.save(record.mark_unknown(doc, 9, f"{1764662400009}-{9:032x}", at))
    tests/issue_watch/test_security_invariants.py:1236:    doc = record.mark_unknown(doc, 9, _OP, _PENDING_AT)
    tests/issue_watch/test_security_invariants.py:1238:        # ``mark_unknown`` refuses some ids, so write it as a damaged store would hold it.
    tests/issue_watch/test_cycle.py:3133:            doc = record.mark_unknown(doc, n, op, at)
    tests/issue_watch/test_cycle.py:7441:    doc = record.mark_unknown(
    tests/issue_watch/test_cycle.py:8529:    doc = record.mark_unknown(doc, n, _op(n), _PENDING_AT)
    tests/issue_watch/test_crash_injection.py:407:    tmp_state.save(record.mark_unknown(doc, ISSUE, RETRY_OP, at))
- symbol mark_spawn_error:
    src/superclaude/cli/issue_watch/cycle.py:1939:        self._set(record.mark_spawn_error(self.doc, c.n, now))
    tests/issue_watch/test_cycle.py:3135:            doc = record.mark_spawn_error(doc, n, at)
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
