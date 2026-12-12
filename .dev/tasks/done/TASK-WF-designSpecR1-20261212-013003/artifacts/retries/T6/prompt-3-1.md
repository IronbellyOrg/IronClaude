1fdc3be577fe8fe52345458350c340fc2c9e3a5b
Review one task for spec compliance.

Task brief: ## Task 6: Move the existing scenarios from the per-cycle release to the held-from-create model

Depends on: Task 5

Edit `tests/pr_submit/test_merge_guard_scenarios.py`. Source sections 3.1, 5.1, 5.3 and 5.6. Every scenario that calls `run.release(...)`, `full_cycle` or the old `decide_resume` with `applied_edits` or `target_sha` is rewritten so it no longer expects a per-cycle release; none of them may call `release_decision`. The module helper `full_cycle` loses its release step (it becomes engage, edit, push, re-trigger), so the kept legacy-fold test no longer reaches `release_decision`. Resume goes through `resume_run`, and a scenario does not assert the answer of resume row 4 (row 4 changes in Task 11).

Rewrite these tests by name: `test_guard_modes_ordinals_and_resume_authority`, `test_attach_and_create_preserve_preexisting_draft`, `test_guard_engages_at_routed_finding_once_per_cycle` (now: the guard engages once at create and a fix cycle makes only checkpoints and no second engage), `test_acceptance_trace_event_order` (the new order: create, read, request, settle, then cycle events with checkpoints, then final request and settle), `test_guard_releases_only_after_publication_or_zero_edit_proof` (now: a push or a zero-edit cycle alone never releases; only the final decision does), `test_guard_holds_on_unpublished_or_uncertain_exits`, `test_guard_release_failure_retries_once_and_reports` (now through `final_release` and the D-RETRY sequence of source section 5.4 step 4, asserting that after the retried ready `release_cause == "final"` and that a `findings_fixable` window then re-drafts the PR), `test_guard_external_toggle_and_roundtrip_disable`, `test_guard_missing_timeline_or_ambiguous_intent_never_readies`, `test_guard_crash_boundaries_and_push_recovery_abc`, `test_guard_closed_merged_or_moved_head_forbids_mutation`. Keep `test_guard_engage_failure_blocks_edits` and `test_guard_script_contract_scoping_and_legacy_fold` (adjust only the helper calls; the `guard_status` assertions were updated in Task 1). Keep `test_guard_rebinds_a_held_guard_to_the_next_cycle` for a guard held under an id other than `run` (old logs) and add the assertion that a guard held under `run` never rebinds.

Covers: REQ-1047001, REQ-1047003

Acceptance criteria:
- T6.AC1: `uv run pytest tests/pr_submit/test_merge_guard_scenarios.py -v` passes.
- T6.AC2: `grep -nE '\brelease_decision\b|\.release\(' tests/pr_submit/test_merge_guard_scenarios.py` prints only the lines of the retained old-log rebind test and the old `Guarded.release` definition that Task 11 deletes; the `run.release(cycle)` line of `full_cycle` is gone and is not an allowed hit.
- T6.AC3: Every scenario that engaged and still owns the draft, and ends without a final release, asserts that no ready call was made (the existing `ready_calls` helper) and that the fold's phase is `held`; scenarios that end `disabled`, `release_pending` or with no record assert their own specified status and no ready call, and no ownership is created to satisfy an assertion.
- T6.AC4: A scenario with a zero-edit cycle and one with a confirmed push each assert the PR is still a draft afterwards.
Global constraints: ## Constraints
- Python work uses UV only: `uv run pytest <path> -v`, never bare `python`, `python -m` or `pip`.
- Edit primitives under `src/superclaude/` (commands, skills, refs) and docs under `docs/`, then run `make sync-dev`. At the commit step stage `src/`, `docs/`, `tests/` and `.dev/tasks`; never stage anything under `.claude/` (only `.claude/settings.json` is tracked), never use `git add -f` on a `.claude/` path, and never stage `.dev/issues/`.
- `src/superclaude/pr_submit/merge_guard.py` stays a pure decision core: no I/O, imports only `__future__`, `re`, `dataclasses`, `enum` and `.conflicts`, and no line may contain the words `gh` or `git` (tests `test_module_has_no_version_control_or_hosting_command_word` and `test_module_imports_only_the_allowed_modules` in `tests/pr_submit/test_merge_guard.py`). No docstring line may start with `from ` or `import ` at column 0.
- `tests/pr_submit/test_static_grep.py` holds a second purity set: `merge_guard.py`, `refs/state-machine.md` and `refs/loop-guard.md` contain zero `gh` or `git` tokens, so any sentence added to those files avoids both words. `refs/review-retrigger.md`, `refs/merge-guard.md` and `refs/thread-reply.md` are outside that set, but every `gh` line in them stays repo-scoped.
- No new run-log event type (the enum in `src/superclaude/pr_submit/models.py` stays at 45 members), no new `MonitorState`, no FSM transition, no change to `src/superclaude/pr_submit/fsm.py` other than a comment-only edit of the stale merge-guard sentence near its lines 41 to 42, no change to `src/superclaude/pr_submit/loop_guard.py`, and one round counter only.
- The skill never merges and never enables auto-merge. The merge command, its auto flag and its admin flag appear nowhere under `src/superclaude/skills/sc-pr-submit-protocol/`, and the prose says "never merges, never enables auto-merge" without those literals.
- Levels 0 to 2 and `--merge-guard off` make no draft or ready call, post no initial trigger and add no `--draft`; a draft a person owned before the run is never marked ready by the run.
- Installed primitives (the skill, its refs, the command file) never tell an agent to read or verify another primitive through a `src/superclaude/...` path; maintainer notes about editing this repository are the only exception.
- The disposable-pull-request probe (rows D1 to D8 of the source) is the owner's step and is not run by this plan. Every probe cell of the three reviewer rows ships as `unknown`, the CI row's two cells are `not applicable`, and the pull request body states that release gates G4 and G5 (reviewer and CI behaviour on a draft and on a ready transition) stay unverified.
- Issues 1153 (shared pull-request state read), 956 and 618 were all open on 2026-12-11. Task 1 records their state in `./artifacts/preflight.md`. If 1153 has not landed, the plan builds on the existing `--read` and `GuardRead` as the source says. The preflight artifact ends with a "PR body notes" section (the state of 1153, the note that its author must wrap or equal `GuardRead`, and the sentence that gates G4 and G5 stay unverified) for the later pull request step to paste. Never rebase in the middle of this plan: any merge of `origin/integration` happens at the commit step.
- Line numbers quoted in a task come from reads made while the design and the plan were written and drift: re-locate each by its quoted text before editing.
- Pull requests target `IronbellyOrg/IronClaude` only, through `/sc:pr-submit --monitor 3`; this plan opens none.
Start sha: 1fdc3be577fe8fe52345458350c340fc2c9e3a5b
Diff against the start snapshot: diff --git a/.dev/tasks/to-do/TASK-WF-designSpecR1-20261212-013003/artifacts/t6-grep.log b/.dev/tasks/to-do/TASK-WF-designSpecR1-20261212-013003/artifacts/t6-grep.log
new file mode 100644
index 000000000..0f71e0b35
--- /dev/null
+++ b/.dev/tasks/to-do/TASK-WF-designSpecR1-20261212-013003/artifacts/t6-grep.log
@@ -0,0 +1,4 @@
+327:        d = mg.release_decision(
+1396:    assert run.release("fix-1").action == A.HOLD
+1411:    run.release("fix-2", target=second_target)
+1420:    other.release("fix-1")
diff --git a/.dev/tasks/to-do/TASK-WF-designSpecR1-20261212-013003/artifacts/t6-lint.log b/.dev/tasks/to-do/TASK-WF-designSpecR1-20261212-013003/artifacts/t6-lint.log
new file mode 100644
index 000000000..f3cb02cda
--- /dev/null
+++ b/.dev/tasks/to-do/TASK-WF-designSpecR1-20261212-013003/artifacts/t6-lint.log
@@ -0,0 +1,2 @@
+All checks passed!
+72 files already formatted
diff --git a/.dev/tasks/to-do/TASK-WF-designSpecR1-20261212-013003/artifacts/t6-tests.log b/.dev/tasks/to-do/TASK-WF-designSpecR1-20261212-013003/artifacts/t6-tests.log
new file mode 100644
index 000000000..c57ccccc4
--- /dev/null
+++ b/.dev/tasks/to-do/TASK-WF-designSpecR1-20261212-013003/artifacts/t6-tests.log
@@ -0,0 +1,5 @@
+........................................................................ [ 96%]
+........................................................................ [ 98%]
+..............................................                           [100%]
+
+================== 3714 passed, 1 skipped in 94.77s (0:01:34) ==================
diff --git a/tests/pr_submit/test_merge_guard_scenarios.py b/tests/pr_submit/test_merge_guard_scenarios.py
index 1dd750880..57487a52e 100644
--- a/tests/pr_submit/test_merge_guard_scenarios.py
+++ b/tests/pr_submit/test_merge_guard_scenarios.py
@@ -14,7 +14,6 @@ twice). No test calls GitHub.
 
 from __future__ import annotations
 
