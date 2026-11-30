aa36c44c0ff117a76a247a1cf2382d95e62b1c7d
Review one task for spec compliance.

Task brief: ## Task 5: Require an authorized Status mover before re-arming

Depends on: Task 3, Task 4

In `src/superclaude/cli/issue_watch/cycle.py`, in `Watcher._rearm`, after the `advance_marker_newer` check and before `record.rearm`, read the issue's Status changes and judge the mover: `events = self._val(github.status_events(d.runner, self.budget, c.n, self._tf, repo=cfg.repo))`, then `why = predicates.implement_mover_check(events, cfg.project_id, self.approvers)` and `raise _Skip(why)` when it is not None. The check runs before `record.rearm`, so a refused mover leaves the `claimed` entry, the `rearmed` map and the `consumed_log` as they were and needs no undo; an unreadable read ends with the reason `events_unreadable` through `_val`. A first claim at Implement and every other Status keep their path (the check lives only in `_rearm`).

In `tests/issue_watch/test_cycle.py`, in the Implement block (helpers `_world`, `_claimed_run`, `_untouched`, `_decisions`, `_lines_of`), add: an approver's move re-arms and launches (the default world), a non-approver User's move ends `implement_mover_unauthorized` with the store untouched and no launch, a Bot move and an automated move end the same way, a newest event that is not a move to Implement ends it, no event for the project ends it, an unreadable events read ends `events_unreadable` with the store untouched, and a coordinator move (advance marker newer than the last observation) still ends `implement_coordinator_move` without reading the Status events (assert the read list). Check that every existing Implement test passes on the default authorized world, and update `tests/issue_watch/test_cli_e2e.py` or any other call-order list only where the re-arm path now makes the extra read.

Acceptance criteria:
- A claimed, approved issue moved to Implement by an approver re-arms and launches once with the closed prompt; the same move by a non-approver, a bot or an automated workflow ends `implement_mover_unauthorized`, launches nothing and leaves the store as it was.
- An unreadable Status events read ends `events_unreadable`; a coordinator move still ends `implement_coordinator_move` and makes no Status events read; a first claim at Implement and the four other Statuses make no Status events read.
- `uv run pytest tests/issue_watch tests/issue_pipeline -q` passes, with `GOVERNED_LEVELS_ALLOWED` and the approval, assignment, label and edit checks untouched.

AC ids:
T5.AC1: A claimed, approved issue moved to Implement by an approver re-arms and launches once with the closed prompt; the same move by a non-approver, a bot or an automated workflow ends `implement_mover_unauthorized`, launches nothing and leaves the store as it was.
T5.AC2: An unreadable Status events read ends `events_unreadable`; a coordinator move still ends `implement_coordinator_move` and makes no Status events read; a first claim at Implement and the four other Statuses make no Status events read.
T5.AC3: `uv run pytest tests/issue_watch tests/issue_pipeline -q` passes, with `GOVERNED_LEVELS_ALLOWED` and the approval, assignment, label and edit checks untouched.
Global constraints: ## Constraints

