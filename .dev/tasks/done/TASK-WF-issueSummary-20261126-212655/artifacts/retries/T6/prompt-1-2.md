0aeca64f8475be3b0569203a8e423e37d1b78240
Review one task for spec compliance.

Task brief: (Task 6 of the plan; AC ids T6.AC1, T6.AC2, ... in order of the Acceptance criteria list)
## Task 6: Wire the source check, the re-arm, the Status record and the level none skip into the watcher cycle

Depends on: Task 3, Task 4, Task 5

Edit `src/superclaude/cli/issue_watch/cycle.py`. In `_examine` (line 976): for a `claimed` entry read the Project item; when its Status is Implement (a) end with `implement_level_none` when the Pipeline is None or empty, (b) apply `predicates.implement_source_check` with the stored `seen_status`, (c) read `advance_marker_comments` and refuse with `implement_coordinator_move` when `advance_marker_newer(..., since=<observed time of the stored seen_status>)`, and (d) call `record.rearm`, re-read `e` and `state` (lines 979 to 980) and continue through the existing owner, approval, label and edit checks. The two `_hit` calls (lines 972 and 1009) receive `max(approval.approved_at, rearmed.get(n))` as their floor. For a first claim at Implement apply (a) and (b) after `project_check` (line 1025). Record each observed Status other than Implement with `record.set_seen_status` whenever `_examine` reads a Project item; record Implement only in `_launch` right after `record.mark_pending` (line 1184) succeeds. When `_examine` leaves the issue through a skip or a stop before `mark_pending`, only this issue's re-arm effects (the entry, the `rearmed` floor and the `consumed_log` entry) are undone; `next_permitted_at` and every other global field are kept (M-06); persist the maps in `_commit_store` (line 1223). `_revalidate` (line 1055) repeats the source check against the value stored before this cycle. Do not change `_launch` ordering, the day cap, the origin check or the gate at line 1032. Add tests to `tests/issue_watch/test_cycle.py` using the `gh_world` fixture: Implement from each of Backlog, Ready and In review launches with the prompt `--stage implement`, also when the first run's claim marker is on the issue (B1); the two-cycle sequence In review then Implement launches once and a third cycle does not launch again (B2); `day_cap_count` is unchanged by the re-arm (B3); from Research, Spec, Plan, Debug, Done and an unseen state nothing launches; Spec then Plan then Implement driven by the coordinator never launches and an advance marker newer than the last non-Implement observation ends `implement_coordinator_move` while a person's move after an old marker still launches (B4); a skip or stop (budget exhausted, day cap, marker unreadable, rate limit) after the move undoes only the re-arm effects and a later cycle launches without another move (F-04, M-03); a revalidation failure before `mark_pending` leaves `seen_status` at In review so the retry after backoff launches (F-04); a transient or prompt-invalid launch failure (`_fail`) leaves a `failed` entry with `seen_status` still In review that retries after the backoff and is abandoned after three attempts as today, recovered by `reset` (M-03); Pipeline None ends `implement_level_none`; an unapproved, unassigned, unlabelled or edited-after-approval issue does not launch; approval granted after the move fails closed with `implement_source_unknown`; a Status moved between examine and launch ends `revalidation_failed`; with the gate set to False level worktree still ends `level_gated`; a rate limit after the re-arm restores eligibility and the next cycle is rate-limited, with `next_permitted_at` kept (M-06).

Acceptance criteria:
- An approved, assigned, labelled issue seen at In review in one cycle and at Implement in the next launches once with the closed prompt although its earlier run's claim marker is on the issue.
- A skip or stop before `mark_pending` undoes only this issue's re-arm effects and the next cycle launches; a `_fail` path (transient or prompt invalid) leaves a `failed` entry with `seen_status` still In review that retries after the backoff and is abandoned after three attempts as today (M-03); the dry run (`would_launch`) and the real run agree for the same store state.
- `tests/issue_watch/test_cycle.py`, `test_cli.py`, `test_cli_e2e.py`, `test_crash_injection.py`, `test_security_invariants.py` and `test_no_text.py` pass; `_candidates` (line 846) and `_launch` keep their signatures and no issue text reaches the prompt.

Global constraints:
## Constraints

- Every Project write stays with the coordinator under the issue's grant row. The launched agent only writes closed files under `.dev/issues/<N>/`; it never posts, labels or edits a Project field.
- Approval, assignment, trigger-label, approval-label and edit checks (`predicates.approval_of`, `predicates.is_intended_owner`, `predicates.unchanged_since`, `cycle._revalidate`) are not weakened. A person's comment or edit after the first approval still voids it (`edited_after_approval`); a re-run then needs a new approval and the design note says so.
- The ship gate `GOVERNED_LEVELS_ALLOWED` in `src/superclaude/cli/issue_watch/launch.py` is not changed. The file holds `True` (opened 2026-11-25); the summary's `False` is out of date. Implement obeys the same gate as the other Statuses.
- A missing or ambiguous tasklist stops the run with outcome `blocked`; no task selects a tasklist by name pattern, date or guess.
- Edit only under `src/superclaude/`, `plugins/superclaude/hooks/`, `tests/` and `docs/`. The `.claude/` copies are produced by `make sync-dev`.
- Automated checks use fake `gh` and Orca runners (the `World` helper of `tests/issue_pipeline/test_complete.py`, the `gh_world` fixture of `tests/issue_watch/test_cycle.py`, the harness of `tests/hooks/test_launch_level_guard.py`); no live issue or Project is touched.
- Coverage of the issue's acceptance criteria: Implement trigger and source Statuses (Tasks 2 to 6, 8), Full from Research, Spec, Plan and Implement (Tasks 8, 9, 11, 14), Full + Submit (Tasks 8, 9), Worktree to In review (Tasks 8, 10, 14), move out of In review (Tasks 6, 12, 14), in-session go-ahead (Tasks 9, 11, 12, 14). Findings: B1 to B3 in Tasks 3 and 6; B4 in Tasks 5, 6, 11; B5 and B6 in Tasks 8, 9, 14; B7 in Task 9; B8 and B9 in Task 8; B10 in Task 12; F-01 in Tasks 9 and 14; F-02 in Tasks 8, 9 and 14; F-03 in Task 12; F-04 in Task 6; F-05 in Tasks 9 and 14; F-06 in Task 13.
Start sha: 0aeca64f8475be3b0569203a8e423e37d1b78240
Diff against the start snapshot:
diff --git a/src/superclaude/cli/issue_watch/cycle.py b/src/superclaude/cli/issue_watch/cycle.py
index fc068bee2..5e0a8f6ef 100644
--- a/src/superclaude/cli/issue_watch/cycle.py
+++ b/src/superclaude/cli/issue_watch/cycle.py
@@ -550,6 +550,11 @@ class _Cand:
     approval: ApprovalResult | None = None
     item: predicates.ProjectItem | None = None  # the live Project item examined
     launching: bool = False  # True once the issue passed every GitHub check
+    # The Status the watcher had stored for the issue before this cycle (issue 891).
+    seen_prior: tuple[str, datetime] | None = None
+    # What undoes a re-arm: the removed ``claimed`` entry and the old floor.
+    undo: tuple[Entry, datetime | None] | None = None
+    marked: bool = False  # True while ``mark_pending`` is in the document
 
 
 class _LastResult:
@@ -854,8 +859,10 @@ class _Cycle:
             try:
                 reason, state = self._examine(c)
             except _Skip as skip:
+                self._undo_rearm(c)
                 reason, state = skip.reason, None
             except _Stop as stop:
+                self._undo_rearm(c)
                 # Gate C fix C-2 (strict DF-41): the candidate that ends the cycle
                 # gets no decision line; the cycle line carries the stop reason.
                 if stop.stamp:
@@ -969,17 +976,114 @@ class _Cycle:
         )
         events = self._events(c.n, fallback)
         approval = self._approve(c, events, fallback)
-        if self._hit(markers, None, approval.approved_at):
+        if self._hit(markers, None, self._floor(c.n, approval.approved_at)):
             return self._claim(c, approval)
         raise _Skip(fallback)
 
+    def _floor(self, n: int, approved_at: datetime | None) -> datetime | None:
+        """The marker floor of issue ``n``: the approval or a later re-arm (B1)."""
+        assert self.doc is not None
+        armed = self.doc.rearmed.get(n)
+        if armed is None or approved_at is None:
+            return approved_at
+        return max(approved_at, armed)
+
+    def _observe(self, c: _Cand, items: object) -> predicates.ProjectItem | None:
+        """Record the live item's Status (never Implement) and return the item."""
+        assert self.doc is not None
+        item = predicates.live_item(items, self.deps.config.project_id)  # type: ignore[arg-type]
+        if item is not None and item.status_name not in (None, "Implement"):
+            numbers = [i.number for i in self.discovered or ()]
+            self._set(
+                record.set_seen_status(
+                    self.doc, c.n, item.status_name, self.now(), numbers
+                )
+            )
+        return item
+
+    def _implement_gate(self, c: _Cand, item: predicates.ProjectItem) -> None:
+        """Level none and the source check of an Implement item (issue 891)."""
+        if item.status_name != "Implement":
+            return
+        if item.pipeline_name in (None, "", "None"):
+            raise _Skip("implement_level_none")
+        seen = c.seen_prior[0] if c.seen_prior is not None else None
+        why = predicates.implement_source_check(item.status_name, seen)
+        if why is not None:
+            raise _Skip(why)
+
+    def _rearm(self, c: _Cand, e: Entry) -> None:
+        """A person's move to Implement re-arms a ``claimed`` entry (B1 to B4)."""
+        d, cfg = self.deps, self.deps.config
+        assert self.doc is not None and c.seen_prior is not None
+        markers = self._val(
+            github.advance_marker_comments(
+                d.runner, self.budget, c.n, self._tf, repo=cfg.repo
+            )
+        )
+        if predicates.advance_marker_newer(
+            markers,  # type: ignore[arg-type]
+            self.login or "",
+            c.seen_prior[1],
+        ):
+            raise _Skip("implement_coordinator_move")
+        before = self.doc.rearmed.get(c.n)
+        self._set(record.rearm(self.doc, c.n, self.now()))
+        c.undo = (e, before)
+
+    def _undo_rearm(self, c: _Cand) -> None:
+        """Undo only this issue's re-arm effects when it ends before ``mark_pending``.
+
+        The entry, the ``rearmed`` floor and the ``consumed_log`` time go back;
+        ``next_permitted_at`` and every other global field stay as they are (M-06).
+        """
+        if c.undo is None or c.marked:
+            return
+        assert self.doc is not None
+        entry, before = c.undo
+        c.undo = None
+        doc = self.doc
+        rearmed = {k: v for k, v in doc.rearmed.items() if k != c.n}
+        if before is not None:
+            rearmed[c.n] = before
+        log = list(doc.consumed_log)
+        if entry.consumed_at is not None and entry.consumed_at in log:
+            log.remove(entry.consumed_at)
+        self._set(
+            replace(
+                doc,
+                entries={**doc.entries, c.n: entry},
+                rearmed=rearmed,
+                consumed_log=tuple(log),
+            )
+        )
+
     def _examine(self, c: _Cand) -> tuple[str, str | None]:
         """Steps 10 and 11 for one candidate: ``(reason, entry state or None)``."""
         d, cfg = self.deps, self.deps.config
