f9ba365c0bde1d8dbe62cc9632af37222a9f677e
Review one task for spec compliance.

Task brief: ## Task 6: Make `approval_of` and `implement_mover_check` snapshot-only and move every production caller

Depends on: Task 1

Edit `src/superclaude/cli/issue_watch/predicates.py`, `src/superclaude/cli/issue_watch/cycle.py`, `src/superclaude/cli/issue_pipeline/claim_status.py`, `tests/issue_watch/test_predicates.py` and `tests/issue_watch/test_github.py`. Source sections: 4.1, DD-4, DD-5, FR-003, FR-004, FR-006, FR-007, part 3 (R2-03, R2-05); T-VERDICT.

- `predicates.py`: add `approver_source: str | None = None` and `approver_detail: str | None = None` as trailing defaulted fields of `ApprovalResult` (about lines 182-189) and an optional `detail` parameter to `_not_approved` (about line 207). `approval_of` (about lines 241-293) takes `snapshot: ApproverSnapshot` in place of `approvers` and `excluded_ids` (both removed); the `actor_type == "User"`, login present and no `[bot]` suffix checks stay, and the membership and exclusion tests at about lines 274-282 become one `verdict` call; a denial returns `_not_approved("not_approved", detail=<verdict reason>)`; an accepted result carries `approver_source` and `approver_detail` `allowed`. Add `MoverResult(reason: str | None, verdict: Verdict | None)` and `implement_mover(events, project_id, snapshot) -> MoverResult` with today's conditions (about lines 394-405: project id present, a newest Status event of that project, status `Implement`, not automated, `actor_type == "User"`) and the membership test replaced by `verdict` on the actor id, which also replaces the old `actor_id > 0` test (so a `None` or Boolean id is a denial with verdict `invalid_actor`, never a `TypeError`, and exclusion now applies). `implement_mover_check(events, project_id, snapshot)` stays as a thin wrapper that returns `implement_mover(...).reason`.
- Move all five production call sites in this same task, each passing a roles-off snapshot built with `ApproverSnapshot.static(...)`: in `cycle.py`, `_Cycle.run` stores `self.snapshot = predicates.ApproverSnapshot.static(self.approvers, cfg.approval_excluded_ids)` right after `validate_setup(...)` (about lines 740-748), and `_approve` (about line 978), `_revalidate` (about line 1261), `_approval_still_binds` (about line 1344) and `_rearm` (about line 1086) pass `snapshot=self.snapshot` and drop their `approvers=` and `excluded_ids=` arguments; in `claim_status.py` the call at about lines 129-137 passes `snapshot=predicates.ApproverSnapshot.static(inputs.approvers, inputs.excluded_ids)`. No keyword `approvers` or `excluded_ids` is left on either function and there is no transitional form.
- Tests: change the `decide()` helper in `tests/issue_watch/test_predicates.py` (about line 91) to pass `snapshot=ApproverSnapshot.static({APPROVER_ID})`; update its direct callers (about lines 103 and 232), the mover matrix (about lines 776-783), the exclusion cases (about lines 113-119) and the call in `tests/issue_watch/test_github.py` (about lines 1538 and 1572).

Acceptance criteria (AC ids added by the orchestrator, in source order):
T6.AC1: Every existing test of `approval_of` and the mover matrix (`test_implement_mover_check_matrix__i891`) passes through the new form with the same expected results.
T6.AC2: New tests: `approval_of(snapshot=...)` approves a role-only actor in a snapshot built with `role_state="ok"` and `role_ids={12}`; denies an excluded static id with `reason == "not_approved"` and `approver_detail == "excluded"`.
T6.AC3: `implement_mover` with a snapshot whose `excluded_ids` holds the mover returns `reason == "implement_mover_unauthorized"` and a verdict with reason `excluded`; the same through `_rearm` in `tests/issue_watch/test_cycle.py` (an excluded id that moves an issue to Implement is now refused). A mover event with actor id `None`, `True`, `0` and `-5` (built directly, as typed input) is refused with verdict `invalid_actor` and no exception.
T6.AC4: `approval_of` and `implement_mover_check` called with the old keywords or without a snapshot raise `TypeError`; `grep -rn "excluded_ids=" src/superclaude/cli/issue_watch src/superclaude/cli/issue_pipeline` finds no keyword passed to either function.
T6.AC5: The whole of `tests/issue_watch` and `tests/issue_pipeline` passes.
Global constraints: ## Constraints

