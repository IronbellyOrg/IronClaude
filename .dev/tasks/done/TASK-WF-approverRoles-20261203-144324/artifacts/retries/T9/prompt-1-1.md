705885c2f839a496843c85491dbd1618ff62ef04
Review one task for spec compliance.

Task brief: ## Task 9: Make the watcher cycle build one snapshot per cycle and defer an unreadable roster at the retry re-checks

Depends on: Task 2, Task 5, Task 6

Edit `src/superclaude/cli/issue_watch/cycle.py` and `tests/issue_watch/test_cycle.py`. Source sections: 3.2 (watcher cycle), DD-8, FR-006, FR-007, FR-011, FR-012, FR-013, FR-018, NFR-001, NFR-004, part 3 (R1-01, R1-04, INV-005); T-CYCLE, T-OFF, T-ISO, T-REPLAY.

- In `_steps` (about lines 769-796) after the origin check (about lines 779-780) and before `_sweep()` (about line 781), replace the roles-off `self.snapshot` of Task 6 by `github.approver_snapshot(policy, self.deps.runner, github.bounded_timeout_for(self._tf_shared, self.now, github.ROLE_READ_TOTAL_S), now=self.now())`, where `policy = approver_policy(cfg, self.approvers, launch_ids=<self.account_id and cfg.owner_account_id, whichever are not None>)`. The snapshot is built once and lives in memory only. A failed role read does not stop the cycle: nothing here may call `_val` or `_Stop` for it, and `next_permitted_at` is not changed by it (FR-018). The 60 s total keeps ten slow calls from using the 120 s launch window.
- `_revalidate` (about lines 1240-1275): after `approval_of` returns, when the result is not approved and its `approver_detail` is `roles_unreadable`, raise `_Transient` (a deferral: no store write and no line; `_replay` already catches it, about lines 1525-1531) before the `revalidation_failed` skip. `_approval_still_binds` (about lines 1328-1358) does the same instead of returning `retry_not_attempted`. The test is on the verdict detail, not on the snapshot state, so a roster that is readable but does not list the actor still closes the allowance as today. `_approve` already denied a role-only candidate with the same snapshot, so no first launch reaches these re-checks with an unreadable roster.
- `_rearm` (about lines 1083-1092) calls `predicates.implement_mover(status_events, cfg.project_id, self.snapshot)` directly and keeps the reason it returns, so the exclusion list applies and the verdict is available for Task 10.

Acceptance criteria (AC ids added by the orchestrator, in source order):
T9.AC1: With `approver_roles` absent the cycle makes no role read (the `FakeRunner` records no `collaborators` argv) and every existing `test_cycle.py` scenario gives its old answer, except the mover-exclusion case of Task 6.
T9.AC2: With `approver_roles: "on"`: a role-only approver (not in the file) is accepted at the first-approval, revalidation and retry call sites in one cycle; the cycle makes exactly 2 more `gh` calls than with the rule off for one candidate (one page per filter).
T9.AC3: Promotion: cycle N denies an approval by actor 21 (`not_approved`); the fixture adds 21 to the maintain read; cycle N+1 accepts the same approval event with no file change. Demotion: cycle N accepts actor 22 by role; between cycles 22 leaves both reads; in cycle N+1 a new candidate approved by 22 is `not_approved`, a re-arm move by 22 is `implement_mover_unauthorized`, and the retry re-check of an entry approved by 22 gives `retry_not_attempted`.
T9.AC4: A role read that fails before a decision (unreadable or rate limited) records no entry and no dispatch record for the candidate, a static approver is still accepted in the same cycle, and the cycle does not stop (its conclusion reason is not `rate_limited`).
T9.AC5: With `launch.AUTO_RETRY_ALLOWED` monkeypatched to True: an unreadable roster at the retry re-check of a role-approved entry leaves the allowance unspent (no `mark_retry_closed`, store unchanged, no decision line) at both `_revalidate` and `_approval_still_binds`; an unreadable roster denies a role-only re-arm mover with `implement_mover_unauthorized` and writes nothing before `record.rearm`.
T9.AC6: A role read of ten calls that each take 35 s on an injected clock stops after the 60 s total and leaves the launch window unspent (assert through `FakeRunner.timeouts` and the clock).
T9.AC7: Two repositories or hosts never share a snapshot, a credential change (a different login or `owner_account_id` between cycles) builds a fresh snapshot, and a duplicate event replay or a crash between read and commit keeps the fail-closed answer; each has a test in `tests/issue_watch/test_cycle.py`.
Global constraints: ## Constraints

