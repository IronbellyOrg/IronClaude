5f6d874c70c7deedb88617e2aad8112a8d255770
Review one task for spec compliance.

Task brief: ## Task 4: Carry the operation id in PendingContext and count the replay age from the id

Depends on: Task 1, Task 3

In `src/superclaude/cli/issue_watch/record.py` add the last field `operation_id: str | None = None` to `PendingContext` (line 112); the existing `**asdict(ctx)` in `mark_pending` (line 660) then carries it into the entry. In `mark_pending` (line 632) validate a non-None id with `valid_operation_id` and `ORCA_ID_PATTERN` and raise `ValueError` on a miss, and write `ctx.operation_id` always, including None. In `retry_due` (line 714) keep the order of reasons; an id whose time is more than 5 minutes after `now` returns the existing `retry_id_unusable` (that check sits in the `retry_id_unusable` step); compute the age as `now` minus the earlier of `pending_at` and `orca_id_time(operation_id)`; `retry_too_old` still fires at 24 hours or more and when `pending_at` is None. Update the docstring. Do not change `Entry`, `validate` or `SCHEMA_VERSION`: `validate` already accepts a safe id in any state (`record.py:195-236`), so a `pending` entry with an id loads. The constructors of `PendingContext` in `tests/issue_watch` (at `test_crash_injection.py:396`, `test_cycle.py:2661, 3108, 7431, 8519`, `test_dispatch.py:230`, `test_first_run.py:348`, `test_record.py:968`, `test_security_invariants.py:1226`) need no change because the field has a default.

Acceptance criteria:
T4.AC1: New tests in `tests/issue_watch/test_record.py`: `mark_pending` with a good id writes it, with a malformed id raises `ValueError`, with None leaves `operation_id` None; a hand-edited `failed` entry that holds a stale id ends with exactly the context id after `mark_pending` (normal code never leaves an id on a `failed` entry, since `fail()` sets none and `validate` needs `launches == 0`, so this test is defensive).
T4.AC2: Frozen-clock tests for `retry_due` at 24 hours minus 1 ms, exactly 24 hours, an id time 5 minutes ahead (replayable) and 5 minutes plus 1 ms ahead (`retry_id_unusable`), and an entry whose `pending_at` looks fresh but whose id time is older than 24 hours (`retry_too_old`).
T4.AC3: A store with null ids loads, saves and reloads with no id invented, and a `pending` entry holding an id survives a save and reload.
T4.AC4: `tests/issue_watch/test_record.py:2688-2723`, `tests/issue_watch/test_auto_retry_gate.py` and the full `tests/issue_watch` suite are green.
Global constraints: ## Constraints