+        assert self.doc is not None
         e = c.entry
         state = e.state if e is not None else None
-        if state in ("claimed", "pending"):
+        c.seen_prior = self.doc.seen_status.get(c.n)
+        items: object = None
+        if state == "pending":
             raise _Skip("already_dispatched")
+        if e is not None and state == "claimed":
+            # Issue 891: a claimed issue is read once per cycle. Only a person's
+            # move to Implement re-arms it; every other Status stays dispatched.
+            items = self._val(
+                github.project_items(
+                    d.runner, self.budget, c.n, self._tf, repo=cfg.repo
+                ),
+                "already_dispatched",
+            )
+            live = self._observe(c, items)
+            if live is None or live.status_name != "Implement":
+                raise _Skip("already_dispatched")
+            self._implement_gate(c, live)
+            self._rearm(c, e)
+            e = None
+            state = None
         if e is not None and (
             state in ("launched", "unknown")
             or (state == "abandoned" and e.pending_at is not None)
@@ -1006,7 +1110,7 @@ class _Cycle:
         )
         events = self._events(c.n)
         approval = self._approve(c, events)
-        if self._hit(markers, None, approval.approved_at):
+        if self._hit(markers, None, self._floor(c.n, approval.approved_at)):
             return self._claim(c, approval)  # T-11, T-12
         edits = self._val(
             github.edits(d.runner, self.budget, c.n, self._tf, repo=cfg.repo)
@@ -1019,13 +1123,19 @@ class _Cycle:
         )
         if why is not None:
             raise _Skip(why)
-        items = self._val(
-            github.project_items(d.runner, self.budget, c.n, self._tf, repo=cfg.repo)
-        )
+        if items is None:  # a re-armed claim already read it this cycle
+            items = self._val(
+                github.project_items(
+                    d.runner, self.budget, c.n, self._tf, repo=cfg.repo
+                )
+            )
+        live = self._observe(c, items)
         why = predicates.project_check(items, cfg.project_id)  # type: ignore[arg-type]
         if why is not None:
             raise _Skip(why)
-        c.item = predicates.live_item(items, cfg.project_id)  # type: ignore[arg-type]
+        c.item = live
+        assert live is not None  # project_check passed, so exactly one live item
+        self._implement_gate(c, live)
         # The ship gate (R33) sits before _launch, so a dry run's would_launch is
         # honest and a gated level touches no store and no probe.
         if (
@@ -1102,6 +1212,12 @@ class _Cycle:
             c.item.pipeline_name,
         ):
             raise _Skip("revalidation_failed")
+        # Issue 891: the source check again, against the value stored before this
+        # cycle (Implement is only recorded once mark_pending has succeeded).
+        seen = c.seen_prior[0] if c.seen_prior is not None else None
+        why = predicates.implement_source_check(item.status_name, seen)
+        if why is not None:
+            raise _Skip(why)
         return item
 
     def _fail(self, c: _Cand, reason: str) -> tuple[str, str]:
@@ -1182,11 +1298,24 @@ class _Cycle:
         )
         before_pending = self.doc  # restored whole: a partial undo fails validate
         self._set(record.mark_pending(self.doc, c.n, ctx, self.now()))
+        c.marked = True
+        # Issue 891: Implement (like every Status) is recorded only now, so a
+        # skipped or failed attempt leaves the earlier value for the retry.
+        self._set(
+            record.set_seen_status(
+                self.doc,
+                c.n,
+                item.status_name or "",
+                self.now(),
+                [i.number for i in self.discovered or ()],
+            )
+        )
         self._save()  # FR-010: durable before the launch call
         # Reflect R-1: the pending save may itself have crossed the 120 s cut-off
         # (design 647, AC-19). Put the previous document back and start no launch.
         if not self.deadline.launch_allowed():
             self._set(before_pending)
+            c.marked = False
             self._save()
             raise _Skip("budget_exhausted")
         _remember_prompt(cfg.state_dir, c.n, prompt)
diff --git a/tests/issue_watch/conftest.py b/tests/issue_watch/conftest.py
index 868fef43b..1fd56fcfb 100644
--- a/tests/issue_watch/conftest.py
+++ b/tests/issue_watch/conftest.py
@@ -517,6 +517,7 @@ _ISSUE_KEYS = frozenset(
         "listed",
         "events",
         "markers",
+        "advance_markers",
         "edits",
         "items",
         "reread",
@@ -544,6 +545,8 @@ class GhWorld:
     - ``discovered``: raw overrides of the discovery item (labels, assignees);
     - ``events``: G3 items from ``label_event`` (default ``default_events``);
     - ``markers``: G4 items from ``marker_comment`` (default none);
+    - ``advance_markers``: the G4 read of the advance marker (default none), the
+      same items; the ``advance`` call fails like ``comments``;
     - ``edits``: ``created_at``, ``edited_at`` and ``comments`` (list of
       ``{id, author, created_at, edited_at}``); default the fixture as it is;
     - ``items``: Project items (list of ``{project_id, status, archived}``);
@@ -613,6 +616,7 @@ class GhWorld:
             "listed": 1,
             "events": None,
             "markers": [],
+            "advance_markers": [],
             "edits": None,
             "items": None,
             "reread": None,
@@ -748,6 +752,12 @@ class GhWorld:
             script[tuple(github.argv_comments(n, page, repo))] = self._served(
                 "comments", n, lambda argv, p=page: self._comments_reply(argv, n, p)
             )
+            advance = github.argv_comments(
+                n, page, repo, cycle.predicates.ADVANCE_MARKER_PREFIX
+            )
+            script[tuple(advance)] = self._served(
+                "advance", n, lambda argv, p=page: self._advance_reply(argv, n, p)
+            )
         script[tuple(github.argv_approval_events(n, None, repo))] = self._served(
             "approval_events", n, lambda argv: self._approval_reply(argv, n)
         )
@@ -897,6 +907,9 @@ class GhWorld:
     ) -> CommandResult:
         return self._paged(argv, self.issues[n]["markers"], page)
 
+    def _advance_reply(self, argv: tuple[str, ...], n: int, page: int) -> CommandResult:
+        return self._paged(argv, self.issues[n]["advance_markers"], page)
+
     def _edits_payload(self, n: int) -> dict:
         payload = load_fixture("graphql_edits.json")["payload"]
         spec = self.issues[n]["edits"]
diff --git a/tests/issue_watch/test_cycle.py b/tests/issue_watch/test_cycle.py
index 3adb4b3d4..9abe8ad08 100644
--- a/tests/issue_watch/test_cycle.py
+++ b/tests/issue_watch/test_cycle.py
@@ -2198,7 +2198,10 @@ def test_a_launch_does_not_start_when_the_pending_save_crosses_120_s__fr011_ac19
     assert deps.launcher.calls == []  # the launch call was never made
     pending, restored = store.saved[0], store.saved[1]
     assert (pending.entries[9].state, pending.entries[9].launches) == ("pending", 1)
-    assert restored == before  # the whole document, not field by field
+    # The whole document, not field by field; the Status observed at examine
+    # (before the pending write) is the only difference (issue 891).
+    assert restored.seen_status == {9: ("Research", CYCLE_NOW)}
+    assert restored == replace(before, seen_status=restored.seen_status)
     assert 9 not in restored.entries  # no entry, so launches 0
     lines = _lines_of(tmp_state, res)
     (decision,) = _of_kind(lines, "decision")
@@ -2402,6 +2405,13 @@ def _trace(world) -> list[str]:
         for page in range(1, github.PAGE_CAP + 1):
             names[tuple(github.argv_events(n, page))] = f"events:{n}"
             names[tuple(github.argv_comments(n, page))] = f"comments:{n}"
+            names[
+                tuple(
+                    github.argv_comments(
+                        n, page, github.REPO, cycle.predicates.ADVANCE_MARKER_PREFIX
+                    )
+                )
+            ] = f"advance:{n}"
         names[tuple(github.argv_approval_events(n))] = f"approval:{n}"
         names[tuple(github.argv_edits(n))] = f"edits:{n}"
         names[tuple(github.argv_project_items(n))] = f"items:{n}"
@@ -2776,7 +2786,7 @@ def test_an_unreadable_issue_skips_and_the_next_one_is_still_examined__fr007_fr0
     )
 
 
-@pytest.mark.parametrize("status", ["Research", "Spec", "Plan", "Implement", "Debug"])
+@pytest.mark.parametrize("status", ["Research", "Spec", "Plan", "Debug"])
 def test_the_prompt_sent_names_the_stage_of_the_issues_status__r23(
     tmp_path, tmp_state, gh_world, status
 ):
@@ -3049,16 +3059,19 @@ def test_a_dispatched_entry_without_a_fresh_marker_skips_already_dispatched__fr0
     assert deps.launcher.calls == []
 
 