- The owner decisions in part 1 of the source are binding over everything in parts 2 and 3. Launch account: no (denied through its role by default; hand-listing in the approvers file or the optional key `approval_launch_account_allowed` are the opt-ins). Land 753 before issue 900: yes. Read roles once per cycle and once per verb run: yes. Keep the approvers file as an extra allow-list beside the role rule: yes (the stricter rule is follow-up issue 1138, not built here). Re-check stored plan approvals at release: NO, so FR-021, `release.py`, the `release-worker` options, the reason `approval-actor-not-allowed` and test T-REL are out of scope and no task may touch `src/superclaude/cli/issue_pipeline/release.py`. An approvers file with no ids is valid when `approver_roles` is `on`: yes. No follow-up issue is filed for the accepted gap of that answer 5.
- Part 3 of the source (revision 1) records why the first plan failed its review and wins over parts 1 and 2 where they differ, except for the owner decisions. This plan implements each of its five blocking fixes: the closed role-read kind table (Task 5), the header path for the wait (Tasks 4 and 5), the FR-024 verb keys (Tasks 7 and 8), the invalid-id parity rows (Tasks 6 and 14) and the roster warning on `status` (Task 10).
- No task makes a live GitHub call with a real token. The one read-only collaborator listing was run on 2026-12-03 with the owner's go (`.dev/issues/753/owner-decisions.md`, "Second answers"). Its result: the list read works with the host's `gh` credential (gate U-3 confirmed for that credential only); each row has `id`, `type`, `role_name` and a `permissions` hash with `admin`, `maintain`, `pull`, `push`, `triage` (U-2 observed once on one organization repository); the `permission=maintain` read also returned the admin (U-1: "maintain and above" observed once, so both reads stay); the core rate limit is 5000 per hour (U-7). Still UNVERIFIED: a personal repository (U-4), large rosters (U-8, U-9), the per-user endpoint (U-5), propagation delay (U-6) and gate U-10, whether `gh api --include` combined with `--jq` prints the header block before the filtered body. Every test uses `FakeRunner` scripts from `tests/issue_watch/conftest.py` and fixtures under `tests/issue_watch/fixtures/_assumed_shape/`.
- The import-graph test `tests/issue_watch/test_module_boundaries.py` must pass unchanged: `predicates.py` imports no sibling module, `github.py` imports only `runner` and `predicates`, and no new module is created in `src/superclaude/cli/issue_watch/` or `src/superclaude/cli/issue_pipeline/`.
- With `approver_roles` absent or `"off"` the watcher and the verbs give today's answers, with exactly these additions: the Implement re-arm check now honours `approval_excluded_ids` (FR-004), decision lines carry the detail keys, `status` gains one key, and verb outputs gain additive keys. No new file, cache or state key holds role data (NFR-006); the existing first-run report and the audit log may carry the lines `roster_report` returns and closed words, and nothing else is stored.
- Every task leaves `uv run pytest tests/issue_watch tests/issue_pipeline -q` and `make lint` passing. Use UV for every Python command. Do not edit anything under `.claude/`.
- The watcher cycle class is `_Cycle` in `src/superclaude/cli/issue_watch/cycle.py` (the design text says `Cycle`); `_Cand` is a plain dataclass there. Line numbers below were read at design time and can drift by a few lines: locate by symbol name.
- Requirement ids (FR, AC, NFR, INV, U) are those of the merged requirements named in the source. Closed word sets used by several tasks: verdict reason `allowed`, `invalid_actor`, `excluded`, `launch_account`, `roles_unreadable`, `not_member`; verdict source `role`, `static`, `none`; role state `off`, `ok`, `unreadable`, `rate_limited`; role read kind `rate_limited`, `incomplete`, `non_json`, `gh_timeout`, `budget_exhausted`, `auth_failed`, `failed`, `cannot_list`; role rule `off`, `on`.
Start sha: f9ba365c0bde1d8dbe62cc9632af37222a9f677e
Diff against the start snapshot: (reviewed tree d6c238074a2980ea682a9fabb792c06d5252dd1b; touched files: src/superclaude/cli/issue_pipeline/claim_status.py, src/superclaude/cli/issue_watch/cycle.py, src/superclaude/cli/issue_watch/predicates.py, tests/issue_watch/test_cycle.py, tests/issue_watch/test_github.py, tests/issue_watch/test_predicates.py)
diff --git a/src/superclaude/cli/issue_pipeline/claim_status.py b/src/superclaude/cli/issue_pipeline/claim_status.py
index 7d8acde7f..e84afae5e 100644
--- a/src/superclaude/cli/issue_pipeline/claim_status.py
+++ b/src/superclaude/cli/issue_pipeline/claim_status.py
@@ -131,9 +131,10 @@ def claim_status(
         labels_now=labels_now,
         trigger_label=inputs.trigger_label,
         approval_label=inputs.approval_label,
-        approvers=inputs.approvers,
+        snapshot=predicates.ApproverSnapshot.static(
+            inputs.approvers, inputs.excluded_ids
+        ),
         store_created_at=inputs.store_created_at,
-        excluded_ids=inputs.excluded_ids,
     )
     owned, _ = predicates.is_intended_owner(snap.assignees, login)
     edited = "n/a"
