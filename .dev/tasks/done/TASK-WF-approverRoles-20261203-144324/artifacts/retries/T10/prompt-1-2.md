646fae65804996517bb29afc01f377fc5ccac1ca
Review one task for spec compliance.

Task brief: ## Task 10: Write the approver detail on decision lines, the once-per-cycle roster warning and the `status` roster warning

Depends on: Task 3, Task 9

Edit `src/superclaude/cli/issue_watch/cycle.py`, `src/superclaude/cli/issue_watch/cli.py`, `tests/issue_watch/test_cycle.py`, `tests/issue_watch/test_cli.py` and `tests/issue_watch/test_no_text.py`. Source sections: 5 (audit changes), FR-015, FR-016, INV-020, part 3 (F-03, R2-08); T-CYCLE.

- Add two optional attributes to the `_Cand` dataclass (about lines 565-580): `approver_source: str | None = None` and `approver_detail: str | None = None`. In `_approve` set them from the `ApprovalResult` on the accepted path as well as on a denial (an accepted approval returns without raising, about lines 996-999); in `_rearm` set them from `implement_mover(...).verdict` before raising `_Skip`.
- `_decision` (about lines 678-701) and `_issue_line` (about lines 703-718) pass `approver_source`, `approver_detail` (and `role_read_kind` only when the detail is `roles_unreadable`, taken from the snapshot) to `audit.decision_line`.
- `_warn` (about lines 665-676) accepts closed string fields as well as ints. After the snapshot is built in `_steps`, when the rule is `on` and `role_state` is `unreadable` or `rate_limited`, write exactly one warning line with reason `approver_roles_unreadable`, `role_read_kind` and, for `rate_limited`, `wait_s`, whether or not any candidate needs a role. No raw API text, token or roster is written.
- `status_report` (about lines 1864-1967) gains the key `approver_roles_warning`: null, or `{"role_read_kind": <closed word>, "wait_s": <int or null>}`, read from the audit tail with the `_last_skip_reasons` pattern (about lines 1841-1861). The warning line is written before its cycle's `cycle` line, so the rule is: walk the tail oldest first, keep the newest `approver_roles_unreadable` warning as pending, move pending to `last_cycle_warning` when a `cycle` line is read, and report pending when one is left at the end (a cycle in progress), else `last_cycle_warning`. A cycle that wrote no such warning therefore clears it. `_print_status` in `cli.py` (about line 152) prints one line for it; the exit code of `status` (about lines 216-220) does not change.
- In `tests/issue_watch/test_no_text.py` add `approver_source`, `approver_detail` and `role_read_kind` to the decision keys and `role_read_kind` and `wait_s` to the warning keys of its own `CLOSED_KEYS` copy (about lines 73-82). Tests that pin the key set of `status --json` are updated for the one new key.

Acceptance criteria (AC ids added by the orchestrator, in source order):
T10.AC1: An unreadable roster with two role-only approved candidates gives two `not_approved` decision lines, each with `approver_detail` `roles_unreadable` and the read kind, and exactly one `approver_roles_unreadable` warning line.
T10.AC2: An unreadable roster in a cycle with no candidate still writes one warning line with its `role_read_kind`.
T10.AC3: A rate-limited roster read with `Retry-After: 120` in the `--include` layout writes one warning line with `role_read_kind` `rate_limited` and `wait_s` 120, and `next_permitted_at` in the store document is unchanged.
T10.AC4: An accepted role approval's decision line carries `approver_source` `role`; an accepted static approval carries `static`; an excluded actor's denial carries `approver_detail` `excluded`. With the rule off no warning line is written and decision lines carry `approver_source` and `approver_detail` only.
T10.AC5: `status` after a cycle with an outage shows `approver_roles_warning` with the kind; after a following cycle with a readable roster it shows null; after an outage cycle with no candidate it still shows the warning; with the rule off it is null.
T10.AC6: The cycle scenarios of `tests/issue_watch/test_no_text.py` that run `assert_no_text` pass with the new decision and warning keys.
Global constraints: ## Constraints

