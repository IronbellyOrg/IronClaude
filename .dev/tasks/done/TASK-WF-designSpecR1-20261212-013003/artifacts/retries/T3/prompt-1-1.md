25b050fe4a32b1717aa9394ba0ad6e375a9246f6
Review one task for spec compliance.

Task brief: ## Task 3: Add the post-ready resume rows, package exports and the run-cycle trigger exclusion

Depends on: Task 1, Task 2

Edit `src/superclaude/pr_submit/merge_guard.py` (`resume_decision`, `__all__`), `src/superclaude/pr_submit/__init__.py` (the `from .merge_guard import (...)` block and the `__all__` list; re-locate by text), `src/superclaude/pr_submit/run_log.py` (the `REREVIEW_REQUESTED` branch of `rebuild_state`) and the tests `tests/pr_submit/test_merge_guard.py` and `tests/pr_submit/test_run_log.py`. Source sections 4.1, 4.6, 5.2 and 5.6.

In `resume_decision` add, after row 3 (the reconcile row), row 3a: phase `released` with `release_cause == "final"` returns `POST_READY_WINDOW` with reason `finalized_resume`; and row 3b: phase `release_pending` with `run_owned` and `redraft_pending` returns `POST_READY_WINDOW` with reason `redraft_resume`. Rows 3a and 3b answer `POST_READY_WINDOW` only when `_inert(mode, ordinal, RUN_CYCLE)` is `None`; with the mode off or the ordinal below 3 they fall through to the existing inert answers (`NOOP` or `REPORT_HELD`) and make no mutation. Leave row 4 and the existing keyword arguments unchanged in this task.

Export the new names from `merge_guard.__all__` and `pr_submit/__init__.py`: `RUN_CYCLE`, `FinalEvidence`, `final_release_decision`, `checkpoint_decision`, `post_ready_decision`, `post_ready_outcome`, `PURPOSE_CREATED_DRAFT`, `PURPOSE_FINAL`, `PURPOSE_POST_READY`, `POST_READY_OUTCOMES`. Keep `release_decision` exported until Task 11.

In `run_log.py`, make the `rereview_request_count` fold skip an event whose `cycle_id` equals the string `run` (import `RUN_CYCLE` from `.merge_guard`, which `run_log.py` already imports `fold_draft_guard` from). An event without `cycle_id` still counts once, as today.

Add tests: resume rows 3a and 3b (and that rows 1, 2 and 3 still win first); core cases for a released guard with `release_cause == "final"` at `("draft", 2)` and `("off", 3)` that return no `POST_READY_WINDOW`; the exports; in `tests/pr_submit/test_run_log.py`, an event stream with `rereview_requested{cycle_id:"run", reviewer:"augment"}` and `{cycle_id:"run", reviewer:"codex"}` leaves `rereview_request_count` at 0 while a `fix-1` cycle with two reviewers still counts 1.

Covers: REQ-1047005, REQ-1047008, REQ-1047009