- Edit only under `src/superclaude/`, `plugins/superclaude/hooks/`, `tests/` and `docs/`. The `.claude/` copies are produced by `make sync-dev`.
- Scope of the actor rule is the re-arm path of `cycle._rearm` only: a first claim at Implement and the other four Statuses (Research, Spec, Plan, Debug) keep their current behaviour, and the design note states that limit.
- The approval, assignment, label and edit checks (`predicates.approval_of`, `predicates.is_intended_owner`, `predicates.unchanged_since`, `cycle._revalidate`), the ship gate `GOVERNED_LEVELS_ALLOWED` in `src/superclaude/cli/issue_watch/launch.py`, the advance-marker rule (`predicates.advance_marker_newer`, `implement_coordinator_move`), the `_launch` ordering, the day cap and the origin check are not changed.
- The watcher and the coordinator share one `gh` login, so the coordinator's own moves are told apart by the advance marker, never by the actor of the Status change.
- The new GraphQL read is read only: the query holds no mutation, takes the repository as the two variables `$owner` and `$name`, and `tests/issue_watch/test_security_invariants.py` still shows `complete.py` and `repo_init.py` as the only GitHub writers.
- Automated checks use fake `gh` and Orca runners (the `gh_world` fixture of `tests/issue_watch/conftest.py`); no live issue or Project is touched.
- Focused suites that must pass: `tests/issue_watch`, `tests/issue_pipeline`, `tests/skills/test_worker_contract.py` and `tests/commands/test_issue_command.py`; `make lint` and `make verify-sync` pass.
Start sha: aa36c44c0ff117a76a247a1cf2382d95e62b1c7d
Diff against the start snapshot: diff --git a/src/superclaude/cli/issue_watch/cycle.py b/src/superclaude/cli/issue_watch/cycle.py
index d48688db7..6a39af56b 100644
--- a/src/superclaude/cli/issue_watch/cycle.py
+++ b/src/superclaude/cli/issue_watch/cycle.py
@@ -1025,7 +1025,11 @@ class _Cycle:
             raise _Skip(why)
 
     def _rearm(self, c: _Cand, e: Entry) -> None:
-        """A person's move to Implement re-arms a ``claimed`` entry (B1 to B4)."""
+        """An approver's move to Implement re-arms a ``claimed`` entry (B1 to B4).
+
+        Order of the checks: the coordinator's own move (advance marker), then the
+        Status mover (``implement_mover_unauthorized``), then the re-arm itself.
+        """
         d, cfg = self.deps, self.deps.config
         assert self.doc is not None and c.seen_prior is not None
         markers = self._val(
@@ -1039,6 +1043,20 @@ class _Cycle:
             c.seen_prior[1],
         ):
             raise _Skip("implement_coordinator_move")
+        # The shared login hides the coordinator's own moves from the actor, so the
+        # advance marker above tells them apart; every other move must be an
+        # approver's (issue 891 follow-up). This runs before ``record.rearm``, so a
+        # refusal leaves the store as it was.
+        status_events = self._val(
+            github.status_events(d.runner, self.budget, c.n, self._tf, repo=cfg.repo)
+        )
+        why = predicates.implement_mover_check(
+            status_events,  # type: ignore[arg-type]
+            cfg.project_id,
+            self.approvers,
+        )
+        if why is not None:
+            raise _Skip(why)
         before = self.doc.rearmed.get(c.n)
         self._set(record.rearm(self.doc, c.n, self.now()))
         c.undo = (e, before)