- The owner decisions in part 1 of the source are binding over everything in parts 2 and 3. Launch account: no (denied through its role by default; hand-listing in the approvers file or the optional key `approval_launch_account_allowed` are the opt-ins). Land 753 before issue 900: yes. Read roles once per cycle and once per verb run: yes. Keep the approvers file as an extra allow-list beside the role rule: yes (the stricter rule is follow-up issue 1138, not built here). Re-check stored plan approvals at release: NO, so FR-021, `release.py`, the `release-worker` options, the reason `approval-actor-not-allowed` and test T-REL are out of scope and no task may touch `src/superclaude/cli/issue_pipeline/release.py`. An approvers file with no ids is valid when `approver_roles` is `on`: yes. No follow-up issue is filed for the accepted gap of that answer 5.
- Part 3 of the source (revision 1) records why the first plan failed its review and wins over parts 1 and 2 where they differ, except for the owner decisions. This plan implements each of its five blocking fixes: the closed role-read kind table (Task 5), the header path for the wait (Tasks 4 and 5), the FR-024 verb keys (Tasks 7 and 8), the invalid-id parity rows (Tasks 6 and 14) and the roster warning on `status` (Task 10).
- No task makes a live GitHub call with a real token. The one read-only collaborator listing was run on 2026-12-03 with the owner's go (`.dev/issues/753/owner-decisions.md`, "Second answers"). Its result: the list read works with the host's `gh` credential (gate U-3 confirmed for that credential only); each row has `id`, `type`, `role_name` and a `permissions` hash with `admin`, `maintain`, `pull`, `push`, `triage` (U-2 observed once on one organization repository); the `permission=maintain` read also returned the admin (U-1: "maintain and above" observed once, so both reads stay); the core rate limit is 5000 per hour (U-7). Still UNVERIFIED: a personal repository (U-4), large rosters (U-8, U-9), the per-user endpoint (U-5), propagation delay (U-6) and gate U-10, whether `gh api --include` combined with `--jq` prints the header block before the filtered body. Every test uses `FakeRunner` scripts from `tests/issue_watch/conftest.py` and fixtures under `tests/issue_watch/fixtures/_assumed_shape/`.
- The import-graph test `tests/issue_watch/test_module_boundaries.py` must pass unchanged: `predicates.py` imports no sibling module, `github.py` imports only `runner` and `predicates`, and no new module is created in `src/superclaude/cli/issue_watch/` or `src/superclaude/cli/issue_pipeline/`.
- With `approver_roles` absent or `"off"` the watcher and the verbs give today's answers, with exactly these additions: the Implement re-arm check now honours `approval_excluded_ids` (FR-004), decision lines carry the detail keys, `status` gains one key, and verb outputs gain additive keys. No new file, cache or state key holds role data (NFR-006); the existing first-run report and the audit log may carry the lines `roster_report` returns and closed words, and nothing else is stored.
- Every task leaves `uv run pytest tests/issue_watch tests/issue_pipeline -q` and `make lint` passing. Use UV for every Python command. Do not edit anything under `.claude/`.
- The watcher cycle class is `_Cycle` in `src/superclaude/cli/issue_watch/cycle.py` (the design text says `Cycle`); `_Cand` is a plain dataclass there. Line numbers below were read at design time and can drift by a few lines: locate by symbol name.
- Requirement ids (FR, AC, NFR, INV, U) are those of the merged requirements named in the source. Closed word sets used by several tasks: verdict reason `allowed`, `invalid_actor`, `excluded`, `launch_account`, `roles_unreadable`, `not_member`; verdict source `role`, `static`, `none`; role state `off`, `ok`, `unreadable`, `rate_limited`; role read kind `rate_limited`, `incomplete`, `non_json`, `gh_timeout`, `budget_exhausted`, `auth_failed`, `failed`, `cannot_list`; role rule `off`, `on`.
Start sha: 646fae65804996517bb29afc01f377fc5ccac1ca
Diff against the start snapshot: (reviewed tree b4d9c4b984957606c16415eb1ab36316c3b6c9ea; touched files: src/superclaude/cli/issue_watch/cli.py, src/superclaude/cli/issue_watch/cycle.py, tests/issue_watch/test_cli.py, tests/issue_watch/test_cycle.py, tests/issue_watch/test_no_text.py)
diff --git a/src/superclaude/cli/issue_watch/cli.py b/src/superclaude/cli/issue_watch/cli.py
index a592004c4..34523a742 100644
--- a/src/superclaude/cli/issue_watch/cli.py
+++ b/src/superclaude/cli/issue_watch/cli.py
@@ -164,6 +164,12 @@ def _print_status(report: dict) -> None:
     if streak["evidence"] != "complete":
         streak_line += f" [evidence: {streak['evidence']}]"
     click.echo(streak_line)