Acceptance criteria:
- T3.AC1: `uv run pytest tests/pr_submit/test_merge_guard.py tests/pr_submit/test_run_log.py -v` passes.
- T3.AC2: `from superclaude.pr_submit import final_release_decision, checkpoint_decision, post_ready_decision, post_ready_outcome, FinalEvidence, RUN_CYCLE` works.
- T3.AC3: `RunLog.rebuild_state()` on a log holding two `run` triggers reports `rereview_request_count == 0`, and on a log with one `fix-1` cycle posted to two reviewers reports 1.
- T3.AC4: `resume_decision` on a guard in phase `released` with `release_cause == "final"` returns `POST_READY_WINDOW` at `("draft", 3)`, and on a guard in `release_pending` with `run_owned` and `redraft_pending` returns `POST_READY_WINDOW`; the same guards at `("draft", 2)` and `("off", 3)` return no `POST_READY_WINDOW`.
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
Start sha: 25b050fe4a32b1717aa9394ba0ad6e375a9246f6
Diff against the start snapshot: diff --git a/.dev/tasks/to-do/TASK-WF-designSpecR1-20261212-013003/artifacts/t3-lint.log b/.dev/tasks/to-do/TASK-WF-designSpecR1-20261212-013003/artifacts/t3-lint.log
new file mode 100644
index 000000000..4d367826b
--- /dev/null
+++ b/.dev/tasks/to-do/TASK-WF-designSpecR1-20261212-013003/artifacts/t3-lint.log
@@ -0,0 +1,2 @@
+All checks passed!
+71 files already formatted
diff --git a/.dev/tasks/to-do/TASK-WF-designSpecR1-20261212-013003/artifacts/t3-tests.log b/.dev/tasks/to-do/TASK-WF-designSpecR1-20261212-013003/artifacts/t3-tests.log
new file mode 100644
index 000000000..b6f849b63
--- /dev/null
+++ b/.dev/tasks/to-do/TASK-WF-designSpecR1-20261212-013003/artifacts/t3-tests.log
@@ -0,0 +1,5 @@
+........................................................................ [ 96%]
+........................................................................ [ 98%]
+..............................................                           [100%]
+
+======================= 3645 passed, 1 skipped in 53.75s =======================
diff --git a/src/superclaude/pr_submit/__init__.py b/src/superclaude/pr_submit/__init__.py
index e90ffda17..bedbc00ef 100644
--- a/src/superclaude/pr_submit/__init__.py
+++ b/src/superclaude/pr_submit/__init__.py
@@ -75,20 +75,30 @@ from .merge_guard import (
     BRANCH_AMBIGUOUS,
     BRANCH_LANDED,
     BRANCH_NOT_LANDED,
+    POST_READY_OUTCOMES,
+    PURPOSE_CREATED_DRAFT,
+    PURPOSE_FINAL,
+    PURPOSE_POST_READY,
+    RUN_CYCLE,
     Direction,
+    FinalEvidence,
     GuardAction,
     GuardDecision,
     GuardMode,
     GuardRead,
     Phase,
+    checkpoint_decision,
     classify_toggles,
     engage_decision,
+    final_release_decision,
     fix_cycle_id,
     fold_draft_guard,
     guard_status,
     held_cycle_published,
     next_cycle_number,
     pending_requests,
+    post_ready_decision,
+    post_ready_outcome,
     release_decision,
     resume_decision,
 )
