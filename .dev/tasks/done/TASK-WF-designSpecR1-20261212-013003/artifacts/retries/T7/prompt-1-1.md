01cb7ed9f0e8d190b4c8bcc597c65673806ed902
Review one task for spec compliance.

Task brief: ## Task 7: Add the new driver scenarios for bound, crash, window, triggers, dispositions and exit statuses

Depends on: Task 6

Edit `tests/pr_submit/test_merge_guard_scenarios.py`. Source sections 5.1, 5.2, 5.4, 5.5, 5.6 and 6.5.

First read `src/superclaude/pr_submit/fsm.py` and `src/superclaude/pr_submit/ci.py` (read only, no edit) and record in `./artifacts/ci-fix-bound.md` whether a CI-fix loop is bounded in code (bounded, with the symbol and line that bounds it, or unverified). The bound scenario below tests the path either way.

Add scenarios, each driving the `Guarded` fake and asserting the fake script's recorded calls and the folded guard: the ready-call bound `ready_calls <= 1 + push_count` with reviewers that always produce a finding, on the auggie-fallback path (the single fallback push) and on a CI-fix path, ending with the PR a draft; a lost create response resolved by branch lookup with no second create (asserted on the fake `gh` call log: exactly one create and one branch lookup after the lost response), and a draft found with no guard record treated as human-owned and never readied; a crash between the two ownership appends reconciled to `held` and owned by the created-draft case; an unreadable timeline during the post-ready window retried with backoff inside the deadline and then ending `terminal_halted` with the ready, not clean, not re-drafted line; a window finding that re-enters wave 2 at `S2_CLASSIFY` and a clean window that sends `clean`; no configured reviewer responding, ending with the draft held and status `terminal_augment_no_response`; attach to a ready PR (engage first, before the plan gate), attach to a human-owned draft (never readied), and levels 0 to 2 and `--merge-guard off` with zero draft or ready calls and zero initial triggers; a person marking the PR ready or draft mid-run (stand down, no further mutation) and a merge or close (`HALT_PR_NOT_OPEN`); the exit-status table of source section 6.5, one case per row, including `findings_capped`, `pending`, `head_moved` and `auto_merge_armed` outcomes that re-draft and the matching terminal status; resume inside the window with the persisted watermark and deadline making zero ready calls, resume after a terminal event being read-only, and a resume of a finalized log at `--monitor 2` and with the guard off, each asserting zero draft and ready calls; and a failed final ready, then a crash, then a resume with changed evidence, ending in a HOLD with no ready call (a `RETRY_RELEASE` answer re-runs the final decision first).

Add one trigger scenario: probe cells `yes`, `unknown` and `no` for `draft_trigger` (the trigger is posted for `yes` and `unknown`, never for `no`, which holds with the stream named as the blocker), a recorded `rereview_requested{cycle_id:"run"}` is not re-posted on a second pass, and `rereview_request_count` stays 0. This scenario drives `pending_retriggers` and `rebuild_state` (real code); the rule for `yes`, `unknown` and `no` itself is verified by the Task 8 text pin of source section 6.3, and the scenario's local helper is not counted as a check of that rule. Add one disposition scenario for the Wave 8b replies: Low, Nit and unverified findings each get their reply text and are resolved, a second pass posts nothing new (idempotent through the replied and resolved ids), and a verified Medium-or-higher finding that was not fixed keeps its thread open and counts in `threads_blocking`.

Covers: REQ-1047002, REQ-1047003, REQ-1047004, REQ-1047005, REQ-1047006, REQ-1047007, REQ-1047008, REQ-1047009

