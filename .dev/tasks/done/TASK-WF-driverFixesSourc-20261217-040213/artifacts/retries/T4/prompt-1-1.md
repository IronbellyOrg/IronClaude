e9b1abec3b4b2f6434f43f8192b7caaeafe93645
Review one task for spec compliance.

Task brief: ## Task 4: Keep an unanswered live drift visible until the map is rebuilt (D-4)

`_live` in `src/superclaude/skills/sc-iteration-plan-protocol/scripts/iterplan.py` compares a new read with `live/plan-facts.tsv`, then `live.write` (in `scripts/lib/live.py`) rewrites that projection from the new read even when there is drift, so a second `live` compares with the rewritten projection, exits 0, and `stale_reason` (called by `_live` with `--require-fresh`, `_plan_writes`, `_approve`, `_brief` and `check_approved` in `scripts/lib/apply.py`) does not know the first read found drift. Keep writing the projection (a rebuild reads it, and it is written only when its bytes change), but do not let an unanswered drift disappear: in `_live`, before the new read is written, take the newest earlier read with `live.reads_in_order`; when its `live/<stamp>.json` records a non-empty `drift` and its `plan_digest` (the `map` and `rulings` hashes from `live._digest`) equals the digest of now, and the new comparison found no drift of its own, report the earlier lines again as drift (exit 1, `E-ITER-LIVE-DRIFT`, each line marked as not yet answered by a rebuild or a ruling) and record them in the new read's `drift` list so the chain continues. In `stale_reason` add the same condition: the newest read recorded drift and the map and rulings are unchanged since, so it returns a reason that names the first drift line and says to rebuild the map or add a ruling, then run `live` again. A change of `plan/map.json` or of `rulings.tsv` changes the digest and clears it, after which `live` is judged against the new projection.

Add a test to `tests/skills/iteration_plan/test_ongoing_live.py` with `live_box` (its helpers `run_live` and `world`): change the board so the first `live` reports drift (for example `world.board[0] = item(12, "sample-org/web", "Iteration 5")`), then a second `live` with nothing else changed must still exit 1 with `E-ITER-LIVE-DRIFT`; `run_live(live_box, capsys, "--require-fresh")` must exit 4 with `E-ITER-LIVE-STALE`; after `plan/map.json` is rewritten with one changed byte, `live` is judged afresh (exit 0 when nothing else drifts). Reproduce first: run it on the old code and record that the second `live` exits 0. Then run the whole folder `tests/skills/iteration_plan/` and change every existing test that relied on a second `live` being clean after a drift, naming each such change in the report.

Acceptance criteria:
- `scripts/iterplan.py` `_live` reports an unanswered earlier drift again, `scripts/lib/live.py` `stale_reason` refuses with a reason that names the drift while the map and rulings are unchanged, and `live/plan-facts.tsv` is still written only when its bytes change.
- The new test fails on the code before the change (the second `live` exits 0) and passes after it; the change of `plan/map.json` clears the refusal.
- `uv run pytest tests/skills/iteration_plan/ tests/skills/test_iteration_plan_protocol.py tests/skills/test_iteration_plan_return_contract.py` passes, and the report lists each existing test that had to change and why (none is changed only to make it pass without a reason).