-import re
 import shutil
 from datetime import datetime, timedelta, timezone
 
@@ -209,11 +208,16 @@ class Guarded:
         between=None,
         settle=True,
         purpose=None,
+        expected_head=None,
     ):
         """request -> script -> settle, retried up to ``attempts`` times."""
         for attempt in range(1, attempts + 1):
             key = self.request(
-                cycle, to, first_read if attempt == 1 else None, purpose=purpose
+                cycle,
+                to,
+                first_read if attempt == 1 else None,
+                purpose=purpose,
+                expected_head=expected_head if attempt == 1 else None,
             )
             run = self.script("--to", to)
             ok = run.returncode == 0 and run.json["ok"]
@@ -239,7 +243,11 @@ class Guarded:
         )
         if d.action == A.ENGAGE:
             first = read if guard is None else None
-            if not self.mutate(cycle, "draft", attempts=1, first_read=first):
+            extra = {}
+            if first is not None and cycle == mg.RUN_CYCLE:
+                # The attach path of Wave 0 records the head the run starts from.
+                extra = {"purpose": "attach", "expected_head": read.head_sha}
+            if not self.mutate(cycle, "draft", attempts=1, first_read=first, **extra):
                 self.append("terminal_halted", reason="draft_guard_unavailable")
         elif d.action == A.HALT_UNAVAILABLE:
             self.append("terminal_halted", reason="draft_guard_unavailable")
@@ -717,7 +725,8 @@ def assert_scoped(calls):
         assert f"--repo {REPO}" in call or f"repos/{REPO}/" in call, call
 
 
-def engaged(tmp_path, gh, cycle="fix-1", name="run", **kw):
+def engaged(tmp_path, gh, cycle=mg.RUN_CYCLE, name="run", **kw):
+    """An attached PR the guard just made a draft (the attach path of Wave 0)."""
     run = Guarded(tmp_path, gh, name=name, **kw)
     assert run.engage(cycle).action == A.ENGAGE
     assert gh.is_draft() is True
@@ -725,11 +734,10 @@ def engaged(tmp_path, gh, cycle="fix-1", name="run", **kw):
 
 
 def full_cycle(run, cycle="fix-1"):
-    """Engage -> edit -> push -> release -> re-trigger of one fix cycle."""
-    run.engage(cycle)
+    """Engage (once) -> edit -> push -> re-trigger of one fix cycle: it never releases."""
+    run.engage(mg.RUN_CYCLE)
     run.edit(cycle)
     run.push(cycle)
-    run.release(cycle)
     run.rereview(cycle)
 
 
@@ -745,11 +753,16 @@ def test_guard_modes_ordinals_and_resume_authority(fake_gh, tmp_path):
     ]
     for index, (mode, ordinal) in enumerate(inert):
         run = Guarded(tmp_path, fake_gh, mode=mode, ordinal=ordinal, name=f"i{index}")
-        d = run.engage("fix-1")
+        d = run.engage(mg.RUN_CYCLE)
         assert d.action == A.NOOP and d.reason in ("mode_off", "ordinal")
         assert run.pre_push() is True
         assert run.events() == []
         assert mg.guard_status(run.guard(), mode, ordinal) == "off"
+        # The end-of-run steps are inert as well: no read and no call.
+        assert run.checkpoint().action == A.NOOP
+        assert run.final_release().action == A.NOOP
+        assert run.events() == []
+        assert run.ready_calls() == []
     assert fake_gh.calls() == []  # no call at all, so no `pr ready`
     assert ready_calls(fake_gh) == []
 
@@ -758,25 +771,25 @@ def test_guard_modes_ordinals_and_resume_authority(fake_gh, tmp_path):
     before = len(fake_gh.calls())
     for mode, ordinal in inert:
         held.mode, held.ordinal = mode, ordinal
-        d = held.decide_resume()
+        d = held.resume_run()
         assert d.action == A.REPORT_HELD and d.reason == "held_report"
         assert mg.guard_status(held.guard(), mode, ordinal) == "held"
     held.mode, held.ordinal = mg.GuardMode.DRAFT, 3
-    assert held.decide_resume().action == A.NOOP
+    assert held.resume_run().action == A.NOOP
     assert fake_gh.is_draft() is True
     assert [c for c in fake_gh.calls()[before:] if c.startswith("pr ready")] == []
 
-    # A settled guard is not reported as held.
+    # A settled guard is not reported as held; only the final decision settled it.
     held.push("fix-1")
-    held.release("fix-1")
+    assert held.final_release().action == A.RELEASE
     held.mode = mg.GuardMode.OFF
-    assert held.decide_resume().action == A.NOOP
+    assert held.resume_run().action == A.NOOP
     assert held.status() == "released"
 
 
 def test_attach_and_create_preserve_preexisting_draft(fake_gh, tmp_path):
     run = Guarded(tmp_path, fake_gh, is_draft=True)