diff --git a/tests/issue_watch/test_cycle.py b/tests/issue_watch/test_cycle.py
index ad3562ecc..c24d68a57 100644
--- a/tests/issue_watch/test_cycle.py
+++ b/tests/issue_watch/test_cycle.py
@@ -5649,6 +5649,112 @@ def test_a_persons_move_after_an_old_advance_marker_still_launches__b4(
     assert _prompts(deps) == [_PROMPT]
 
 
+# -- the Status mover: only an approver's move re-arms (issue 891 follow-up) ----
+
+
+def test_an_approvers_move_re_arms_and_the_status_events_are_read_after_the_advance_marker__i891(
+    tmp_path, tmp_state, gh_world
+):
+    world = _world(gh_world)  # the default world serves an authorized approver move
+    _claimed_run(tmp_state)
+    res, deps = _run(tmp_path, tmp_state, world)
+    assert _decisions(_lines_of(tmp_state, res)) == [(9, "launched")]
+    assert _prompts(deps) == [_PROMPT]
+    assert _reads(world, 9)[:3] == ["items", "advance", "status"]
+    assert tmp_state.load().rearmed == {9: CYCLE_NOW}
+
+
+_NON_APPROVER = 4242
+_OLD = CYCLE_NOW - timedelta(minutes=2)
+
+
+@pytest.mark.parametrize(
+    "events",
+    [
+        pytest.param([{"actor_id": _NON_APPROVER}], id="non-approver-user"),
+        pytest.param([{"actor_type": "Bot"}], id="bot"),
+        pytest.param([{"actor_type": None}], id="deleted-actor"),
+        pytest.param([{"automated": True}], id="automated-move"),
+        pytest.param([{"status": "Plan"}], id="newest-event-not-implement"),
+        pytest.param([], id="no-event"),
+        pytest.param([{"project_id": "PVT_other"}], id="event-of-another-project"),
+        pytest.param(
+            [
+                {"created_at": _OLD},
+                {
+                    "actor_id": _NON_APPROVER,
+                    "created_at": CYCLE_NOW - timedelta(seconds=1),
+                },
+            ],
+            id="older-approver-move-then-newer-non-approver-move",
+        ),
+    ],
+)
+def test_a_move_not_made_by_an_approver_ends_implement_mover_unauthorized_and_leaves_the_store__i891(
+    tmp_path, tmp_state, gh_world, events
+):
+    world = _world(gh_world, status_events=events)
+    seeded = _claimed_run(tmp_state)
+    before = tmp_state.load()
+    res, deps = _run(tmp_path, tmp_state, world)
+    assert _decisions(_lines_of(tmp_state, res)) == [
+        (9, "implement_mover_unauthorized")
+    ]
+    assert deps.launcher.calls == []
+    assert _reads(world, 9)[:3] == ["items", "advance", "status"]
+    _untouched(tmp_state, seeded, before)
+    assert tmp_state.load().rearmed == {}
+
+
+def test_an_unreadable_status_events_read_ends_events_unreadable_and_a_later_cycle_launches__i891(
+    tmp_path, tmp_state, gh_world
+):
+    world = _world(gh_world)
+    seeded = _claimed_run(tmp_state)
+    before = tmp_state.load()
+    world.fail("status_events", "timeout", n=9)
+    res, deps = _run(tmp_path, tmp_state, world)
+    assert _decisions(_lines_of(tmp_state, res)) == [(9, "events_unreadable")]
+    assert deps.launcher.calls == []
+    _untouched(tmp_state, seeded, before)
+    world.clock.advance(60)
+    res, deps = _run(tmp_path, tmp_state, world)  # the read works again
+    assert _decisions(_lines_of(tmp_state, res)) == [(9, "launched")]
+    assert _prompts(deps) == [_PROMPT]
+
+
+def test_a_coordinator_move_makes_no_status_events_read__i891(
+    tmp_path, tmp_state, gh_world
+):
+    world = _world(gh_world, advance_markers=[_mark(_SEEN_AT + timedelta(minutes=1))])
+    _claimed_run(tmp_state)
+    res, _ = _run(tmp_path, tmp_state, world)
+    assert _decisions(_lines_of(tmp_state, res)) == [(9, "implement_coordinator_move")]
+    assert "status" not in _reads(world, 9)
+
+
+@pytest.mark.parametrize("status", ["Research", "Spec", "Plan", "Debug"])
+def test_the_other_statuses_of_a_claimed_issue_make_no_status_events_read__i891(
+    tmp_path, tmp_state, gh_world, status
+):
+    world = _world(gh_world, status=status)
+    _claimed_run(tmp_state)
+    res, _ = _run(tmp_path, tmp_state, world)
+    assert _decisions(_lines_of(tmp_state, res)) == [(9, "already_dispatched")]
+    assert "status" not in _reads(world, 9)
+
+
+def test_a_first_claim_at_implement_makes_no_status_events_read__i891(
+    tmp_path, tmp_state, gh_world
+):
+    world = _world(gh_world, markers=[])
+    _fresh(tmp_state, "In review")
+    res, deps = _run(tmp_path, tmp_state, world)
+    assert _decisions(_lines_of(tmp_state, res)) == [(9, "launched")]
+    assert _prompts(deps) == [_PROMPT]
+    assert "status" not in _reads(world, 9)
+
+
 # -- F-04, M-03, M-06: a skip or a stop before mark_pending --------------------
 
 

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