Acceptance criteria:
- T7.AC1: `uv run pytest tests/pr_submit/test_merge_guard_scenarios.py -v` passes.
- T7.AC2: `./artifacts/ci-fix-bound.md` exists and says bounded (with the symbol) or unverified.
- T7.AC3: The bound scenario shows at most `1 + push_count` ready calls on each of the two paths (the auggie-fallback path and a CI-fix path), one test node id per path, and ends with the fake PR a draft.
- T7.AC4: No scenario ends `terminal_clean` while a ready call failed, was unconfirmed, or a started review is unanswered.
- T7.AC5: The scenario for levels 0 to 2 and `--merge-guard off` records zero calls to `set-draft-state.sh --to` and zero initial trigger comments (zero comment posts in the fake `gh` call log), and the finalized-log resume scenarios at `--monitor 2` and with the guard off record zero draft and ready calls.
- T7.AC6: The window scenario with an unreadable timeline never calls the re-draft and never reports clean.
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
Start sha: 01cb7ed9f0e8d190b4c8bcc597c65673806ed902
Diff against the start snapshot: diff --git a/.dev/tasks/to-do/TASK-WF-designSpecR1-20261212-013003/artifacts/ci-fix-bound.md b/.dev/tasks/to-do/TASK-WF-designSpecR1-20261212-013003/artifacts/ci-fix-bound.md
new file mode 100644
index 000000000..c896186a1
--- /dev/null
+++ b/.dev/tasks/to-do/TASK-WF-designSpecR1-20261212-013003/artifacts/ci-fix-bound.md
@@ -0,0 +1,13 @@
+# CI-fix loop bound (Task 7, read-only check of fsm.py and ci.py)
+
+Status: **unverified in code**; the documented bound is the round gate, applied by the skill prose.
+
+What was read (live source, read only, nothing edited):
+
+- `src/superclaude/pr_submit/ci.py:25-55` `classify_checks`, `:63-76` `expect_checks_after_push`, `:79-96` `should_arm_ci_wait` and `ci_wait_autofix`. These are pure predicates over a payload or a state. None of them holds a counter, a loop or a cap, and none calls the round gate.
+- `src/superclaude/pr_submit/fsm.py:176-183` `should_halt_rounds(round_counter, max_rounds)` delegates to `loop_guard.should_halt` (`loop_guard.py:23-31`, `round_counter >= max_rounds`). Its callers in the FSM are the `S2_CLASSIFY` `findings` and `conflicting` edges (`fsm.py:828-844`) and the fallback and run-skill loop (`fsm.py:1024`, `:1158`), not a CI-fix step.
+- `fsm.py:803-898` `transition` has no edge for a CI fix; the CI wait is a skill-owned phase (`refs/ci-poll.md:25`, "Wave 8 entry (SKILL-owned, not an FSM edge)").
+
+Where the bound is stated: `src/superclaude/skills/sc-pr-submit-protocol/refs/ci-poll.md:29` says a CI fix runs "Only while `round_counter < max_rounds`". That is prose. No code counts CI-fix cycles, so whether every CI-fix cycle consumes a round is not enforced by any code symbol I could find.
+
+What the guard relies on instead: the ready-call bound of the design is `ready_calls <= 1 + push_count` (a second final release needs a non-sync `push_completed` after the last confirmed ready: `merge_guard.final_release_decision`, reason `redraft_without_progress`). That holds for any number of CI-fix cycles, because each cycle that reaches a final decision must have pushed. The bound scenario in `tests/pr_submit/test_merge_guard_scenarios.py` therefore tests the CI-fix path whether or not the loop is bounded in code.
diff --git a/.dev/tasks/to-do/TASK-WF-designSpecR1-20261212-013003/artifacts/t7-grep.log b/.dev/tasks/to-do/TASK-WF-designSpecR1-20261212-013003/artifacts/t7-grep.log
new file mode 100644
index 000000000..b0686f019
--- /dev/null
+++ b/.dev/tasks/to-do/TASK-WF-designSpecR1-20261212-013003/artifacts/t7-grep.log
@@ -0,0 +1,4 @@
+333:        d = mg.release_decision(
+1556:    assert run.release("fix-1").action == A.HOLD
+1571:    run.release("fix-2", target=second_target)
+1580:    other.release("fix-1")
diff --git a/.dev/tasks/to-do/TASK-WF-designSpecR1-20261212-013003/artifacts/t7-lint.log b/.dev/tasks/to-do/TASK-WF-designSpecR1-20261212-013003/artifacts/t7-lint.log
new file mode 100644
index 000000000..f3cb02cda
--- /dev/null
+++ b/.dev/tasks/to-do/TASK-WF-designSpecR1-20261212-013003/artifacts/t7-lint.log
@@ -0,0 +1,2 @@
+All checks passed!
+72 files already formatted
diff --git a/.dev/tasks/to-do/TASK-WF-designSpecR1-20261212-013003/artifacts/t7-nodes.log b/.dev/tasks/to-do/TASK-WF-designSpecR1-20261212-013003/artifacts/t7-nodes.log
new file mode 100644
index 000000000..abd2b907d
--- /dev/null
+++ b/.dev/tasks/to-do/TASK-WF-designSpecR1-20261212-013003/artifacts/t7-nodes.log
@@ -0,0 +1,13 @@
+tests/pr_submit/test_merge_guard_scenarios.py::test_ready_call_bound_on_the_auggie_fallback_path PASSED [ 55%]
+tests/pr_submit/test_merge_guard_scenarios.py::test_ready_call_bound_on_a_ci_fix_path PASSED [ 56%]
+tests/pr_submit/test_merge_guard_scenarios.py::test_exit_status_table_clean_after_the_window PASSED [ 76%]
+tests/pr_submit/test_merge_guard_scenarios.py::test_exit_status_table_final_decision_holds PASSED [ 77%]
+tests/pr_submit/test_merge_guard_scenarios.py::test_exit_status_table_ready_call_failed_twice PASSED [ 78%]
+tests/pr_submit/test_merge_guard_scenarios.py::test_exit_status_table_redraft_without_progress PASSED [ 80%]
+tests/pr_submit/test_merge_guard_scenarios.py::test_exit_status_table_window_findings_capped PASSED [ 81%]
+tests/pr_submit/test_merge_guard_scenarios.py::test_exit_status_table_window_pending_at_the_deadline PASSED [ 82%]
+tests/pr_submit/test_merge_guard_scenarios.py::test_exit_status_table_window_head_moved PASSED [ 84%]
+tests/pr_submit/test_merge_guard_scenarios.py::test_exit_status_table_window_auto_merge_armed PASSED [ 85%]
+tests/pr_submit/test_merge_guard_scenarios.py::test_exit_status_table_timeline_unreadable_in_the_window PASSED [ 86%]
+tests/pr_submit/test_merge_guard_scenarios.py::test_exit_status_table_engage_unavailable PASSED [ 88%]
+tests/pr_submit/test_merge_guard_scenarios.py::test_exit_status_table_pr_closed PASSED [ 89%]
diff --git a/.dev/tasks/to-do/TASK-WF-designSpecR1-20261212-013003/artifacts/t7-tests.log b/.dev/tasks/to-do/TASK-WF-designSpecR1-20261212-013003/artifacts/t7-tests.log
new file mode 100644
index 000000000..be6196efd
--- /dev/null
+++ b/.dev/tasks/to-do/TASK-WF-designSpecR1-20261212-013003/artifacts/t7-tests.log
@@ -0,0 +1,5 @@
+........................................................................ [ 96%]
+........................................................................ [ 98%]
+..............................................                           [100%]
+
+================== 3749 passed, 1 skipped in 77.96s (0:01:17) ==================
diff --git a/tests/pr_submit/test_merge_guard_scenarios.py b/tests/pr_submit/test_merge_guard_scenarios.py
index 57487a52e..bc46d9818 100644
--- a/tests/pr_submit/test_merge_guard_scenarios.py
+++ b/tests/pr_submit/test_merge_guard_scenarios.py
@@ -14,6 +14,7 @@ twice). No test calls GitHub.
 
 from __future__ import annotations
 
+import json
 import shutil
 from datetime import datetime, timedelta, timezone
 
@@ -21,8 +22,10 @@ import pytest
 
 from superclaude.pr_submit import merge_guard as mg
 from superclaude.pr_submit.ci import classify_checks
-from superclaude.pr_submit.fsm import push_idempotency_key
+from superclaude.pr_submit.fsm import push_idempotency_key, transition
+from superclaude.pr_submit.models import MonitorState
 from superclaude.pr_submit.recovery import detect_crash_window, resolve_crash_window