-    d = run.engage("fix-1")
+    d = run.engage(mg.RUN_CYCLE)
     assert d.action == A.SKIP_ALREADY_DRAFT and d.cause == "already_draft"
     settled = run.of_type("draft_guard_settled")
     assert [(e["outcome"], e["cause"], e["original_is_draft"]) for e in settled] == [
@@ -787,61 +800,81 @@ def test_attach_and_create_preserve_preexisting_draft(fake_gh, tmp_path):
     # Every later step is inert: the PR is never made ready, in this cycle or the next.
     run.edit("fix-1")
     run.push("fix-1")
-    assert run.release("fix-1").reason == "not_held"
-    assert run.engage("fix-2").reason == "disabled"
+    assert run.final_release().reason == "off"
+    assert run.checkpoint().reason == "not_held"
+    assert run.post_ready("findings_fixable").reason == "not_final"
+    assert run.engage(mg.RUN_CYCLE).reason == "disabled"
     assert run.ready_calls() == []
     assert_never_readied(fake_gh)
     assert fake_gh.is_draft() is True
     assert run.status() == "off"
 
+    # A PR this run created is the other case: the run owns its draft from the start.
+    mine = created(tmp_path, fake_gh, name="mine")
+    assert mine.guard()["original_is_draft"] is False
+    assert mine.guard()["owned_draft"] is True and mine.guard()["run_owned"] is True
+    assert mine.guard()["phase"] == "held" and mine.ready_calls() == []
+
 
 def test_guard_engages_at_routed_finding_once_per_cycle(fake_gh, tmp_path):
-    run = Guarded(tmp_path, fake_gh)
-    cycle = mg.fix_cycle_id("fix", mg.next_cycle_number(run.events(), "fix"))
-    assert cycle == "fix-1"
-    assert run.engage(cycle).action == A.ENGAGE
+    # The guard engages once, at create; a fix cycle makes only checkpoints.
+    run = created(tmp_path, fake_gh)
     requests = run.of_type("draft_guard_requested")
-    assert [(e["cycle_id"], e["to"]) for e in requests] == [("fix-1", "draft")]
+    assert [(e["cycle_id"], e["to"], e["purpose"]) for e in requests] == [
+        ("run", "draft", "created_draft")
+    ]
     assert requests[0]["timeline_baseline"] == 0
     assert requests[0]["original_is_draft"] is False
-    # Once per cycle id: the same cycle reaching the end of Wave 3 again does nothing.
-    again = run.engage(cycle)
-    assert again.action == A.NOOP and again.reason == "already_held"
-    assert len(run.of_type("draft_guard_requested")) == 1
-    # A conflict cycle never engages, whatever the phase.
-    for conflict in ("conflict-1", "sync-1"):
-        d = run.engage(conflict)
-        assert d.action == A.NOOP and d.reason == "conflict_cycle"
+    assert requests[0]["expected_head"] == HEAD
 
-    # After the cycle is released, the next routed finding is the next cycle id; a
-    # CI-fix cycle engages with kind ci and its own counter.
+    cycle = mg.fix_cycle_id("fix", mg.next_cycle_number(run.events(), "fix"))
+    assert cycle == "fix-1"
+    assert run.checkpoint().reason == "held_ok"
     run.edit(cycle)
     run.push(cycle)
-    run.release(cycle)
+    assert run.checkpoint().reason == "held_ok"
     second = mg.fix_cycle_id("fix", mg.next_cycle_number(run.events(), "fix"))
     assert second == "fix-2"
-    assert run.engage(second).action == A.ENGAGE
+    run.edit(second)
     run.push(second)
-    run.release(second)
+    assert run.checkpoint().reason == "held_ok"
     ci = mg.fix_cycle_id("ci", mg.next_cycle_number(run.events(), "ci"))
     assert ci == "ci-1"
-    assert run.engage(ci).action == A.ENGAGE
-    assert [e["cycle_id"] for e in run.of_type("draft_guard_requested")] == [
-        "fix-1",
-        "fix-1",
-        "fix-2",
-        "fix-2",
-        "ci-1",
-    ]
+    run.edit(ci)
+    run.push(ci)
+    assert run.checkpoint().reason == "held_ok"
+    assert len(run.of_type("draft_guard_requested")) == 1
+
+    # A guard held under `run` never rebinds: a cycle that reached the engage step
+    # anyway gets already_held and logs nothing.
+    for later in (cycle, second, ci):
+        d = run.engage(later)
+        assert (d.action, d.reason) == (A.NOOP, "already_held")
+    assert len(run.of_type("draft_guard_requested")) == 1
+    assert run.guard()["cycle_id"] == mg.RUN_CYCLE
+    # A conflict cycle never engages, whatever the phase.
+    for conflict in ("conflict-1", "sync-1"):
+        d = run.engage(conflict)
+        assert d.action == A.NOOP and d.reason == "conflict_cycle"
+    assert run.ready_calls() == []
+    assert run.guard()["phase"] == "held"
+    assert fake_gh.is_draft() is True
     # A conflict cycle on a fresh run never engages and logs nothing.
     fresh = Guarded(tmp_path, fake_gh, name="fresh")
     assert fresh.engage("conflict-1").reason == "conflict_cycle"
     assert fresh.events() == []
+    assert fresh.guard() is None and fresh.ready_calls() == []
+    assert fresh.status() == "unavailable"
 
 
 def test_acceptance_trace_event_order(fake_gh, tmp_path):
-    run = Guarded(tmp_path, fake_gh)
-    full_cycle(run)
+    run = created(tmp_path, fake_gh)
+    run.edit("fix-1")
+    run.push("fix-1")
+    assert run.checkpoint().reason == "held_ok"
+    run.rereview("fix-1")  # the re-trigger goes out while the PR is still a draft
+    run.append("review_detected", reviewer="augment", head_sha=TARGET)
+    assert run.final_release().action == A.RELEASE
     wanted = {
         "draft_guard_requested",
         "draft_guard_settled",
@@ -862,56 +895,61 @@ def test_acceptance_trace_event_order(fake_gh, tmp_path):
         ("draft_guard_settled", "confirmed"),
         ("fix_applied", None),
         ("push_completed", None),
+        ("rereview_requested", None),
         ("draft_guard_requested", "ready"),
         ("draft_guard_settled", "confirmed"),
-        ("rereview_requested", None),
     ]
-    types = run.types()
-    release_settle = len(types) - 1 - types[::-1].index("draft_guard_settled")
-    assert types.index("rereview_requested") > release_settle
-    assert "rereview_requested" not in types[:release_settle]
     assert fake_gh.is_draft() is False
     assert run.status() == "released"
 
 
 def test_guard_releases_only_after_publication_or_zero_edit_proof(fake_gh, tmp_path):
-    run = engaged(tmp_path, fake_gh)
+    run = created(tmp_path, fake_gh)
+    # A zero-edit cycle is a checkpoint and nothing else: the PR stays a draft.
+    assert run.checkpoint().reason == "held_ok"
+    assert run.ready_calls() == [] and fake_gh.is_draft() is True
+    assert run.guard()["phase"] == "held"
+    # A confirmed push alone does not release either.
     run.edit("fix-1")
-    # No completed push: hold. A push whose head is not the target: hold.
-    d = run.release("fix-1", push_completed=False)
-    assert (d.action, d.reason) == (A.HOLD, "push_not_completed")
-    key = run.push_start("fix-1")
-    run.push_land("fix-1", key)
+    run.push("fix-1")
+    assert run.checkpoint().reason == "held_ok"
+    assert run.ready_calls() == [] and fake_gh.is_draft() is True
+    assert run.guard()["phase"] == "held"
+    # Only the final decision releases, and it needs every push confirmed and the live
+    # head to be the one the run pushed.
+    key = run.push_start("fix-2")  # initiated, not landed
+    d = run.final_release()
+    assert (d.action, d.reason) == (A.HOLD, "push_unconfirmed")
+    run.push_land("fix-2", key)
     run.head = "c" * 40  # someone pushed on top: the head is no longer the target
     run.sync()
-    d = run.release("fix-1")
+    d = run.final_release()
     assert (d.action, d.reason) == (A.HOLD, "head_mismatch")
     assert fake_gh.is_draft() is True
     assert_never_readied(fake_gh)
-    # The head equals the target: released, before any re-trigger.
     run.head = TARGET
     run.sync()
-    d = run.release("fix-1")
-    assert (d.action, d.reason) == (A.RELEASE, "pushed")
-    assert fake_gh.is_draft() is False
-    assert "rereview_requested" not in run.types()
-
-    # A zero-edit cycle after a fixing cycle releases with no_edits and no push.
-    assert run.engage("fix-2").action == A.ENGAGE
-    d = run.release("fix-2", applied_edits=0, push_completed=False)
-    assert (d.action, d.reason, d.cause) == (A.RELEASE, "no_edits", "no_edits")
+    d = run.final_release()
+    assert (d.action, d.reason, d.cause) == (A.RELEASE, "final", "final")
     assert fake_gh.is_draft() is False
     assert run.guard()["phase"] == "released"
-    assert run.types().count("push_completed") == 1  # only the first cycle pushed
+    assert run.types().count("push_completed") == 2
+
+    # A run with no edit at all reaches the same decision and releases once.
+    zero = created(tmp_path, fake_gh, name="zero")
+    assert zero.ready_calls() == [] and fake_gh.is_draft() is True
+    assert zero.final_release().action == A.RELEASE
+    assert len(zero.ready_calls()) == 1
+    assert "push_completed" not in zero.types()
 
 
 def test_guard_holds_on_unpublished_or_uncertain_exits(fake_gh, tmp_path):
-    def check(name, run):
+    def check(name, run, phases=("held",)):
         # The exit leaves the PR a draft the run owns, and the report says held.
         assert fake_gh.is_draft() is True, name
         assert run.status() == "held", name
         assert run.guard()["owned_draft"] is True, name
-        assert run.guard()["phase"] in ("held", "release_pending"), name
+        assert run.guard()["phase"] in phases, name
 
     # Validation fails after engage, or the run halts before the push.
     run = engaged(tmp_path, fake_gh, name="validation")
@@ -937,22 +975,25 @@ def test_guard_holds_on_unpublished_or_uncertain_exits(fake_gh, tmp_path):
     check("ambiguous", ambiguous)
     assert ambiguous.ready_calls() == []
 
-    # The release could not be confirmed.
+    # The release could not be confirmed: the draft stays owned, the phase is its own.
     unconfirmed = engaged(tmp_path, fake_gh, name="unconfirmed")
     unconfirmed.edit("fix-1")
     unconfirmed.push("fix-1")
     fake_gh.flag("fail_ready")
-    unconfirmed.release("fix-1")
+    unconfirmed.final_release()
     fake_gh.flag("fail_ready", False)
-    check("unconfirmed", unconfirmed)
+    check("unconfirmed", unconfirmed, phases=("release_pending",))
     assert len(unconfirmed.ready_calls()) == 2  # the attempt and its one retry failed
+    halt = unconfirmed.of_type("terminal_halted")[-1]
+    assert halt["reason"] == "draft_guard_release_failed"
+    assert unconfirmed.guard()["ready_calls"] == 0  # no ready call landed
 
 
 def test_guard_engage_failure_blocks_edits(fake_gh, tmp_path):
     # The mutation fails: request, settled(failed), halt, no edit.
     fake_gh.flag("fail_ready")
     run = Guarded(tmp_path, fake_gh)
-    run.engage("fix-1")
+    run.engage(mg.RUN_CYCLE)
     run.edit("fix-1")
     types = run.types()
     assert types == [
@@ -965,35 +1006,38 @@ def test_guard_engage_failure_blocks_edits(fake_gh, tmp_path):
     assert "fix_applied" not in types
     assert fake_gh.is_draft() is False
     assert run.status() == "unavailable"
+    assert run.ready_calls() == []
 
     # The read fails: no request exists, the halt reason still reports unavailable.
     fake_gh.flag("fail_ready", False)
     fake_gh.flag("fail_view")
     unread = Guarded(tmp_path, fake_gh, name="unread")
-    d = unread.engage("fix-1")
+    d = unread.engage(mg.RUN_CYCLE)
     assert (d.action, d.reason) == (A.HALT_UNAVAILABLE, "read_failed")
     unread.edit("fix-1")
     assert unread.types() == ["terminal_halted"]
     assert unread.guard() is None
     assert mg.guard_status(unread.guard(), unread.mode, unread.ordinal) == "unavailable"
     assert unread.status() == "unavailable"
+    assert unread.ready_calls() == []
     fake_gh.flag("fail_view", False)
 
     # The timeline is unreadable at engage: halt before any edit as well.
     fake_gh.flag("fail_timeline")
     blind = Guarded(tmp_path, fake_gh, name="blind")
-    d = blind.engage("fix-1")
+    d = blind.engage(mg.RUN_CYCLE)
     assert (d.action, d.reason) == (A.HALT_UNAVAILABLE, "timeline_unreadable")
     blind.edit("fix-1")
     assert "fix_applied" not in blind.types()
     assert blind.status() == "unavailable"
+    assert blind.ready_calls() == []
     assert fake_gh.is_draft() is False
 
 
 def test_guard_release_failure_retries_once_and_reports(fake_gh, tmp_path):
     # Attempt 1 fails; before attempt 2 a person marks the PR ready: the script answers
-    # changed false, which counts as confirmed.
-    run = engaged(tmp_path, fake_gh)
+    # changed false, which counts as confirmed once the final decision is run again.
+    run = created(tmp_path, fake_gh)
     run.edit("fix-1")
     run.push("fix-1")
     fake_gh.flag("fail_ready")
@@ -1002,7 +1046,8 @@ def test_guard_release_failure_retries_once_and_reports(fake_gh, tmp_path):
         fake_gh.flag("fail_ready", False)
         run.person_toggles(False)
 
-    run.release("fix-1", between=person_readies)
+    d = run.final_release(between=person_readies)
+    assert d.action == A.RELEASE
     keys = [e["idempotency_key"] for e in run.of_type("draft_guard_requested")]
     assert [k.rsplit(":", 1)[1] for k in keys if ":ready:" in k] == ["a1", "a2"]
     settles = run.of_type("draft_guard_settled")
@@ -1011,28 +1056,32 @@ def test_guard_release_failure_retries_once_and_reports(fake_gh, tmp_path):
         ("ready", "confirmed"),
     ]
     assert settles[-1]["changed"] is False
-    assert run.guard()["phase"] == "released"
+    guard = run.guard()
+    assert guard["phase"] == "released" and guard["release_cause"] == "final"
     assert run.status() == "released"
+    # A window that finds a fixable finding re-drafts the PR the run owns.
+    d = run.post_ready("findings_fixable")
+    assert (d.action, d.reason) == (A.ENGAGE, "post_ready_findings_fixable")
+    assert fake_gh.is_draft() is True
+    assert run.guard()["phase"] == "held" and run.status() == "held"
 
     # Both attempts fail: one retry only, the draft is still owned and reported held.
     fake_gh.flag("fail_ready", False)
-    stuck = engaged(tmp_path, fake_gh, name="stuck")
+    stuck = created(tmp_path, fake_gh, name="stuck")
     stuck.edit("fix-1")
     stuck.push("fix-1")
     fake_gh.flag("fail_ready")
-    stuck.release("fix-1")
-    ready_requests = [
-        e for e in stuck.of_type("draft_guard_requested") if e["to"] == "ready"
-    ]
-    assert len(ready_requests) == 2
+    stuck.final_release()
+    assert len(ready_requests(stuck)) == 2
     guard = stuck.guard()
     assert guard["phase"] == "release_pending" and guard["owned_draft"] is True
     assert guard["failed_mutations"] == 2
     assert stuck.status() == "held"
+    assert stuck.guard()["ready_calls"] == 0
     assert fake_gh.is_draft() is True
-    # The next checkpoint retries the release instead of engaging again.
+    # A resume retries the release instead of engaging again.
     fake_gh.flag("fail_ready", False)
-    d = stuck.engage("fix-2")
+    d = stuck.resume_run()
     assert d.action == A.RETRY_RELEASE
 
 
@@ -1045,7 +1094,7 @@ def test_guard_external_toggle_and_roundtrip_disable(fake_gh, tmp_path):
     run.person_toggles(True)
     assert fake_gh.is_draft() is True
     run.push("fix-1")
-    d = run.release("fix-1")
+    d = run.final_release()
     assert (d.action, d.reason, d.cause) == (
         A.SKIP_USER_OVERRIDE,
         "user_override",
@@ -1057,16 +1106,19 @@ def test_guard_external_toggle_and_roundtrip_disable(fake_gh, tmp_path):
     # The run continues: the push stayed, and the guard makes no more draft calls.
     run.rereview("fix-1")
     assert run.types()[-2:] == ["draft_guard_settled", "rereview_requested"]
-    assert run.engage("fix-2").reason == "disabled"
-    assert run.release("fix-2").reason == "not_held"
+    assert run.engage(mg.RUN_CYCLE).reason == "disabled"
+    assert run.final_release().reason == "off"
     assert run.ready_calls() == []
     assert fake_gh.is_draft() is True  # the person's state is left alone
 
     # A person readies the held PR once: the flag no longer matches the held phase.
     ready = engaged(tmp_path, fake_gh, name="ready")
     ready.person_toggles(False)
-    d = ready.release("fix-1")
+    d = ready.final_release()
     assert d.action == A.SKIP_USER_OVERRIDE
+    assert ready.ready_calls() == []
+    assert ready.status() == "user_override"
+    assert ready.guard()["phase"] == "disabled"
 
     # Slack: a failed mutation of the run itself is not foreign.
     slack = engaged(tmp_path, fake_gh, name="slack")
@@ -1089,6 +1141,7 @@ def test_guard_external_toggle_and_roundtrip_disable(fake_gh, tmp_path):
         complete=True,
     )
     assert mg.classify_toggles(guard, far) == "foreign"
+    assert slack.guard()["phase"] == "held" and slack.ready_calls() == []
 
 
 def test_guard_missing_timeline_or_ambiguous_intent_never_readies(fake_gh, tmp_path):
@@ -1097,27 +1150,29 @@ def test_guard_missing_timeline_or_ambiguous_intent_never_readies(fake_gh, tmp_p
     run.push("fix-1")
     # The timeline call fails: the read is incomplete, the guard holds.
     fake_gh.flag("fail_timeline")
-    d = run.release("fix-1")
+    d = run.final_release()
     assert (d.action, d.reason) == (A.HOLD, "timeline_unreadable")
     fake_gh.flag("fail_timeline", False)
     # The timeline is shorter than the run's own transitions: events are missing.
     run.transitions = 0
     run.sync()
-    d = run.release("fix-1")
+    d = run.final_release()
     assert (d.action, d.reason) == (A.HOLD, "timeline_unreadable")
     assert fake_gh.is_draft() is True
     assert run.ready_calls() == []
+    assert run.guard()["phase"] == "held"
 
     # Resume with an unsettled ready request whose live state fits neither outcome.
     pending = engaged(tmp_path, fake_gh, name="pending")
     pending.push("fix-1")
-    pending.request("fix-1", "ready")
+    pending.request(mg.RUN_CYCLE, "ready", purpose="final")
     pending.person_toggles(True)  # an extra transition: observed is run_toggles + 1
-    d = pending.decide_resume()
+    d = pending.resume_run()
     assert (d.action, d.reason) == (A.RECONCILE, "ambiguous")
     pending.reconcile(d)  # ambiguous: no settle and no mutation
     assert len(pending.of_type("draft_guard_settled")) == 1
     assert pending.guard()["phase"] == "release_pending"
+    assert pending.status() == "held"
     assert pending.ready_calls() == []
     assert fake_gh.is_draft() is True
 
@@ -1125,52 +1180,52 @@ def test_guard_missing_timeline_or_ambiguous_intent_never_readies(fake_gh, tmp_p
 def test_guard_crash_boundaries_and_push_recovery_abc(fake_gh, tmp_path):
     # (a) Crash after request(draft), before the mutation: the live PR is not a draft.
     a = Guarded(tmp_path, fake_gh, name="a")
-    a.request("fix-1", "draft", first_read=a.read())
-    d = a.decide_resume()
+    a.request(mg.RUN_CYCLE, "draft", first_read=a.read())
+    d = a.resume_run()
     assert (d.action, d.reason, d.cause) == (A.RECONCILE, "not_applied", "not_applied")
     a.reconcile(d)
     assert a.guard() is None  # the first record never took effect
-    assert a.engage("fix-1").action == A.ENGAGE  # the next cycle engages normally
+    assert a.engage(mg.RUN_CYCLE).action == A.ENGAGE  # the next run engages normally
     assert a.guard()["phase"] == "held"
     assert len(a.of_type("draft_guard_requested")) == 2
+    assert a.ready_calls() == []
 
     # (b) Crash after the mutation, before the settle: the live PR is a draft.
     fake_gh.configure()
     b = Guarded(tmp_path, fake_gh, name="b")
-    b.request("fix-1", "draft", first_read=b.read())
+    b.request(mg.RUN_CYCLE, "draft", first_read=b.read())
     assert b.script("--to", "draft").json["changed"] is True
     b.transitions += 1
     b.sync()
-    d = b.decide_resume()
+    d = b.resume_run()
     assert (d.action, d.reason) == (A.RECONCILE, "resume_reconciled")
     b.reconcile(d)
     assert b.guard()["phase"] == "held" and b.guard()["run_toggles"] == 1
-    assert b.engage("fix-1").reason == "already_held"
+    assert b.engage(mg.RUN_CYCLE).reason == "already_held"
+    assert b.ready_calls() == []
+    assert b.guard()["phase"] == "held"
 
-    # (c) A ready request settled not_applied stays HELD and is released after the
-    # publication check (the push completed normally before the crash).
+    # (c) A ready request settled not_applied stays HELD; the final decision, not the
+    # resume, is what releases it afterwards.
     fake_gh.configure()
     c = engaged(tmp_path, fake_gh, name="c")
     c.edit("fix-1")
     c.push("fix-1")
-    c.request("fix-1", "ready")  # crash before the mutation
-    d = c.decide_resume()
+    c.request(mg.RUN_CYCLE, "ready", purpose="final")  # crash before the mutation
+    d = c.resume_run()
     assert (d.action, d.reason) == (A.RECONCILE, "not_applied")
     c.reconcile(d)
     assert c.guard()["phase"] == "held"
-    d = c.decide_resume()
-    assert (d.action, d.reason) == (A.RELEASE, "pushed")
-    c.release("fix-1")
+    assert c.ready_calls() == []
+    d = c.resume_run()
+    assert (d.action, d.reason) == (A.NOOP, "nothing_to_do")
+    assert c.final_release().action == A.RELEASE
     assert c.guard()["phase"] == "released" and fake_gh.is_draft() is False
 
     # (d) A dangling push_initiated resolved by the real crash recovery, never by a
-    # hand-written branch string.
-    expected = {
-        True: ("landed", A.RELEASE, "pushed"),
-        False: ("not_landed", A.NOOP, "held_through_redrive"),
-        None: ("ambiguous", A.HOLD, "ambiguous_remote_tip"),
-    }
-    for index, (reachable, (branch, action, reason)) in enumerate(expected.items()):
+    # hand-written branch string. The answer of resume row 4 is not asserted.
+    expected = {True: "landed", False: "not_landed", None: "ambiguous"}
+    for index, (reachable, branch) in enumerate(expected.items()):
         fake_gh.configure()
         run = engaged(tmp_path, fake_gh, name=f"d{index}")
         run.edit("fix-1")
@@ -1182,32 +1237,44 @@ def test_guard_crash_boundaries_and_push_recovery_abc(fake_gh, tmp_path):
         assert dangling and dangling["target_sha"] == TARGET
         got, _ = run.resume_dangling_push(reachable, observed="e" * 40)
         assert got == branch
-        d = run.decide_resume(branch=got, target_sha=dangling["target_sha"])
-        assert (d.action, d.reason) == (action, reason), branch
-        if d.action == A.RELEASE:
-            # Recovery synthesized push_completed, so a later resume also sees published.
-            assert run.resume_inputs()["published"] is True
-            run.release("fix-1")
+        d = run.resume_run(branch=got)
+        if branch == "landed":
+            # Recovery synthesized push_completed, which the final decision counts.
+            assert "push_completed" in run.types()
+            assert run.evidence().pushes_unconfirmed == 0
+            assert fake_gh.is_draft() is True  # the resume itself never releases
+            assert run.ready_calls() == []
+            assert run.final_release().action == A.RELEASE
             assert fake_gh.is_draft() is False
             assert len(run.ready_calls()) == 1
         else:
+            expected_answer = {
+                "not_landed": (A.NOOP, "held_through_redrive"),
+                "ambiguous": (A.HOLD, "ambiguous_remote_tip"),
+            }[branch]
+            assert (d.action, d.reason) == expected_answer, branch
             assert fake_gh.is_draft() is True
             assert run.ready_calls() == []
+            assert run.guard()["phase"] == "held"
 
-    # (e) Crash after a normal push_completed, before the release: no dangling window.
+    # (e) Crash after a normal push_completed, before the final decision: no dangling
+    # window, and the re-trigger already went out while the PR was a draft.
     fake_gh.configure()
     e = engaged(tmp_path, fake_gh, name="e")
     e.edit("fix-1")
     e.push("fix-1")
     assert detect_crash_window(e.log) is None
-    inputs = e.resume_inputs()
-    assert inputs["published"] is True
-    d = e.decide_resume(branch=None)
-    assert (d.action, d.reason) == (A.RELEASE, "pushed")
-    e.release("fix-1")
-    e.rereview("fix-1")  # the S5a logic runs only after the release
+    assert e.evidence().pushes_unconfirmed == 0
+    e.resume_run(branch=None)  # row 4's answer is not asserted here
+    assert e.ready_calls() == []
+    e.rereview("fix-1")
+    d = e.final_release()
+    assert (d.action, d.reason) == (A.HOLD, "review_pending")
+    assert e.ready_calls() == [] and fake_gh.is_draft() is True
+    e.append("review_detected", reviewer="augment", head_sha=TARGET)
+    assert e.final_release().action == A.RELEASE
     types = e.types()
-    assert types.index("rereview_requested") > max(
+    assert types.index("rereview_requested") < max(
         i for i, t in enumerate(types) if t == "draft_guard_settled"
     )
     assert fake_gh.is_draft() is False
@@ -1216,12 +1283,13 @@ def test_guard_crash_boundaries_and_push_recovery_abc(fake_gh, tmp_path):
     fake_gh.configure()
     f = engaged(tmp_path, fake_gh, name="f")
     assert f.read().is_draft is True
-    assert f.engage("fix-1").reason == "already_held"  # not SKIP_ALREADY_DRAFT
+    assert f.engage(mg.RUN_CYCLE).reason == "already_held"  # not SKIP_ALREADY_DRAFT
     assert f.guard()["phase"] == "held"
-    assert f.decide_resume().action == A.NOOP
+    assert f.resume_run().action == A.NOOP
     f.edit("fix-1")
     f.push("fix-1")
-    f.release("fix-1")
+    assert f.ready_calls() == []
+    assert f.final_release().action == A.RELEASE
     assert f.guard()["phase"] == "released" and fake_gh.is_draft() is False
 
 
@@ -1238,7 +1306,9 @@ def test_guard_closed_merged_or_moved_head_forbids_mutation(fake_gh, tmp_path):
     after = [e["event_type"] for e in run.events()[index + 1 :]]
     assert "push_initiated" not in after and "push_completed" not in after
     assert "push_decision" not in run.types()
-    d = run.release("fix-1", applied_edits=0, push_completed=False)
+    d = run.checkpoint()
+    assert (d.action, d.reason) == (A.HALT_PR_NOT_OPEN, "pr_not_open")
+    d = run.final_release()
     assert (d.action, d.reason) == (A.HALT_PR_NOT_OPEN, "pr_not_open")
     assert run.guard()["phase"] == "held"
     assert fake_gh.is_draft() is True
@@ -1246,19 +1316,23 @@ def test_guard_closed_merged_or_moved_head_forbids_mutation(fake_gh, tmp_path):
 
     # The Pre-push check applies whatever the phase is, a disabled guard included.
     disabled = Guarded(tmp_path, fake_gh, name="disabled", is_draft=True)
-    disabled.engage("fix-1")
+    disabled.engage(mg.RUN_CYCLE)
     assert disabled.guard()["phase"] == "disabled"
     disabled.state = "CLOSED"
     disabled.sync()
     assert disabled.pre_push() is False
     assert disabled.of_type("terminal_halted")[0]["reason"] == "pr_not_open"
     assert "push_initiated" not in disabled.types()
+    assert disabled.ready_calls() == []
+    assert disabled.status() == "off"
 
     # Engage on a closed PR halts too, and a moved head holds the release.
     closed = Guarded(tmp_path, fake_gh, name="closed", state="CLOSED")
-    d = closed.engage("fix-1")
+    d = closed.engage(mg.RUN_CYCLE)
     assert (d.action, d.reason) == (A.HALT_PR_NOT_OPEN, "pr_not_open")
     assert closed.of_type("draft_guard_requested") == []
+    assert closed.guard() is None and closed.ready_calls() == []
+    assert closed.status() == "unavailable"
 
     fake_gh.configure()
     moved = engaged(tmp_path, fake_gh, name="moved")
@@ -1266,9 +1340,10 @@ def test_guard_closed_merged_or_moved_head_forbids_mutation(fake_gh, tmp_path):
     moved.push("fix-1")
     moved.head = "f" * 40
     moved.sync()
-    d = moved.release("fix-1")
+    d = moved.final_release()
     assert (d.action, d.reason) == (A.HOLD, "head_mismatch")
     assert moved.ready_calls() == []
+    assert moved.guard()["phase"] == "held"
     assert fake_gh.is_draft() is True
 
 
@@ -1277,6 +1352,8 @@ def test_guard_script_contract_scoping_and_legacy_fold(fake_gh, tmp_path):
     run = Guarded(tmp_path, fake_gh)
     assert run.script("--read").returncode == 0
     full_cycle(run)
+    assert run.ready_calls() == []
+    assert run.guard()["phase"] == "held"
     assert_scoped(fake_gh.calls())
     fake_gh.configure(state="MERGED")
     merged = run.script("--to", "ready")
@@ -1301,15 +1378,18 @@ def test_guard_script_contract_scoping_and_legacy_fold(fake_gh, tmp_path):
     # A new log folds the same way through RunLog and through the pure fold.
     new = Guarded(tmp_path, fake_gh, name="new")
     fake_gh.configure()
-    new.engage("fix-1")
+    new.engage(mg.RUN_CYCLE)
     assert new.log.rebuild_state()["draft_guard"] == mg.fold_draft_guard(new.events())
-    assert re.fullmatch(r"fix-[0-9]+", new.guard()["cycle_id"])
+    assert new.guard()["cycle_id"] == mg.RUN_CYCLE
+    assert new.ready_calls() == []
+    assert new.guard()["phase"] == "held"
 
 
 def test_guard_rebinds_a_held_guard_to_the_next_cycle(fake_gh, tmp_path):
+    """An old log: a guard held under a per-cycle id still rebinds to the next cycle."""
     second_target = "c" * 40
     # Cycle 1 pushes, but its release read fails (the guard stays held); cycle 2 engages.
-    run = engaged(tmp_path, fake_gh)
+    run = engaged(tmp_path, fake_gh, cycle="fix-1")
     run.edit("fix-1")
     run.push("fix-1")
     fake_gh.flag("fail_timeline")
@@ -1333,7 +1413,7 @@ def test_guard_rebinds_a_held_guard_to_the_next_cycle(fake_gh, tmp_path):
 
     # The variant where cycle 2's push never happened: the earlier push no longer counts as
     # publication, so a crash does not release a PR whose newest fix is still local only.
-    other = engaged(tmp_path, fake_gh, name="other")
+    other = engaged(tmp_path, fake_gh, cycle="fix-1", name="other")
     other.edit("fix-1")
     other.push("fix-1")
     fake_gh.flag("fail_timeline")
@@ -1346,6 +1426,17 @@ def test_guard_rebinds_a_held_guard_to_the_next_cycle(fake_gh, tmp_path):
     assert (d.action, d.reason) == (A.NOOP, "nothing_to_do")
     assert other.ready_calls() == []
     assert fake_gh.is_draft() is True
+    assert other.guard()["phase"] == "held"
+
+    # A guard held under `run` never rebinds: the same later cycle answers already_held.
+    whole = created(tmp_path, fake_gh, name="whole")
+    d = whole.engage("fix-2")
+    assert (d.action, d.reason) == (A.NOOP, "already_held")
+    assert whole.guard()["cycle_id"] == mg.RUN_CYCLE
+    assert len(whole.of_type("draft_guard_requested")) == 1
+    assert whole.ready_calls() == []
+    assert whole.guard()["phase"] == "held"
+    assert fake_gh.is_draft() is True
 
 
 # --- the whole-run driver operations (smoke tests) -----------------------------

Codegraph context
index_state: fresh  checked_at: 2026-12-12T01:42:30Z  worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-1047  projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-1047
call codegraph only when index_state: fresh, never to widen scope
Q2b dependents (not in the diff), codegraph rows are leads confirmed by Grep:
- The rewritten tests live only in tests/pr_submit/test_merge_guard_scenarios.py; no other file imports them (FakeGh and fake_gh are imported the other way round).
- Guarded.engage (changed: the attach path for the run cycle records purpose attach and expected_head) and Guarded.mutate (new optional expected_head): used inside this test file only.
- Guarded.release and Guarded.decide_resume are kept for the old-log rebind test; Task 11 deletes them with release_decision.
- Not reached by Task 6 on purpose: the new whole-run scenarios (Task 7) and prose (Tasks 8 to 10).
Delta diff from the previous reviewed tree (empty on the first review): diff --git a/.dev/tasks/to-do/TASK-WF-designSpecR1-20261212-013003/artifacts/t6-grep.log b/.dev/tasks/to-do/TASK-WF-designSpecR1-20261212-013003/artifacts/t6-grep.log
index 84e5cdf43..0f71e0b35 100644
--- a/.dev/tasks/to-do/TASK-WF-designSpecR1-20261212-013003/artifacts/t6-grep.log
+++ b/.dev/tasks/to-do/TASK-WF-designSpecR1-20261212-013003/artifacts/t6-grep.log
@@ -1,4 +1,4 @@
 327:        d = mg.release_decision(
-1368:    assert run.release("fix-1").action == A.HOLD
-1383:    run.release("fix-2", target=second_target)
-1392:    other.release("fix-1")
+1396:    assert run.release("fix-1").action == A.HOLD
+1411:    run.release("fix-2", target=second_target)
+1420:    other.release("fix-1")
diff --git a/.dev/tasks/to-do/TASK-WF-designSpecR1-20261212-013003/artifacts/t6-tests.log b/.dev/tasks/to-do/TASK-WF-designSpecR1-20261212-013003/artifacts/t6-tests.log
index 51a6c3e35..c57ccccc4 100644
--- a/.dev/tasks/to-do/TASK-WF-designSpecR1-20261212-013003/artifacts/t6-tests.log
+++ b/.dev/tasks/to-do/TASK-WF-designSpecR1-20261212-013003/artifacts/t6-tests.log
@@ -2,4 +2,4 @@
 ........................................................................ [ 98%]
 ..............................................                           [100%]
 
-================== 3714 passed, 1 skipped in 70.89s (0:01:10) ==================
+================== 3714 passed, 1 skipped in 94.77s (0:01:34) ==================
diff --git a/tests/pr_submit/test_merge_guard_scenarios.py b/tests/pr_submit/test_merge_guard_scenarios.py
index f8037080a..57487a52e 100644
--- a/tests/pr_submit/test_merge_guard_scenarios.py
+++ b/tests/pr_submit/test_merge_guard_scenarios.py
@@ -762,6 +762,7 @@ def test_guard_modes_ordinals_and_resume_authority(fake_gh, tmp_path):
         assert run.checkpoint().action == A.NOOP
         assert run.final_release().action == A.NOOP
         assert run.events() == []
+        assert run.ready_calls() == []
     assert fake_gh.calls() == []  # no call at all, so no `pr ready`
     assert ready_calls(fake_gh) == []
 
@@ -862,6 +863,8 @@ def test_guard_engages_at_routed_finding_once_per_cycle(fake_gh, tmp_path):
     fresh = Guarded(tmp_path, fake_gh, name="fresh")
     assert fresh.engage("conflict-1").reason == "conflict_cycle"
     assert fresh.events() == []
+    assert fresh.guard() is None and fresh.ready_calls() == []
+    assert fresh.status() == "unavailable"
 
 
 def test_acceptance_trace_event_order(fake_gh, tmp_path):
@@ -983,6 +986,7 @@ def test_guard_holds_on_unpublished_or_uncertain_exits(fake_gh, tmp_path):
     assert len(unconfirmed.ready_calls()) == 2  # the attempt and its one retry failed
     halt = unconfirmed.of_type("terminal_halted")[-1]
     assert halt["reason"] == "draft_guard_release_failed"
+    assert unconfirmed.guard()["ready_calls"] == 0  # no ready call landed
 
 
 def test_guard_engage_failure_blocks_edits(fake_gh, tmp_path):
@@ -1002,6 +1006,7 @@ def test_guard_engage_failure_blocks_edits(fake_gh, tmp_path):
     assert "fix_applied" not in types
     assert fake_gh.is_draft() is False
     assert run.status() == "unavailable"
+    assert run.ready_calls() == []
 
     # The read fails: no request exists, the halt reason still reports unavailable.
     fake_gh.flag("fail_ready", False)
@@ -1014,6 +1019,7 @@ def test_guard_engage_failure_blocks_edits(fake_gh, tmp_path):
     assert unread.guard() is None
     assert mg.guard_status(unread.guard(), unread.mode, unread.ordinal) == "unavailable"
     assert unread.status() == "unavailable"
+    assert unread.ready_calls() == []
     fake_gh.flag("fail_view", False)
 
     # The timeline is unreadable at engage: halt before any edit as well.
@@ -1024,6 +1030,7 @@ def test_guard_engage_failure_blocks_edits(fake_gh, tmp_path):
     blind.edit("fix-1")
     assert "fix_applied" not in blind.types()
     assert blind.status() == "unavailable"
+    assert blind.ready_calls() == []
     assert fake_gh.is_draft() is False
 
 
@@ -1070,6 +1077,7 @@ def test_guard_release_failure_retries_once_and_reports(fake_gh, tmp_path):
     assert guard["phase"] == "release_pending" and guard["owned_draft"] is True
     assert guard["failed_mutations"] == 2
     assert stuck.status() == "held"
+    assert stuck.guard()["ready_calls"] == 0
     assert fake_gh.is_draft() is True
     # A resume retries the release instead of engaging again.
     fake_gh.flag("fail_ready", False)
@@ -1164,6 +1172,7 @@ def test_guard_missing_timeline_or_ambiguous_intent_never_readies(fake_gh, tmp_p
     pending.reconcile(d)  # ambiguous: no settle and no mutation
     assert len(pending.of_type("draft_guard_settled")) == 1
     assert pending.guard()["phase"] == "release_pending"
+    assert pending.status() == "held"
     assert pending.ready_calls() == []
     assert fake_gh.is_draft() is True
 
@@ -1179,6 +1188,7 @@ def test_guard_crash_boundaries_and_push_recovery_abc(fake_gh, tmp_path):
     assert a.engage(mg.RUN_CYCLE).action == A.ENGAGE  # the next run engages normally
     assert a.guard()["phase"] == "held"
     assert len(a.of_type("draft_guard_requested")) == 2
+    assert a.ready_calls() == []
 
     # (b) Crash after the mutation, before the settle: the live PR is a draft.
     fake_gh.configure()
@@ -1193,6 +1203,7 @@ def test_guard_crash_boundaries_and_push_recovery_abc(fake_gh, tmp_path):
     assert b.guard()["phase"] == "held" and b.guard()["run_toggles"] == 1
     assert b.engage(mg.RUN_CYCLE).reason == "already_held"
     assert b.ready_calls() == []
+    assert b.guard()["phase"] == "held"
 
     # (c) A ready request settled not_applied stays HELD; the final decision, not the
     # resume, is what releases it afterwards.
@@ -1312,12 +1323,16 @@ def test_guard_closed_merged_or_moved_head_forbids_mutation(fake_gh, tmp_path):
     assert disabled.pre_push() is False
     assert disabled.of_type("terminal_halted")[0]["reason"] == "pr_not_open"
     assert "push_initiated" not in disabled.types()
+    assert disabled.ready_calls() == []
+    assert disabled.status() == "off"
 
     # Engage on a closed PR halts too, and a moved head holds the release.
     closed = Guarded(tmp_path, fake_gh, name="closed", state="CLOSED")
     d = closed.engage(mg.RUN_CYCLE)
     assert (d.action, d.reason) == (A.HALT_PR_NOT_OPEN, "pr_not_open")
     assert closed.of_type("draft_guard_requested") == []
+    assert closed.guard() is None and closed.ready_calls() == []
+    assert closed.status() == "unavailable"
 
     fake_gh.configure()
     moved = engaged(tmp_path, fake_gh, name="moved")
@@ -1337,6 +1352,8 @@ def test_guard_script_contract_scoping_and_legacy_fold(fake_gh, tmp_path):
     run = Guarded(tmp_path, fake_gh)
     assert run.script("--read").returncode == 0
     full_cycle(run)
+    assert run.ready_calls() == []
+    assert run.guard()["phase"] == "held"
     assert_scoped(fake_gh.calls())
     fake_gh.configure(state="MERGED")
     merged = run.script("--to", "ready")
@@ -1364,6 +1381,8 @@ def test_guard_script_contract_scoping_and_legacy_fold(fake_gh, tmp_path):
     new.engage(mg.RUN_CYCLE)
     assert new.log.rebuild_state()["draft_guard"] == mg.fold_draft_guard(new.events())
     assert new.guard()["cycle_id"] == mg.RUN_CYCLE
+    assert new.ready_calls() == []
+    assert new.guard()["phase"] == "held"
 
 
 def test_guard_rebinds_a_held_guard_to_the_next_cycle(fake_gh, tmp_path):
@@ -1407,6 +1426,7 @@ def test_guard_rebinds_a_held_guard_to_the_next_cycle(fake_gh, tmp_path):
     assert (d.action, d.reason) == (A.NOOP, "nothing_to_do")
     assert other.ready_calls() == []
     assert fake_gh.is_draft() is True
+    assert other.guard()["phase"] == "held"
 
     # A guard held under `run` never rebinds: the same later cycle answers already_held.
     whole = created(tmp_path, fake_gh, name="whole")
@@ -1414,6 +1434,9 @@ def test_guard_rebinds_a_held_guard_to_the_next_cycle(fake_gh, tmp_path):
     assert (d.action, d.reason) == (A.NOOP, "already_held")
     assert whole.guard()["cycle_id"] == mg.RUN_CYCLE
     assert len(whole.of_type("draft_guard_requested")) == 1
+    assert whole.ready_calls() == []
+    assert whole.guard()["phase"] == "held"
+    assert fake_gh.is_draft() is True
 
 
 # --- the whole-run driver operations (smoke tests) -----------------------------
Earlier blocking findings of this start (empty on the first review): F2.1 sev=blocking trigger=B1 ac=T6.AC3 at=tests/pr_submit/test_merge_guard_scenarios.py:1411-1416 anchor="Every scenario that engaged and still owns the draft, and ends without a final release, asserts that no ready call was made (the existing `ready_calls` helper) and that the fold's phase is `held`" chk=y,n,n,n family=ac3-phase-held fix=add `assert <run>.ready_calls() == []` and `assert <run>.guard()["phase"] == "held"` at the end of the runs `whole` (:1412-1416, neither present), crash scenario (a) (:1173-1181, phase asserted, no ready-call check) and `other` (:1397-1409, ready-call check present, no phase); also add an explicit no-ready-call assertion to the `disabled` (:1307-1309) and `closed` (:1317-1320) runs, which assert their own status first=A1 origin=late covers="asserts that no ready call was made ... and that the fold's phase is `held`": `whole` is new code in this task; it engages, owns the draft and ends with no final release, but asserts only cycle_id and the request count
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