diff --git a/src/superclaude/cli/issue_watch/cycle.py b/src/superclaude/cli/issue_watch/cycle.py
index 35dbe7a1e..b80b6a93e 100644
--- a/src/superclaude/cli/issue_watch/cycle.py
+++ b/src/superclaude/cli/issue_watch/cycle.py
@@ -644,6 +644,9 @@ class _Cycle:
         self.login: str | None = None
         self.account_id: int | None = None
         self.approvers: frozenset[int] = frozenset()
+        self.snapshot = predicates.ApproverSnapshot.static(
+            (), deps.config.approval_excluded_ids
+        )
         self.doc: StoreDoc | None = None
         self.dirty = False
         self.stop_reason: str | None = None
@@ -781,6 +784,9 @@ class _Cycle:
                 raise _Stop("not_enabled")
             try:
                 self.approvers = validate_setup(deps.config)
+                self.snapshot = predicates.ApproverSnapshot.static(
+                    self.approvers, deps.config.approval_excluded_ids
+                )
             except ConfigError as exc:
                 raise _Stop(exc.reason) from None
         except _Stop as stop:
@@ -1026,9 +1032,8 @@ class _Cycle:
             ),
             trigger_label=cfg.trigger_label,
             approval_label=cfg.approval_label,
-            approvers=self.approvers,
+            snapshot=self.snapshot,
             store_created_at=self.doc.created_at,
-            excluded_ids=cfg.approval_excluded_ids,
         )
         if not result.approved:
             raise _Skip(fallback or result.reason or "not_approved")
@@ -1123,7 +1128,7 @@ class _Cycle:
         why = predicates.implement_mover_check(
             status_events,  # type: ignore[arg-type]
             cfg.project_id,
-            self.approvers,
+            self.snapshot,
         )
         if why is not None:
             raise _Skip(why)
@@ -1300,9 +1305,8 @@ class _Cycle:
             labels_now=snap.labels,
             trigger_label=cfg.trigger_label,
             approval_label=cfg.approval_label,
-            approvers=self.approvers,
+            snapshot=self.snapshot,
             store_created_at=self.doc.created_at,