AC ids: T4.AC1, T4.AC2, T4.AC3
Global constraints: - Run Python only with `uv run`. Edit under `src/superclaude/`, then run `make sync-dev`; never stage anything under `.claude/`.
- Plain English in text, comments, tests and commit messages; no em dashes and no en dashes anywhere.
- Do not touch the worker guard hook, the worker agent, the templates, or any file outside the skill (`src/superclaude/skills/sc-iteration-plan-protocol/`), its tests under `tests/skills/`, the design page `docs/designs/sc-iteration-plan.md`, the command `src/superclaude/commands/iteration-plan.md` and the user guide `docs/user-guide/commands.md`.
- No new error code is added: D-3 uses the existing `E-ITER-RULING-INVALID`; `data/error-codes.json` and its test stay as they are.
- Every new test for D-1 to D-4 is run on the code before the fix and shown to fail (the task's report says which defects reproduced and which did not), then run after the fix.
- Tests live in `tests/skills/iteration_plan/` and are run with `uv run pytest`; the driver is imported as `iterplan` and the modules as `lib.*` (see the top of `tests/skills/iteration_plan/test_worker_preflight.py`).
- Closing checks of the source, run by the executor before the plan is finished (F1): `make sync-dev`, `make verify-sync`, `make lint-architecture`, `make lint`, `uv run ruff format --check` on every changed file, and, through `uv run pytest`, `tests/skills/iteration_plan/`, `tests/skills/test_iteration_plan_protocol.py`, `tests/skills/test_iteration_plan_return_contract.py`, `tests/skills/test_worker_contract.py`, `tests/commands/test_iteration_plan_command.py`, `tests/hooks/`, `tests/skills/test_release_testing_coverage.py`, `tests/skills/test_release_testing_step_files.py`, the data-file and error-code tests, and the whole suite as CI runs it (`uv run pytest -n 16 --ignore=tests/cli/test_verify_sync_hooks.py`). The known local failures that need this machine's real `claude` binary, `ruff` inside a throwaway environment or a `git add` of an ignored file are not caused by this work.
Start sha: e9b1abec3b4b2f6434f43f8192b7caaeafe93645
Diff against the start snapshot: diff --git a/src/superclaude/skills/sc-iteration-plan-protocol/SKILL.md b/src/superclaude/skills/sc-iteration-plan-protocol/SKILL.md
index f70229f34..2274c2d2e 100644
--- a/src/superclaude/skills/sc-iteration-plan-protocol/SKILL.md
+++ b/src/superclaude/skills/sc-iteration-plan-protocol/SKILL.md
@@ -130,8 +130,8 @@ The same codes, with their wave, cause, effect and exit, are in `data/error-code
 | `E-ITER-ROUTE-MISSING` | A handoff needs a route and has none | Not raised in this version |
 | `E-ITER-HAND-EDIT` | A hand edit inside a fenced handoff body | Not raised in this version |
 | `E-ITER-HAND-EDIT-UNVERIFIED` | A published copy could not be read to verify hand edits | Not raised in this version |
-| `E-ITER-LIVE-DRIFT` | `live` finds a value that differs from the earlier read | Not a stop; rebuild from the wave the drift touches |
-| `E-ITER-LIVE-STALE` | There is no live read, or the map or the rulings changed after it, or the write plan is missing or no longer what `plan-writes` made | Stop; run `live` and `plan-writes` again |
+| `E-ITER-LIVE-DRIFT` | `live` finds a value that differs from the earlier read, or the newest read found drift that no rebuild of the map and no ruling has answered | Not a stop; rebuild from the wave the drift touches |
+| `E-ITER-LIVE-STALE` | There is no live read, or the map or the rulings changed after it, or the newest read found drift that nothing has answered, or the write plan is missing or no longer what `plan-writes` made | Stop; rebuild the map or add a ruling for the drift, then run `live` and `plan-writes` again |
 | `E-ITER-REVIEW-STALE` | The plan review has not run, has not passed, or went stale | Stop |
 | `E-ITER-NOT-APPROVER` | The person recording the approval is not the approver | Stop |
 | `E-ITER-APPROVAL-REFUSED` | The approval line is not the exact line | Stop |
diff --git a/src/superclaude/skills/sc-iteration-plan-protocol/scripts/iterplan.py b/src/superclaude/skills/sc-iteration-plan-protocol/scripts/iterplan.py
index b336af353..bf45a04c1 100644
--- a/src/superclaude/skills/sc-iteration-plan-protocol/scripts/iterplan.py
+++ b/src/superclaude/skills/sc-iteration-plan-protocol/scripts/iterplan.py
@@ -1724,13 +1724,14 @@ def _live_args(p: argparse.ArgumentParser) -> None:
         "--require-fresh",
         action="store_true",
         dest="require_fresh",
-        help="read nothing: refuse (exit 4, E-ITER-LIVE-STALE) when the map or the rulings changed after the last live read",
+        help="read nothing: refuse (exit 4, E-ITER-LIVE-STALE) when the map or the rulings changed after the last live read, or the last read found drift that nothing has answered",
     )
 
 
 def _live(ctx: Ctx) -> Result:
     """Wave 10: a fresh read-only look at GitHub, the plan projection `live/plan-facts.tsv` (rewritten only on change) and the full read.
-    Drift from what the plan stands on is E-ITER-LIVE-DRIFT (exit 1)."""
+    Drift from what the plan stands on is E-ITER-LIVE-DRIFT (exit 1), and it is reported again by every later `live` until the map is
+    rebuilt or a ruling is added."""
     if ctx.args.require_fresh:
         reason = live.stale_reason(ctx.run)
         if reason:
@@ -1776,6 +1777,9 @@ def _live(ctx: Ctx) -> Result:
         got["new_issues"],
         frozenset(selection.iteration_moves(rulings.read_effective(ctx.run), cfg)),
     )
+    # `live.write` rewrites the projection from this read, so a second read would be clean: an earlier drift that no rebuild of the map
+    # and no ruling has answered is carried into this read, before it is written
+    lines = live.with_unanswered(lines, live.unanswered_drift(ctx.run))
     files, changed = live.write(ctx.run, got, stamp, state.iso(ctx.now), lines)
     kv = {
         "keys": len(keys),
diff --git a/src/superclaude/skills/sc-iteration-plan-protocol/scripts/lib/live.py b/src/superclaude/skills/sc-iteration-plan-protocol/scripts/lib/live.py
index e6e35a34a..65d38d212 100644
--- a/src/superclaude/skills/sc-iteration-plan-protocol/scripts/lib/live.py
+++ b/src/superclaude/skills/sc-iteration-plan-protocol/scripts/lib/live.py
@@ -413,16 +413,46 @@ def reads_in_order(run: state.Run) -> list:
     )
 
 
+UNANSWERED = "; not yet answered by a rebuild of the map or a ruling"
+
+
+def unanswered_drift(run: state.Run) -> list:
+    """The drift lines the newest live read recorded, while the map and the rulings are still what they were when it was made: the plan
+    was built on the old data and nothing has answered the drift. A change of the map or of the rulings clears it."""
+    reads = reads_in_order(run)
+    if not reads:
+        return []
+    last = json.loads(reads[-1].read_text(encoding="utf-8"))
+    return (
+        list(last.get("drift") or []) if last.get("plan_digest") == _digest(run) else []
+    )
+
+
+def with_unanswered(lines: list, earlier: list) -> list:
+    """`lines` (the drift of this read) followed by the earlier unanswered lines of every story this read found no drift line for, each
+    marked as not yet answered. The projection was rewritten by the earlier read, so this read alone cannot see them."""
+    seen = {ln.split(":", 1)[0] for ln in lines}
+    return lines + [
+        ln if ln.endswith(UNANSWERED) else ln + UNANSWERED
+        for ln in earlier
+        if ln.split(":", 1)[0] not in seen
+    ]
+
+
 def stale_reason(run: state.Run) -> str | None:
-    """`E-ITER-LIVE-STALE`: the newest live read is missing, or the map or the rulings changed after it."""
+    """`E-ITER-LIVE-STALE`: the newest live read is missing, the map or the rulings changed after it, or it found drift that no rebuild
+    of the map and no ruling has answered."""
     reads = reads_in_order(run)
     if not reads:
         return "there is no live read: run live first"
     last = json.loads(reads[-1].read_text(encoding="utf-8"))
     now = _digest(run)
     changed = [k for k in now if last.get("plan_digest", {}).get(k) != now[k]]
-    return (
-        f"{', '.join(changed)} changed after the last live read: run live again"
-        if changed
-        else None
-    )
+    if changed:
+        return f"{', '.join(changed)} changed after the last live read: run live again"
+    if last.get("drift"):
+        return (
+            f"the last live read found drift ({last['drift'][0]}) and the map and the rulings are unchanged since: "
+            "rebuild the map or add a ruling, then run live again"
+        )
+    return None
diff --git a/tests/skills/iteration_plan/test_brief.py b/tests/skills/iteration_plan/test_brief.py
index 4a7fc152a..8035b098c 100644
--- a/tests/skills/iteration_plan/test_brief.py
+++ b/tests/skills/iteration_plan/test_brief.py
@@ -382,6 +382,9 @@ def test_a_left_alone_row_needs_its_section_in_the_brief(left_box, capsys, monke
     assert (
         left_box.drive(capsys, "live")[0] == 1
     )  # someone was assigned on GitHub since the last read: drift
+    # the drift stays reported until the map is rebuilt or a ruling is added: a rebuild changes the map file (here by one byte)
+    map_file = left_box.run.p("plan", "map.json")
+    map_file.write_text(map_file.read_text(encoding="utf-8") + "\n", encoding="utf-8")
     left_box.refresh(capsys)
     review_round(
         left_box, capsys, [], rebuild=True
diff --git a/tests/skills/iteration_plan/test_ongoing_live.py b/tests/skills/iteration_plan/test_ongoing_live.py
index 21584cecd..b692bab1a 100644
--- a/tests/skills/iteration_plan/test_ongoing_live.py
+++ b/tests/skills/iteration_plan/test_ongoing_live.py
@@ -325,15 +325,71 @@ def test_a_drifted_iteration_a_closed_issue_and_a_new_issue_are_live_drift(
     )
 
 
-def test_a_live_read_that_matches_the_last_one_after_a_drift_is_clean(
+def test_a_drift_nobody_answered_is_reported_again_by_the_next_live_and_refuses_a_fresh_check(
     world, live_box, capsys
 ):
     world.board[0] = item(12, "sample-org/web", "Iteration 5")
     assert run_live(live_box, capsys)[0] == 1
-    code, line = run_live(
-        live_box, capsys
-    )  # nothing moved since the read that saw the drift
-    assert code == 0 and "changed=no" in line
+    # nothing moved since the read that saw the drift, but the map was built on the old data and no ruling answered it
+    code, line = run_live(live_box, capsys)
+    assert code == 1 and "E-ITER-LIVE-DRIFT" in line and "changed=no" in line, line
+    recorded = json.loads(live.reads_in_order(live_box)[-1].read_text())["drift"]
+    assert (
+        recorded
+        and recorded[0].startswith("WEB-12: board_value was Iteration 3")
+        and all(d.startswith("WEB-12") and "not yet answered" in d for d in recorded)
+    )
+    code, line = run_live(live_box, capsys, "--require-fresh")
+    assert code == 4 and "E-ITER-LIVE-STALE" in line and "WEB-12" in line, (
+        line
+    )  # the later verbs refuse it too
+    assert (
+        run_live(live_box, capsys)[0] == 1
+    )  # a third read still carries it: the chain goes on
+    # a rebuilt map answers it: the next live is judged against the rewritten projection
+    live_box.p("plan", "map.json").write_text("{}\n")
+    code, line = run_live(live_box, capsys)
+    assert code == 0 and "drift=0" in line, line
+    assert run_live(live_box, capsys, "--require-fresh")[0] == 0
+
+
+def test_a_ruling_answers_a_drift_that_was_reported_before(world, live_box, capsys):
+    world.board[0] = item(12, "sample-org/web", "Iteration 5")
+    assert run_live(live_box, capsys)[0] == 1
+    assert run_live(live_box, capsys)[0] == 1
+    tables.append(
+        live_box.p("rulings.tsv"),
+        {
+            "id": "R1",
+            "time": "t",
+            "kind": "note",
+            "key": "WEB-12",
+            "before": "",
+            "value": "x",
+            "reason": "r",
+            "source": "s",
+            "by": "kim",
+            "supersedes": "",
+        },
+    )
+    assert run_live(live_box, capsys, "--require-fresh")[0] == 4  # the read is older
+    code, line = run_live(live_box, capsys)
+    assert code == 0 and "drift=0" in line, line
+
+
+def test_a_second_drift_of_another_story_does_not_hide_the_first_one(
+    world, live_box, capsys
+):
+    world.board[0] = item(12, "sample-org/web", "Iteration 5")
+    assert run_live(live_box, capsys)[0] == 1
+    world.board[2] = item(13, "sample-org/web", "Iteration 6")
+    code, line = run_live(live_box, capsys)
+    assert code == 1 and "E-ITER-LIVE-DRIFT" in line, line
+    recorded = json.loads(live.reads_in_order(live_box)[-1].read_text())["drift"]
+    stories = [d.split(":")[0] for d in recorded]
+    assert stories[0] == "WEB-13" and stories[-1] == "WEB-12", recorded
+    assert stories.count("WEB-12") == 2  # the two earlier lines are carried once each
+    assert "not yet answered" in recorded[-1] and "not yet answered" not in recorded[0]
 
 
 def test_the_watcher_fields_the_trigger_time_the_approved_value_and_each_owners_trigger_count(

--- new untracked file .dev/tasks/to-do/TASK-WF-driverFixesSourc-20261217-040213/artifacts/T4-after.log (full contents) ---
# T4 after the fix
$ PYTHONDONTWRITEBYTECODE=1 uv run --with pytest-xdist pytest -n 16 tests/skills/iteration_plan/ tests/skills/test_iteration_plan_protocol.py tests/skills/test_iteration_plan_return_contract.py -q
........................................................................ [100%]
================= 1150 passed, 2 skipped in 140.26s (0:02:20) ==================
$ ruff check and ruff format --check on the changed files
All checks passed!
4 files already formatted

--- new untracked file .dev/tasks/to-do/TASK-WF-driverFixesSourc-20261217-040213/artifacts/T4-before.log (full contents) ---
# T4 before the fix (live.py and iterplan.py as at the start of the task, the new tests added)
$ uv run pytest tests/skills/iteration_plan/test_ongoing_live.py -k "nobody_answered or ruling_answers_a_drift or second_drift_of_another" -q
E   AssertionError: ITERPLAN live ok drift=0 keys=2 watchers=2 blockers_unknown=0 changed=no run=iteration-4-20261212-0600 dir=/tmp/pytest-of-coder/pytest-2039/test_a_drift_nobody_answered_i0/runs/ite
E   assert (0 == 1)
E   assert 0 == 1
E   AssertionError: ['WEB-13: board_value was Iteration 3 and is Iteration 6', 'WEB-13: carry was yes and is no']
E   assert ('WEB-13' == 'WEB-13'
E     
E       WEB-13 and 'WEB-13' == 'WEB-12'
E     
E     - WEB-12
E     ?      ^
E     + WEB-13
E     ?      ^)
FAILED tests/skills/iteration_plan/test_ongoing_live.py::test_a_drift_nobody_answered_is_reported_again_by_the_next_live_and_refuses_a_fresh_check
FAILED tests/skills/iteration_plan/test_ongoing_live.py::test_a_ruling_answers_a_drift_that_was_reported_before
FAILED tests/skills/iteration_plan/test_ongoing_live.py::test_a_second_drift_of_another_story_does_not_hide_the_first_one
======================= 3 failed, 23 deselected in 0.60s =======================
# the second live exits 0 (assert 0 == 1): the drift is gone after the first read rewrote the projection

--- new untracked file .dev/tasks/to-do/TASK-WF-driverFixesSourc-20261217-040213/artifacts/T4-existing-tests-changed.md (full contents) ---
# T4: existing tests that had to change, and why

Run of the whole folder `tests/skills/iteration_plan/` plus `tests/skills/test_iteration_plan_protocol.py` and `tests/skills/test_iteration_plan_return_contract.py` after the fix: one failure, then two tests changed.

1. `tests/skills/iteration_plan/test_ongoing_live.py`, test `test_a_live_read_that_matches_the_last_one_after_a_drift_is_clean` (replaced by `test_a_drift_nobody_answered_is_reported_again_by_the_next_live_and_refuses_a_fresh_check`). The old test asserted that a second `live` after a drift exits 0. That is the defect (D-4) itself, so the assertion is reversed: the second `live` exits 1 with `E-ITER-LIVE-DRIFT`, `--require-fresh` exits 4 with `E-ITER-LIVE-STALE`, and a changed `plan/map.json` clears it.
2. `tests/skills/iteration_plan/test_brief.py`, test `test_a_left_alone_row_needs_its_section_in_the_brief`. It ran `live` (drift, exit 1) and then `refresh` (`live` then `plan-writes`) with the same map, and so relied on the second `live` being clean. A person who sees the drift rebuilds the map, so the test now changes `plan/map.json` by one byte between the two (an added line break), with a comment that says why. The rest of the test is unchanged.

No other test changed. The three new tests are in `test_ongoing_live.py`: the one named above, `test_a_ruling_answers_a_drift_that_was_reported_before` and `test_a_second_drift_of_another_story_does_not_hide_the_first_one`.


Codegraph context
index_state: fresh
checked_at: 2026-12-17T04:04:31Z
worktree_root: /home/coder/workspaces/worktrees/IronClaude/iteration-plan-build-i2
projectPath: /home/coder/workspaces/worktrees/IronClaude/iteration-plan-build-i2
call codegraph only when index_state: fresh, never to widen scope
Dependents of the changed symbols not in the diff (Grep of src/, call sites read): live.stale_reason is called at scripts/iterplan.py lines 1736 (_live with --require-fresh), 1814 (_plan_writes), 2152 and 2300 (the approve and brief verbs), all in the diff's file and unchanged by it; each already treats a returned reason as E-ITER-LIVE-STALE. live.unanswered_drift and live.with_unanswered are new and are called once, at scripts/iterplan.py line 1782. The edit of SKILL.md updates the two rows of its stop table that the new rule makes inexact (E-ITER-LIVE-DRIFT and E-ITER-LIVE-STALE).
The existing tests that had to change are listed in artifacts/T4-existing-tests-changed.md of the package.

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