-def test_a_claimed_entry_skips_already_dispatched_without_a_call__fr009(
+def test_a_claimed_entry_skips_already_dispatched_after_one_project_read__fr009(
     tmp_path, tmp_state, gh_world
 ):
+    """Issue 891: a claimed entry costs one Project read; a Status other than
+    Implement keeps it dispatched and is recorded as the last seen Status."""
     world = gh_world()
     world.issue(9)
     seeded = _seed(tmp_state, 9, "claimed", _PENDING_AT)
     res, deps = _run(tmp_path, tmp_state, world)
     assert _decisions(_lines_of(tmp_state, res)) == [(9, "already_dispatched")]
-    assert _reads(world, 9) == []
+    assert _reads(world, 9) == ["items"]
     assert _entry(tmp_state, 9) == seeded
+    assert tmp_state.load().seen_status == {9: ("Research", CYCLE_NOW)}
     assert deps.launcher.calls == []
 
 
@@ -5386,3 +5399,453 @@ def test_attempted_issue_is_none_for_a_spawn_error_and_for_no_launch(
     empty = gh_world()
     res, _ = _run(tmp_path, tmp_state, empty)
     assert (res.attempted_issue, res.launched_issue) == (None, None)
+
+
+# --- Issue 891, Task 6: the Implement Status in the watcher cycle -------------------
+# The source check, the re-arm of a claimed entry, the Status record, the level none skip
+# and the undo of a re-arm that ends before mark_pending.
+
+_PROMPT = "/sc:issue --claim 9 --pipeline worktree --stage implement"
+_SEEN_AT = CYCLE_NOW - timedelta(minutes=5)
+
+
+def _world(gh_world, status="Implement", pipeline="Worktree", markers=None, **spec):
+    """Issue 9, approved and assigned; the first run's claim marker is on it."""
+    world = gh_world()
+    world.issue(
+        9,
+        items=[{"status": status, "pipeline": pipeline}],
+        markers=[_mark(_T_MARK)] if markers is None else markers,
+        **spec,
+    )
+    return world
+
+
+def _status(world, status, pipeline="Worktree"):
+    world.update(9, items=[{"status": status, "pipeline": pipeline}])
+
+
+def _claimed_run(tmp_state, *, seen="In review", seen_at=_SEEN_AT):
+    """The store after a first run: a ``claimed`` entry with its ``consumed_at``."""
+    _seed(tmp_state, 9, "launched", _PENDING_AT)
+    doc = record.mark_claimed(tmp_state.load(), 9, _PENDING_AT + timedelta(minutes=1))
+    if seen is not None:
+        doc = record.set_seen_status(doc, 9, seen, seen_at)
+    tmp_state.save(doc)
+    return doc.entries[9]
+
+
+def _fresh(tmp_state, seen):
+    """No entry; the watcher last saw ``seen`` (None: no record)."""
+    if seen is not None:
+        _seed_doc(tmp_state, seen_status={9: (seen, _SEEN_AT)})
+
+
+def _prompts(deps):
+    return [call[2] for call in deps.launcher.calls]
+
+
+def _untouched(tmp_state, seeded, before):
+    """The re-arm effects are gone; the entry, the floor and the log are as before."""
+    after = tmp_state.load()
+    assert after.entries == before.entries
+    assert after.entries.get(9) == seeded
+    assert after.rearmed == before.rearmed
+    assert after.consumed_log == before.consumed_log
+    return after
+
+
+# -- B1, B2, B3: the launch from each source Status ---------------------------
+
+
+@pytest.mark.parametrize("source", ["Backlog", "Ready", "In review"])
+def test_implement_from_a_source_status_launches_with_the_first_runs_marker_on_the_issue__b1(
+    tmp_path, tmp_state, gh_world, source
+):
+    world = _world(gh_world)
+    _claimed_run(tmp_state, seen=source)
+    res, deps = _run(tmp_path, tmp_state, world)
+    assert _decisions(_lines_of(tmp_state, res)) == [(9, "launched")]
+    assert _prompts(deps) == [_PROMPT]
+    assert _reads(world, 9)[:2] == ["items", "advance"]
+    doc = tmp_state.load()
+    assert doc.entries[9].state == "launched"
+    assert doc.rearmed == {9: CYCLE_NOW}
+    assert doc.seen_status[9] == ("Implement", CYCLE_NOW)  # only after mark_pending
+
+
+def test_in_review_then_implement_launches_once_and_a_third_cycle_does_not__b2(
+    tmp_path, tmp_state, gh_world
+):
+    world = _world(gh_world, status="In review")
+    _claimed_run(tmp_state, seen=None)
+    res, deps = _run(tmp_path, tmp_state, world)  # cycle 1: only observed
+    assert _decisions(_lines_of(tmp_state, res)) == [(9, "already_dispatched")]
+    assert deps.launcher.calls == []
+    assert tmp_state.load().seen_status[9] == ("In review", CYCLE_NOW)
+    world.clock.advance(60)
+    _status(world, "Implement")
+    res, deps = _run(tmp_path, tmp_state, world)  # cycle 2: the person's move
+    assert _decisions(_lines_of(tmp_state, res)) == [(9, "launched")]
+    assert _prompts(deps) == [_PROMPT]
+    world.clock.advance(60)
+    res, deps = _run(tmp_path, tmp_state, world)  # cycle 3: nothing new
+    assert _decisions(_lines_of(tmp_state, res)) == [(9, "already_dispatched")]
+    assert deps.launcher.calls == []
+
+
+def test_the_rearm_leaves_the_day_cap_count_unchanged__b3(
+    tmp_path, tmp_state, gh_world
+):
+    world = _world(gh_world)
+    _claimed_run(tmp_state)
+    _day_cap_entries(tmp_state, [CYCLE_NOW - _HOUR] * 4)
+    assert record.day_cap_count(tmp_state.load(), CYCLE_NOW) == 5
+    res, _ = _run(tmp_path, tmp_state, world)
+    assert _decisions(_lines_of(tmp_state, res)) == [(9, "launched")]
+    doc = tmp_state.load()
+    assert _PENDING_AT in doc.consumed_log  # the first run still counts, once
+    assert record.day_cap_count(doc, CYCLE_NOW) == 6  # 5 before plus the new launch
+
+
+def test_a_full_day_cap_ends_day_cap_and_the_rearm_is_undone__b3(
+    tmp_path, tmp_state, gh_world
+):
+    world = _world(gh_world)
+    seeded = _claimed_run(tmp_state)
+    _day_cap_entries(tmp_state, [CYCLE_NOW - _HOUR] * 5)
+    before = tmp_state.load()
+    assert record.day_cap_count(before, CYCLE_NOW) == 6
+    res, deps = _run(tmp_path, tmp_state, world)
+    assert _decisions(_lines_of(tmp_state, res)) == [(9, "day_cap")]
+    assert deps.launcher.calls == []
+    after = _untouched(tmp_state, seeded, before)
+    assert record.day_cap_count(after, CYCLE_NOW) == 6
+
+
+# -- the source check ---------------------------------------------------------
+
+
+@pytest.mark.parametrize("entry", ["claimed", "none"])
+@pytest.mark.parametrize(
+    ("seen", "reason"),
+    [
+        ("Research", "implement_source_invalid"),
+        ("Spec", "implement_source_invalid"),
+        ("Plan", "implement_source_invalid"),
+        ("Debug", "implement_source_invalid"),
+        ("Done", "implement_source_invalid"),
+        (None, "implement_source_unknown"),
+    ],
+)
+def test_implement_from_any_other_or_an_unseen_status_launches_nothing(
+    tmp_path, tmp_state, gh_world, entry, seen, reason
+):
+    if entry == "claimed":
+        world = _world(gh_world)
+        seeded = _claimed_run(tmp_state, seen=seen)
+    else:
+        world = _world(gh_world, markers=[])
+        seeded = None
+        _fresh(tmp_state, seen)
+    res, deps = _run(tmp_path, tmp_state, world)
+    assert _decisions(_lines_of(tmp_state, res)) == [(9, reason)]
+    assert deps.launcher.calls == []
+    assert _entry(tmp_state, 9) == seeded
+    assert tmp_state.load().rearmed == {}
+
+
+# -- B4: the coordinator's moves ----------------------------------------------
+
+
+def test_spec_then_plan_then_implement_driven_by_the_coordinator_never_launches__b4(
+    tmp_path, tmp_state, gh_world
+):
+    world = _world(gh_world, status="Spec", pipeline="Full")
+    _claimed_run(tmp_state, seen="Research")
+    got = []
+    for status in ("Spec", "Plan", "Implement"):
+        _status(world, status, "Full")
+        world.clock.advance(60)
+        res, deps = _run(tmp_path, tmp_state, world)
+        got += _decisions(_lines_of(tmp_state, res))
+        assert deps.launcher.calls == []
+    assert got == [
+        (9, "already_dispatched"),
+        (9, "already_dispatched"),
+        (9, "implement_source_invalid"),
+    ]
+    assert _entry(tmp_state, 9).state == "claimed"
+
+
+def test_an_advance_marker_newer_than_the_last_observation_ends_implement_coordinator_move__b4(
+    tmp_path, tmp_state, gh_world
+):
+    world = _world(gh_world, advance_markers=[_mark(_SEEN_AT + timedelta(minutes=1))])
+    seeded = _claimed_run(tmp_state)
+    before = tmp_state.load()
+    res, deps = _run(tmp_path, tmp_state, world)
+    assert _decisions(_lines_of(tmp_state, res)) == [(9, "implement_coordinator_move")]
+    assert deps.launcher.calls == []
+    _untouched(tmp_state, seeded, before)
+
+
+def test_a_persons_move_after_an_old_advance_marker_still_launches__b4(
+    tmp_path, tmp_state, gh_world
+):
+    world = _world(gh_world, advance_markers=[_mark(_SEEN_AT - timedelta(minutes=10))])
+    _claimed_run(tmp_state)
+    res, deps = _run(tmp_path, tmp_state, world)
+    assert _decisions(_lines_of(tmp_state, res)) == [(9, "launched")]
+    assert _prompts(deps) == [_PROMPT]
+
+
+# -- F-04, M-03, M-06: a skip or a stop before mark_pending --------------------
+
+
+def _marker_unreadable(world):
+    world.fail("comments", "failed", n=9)
+
+
+def _edited_after_approval(world):
+    world.update(9, edits={"edited_at": T_APPROVED + timedelta(minutes=5)})
+
+
+def _budget_gone(world):
+    _on_nth(world, "comments", 9, 1, lambda: world.clock.advance(236))
+
+
+@pytest.mark.parametrize(
+    ("break_it", "mend", "reason"),
+    [
+        (_marker_unreadable, lambda w: None, "marker_unreadable"),
+        (
+            _edited_after_approval,
+            lambda w: w.update(9, edits=None),
+            "edited_after_approval",
+        ),
+        (_budget_gone, lambda w: None, "budget_exhausted"),
+    ],
+    ids=["marker_unreadable", "edited_after_approval", "budget_exhausted"],
+)
+def test_a_skip_after_the_move_undoes_the_rearm_and_a_later_cycle_launches__f04_m03(
+    tmp_path, tmp_state, gh_world, break_it, mend, reason
+):
+    world = _world(gh_world)
+    seeded = _claimed_run(tmp_state)
+    before = tmp_state.load()
+    break_it(world)
+    res, deps = _run(tmp_path, tmp_state, world)
+    assert _decisions(_lines_of(tmp_state, res)) == [(9, reason)]
+    assert deps.launcher.calls == []
+    after = _untouched(tmp_state, seeded, before)
+    assert after.seen_status[9][0] == "In review"
+    mend(world)
+    world.clock.advance(60)
+    res, deps = _run(tmp_path, tmp_state, world)  # no second move needed
+    assert _decisions(_lines_of(tmp_state, res)) == [(9, "launched")]
+    assert _prompts(deps) == [_PROMPT]
+
+
+def test_a_rate_limit_after_the_rearm_restores_eligibility_and_keeps_next_permitted_at__m06(
+    tmp_path, tmp_state, gh_world
+):
+    world = _world(gh_world)
+    seeded = _claimed_run(tmp_state)
+    before = tmp_state.load()
+    world.fail("events", "rate", n=9)
+    res, deps = _run(tmp_path, tmp_state, world)
+    assert res.reason == "rate_limit_clamped"
+    assert deps.launcher.calls == []
+    after = _untouched(tmp_state, seeded, before)
+    assert after.next_permitted_at == CYCLE_NOW + cycle._RATE_CLAMP  # kept (M-06)
+    res, deps = _run(tmp_path, tmp_state, world)  # still inside the wait
+    assert res.reason == "rate_limited"
+    assert deps.launcher.calls == []
+    world.clock.advance(cycle._RATE_CLAMP.total_seconds() + 1)
+    res, deps = _run(tmp_path, tmp_state, world)
+    assert _decisions(_lines_of(tmp_state, res)) == [(9, "launched")]
+
+
+def test_an_unlaunched_level_gate_ends_level_gated_and_undoes_the_rearm__r33(
+    tmp_path, tmp_state, gh_world, monkeypatch
+):
+    monkeypatch.setattr(cycle.launch, "GOVERNED_LEVELS_ALLOWED", False)
+    world = _world(gh_world)
+    seeded = _claimed_run(tmp_state)
+    before = tmp_state.load()
+    res, deps = _run(tmp_path, tmp_state, world)
+    assert _decisions(_lines_of(tmp_state, res)) == [(9, "level_gated")]
+    assert deps.launcher.calls == []
+    _untouched(tmp_state, seeded, before)
+
+
+@pytest.mark.parametrize("entry", ["claimed", "none"])
+def test_a_status_moved_between_examine_and_launch_ends_revalidation_failed__f04(
+    tmp_path, tmp_state, gh_world, entry
+):
+    if entry == "claimed":
+        world = _world(gh_world)
+        seeded = _claimed_run(tmp_state)
+    else:
+        world = _world(gh_world, markers=[])
+        seeded = None
+        _fresh(tmp_state, "In review")
+    before = tmp_state.load()
+    _on_nth(world, "items", 9, 2, lambda: _status(world, "Plan"))  # the re-read
+    res, deps = _run(tmp_path, tmp_state, world)
+    assert _decisions(_lines_of(tmp_state, res)) == [(9, "revalidation_failed")]
+    assert deps.launcher.calls == []
+    after = _untouched(tmp_state, seeded, before)
+    assert after.seen_status[9][0] == "In review"  # Implement is not recorded
+    _status(world, "Implement")
+    world.clock.advance(60)
+    res, deps = _run(tmp_path, tmp_state, world)
+    assert _decisions(_lines_of(tmp_state, res)) == [(9, "launched")]
+
+
+def test_a_transient_failure_retries_after_the_backoff_and_is_abandoned_after_three__m03(
+    tmp_path, tmp_state, gh_world
+):
+    world = _world(gh_world)
+    world.fail("reread", "timeout", n=9, times=3)
+    _claimed_run(tmp_state)
+    res, deps = _run(tmp_path, tmp_state, world)
+    assert _decisions(_lines_of(tmp_state, res)) == [(9, "revalidation_transient")]
+    entry = _entry(tmp_state, 9)
+    assert (entry.state, entry.attempts) == ("failed", 1)
+    assert tmp_state.load().seen_status[9][0] == "In review"
+    world.clock.advance(
+        60
+    )  # inside the backoff: the first run's marker is below the floor
+    res, deps = _run(tmp_path, tmp_state, world)
+    assert _decisions(_lines_of(tmp_state, res)) == [(9, "in_backoff")]
+    assert _entry(tmp_state, 9) == entry
+    for _ in (2, 3):
+        world.clock.advance(record.BACKOFF.total_seconds() + 1)
+        res, deps = _run(tmp_path, tmp_state, world)
+        assert deps.launcher.calls == []
+        assert tmp_state.load().seen_status[9][0] == "In review"
+    last = _entry(tmp_state, 9)
+    assert (last.state, last.attempts, last.last_reason) == (
+        "abandoned",
+        3,
+        "attempts_exhausted",
+    )
+    # recovered by reset: the retry launches on the same earlier Status
+    tmp_state.save(record.reset_entry(tmp_state.load(), 9, world.clock.now()))
+    world.clock.advance(60)
+    res, deps = _run(tmp_path, tmp_state, world)
+    assert _decisions(_lines_of(tmp_state, res)) == [(9, "launched")]
+    assert _prompts(deps) == [_PROMPT]
+
+
+def test_an_invalid_prompt_leaves_a_failed_entry_that_retries_after_the_backoff__m03(
+    tmp_path, tmp_state, gh_world
+):
+    world = _world(gh_world, pipeline="Bogus")
+    _claimed_run(tmp_state)
+    res, deps = _run(tmp_path, tmp_state, world)
+    assert _decisions(_lines_of(tmp_state, res)) == [(9, "prompt_invalid")]
+    entry = _entry(tmp_state, 9)
+    assert (entry.state, entry.attempts) == ("failed", 1)
+    assert tmp_state.load().seen_status[9][0] == "In review"
+    _status(world, "Implement")  # the Pipeline is repaired
+    world.clock.advance(record.BACKOFF.total_seconds() + 1)
+    res, deps = _run(tmp_path, tmp_state, world)
+    assert _decisions(_lines_of(tmp_state, res)) == [(9, "launched")]
+    assert _prompts(deps) == [_PROMPT]
+
+
+# -- level none and the unchanged checks --------------------------------------
+
+
+@pytest.mark.parametrize("pipeline", [None, "None"])
+def test_implement_at_level_none_ends_implement_level_none_before_any_rearm__ac(
+    tmp_path, tmp_state, gh_world, pipeline
+):
+    world = _world(gh_world, pipeline=pipeline)
+    seeded = _claimed_run(tmp_state)
+    before = tmp_state.load()
+    res, deps = _run(tmp_path, tmp_state, world)
+    assert _decisions(_lines_of(tmp_state, res)) == [(9, "implement_level_none")]
+    assert deps.launcher.calls == []
+    assert "advance" not in _reads(world, 9)  # nothing past the Status read
+    _untouched(tmp_state, seeded, before)
+
+
+@pytest.mark.parametrize(
+    ("name", "spec", "reason"),
+    [
+        ("unapproved", lambda w: {"events": _ev(w, approval=None)}, "not_approved"),
+        ("unassigned", lambda w: {"assignees": ["someone-else"]}, "assigned_other"),
+        (
+            "edited_after_approval",
+            lambda w: {"edits": {"edited_at": T_APPROVED + timedelta(minutes=5)}},
+            "edited_after_approval",
+        ),
+        ("unlabelled", lambda w: {"events": _ev(w, trigger=None)}, None),
+    ],
+)
+def test_an_issue_that_fails_a_unchanged_check_does_not_launch__ac(
+    tmp_path, tmp_state, gh_world, name, spec, reason
+):
+    world = _world(gh_world)
+    world.update(9, **spec(world))
+    seeded = _claimed_run(tmp_state)
+    before = tmp_state.load()
+    res, deps = _run(tmp_path, tmp_state, world)
+    (decision,) = _decisions(_lines_of(tmp_state, res))
+    assert decision[1] != "launched"
+    if reason is not None:
+        assert decision == (9, reason)
+    assert deps.launcher.calls == []
+    _untouched(tmp_state, seeded, before)
+
+
+def test_an_approval_granted_after_the_move_fails_closed_with_implement_source_unknown(
+    tmp_path, tmp_state, gh_world
+):
+    world = _world(gh_world, markers=[])
+    world.update(9, events=_ev(world, approval=None))
+    res, deps = _run(tmp_path, tmp_state, world)  # unapproved: Project never read
+    assert _decisions(_lines_of(tmp_state, res)) == [(9, "not_approved")]
+    assert "items" not in _reads(world, 9)
+    assert tmp_state.load().seen_status == {}
+    world.update(9, events=_ev(world))  # now approved, the move is already past
+    world.clock.advance(60)
+    res, deps = _run(tmp_path, tmp_state, world)
+    assert _decisions(_lines_of(tmp_state, res)) == [(9, "implement_source_unknown")]
+    assert deps.launcher.calls == []
+
+
+def test_every_status_read_is_recorded_but_implement__ac(tmp_path, tmp_state, gh_world):
+    world = _world(gh_world, status="In review", markers=[])
+    res, _ = _run(tmp_path, tmp_state, world)
+    assert _decisions(_lines_of(tmp_state, res)) == [(9, "project_mismatch")]
+    assert tmp_state.load().seen_status == {9: ("In review", CYCLE_NOW)}
+
+
+def test_the_dry_run_and_the_real_run_agree_for_the_same_store_state__ac(
+    tmp_path, tmp_state, gh_world
+):
+    world = _world(gh_world)
+    _claimed_run(tmp_state)
+    before = tmp_state.load()
+    res, deps = _run(tmp_path, tmp_state, world, dry_run=True)
+    assert res.would_launch == 9
+    assert deps.launcher.calls == []
+    assert tmp_state.load() == before  # a dry run writes no store
+    res, deps = _run(tmp_path, tmp_state, world)
+    assert res.launched_issue == 9
+    assert _prompts(deps) == [_PROMPT]
+
+
+def test_a_dry_run_on_a_store_no_real_cycle_has_seen_shows_the_unknown_source__ac(
+    tmp_path, tmp_state, gh_world
+):
+    world = _world(gh_world, markers=[])
+    res, deps = _run(tmp_path, tmp_state, world, dry_run=True)
+    assert res.would_launch is None
+    assert _decisions(_lines_of(tmp_state, res)) == [(9, "implement_source_unknown")]
+    assert deps.launcher.calls == []

Codegraph context: index_state: fresh, checked_at: 2026-11-29T14:09:04Z, worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-891, projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-891. Call codegraph only when index_state: fresh, never to widen scope. Q2b: dependents listed in the Q2b section below, if any.
Q2b (Grep floor): dependents of _examine/_launch/_commit_store/_candidates outside the diff: src/superclaude/cli/issue_watch/cli.py (dry-run caller), dispatch/audit paths; signatures unchanged per implementer. Implementer note: a claimed entry whose live and stored Status are both Implement ends implement_source_invalid each cycle (literal step (b)). Implementer ran tests/issue_watch/ : 3279 passed. A new test file tests/issue_watch/test_cycle_implement.py (untracked) is part of the diff below.
Delta diff from the previous reviewed tree (empty on the first review):
diff --git a/tests/issue_watch/test_cycle.py b/tests/issue_watch/test_cycle.py
index a3c53d025..9abe8ad08 100644
--- a/tests/issue_watch/test_cycle.py
+++ b/tests/issue_watch/test_cycle.py
@@ -5399,3 +5399,453 @@ def test_attempted_issue_is_none_for_a_spawn_error_and_for_no_launch(
     empty = gh_world()
     res, _ = _run(tmp_path, tmp_state, empty)
     assert (res.attempted_issue, res.launched_issue) == (None, None)
+
+
+# --- Issue 891, Task 6: the Implement Status in the watcher cycle -------------------
+# The source check, the re-arm of a claimed entry, the Status record, the level none skip
+# and the undo of a re-arm that ends before mark_pending.
+
+_PROMPT = "/sc:issue --claim 9 --pipeline worktree --stage implement"
+_SEEN_AT = CYCLE_NOW - timedelta(minutes=5)
+
+
+def _world(gh_world, status="Implement", pipeline="Worktree", markers=None, **spec):
+    """Issue 9, approved and assigned; the first run's claim marker is on it."""
+    world = gh_world()
+    world.issue(
+        9,
+        items=[{"status": status, "pipeline": pipeline}],
+        markers=[_mark(_T_MARK)] if markers is None else markers,
+        **spec,
+    )
+    return world
+
+
+def _status(world, status, pipeline="Worktree"):
+    world.update(9, items=[{"status": status, "pipeline": pipeline}])
+
+
+def _claimed_run(tmp_state, *, seen="In review", seen_at=_SEEN_AT):
+    """The store after a first run: a ``claimed`` entry with its ``consumed_at``."""
+    _seed(tmp_state, 9, "launched", _PENDING_AT)
+    doc = record.mark_claimed(tmp_state.load(), 9, _PENDING_AT + timedelta(minutes=1))
+    if seen is not None:
+        doc = record.set_seen_status(doc, 9, seen, seen_at)
+    tmp_state.save(doc)
+    return doc.entries[9]
+
+
+def _fresh(tmp_state, seen):
+    """No entry; the watcher last saw ``seen`` (None: no record)."""
+    if seen is not None:
+        _seed_doc(tmp_state, seen_status={9: (seen, _SEEN_AT)})
+
+
+def _prompts(deps):
+    return [call[2] for call in deps.launcher.calls]
+
+
+def _untouched(tmp_state, seeded, before):
+    """The re-arm effects are gone; the entry, the floor and the log are as before."""
+    after = tmp_state.load()
+    assert after.entries == before.entries
+    assert after.entries.get(9) == seeded
+    assert after.rearmed == before.rearmed
+    assert after.consumed_log == before.consumed_log
+    return after
+
+
+# -- B1, B2, B3: the launch from each source Status ---------------------------
+
+
+@pytest.mark.parametrize("source", ["Backlog", "Ready", "In review"])
+def test_implement_from_a_source_status_launches_with_the_first_runs_marker_on_the_issue__b1(
+    tmp_path, tmp_state, gh_world, source
+):
+    world = _world(gh_world)
+    _claimed_run(tmp_state, seen=source)
+    res, deps = _run(tmp_path, tmp_state, world)
+    assert _decisions(_lines_of(tmp_state, res)) == [(9, "launched")]
+    assert _prompts(deps) == [_PROMPT]
+    assert _reads(world, 9)[:2] == ["items", "advance"]
+    doc = tmp_state.load()
+    assert doc.entries[9].state == "launched"
+    assert doc.rearmed == {9: CYCLE_NOW}
+    assert doc.seen_status[9] == ("Implement", CYCLE_NOW)  # only after mark_pending
+
+
+def test_in_review_then_implement_launches_once_and_a_third_cycle_does_not__b2(
+    tmp_path, tmp_state, gh_world
+):
+    world = _world(gh_world, status="In review")
+    _claimed_run(tmp_state, seen=None)
+    res, deps = _run(tmp_path, tmp_state, world)  # cycle 1: only observed
+    assert _decisions(_lines_of(tmp_state, res)) == [(9, "already_dispatched")]
+    assert deps.launcher.calls == []
+    assert tmp_state.load().seen_status[9] == ("In review", CYCLE_NOW)
+    world.clock.advance(60)
+    _status(world, "Implement")
+    res, deps = _run(tmp_path, tmp_state, world)  # cycle 2: the person's move
+    assert _decisions(_lines_of(tmp_state, res)) == [(9, "launched")]
+    assert _prompts(deps) == [_PROMPT]
+    world.clock.advance(60)
+    res, deps = _run(tmp_path, tmp_state, world)  # cycle 3: nothing new
+    assert _decisions(_lines_of(tmp_state, res)) == [(9, "already_dispatched")]
+    assert deps.launcher.calls == []
+
+
+def test_the_rearm_leaves_the_day_cap_count_unchanged__b3(
+    tmp_path, tmp_state, gh_world
+):
+    world = _world(gh_world)
+    _claimed_run(tmp_state)
+    _day_cap_entries(tmp_state, [CYCLE_NOW - _HOUR] * 4)
+    assert record.day_cap_count(tmp_state.load(), CYCLE_NOW) == 5
+    res, _ = _run(tmp_path, tmp_state, world)
+    assert _decisions(_lines_of(tmp_state, res)) == [(9, "launched")]
+    doc = tmp_state.load()
+    assert _PENDING_AT in doc.consumed_log  # the first run still counts, once
+    assert record.day_cap_count(doc, CYCLE_NOW) == 6  # 5 before plus the new launch
+
+
+def test_a_full_day_cap_ends_day_cap_and_the_rearm_is_undone__b3(
+    tmp_path, tmp_state, gh_world
+):
+    world = _world(gh_world)
+    seeded = _claimed_run(tmp_state)
+    _day_cap_entries(tmp_state, [CYCLE_NOW - _HOUR] * 5)
+    before = tmp_state.load()
+    assert record.day_cap_count(before, CYCLE_NOW) == 6
+    res, deps = _run(tmp_path, tmp_state, world)
+    assert _decisions(_lines_of(tmp_state, res)) == [(9, "day_cap")]
+    assert deps.launcher.calls == []
+    after = _untouched(tmp_state, seeded, before)
+    assert record.day_cap_count(after, CYCLE_NOW) == 6
+
+
+# -- the source check ---------------------------------------------------------
+
+
+@pytest.mark.parametrize("entry", ["claimed", "none"])
+@pytest.mark.parametrize(
+    ("seen", "reason"),
+    [
+        ("Research", "implement_source_invalid"),
+        ("Spec", "implement_source_invalid"),
+        ("Plan", "implement_source_invalid"),
+        ("Debug", "implement_source_invalid"),
+        ("Done", "implement_source_invalid"),
+        (None, "implement_source_unknown"),
+    ],
+)
+def test_implement_from_any_other_or_an_unseen_status_launches_nothing(
+    tmp_path, tmp_state, gh_world, entry, seen, reason
+):
+    if entry == "claimed":
+        world = _world(gh_world)
+        seeded = _claimed_run(tmp_state, seen=seen)
+    else:
+        world = _world(gh_world, markers=[])
+        seeded = None
+        _fresh(tmp_state, seen)
+    res, deps = _run(tmp_path, tmp_state, world)
+    assert _decisions(_lines_of(tmp_state, res)) == [(9, reason)]
+    assert deps.launcher.calls == []
+    assert _entry(tmp_state, 9) == seeded
+    assert tmp_state.load().rearmed == {}
+
+
+# -- B4: the coordinator's moves ----------------------------------------------
+
+
+def test_spec_then_plan_then_implement_driven_by_the_coordinator_never_launches__b4(
+    tmp_path, tmp_state, gh_world
+):
+    world = _world(gh_world, status="Spec", pipeline="Full")
+    _claimed_run(tmp_state, seen="Research")
+    got = []
+    for status in ("Spec", "Plan", "Implement"):
+        _status(world, status, "Full")
+        world.clock.advance(60)
+        res, deps = _run(tmp_path, tmp_state, world)
+        got += _decisions(_lines_of(tmp_state, res))
+        assert deps.launcher.calls == []
+    assert got == [
+        (9, "already_dispatched"),
+        (9, "already_dispatched"),
+        (9, "implement_source_invalid"),
+    ]
+    assert _entry(tmp_state, 9).state == "claimed"
+
+
+def test_an_advance_marker_newer_than_the_last_observation_ends_implement_coordinator_move__b4(
+    tmp_path, tmp_state, gh_world
+):
+    world = _world(gh_world, advance_markers=[_mark(_SEEN_AT + timedelta(minutes=1))])
+    seeded = _claimed_run(tmp_state)
+    before = tmp_state.load()
+    res, deps = _run(tmp_path, tmp_state, world)
+    assert _decisions(_lines_of(tmp_state, res)) == [(9, "implement_coordinator_move")]
+    assert deps.launcher.calls == []
+    _untouched(tmp_state, seeded, before)
+
+
+def test_a_persons_move_after_an_old_advance_marker_still_launches__b4(
+    tmp_path, tmp_state, gh_world
+):
+    world = _world(gh_world, advance_markers=[_mark(_SEEN_AT - timedelta(minutes=10))])
+    _claimed_run(tmp_state)
+    res, deps = _run(tmp_path, tmp_state, world)
+    assert _decisions(_lines_of(tmp_state, res)) == [(9, "launched")]
+    assert _prompts(deps) == [_PROMPT]
+
+
+# -- F-04, M-03, M-06: a skip or a stop before mark_pending --------------------
+
+
+def _marker_unreadable(world):
+    world.fail("comments", "failed", n=9)
+
+
+def _edited_after_approval(world):
+    world.update(9, edits={"edited_at": T_APPROVED + timedelta(minutes=5)})
+
+
+def _budget_gone(world):
+    _on_nth(world, "comments", 9, 1, lambda: world.clock.advance(236))
+
+
+@pytest.mark.parametrize(
+    ("break_it", "mend", "reason"),
+    [
+        (_marker_unreadable, lambda w: None, "marker_unreadable"),
+        (
+            _edited_after_approval,
+            lambda w: w.update(9, edits=None),
+            "edited_after_approval",
+        ),
+        (_budget_gone, lambda w: None, "budget_exhausted"),
+    ],
+    ids=["marker_unreadable", "edited_after_approval", "budget_exhausted"],
+)
+def test_a_skip_after_the_move_undoes_the_rearm_and_a_later_cycle_launches__f04_m03(
+    tmp_path, tmp_state, gh_world, break_it, mend, reason
+):
+    world = _world(gh_world)
+    seeded = _claimed_run(tmp_state)
+    before = tmp_state.load()
+    break_it(world)
+    res, deps = _run(tmp_path, tmp_state, world)
+    assert _decisions(_lines_of(tmp_state, res)) == [(9, reason)]
+    assert deps.launcher.calls == []
+    after = _untouched(tmp_state, seeded, before)
+    assert after.seen_status[9][0] == "In review"
+    mend(world)
+    world.clock.advance(60)
+    res, deps = _run(tmp_path, tmp_state, world)  # no second move needed
+    assert _decisions(_lines_of(tmp_state, res)) == [(9, "launched")]
+    assert _prompts(deps) == [_PROMPT]
+
+
+def test_a_rate_limit_after_the_rearm_restores_eligibility_and_keeps_next_permitted_at__m06(
+    tmp_path, tmp_state, gh_world
+):
+    world = _world(gh_world)
+    seeded = _claimed_run(tmp_state)
+    before = tmp_state.load()
+    world.fail("events", "rate", n=9)
+    res, deps = _run(tmp_path, tmp_state, world)
+    assert res.reason == "rate_limit_clamped"
+    assert deps.launcher.calls == []
+    after = _untouched(tmp_state, seeded, before)
+    assert after.next_permitted_at == CYCLE_NOW + cycle._RATE_CLAMP  # kept (M-06)
+    res, deps = _run(tmp_path, tmp_state, world)  # still inside the wait
+    assert res.reason == "rate_limited"
+    assert deps.launcher.calls == []
+    world.clock.advance(cycle._RATE_CLAMP.total_seconds() + 1)
+    res, deps = _run(tmp_path, tmp_state, world)
+    assert _decisions(_lines_of(tmp_state, res)) == [(9, "launched")]
+
+
+def test_an_unlaunched_level_gate_ends_level_gated_and_undoes_the_rearm__r33(
+    tmp_path, tmp_state, gh_world, monkeypatch
+):
+    monkeypatch.setattr(cycle.launch, "GOVERNED_LEVELS_ALLOWED", False)
+    world = _world(gh_world)
+    seeded = _claimed_run(tmp_state)
+    before = tmp_state.load()
+    res, deps = _run(tmp_path, tmp_state, world)
+    assert _decisions(_lines_of(tmp_state, res)) == [(9, "level_gated")]
+    assert deps.launcher.calls == []
+    _untouched(tmp_state, seeded, before)
+
+
+@pytest.mark.parametrize("entry", ["claimed", "none"])
+def test_a_status_moved_between_examine_and_launch_ends_revalidation_failed__f04(
+    tmp_path, tmp_state, gh_world, entry
+):
+    if entry == "claimed":
+        world = _world(gh_world)
+        seeded = _claimed_run(tmp_state)
+    else:
+        world = _world(gh_world, markers=[])
+        seeded = None
+        _fresh(tmp_state, "In review")
+    before = tmp_state.load()
+    _on_nth(world, "items", 9, 2, lambda: _status(world, "Plan"))  # the re-read
+    res, deps = _run(tmp_path, tmp_state, world)
+    assert _decisions(_lines_of(tmp_state, res)) == [(9, "revalidation_failed")]
+    assert deps.launcher.calls == []
+    after = _untouched(tmp_state, seeded, before)
+    assert after.seen_status[9][0] == "In review"  # Implement is not recorded
+    _status(world, "Implement")
+    world.clock.advance(60)
+    res, deps = _run(tmp_path, tmp_state, world)
+    assert _decisions(_lines_of(tmp_state, res)) == [(9, "launched")]
+
+
+def test_a_transient_failure_retries_after_the_backoff_and_is_abandoned_after_three__m03(
+    tmp_path, tmp_state, gh_world
+):
+    world = _world(gh_world)
+    world.fail("reread", "timeout", n=9, times=3)
+    _claimed_run(tmp_state)
+    res, deps = _run(tmp_path, tmp_state, world)
+    assert _decisions(_lines_of(tmp_state, res)) == [(9, "revalidation_transient")]
+    entry = _entry(tmp_state, 9)
+    assert (entry.state, entry.attempts) == ("failed", 1)
+    assert tmp_state.load().seen_status[9][0] == "In review"
+    world.clock.advance(
+        60
+    )  # inside the backoff: the first run's marker is below the floor
+    res, deps = _run(tmp_path, tmp_state, world)
+    assert _decisions(_lines_of(tmp_state, res)) == [(9, "in_backoff")]
+    assert _entry(tmp_state, 9) == entry
+    for _ in (2, 3):
+        world.clock.advance(record.BACKOFF.total_seconds() + 1)
+        res, deps = _run(tmp_path, tmp_state, world)
+        assert deps.launcher.calls == []
+        assert tmp_state.load().seen_status[9][0] == "In review"
+    last = _entry(tmp_state, 9)
+    assert (last.state, last.attempts, last.last_reason) == (
+        "abandoned",
+        3,
+        "attempts_exhausted",
+    )
+    # recovered by reset: the retry launches on the same earlier Status
+    tmp_state.save(record.reset_entry(tmp_state.load(), 9, world.clock.now()))
+    world.clock.advance(60)
+    res, deps = _run(tmp_path, tmp_state, world)
+    assert _decisions(_lines_of(tmp_state, res)) == [(9, "launched")]
+    assert _prompts(deps) == [_PROMPT]
+
+
+def test_an_invalid_prompt_leaves_a_failed_entry_that_retries_after_the_backoff__m03(
+    tmp_path, tmp_state, gh_world
+):
+    world = _world(gh_world, pipeline="Bogus")
+    _claimed_run(tmp_state)
+    res, deps = _run(tmp_path, tmp_state, world)
+    assert _decisions(_lines_of(tmp_state, res)) == [(9, "prompt_invalid")]
+    entry = _entry(tmp_state, 9)
+    assert (entry.state, entry.attempts) == ("failed", 1)
+    assert tmp_state.load().seen_status[9][0] == "In review"
+    _status(world, "Implement")  # the Pipeline is repaired
+    world.clock.advance(record.BACKOFF.total_seconds() + 1)
+    res, deps = _run(tmp_path, tmp_state, world)
+    assert _decisions(_lines_of(tmp_state, res)) == [(9, "launched")]
+    assert _prompts(deps) == [_PROMPT]
+
+
+# -- level none and the unchanged checks --------------------------------------
+
+
+@pytest.mark.parametrize("pipeline", [None, "None"])
+def test_implement_at_level_none_ends_implement_level_none_before_any_rearm__ac(
+    tmp_path, tmp_state, gh_world, pipeline
+):
+    world = _world(gh_world, pipeline=pipeline)
+    seeded = _claimed_run(tmp_state)
+    before = tmp_state.load()
+    res, deps = _run(tmp_path, tmp_state, world)
+    assert _decisions(_lines_of(tmp_state, res)) == [(9, "implement_level_none")]
+    assert deps.launcher.calls == []
+    assert "advance" not in _reads(world, 9)  # nothing past the Status read
+    _untouched(tmp_state, seeded, before)
+
+
+@pytest.mark.parametrize(
+    ("name", "spec", "reason"),
+    [
+        ("unapproved", lambda w: {"events": _ev(w, approval=None)}, "not_approved"),
+        ("unassigned", lambda w: {"assignees": ["someone-else"]}, "assigned_other"),
+        (
+            "edited_after_approval",
+            lambda w: {"edits": {"edited_at": T_APPROVED + timedelta(minutes=5)}},
+            "edited_after_approval",
+        ),
+        ("unlabelled", lambda w: {"events": _ev(w, trigger=None)}, None),
+    ],
+)
+def test_an_issue_that_fails_a_unchanged_check_does_not_launch__ac(
+    tmp_path, tmp_state, gh_world, name, spec, reason
+):
+    world = _world(gh_world)
+    world.update(9, **spec(world))
+    seeded = _claimed_run(tmp_state)
+    before = tmp_state.load()
+    res, deps = _run(tmp_path, tmp_state, world)
+    (decision,) = _decisions(_lines_of(tmp_state, res))
+    assert decision[1] != "launched"
+    if reason is not None:
+        assert decision == (9, reason)
+    assert deps.launcher.calls == []
+    _untouched(tmp_state, seeded, before)
+
+
+def test_an_approval_granted_after_the_move_fails_closed_with_implement_source_unknown(
+    tmp_path, tmp_state, gh_world
+):
+    world = _world(gh_world, markers=[])
+    world.update(9, events=_ev(world, approval=None))
+    res, deps = _run(tmp_path, tmp_state, world)  # unapproved: Project never read
+    assert _decisions(_lines_of(tmp_state, res)) == [(9, "not_approved")]
+    assert "items" not in _reads(world, 9)
+    assert tmp_state.load().seen_status == {}
+    world.update(9, events=_ev(world))  # now approved, the move is already past
+    world.clock.advance(60)
+    res, deps = _run(tmp_path, tmp_state, world)
+    assert _decisions(_lines_of(tmp_state, res)) == [(9, "implement_source_unknown")]
+    assert deps.launcher.calls == []
+
+
+def test_every_status_read_is_recorded_but_implement__ac(tmp_path, tmp_state, gh_world):
+    world = _world(gh_world, status="In review", markers=[])
+    res, _ = _run(tmp_path, tmp_state, world)
+    assert _decisions(_lines_of(tmp_state, res)) == [(9, "project_mismatch")]
+    assert tmp_state.load().seen_status == {9: ("In review", CYCLE_NOW)}
+
+
+def test_the_dry_run_and_the_real_run_agree_for_the_same_store_state__ac(
+    tmp_path, tmp_state, gh_world
+):
+    world = _world(gh_world)
+    _claimed_run(tmp_state)
+    before = tmp_state.load()
+    res, deps = _run(tmp_path, tmp_state, world, dry_run=True)
+    assert res.would_launch == 9
+    assert deps.launcher.calls == []
+    assert tmp_state.load() == before  # a dry run writes no store
+    res, deps = _run(tmp_path, tmp_state, world)
+    assert res.launched_issue == 9
+    assert _prompts(deps) == [_PROMPT]
+
+
+def test_a_dry_run_on_a_store_no_real_cycle_has_seen_shows_the_unknown_source__ac(
+    tmp_path, tmp_state, gh_world
+):
+    world = _world(gh_world, markers=[])
+    res, deps = _run(tmp_path, tmp_state, world, dry_run=True)
+    assert res.would_launch is None
+    assert _decisions(_lines_of(tmp_state, res)) == [(9, "implement_source_unknown")]
+    assert deps.launcher.calls == []
diff --git a/tests/issue_watch/test_cycle_implement.py b/tests/issue_watch/test_cycle_implement.py
deleted file mode 100644
index e312c6266..000000000
--- a/tests/issue_watch/test_cycle_implement.py
+++ /dev/null
@@ -1,477 +0,0 @@
-"""Issue 891, Task 6: the Implement Status in the watcher cycle.
-
-The source check, the re-arm of a ``claimed`` entry, the Status record, the level
-none skip and the undo of a re-arm that ends before ``mark_pending``. The shared
-helpers are the ones of ``test_cycle.py``; the world is the ``gh_world`` fixture.
-"""
-
-from __future__ import annotations
-
-from datetime import timedelta
-
-import pytest
-
-from superclaude.cli.issue_watch import cycle, record
-
-from .conftest import CYCLE_NOW, T_APPROVED
-from .test_cycle import (
-    _HOUR,
-    _PENDING_AT,
-    _T_MARK,
-    _day_cap_entries,
-    _decisions,
-    _entry,
-    _ev,
-    _lines_of,
-    _mark,
-    _on_nth,
-    _reads,
-    _run,
-    _seed,
-    _seed_doc,
-)
-
-_PROMPT = "/sc:issue --claim 9 --pipeline worktree --stage implement"
-_SEEN_AT = CYCLE_NOW - timedelta(minutes=5)
-
-
-def _world(gh_world, status="Implement", pipeline="Worktree", markers=None, **spec):
-    """Issue 9, approved and assigned; the first run's claim marker is on it."""
-    world = gh_world()
-    world.issue(
-        9,
-        items=[{"status": status, "pipeline": pipeline}],
-        markers=[_mark(_T_MARK)] if markers is None else markers,
-        **spec,
-    )
-    return world
-
-
-def _status(world, status, pipeline="Worktree"):
-    world.update(9, items=[{"status": status, "pipeline": pipeline}])
-
-
-def _claimed_run(tmp_state, *, seen="In review", seen_at=_SEEN_AT):
-    """The store after a first run: a ``claimed`` entry with its ``consumed_at``."""
-    _seed(tmp_state, 9, "launched", _PENDING_AT)
-    doc = record.mark_claimed(tmp_state.load(), 9, _PENDING_AT + timedelta(minutes=1))
-    if seen is not None:
-        doc = record.set_seen_status(doc, 9, seen, seen_at)
-    tmp_state.save(doc)
-    return doc.entries[9]
-
-
-def _fresh(tmp_state, seen):
-    """No entry; the watcher last saw ``seen`` (None: no record)."""
-    if seen is not None:
-        _seed_doc(tmp_state, seen_status={9: (seen, _SEEN_AT)})
-
-
-def _prompts(deps):
-    return [call[2] for call in deps.launcher.calls]
-
-
-def _untouched(tmp_state, seeded, before):
-    """The re-arm effects are gone; the entry, the floor and the log are as before."""
-    after = tmp_state.load()
-    assert after.entries == before.entries
-    assert after.entries.get(9) == seeded
-    assert after.rearmed == before.rearmed
-    assert after.consumed_log == before.consumed_log
-    return after
-
-
-# -- B1, B2, B3: the launch from each source Status ---------------------------
-
-
-@pytest.mark.parametrize("source", ["Backlog", "Ready", "In review"])
-def test_implement_from_a_source_status_launches_with_the_first_runs_marker_on_the_issue__b1(
-    tmp_path, tmp_state, gh_world, source
-):
-    world = _world(gh_world)
-    _claimed_run(tmp_state, seen=source)
-    res, deps = _run(tmp_path, tmp_state, world)
-    assert _decisions(_lines_of(tmp_state, res)) == [(9, "launched")]
-    assert _prompts(deps) == [_PROMPT]
-    assert _reads(world, 9)[:2] == ["items", "advance"]
-    doc = tmp_state.load()
-    assert doc.entries[9].state == "launched"
-    assert doc.rearmed == {9: CYCLE_NOW}
-    assert doc.seen_status[9] == ("Implement", CYCLE_NOW)  # only after mark_pending
-
-
-def test_in_review_then_implement_launches_once_and_a_third_cycle_does_not__b2(
-    tmp_path, tmp_state, gh_world
-):
-    world = _world(gh_world, status="In review")
-    _claimed_run(tmp_state, seen=None)
-    res, deps = _run(tmp_path, tmp_state, world)  # cycle 1: only observed
-    assert _decisions(_lines_of(tmp_state, res)) == [(9, "already_dispatched")]
-    assert deps.launcher.calls == []
-    assert tmp_state.load().seen_status[9] == ("In review", CYCLE_NOW)
-    world.clock.advance(60)
-    _status(world, "Implement")
-    res, deps = _run(tmp_path, tmp_state, world)  # cycle 2: the person's move
-    assert _decisions(_lines_of(tmp_state, res)) == [(9, "launched")]
-    assert _prompts(deps) == [_PROMPT]
-    world.clock.advance(60)
-    res, deps = _run(tmp_path, tmp_state, world)  # cycle 3: nothing new
-    assert _decisions(_lines_of(tmp_state, res)) == [(9, "already_dispatched")]
-    assert deps.launcher.calls == []
-
-
-def test_the_rearm_leaves_the_day_cap_count_unchanged__b3(
-    tmp_path, tmp_state, gh_world
-):
-    world = _world(gh_world)
-    _claimed_run(tmp_state)
-    _day_cap_entries(tmp_state, [CYCLE_NOW - _HOUR] * 4)
-    assert record.day_cap_count(tmp_state.load(), CYCLE_NOW) == 5
-    res, _ = _run(tmp_path, tmp_state, world)
-    assert _decisions(_lines_of(tmp_state, res)) == [(9, "launched")]
-    doc = tmp_state.load()
-    assert _PENDING_AT in doc.consumed_log  # the first run still counts, once
-    assert record.day_cap_count(doc, CYCLE_NOW) == 6  # 5 before plus the new launch
-
-
-def test_a_full_day_cap_ends_day_cap_and_the_rearm_is_undone__b3(
-    tmp_path, tmp_state, gh_world
-):
-    world = _world(gh_world)
-    seeded = _claimed_run(tmp_state)
-    _day_cap_entries(tmp_state, [CYCLE_NOW - _HOUR] * 5)
-    before = tmp_state.load()
-    assert record.day_cap_count(before, CYCLE_NOW) == 6
-    res, deps = _run(tmp_path, tmp_state, world)
-    assert _decisions(_lines_of(tmp_state, res)) == [(9, "day_cap")]
-    assert deps.launcher.calls == []
-    after = _untouched(tmp_state, seeded, before)
-    assert record.day_cap_count(after, CYCLE_NOW) == 6
-
-
-# -- the source check ---------------------------------------------------------
-
-
-@pytest.mark.parametrize("entry", ["claimed", "none"])
-@pytest.mark.parametrize(
-    ("seen", "reason"),
-    [
-        ("Research", "implement_source_invalid"),
-        ("Spec", "implement_source_invalid"),
-        ("Plan", "implement_source_invalid"),
-        ("Debug", "implement_source_invalid"),
-        ("Done", "implement_source_invalid"),
-        (None, "implement_source_unknown"),
-    ],
-)
-def test_implement_from_any_other_or_an_unseen_status_launches_nothing(
-    tmp_path, tmp_state, gh_world, entry, seen, reason
-):
-    if entry == "claimed":
-        world = _world(gh_world)
-        seeded = _claimed_run(tmp_state, seen=seen)
-    else:
-        world = _world(gh_world, markers=[])
-        seeded = None
-        _fresh(tmp_state, seen)
-    res, deps = _run(tmp_path, tmp_state, world)
-    assert _decisions(_lines_of(tmp_state, res)) == [(9, reason)]
-    assert deps.launcher.calls == []
-    assert _entry(tmp_state, 9) == seeded
-    assert tmp_state.load().rearmed == {}
-
-
-# -- B4: the coordinator's moves ----------------------------------------------
-
-
-def test_spec_then_plan_then_implement_driven_by_the_coordinator_never_launches__b4(
-    tmp_path, tmp_state, gh_world
-):
-    world = _world(gh_world, status="Spec", pipeline="Full")
-    _claimed_run(tmp_state, seen="Research")
-    got = []
-    for status in ("Spec", "Plan", "Implement"):
-        _status(world, status, "Full")
-        world.clock.advance(60)
-        res, deps = _run(tmp_path, tmp_state, world)
-        got += _decisions(_lines_of(tmp_state, res))
-        assert deps.launcher.calls == []
-    assert got == [
-        (9, "already_dispatched"),
-        (9, "already_dispatched"),
-        (9, "implement_source_invalid"),
-    ]
-    assert _entry(tmp_state, 9).state == "claimed"
-
-
-def test_an_advance_marker_newer_than_the_last_observation_ends_implement_coordinator_move__b4(
-    tmp_path, tmp_state, gh_world
-):
-    world = _world(gh_world, advance_markers=[_mark(_SEEN_AT + timedelta(minutes=1))])
-    seeded = _claimed_run(tmp_state)
-    before = tmp_state.load()
-    res, deps = _run(tmp_path, tmp_state, world)
-    assert _decisions(_lines_of(tmp_state, res)) == [(9, "implement_coordinator_move")]
-    assert deps.launcher.calls == []
-    _untouched(tmp_state, seeded, before)
-
-
-def test_a_persons_move_after_an_old_advance_marker_still_launches__b4(
-    tmp_path, tmp_state, gh_world
-):
-    world = _world(gh_world, advance_markers=[_mark(_SEEN_AT - timedelta(minutes=10))])
-    _claimed_run(tmp_state)
-    res, deps = _run(tmp_path, tmp_state, world)
-    assert _decisions(_lines_of(tmp_state, res)) == [(9, "launched")]
-    assert _prompts(deps) == [_PROMPT]
-
-
-# -- F-04, M-03, M-06: a skip or a stop before mark_pending --------------------
-
-
-def _marker_unreadable(world):
-    world.fail("comments", "failed", n=9)
-
-
-def _edited_after_approval(world):
-    world.update(9, edits={"edited_at": T_APPROVED + timedelta(minutes=5)})
-
-
-def _budget_gone(world):
-    _on_nth(world, "comments", 9, 1, lambda: world.clock.advance(236))
-
-
-@pytest.mark.parametrize(
-    ("break_it", "mend", "reason"),
-    [
-        (_marker_unreadable, lambda w: None, "marker_unreadable"),
-        (
-            _edited_after_approval,
-            lambda w: w.update(9, edits=None),
-            "edited_after_approval",
-        ),
-        (_budget_gone, lambda w: None, "budget_exhausted"),
-    ],
-    ids=["marker_unreadable", "edited_after_approval", "budget_exhausted"],
-)
-def test_a_skip_after_the_move_undoes_the_rearm_and_a_later_cycle_launches__f04_m03(
-    tmp_path, tmp_state, gh_world, break_it, mend, reason
-):
-    world = _world(gh_world)
-    seeded = _claimed_run(tmp_state)
-    before = tmp_state.load()
-    break_it(world)
-    res, deps = _run(tmp_path, tmp_state, world)
-    assert _decisions(_lines_of(tmp_state, res)) == [(9, reason)]
-    assert deps.launcher.calls == []
-    after = _untouched(tmp_state, seeded, before)
-    assert after.seen_status[9][0] == "In review"
-    mend(world)
-    world.clock.advance(60)
-    res, deps = _run(tmp_path, tmp_state, world)  # no second move needed
-    assert _decisions(_lines_of(tmp_state, res)) == [(9, "launched")]
-    assert _prompts(deps) == [_PROMPT]
-
-
-def test_a_rate_limit_after_the_rearm_restores_eligibility_and_keeps_next_permitted_at__m06(
-    tmp_path, tmp_state, gh_world
-):
-    world = _world(gh_world)
-    seeded = _claimed_run(tmp_state)
-    before = tmp_state.load()
-    world.fail("events", "rate", n=9)
-    res, deps = _run(tmp_path, tmp_state, world)
-    assert res.reason == "rate_limit_clamped"
-    assert deps.launcher.calls == []
-    after = _untouched(tmp_state, seeded, before)
-    assert after.next_permitted_at == CYCLE_NOW + cycle._RATE_CLAMP  # kept (M-06)
-    res, deps = _run(tmp_path, tmp_state, world)  # still inside the wait
-    assert res.reason == "rate_limited"
-    assert deps.launcher.calls == []
-    world.clock.advance(cycle._RATE_CLAMP.total_seconds() + 1)
-    res, deps = _run(tmp_path, tmp_state, world)
-    assert _decisions(_lines_of(tmp_state, res)) == [(9, "launched")]
-
-
-def test_an_unlaunched_level_gate_ends_level_gated_and_undoes_the_rearm__r33(
-    tmp_path, tmp_state, gh_world, monkeypatch
-):
-    monkeypatch.setattr(cycle.launch, "GOVERNED_LEVELS_ALLOWED", False)
-    world = _world(gh_world)
-    seeded = _claimed_run(tmp_state)
-    before = tmp_state.load()
-    res, deps = _run(tmp_path, tmp_state, world)
-    assert _decisions(_lines_of(tmp_state, res)) == [(9, "level_gated")]
-    assert deps.launcher.calls == []
-    _untouched(tmp_state, seeded, before)
-
-
-@pytest.mark.parametrize("entry", ["claimed", "none"])
-def test_a_status_moved_between_examine_and_launch_ends_revalidation_failed__f04(
-    tmp_path, tmp_state, gh_world, entry
-):
-    if entry == "claimed":
-        world = _world(gh_world)
-        seeded = _claimed_run(tmp_state)
-    else:
-        world = _world(gh_world, markers=[])
-        seeded = None
-        _fresh(tmp_state, "In review")
-    before = tmp_state.load()
-    _on_nth(world, "items", 9, 2, lambda: _status(world, "Plan"))  # the re-read
-    res, deps = _run(tmp_path, tmp_state, world)
-    assert _decisions(_lines_of(tmp_state, res)) == [(9, "revalidation_failed")]
-    assert deps.launcher.calls == []
-    after = _untouched(tmp_state, seeded, before)
-    assert after.seen_status[9][0] == "In review"  # Implement is not recorded
-    _status(world, "Implement")
-    world.clock.advance(60)
-    res, deps = _run(tmp_path, tmp_state, world)
-    assert _decisions(_lines_of(tmp_state, res)) == [(9, "launched")]
-
-
-def test_a_transient_failure_retries_after_the_backoff_and_is_abandoned_after_three__m03(
-    tmp_path, tmp_state, gh_world
-):
-    world = _world(gh_world)
-    world.fail("reread", "timeout", n=9, times=3)
-    _claimed_run(tmp_state)
-    res, deps = _run(tmp_path, tmp_state, world)
-    assert _decisions(_lines_of(tmp_state, res)) == [(9, "revalidation_transient")]
-    entry = _entry(tmp_state, 9)
-    assert (entry.state, entry.attempts) == ("failed", 1)
-    assert tmp_state.load().seen_status[9][0] == "In review"
-    world.clock.advance(
-        60
-    )  # inside the backoff: the first run's marker is below the floor
-    res, deps = _run(tmp_path, tmp_state, world)
-    assert _decisions(_lines_of(tmp_state, res)) == [(9, "in_backoff")]
-    assert _entry(tmp_state, 9) == entry
-    for _ in (2, 3):
-        world.clock.advance(record.BACKOFF.total_seconds() + 1)
-        res, deps = _run(tmp_path, tmp_state, world)
-        assert deps.launcher.calls == []
-        assert tmp_state.load().seen_status[9][0] == "In review"
-    last = _entry(tmp_state, 9)
-    assert (last.state, last.attempts, last.last_reason) == (
-        "abandoned",
-        3,
-        "attempts_exhausted",
-    )
-    # recovered by reset: the retry launches on the same earlier Status
-    tmp_state.save(record.reset_entry(tmp_state.load(), 9, world.clock.now()))
-    world.clock.advance(60)
-    res, deps = _run(tmp_path, tmp_state, world)
-    assert _decisions(_lines_of(tmp_state, res)) == [(9, "launched")]
-    assert _prompts(deps) == [_PROMPT]
-
-
-def test_an_invalid_prompt_leaves_a_failed_entry_that_retries_after_the_backoff__m03(
-    tmp_path, tmp_state, gh_world
-):
-    world = _world(gh_world, pipeline="Bogus")
-    _claimed_run(tmp_state)
-    res, deps = _run(tmp_path, tmp_state, world)
-    assert _decisions(_lines_of(tmp_state, res)) == [(9, "prompt_invalid")]
-    entry = _entry(tmp_state, 9)
-    assert (entry.state, entry.attempts) == ("failed", 1)
-    assert tmp_state.load().seen_status[9][0] == "In review"
-    _status(world, "Implement")  # the Pipeline is repaired
-    world.clock.advance(record.BACKOFF.total_seconds() + 1)
-    res, deps = _run(tmp_path, tmp_state, world)
-    assert _decisions(_lines_of(tmp_state, res)) == [(9, "launched")]
-    assert _prompts(deps) == [_PROMPT]
-
-
-# -- level none and the unchanged checks --------------------------------------
-
-
-@pytest.mark.parametrize("pipeline", [None, "None"])
-def test_implement_at_level_none_ends_implement_level_none_before_any_rearm__ac(
-    tmp_path, tmp_state, gh_world, pipeline
-):
-    world = _world(gh_world, pipeline=pipeline)
-    seeded = _claimed_run(tmp_state)
-    before = tmp_state.load()
-    res, deps = _run(tmp_path, tmp_state, world)
-    assert _decisions(_lines_of(tmp_state, res)) == [(9, "implement_level_none")]
-    assert deps.launcher.calls == []
-    assert "advance" not in _reads(world, 9)  # nothing past the Status read
-    _untouched(tmp_state, seeded, before)
-
-
-@pytest.mark.parametrize(
-    ("name", "spec", "reason"),
-    [
-        ("unapproved", lambda w: {"events": _ev(w, approval=None)}, "not_approved"),
-        ("unassigned", lambda w: {"assignees": ["someone-else"]}, "assigned_other"),
-        (
-            "edited_after_approval",
-            lambda w: {"edits": {"edited_at": T_APPROVED + timedelta(minutes=5)}},
-            "edited_after_approval",
-        ),
-        ("unlabelled", lambda w: {"events": _ev(w, trigger=None)}, None),
-    ],
-)
-def test_an_issue_that_fails_a_unchanged_check_does_not_launch__ac(
-    tmp_path, tmp_state, gh_world, name, spec, reason
-):
-    world = _world(gh_world)
-    world.update(9, **spec(world))
-    seeded = _claimed_run(tmp_state)
-    before = tmp_state.load()
-    res, deps = _run(tmp_path, tmp_state, world)
-    (decision,) = _decisions(_lines_of(tmp_state, res))
-    assert decision[1] != "launched"
-    if reason is not None:
-        assert decision == (9, reason)
-    assert deps.launcher.calls == []
-    _untouched(tmp_state, seeded, before)
-
-
-def test_an_approval_granted_after_the_move_fails_closed_with_implement_source_unknown(
-    tmp_path, tmp_state, gh_world
-):
-    world = _world(gh_world, markers=[])
-    world.update(9, events=_ev(world, approval=None))
-    res, deps = _run(tmp_path, tmp_state, world)  # unapproved: Project never read
-    assert _decisions(_lines_of(tmp_state, res)) == [(9, "not_approved")]
-    assert "items" not in _reads(world, 9)
-    assert tmp_state.load().seen_status == {}
-    world.update(9, events=_ev(world))  # now approved, the move is already past
-    world.clock.advance(60)
-    res, deps = _run(tmp_path, tmp_state, world)
-    assert _decisions(_lines_of(tmp_state, res)) == [(9, "implement_source_unknown")]
-    assert deps.launcher.calls == []
-
-
-def test_every_status_read_is_recorded_but_implement__ac(tmp_path, tmp_state, gh_world):
-    world = _world(gh_world, status="In review", markers=[])
-    res, _ = _run(tmp_path, tmp_state, world)
-    assert _decisions(_lines_of(tmp_state, res)) == [(9, "project_mismatch")]
-    assert tmp_state.load().seen_status == {9: ("In review", CYCLE_NOW)}
-
-
-def test_the_dry_run_and_the_real_run_agree_for_the_same_store_state__ac(
-    tmp_path, tmp_state, gh_world
-):
-    world = _world(gh_world)
-    _claimed_run(tmp_state)
-    before = tmp_state.load()
-    res, deps = _run(tmp_path, tmp_state, world, dry_run=True)
-    assert res.would_launch == 9
-    assert deps.launcher.calls == []
-    assert tmp_state.load() == before  # a dry run writes no store
-    res, deps = _run(tmp_path, tmp_state, world)
-    assert res.launched_issue == 9
-    assert _prompts(deps) == [_PROMPT]
-
-
-def test_a_dry_run_on_a_store_no_real_cycle_has_seen_shows_the_unknown_source__ac(
-    tmp_path, tmp_state, gh_world
-):
-    world = _world(gh_world, markers=[])
-    res, deps = _run(tmp_path, tmp_state, world, dry_run=True)
-    assert res.would_launch is None
-    assert _decisions(_lines_of(tmp_state, res)) == [(9, "implement_source_unknown")]
-    assert deps.launcher.calls == []
Earlier blocking findings of this start (empty on the first review):
F1.1 sev=blocking trigger=B4 ac=scope at=tests/issue_watch/test_cycle_implement.py:1 anchor="Add tests to `tests/issue_watch/test_cycle.py` using the `gh_world` fixture" chk=amiss:n,false:n,harm:n,constraint:y family=test-location fix=move the new tests into tests/issue_watch/test_cycle.py
Saved-probe re-check hit locations (may be empty):
tests/issue_watch/test_cycle.py (grep implement_coordinator_move), tests/issue_watch/test_cycle_implement.py must be absent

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