+    roles = report.get("approver_roles_warning")
+    if roles is not None:
+        line = f"approver roles unreadable: {roles['role_read_kind']}"
+        if roles["wait_s"] is not None:
+            line += f" (wait {roles['wait_s']}s)"
+        click.echo(line)
     counts = report["counts"]
     click.echo(
         "counts: " + (", ".join(f"{k}={counts[k]}" for k in sorted(counts)) or "none")
diff --git a/src/superclaude/cli/issue_watch/cycle.py b/src/superclaude/cli/issue_watch/cycle.py
index 3e6689f6c..bc5abf561 100644
--- a/src/superclaude/cli/issue_watch/cycle.py
+++ b/src/superclaude/cli/issue_watch/cycle.py
@@ -614,6 +614,9 @@ class _Cand:
     # What undoes a re-arm: the removed ``claimed`` entry and the old floor.
     undo: tuple[Entry, datetime | None] | None = None
     marked: bool = False  # True while ``mark_pending`` is in the document
+    # Who allowed or denied the approval, from the verdict (closed words only).
+    approver_source: str | None = None
+    approver_detail: str | None = None
 
 
 class _LastResult:
@@ -702,7 +705,7 @@ class _Cycle:
             raise _Stop("state_dir_unwritable") from None
         self.dirty = False
 
-    def _warn(self, reason: str, **fields: int) -> None:
+    def _warn(self, reason: str, **fields: int | str | None) -> None:
         self.lines.append(
             audit.warning_line(
                 ts=self._ts(),
@@ -724,8 +727,16 @@ class _Cycle:
         event_id: int | None,
         approved_at: datetime | None,
         note: str | None = None,
+        approver_source: str | None = None,
+        approver_detail: str | None = None,
     ) -> dict:
+        kind = (
+            self.snapshot.role_read_kind if approver_detail == "roles_unreadable" else None
+        )
         return audit.decision_line(
+            approver_source=approver_source,
+            approver_detail=approver_detail,
+            role_read_kind=kind,
             ts=self._ts(),
             host=self.deps.host,
             login=self.login,
@@ -755,7 +766,17 @@ class _Cycle:
             and e.approval_event_id != a.approval_event_id
         )
         note = "re-approved" if reapproved else None
-        self.lines.append(self._decision(reason, c.n, state, *ids, note))
+        self.lines.append(
+            self._decision(
+                reason,
+                c.n,
+                state,
+                *ids,
+                note,
+                c.approver_source,
+                c.approver_detail,
+            )
+        )
 
     def _rate_stop(self) -> _Stop:
         """A rate limit with no header to read: clamp to 3600 s (DF-51, C22)."""
@@ -837,6 +858,16 @@ class _Cycle:
             ),
             now=self.now(),
         )
+        snap = self.snapshot
+        if snap.policy.role_rule == "on" and snap.role_state in (
+            "unreadable",
+            "rate_limited",
+        ):
+            self._warn(
+                github.ROLE_UNREADABLE_REASON,
+                role_read_kind=snap.role_read_kind,
+                wait_s=snap.wait_s if snap.role_state == "rate_limited" else None,
+            )
         self._sweep()
         issues = self._discover()
         by_number = {i.number: i for i in issues}