- The owner decisions in part 1 of the source are binding over everything in parts 2 and 3. Launch account: no (denied through its role by default; hand-listing in the approvers file or the optional key `approval_launch_account_allowed` are the opt-ins). Land 753 before issue 900: yes. Read roles once per cycle and once per verb run: yes. Keep the approvers file as an extra allow-list beside the role rule: yes (the stricter rule is follow-up issue 1138, not built here). Re-check stored plan approvals at release: NO, so FR-021, `release.py`, the `release-worker` options, the reason `approval-actor-not-allowed` and test T-REL are out of scope and no task may touch `src/superclaude/cli/issue_pipeline/release.py`. An approvers file with no ids is valid when `approver_roles` is `on`: yes. No follow-up issue is filed for the accepted gap of that answer 5.
- Part 3 of the source (revision 1) records why the first plan failed its review and wins over parts 1 and 2 where they differ, except for the owner decisions. This plan implements each of its five blocking fixes: the closed role-read kind table (Task 5), the header path for the wait (Tasks 4 and 5), the FR-024 verb keys (Tasks 7 and 8), the invalid-id parity rows (Tasks 6 and 14) and the roster warning on `status` (Task 10).
- No task makes a live GitHub call with a real token. The one read-only collaborator listing was run on 2026-12-03 with the owner's go (`.dev/issues/753/owner-decisions.md`, "Second answers"). Its result: the list read works with the host's `gh` credential (gate U-3 confirmed for that credential only); each row has `id`, `type`, `role_name` and a `permissions` hash with `admin`, `maintain`, `pull`, `push`, `triage` (U-2 observed once on one organization repository); the `permission=maintain` read also returned the admin (U-1: "maintain and above" observed once, so both reads stay); the core rate limit is 5000 per hour (U-7). Still UNVERIFIED: a personal repository (U-4), large rosters (U-8, U-9), the per-user endpoint (U-5), propagation delay (U-6) and gate U-10, whether `gh api --include` combined with `--jq` prints the header block before the filtered body. Every test uses `FakeRunner` scripts from `tests/issue_watch/conftest.py` and fixtures under `tests/issue_watch/fixtures/_assumed_shape/`.
- The import-graph test `tests/issue_watch/test_module_boundaries.py` must pass unchanged: `predicates.py` imports no sibling module, `github.py` imports only `runner` and `predicates`, and no new module is created in `src/superclaude/cli/issue_watch/` or `src/superclaude/cli/issue_pipeline/`.
- With `approver_roles` absent or `"off"` the watcher and the verbs give today's answers, with exactly these additions: the Implement re-arm check now honours `approval_excluded_ids` (FR-004), decision lines carry the detail keys, `status` gains one key, and verb outputs gain additive keys. No new file, cache or state key holds role data (NFR-006); the existing first-run report and the audit log may carry the lines `roster_report` returns and closed words, and nothing else is stored.
- Every task leaves `uv run pytest tests/issue_watch tests/issue_pipeline -q` and `make lint` passing. Use UV for every Python command. Do not edit anything under `.claude/`.
- The watcher cycle class is `_Cycle` in `src/superclaude/cli/issue_watch/cycle.py` (the design text says `Cycle`); `_Cand` is a plain dataclass there. Line numbers below were read at design time and can drift by a few lines: locate by symbol name.
- Requirement ids (FR, AC, NFR, INV, U) are those of the merged requirements named in the source. Closed word sets used by several tasks: verdict reason `allowed`, `invalid_actor`, `excluded`, `launch_account`, `roles_unreadable`, `not_member`; verdict source `role`, `static`, `none`; role state `off`, `ok`, `unreadable`, `rate_limited`; role read kind `rate_limited`, `incomplete`, `non_json`, `gh_timeout`, `budget_exhausted`, `auth_failed`, `failed`, `cannot_list`; role rule `off`, `on`.
Start sha: 705885c2f839a496843c85491dbd1618ff62ef04
Diff against the start snapshot: (reviewed tree d4795f97f10615510f01f045f3ab233d3d185894; touched files: src/superclaude/cli/issue_watch/cycle.py, tests/issue_watch/test_cycle.py)
diff --git a/src/superclaude/cli/issue_watch/cycle.py b/src/superclaude/cli/issue_watch/cycle.py
index b80b6a93e..3e6689f6c 100644
--- a/src/superclaude/cli/issue_watch/cycle.py
+++ b/src/superclaude/cli/issue_watch/cycle.py
@@ -821,6 +821,22 @@ class _Cycle:
             raise _Stop("gh_timeout")
         if not self._origin_ok(timeout):
             raise _Stop("origin_mismatch")