+from superclaude.pr_submit.reviewers import pending_retriggers, retrigger_phrase
 from superclaude.pr_submit.run_log import RunLog
 from tests.pr_submit.test_set_draft_state import HEAD, REPO, FakeGh
 
@@ -69,6 +72,8 @@ class Guarded:
         self.state = state
         self.head = HEAD
         self.transitions = 0
+        self.auto_merge = False  # whether the fake PR has auto-merge armed
+        self.sleeps = []  # backoff delays the driver would have slept, in seconds
         self.sync(is_draft=is_draft)  # every run starts from its own fake PR
         self.mark = len(gh.calls())
 
@@ -78,6 +83,7 @@ class Guarded:
             state=self.state,
             is_draft=self.gh.is_draft() if is_draft is None else is_draft,
             head=self.head,
+            auto_merge=self.auto_merge,
             transitions=self.transitions,
         )
 
@@ -342,8 +348,8 @@ class Guarded:
             self.append("terminal_halted", reason="pr_not_open")
         return d
 
-    def rereview(self, cycle):
-        self.append("rereview_requested", cycle_id=cycle, reviewer="augment")
+    def rereview(self, cycle, reviewer="augment"):
+        self.append("rereview_requested", cycle_id=cycle, reviewer=reviewer)
 
     def status(self):
         halts = [
@@ -691,6 +697,160 @@ class Guarded:
             self.append("terminal_halted", reason="pr_not_open")
         return decision
 
+    # --- the window, the triggers, the dispositions and the exit -------------
+    def window_outcome(self, *, findings=0, pending=False, rounds_left=True):
+        """The post-ready outcome from a live read and the facts the window collected."""
+        read = self.read()
+        if not read.ok:
+            return mg.post_ready_outcome(
+                auto_merge_armed=None,
+                head_moved=None,
+                findings=findings,
+                rounds_left=rounds_left,
+                pending=pending,
+            )
+        return mg.post_ready_outcome(
+            auto_merge_armed=read.auto_merge_armed,
+            head_moved=read.head_sha != self.guard()["expected_head"],
+            findings=findings,
+            rounds_left=rounds_left,
+            pending=pending,
+        )
+
+    def terminal(self, event_type, reason=None):
+        fields = {} if reason is None else {"reason": reason}
+        self.append(event_type, **fields)
+
+    def finish_clean(self):
+        """Send ``clean`` only for a finalized run: no failed ready call, no unanswered review."""
+        guard = self.guard()
+        evidence = self.evidence()
+        clean = bool(
+            guard
+            and guard["phase"] == "released"
+            and guard["release_cause"] == "final"
+            and guard["failed_mutations"] == 0
+            and evidence.reviews_unanswered == 0
+            and evidence.rereview_pending is False
+        )
+        if clean:
+            self.terminal("terminal_clean")
+        return clean
+
+    def last_terminal(self):
+        """``(event_type, reason)`` of the last terminal event, or ``None``."""
+        events = [e for e in self.events() if e["event_type"].startswith("terminal_")]
+        return (events[-1]["event_type"], events[-1].get("reason")) if events else None
+
+    # The skill's mapping of a window outcome that re-drafts to the run's exit
+    # (design section 6.5); the decisions themselves are the core's.
+    WINDOW_EXITS = {
+        "findings_capped": ("terminal_max_rounds", None),
+        "pending": ("terminal_timeout", "post_ready_window_timeout"),
+        "head_moved": ("terminal_halted", "pr_head_mismatch"),
+        "auto_merge_armed": ("terminal_halted", "auto_merge_armed"),
+    }
+
+    def window_exit(self, outcome):
+        """Re-draft for an outcome that ends the run, then record the exit status."""
+        decision = self.post_ready(outcome)
+        if outcome == "clean":
+            self.finish_clean()
+        elif decision.action == A.ENGAGE and outcome in self.WINDOW_EXITS:
+            self.terminal(*self.WINDOW_EXITS[outcome])
+        return decision
+
+    BACKOFF = (5, 10, 20)
+
+    def window_unreadable(self, outcome="findings_fixable"):
+        """The timeline cannot be read in the window: retry with backoff, then halt."""
+        used = 0
+        decision = self.post_ready(outcome)
+        for delay in self.BACKOFF:
+            if decision.reason != "timeline_unreadable" or used + delay > self.timeout:
+                break
+            self.sleeps.append(delay)  # recorded, never slept
+            used += delay
+            decision = self.post_ready(outcome)
+        if decision.reason == "timeline_unreadable":
+            self.terminal("terminal_halted", "timeline_unreadable")
+            return "ready, not clean, not re-drafted: timeline_unreadable"
+        return None
+
+    def initial_triggers(self, cells=None):
+        """Wave 1 triggers: one comment per configured stream whose cell is not ``no``.
+
+        Returns ``(posted, blockers)``; a ``no`` stream posts nothing and is named.
+        """
+        cells = cells or {}
+        if not self.active:
+            return [], []
+        posted, blockers = [], []
+        todo = pending_retriggers(self.events(), mg.RUN_CYCLE, list(self.reviewers))
+        for reviewer in todo:
+            if cells.get(reviewer, "unknown") == "no":
+                blockers.append(reviewer)
+                continue
+            body = retrigger_phrase(None, reviewer)
+            self.gh.gh(
+                "api",
+                "--method",
+                "POST",
+                f"repos/{REPO}/issues/{PR}/comments",
+                "-f",
+                f"body={body}",
+            )
+            self.rereview(mg.RUN_CYCLE, reviewer)
+            posted.append(reviewer)
+        return posted, blockers
+
+    def comment_posts(self):
+        return [c for c in self.calls() if c.startswith("api --method POST")]
+
+    def dispositions(self, findings):
+        """Wave 8b: a reply for every finding root without one, then the resolves.
+
+        ``findings`` are dicts with ``comment_id``, ``thread_id``, ``severity``,
+        ``verified`` and ``fixed``. A verified Medium-or-higher finding that was not
+        fixed is answered but its thread stays open.
+        """
+        posted = []
+        for f in findings:
+            if not self.log.check_idempotent("replied_comment_ids", f["comment_id"]):
+                continue
+            high = f["severity"] in ("Critical", "High", "Medium")
+            if f["verified"] and f["fixed"]:
+                text = f"fixed in {TARGET}"
+            elif f["verified"] and not high:
+                text = "not changed: Low/Nit, report-only"
+            elif f["verified"]:
+                text = "not changed: verified Medium or higher, left open"
+            else:
+                text = "not established: read the cited lines, no defect shown"
+            self.gh.gh(
+                "api",
+                "--method",
+                "POST",
+                f"repos/{REPO}/pulls/{PR}/comments/{f['comment_id']}/replies",
+                "-f",
+                f"body={text}",
+            )
+            self.append("reply_posted", comment_id=f["comment_id"], body=text)
+            posted.append((f["comment_id"], text))
+            stays_open = f["verified"] and high and not f["fixed"]
+            if not stays_open and self.log.check_idempotent(
+                "resolved_thread_ids", f["thread_id"]
+            ):
+                self.append("thread_resolved", thread_id=f["thread_id"])
+        return posted
+
+    def resume_report(self):
+        """A resume after a terminal event is read-only: one read, no mutation."""
+        if self.last_terminal() is None:
+            return None
+        read = self.read()
+        return {"state": read.state, "is_draft": read.is_draft, "head": read.head_sha}
+
     def resume_run(self, *, branch=None):
         """``--resume`` for the whole-run guard: no edit count, target or cycle id."""
         inputs = self.resume_inputs()
@@ -1785,3 +1945,581 @@ def test_a_review_of_another_head_does_not_answer_a_stream(fake_gh, tmp_path):
     run.append("review_detected", reviewer="augment", head_sha=HEAD)
     evidence = run.evidence()
     assert (evidence.reviews_unanswered, evidence.rereview_pending) == (0, False)
+
+
+# --- the whole-run scenarios (bound, crash, window, triggers, dispositions, exits) ---
+
+
+def finding(run, n, severity="High", route="fix", verified=True):
+    """A bot finding root with its thread and comment ids (the ids derive from n)."""
+    kind = "finding_verified" if verified else "finding_unverified"
+    run.append(kind, thread_id=f"t{n}", comment_id=100 + n, severity=severity)
+    run.append("route_decision", thread_id=f"t{n}", comment_id=100 + n, route=route)
+
+
+def fix_finding(run, n):
+    """The fix push answered the finding: reply, then resolve its thread."""
+    run.append("reply_posted", comment_id=100 + n)
+    run.append("thread_resolved", thread_id=f"t{n}")
+
+
+def draft_calls(run):
+    return [c for c in run.calls() if c.startswith("pr ready") and "--undo" in c]
+
+
+def test_ready_call_bound_on_the_auggie_fallback_path(fake_gh, tmp_path):
+    run = created(tmp_path, fake_gh)
+    finding(run, 1)
+    d = run.final_release()
+    assert (d.action, d.reason) == (A.HOLD, "threads_blocking")
+    assert run.ready_calls() == []
+    # The auggie fallback is one fix push; its finding is answered, so one release goes.
+    run.edit("fix-1")
+    run.push("fix-1")
+    fix_finding(run, 1)
+    assert run.final_release().action == A.RELEASE
+    # The window's reviewer finds something again: the PR goes back to a draft.
+    finding(run, 2)
+    assert run.post_ready("findings_fixable").action == A.ENGAGE
+    # The fallback pushes only once, so nothing can release the PR a second time.
+    d = run.final_release()  # the progress rule is checked before the thread rule
+    assert (d.action, d.reason) == (A.HOLD, "redraft_without_progress")
+    fix_finding(run, 2)
+    d = run.final_release()
+    assert (d.action, d.reason) == (A.HOLD, "redraft_without_progress")
+    pushes = run.log.rebuild_state()["push_count"]
+    assert pushes == 1
+    assert len(run.ready_calls()) == 1 <= 1 + pushes
+    assert fake_gh.is_draft() is True
+    assert run.guard()["phase"] == "held" and run.status() == "held"
+
+
+def test_ready_call_bound_on_a_ci_fix_path(fake_gh, tmp_path):
+    run = created(tmp_path, fake_gh)
+    assert run.final_release().action == A.RELEASE  # the first release needs no push
+    finding(run, 0)
+    assert run.post_ready("findings_fixable").action == A.ENGAGE
+    for n in (
+        1,
+        2,
+        3,
+    ):  # every round is a CI fix push, then one release, then a finding
+        run.edit(f"ci-{n}")
+        run.push(f"ci-{n}")
+        fix_finding(run, n - 1)
+        assert run.final_release().action == A.RELEASE
+        finding(run, n)
+        assert run.post_ready("findings_fixable").action == A.ENGAGE
+        assert fake_gh.is_draft() is True
+    # Without a fourth CI push the PR cannot be released again.
+    fix_finding(run, 3)
+    d = run.final_release()
+    assert (d.action, d.reason) == (A.HOLD, "redraft_without_progress")
+    pushes = run.log.rebuild_state()["push_count"]
+    assert pushes == 3
+    assert len(run.ready_calls()) == 4 <= 1 + pushes
+    assert fake_gh.is_draft() is True
+    assert run.guard()["phase"] == "held" and run.status() == "held"
+
+
+def test_a_lost_create_response_is_resolved_by_branch_lookup(fake_gh, tmp_path):
+    run = Guarded(tmp_path, fake_gh, is_draft=False)
+    # The create call went out and made the draft PR, but its response was lost.
+    fake_gh.gh(
+        "pr",
+        "create",
+        "--repo",
+        REPO,
+        "--draft",
+        "--base",
+        "integration",
+        "--head",
+        BRANCH,
+        "--title",
+        "t",
+        "--body",
+        "b",
+    )
+    fake_gh.write("list.json", json.dumps([{"number": PR, "isDraft": True}]))
+    listing = fake_gh.gh(
+        "pr", "list", "--repo", REPO, "--head", BRANCH, "--state", "all", "--json",
+        "number,isDraft",
+    )  # fmt: skip
+    assert [pr["number"] for pr in json.loads(listing.stdout)] == [PR]
+    # The run continues on the PR it found, as its creator: no second create.
+    assert run.create_draft() is not None
+    creates = [c for c in run.calls() if c.startswith("pr create")]
+    lookups = [c for c in run.calls() if c.startswith("pr list") and BRANCH in c]
+    assert len(creates) == 1 and len(lookups) == 1
+    assert run.guard()["phase"] == "held" and run.guard()["run_owned"] is True
+
+
+def test_a_draft_found_with_no_guard_record_is_human_owned_and_never_readied(
+    fake_gh, tmp_path
+):
+    run = Guarded(tmp_path, fake_gh, is_draft=True)
+    fake_gh.write("list.json", json.dumps([{"number": PR, "isDraft": True}]))
+    found = json.loads(
+        fake_gh.gh(
+            "pr", "list", "--repo", REPO, "--head", BRANCH, "--state", "all"
+        ).stdout
+    )
+    assert found and found[0]["isDraft"] is True and run.events() == []
+    # No guard record in any log: attaching skips it and the run never marks it ready.
+    d = run.engage(mg.RUN_CYCLE)
+    assert (d.action, d.cause) == (A.SKIP_ALREADY_DRAFT, "already_draft")
+    run.edit("fix-1")
+    run.push("fix-1")
+    assert run.final_release().reason == "off"
+    assert run.checkpoint().reason == "not_held"
+    assert run.post_ready("findings_fixable").reason == "not_final"
+    assert run.ready_calls() == [] and draft_calls(run) == []
+    assert fake_gh.is_draft() is True and run.status() == "off"
+
+
+def test_a_crash_between_the_two_ownership_appends_reconciles_to_held_and_owned(
+    fake_gh, tmp_path
+):
+    run = Guarded(tmp_path, fake_gh, is_draft=True)
+    read = run.read()
+    run.request(  # the request is written, the crash comes before the settle
+        mg.RUN_CYCLE,
+        "draft",
+        read,
+        purpose=mg.PURPOSE_CREATED_DRAFT,
+        expected_head=read.head_sha,
+        original_is_draft=False,
+    )
+    assert run.guard()["unsettled"] == 1
+    d = run.resume_run()
+    assert (d.action, d.reason) == (A.RECONCILE, "created_draft_confirmed")
+    request = run.resume_inputs()["pending"][-1]
+    run.settle(
+        request["cycle_id"],
+        request["to"],
+        request["idempotency_key"],
+        "confirmed",
+        changed=False,
+        cause=d.cause,
+    )
+    guard = run.guard()
+    assert guard["phase"] == "held" and guard["unsettled"] == 0
+    assert guard["owned_draft"] is True and guard["run_owned"] is True
+    assert run.status() == "held"
+    assert run.resume_run().action == A.NOOP
+    assert run.final_release().action == A.RELEASE and len(run.ready_calls()) == 1
+
+
+def test_the_window_with_an_unreadable_timeline_retries_then_halts_never_clean(
+    fake_gh, tmp_path
+):
+    run = created(tmp_path, fake_gh)
+    assert run.final_release().action == A.RELEASE
+    fake_gh.flag("fail_timeline")
+    report = run.window_unreadable()
+    assert report == "ready, not clean, not re-drafted: timeline_unreadable"
+    assert run.sleeps == [5, 10, 20] and sum(run.sleeps) <= run.timeout
+    assert run.last_terminal() == ("terminal_halted", "timeline_unreadable")
+    assert "terminal_clean" not in run.types()
+    assert draft_calls(run) == []  # the re-draft is never called
+    fake_gh.flag("fail_timeline", False)
+    assert fake_gh.is_draft() is False and run.guard()["phase"] == "released"
+    assert "terminal_clean" not in run.types()  # the halted window never reports clean
+
+    # The backoff stays inside the persisted deadline: a short deadline stops it early.
+    short = created(tmp_path, fake_gh, name="short", timeout=12)
+    assert short.final_release().action == A.RELEASE
+    fake_gh.flag("fail_timeline")
+    assert short.window_unreadable().startswith("ready, not clean")
+    assert short.sleeps == [5] and sum(short.sleeps) <= short.timeout
+    assert short.last_terminal() == ("terminal_halted", "timeline_unreadable")
+    assert draft_calls(short) == []
+    fake_gh.flag("fail_timeline", False)
+
+
+def test_a_window_finding_reenters_s2_classify_and_a_clean_window_sends_clean(
+    fake_gh, tmp_path
+):
+    ctx = {"monitor_ordinal": 3, "round_counter": 1, "max_rounds": 4}
+    run = created(tmp_path, fake_gh)
+    assert run.final_release().action == A.RELEASE
+    finding(run, 1)
+    outcome = run.window_outcome(findings=1, rounds_left=ctx["round_counter"] < 4)
+    assert outcome == "findings_fixable"
+    assert run.post_ready(outcome).action == A.ENGAGE
+    # The state machine never left S2_CLASSIFY: the window's findings enter its edge.
+    assert transition(MonitorState.S2_CLASSIFY, "findings", ctx) == (
+        MonitorState.S2B_VERIFY
+    )
+    capped = dict(ctx, round_counter=4)
+    assert transition(MonitorState.S2_CLASSIFY, "findings", capped) == (
+        MonitorState.HALT_MAX_ROUNDS
+    )
+    # A clean window sends `clean` and the run ends with the PR ready.
+    clean = created(tmp_path, fake_gh, name="clean")
+    assert clean.final_release().action == A.RELEASE
+    assert clean.window_outcome() == "clean"
+    assert transition(MonitorState.S2_CLASSIFY, "clean", ctx) == (
+        MonitorState.TERMINAL_CLEAN
+    )
+    clean.window_exit("clean")
+    assert clean.last_terminal() == ("terminal_clean", None)
+    assert fake_gh.is_draft() is False and len(clean.ready_calls()) == 1
+
+
+def test_no_reviewer_responding_ends_augment_no_response_with_the_draft_held(
+    fake_gh, tmp_path
+):
+    run = created(tmp_path, fake_gh, reviewers=("augment", "codex"))
+    posted, blockers = run.initial_triggers({})
+    assert (posted, blockers) == (["augment", "codex"], [])
+    d = run.final_release()  # neither stream answered
+    assert (d.action, d.reason) == (A.HOLD, "review_pending")
+    run.terminal("terminal_augment_no_response")
+    assert run.last_terminal() == ("terminal_augment_no_response", None)
+    assert run.ready_calls() == [] and fake_gh.is_draft() is True
+    assert run.guard()["phase"] == "held" and run.status() == "held"
+    assert "terminal_clean" not in run.types()
+
+
+def test_attach_to_a_ready_pr_engages_before_anything_else(fake_gh, tmp_path):
+    run = Guarded(tmp_path, fake_gh, is_draft=False)
+    d = run.engage(mg.RUN_CYCLE)
+    assert d.action == A.ENGAGE
+    # The engage is the first thing the run logs: the plan gate comes after it.
+    assert run.types()[:2] == ["draft_guard_requested", "draft_guard_settled"]
+    request = run.of_type("draft_guard_requested")[0]
+    assert request["purpose"] == "attach" and request["original_is_draft"] is False
+    assert request["expected_head"] == HEAD
+    assert fake_gh.is_draft() is True and run.guard()["run_owned"] is True
+    assert run.ready_calls() == []
+
+
+@pytest.mark.parametrize(
+    ("mode", "ordinal"), [("draft", 0), ("draft", 1), ("draft", 2), ("off", 3)]
+)
+def test_levels_0_to_2_and_guard_off_make_no_draft_calls_and_no_triggers(
+    fake_gh, tmp_path, mode, ordinal
+):
+    run = Guarded(tmp_path, fake_gh, mode=mode, ordinal=ordinal, is_draft=False)
+    assert run.engage(mg.RUN_CYCLE).action == A.NOOP
+    assert run.initial_triggers() == ([], [])
+    assert run.checkpoint().action == A.NOOP
+    assert run.final_release().action == A.NOOP
+    assert run.post_ready("findings_fixable").action == A.NOOP
+    assert run.script_calls == []  # zero set-draft-state.sh calls, `--to` included
+    assert run.comment_posts() == []  # zero initial trigger comments
+    assert [c for c in run.calls() if c.startswith("pr ready")] == []
+    assert run.calls() == [] and run.events() == []
+    assert run.status() == "off"
+
+
+def test_a_person_toggling_mid_run_stands_the_guard_down(fake_gh, tmp_path):
+    run = created(tmp_path, fake_gh)
+    run.person_toggles(to_draft=False)  # a person marks it ready
+    d = run.checkpoint()
+    assert d.action == A.SKIP_USER_OVERRIDE
+    assert run.status() == "user_override"
+    before = len(run.calls())
+    assert run.checkpoint().reason == "not_held"
+    assert run.final_release().reason == "off"
+    assert run.post_ready("findings_fixable").reason == "not_final"
+    assert run.ready_calls() == [] and draft_calls(run) == []
+    assert not any(c.startswith("pr ready") for c in run.calls()[before:])
+    assert fake_gh.is_draft() is False  # the person's choice is left as it is
+
+    # A ready-then-draft round trip is recognised by the timeline count too.
+    trip = created(tmp_path, fake_gh, name="trip")
+    trip.person_toggles(to_draft=False)
+    trip.person_toggles(to_draft=True)
+    assert trip.checkpoint().action == A.SKIP_USER_OVERRIDE
+    assert trip.ready_calls() == [] and draft_calls(trip) == []
+    assert fake_gh.is_draft() is True
+
+
+@pytest.mark.parametrize("state", ["MERGED", "CLOSED"])
+def test_a_merge_or_close_halts_every_guard_step(fake_gh, tmp_path, state):
+    run = created(tmp_path, fake_gh)
+    run.state = state
+    run.sync()
+    assert run.checkpoint().action == A.HALT_PR_NOT_OPEN
+    assert run.final_release().action == A.HALT_PR_NOT_OPEN
+    assert [e["reason"] for e in run.of_type("terminal_halted")] == ["pr_not_open"] * 2
+    assert run.ready_calls() == [] and draft_calls(run) == []
+    assert run.resume_report()["state"] == state
+
+
+def terminal_of(run):
+    return run.last_terminal()
+
+
+def test_exit_status_table_clean_after_the_window(fake_gh, tmp_path):
+    run = created(tmp_path, fake_gh)
+    assert run.final_release().action == A.RELEASE
+    run.window_exit(run.window_outcome())
+    assert terminal_of(run) == ("terminal_clean", None)
+    assert fake_gh.is_draft() is False  # ready
+
+
+def test_exit_status_table_final_decision_holds(fake_gh, tmp_path):
+    run = created(tmp_path, fake_gh)
+    run.terminal("terminal_max_rounds")  # the status the run already had
+    finding(run, 1)
+    d = run.final_release()
+    assert (d.action, d.reason) == (A.HOLD, "threads_blocking")
+    assert terminal_of(run) == ("terminal_max_rounds", None)  # the blocker is named
+    assert fake_gh.is_draft() is True and run.ready_calls() == []
+
+
+def test_exit_status_table_ready_call_failed_twice(fake_gh, tmp_path):
+    run = created(tmp_path, fake_gh)
+    fake_gh.flag("fail_ready")
+    run.final_release()
+    assert terminal_of(run) == ("terminal_halted", "draft_guard_release_failed")
+    assert run.resume_report()["is_draft"] is True  # the live state is reported
+    assert "terminal_clean" not in run.types()
+    assert run.finish_clean() is False
+    fake_gh.flag("fail_ready", False)
+
+
+def test_exit_status_table_redraft_without_progress(fake_gh, tmp_path):
+    run = created(tmp_path, fake_gh)
+    assert run.final_release().action == A.RELEASE
+    finding(run, 1)
+    assert run.post_ready("findings_fixable").action == A.ENGAGE
+    fix_finding(run, 1)  # answered, but nothing was pushed
+    d = run.final_release()
+    assert (d.action, d.reason) == (A.HOLD, "redraft_without_progress")
+    run.terminal("terminal_halted", d.reason)
+    assert terminal_of(run) == ("terminal_halted", "redraft_without_progress")
+    assert fake_gh.is_draft() is True
+
+
+def test_exit_status_table_window_findings_capped(fake_gh, tmp_path):
+    run = created(tmp_path, fake_gh)
+    assert run.final_release().action == A.RELEASE
+    outcome = run.window_outcome(findings=2, rounds_left=False)
+    assert outcome == "findings_capped"
+    run.window_exit(outcome)
+    assert terminal_of(run) == ("terminal_max_rounds", None)
+    assert fake_gh.is_draft() is True and run.guard()["phase"] == "held"
+
+
+def test_exit_status_table_window_pending_at_the_deadline(fake_gh, tmp_path):
+    run = created(tmp_path, fake_gh)
+    assert run.final_release().action == A.RELEASE
+    outcome = run.window_outcome(pending=True)
+    assert outcome == "pending"
+    run.window_exit(outcome)
+    assert terminal_of(run) == ("terminal_timeout", "post_ready_window_timeout")
+    assert fake_gh.is_draft() is True
+
+
+def test_exit_status_table_window_head_moved(fake_gh, tmp_path):
+    run = created(tmp_path, fake_gh)
+    assert run.final_release().action == A.RELEASE
+    run.head = "c" * 40  # someone pushed after the ready call
+    run.sync()
+    outcome = run.window_outcome()
+    assert outcome == "head_moved"
+    run.window_exit(outcome)
+    assert terminal_of(run) == ("terminal_halted", "pr_head_mismatch")
+    assert fake_gh.is_draft() is True
+
+
+def test_exit_status_table_window_auto_merge_armed(fake_gh, tmp_path):
+    run = created(tmp_path, fake_gh)
+    assert run.final_release().action == A.RELEASE
+    run.auto_merge = True  # armed after the PR became ready
+    run.sync()
+    outcome = run.window_outcome()
+    assert outcome == "auto_merge_armed"
+    run.window_exit(outcome)
+    assert terminal_of(run) == ("terminal_halted", "auto_merge_armed")
+    assert fake_gh.is_draft() is True
+
+
+def test_exit_status_table_timeline_unreadable_in_the_window(fake_gh, tmp_path):
+    run = created(tmp_path, fake_gh)
+    assert run.final_release().action == A.RELEASE
+    fake_gh.flag("fail_timeline")
+    assert "not re-drafted" in run.window_unreadable()
+    assert terminal_of(run) == ("terminal_halted", "timeline_unreadable")
+    fake_gh.flag("fail_timeline", False)
+    assert fake_gh.is_draft() is False  # ready, reported, not re-drafted
+
+
+def test_exit_status_table_engage_unavailable(fake_gh, tmp_path):
+    fake_gh.flag("fail_ready")
+    run = Guarded(tmp_path, fake_gh, is_draft=False)
+    run.engage(mg.RUN_CYCLE)
+    assert terminal_of(run) == ("terminal_halted", "draft_guard_unavailable")
+    assert fake_gh.is_draft() is False  # as found
+    assert run.status() == "unavailable"
+    fake_gh.flag("fail_ready", False)
+
+
+def test_exit_status_table_pr_closed(fake_gh, tmp_path):
+    run = Guarded(tmp_path, fake_gh, state="CLOSED")
+    assert run.engage(mg.RUN_CYCLE).action == A.HALT_PR_NOT_OPEN
+    assert terminal_of(run) == ("terminal_halted", "pr_not_open")
+    assert run.resume_report()["state"] == "CLOSED"
+
+
+def test_no_run_ends_clean_with_a_failed_ready_or_an_unanswered_review(
+    fake_gh, tmp_path
+):
+    failed = created(tmp_path, fake_gh, name="failed")
+    fake_gh.flag("fail_ready")
+    failed.final_release()
+    fake_gh.flag("fail_ready", False)
+    assert failed.finish_clean() is False
+
+    waiting = created(tmp_path, fake_gh, name="waiting")
+    waiting.initial_triggers({})
+    assert waiting.final_release().reason == "review_pending"
+    assert waiting.finish_clean() is False
+
+    unconfirmed = created(tmp_path, fake_gh, name="unconfirmed")
+    unconfirmed.push_start("fix-1")  # initiated, never confirmed
+    assert unconfirmed.final_release().reason == "push_unconfirmed"
+    assert unconfirmed.finish_clean() is False
+
+    for run in (failed, waiting, unconfirmed):
+        assert "terminal_clean" not in run.types()
+
+
+def test_resume_inside_the_window_keeps_the_persisted_deadline_and_never_readies(
+    fake_gh, tmp_path
+):
+    run = created(tmp_path, fake_gh)
+    assert run.final_release().action == A.RELEASE
+    request = ready_requests(run)[0]
+    watermark = datetime.strptime(request["watermark"], "%Y-%m-%dT%H:%M:%SZ")
+    deadline = datetime.strptime(request["deadline"], "%Y-%m-%dT%H:%M:%SZ")
+    assert (deadline - watermark).total_seconds() == run.timeout
+    d = run.resume_run()
+    assert (d.action, d.reason) == (A.POST_READY_WINDOW, "finalized_resume")
+    # The window re-reads with the persisted pair and recomputes the outcome.
+    assert run.of_type("draft_guard_requested")[-1]["deadline"] == request["deadline"]
+    assert run.window_outcome() == "clean"
+    assert len(run.ready_calls()) == 1  # still only the original call
+
+
+def test_resume_after_a_terminal_event_is_read_only(fake_gh, tmp_path):
+    run = created(tmp_path, fake_gh)
+    assert run.final_release().action == A.RELEASE
+    run.window_exit(run.window_outcome())
+    assert run.last_terminal() == ("terminal_clean", None)
+    before = mutations(run)
+    report = run.resume_report()
+    assert report == {"state": "OPEN", "is_draft": False, "head": HEAD}
+    assert mutations(run) == before
+
+
+@pytest.mark.parametrize(("mode", "ordinal"), [("draft", 2), ("off", 3)])
+def test_a_finalized_log_resumed_at_monitor_2_or_with_the_guard_off_makes_no_call(
+    fake_gh, tmp_path, mode, ordinal
+):
+    run = created(tmp_path, fake_gh)
+    assert run.final_release().action == A.RELEASE
+    run.mode, run.ordinal = mode, ordinal
+    before = mutations(run)
+    d = run.resume_run()
+    assert d.action in (A.NOOP, A.REPORT_HELD)
+    assert d.action is not A.POST_READY_WINDOW
+    assert mutations(run) == before and len(run.ready_calls()) == 1
+    assert draft_calls(run) == []
+
+
+def test_a_failed_final_ready_then_a_crash_then_changed_evidence_holds(
+    fake_gh, tmp_path
+):
+    run = created(tmp_path, fake_gh)
+    key = run.request(
+        mg.RUN_CYCLE, "ready", purpose=mg.PURPOSE_FINAL, expected_head=None
+    )
+    fake_gh.flag("fail_ready")
+    assert run.script("--to", "ready", "--expect-head", HEAD).json["ok"] is False
+    run.settle(mg.RUN_CYCLE, "ready", key, "failed", changed=False)
+    fake_gh.flag("fail_ready", False)
+    # Crash here. The resume answers RETRY_RELEASE, which re-runs the final decision first.
+    d = run.resume_run()
+    assert (d.action, d.reason) == (A.RETRY_RELEASE, "release_pending")
+    calls_before = len(run.ready_calls())
+    run.initial_triggers({})  # a review is requested meanwhile and stays unanswered
+    run.rereview("fix-1")
+    again = run.final_release()
+    assert (again.action, again.reason) == (A.HOLD, "review_pending")
+    assert len(run.ready_calls()) == calls_before  # no further ready call
+    assert fake_gh.is_draft() is True and run.status() == "held"
+
+
+def test_initial_triggers_follow_the_probe_cells(fake_gh, tmp_path):
+    both = ("augment", "codex")
+    cases = [
+        ({"augment": "yes", "codex": "yes"}, ["augment", "codex"], []),
+        ({"augment": "unknown", "codex": "unknown"}, ["augment", "codex"], []),
+        ({"augment": "no", "codex": "yes"}, ["codex"], ["augment"]),
+        ({"augment": "no", "codex": "no"}, [], ["augment", "codex"]),
+    ]
+    for index, (cells, want_posted, want_blockers) in enumerate(cases):
+        run = created(tmp_path, fake_gh, name=f"cells{index}", reviewers=both)
+        posted, blockers = run.initial_triggers(cells)
+        assert (posted, blockers) == (want_posted, want_blockers), cells
+        assert len(run.comment_posts()) == len(want_posted)
+        for reviewer in want_posted:
+            assert any(
+                retrigger_phrase(None, reviewer) in c for c in run.comment_posts()
+            )
+        # A recorded trigger of cycle `run` is not posted again on a second pass.
+        again, _ = run.initial_triggers(cells)
+        assert again == [] and len(run.comment_posts()) == len(want_posted)
+        assert run.log.rebuild_state()["rereview_request_count"] == 0
+        # A stream with no draft trigger holds the run, and the stream is named.
+        if want_blockers:
+            d = run.final_release(reviews_unanswered=len(want_blockers))
+            assert (d.action, d.reason) == (A.HOLD, "review_pending")
+            assert run.ready_calls() == [] and fake_gh.is_draft() is True
+
+
+def test_disposition_replies_are_idempotent_and_leave_a_blocking_thread_open(
+    fake_gh, tmp_path
+):
+    run = created(tmp_path, fake_gh)
+    findings = [
+        {"comment_id": 101, "thread_id": "t1", "severity": "Low", "verified": True, "fixed": False},
+        {"comment_id": 102, "thread_id": "t2", "severity": "Nit", "verified": True, "fixed": False},
+        {"comment_id": 103, "thread_id": "t3", "severity": "Medium", "verified": False, "fixed": False},
+        {"comment_id": 104, "thread_id": "t4", "severity": "High", "verified": True, "fixed": True},
+        {"comment_id": 105, "thread_id": "t5", "severity": "Medium", "verified": True, "fixed": False},
+    ]  # fmt: skip
+    finding(run, 1, severity="Low", route="report")
+    finding(run, 2, severity="Nit", route="report")
+    finding(run, 3, severity="Medium", verified=False, route="report")
+    finding(run, 4)
+    finding(run, 5, severity="Medium")
+    assert run.evidence().threads_unanswered == 5
+    posted = run.dispositions(findings)
+    texts = dict(posted)
+    assert texts[101] == texts[102] == "not changed: Low/Nit, report-only"
+    assert texts[103].startswith("not established:")
+    assert texts[104].startswith("fixed in")
+    assert texts[105].startswith("not changed: verified Medium or higher")
+    state = run.log.rebuild_state()
+    assert set(state["resolved_thread_ids"]) == {"t1", "t2", "t3", "t4"}
+    evidence = run.evidence()
+    assert evidence.threads_unanswered == 0 and evidence.threads_blocking == 1
+    # A second pass posts nothing new: the replied and resolved ids make it idempotent.
+    posts = len(run.comment_posts())
+    assert run.dispositions(findings) == []
+    assert len(run.comment_posts()) == posts
+    assert set(run.log.rebuild_state()["resolved_thread_ids"]) == {
+        "t1",
+        "t2",
+        "t3",
+        "t4",
+    }
+    # The blocking thread holds the final release.
+    d = run.final_release()
+    assert (d.action, d.reason) == (A.HOLD, "threads_blocking")

Codegraph context
index_state: fresh  checked_at: 2026-12-12T01:42:30Z  worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-1047  projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-1047
call codegraph only when index_state: fresh, never to widen scope
Q2b dependents (not in the diff), codegraph rows are leads confirmed by Grep:
- Guarded (new methods window_outcome, terminal, finish_clean, last_terminal, window_exit, window_unreadable, initial_triggers, comment_posts, dispositions, resume_report; new attributes auto_merge and sleeps; rereview gained an optional reviewer argument): used only inside tests/pr_submit/test_merge_guard_scenarios.py.
- Guarded.sync now passes auto_merge to FakeGh.configure (an existing argument in tests/pr_submit/test_set_draft_state.py, unchanged).
- ./artifacts/ci-fix-bound.md is read by no code; Task 8 prose may cite it.
- Not reached by Task 7 on purpose: prose and pin tests (Tasks 8 to 10), removal of release_decision and the old Guarded.release (Task 11).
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