-            excluded_ids=cfg.approval_excluded_ids,
         )
         # A voided approval, or a newer approval event (edits are not re-read), fails.
         if (
@@ -1383,9 +1387,8 @@ class _Cycle:
             labels_now=labels_now,
             trigger_label=cfg.trigger_label,
             approval_label=cfg.approval_label,
-            approvers=self.approvers,
+            snapshot=self.snapshot,
             store_created_at=self.doc.created_at,
-            excluded_ids=cfg.approval_excluded_ids,
         )
         if (
             not again.approved
diff --git a/src/superclaude/cli/issue_watch/predicates.py b/src/superclaude/cli/issue_watch/predicates.py
index f41b5f5c8..624f5e30c 100644
--- a/src/superclaude/cli/issue_watch/predicates.py
+++ b/src/superclaude/cli/issue_watch/predicates.py
@@ -187,6 +187,8 @@ class ApprovalResult:
     approver_id: int | None
     approval_event_id: int | None
     approved_at: datetime | None
+    approver_source: str | None = None
+    approver_detail: str | None = None
 
 
 VERDICT_REASONS = frozenset(
@@ -295,8 +297,8 @@ def is_intended_owner(
     return False, "assigned_other"
 
 
-def _not_approved(reason: str) -> ApprovalResult:
-    return ApprovalResult(False, reason, None, None, None)
+def _not_approved(reason: str, detail: str | None = None) -> ApprovalResult:
+    return ApprovalResult(False, reason, None, None, None, None, detail)
 
 
 def _second(value: datetime) -> datetime:
@@ -335,15 +337,14 @@ def approval_of(
     labels_now: Collection[str],
     trigger_label: str,
     approval_label: str,
-    approvers: Collection[int],
+    snapshot: ApproverSnapshot,
     store_created_at: datetime,
-    excluded_ids: Collection[int] = (),
 ) -> ApprovalResult:
     """Apply spec Section 3 "Approved by a human" checks (a) to (e).
 
     ``events`` must be the complete event history; absent evidence never
-    counts as positive. An approval whose actor is in ``excluded_ids`` is no
-    approval (R33: the owner's way to exclude the launch account).
+    counts as positive. Who may approve is decided by ``verdict`` over
+    ``snapshot`` (an excluded actor is no approval, R33).
     """
     ordered = sorted(events, key=lambda e: (e.created_at, e.id))
     appr_on = [e for e in ordered if e.event == "labeled" and e.label == approval_label]
@@ -366,11 +367,11 @@ def approval_of(
         approval.actor_type != "User"
         or approval.actor_login is None
         or approval.actor_login.endswith("[bot]")
-        or type(approval.actor_id) is not int
-        or approval.actor_id not in approvers
-        or approval.actor_id in excluded_ids
     ):
         return _not_approved("not_approved")
+    who = verdict(snapshot, approval.actor_id)
+    if not who.allowed:
+        return _not_approved("not_approved", detail=who.reason)
     # OQ-38: no trigger `labeled` event means check (c) cannot pass; this also
     # covers an absent trigger label (absent evidence never counts as positive).
     if not trig_on:
@@ -380,7 +381,13 @@ def approval_of(
     if approval.created_at <= store_created_at:
         return _not_approved("approval_before_init")
     return ApprovalResult(
-        True, None, approval.actor_id, approval.id, approval.created_at
+        True,
+        None,
+        approval.actor_id,
+        approval.id,
+        approval.created_at,
+        who.source,
+        who.reason,
     )
 
 
@@ -470,30 +477,44 @@ IMPLEMENT_MOVER_UNAUTHORIZED = "implement_mover_unauthorized"
 """Skip reason of a re-arm whose Status mover is not an authorized person (issue 891)."""
 
 
-def implement_mover_check(
-    events: Iterable[StatusEvent], project_id: str, approvers: Collection[int]
-) -> str | None:
-    """None when the move that re-arms an issue was an approver's, else the reason.
+@dataclass(frozen=True)
+class MoverResult:
+    """Outcome of ``implement_mover``; ``verdict`` is set once the actor was judged."""
+
+    reason: str | None
+    verdict: Verdict | None
+
+
+def implement_mover(
+    events: Iterable[StatusEvent], project_id: str, snapshot: ApproverSnapshot
+) -> MoverResult:
+    """Judge the move that re-arms an issue; ``reason`` is None when an approver made it.
 
     Only the Status changes of the configured Project count. The newest of them by
     ``created_at`` decides (a later position in ``events`` wins a tie), and the move
     is authorized only when it is to ``Implement``, was not automated, and its actor
-    is a ``User`` with a ``databaseId`` on the approver allow-list. No event for the
-    Project, a newest event that is not a move to Implement, a bot, a deleted actor,
-    an automated move and a non-approver all give ``implement_mover_unauthorized``.
+    is a ``User`` that ``verdict`` allows. No event for the Project, a newest event
+    that is not a move to Implement, a bot, a deleted actor, an automated move, an
+    excluded actor and a non-approver all give ``implement_mover_unauthorized``.
     """
     newest = _newest_project_status_event(events, project_id)
     if (
-        project_id
-        and newest is not None
-        and newest.status == "Implement"
-        and not newest.automated
-        and newest.actor_type == "User"
-        and newest.actor_id > 0
-        and newest.actor_id in approvers
+        not project_id
+        or newest is None
+        or newest.status != "Implement"
+        or newest.automated
+        or newest.actor_type != "User"
     ):
-        return None
-    return IMPLEMENT_MOVER_UNAUTHORIZED
+        return MoverResult(IMPLEMENT_MOVER_UNAUTHORIZED, None)
+    who = verdict(snapshot, newest.actor_id)
+    return MoverResult(None if who.allowed else IMPLEMENT_MOVER_UNAUTHORIZED, who)
+
+
+def implement_mover_check(
+    events: Iterable[StatusEvent], project_id: str, snapshot: ApproverSnapshot
+) -> str | None:
+    """None when the move that re-arms an issue was an approver's, else the reason."""
+    return implement_mover(events, project_id, snapshot).reason
 
 
 def _newest_project_status_event(
diff --git a/tests/issue_watch/test_cycle.py b/tests/issue_watch/test_cycle.py
index 21fe76d11..fc7ee9294 100644
--- a/tests/issue_watch/test_cycle.py
+++ b/tests/issue_watch/test_cycle.py
@@ -5907,6 +5907,33 @@ def test_a_move_not_made_by_an_approver_ends_implement_mover_unauthorized_and_le
     assert tmp_state.load().rearmed == {}
 
 
+def test_an_excluded_id_that_moves_the_issue_to_implement_is_refused__t_verdict(
+    tmp_path, tmp_state, gh_world
+):
+    """FR-004: the mover is on the approvers file but excluded, so it does not re-arm."""
+    config = make_config(tmp_path, approval_excluded_ids=frozenset({APPROVER_ID}))
+    world = gh_world(config=config)
+    other = 4242  # approves the issue; the excluded APPROVER_ID is the Status mover
+    approvers = config.approvers_file
+    approvers.write_text(f"{APPROVER_ID}\n{other}\n", encoding="utf-8")
+    approvers.chmod(0o600)
+    world.issue(
+        9,
+        items=[{"status": "Implement", "pipeline": "Worktree"}],
+        markers=[_mark(_T_MARK)],
+        events=_ev(world, approver=other),
+    )
+    seeded = _claimed_run(tmp_state)
+    before = tmp_state.load()
+    res, deps = _run(tmp_path, tmp_state, world)
+    assert _decisions(_lines_of(tmp_state, res)) == [
+        (9, "implement_mover_unauthorized")
+    ]
+    assert deps.launcher.calls == []
+    _untouched(tmp_state, seeded, before)
+    assert tmp_state.load().rearmed == {}
+
+
 def test_an_unreadable_status_events_read_ends_events_unreadable_and_a_later_cycle_launches__i891(
     tmp_path, tmp_state, gh_world
 ):
diff --git a/tests/issue_watch/test_github.py b/tests/issue_watch/test_github.py
index 50b428015..2db87f659 100644
--- a/tests/issue_watch/test_github.py
+++ b/tests/issue_watch/test_github.py
@@ -22,6 +22,7 @@ from superclaude.cli.issue_watch.predicates import (
     CLAIM_MARKER,
     ROLE_READ_KINDS,
     ApproverPolicy,
+    ApproverSnapshot,
     CommentEdit,
     DiscoveredIssue,
     EditEvidence,
@@ -1577,7 +1578,7 @@ def test_events_reads_the_rest_events_fixture__fr005_fr006(fake_runner) -> None:
         labels_now=("trigger-label", "approval-label"),
         trigger_label="trigger-label",
         approval_label="approval-label",
-        approvers={2002},
+        snapshot=ApproverSnapshot.static({2002}),
         store_created_at=utc(2025, 12, 31, 0, 0, 0),
     )
     assert (verdict.approved, verdict.reason) == (False, "not_approved")
diff --git a/tests/issue_watch/test_predicates.py b/tests/issue_watch/test_predicates.py
index afb12cb32..a0de27110 100644
--- a/tests/issue_watch/test_predicates.py
+++ b/tests/issue_watch/test_predicates.py
@@ -30,6 +30,7 @@ from superclaude.cli.issue_watch.predicates import (
     eligibility_order,
     format_utc,
     implement_move_newer,
+    implement_mover,
     implement_mover_check,
     implement_source_check,
     is_intended_owner,
@@ -99,7 +100,7 @@ def decide(events, *, labels_now=(TRIGGER, APPROVAL), store_created_at=T0):
         labels_now=labels_now,
         trigger_label=TRIGGER,
         approval_label=APPROVAL,
-        approvers={APPROVER_ID},
+        snapshot=ApproverSnapshot.static({APPROVER_ID}),
         store_created_at=store_created_at,
     )
 
@@ -111,16 +112,71 @@ def test_r33_an_approval_by_an_excluded_id_is_not_approved() -> None:
         labels_now=(TRIGGER, APPROVAL),
         trigger_label=TRIGGER,
         approval_label=APPROVAL,
-        approvers={APPROVER_ID, OUTSIDER_ID},
         store_created_at=T0,
     )
-    excluded = approval_of(events, excluded_ids={APPROVER_ID}, **common)
+    both = {APPROVER_ID, OUTSIDER_ID}
+    excluded = approval_of(
+        events, snapshot=ApproverSnapshot.static(both, {APPROVER_ID}), **common
+    )
     assert_skipped(excluded, "not_approved")
+    assert excluded.approver_detail == "excluded"
     # The same event by another approver passes, and an empty exclusion changes nothing.
     other = [trigger_on(), approval_on(actor_id=OUTSIDER_ID)]
-    assert approval_of(other, excluded_ids={APPROVER_ID}, **common).approved is True
-    assert approval_of(events, **common).approved is True
-    assert approval_of(events, excluded_ids=(), **common).approved is True
+    assert (
+        approval_of(
+            other, snapshot=ApproverSnapshot.static(both, {APPROVER_ID}), **common
+        ).approved
+        is True
+    )
+    assert (
+        approval_of(events, snapshot=ApproverSnapshot.static(both), **common).approved
+        is True
+    )
+    assert (
+        approval_of(
+            events, snapshot=ApproverSnapshot.static(both, ()), **common
+        ).approved
+        is True
+    )
+
+
+def test_approval_of_approves_a_role_only_actor_from_the_snapshot() -> None:
+    """A role holder with an ok role read approves; the result names the source."""
+    snap = ApproverSnapshot(
+        ApproverPolicy("o/r", frozenset(), frozenset(), frozenset(), "on"),
+        role_ids=frozenset({12}),
+        role_state="ok",
+    )
+    result = approval_of(
+        [trigger_on(), approval_on(actor_id=12)],
+        labels_now=(TRIGGER, APPROVAL),
+        trigger_label=TRIGGER,
+        approval_label=APPROVAL,
+        snapshot=snap,
+        store_created_at=T0,
+    )
+    assert result.approved is True
+    assert (result.approver_source, result.approver_detail) == ("role", "allowed")
+
+
+def test_approval_of_and_mover_refuse_the_old_keywords() -> None:
+    """Both functions are snapshot-only: the old keywords and a missing snapshot raise."""
+    kw = dict(
+        labels_now=(TRIGGER, APPROVAL),
+        trigger_label=TRIGGER,
+        approval_label=APPROVAL,
+        store_created_at=T0,
+    )
+    with pytest.raises(TypeError):
+        approval_of([], approvers={1}, **kw)  # type: ignore[call-arg]
+    with pytest.raises(TypeError):
+        approval_of([], **kw)  # type: ignore[call-arg]
+    with pytest.raises(TypeError):
+        implement_mover_check([], PROJECT)  # type: ignore[call-arg]
+    with pytest.raises(TypeError):
+        implement_mover_check([], PROJECT, approvers={1})  # type: ignore[call-arg]
+    with pytest.raises(TypeError):
+        implement_mover_check([], PROJECT, excluded_ids={1})  # type: ignore[call-arg]
 
 
 def assert_skipped(result, reason: str) -> None:
@@ -241,7 +297,7 @@ def test_ac3_bool_actor_id_is_not_an_allow_listed_id__fr005() -> None:
         labels_now=(TRIGGER, APPROVAL),
         trigger_label=TRIGGER,
         approval_label=APPROVAL,
-        approvers={1},
+        snapshot=ApproverSnapshot.static({1}),
         store_created_at=T0,
     )
     assert_skipped(result, "not_approved")
@@ -778,13 +834,36 @@ def move(
     ],
 )
 def test_implement_mover_check_matrix__i891(events, expected) -> None:
-    assert implement_mover_check(events, PROJECT, frozenset({APPROVER_ID})) == expected
+    snap = ApproverSnapshot.static({APPROVER_ID})
+    assert implement_mover_check(events, PROJECT, snap) == expected
 
 
 def test_implement_mover_check_reason_is_an_audit_reason_and_no_project_fails_closed():
     assert UNAUTHORIZED in REASONS
-    assert implement_mover_check([move(project="")], "", {APPROVER_ID}) == UNAUTHORIZED
-    assert implement_mover_check([move()], PROJECT, set()) == UNAUTHORIZED
+    snap = ApproverSnapshot.static({APPROVER_ID})
+    assert implement_mover_check([move(project="")], "", snap) == UNAUTHORIZED
+    assert (
+        implement_mover_check([move()], PROJECT, ApproverSnapshot.static(set()))
+        == UNAUTHORIZED
+    )
+
+
+def test_implement_mover_refuses_an_excluded_mover_with_the_verdict() -> None:
+    snap = ApproverSnapshot.static({APPROVER_ID}, {APPROVER_ID})
+    result = implement_mover([move()], PROJECT, snap)
+    assert result.reason == UNAUTHORIZED
+    assert result.verdict is not None and result.verdict.reason == "excluded"
+    ok = implement_mover([move()], PROJECT, ApproverSnapshot.static({APPROVER_ID}))
+    assert ok.reason is None and ok.verdict == Verdict(True, "allowed", "static")
+
+
+@pytest.mark.parametrize("bad", [None, True, 0, -5])
+def test_implement_mover_invalid_actor_id_is_a_denial_not_an_error(bad) -> None:
+    """Typed-input guard: a None or Boolean actor id never raises a TypeError."""
+    snap = ApproverSnapshot.static({APPROVER_ID, 1})
+    result = implement_mover([move(actor_id=bad)], PROJECT, snap)  # type: ignore[arg-type]
+    assert result.reason == UNAUTHORIZED
+    assert result.verdict is not None and result.verdict.reason == "invalid_actor"
 
 
 @pytest.mark.parametrize(

Codegraph context: index_state=fresh checked_at=2026-12-03T14:47:32Z worktree_root=/home/coder/workspaces/worktrees/IronClaude/issue-753 projectPath=/home/coder/workspaces/worktrees/IronClaude/issue-753
call codegraph only when index_state: fresh, never to widen scope
Q2b (Grep floor over src, word-boundary): approval_of and implement_mover_check changed signature (snapshot only). Production callers outside predicates.py are cycle.py and issue_pipeline/claim_status.py, both in the diff; stage_predicates.py mentions approval_of only in a comment and is unchanged; docs/designs mention them in prose (plan Task 15). Test callers test_predicates.py, test_github.py, test_cycle.py are in the diff.

Delta diff from the previous reviewed tree (empty on the first review): (empty)
Earlier blocking findings of this start (empty on the first review): (empty)
Saved-probe re-check hit locations (may be empty): (empty)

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