@@ -1051,6 +1082,8 @@ class _Cycle:
             snapshot=self.snapshot,
             store_created_at=self.doc.created_at,
         )
+        c.approver_source = result.approver_source
+        c.approver_detail = result.approver_detail
         if not result.approved:
             raise _Skip(fallback or result.reason or "not_approved")
         c.approval = result
@@ -1146,6 +1179,9 @@ class _Cycle:
             cfg.project_id,
             self.snapshot,
         )
+        if mover.verdict is not None:
+            c.approver_source = mover.verdict.source
+            c.approver_detail = mover.verdict.reason
         if mover.reason is not None:
             raise _Skip(mover.reason)
         # A move that is not later than the launch, or than the replay of a lost
@@ -1922,6 +1958,34 @@ def _last_skip_reasons(log: audit.AuditLog | None) -> dict[int, str]:
     return out
 
 
+def _roles_warning(log: audit.AuditLog | None) -> dict | None:
+    """The newest ``approver_roles_unreadable`` warning of the last cycle, or None.
+
+    The warning is written before its cycle's ``cycle`` line: a warning still
+    pending at the end belongs to a cycle in progress; a ``cycle`` line settles it,
+    and a cycle with no such warning clears the last one. Same errors as
+    ``_last_skip_reasons``.
+    """
+    if log is None:
+        return None
+    try:
+        tail = log.read_tail()
+    except (OSError, ValueError, RecursionError):
+        return None
+    pending = settled = None
+    for item in tail.lines:  # oldest first
+        kind = item.get("kind")
+        if kind == "cycle":
+            settled, pending = pending, None
+        elif kind == "warning" and item.get("reason") == "approver_roles_unreadable":
+            read_kind, wait = item.get("role_read_kind"), item.get("wait_s")
+            pending = {
+                "role_read_kind": read_kind if type(read_kind) is str else None,
+                "wait_s": wait if type(wait) is int else None,
+            }
+    return pending or settled
+
+
 def status_report(
     store: Store,
     audit: audit.AuditLog | None,
@@ -2025,6 +2089,7 @@ def status_report(
         "stale": stale,
         "retry": retry,
         "cycle_streak": _streak_for(audit).as_json(),
+        "approver_roles_warning": _roles_warning(audit),
     }
 
 
diff --git a/tests/issue_watch/test_cli.py b/tests/issue_watch/test_cli.py
index c0824fb5f..98ead3ac2 100644
--- a/tests/issue_watch/test_cli.py
+++ b/tests/issue_watch/test_cli.py
@@ -908,6 +908,7 @@ def test_status_json_has_exactly_the_design_fields(
         "stale",
         "retry",
         "cycle_streak",
+        "approver_roles_warning",
     }
     assert report == {
         "healthy": True,
@@ -959,6 +960,7 @@ def test_status_json_has_exactly_the_design_fields(
             "unknown_exits": 0,
             "evidence": "missing",
         },
+        "approver_roles_warning": None,
     }
     assert runner_calls == []
 
diff --git a/tests/issue_watch/test_cycle.py b/tests/issue_watch/test_cycle.py
index 7b9fe8c20..52f778fbe 100644
--- a/tests/issue_watch/test_cycle.py
+++ b/tests/issue_watch/test_cycle.py
@@ -4379,6 +4379,8 @@ def test_a_dry_run_reports_would_launch_and_writes_nothing_but_the_shadow__fr019
         "approver_id": APPROVER_ID,
         "approval_event_id": _APPROVAL_ID,
         "approved_at": "2026-11-07T12:02:00Z",
+        "approver_source": "static",
+        "approver_detail": "allowed",
     }
     cycle_line = _the_cycle_line(lines)
     assert (cycle_line["dry_run"], cycle_line["exit"], cycle_line["gh_calls"]) == (
@@ -8358,3 +8360,147 @@ def test_a_crash_between_the_role_read_and_the_commit_keeps_the_fail_closed_answ
     res, deps = _run(tmp_path, tmp_state, world)
     assert _decisions(_lines_of(tmp_state, res)) == [(9, "not_approved")]
     assert deps.launcher.calls == [] and _entry(tmp_state, 9) is None
+
+
+# ==============================================================================
+# Issue 753, Task 10: approver detail on decision lines, the roster warning
+# ==============================================================================
+
+
+def _roles_warnings(lines) -> list[dict]:
+    return [
+        ln
+        for ln in _of_kind(lines, "warning")
+        if ln["reason"] == "approver_roles_unreadable"
+    ]
+
+
+def _status_warning(tmp_state, world):
+    store = _status_store(tmp_state)
+    log = audit.AuditLog(tmp_state.state_dir)
+    return cycle.status_report(store, log, world.clock.now())["approver_roles_warning"]
+
+
+def test_unreadable_roster_two_role_only_candidates_one_warning__t_cycle(
+    tmp_path, tmp_state, gh_world
+):
+    world, roles = _roles_world(gh_world, tmp_path)
+    roles.fail = _unreadable_roster()
+    world.issue(9, events=_ev(world, approver=_ROLE_ONLY))
+    world.issue(10, events=_ev(world, approver=_SECOND_ROLE_ONLY))
+    res, _ = _run(tmp_path, tmp_state, world)
+    lines = _lines_of(tmp_state, res)
+    decisions = _of_kind(lines, "decision")
+    assert [(d["issue"], d["reason"]) for d in decisions] == [
+        (9, "not_approved"),
+        (10, "not_approved"),
+    ]
+    for d in decisions:
+        assert d["approver_detail"] == "roles_unreadable"
+        assert d["role_read_kind"] == "gh_timeout"
+    (warning,) = _roles_warnings(lines)
+    assert warning["role_read_kind"] == "gh_timeout" and "wait_s" not in warning
+    assert lines.index(warning) < lines.index(_the_cycle_line(lines))
+
+
+def test_unreadable_roster_without_candidates_still_warns__t_cycle(
+    tmp_path, tmp_state, gh_world
+):
+    world, roles = _roles_world(gh_world, tmp_path)
+    roles.fail = _unreadable_roster()
+    res, _ = _run(tmp_path, tmp_state, world)
+    (warning,) = _roles_warnings(_lines_of(tmp_state, res))
+    assert warning["role_read_kind"] == "gh_timeout"
+
+
+def test_rate_limited_roster_warns_with_wait_and_keeps_next_permitted__t_cycle(
+    tmp_path, tmp_state, gh_world
+):
+    world, roles = _roles_world(gh_world, tmp_path)
+    roles.fail = _rate_limited_roster()
+    next_at = tmp_state.load().next_permitted_at
+    res, _ = _run(tmp_path, tmp_state, world)
+    (warning,) = _roles_warnings(_lines_of(tmp_state, res))
+    assert warning["role_read_kind"] == "rate_limited" and warning["wait_s"] == 120
+    assert tmp_state.load().next_permitted_at == next_at
+
+
+def test_accepted_and_denied_decisions_carry_source_and_detail__t_cycle(
+    tmp_path, tmp_state, gh_world
+):
+    world, _ = _roles_world(gh_world, tmp_path, maintain=[_ROLE_ONLY])
+    world.issue(9, events=_ev(world, approver=_ROLE_ONLY))
+    res, _ = _run(tmp_path, tmp_state, world)
+    (role_line,) = _of_kind(_lines_of(tmp_state, res), "decision")
+    assert role_line["approver_source"] == "role"
+    assert "role_read_kind" not in role_line
+    world.issue(10)  # the static approver, in the next cycle (one launch per cycle)
+    world.clock.advance(60)
+    res, _ = _run(tmp_path, tmp_state, world)
+    by_issue = {d["issue"]: d for d in _of_kind(_lines_of(tmp_state, res), "decision")}
+    assert by_issue[10]["approver_source"] == "static"
+    world2, _ = _roles_world(
+        gh_world,
+        tmp_path,
+        maintain=[_ROLE_ONLY],
+        approval_excluded_ids=frozenset({_ROLE_ONLY}),
+    )
+    world2.issue(9, events=_ev(world2, approver=_ROLE_ONLY))
+    state2 = record.init_state(tmp_path / "state2", FIXED_NOW)
+    res = cycle.run_cycle(world2.deps(tmp_path, state2), False)
+    (denied,) = _of_kind(_lines_of(state2, res), "decision")
+    assert denied["reason"] == "not_approved"
+    assert denied["approver_detail"] == "excluded"
+
+
+def test_rule_off_writes_no_warning_and_only_source_and_detail__t_off(
+    tmp_path, tmp_state, gh_world
+):
+    world = gh_world()
+    world.issue(9)
+    res, _ = _run(tmp_path, tmp_state, world)
+    lines = _lines_of(tmp_state, res)
+    assert _roles_warnings(lines) == []
+    (d,) = _of_kind(lines, "decision")
+    assert d["approver_source"] == "static" and d["approver_detail"] == "allowed"
+    assert "role_read_kind" not in d
+    assert _status_warning(tmp_state, world) is None
+
+
+def test_status_roster_warning_follows_the_last_cycle__t_status(
+    tmp_path, tmp_state, gh_world
+):
+    world, roles = _roles_world(gh_world, tmp_path)
+    roles.fail = _unreadable_roster()
+    _run(tmp_path, tmp_state, world)  # an outage cycle with no candidate
+    assert _status_warning(tmp_state, world) == {
+        "role_read_kind": "gh_timeout",
+        "wait_s": None,
+    }
+    world.clock.advance(60)
+    roles.fail = _rate_limited_roster()
+    _run(tmp_path, tmp_state, world)
+    assert _status_warning(tmp_state, world) == {
+        "role_read_kind": "rate_limited",
+        "wait_s": 120,
+    }
+    world.clock.advance(300)
+    roles.fail = None
+    _run(tmp_path, tmp_state, world)  # a readable roster clears it
+    assert _status_warning(tmp_state, world) is None
+
+
+def test_status_roster_warning_pending_cycle_in_progress__t_status(tmp_state):
+    log = audit.AuditLog(tmp_state.state_dir)
+    log.append(
+        audit.warning_line(
+            ts="2026-11-07T12:00:00Z",
+            host="h",
+            login="l",
+            cycle_id="a" * 32,
+            dry_run=False,
+            reason="approver_roles_unreadable",
+            role_read_kind="gh_timeout",
+        )
+    )
+    assert cycle._roles_warning(log) == {"role_read_kind": "gh_timeout", "wait_s": None}
diff --git a/tests/issue_watch/test_no_text.py b/tests/issue_watch/test_no_text.py
index 073eea836..46b24e796 100644
--- a/tests/issue_watch/test_no_text.py
+++ b/tests/issue_watch/test_no_text.py
@@ -77,8 +77,10 @@ CLOSED_KEYS = {
     "cycle": _COMMON_KEYS
     | {"exit", "gh_calls", "duration_ms", "discovery_count", "clock_skew_s"},
     "decision": _COMMON_KEYS
-    | {"issue", "approver_id", "approval_event_id", "approved_at", "state", "note"},
-    "warning": _COMMON_KEYS | {"issue", "discovery_count", "clock_skew_s"},
+    | {"issue", "approver_id", "approval_event_id", "approved_at", "state", "note"}
+    | {"approver_source", "approver_detail", "role_read_kind"},
+    "warning": _COMMON_KEYS
+    | {"issue", "discovery_count", "clock_skew_s", "role_read_kind", "wait_s"},
 }
 FALLBACK_KEYS = {"kind", "ts", "host", "exit", "reason"}
 

Codegraph context: index_state=fresh checked_at=2026-12-03T14:47:32Z worktree_root=/home/coder/workspaces/worktrees/IronClaude/issue-753 projectPath=/home/coder/workspaces/worktrees/IronClaude/issue-753
call codegraph only when index_state: fresh, never to widen scope
Q2b: changed behaviour: cycle.py `_Cand` (two new optional fields), `_decision`/`_issue_line` (extra audit fields), `_warn` (str fields), `status_report` (new key approver_roles_warning), cli.py `_print_status`. Dependents outside the touched set: audit.py decision_line/warning_line (Task 3, already accepts the fields), tests/issue_watch/test_cli.py and test_no_text.py (in touched set). status_report callers: cli.py status verb only.

Delta diff from the previous reviewed tree (empty on the first review): diff --git a/tests/issue_watch/test_cycle.py b/tests/issue_watch/test_cycle.py
index d5ea32586..52f778fbe 100644
--- a/tests/issue_watch/test_cycle.py
+++ b/tests/issue_watch/test_cycle.py
@@ -8360,3 +8360,147 @@ def test_a_crash_between_the_role_read_and_the_commit_keeps_the_fail_closed_answ
     res, deps = _run(tmp_path, tmp_state, world)
     assert _decisions(_lines_of(tmp_state, res)) == [(9, "not_approved")]
     assert deps.launcher.calls == [] and _entry(tmp_state, 9) is None
+
+
+# ==============================================================================
+# Issue 753, Task 10: approver detail on decision lines, the roster warning
+# ==============================================================================
+
+
+def _roles_warnings(lines) -> list[dict]:
+    return [
+        ln
+        for ln in _of_kind(lines, "warning")
+        if ln["reason"] == "approver_roles_unreadable"
+    ]
+
+
+def _status_warning(tmp_state, world):
+    store = _status_store(tmp_state)
+    log = audit.AuditLog(tmp_state.state_dir)
+    return cycle.status_report(store, log, world.clock.now())["approver_roles_warning"]
+
+
+def test_unreadable_roster_two_role_only_candidates_one_warning__t_cycle(
+    tmp_path, tmp_state, gh_world
+):
+    world, roles = _roles_world(gh_world, tmp_path)
+    roles.fail = _unreadable_roster()
+    world.issue(9, events=_ev(world, approver=_ROLE_ONLY))
+    world.issue(10, events=_ev(world, approver=_SECOND_ROLE_ONLY))
+    res, _ = _run(tmp_path, tmp_state, world)
+    lines = _lines_of(tmp_state, res)
+    decisions = _of_kind(lines, "decision")
+    assert [(d["issue"], d["reason"]) for d in decisions] == [
+        (9, "not_approved"),
+        (10, "not_approved"),
+    ]
+    for d in decisions:
+        assert d["approver_detail"] == "roles_unreadable"
+        assert d["role_read_kind"] == "gh_timeout"
+    (warning,) = _roles_warnings(lines)
+    assert warning["role_read_kind"] == "gh_timeout" and "wait_s" not in warning
+    assert lines.index(warning) < lines.index(_the_cycle_line(lines))
+
+
+def test_unreadable_roster_without_candidates_still_warns__t_cycle(
+    tmp_path, tmp_state, gh_world
+):
+    world, roles = _roles_world(gh_world, tmp_path)
+    roles.fail = _unreadable_roster()
+    res, _ = _run(tmp_path, tmp_state, world)
+    (warning,) = _roles_warnings(_lines_of(tmp_state, res))
+    assert warning["role_read_kind"] == "gh_timeout"
+
+
+def test_rate_limited_roster_warns_with_wait_and_keeps_next_permitted__t_cycle(
+    tmp_path, tmp_state, gh_world
+):
+    world, roles = _roles_world(gh_world, tmp_path)
+    roles.fail = _rate_limited_roster()
+    next_at = tmp_state.load().next_permitted_at
+    res, _ = _run(tmp_path, tmp_state, world)
+    (warning,) = _roles_warnings(_lines_of(tmp_state, res))
+    assert warning["role_read_kind"] == "rate_limited" and warning["wait_s"] == 120
+    assert tmp_state.load().next_permitted_at == next_at
+
+
+def test_accepted_and_denied_decisions_carry_source_and_detail__t_cycle(
+    tmp_path, tmp_state, gh_world
+):
+    world, _ = _roles_world(gh_world, tmp_path, maintain=[_ROLE_ONLY])
+    world.issue(9, events=_ev(world, approver=_ROLE_ONLY))
+    res, _ = _run(tmp_path, tmp_state, world)
+    (role_line,) = _of_kind(_lines_of(tmp_state, res), "decision")
+    assert role_line["approver_source"] == "role"
+    assert "role_read_kind" not in role_line
+    world.issue(10)  # the static approver, in the next cycle (one launch per cycle)
+    world.clock.advance(60)
+    res, _ = _run(tmp_path, tmp_state, world)
+    by_issue = {d["issue"]: d for d in _of_kind(_lines_of(tmp_state, res), "decision")}
+    assert by_issue[10]["approver_source"] == "static"
+    world2, _ = _roles_world(
+        gh_world,
+        tmp_path,
+        maintain=[_ROLE_ONLY],
+        approval_excluded_ids=frozenset({_ROLE_ONLY}),
+    )
+    world2.issue(9, events=_ev(world2, approver=_ROLE_ONLY))
+    state2 = record.init_state(tmp_path / "state2", FIXED_NOW)
+    res = cycle.run_cycle(world2.deps(tmp_path, state2), False)
+    (denied,) = _of_kind(_lines_of(state2, res), "decision")
+    assert denied["reason"] == "not_approved"
+    assert denied["approver_detail"] == "excluded"
+
+
+def test_rule_off_writes_no_warning_and_only_source_and_detail__t_off(
+    tmp_path, tmp_state, gh_world
+):
+    world = gh_world()
+    world.issue(9)
+    res, _ = _run(tmp_path, tmp_state, world)
+    lines = _lines_of(tmp_state, res)
+    assert _roles_warnings(lines) == []
+    (d,) = _of_kind(lines, "decision")
+    assert d["approver_source"] == "static" and d["approver_detail"] == "allowed"
+    assert "role_read_kind" not in d
+    assert _status_warning(tmp_state, world) is None
+
+
+def test_status_roster_warning_follows_the_last_cycle__t_status(
+    tmp_path, tmp_state, gh_world
+):
+    world, roles = _roles_world(gh_world, tmp_path)
+    roles.fail = _unreadable_roster()
+    _run(tmp_path, tmp_state, world)  # an outage cycle with no candidate
+    assert _status_warning(tmp_state, world) == {
+        "role_read_kind": "gh_timeout",
+        "wait_s": None,
+    }
+    world.clock.advance(60)
+    roles.fail = _rate_limited_roster()
+    _run(tmp_path, tmp_state, world)
+    assert _status_warning(tmp_state, world) == {
+        "role_read_kind": "rate_limited",
+        "wait_s": 120,
+    }
+    world.clock.advance(300)
+    roles.fail = None
+    _run(tmp_path, tmp_state, world)  # a readable roster clears it
+    assert _status_warning(tmp_state, world) is None
+
+
+def test_status_roster_warning_pending_cycle_in_progress__t_status(tmp_state):
+    log = audit.AuditLog(tmp_state.state_dir)
+    log.append(
+        audit.warning_line(
+            ts="2026-11-07T12:00:00Z",
+            host="h",
+            login="l",
+            cycle_id="a" * 32,
+            dry_run=False,
+            reason="approver_roles_unreadable",
+            role_read_kind="gh_timeout",
+        )
+    )
+    assert cycle._roles_warning(log) == {"role_read_kind": "gh_timeout", "wait_s": None}
Earlier blocking findings of this start (empty on the first review): F1.1 ac=T10.AC1 at=tests/issue_watch/test_cycle.py:4379 anchor="An unreadable roster with two role-only approved candidates gives two `not_approved` decision lines, each with `approver_detail` `roles_unreadable` and the read kind, and exactly one `approver_roles_unreadable` warning line." chk=y,n,n,n family=missing-cycle-status-tests fix=add the cycle scenarios to tests/issue_watch/test_cycle.py and the status scenarios covering T10.AC1 to T10.AC5 covers="T10.AC1 to T10.AC5": no test pins AC1 to AC5.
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