+        # One role read per cycle, in memory only. A failed read leaves a snapshot
+        # that denies a role-only actor; it never stops the cycle (FR-018).
+        launch_ids = frozenset(
+            i for i in (self.account_id, self.deps.config.owner_account_id) if i
+        )
+        policy = approver_policy(
+            self.deps.config, self.approvers, launch_ids=launch_ids
+        )
+        self.snapshot = github.approver_snapshot(
+            policy,
+            self.deps.runner,
+            github.bounded_timeout_for(
+                self._tf_shared, self.now, github.ROLE_READ_TOTAL_S
+            ),
+            now=self.now(),
+        )
         self._sweep()
         issues = self._discover()
         by_number = {i.number: i for i in issues}
@@ -1125,13 +1141,13 @@ class _Cycle:
         status_events = self._val(
             github.status_events(d.runner, self.budget, c.n, self._tf, repo=cfg.repo)
         )
-        why = predicates.implement_mover_check(
+        mover = predicates.implement_mover(
             status_events,  # type: ignore[arg-type]
             cfg.project_id,
             self.snapshot,
         )
-        if why is not None:
-            raise _Skip(why)
+        if mover.reason is not None:
+            raise _Skip(mover.reason)
         # A move that is not later than the launch, or than the replay of a lost
         # launch, is the old one the entry already consumed (issue 819), not a new
         # approver move.
@@ -1308,6 +1324,9 @@ class _Cycle:
             snapshot=self.snapshot,
             store_created_at=self.doc.created_at,
         )
+        # An unreadable roster is a deferral, not a verdict: no write, no line.
+        if not again.approved and again.approver_detail == "roles_unreadable":
+            raise _Transient
         # A voided approval, or a newer approval event (edits are not re-read), fails.
         if (
             not again.approved
@@ -1390,6 +1409,8 @@ class _Cycle:
             snapshot=self.snapshot,
             store_created_at=self.doc.created_at,
         )