- Scope: Component B of the source design (its Stage 3, the build), its documentation changes (section 3.7) and the written procedure for the post-build smoke. Component A (the live-test harness) and Stage 2 (the owner's ruling `build`) are already delivered: the harness and evidence are in `.dev/issues/1062/live-test/`, and the three PASS rows and the `Ruling:` line are in `docs/designs/issue-watcher-live-test.md`. No task edits those files except the additive lines of Task 10 and the record entry and heading rename of Task 11.
- `AUTO_RETRY_ALLOWED` in `src/superclaude/cli/issue_watch/launch.py` stays False and `tests/issue_watch/test_auto_retry_gate.py` stays unedited and green.
- No config key, environment switch or toggle is added. `src/superclaude/cli/issue_watch/defaults.py` is not changed, `SCHEMA_VERSION` in `record.py` stays 3, and no reason is added to the closed audit reason table (`launch_unknown` already covers every `unknown` branch).
- Module boundaries stay as `tests/issue_watch/test_module_boundaries.py` has them: `launch.py` imports only `runner` and `_ORCA_CLIS` from `superclaude.cli.install_user_setup` besides the standard library, and `record.py` imports from `predicates` only.
- Python work uses `uv run` only (`uv run pytest tests/issue_watch -q`) and `make lint`. Each task writes its failing test first and ends with the suite green, except that Task 7 states when the suite turns green.
- A client-made operation id is observed behaviour with source support, not a promised Orca contract. The plan holds the post-build smoke as the last task (Task 11), which starts only after a run approval given in chat; no other task starts a real Orca session or touches the production cron. Task 10 writes its procedure only.
- Revert units: Tasks 1 and 2 revert alone. Tasks 3 and 4 revert together. Tasks 5 to 9 are one revert unit, because reverting only the launcher would leave saved ids that were never sent and `status` would print a replay for them.
Start sha: 5f6d874c70c7deedb88617e2aad8112a8d255770
Diff against the start snapshot: diff --git a/src/superclaude/cli/issue_watch/record.py b/src/superclaude/cli/issue_watch/record.py
index db169b3be..afd165586 100644
--- a/src/superclaude/cli/issue_watch/record.py
+++ b/src/superclaude/cli/issue_watch/record.py
@@ -24,6 +24,7 @@ from superclaude.cli.issue_watch.predicates import (
     ORCA_ID_PATTERN,
     ApprovalResult,
     format_utc,
+    orca_id_time,
     parse_utc,
     valid_issue_number,
     valid_operation_id,
@@ -124,6 +125,7 @@ class PendingContext:
     launch_login: str
     launch_account_id: int
     launch_prompt: str | None = None
+    operation_id: str | None = None
 
 
 _STORE_KEYS = frozenset(
@@ -522,6 +524,9 @@ DAY_CAP_WINDOW = timedelta(hours=24)
 RETRY_MAX_AGE = timedelta(hours=24)
 """An ``unknown`` entry older than this (from ``pending_at``) is not replayed (W11)."""
 
+RETRY_ID_FUTURE_SLACK = timedelta(minutes=5)
+"""An id time further than this after ``now`` is not a real launch time."""
+
 _ORCA_ID = ORCA_ID_PATTERN
 """Alias of ``predicates.ORCA_ID_PATTERN``, kept for ``retry_due`` and the tests."""
 
@@ -634,12 +639,19 @@ def mark_pending(doc: StoreDoc, n: int, ctx: PendingContext, now: datetime) -> S
     """T-4: write ``pending`` for issue ``n`` (from no entry or ``failed``).
 
     Sets ``launches`` 1, ``consumed_at`` and ``pending_at`` to ``now`` and the
-    six ``PendingContext`` fields; ``attempts`` and ``created_at`` are kept.
+    ``PendingContext`` fields (``operation_id`` always, None included);
+    ``attempts`` and ``created_at`` are kept. A non-None ``operation_id`` must
+    match ``ORCA_ID_PATTERN``; ``ValueError`` else.
     """
     state = _state_of(doc, n)
     if state not in (None, "failed"):
         raise _refuse(n, state, "pending")
     _check_approval(ctx.approver_id, ctx.approval_event_id, ctx.approved_at)
+    if ctx.operation_id is not None and not (
+        valid_operation_id(ctx.operation_id)
+        and ORCA_ID_PATTERN.fullmatch(ctx.operation_id)
+    ):
+        raise ValueError("operation_id must be None or match the Orca id pattern")
     if not isinstance(ctx.launch_cwd, str) or not os.path.isabs(ctx.launch_cwd):
         raise ValueError("launch_cwd must be an absolute path")
     if not isinstance(ctx.launch_login, str) or not ctx.launch_login:
@@ -724,9 +736,11 @@ def retry_due(
 
     Otherwise the first failing reason, checked in this order: ``not_unknown``,
     ``retry_closed`` (``retry_at`` set), ``retry_no_id``, ``retry_id_unusable``
-    (not Orca's id format), ``retry_no_prompt``, ``retry_context_changed``
-    (``launch_cwd`` is None) and ``retry_too_old`` (``pending_at`` is None or
-    ``now - pending_at >= max_age``). Pure: no clock, no configuration.
+    (not Orca's id format, or its time is more than 5 minutes after ``now``),
+    ``retry_no_prompt``, ``retry_context_changed`` (``launch_cwd`` is None) and
+    ``retry_too_old`` (``pending_at`` is None or ``now`` minus the earlier of
+    ``pending_at`` and the id's time is ``max_age`` or more). Pure: no clock,
+    no configuration.
     """
     if entry.state != "unknown":
         return "not_unknown"
@@ -736,11 +750,14 @@ def retry_due(
         return "retry_no_id"
     if _ORCA_ID.fullmatch(entry.operation_id) is None:
         return "retry_id_unusable"
+    id_time = orca_id_time(entry.operation_id)
+    if id_time - now > RETRY_ID_FUTURE_SLACK:
+        return "retry_id_unusable"
     if entry.launch_prompt is None:
         return "retry_no_prompt"
     if entry.launch_cwd is None:
         return "retry_context_changed"
-    if entry.pending_at is None or now - entry.pending_at >= max_age:
+    if entry.pending_at is None or now - min(entry.pending_at, id_time) >= max_age:
         return "retry_too_old"
     return None
 
diff --git a/tests/issue_watch/test_record.py b/tests/issue_watch/test_record.py
index f5932c6c0..477e7a298 100644
--- a/tests/issue_watch/test_record.py
+++ b/tests/issue_watch/test_record.py
@@ -2810,6 +2810,118 @@ def test_orca_id_at_default_n_is_nine():
     assert orca_id_at(when).endswith("-" + f"{9:032x}")
 
 
+# ------------------------------- Task 4: PendingContext id and the id-time age
+
+_MS = timedelta(milliseconds=1)
+_DAY = timedelta(hours=24)
+_AHEAD = timedelta(minutes=5)
+
+
+def test_pending_context_operation_id_defaults_to_none():
+    assert CTX.operation_id is None
+    assert dataclasses.fields(PendingContext)[-1].name == "operation_id"
+
+
+def test_mark_pending_writes_a_good_operation_id():
+    ctx = dataclasses.replace(CTX, operation_id=ORCA_ID)
+    after = record.mark_pending(doc_of(), 7, ctx, NOW_B)
+    assert after.entries[7].operation_id == ORCA_ID
+    assert after.entries[7].state == "pending"
+
+
+@pytest.mark.parametrize(
+    "bad",
+    ["op-1", "1764662400000-" + "AB12" * 8, ORCA_ID + "\n", "", 5, b"x"],
+)
+def test_mark_pending_refuses_a_malformed_operation_id(bad):
+    doc = doc_of()
+    ctx = dataclasses.replace(CTX, operation_id=bad)
+    refused(lambda: record.mark_pending(doc, 7, ctx, NOW_B), doc)
+    assert doc.entries == {}
+
+
+def test_mark_pending_with_no_id_leaves_operation_id_none():
+    assert record.mark_pending(doc_of(), 7, CTX, NOW_B).entries[7].operation_id is None
+
+
+def test_mark_pending_overwrites_a_stale_id_on_a_failed_entry_with_the_context_id():
+    # Defensive: normal code never leaves an id on a failed entry.
+    stale = dataclasses.replace(doc_in("failed").entries[7], operation_id=SAVED_ID)
+    doc = record._with_entry(doc_of(), stale)
+    ctx = dataclasses.replace(CTX, operation_id=OTHER_ID)
+    assert record.mark_pending(doc, 7, ctx, NOW_B).entries[7].operation_id == OTHER_ID
+    assert record.mark_pending(doc, 7, CTX, NOW_B).entries[7].operation_id is None
+
+
+@pytest.mark.parametrize(
+    "expected, over",
+    [
+        (None, {"pending_at": RETRY_NOW - _DAY + _MS}),
+        ("retry_too_old", {"pending_at": RETRY_NOW - _DAY}),
+        # The id time is older than 24 h although pending_at looks fresh.
+        (
+            "retry_too_old",
+            {"operation_id": orca_id_at(RETRY_NOW - _DAY, 0), "pending_at": RETRY_NOW},
+        ),
+        (
+            "retry_too_old",
+            {
+                "operation_id": orca_id_at(RETRY_NOW - _DAY - _MS, 0),
+                "pending_at": RETRY_NOW,
+            },
+        ),
+        (
+            None,
+            {
+                "operation_id": orca_id_at(RETRY_NOW - _DAY + _MS, 0),
+                "pending_at": RETRY_NOW,
+            },
+        ),
+        (None, {"operation_id": orca_id_at(RETRY_NOW + _AHEAD, 0)}),
+        (
+            "retry_id_unusable",
+            {"operation_id": orca_id_at(RETRY_NOW + _AHEAD + _MS, 0)},
+        ),
+    ],
+    ids=[
+        "pending-24h-minus-1ms",
+        "pending-exactly-24h",
+        "id-exactly-24h",
+        "id-24h-plus-1ms",
+        "id-24h-minus-1ms",
+        "id-5min-ahead",
+        "id-5min-plus-1ms-ahead",
+    ],
+)
+def test_retry_due_counts_the_age_from_the_earlier_of_pending_at_and_the_id(
+    expected, over
+):
+    assert record.retry_due(retry_entry(**over), RETRY_NOW) == expected
+
+
+def test_retry_due_unusable_future_id_ranks_before_the_prompt_check():
+    entry = retry_entry(
+        operation_id=orca_id_at(RETRY_NOW + _AHEAD + _MS, 0), launch_prompt=None
+    )
+    assert record.retry_due(entry, RETRY_NOW) == "retry_id_unusable"
+
+
+def test_a_store_with_null_ids_loads_saves_and_reloads_with_no_id_invented(tmp_state):
+    doc = doc_of(entry_raw(7), STATE_RAWS["unknown"](8), failed_entry_raw(9))
+    tmp_state.save(doc)
+    loaded = tmp_state.load()
+    assert loaded.entries == doc.entries
+    assert {e.operation_id for e in loaded.entries.values()} == {None}
+
+
+def test_a_pending_entry_holding_an_id_survives_save_and_reload(tmp_state):
+    doc = doc_of(entry_raw(7, operation_id=ORCA_ID))
+    tmp_state.save(doc)
+    entry = tmp_state.load().entries[7]
+    assert entry == doc.entries[7]
+    assert (entry.state, entry.operation_id) == ("pending", ORCA_ID)
+
+
 @pytest.mark.parametrize("reason", ["retry_started", "retry_not_attempted"])
 def test_t14_closes_the_retry_allowance_and_leaves_updated_at__w11(reason):
     before = retry_doc()

Codegraph context
index_state: fresh
checked_at: 2026-12-11T18:31:23Z
worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-1062
projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-1062
call codegraph only when index_state: fresh, never to widen scope
Q2b dependents not in the diff (Grep floor, word-boundary search of src/ and tests/ for each changed symbol; files in the touched set are left out):
- symbol retry_due:
    src/superclaude/cli/issue_watch/cycle.py:1949:        needs no GitHub read: ``record.retry_due`` is None and the entry's directory
    src/superclaude/cli/issue_watch/cycle.py:1963:            if record.retry_due(e, now) is None and e.launch_cwd == here
    src/superclaude/cli/issue_watch/cycle.py:2035:            return "retry_due", None
    src/superclaude/cli/issue_watch/cycle.py:2419:            due = record.retry_due(entry, now)
    src/superclaude/cli/issue_watch/audit.py:98:    "retry_due": ("skip", 0),
    tests/issue_watch/test_cli.py:1425:    """An unknown entry that ``record.retry_due`` accepts."""
    tests/issue_watch/test_shadow_acceptance.py:196:    "retry_due",  # the dry-run decision of a replay
    tests/issue_watch/test_security_invariants.py:1370:    """Two layers: ``retry_due`` refuses the id, and a saved store holding it will not load.
    tests/issue_watch/test_security_invariants.py:1372:    Would break if ``retry_due`` stopped checking the id format (the first assertion)
    tests/issue_watch/test_security_invariants.py:1377:    assert record.retry_due(entry, world.clock.now()) == "retry_id_unusable"
    tests/issue_watch/test_security_invariants.py:1387:        # valid for the generic id pattern, so only ``retry_due`` stops these
    tests/issue_watch/test_security_invariants.py:1399:    """``retry_due`` stops an id of the wrong format or length before any replay.
    tests/issue_watch/test_security_invariants.py:1401:    Would break if ``retry_due`` stopped checking the id format: the entry would reach
    tests/issue_watch/test_security_invariants.py:1408:    assert record.retry_due(stored, world.clock.now()) == "retry_id_unusable"
    tests/issue_watch/test_cycle.py:7695:    assert record.retry_due(seeded, world.clock.now()) == "retry_no_prompt"
    tests/issue_watch/test_cycle.py:8018:    assert record.retry_due(seeded, world.clock.now()) == "retry_id_unusable"
    tests/issue_watch/test_cycle.py:8382:    assert _decisions(_lines_of(tmp_state, res)) == [(9, "retry_due")]
    tests/issue_watch/test_cycle.py:8421:    assert _decisions(_lines_of(tmp_state, res)) == [(9, "retry_due")]
    tests/issue_watch/test_audit.py:97:    "retry_due",
    tests/issue_watch/test_audit.py:180:    "retry_due": ("skip", 0),
    tests/issue_watch/test_audit.py:278:        ("retry_due", "skip", 0),
- symbol mark_pending:
    src/superclaude/cli/issue_watch/cycle.py:959:    marked: bool = False  # True while ``mark_pending`` is in the document
    src/superclaude/cli/issue_watch/cycle.py:1579:        """Undo only this issue's re-arm effects when it ends before ``mark_pending``.
    src/superclaude/cli/issue_watch/cycle.py:1763:        # cycle (Implement is only recorded once mark_pending has succeeded).
    src/superclaude/cli/issue_watch/cycle.py:1902:        self._set(record.mark_pending(self.doc, c.n, ctx, self.now()))
    tests/issue_watch/test_dispatch.py:238:    store.save(record.mark_pending(store.load(), 9, ctx, at))
    tests/issue_watch/test_first_run.py:359:    doc = record.mark_pending(store.load(), 9, ctx, at)
    tests/issue_watch/test_security_invariants.py:1236:    doc = record.mark_pending(tmp_state.load(), 9, ctx, _PENDING_AT)
    tests/issue_watch/test_cycle.py:2670:    crashed = record.mark_pending(
    tests/issue_watch/test_cycle.py:3130:        doc = record.mark_pending(doc, n, _ctx(login), at)
    tests/issue_watch/test_cycle.py:6123:# and the undo of a re-arm that ends before mark_pending.
    tests/issue_watch/test_cycle.py:6239:    assert doc.seen_status[9] == ("Implement", CYCLE_NOW)  # only after mark_pending
    tests/issue_watch/test_cycle.py:6505:# -- F-04, M-03, M-06: a skip or a stop before mark_pending --------------------
    tests/issue_watch/test_cycle.py:7441:    doc = record.mark_pending(tmp_state.load(), n, ctx, _PENDING_AT)
    tests/issue_watch/test_cycle.py:8529:    doc = record.mark_pending(tmp_state.load(), n, ctx, _PENDING_AT)
    tests/issue_watch/test_crash_injection.py:407:    doc = record.mark_pending(tmp_state.load(), ISSUE, ctx, at)
- symbol PendingContext:
    src/superclaude/cli/issue_watch/cycle.py:1892:        ctx = record.PendingContext(
    tests/issue_watch/test_dispatch.py:230:    ctx = record.PendingContext(
    tests/issue_watch/test_first_run.py:349:    ctx = record.PendingContext(
    tests/issue_watch/test_security_invariants.py:1227:    ctx = record.PendingContext(
    tests/issue_watch/test_cycle.py:2662:    ctx = record.PendingContext(
    tests/issue_watch/test_cycle.py:3108:def _ctx(login=OWN_LOGIN, account_id=OWN_ID) -> record.PendingContext:
    tests/issue_watch/test_cycle.py:3109:    return record.PendingContext(
    tests/issue_watch/test_cycle.py:7432:    ctx = record.PendingContext(
    tests/issue_watch/test_cycle.py:8520:    ctx = record.PendingContext(
    tests/issue_watch/test_crash_injection.py:397:    ctx = record.PendingContext(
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