@@ -178,20 +188,30 @@ __all__ = [
     "BRANCH_AMBIGUOUS",
     "BRANCH_LANDED",
     "BRANCH_NOT_LANDED",
+    "POST_READY_OUTCOMES",
+    "PURPOSE_CREATED_DRAFT",
+    "PURPOSE_FINAL",
+    "PURPOSE_POST_READY",
+    "RUN_CYCLE",
     "Direction",
+    "FinalEvidence",
     "GuardAction",
     "GuardDecision",
     "GuardMode",
     "GuardRead",
     "Phase",
+    "checkpoint_decision",
     "classify_toggles",
     "engage_decision",
+    "final_release_decision",
     "fix_cycle_id",
     "fold_draft_guard",
     "guard_status",
     "held_cycle_published",
     "next_cycle_number",
     "pending_requests",
+    "post_ready_decision",
+    "post_ready_outcome",
     "release_decision",
     "resume_decision",
     # reviewers (Augment + Codex)
diff --git a/src/superclaude/pr_submit/merge_guard.py b/src/superclaude/pr_submit/merge_guard.py
index 995d520f3..cdde74cb7 100644
--- a/src/superclaude/pr_submit/merge_guard.py
+++ b/src/superclaude/pr_submit/merge_guard.py
@@ -620,16 +620,6 @@ def _read_gate(guard: dict | None, read: GuardRead) -> GuardDecision | None:
     return None
 
 
-_REQUIRED_FACTS = (
-    "reviews_unanswered",
-    "rereview_pending",
-    "threads_blocking",
-    "threads_unanswered",
-    "pushes_unconfirmed",
-    "security_review",
-)
-
-
 def final_release_decision(
     *,
     mode: object,
@@ -664,9 +654,18 @@ def final_release_decision(
         return gated
     if read.auto_merge_armed:  # row 8
         return GuardDecision(GuardAction.HOLD, "auto_merge_armed")
-    for name in _REQUIRED_FACTS:  # row 9
-        if getattr(evidence, name) is None:
-            return GuardDecision(GuardAction.HOLD, f"{name}_unknown")
+    if evidence.reviews_unanswered is None:  # row 9
+        return GuardDecision(GuardAction.HOLD, "reviews_unanswered_unknown")
+    if evidence.rereview_pending is None:
+        return GuardDecision(GuardAction.HOLD, "rereview_pending_unknown")
+    if evidence.threads_blocking is None:
+        return GuardDecision(GuardAction.HOLD, "threads_blocking_unknown")
+    if evidence.threads_unanswered is None:
+        return GuardDecision(GuardAction.HOLD, "threads_unanswered_unknown")
+    if evidence.pushes_unconfirmed is None:
+        return GuardDecision(GuardAction.HOLD, "pushes_unconfirmed_unknown")
+    if evidence.security_review is None:
+        return GuardDecision(GuardAction.HOLD, "security_review_unknown")
     expected = guard.get("expected_head")
     if expected is None:
         return GuardDecision(GuardAction.HOLD, "expected_head_unknown")
@@ -846,6 +845,22 @@ def resume_decision(
         return GuardDecision(GuardAction.REPORT_HELD, "held_report")
     if pending:  # row 3
         return _reconcile(guard, read, pending)
+    if _inert(mode, ordinal, RUN_CYCLE) is None:
+        if (
+            phase == Phase.RELEASED.value
+            and guard.get("release_cause") == PURPOSE_FINAL
+        ):
+            return GuardDecision(
+                GuardAction.POST_READY_WINDOW, "finalized_resume"
+            )  # row 3a
+        if (
+            phase == Phase.RELEASE_PENDING.value
+            and guard.get("run_owned")
+            and guard.get("redraft_pending")
+        ):
+            return GuardDecision(
+                GuardAction.POST_READY_WINDOW, "redraft_resume"
+            )  # row 3b
     if phase == Phase.HELD.value and (dangling_branch == BRANCH_LANDED or published):
         if read is None:  # row 4
             return GuardDecision(GuardAction.HOLD, "read_failed")
@@ -875,20 +890,30 @@ __all__ = [
     "BRANCH_AMBIGUOUS",
     "BRANCH_LANDED",
     "BRANCH_NOT_LANDED",
+    "POST_READY_OUTCOMES",
+    "PURPOSE_CREATED_DRAFT",
+    "PURPOSE_FINAL",
+    "PURPOSE_POST_READY",
+    "RUN_CYCLE",
     "Direction",
+    "FinalEvidence",
     "GuardAction",
     "GuardDecision",
     "GuardMode",
     "GuardRead",
     "Phase",
+    "checkpoint_decision",
     "classify_toggles",
     "engage_decision",
+    "final_release_decision",
     "fix_cycle_id",
     "fold_draft_guard",
     "guard_status",
     "held_cycle_published",
     "next_cycle_number",
     "pending_requests",
+    "post_ready_decision",
+    "post_ready_outcome",
     "release_decision",
     "resume_decision",
 ]
diff --git a/src/superclaude/pr_submit/run_log.py b/src/superclaude/pr_submit/run_log.py
index b635bef33..e24260c15 100644
--- a/src/superclaude/pr_submit/run_log.py
+++ b/src/superclaude/pr_submit/run_log.py
@@ -21,7 +21,7 @@ import os
 import re
 from pathlib import Path
 
-from .merge_guard import fold_draft_guard
+from .merge_guard import RUN_CYCLE, fold_draft_guard
 from .models import EventType
 
 # The 7 idempotency sets (§11.4 + V1.1 addendum §6.3 + INV-S1).
@@ -175,7 +175,9 @@ class RunLog:
         ``rereview_request_count`` counts re-triggered push cycles: one cycle may
         post an Augment and a Codex re-trigger comment, so ``rereview_requested``
         events are folded by distinct ``cycle_id`` (an event without ``cycle_id``
-        still counts once each, so old logs rebuild to the same number).
+        still counts once each, so old logs rebuild to the same number). An event
+        whose ``cycle_id`` is the reserved run cycle (``run``) is skipped: the
+        whole-run draft guard's triggers are not push cycles.
         ``absent_reviewers`` is the sorted set of reviewers named by
         ``reviewer_absent`` events.
 
@@ -253,10 +255,11 @@ class RunLog:
             elif et == EventType.REREVIEW_REQUESTED.value:
                 # IDIOM A (count fold) — INV-R1 monotone re-trigger count, by cycle.
                 cycle_id = ev.get("cycle_id")
-                if cycle_id is None or cycle_id not in retriggered_cycles:
-                    state["rereview_request_count"] += 1
-                if cycle_id is not None:
-                    retriggered_cycles.add(cycle_id)
+                if cycle_id != RUN_CYCLE:
+                    if cycle_id is None or cycle_id not in retriggered_cycles:
+                        state["rereview_request_count"] += 1
+                    if cycle_id is not None:
+                        retriggered_cycles.add(cycle_id)
             elif et == EventType.REVIEWER_ABSENT.value and ev.get("reviewer"):
                 absent.add(ev["reviewer"])
             elif (
diff --git a/tests/pr_submit/test_merge_guard.py b/tests/pr_submit/test_merge_guard.py
index 3af772037..545968b99 100644
--- a/tests/pr_submit/test_merge_guard.py
+++ b/tests/pr_submit/test_merge_guard.py
@@ -2011,6 +2011,106 @@ def test_resume_row_8_ownership_unproven_when_live_draft():
     check(resume(guard=unowned, read=rd(is_draft=False)), A.NOOP, "nothing_to_do")
 
 
+# --- resume rows 3a and 3b: the post-ready window -------------------------------
+
+
+def finalized_guard(**overrides):
+    return run_guard("released", release_cause="final", owned_draft=False, **overrides)
+
+
+def redraft_guard(**overrides):
+    fields = {"redraft_pending": True, "release_cause": "post_ready"}
+    fields.update(overrides)
+    return run_guard("release_pending", **fields)
+
+
+def test_resume_row_3a_a_finalized_run_reopens_the_post_ready_window():
+    check(
+        resume(guard=finalized_guard()),
+        A.POST_READY_WINDOW,
+        "finalized_resume",
+    )
+
+
+def test_resume_row_3b_a_pending_owned_redraft_reopens_the_window():
+    check(resume(guard=redraft_guard()), A.POST_READY_WINDOW, "redraft_resume")
+
+
+def test_resume_rows_3a_and_3b_need_the_matching_guard():
+    check(
+        resume(guard=run_guard("released", release_cause="pushed")),
+        A.NOOP,
+        "nothing_to_do",
+    )
+    check(
+        resume(guard=run_guard("released", release_cause=None)),
+        A.NOOP,
+        "nothing_to_do",
+    )
+    # A pending release that is not a redraft keeps the retry row; so does an unowned one.
+    check(
+        resume(guard=run_guard("release_pending")),
+        A.RETRY_RELEASE,
+        "release_pending",
+    )
+    check(
+        resume(guard=redraft_guard(run_owned=False)),
+        A.RETRY_RELEASE,
+        "release_pending",
+    )
+    check(
+        resume(guard=redraft_guard(redraft_pending=False)),
+        A.RETRY_RELEASE,
+        "release_pending",
+    )
+
+
+@pytest.mark.parametrize(("mode", "ordinal"), [("draft", 2), ("off", 3), ("off", 1)])
+def test_resume_rows_3a_and_3b_make_no_window_when_inert(mode, ordinal):
+    for state in (finalized_guard(), redraft_guard()):
+        decision = resume(mode=mode, ordinal=ordinal, guard=state)
+        assert decision.action is not A.POST_READY_WINDOW, decision
+        assert decision.action in {A.NOOP, A.REPORT_HELD}, decision
+
+
+def test_resume_rows_1_2_and_3_still_win_before_rows_3a_and_3b():
+    check(resume(guard=None), A.NOOP, "no_guard")
+    check(
+        resume(guard=redraft_guard(), ordinal=2),
+        A.REPORT_HELD,
+        "held_report",
+    )
+    unsettled = finalized_guard(unsettled=1)
+    decision = resume(guard=unsettled, pending=[pending_request("ready")])
+    assert decision.action is A.RECONCILE, decision
+
+
+# --- the package exports --------------------------------------------------------
+
+NEW_EXPORTS = (
+    "RUN_CYCLE",
+    "FinalEvidence",
+    "final_release_decision",
+    "checkpoint_decision",
+    "post_ready_decision",
+    "post_ready_outcome",
+    "PURPOSE_CREATED_DRAFT",
+    "PURPOSE_FINAL",
+    "PURPOSE_POST_READY",
+    "POST_READY_OUTCOMES",
+    "release_decision",
+)
+
+
+@pytest.mark.parametrize("name", NEW_EXPORTS)
+def test_new_names_are_exported_from_the_module_and_the_package(name):
+    import superclaude.pr_submit as package
+
+    assert name in mg.__all__
+    assert name in package.__all__
+    assert getattr(package, name) is getattr(mg, name)
+
+
 # --- failed mutations, reconcile and held-cycle re-binding (review findings on PR 428) --
 
 
diff --git a/tests/pr_submit/test_run_log.py b/tests/pr_submit/test_run_log.py
index 39f911586..cc5ad8d98 100644
--- a/tests/pr_submit/test_run_log.py
+++ b/tests/pr_submit/test_run_log.py
@@ -263,6 +263,30 @@ def test_rereview_count_folds_by_distinct_cycle_across_reviewers(tmp_path):
     assert rl.rebuild_state()["rereview_request_count"] == 1
 
 
+def test_rereview_count_skips_the_reserved_run_cycle(tmp_path):
+    """The whole-run guard's triggers (cycle id ``run``) are not push cycles."""
+    rl = RunLog(102, tmp_path)
+    for reviewer in ("augment", "codex"):
+        rl.append(
+            {
+                "event_type": EventType.REREVIEW_REQUESTED.value,
+                "cycle_id": "run",
+                "reviewer": reviewer,
+            }
+        )
+    assert rl.rebuild_state()["rereview_request_count"] == 0
+    for reviewer in ("augment", "codex"):
+        rl.append(
+            {
+                "event_type": EventType.REREVIEW_REQUESTED.value,
+                "cycle_id": "fix-1",
+                "reviewer": reviewer,
+            }
+        )
+    rl.append({"event_type": EventType.REREVIEW_REQUESTED.value})
+    assert rl.rebuild_state()["rereview_request_count"] == 2
+
+
 def test_absent_reviewers_fold_is_a_set_and_seeded_empty(tmp_path):
     """reviewer_absent folds into a sorted set; a log without it rebuilds to []."""
     rl = RunLog(101, tmp_path)

Codegraph context
index_state: fresh  checked_at: 2026-12-12T01:42:30Z  worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-1047  projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-1047
call codegraph only when index_state: fresh, never to widen scope
Q2b dependents (not in the diff), codegraph rows are leads confirmed by Grep:
- resume_decision (changed, two new rows): callers outside the touched set are the skill prose and the scenario driver in tests (Tasks 5 to 9); `src/superclaude/pr_submit/__init__.py` re-export is in the diff.
- rebuild_state / rereview_request_count (changed): `src/superclaude/pr_submit/run_log.py` only; read by `loop_guard.py` users through the rebuilt state dict, unchanged shape.
- final_release_decision (edited in this task only to replace the f-string reasons with six literal reasons, the note F1.1 of Task 2).
- Not reached by Task 3 on purpose: helper script (Task 4), driver (Task 5), prose (Tasks 8 to 10), removal of release_decision (Task 11).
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