+        if not again.approved and again.approver_detail == "roles_unreadable":
+            raise _Transient
         if (
             not again.approved
             or again.approval_event_id != c.approval.approval_event_id
diff --git a/tests/issue_watch/test_cycle.py b/tests/issue_watch/test_cycle.py
index fc7ee9294..7b9fe8c20 100644
--- a/tests/issue_watch/test_cycle.py
+++ b/tests/issue_watch/test_cycle.py
@@ -35,6 +35,7 @@ from .conftest import (
     OWN_LOGIN,
     T_APPROVED,
     T_TRIGGER,
+    CrashingStore,
     FailingStore,
     FakeClock,
     FakeLauncher,
@@ -45,6 +46,7 @@ from .conftest import (
     make_config,
     make_deps,
     marker_comment,
+    role_reply,
     spawn_error_outcome,
     unknown_outcome,
 )
@@ -2532,6 +2534,10 @@ def _trace(world) -> list[str]:
         names[tuple(github.argv_edits(n))] = f"edits:{n}"
         names[tuple(github.argv_project_items(n))] = f"items:{n}"
         names[tuple(github.argv_reread(n))] = f"reread:{n}"
+    for permission in github.ROLE_PERMISSIONS:
+        for page in range(1, github.PAGE_CAP + 1):
+            argv = github.argv_role_holders(world.config.repo, permission, page)
+            names[tuple(argv)] = "roles"
     out = []
     for argv, _ in world.runner.calls:
         if argv[0] == "git":
@@ -7918,3 +7924,437 @@ def test_a_dry_run_with_the_gate_closed_is_today(tmp_path, tmp_state, gh_world):
     assert (res.would_launch, cyc.would_retry) == (10, False)
     assert cyc.shadow is not None and len(cyc.shadow.shadow_launches) == 1
     assert (tmp_state.state_dir / record.DRY_RUN_FILE).exists()
+
+
+# ==============================================================================
+# Issue 753, Task 9: one role snapshot per cycle, and the retry re-check deferral
+# ==============================================================================
+
+_ROLE_HEAD = ["Content-Type: application/json"]
+_ROLE_RATE_STDERR = "gh: API rate limit exceeded (HTTP 403)"
+_ROLE_ONLY = 21
+_SECOND_ROLE_ONLY = 22
+
+
+def _role_row(i: int, role: str) -> dict:
+    perms = {"admin": role == "admin", "maintain": True}
+    return {
+        "login": f"user-{i}",
+        "id": i,
+        "type": "User",
+        "role_name": role,
+        "permissions": perms,
+    }
+
+
+class _Roles:
+    """The two collaborator lists of one world, editable between cycles.
+
+    ``fail`` (a ``CommandResult``) is served for every read while it is set.
+    """
+
+    def __init__(self, world, maintain=(), admin=()) -> None:
+        self.maintain = list(maintain)
+        self.admin = list(admin)
+        self.fail = None
+        for permission in github.ROLE_PERMISSIONS:
+            for page in range(1, github.PAGE_CAP + 1):
+                argv = tuple(
+                    github.argv_role_holders(world.config.repo, permission, page)
+                )
+                world.runner.script[argv] = lambda a, cwd, p=permission: self._reply(
+                    p, a
+                )
+
+    def _reply(self, permission, argv):
+        if self.fail is not None:
+            return replace(self.fail, argv=tuple(argv))
+        ids = self.maintain if permission == "maintain" else self.admin
+        rows = [_role_row(i, permission) for i in ids]
+        return role_reply(rows, _ROLE_HEAD, argv=tuple(argv))
+
+
+def _roles_world(gh_world, tmp_path, maintain=(), admin=(), **config_over):
+    config = make_config(tmp_path, approver_roles=True, **config_over)
+    world = gh_world(config=config)
+    return world, _Roles(world, maintain, admin)
+
+
+def _role_calls(world) -> list[tuple[str, ...]]:
+    return [
+        argv
+        for argv, _ in world.runner.calls
+        if argv[0] == "gh" and len(argv) > 4 and argv[4].endswith("/collaborators")
+    ]
+
+
+def _unreadable_roster():
+    return command_result(timed_out=True)
+
+
+def _rate_limited_roster():
+    return role_reply(
+        {"message": "API rate limit exceeded"},
+        ["Retry-After: 120"],
+        status="HTTP/2.0 403 Forbidden",
+        returncode=1,
+        stderr=_ROLE_RATE_STDERR,
+    )
+
+
+def _seed_role_unknown(tmp_state, world, n=9, *, approver=_ROLE_ONLY, prompt=None):
+    """An ``unknown`` entry approved by ``approver``, written ten minutes ago."""
+    ctx = record.PendingContext(
+        approver_id=approver,
+        approval_event_id=_APPROVAL_ID,
+        approved_at=T_APPROVED,
+        launch_cwd=str(world.config.worktree),
+        launch_login=OWN_LOGIN,
+        launch_account_id=OWN_ID,
+        launch_prompt=_rprompt(n) if prompt is None else prompt,
+    )
+    doc = record.mark_pending(tmp_state.load(), n, ctx, _PENDING_AT)
+    doc = record.mark_unknown(doc, n, _op(n), _PENDING_AT)
+    tmp_state.save(doc)
+    return doc.entries[n]
+
+
+def _direct_cycle(world, tmp_path, tmp_state, *, state, ids=()):
+    """A ``_Cycle`` with a hand-made snapshot, to call one re-check on its own."""
+    cyc = cycle._Cycle(world.deps(tmp_path, tmp_state), False)
+    cyc.login, cyc.account_id = OWN_LOGIN, OWN_ID
+    cyc.doc = tmp_state.load()
+    policy = cycle.approver_policy(
+        world.config, frozenset({APPROVER_ID}), launch_ids=frozenset({OWN_ID})
+    )
+    cyc.snapshot = cycle.predicates.ApproverSnapshot(
+        policy,
+        role_ids=frozenset(ids) if state == "ok" else None,
+        role_state=state,
+        role_read_kind=None if state == "ok" else "gh_timeout",
+    )
+    approval = cycle.predicates.ApprovalResult(
+        True, None, _ROLE_ONLY, _APPROVAL_ID, T_APPROVED
+    )
+    return cyc, cycle._Cand(9, None, None, approval=approval)
+
+
+def test_roles_off_makes_no_role_read__t_off(tmp_path, tmp_state, gh_world):
+    world = gh_world()
+    world.issue(9)
+    res, _ = _run(tmp_path, tmp_state, world)
+    assert _decisions(_lines_of(tmp_state, res)) == [(9, "launched")]
+    assert _role_calls(world) == []
+    assert not any("collaborators" in " ".join(a) for a, _ in world.runner.calls)
+
+
+def test_roles_on_costs_exactly_two_more_gh_calls_for_one_candidate__t_cost(
+    tmp_path, tmp_state, gh_world
+):
+    off = gh_world()
+    off.issue(9)
+    _run(tmp_path, tmp_state, off)
+    state2 = record.init_state(tmp_path / "state2", FIXED_NOW)
+    world, _ = _roles_world(gh_world, tmp_path, maintain=[_ROLE_ONLY])
+    world.issue(9, events=_ev(world, approver=_ROLE_ONLY))
+    res = cycle.run_cycle(world.deps(tmp_path, state2), False)
+    assert _decisions(_lines_of(state2, res)) == [(9, "launched")]
+    assert len(_role_calls(world)) == 2  # one page per filter
+    assert len(world.gh_argvs) == len(off.gh_argvs) + 2
+
+
+def test_roles_on_accepts_a_role_only_approver_at_every_call_site__t_cycle(
+    tmp_path, tmp_state, gh_world, gate_open
+):
+    """Issue 8 passes the retry re-checks, issue 9 the first approval and the re-read."""
+    world, _ = _roles_world(gh_world, tmp_path, maintain=[_ROLE_ONLY])
+    stage_changed = _rprompt(8).replace("research", "spec")
+    world.issue(8, listed=0, events=_ev(world, approver=_ROLE_ONLY))
+    world.issue(9, events=_ev(world, approver=_ROLE_ONLY))
+    _seed_role_unknown(tmp_state, world, 8, prompt=stage_changed)
+    launcher = FakeLauncher(lambda n: launched_outcome(), retry_outcomes=[])
+    res, _ = _run(tmp_path, tmp_state, world, launcher=launcher)
+    # retry_stage_changed comes after both approval re-checks of the replay.
+    assert _decisions(_lines_of(tmp_state, res)) == [
+        (8, "retry_stage_changed"),
+        (9, "launched"),
+    ]
+    assert len(_role_calls(world)) == 2  # one snapshot for the whole cycle
+
+
+def test_a_promoted_approver_is_accepted_in_the_next_cycle_with_no_file_change__t_cycle(
+    tmp_path, tmp_state, gh_world
+):
+    world, roles = _roles_world(gh_world, tmp_path)
+    world.issue(9, events=_ev(world, approver=_ROLE_ONLY))
+    approvers = world.config.approvers_file.read_bytes()
+    res, _ = _run(tmp_path, tmp_state, world)
+    assert _decisions(_lines_of(tmp_state, res)) == [(9, "not_approved")]
+    assert _entry(tmp_state, 9) is None
+    roles.maintain.append(_ROLE_ONLY)
+    world.clock.advance(60)
+    res, _ = _run(tmp_path, tmp_state, world)
+    assert _decisions(_lines_of(tmp_state, res)) == [(9, "launched")]
+    assert world.config.approvers_file.read_bytes() == approvers
+
+
+def test_a_demoted_approver_stops_approving_a_new_candidate__t_cycle(
+    tmp_path, tmp_state, gh_world
+):
+    world, roles = _roles_world(gh_world, tmp_path, admin=[_SECOND_ROLE_ONLY])
+    world.issue(9, events=_ev(world, approver=_SECOND_ROLE_ONLY))
+    res, _ = _run(tmp_path, tmp_state, world)
+    assert _decisions(_lines_of(tmp_state, res)) == [(9, "launched")]
+    roles.admin.clear()
+    world.issue(10, events=_ev(world, approver=_SECOND_ROLE_ONLY))
+    world.clock.advance(60)
+    res, deps = _run(tmp_path, tmp_state, world)
+    assert (10, "not_approved") in _decisions(_lines_of(tmp_state, res))
+    assert _entry(tmp_state, 10) is None
+    assert all("claim 10" not in p for p in _prompts(deps))
+
+
+def _rearm_by(gh_world, tmp_path, tmp_state, mover, **roster):
+    world, roles = _roles_world(gh_world, tmp_path, **roster)
+    world.issue(
+        9,
+        items=[{"status": "Implement", "pipeline": "Worktree"}],
+        markers=[_mark(_T_MARK)],
+        status_events=[{"actor_id": mover}],
+    )
+    return world, roles, _claimed_run(tmp_state)
+
+
+def test_a_role_only_mover_re_arms_while_it_holds_the_role__t_cycle(
+    tmp_path, tmp_state, gh_world
+):
+    world, _, _ = _rearm_by(
+        gh_world, tmp_path, tmp_state, _SECOND_ROLE_ONLY, maintain=[_SECOND_ROLE_ONLY]
+    )
+    res, deps = _run(tmp_path, tmp_state, world)
+    assert _decisions(_lines_of(tmp_state, res)) == [(9, "launched")]
+    assert tmp_state.load().rearmed == {9: CYCLE_NOW}
+
+
+@pytest.mark.parametrize("how", ["demoted", "unreadable"])
+def test_a_role_only_mover_without_a_readable_role_is_refused__t_cycle(
+    tmp_path, tmp_state, gh_world, gate_open, how
+):
+    world, roles, seeded = _rearm_by(
+        gh_world, tmp_path, tmp_state, _SECOND_ROLE_ONLY, maintain=[]
+    )
+    if how == "unreadable":
+        roles.fail = _unreadable_roster()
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
+def test_a_demoted_approver_closes_the_retry_allowance__t_cycle(
+    tmp_path, tmp_state, gh_world, gate_open
+):
+    world, _ = _roles_world(gh_world, tmp_path, maintain=[])
+    world.issue(9, listed=0, events=_ev(world, approver=_SECOND_ROLE_ONLY))
+    seeded = _seed_role_unknown(tmp_state, world, 9, approver=_SECOND_ROLE_ONLY)
+    launcher = FakeLauncher(retry_outcomes=[_replied()])
+    res, _ = _run(tmp_path, tmp_state, world, launcher=launcher)
+    assert _decisions(_lines_of(tmp_state, res)) == [(9, "retry_not_attempted")]
+    assert launcher.retry_calls == []
+    assert _entry(tmp_state, 9) == replace(
+        seeded, retry_at=world.clock.now(), last_reason="retry_not_attempted"
+    )
+    cyc, c = _direct_cycle(world, tmp_path, tmp_state, state="ok", ids=())
+    assert cyc._approval_still_binds(c, T_APPROVED) == "retry_not_attempted"
+
+
+@pytest.mark.parametrize("fail", [_unreadable_roster, _rate_limited_roster])
+def test_a_failed_role_read_denies_a_role_only_approver_and_stops_nothing__t_cycle(
+    tmp_path, tmp_state, gh_world, fail
+):
+    world, roles = _roles_world(gh_world, tmp_path)
+    roles.fail = fail()
+    world.issue(9, events=_ev(world, approver=_ROLE_ONLY))
+    world.issue(10)  # approved by a person on the approvers file
+    next_at = tmp_state.load().next_permitted_at
+    res, deps = _run(tmp_path, tmp_state, world)
+    assert _decisions(_lines_of(tmp_state, res)) == [
+        (9, "not_approved"),
+        (10, "launched"),
+    ]
+    assert _entry(tmp_state, 9) is None
+    assert _prompts(deps) == ["/sc:issue --claim 10 --pipeline none --stage research"]
+    assert (res.exit_code, res.reason) == (0, "cycle_complete")
+    assert tmp_state.load().next_permitted_at == next_at
+    assert len(_role_calls(world)) == 1  # the first failure ends the read
+
+
+def test_an_unreadable_roster_at_the_retry_re_check_leaves_the_allowance__t_cycle(
+    tmp_path, tmp_state, gh_world, gate_open
+):
+    world, roles = _roles_world(gh_world, tmp_path)
+    roles.fail = _unreadable_roster()
+    world.issue(9, listed=0, events=_ev(world, approver=_ROLE_ONLY))
+    seeded = _seed_role_unknown(tmp_state, world, 9)
+    before = tmp_state.load()
+    launcher = FakeLauncher(retry_outcomes=[_replied()])
+    res, _ = _run(tmp_path, tmp_state, world, launcher=launcher)
+    assert _decisions(_lines_of(tmp_state, res)) == []  # a deferral writes no line
+    assert launcher.retry_calls == [] and launcher.calls == []
+    assert _entry(tmp_state, 9) == seeded
+    assert tmp_state.load().entries == before.entries
+    world.clock.advance(300)  # the allowance is still there once the roster reads
+    roles.fail, roles.maintain = None, [_ROLE_ONLY]
+    launcher = FakeLauncher(retry_outcomes=[_replied()])
+    res, _ = _run(tmp_path, tmp_state, world, launcher=launcher)
+    assert _decisions(_lines_of(tmp_state, res)) == [(9, "retry_launched")]
+
+
+def test_both_retry_re_checks_defer_on_an_unreadable_roster__t_cycle(
+    tmp_path, tmp_state, gh_world, gate_open
+):
+    world, _ = _roles_world(gh_world, tmp_path)
+    world.issue(9, listed=0, events=_ev(world, approver=_ROLE_ONLY))
+    _seed_role_unknown(tmp_state, world, 9)
+    before = tmp_state.load()
+    for call, args in (
+        ("_revalidate", ()),
+        ("_approval_still_binds", (T_APPROVED,)),
+    ):
+        cyc, c = _direct_cycle(world, tmp_path, tmp_state, state="unreadable")
+        with pytest.raises(cycle._Transient):
+            getattr(cyc, call)(c, *args)
+        assert cyc.lines == [] and not cyc.dirty and cyc.doc == before
+    assert tmp_state.load() == before
+    # A readable roster that does not list the actor still closes the allowance.
+    cyc, c = _direct_cycle(world, tmp_path, tmp_state, state="ok", ids=())
+    assert cyc._approval_still_binds(c, T_APPROVED) == "retry_not_attempted"
+    with pytest.raises(cycle._Skip) as skip:
+        cyc._revalidate(c)
+    assert skip.value.reason == "revalidation_failed"
+
+
+def test_an_unreadable_roster_on_the_first_launch_path_records_nothing__t_cycle(
+    tmp_path, tmp_state, gh_world
+):
+    world, roles = _roles_world(gh_world, tmp_path)
+    roles.fail = _unreadable_roster()
+    world.issue(9, events=_ev(world, approver=_ROLE_ONLY))
+    before = tmp_state.load()
+    res, deps = _run(tmp_path, tmp_state, world)
+    assert _decisions(_lines_of(tmp_state, res)) == [(9, "not_approved")]
+    assert (res.exit_code, res.reason) == (0, "cycle_complete")
+    assert deps.launcher.calls == [] and _entry(tmp_state, 9) is None
+    assert tmp_state.load().entries == before.entries
+    assert not _probed(world)
+
+
+def test_a_slow_role_read_stops_after_the_total_and_keeps_the_launch_window__t_cost(
+    tmp_path, tmp_state, gh_world
+):
+    world, _ = _roles_world(gh_world, tmp_path)
+
+    def slow(argv, cwd):
+        world.clock.advance(35)
+        page = int(next(a for a in argv if a.startswith("page=")).split("=")[1])
+        perm = next(a for a in argv if a.startswith("permission=")).split("=")[1]
+        base = page * 1000 + (0 if perm == "maintain" else 500)
+        rows = [_role_row(base + i, perm) for i in range(github.PAGE_SIZE)]
+        return role_reply(rows, _ROLE_HEAD, argv=tuple(argv))
+
+    for permission in github.ROLE_PERMISSIONS:
+        for page in range(1, github.PAGE_CAP + 1):
+            argv = github.argv_role_holders(world.config.repo, permission, page)
+            world.runner.script[tuple(argv)] = slow
+    world.issue(9)  # a person on the approvers file approved it
+    res, _ = _run(tmp_path, tmp_state, world)
+    role_argvs = set(_role_calls(world))
+    seen = [
+        timeout
+        for (argv, _), timeout in zip(world.runner.calls, world.runner.timeouts)
+        if argv in role_argvs
+    ]
+    assert seen == [20.0, 20.0]  # the third call would start after the 60 s total
+    assert world.clock.monotonic() == 70.0
+    assert world.clock.monotonic() < cycle.LAUNCH_CUTOFF_S
+    assert _decisions(_lines_of(tmp_state, res)) == [(9, "launched")]
+    assert (res.exit_code, res.reason) == (0, "cycle_complete")
+
+
+def test_two_repositories_never_share_a_snapshot__t_iso(tmp_path, tmp_state, gh_world):
+    world_a, _ = _roles_world(gh_world, tmp_path, maintain=[_ROLE_ONLY])
+    world_a.issue(9, events=_ev(world_a, approver=_ROLE_ONLY))
+    res, _ = _run(tmp_path, tmp_state, world_a)
+    assert _decisions(_lines_of(tmp_state, res)) == [(9, "launched")]
+    other = "Other-Org/Other-Repo"
+    state_b = record.init_state(tmp_path / "state_b", FIXED_NOW)
+    world_b, _ = _roles_world(gh_world, tmp_path, repo=other, maintain=[])
+    world_b.issue(9, events=_ev(world_b, approver=_ROLE_ONLY))
+    res = cycle.run_cycle(world_b.deps(tmp_path, state_b), False)
+    assert _decisions(_lines_of(state_b, res)) == [(9, "not_approved")]
+    assert all(f"repos/{other}/" in argv[4] for argv in _role_calls(world_b))
+
+
+def test_two_hosts_never_share_a_snapshot__t_iso(tmp_path, tmp_state, gh_world):
+    world, roles = _roles_world(gh_world, tmp_path, maintain=[_ROLE_ONLY])
+    world.issue(9, events=_ev(world, approver=_ROLE_ONLY))
+    deps = world.deps(tmp_path, tmp_state, host="host-a")
+    res = cycle.run_cycle(deps, False)
+    assert _decisions(_lines_of(tmp_state, res)) == [(9, "launched")]
+    roles.maintain.clear()
+    world.issue(10, events=_ev(world, approver=_ROLE_ONLY))
+    world.clock.advance(60)
+    res = cycle.run_cycle(world.deps(tmp_path, tmp_state, host="host-b"), False)
+    assert (10, "not_approved") in _decisions(_lines_of(tmp_state, res))
+    assert len(_role_calls(world)) == 4
+
+
+def test_a_changed_credential_builds_a_fresh_snapshot__t_iso(
+    tmp_path, tmp_state, gh_world
+):
+    world, _ = _roles_world(gh_world, tmp_path, maintain=[_ROLE_ONLY, 1002])
+    world.issue(9, events=_ev(world, approver=1002))
+    res, _ = _run(tmp_path, tmp_state, world)
+    assert _decisions(_lines_of(tmp_state, res)) == [(9, "launched")]  # a role
+    assert len(_role_calls(world)) == 2
+    world.login, world.account_id = "other-login", 1002  # 1002 is the launch account
+    world.issue(10, events=_ev(world, approver=1002))
+    world.clock.advance(60)
+    res, _ = _run(tmp_path, tmp_state, world)
+    assert (10, "not_approved") in _decisions(_lines_of(tmp_state, res))
+    assert len(_role_calls(world)) == 4  # a second read, not the first snapshot
+
+
+def test_a_replayed_approval_keeps_the_fail_closed_answer__t_replay(
+    tmp_path, tmp_state, gh_world
+):
+    world, roles = _roles_world(gh_world, tmp_path)
+    roles.fail = _unreadable_roster()
+    world.issue(9, events=_ev(world, approver=_ROLE_ONLY))
+    for _ in range(2):  # the same approval event is read again by the next cycle
+        res, _ = _run(tmp_path, tmp_state, world)
+        assert _decisions(_lines_of(tmp_state, res)) == [(9, "not_approved")]
+        assert _entry(tmp_state, 9) is None
+        world.clock.advance(60)
+
+
+def test_a_crash_between_the_role_read_and_the_commit_keeps_the_fail_closed_answer__t_replay(
+    tmp_path, tmp_state, gh_world
+):
+    world, roles = _roles_world(gh_world, tmp_path, maintain=[_ROLE_ONLY])
+    world.issue(9, events=_ev(world, approver=_ROLE_ONLY))
+    crashing = replace(
+        world.deps(tmp_path, tmp_state), store=CrashingStore(tmp_state, "C1")
+    )
+    with pytest.raises(SystemExit):
+        cycle.run_cycle(crashing, False)
+    assert _entry(tmp_state, 9) is None  # nothing of the role read was stored
+    roles.fail = _unreadable_roster()
+    world.clock.advance(60)
+    res, deps = _run(tmp_path, tmp_state, world)
+    assert _decisions(_lines_of(tmp_state, res)) == [(9, "not_approved")]
+    assert deps.launcher.calls == [] and _entry(tmp_state, 9) is None

Codegraph context: index_state=fresh checked_at=2026-12-03T14:47:32Z worktree_root=/home/coder/workspaces/worktrees/IronClaude/issue-753 projectPath=/home/coder/workspaces/worktrees/IronClaude/issue-753
call codegraph only when index_state: fresh, never to widen scope
Q2b: changed behaviour: cycle.py `_steps` (snapshot built per cycle, line ~832), `_revalidate` (callers cycle.py:1464, 1626), `_approval_still_binds` (callers cycle.py:1637, 1662), `_rearm` (calls predicates.implement_mover at cycle.py:1144). Dependents outside the touched set: predicates.py:517 (implement_mover_check wrapper, unchanged), github.approver_snapshot / bounded_timeout_for (callee, Task 5). No other file calls the three cycle methods.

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
