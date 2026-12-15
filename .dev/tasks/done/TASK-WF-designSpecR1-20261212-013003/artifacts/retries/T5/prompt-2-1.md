140f5b09d35c756b3b50f7bbd6d589b7611d08b9
Review one task for spec compliance.

Task brief: ## Task 5: Extend the Guarded driver with the whole-run operations

Depends on: Task 3, Task 4

Edit `tests/pr_submit/test_merge_guard_scenarios.py` (the `Guarded` class and the module helpers). Source sections 5.1, 5.3, 5.4, 5.5 and 6.4.

Add to `Guarded` (keeping every existing method so the current tests still run): `create_draft()` (one `--read`, then the `created_draft` request and the confirmed settle with `changed:false`, `expected_head` taken from the read), `checkpoint()` (reads and calls `checkpoint_decision`), `evidence(**overrides)` (builds a `FinalEvidence` from the fake run log with one helper that follows the table of source section 6.4; each field can be overridden to `None` or a failing value), `final_release(**overrides)` (reads, builds the evidence, calls `final_release_decision`, and on `RELEASE` writes every ready request, the D-RETRY retry included, with `purpose:"final"`, a watermark and an absolute deadline, calls the fake script with `--to ready --expect-head`, and settles), `post_ready(outcome)` (calls `post_ready_decision` and on `ENGAGE` writes the draft request with `purpose:"post_ready"` and settles), and a new method `resume_run(*, branch=None)` that calls `resume_decision` and passes no `applied_edits`, `target_sha` or `cycle_id`. The old `decide_resume` stays unchanged until Task 11. Forward `--expect-head` through `Guarded.script` and the fixture's fake `gh`; the request helper's new fields (`purpose`, `expected_head`, `watermark`, `deadline` and an `original_is_draft` override, which `create_draft()` sets to `false`) are optional arguments with no default. The fake `gh` queue and changing-head behaviour lives in `FakeGh` in `tests/pr_submit/test_set_draft_state.py` (Task 4); this task only imports and uses it.

Add two `evidence()` corner tests, a CI payload whose head differs from the wait SHA and one with no required list: each leaves `ci_green_sha` `None` and makes zero ready calls, and only a payload with a parsed empty required list and a parsed empty check list permits `ci_vacuous`. Add a short smoke test for each new method (create then fold shows `held` and owned; checkpoint on a held draft is `NOOP held_ok`; a final release with every fact clean marks ready once; `post_ready("findings_fixable")` re-drafts and the fold shows `held` again; `resume_run` on a created-and-settled run reports no mutation; a created-draft request with no settle resolves to `RECONCILE` `created_draft_confirmed`).

Covers: REQ-1047001

Acceptance criteria:
- T5.AC1: `uv run pytest tests/pr_submit/test_merge_guard_scenarios.py -v` passes, with every pre-existing scenario still passing.
- T5.AC2: The new smoke tests show: a created PR folds to phase `held` with `run_owned`; a final release with clean evidence makes exactly one ready call; a re-draft after the window restores phase `held`.
- T5.AC3: `Guarded.final_release` with any one required evidence field overridden to `None` makes no ready call and returns a HOLD whose reason is `<field>_unknown`; with a disclosure field overridden to `None` it makes exactly one ready call.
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
Start sha: 140f5b09d35c756b3b50f7bbd6d589b7611d08b9
Diff against the start snapshot: diff --git a/.dev/tasks/to-do/TASK-WF-designSpecR1-20261212-013003/artifacts/t5-lint.log b/.dev/tasks/to-do/TASK-WF-designSpecR1-20261212-013003/artifacts/t5-lint.log
new file mode 100644
index 000000000..f3cb02cda
--- /dev/null
+++ b/.dev/tasks/to-do/TASK-WF-designSpecR1-20261212-013003/artifacts/t5-lint.log
@@ -0,0 +1,2 @@
+All checks passed!
+72 files already formatted
diff --git a/.dev/tasks/to-do/TASK-WF-designSpecR1-20261212-013003/artifacts/t5-tests.log b/.dev/tasks/to-do/TASK-WF-designSpecR1-20261212-013003/artifacts/t5-tests.log
new file mode 100644
index 000000000..fc4e84418
--- /dev/null
+++ b/.dev/tasks/to-do/TASK-WF-designSpecR1-20261212-013003/artifacts/t5-tests.log
@@ -0,0 +1,5 @@
+........................................................................ [ 96%]
+........................................................................ [ 98%]
+..............................................                           [100%]
+
+================== 3714 passed, 1 skipped in 65.47s (0:01:05) ==================
diff --git a/tests/pr_submit/test_merge_guard_scenarios.py b/tests/pr_submit/test_merge_guard_scenarios.py
index b9e3efb4c..1dd750880 100644
--- a/tests/pr_submit/test_merge_guard_scenarios.py
+++ b/tests/pr_submit/test_merge_guard_scenarios.py
@@ -16,10 +16,12 @@ from __future__ import annotations
 
 import re
 import shutil
+from datetime import datetime, timedelta, timezone
 
 import pytest
 
 from superclaude.pr_submit import merge_guard as mg
+from superclaude.pr_submit.ci import classify_checks
 from superclaude.pr_submit.fsm import push_idempotency_key
 from superclaude.pr_submit.recovery import detect_crash_window, resolve_crash_window
 from superclaude.pr_submit.run_log import RunLog
@@ -53,10 +55,16 @@ class Guarded:
         name="run",
         is_draft=False,
         state="OPEN",
+        reviewers=("augment",),
+        timeout=1800,
     ):
         self.gh = gh
         self.mode = mode
         self.ordinal = ordinal
+        self.reviewers = tuple(reviewers)  # the CONFIGURED review streams
+        self.timeout = timeout  # seconds: the absolute post-ready deadline
+        self.last_ready = None  # the JSON answer of the last ready call
+        self.script_calls = []  # the arguments of every set-draft-state.sh call
         self.log = RunLog(PR, tmp_path / name)
         self.run_id = "run-1"
         self.state = state
@@ -91,6 +99,8 @@ class Guarded:
 
     # --- reading -------------------------------------------------------------
     def script(self, *args):
+        """Run ``set-draft-state.sh`` (``--expect-head`` and the rest pass straight through)."""
+        self.script_calls.append(args)
         return self.gh.run("--pr", str(PR), "--repo", REPO, *args)
 
     @property
@@ -142,20 +152,40 @@ class Guarded:
         ]
         return f"guard:{self.run_id}:{cycle}:{to}:a{len(earlier) + 1}"
 
-    def request(self, cycle, to, first_read=None):
+    def request(
+        self,
+        cycle,
+        to,
+        first_read=None,
+        *,
+        purpose=None,
+        expected_head=None,
+        watermark=None,
+        deadline=None,
+        original_is_draft=None,
+    ):
+        """Append a request. Every keyword is optional and absent when not passed."""
         key = self.key(cycle, to)
-        first = {}
+        fields = {}
         if first_read is not None:
-            first = {
+            fields = {
                 "timeline_baseline": first_read.transitions,
                 "original_is_draft": first_read.is_draft,
             }
+        optional = {
+            "purpose": purpose,
+            "expected_head": expected_head,
+            "watermark": watermark,
+            "deadline": deadline,
+            "original_is_draft": original_is_draft,
+        }
+        fields.update({k: v for k, v in optional.items() if v is not None})
         self.append(
             "draft_guard_requested",
             cycle_id=cycle,
             to=to,
             idempotency_key=key,
-            **first,
+            **fields,
         )
         return key
 
@@ -170,11 +200,21 @@ class Guarded:
         )
 
     def mutate(
-        self, cycle, to, *, attempts, first_read=None, between=None, settle=True
+        self,
+        cycle,
+        to,
+        *,
+        attempts,
+        first_read=None,
+        between=None,
+        settle=True,
+        purpose=None,
     ):
         """request -> script -> settle, retried up to ``attempts`` times."""
         for attempt in range(1, attempts + 1):
-            key = self.request(cycle, to, first_read if attempt == 1 else None)
+            key = self.request(
+                cycle, to, first_read if attempt == 1 else None, purpose=purpose
+            )
             run = self.script("--to", to)
             ok = run.returncode == 0 and run.json["ok"]
             if ok:
@@ -351,6 +391,311 @@ class Guarded:
         )
         return branch, dangling
 
+    # --- the whole-run guard: create, checkpoint, final release, post-ready ---
+    def create_draft(self):
+        """Wave 0 after ``pr create --draft``: one read, then the owned-draft record."""
+        read = self.read()
+        readable = (
+            read.ok
+            and read.state == "OPEN"
+            and read.is_draft is True
+            and read.complete
+            and isinstance(read.transitions, int)
+        )
+        if not readable:
+            self.append("terminal_halted", reason="draft_guard_unavailable")
+            return None
+        key = self.request(
+            mg.RUN_CYCLE,
+            "draft",
+            read,
+            purpose=mg.PURPOSE_CREATED_DRAFT,
+            expected_head=read.head_sha,
+            original_is_draft=False,  # the PR did not exist before this run
+        )
+        self.settle(
+            mg.RUN_CYCLE,
+            "draft",
+            key,
+            "confirmed",
+            changed=False,
+            cause=mg.PURPOSE_CREATED_DRAFT,
+        )
+        return read
+
+    def checkpoint(self):
+        """A hold-never-release checkpoint: read, decide, act on the answer."""
+        d = mg.checkpoint_decision(
+            mode=self.mode,
+            ordinal=self.ordinal,
+            guard=self.guard(),
+            read=self.live_read(),
+        )
+        if d.action == A.SKIP_USER_OVERRIDE:
+            self.settle(mg.RUN_CYCLE, "draft", None, "skipped", cause=d.cause)
+        elif d.action == A.HALT_PR_NOT_OPEN:
+            self.append("terminal_halted", reason="pr_not_open")
+        return d
+
+    # The facts of FinalEvidence, built from the run log and one live read with the
+    # rules of the design's section 6.4. A fact the driver cannot compute stays None.
+    def _stream_events(self, events, reviewer, live_head):
+        """Event positions of one stream; a review answers only for the live head."""
+
+        def at(event_type, **match):
+            return [
+                i
+                for i, e in enumerate(events)
+                if e["event_type"] == event_type
+                and all(e.get(k) == v for k, v in match.items())
+            ]
+
+        return {
+            "starts": at("rereview_requested", reviewer=reviewer),
+            "pushed": [
+                i
+                for i in at("rereview_requested", reviewer=reviewer)
+                if events[i].get("cycle_id") != mg.RUN_CYCLE
+            ],
+            "done": [
+                i
+                for i in at("review_detected", reviewer=reviewer)
+                if events[i].get("head_sha") == live_head
+            ],
+            "absent": at("reviewer_absent", reviewer=reviewer),
+        }
+
+    def _reviews_unanswered(self, events, live_head):
+        count = 0
+        for reviewer in self.reviewers:
+            s = self._stream_events(events, reviewer, live_head)
+            if not s["starts"]:
+                continue
+            last = s["starts"][-1]
+            if s["done"] and s["done"][-1] > last:
+                continue
+            if s["absent"] and s["absent"][-1] > last:
+                continue  # absent until activity newer than the absent record
+            count += 1
+        return count
+
+    def _rereview_pending(self, events, live_head):
+        for reviewer in self.reviewers:
+            s = self._stream_events(events, reviewer, live_head)
+            if not s["pushed"]:
+                continue
+            absent = s["absent"] and (not s["done"] or s["done"][-1] < s["absent"][-1])
+            if absent:
+                continue
+            if not s["done"] or s["done"][-1] < s["pushed"][-1]:
+                return True
+        return False
+
+    @staticmethod
+    def _threads(events):
+        verified = [e for e in events if e["event_type"] == "finding_verified"]
+        fixed = {
+            e.get("thread_id")
+            for e in events
+            if e["event_type"] == "route_decision" and e.get("route") == "fix"
+        }
+        resolved = {
+            e.get("thread_id") for e in events if e["event_type"] == "thread_resolved"
+        }
+        blocking = sum(
+            1
+            for e in verified
+            if e.get("thread_id") in fixed and e.get("thread_id") not in resolved
+        )
+        roots = {
+            e.get("comment_id")
+            for e in events
+            if e["event_type"] in ("finding_verified", "finding_unverified")
+            or (e["event_type"] == "route_decision" and e.get("route") == "report")
+        }
+        replied = {
+            e.get("comment_id") for e in events if e["event_type"] == "reply_posted"
+        }
+        return blocking, len(roots - replied - {None})
+
+    @staticmethod
+    def _pushes_unconfirmed(events):
+        settled = {
+            e.get("idempotency_key")
+            for e in events
+            if e["event_type"] in ("push_completed", "push_aborted_or_not_landed")
+        }
+        return sum(
+            1
+            for e in events
+            if e["event_type"] == "push_initiated"
+            and e.get("idempotency_key") not in settled
+        )
+
+    @staticmethod
+    def ci_proof(payload, wait_sha, live_head):
+        """``(ci_green_sha, ci_vacuous)`` from a CI wait payload (section 6.4).
+
+        The poll script's ``checks`` list is the required list (all checks when no
+        check is required) and its state is ``clean`` with an empty list only when both
+        reads parsed as empty arrays. A proof needs a dict payload, a non-empty
+        ``head_sha`` equal to the wait SHA and the live head, and a list under
+        ``checks``; anything else proves nothing.
+        """
+        if not isinstance(payload, dict):
+            return None, False
+        head = payload.get("head_sha")
+        if not head or head != wait_sha or head != live_head:
+            return None, False
+        checks = payload.get("checks")
+        if not isinstance(checks, list):
+            return None, False
+        if checks:
+            clean = classify_checks(payload, wait_sha=wait_sha, expect_checks=True)
+            return (head, False) if clean == "clean" else (None, False)
+        return None, payload.get("state") == "clean"
+
+    def evidence(
+        self,
+        *,
+        read=None,
+        ci_payload=None,
+        wait_sha=None,
+        **overrides,
+    ):
+        """``FinalEvidence`` from the run log; any field can be overridden by keyword.
+
+        ``security_review`` is ``absent`` when Codex is not a configured stream and
+        ``unobservable`` otherwise (the signal is undefined until the probe row D7).
+        """
+        read = read if read is not None else self.read()
+        events = self.events()
+        live_head = read.head_sha
+        wait = wait_sha if wait_sha is not None else live_head
+        if ci_payload is None:
+            ci_payload = {
+                "pr": PR,
+                "head_sha": live_head,
+                "source": "ci",
+                "state": "clean",
+                "checks": [{"name": "unit", "state": "SUCCESS", "bucket": "pass"}],
+            }
+        green, vacuous = self.ci_proof(ci_payload, wait, live_head)
+        blocking, unanswered = self._threads(events)
+        detected = [
+            e
+            for e in events
+            if e["event_type"] == "review_detected" and e.get("head_sha")
+        ]
+        facts = {
+            "reviews_unanswered": self._reviews_unanswered(events, live_head),
+            "rereview_pending": self._rereview_pending(events, live_head),
+            "threads_blocking": blocking,
+            "threads_unanswered": unanswered,
+            "pushes_unconfirmed": self._pushes_unconfirmed(events),
+            "security_review": (
+                "unobservable" if "codex" in self.reviewers else "absent"
+            ),
+            "ci_green_sha": green,
+            "ci_vacuous": vacuous,
+            "final_head_reviewed": (
+                all(e["head_sha"] == live_head for e in detected) if detected else None
+            ),
+            "unverified_medium_plus_count": sum(
+                1
+                for e in events
+                if e["event_type"] == "finding_unverified"
+                and e.get("severity") in ("Critical", "High", "Medium")
+            ),
+        }
+        facts.update(overrides)
+        return mg.FinalEvidence(**facts)
+
+    def _ready_call(self, *, between=None, **evidence_overrides):
+        """One ready request and call (a retry re-decides on fresh evidence first)."""
+        watermark = datetime.now(timezone.utc)
+        deadline = watermark + timedelta(seconds=self.timeout)
+        for attempt in (1, 2):
+            guard = self.guard()
+            key = self.request(
+                mg.RUN_CYCLE,
+                "ready",
+                purpose=mg.PURPOSE_FINAL,
+                watermark=watermark.strftime("%Y-%m-%dT%H:%M:%SZ"),
+                deadline=deadline.strftime("%Y-%m-%dT%H:%M:%SZ"),
+            )
+            run = self.script("--to", "ready", "--expect-head", guard["expected_head"])
+            if run.returncode == 0 and run.json["ok"]:
+                changed = run.json["changed"]
+                if changed:
+                    self.transitions += 1
+                    self.sync()
+                self.settle(mg.RUN_CYCLE, "ready", key, "confirmed", changed=changed)
+                self.last_ready = run.json
+                return True
+            self.settle(mg.RUN_CYCLE, "ready", key, "failed", changed=False)
+            self.last_ready = run.json
+            if attempt == 1:
+                if between is not None:
+                    between()
+                again = mg.final_release_decision(
+                    mode=self.mode,
+                    ordinal=self.ordinal,
+                    guard=self.guard(),
+                    read=self.live_read(),
+                    evidence=self.evidence(**evidence_overrides),
+                )
+                if again.action != A.RELEASE:
+                    return False
+        self.append("terminal_halted", reason="draft_guard_release_failed")
+        return False
+
+    def final_release(self, *, between=None, **overrides):
+        """The end-of-run decision and, on ``RELEASE``, the one ready call."""
+        read = self.live_read()
+        decision = mg.final_release_decision(
+            mode=self.mode,
+            ordinal=self.ordinal,
+            guard=self.guard(),
+            read=read,
+            evidence=self.evidence(read=read, **overrides),
+        )
+        if decision.action == A.RELEASE:
+            self._ready_call(between=between, **overrides)
+        elif decision.action == A.SKIP_USER_OVERRIDE:
+            self.settle(mg.RUN_CYCLE, "ready", None, "skipped", cause=decision.cause)
+        elif decision.action == A.HALT_PR_NOT_OPEN:
+            self.append("terminal_halted", reason="pr_not_open")
+        return decision
+
+    def post_ready(self, outcome):
+        """A post-ready outcome: ``ENGAGE`` re-drafts the owned PR (retried once)."""
+        decision = mg.post_ready_decision(
+            guard=self.guard(), read=self.live_read(), outcome=outcome
+        )
+        if decision.action == A.ENGAGE:
+            self.mutate(
+                mg.RUN_CYCLE, "draft", attempts=2, purpose=mg.PURPOSE_POST_READY
+            )
+        elif decision.action == A.SKIP_USER_OVERRIDE:
+            self.settle(mg.RUN_CYCLE, "draft", None, "skipped", cause=decision.cause)
+        elif decision.action == A.HALT_PR_NOT_OPEN:
+            self.append("terminal_halted", reason="pr_not_open")
+        return decision
+
+    def resume_run(self, *, branch=None):
+        """``--resume`` for the whole-run guard: no edit count, target or cycle id."""
+        inputs = self.resume_inputs()
+        return mg.resume_decision(
+            mode=self.mode,
+            ordinal=self.ordinal,
+            guard=inputs["guard"],
+            read=self.read(),
+            pending=inputs["pending"],
+            dangling_branch=branch,
+            published=inputs["published"],
+        )
+
 
 # --- helpers shared by the assertions ---------------------------------------
 
@@ -1001,3 +1346,351 @@ def test_guard_rebinds_a_held_guard_to_the_next_cycle(fake_gh, tmp_path):
     assert (d.action, d.reason) == (A.NOOP, "nothing_to_do")
     assert other.ready_calls() == []
     assert fake_gh.is_draft() is True
+
+
+# --- the whole-run driver operations (smoke tests) -----------------------------
+
+
+def created(tmp_path, gh, name="run", **kw):
+    """A run on a PR that ``pr create --draft`` just made: draft, owned, held."""
+    run = Guarded(tmp_path, gh, name=name, is_draft=True, **kw)
+    assert run.create_draft() is not None
+    return run
+
+
+def mutations(run):
+    """The calls that change the PR: every ``pr ready``, with or without ``--undo``."""
+    return [c for c in run.calls() if c.startswith("pr ready")]
+
+
+def ready_requests(run):
+    return [e for e in run.of_type("draft_guard_requested") if e["to"] == "ready"]
+
+
+def test_a_created_pr_folds_to_held_and_owned(fake_gh, tmp_path):
+    run = created(tmp_path, fake_gh)
+    guard = run.guard()
+    assert guard["phase"] == "held"
+    assert guard["owned_draft"] is True and guard["run_owned"] is True
+    assert guard["original_is_draft"] is False
+    assert guard["expected_head"] == HEAD
+    assert guard["cycle_id"] == mg.RUN_CYCLE
+    assert run.status() == "held"
+    request = run.of_type("draft_guard_requested")[0]
+    assert request["purpose"] == "created_draft"
+    assert run.calls() and not any(c.startswith("pr ready") for c in run.calls())
+
+
+def test_create_draft_halts_when_the_read_is_unusable(fake_gh, tmp_path):
+    run = Guarded(tmp_path, fake_gh, is_draft=True)
+    fake_gh.flag("fail_timeline")
+    assert run.create_draft() is None
+    assert run.of_type("draft_guard_requested") == []
+    assert run.of_type("terminal_halted")[0]["reason"] == "draft_guard_unavailable"
+    assert run.status() == "unavailable"
+
+
+def test_a_checkpoint_on_a_held_draft_is_a_noop(fake_gh, tmp_path):
+    run = created(tmp_path, fake_gh)
+    d = run.checkpoint()
+    assert (d.action, d.reason) == (A.NOOP, "held_ok")
+    run.person_toggles(to_draft=False)
+    d = run.checkpoint()
+    assert d.action == A.SKIP_USER_OVERRIDE
+    assert run.status() == "user_override"
+    assert run.ready_calls() == []
+
+
+def test_a_final_release_with_clean_evidence_makes_exactly_one_ready_call(
+    fake_gh, tmp_path
+):
+    run = created(tmp_path, fake_gh)
+    run.edit("fix-1")
+    run.push("fix-1")
+    run.rereview("fix-1")
+    run.append("review_detected", reviewer="augment", head_sha=TARGET)
+    d = run.final_release()
+    assert (d.action, d.reason, d.cause) == (A.RELEASE, "final", "final")
+    assert len(run.ready_calls()) == 1
+    ready_scripts = [a for a in run.script_calls if a[:2] == ("--to", "ready")]
+    assert ready_scripts == [("--to", "ready", "--expect-head", TARGET)]
+    assert fake_gh.is_draft() is False
+    guard = run.guard()
+    assert guard["phase"] == "released" and guard["release_cause"] == "final"
+    assert guard["ready_calls"] == 1 and guard["progress_since_ready"] is False
+    request = ready_requests(run)[0]
+    assert request["purpose"] == "final"
+    assert request["watermark"] < request["deadline"]
+    assert run.last_ready["head_matches"] is True
+    assert run.status() == "released"
+
+
+def test_a_re_draft_after_the_window_restores_the_held_phase(fake_gh, tmp_path):
+    run = created(tmp_path, fake_gh)
+    assert run.final_release().action == A.RELEASE
+    d = run.post_ready("findings_fixable")
+    assert (d.action, d.reason, d.cause) == (
+        A.ENGAGE,
+        "post_ready_findings_fixable",
+        "post_ready",
+    )
+    assert fake_gh.is_draft() is True
+    guard = run.guard()
+    assert guard["phase"] == "held" and guard["owned_draft"] is True
+    assert guard["redraft_pending"] is False
+    draft_requests = [
+        e for e in run.of_type("draft_guard_requested") if e["to"] == "draft"
+    ]
+    assert [e["purpose"] for e in draft_requests] == ["created_draft", "post_ready"]
+    assert draft_requests[1]["idempotency_key"].endswith(":draft:a2")
+
+
+def test_post_ready_clean_makes_no_call(fake_gh, tmp_path):
+    run = created(tmp_path, fake_gh)
+    run.final_release()
+    before = mutations(run)
+    d = run.post_ready("clean")
+    assert (d.action, d.reason) == (A.NOOP, "clean")
+    assert mutations(run) == before
+
+
+def test_resume_of_a_created_and_settled_run_reports_no_mutation(fake_gh, tmp_path):
+    run = created(tmp_path, fake_gh)
+    before = len(run.calls())
+    d = run.resume_run()
+    assert (d.action, d.reason) == (A.NOOP, "nothing_to_do")
+    assert not any(c.startswith("pr ready") for c in run.calls()[before:])
+
+
+def test_a_created_draft_request_without_a_settle_reconciles(fake_gh, tmp_path):
+    run = Guarded(tmp_path, fake_gh, is_draft=True)
+    read = run.read()
+    run.request(
+        mg.RUN_CYCLE,
+        "draft",
+        read,
+        purpose=mg.PURPOSE_CREATED_DRAFT,
+        expected_head=read.head_sha,
+        original_is_draft=False,
+    )
+    d = run.resume_run()
+    assert (d.action, d.reason, d.cause) == (
+        A.RECONCILE,
+        "created_draft_confirmed",
+        "created_draft",
+    )
+    request = run.resume_inputs()["pending"][-1]
+    run.settle(
+        request["cycle_id"],
+        request["to"],
+        request["idempotency_key"],
+        "confirmed",
+        changed=False,
+        cause=d.cause,
+    )
+    assert run.guard()["phase"] == "held" and run.guard()["run_owned"] is True
+
+
+def test_resume_of_a_finalized_run_opens_the_window_without_a_ready_call(
+    fake_gh, tmp_path
+):
+    run = created(tmp_path, fake_gh)
+    run.final_release()
+    before = mutations(run)
+    d = run.resume_run()
+    assert (d.action, d.reason) == (A.POST_READY_WINDOW, "finalized_resume")
+    assert mutations(run) == before
+
+
+# --- Guarded.final_release over the required facts ------------------------------
+
+REQUIRED_FIELDS = (
+    "reviews_unanswered",
+    "rereview_pending",
+    "threads_blocking",
+    "threads_unanswered",
+    "pushes_unconfirmed",
+    "security_review",
+)
+
+
+@pytest.mark.parametrize("field", REQUIRED_FIELDS)
+def test_a_required_fact_of_none_makes_no_ready_call(fake_gh, tmp_path, field):
+    run = created(tmp_path, fake_gh)
+    d = run.final_release(**{field: None})
+    assert (d.action, d.reason) == (A.HOLD, f"{field}_unknown")
+    assert run.ready_calls() == []
+    assert fake_gh.is_draft() is True
+    assert ready_requests(run) == []
+
+
+def test_a_missing_ci_proof_makes_no_ready_call(fake_gh, tmp_path):
+    run = created(tmp_path, fake_gh)
+    d = run.final_release(ci_green_sha=None, ci_vacuous=False)
+    assert (d.action, d.reason) == (A.HOLD, "ci_green_sha_unknown")
+    assert run.ready_calls() == []
+
+
+@pytest.mark.parametrize(
+    "field", ["final_head_reviewed", "unverified_medium_plus_count"]
+)
+def test_a_disclosure_field_of_none_still_makes_exactly_one_ready_call(
+    fake_gh, tmp_path, field
+):
+    run = created(tmp_path, fake_gh)
+    d = run.final_release(**{field: None})
+    assert (d.action, d.reason) == (A.RELEASE, "final")
+    assert len(run.ready_calls()) == 1
+
+
+def test_a_failed_ready_call_is_retried_with_a_fresh_decision(fake_gh, tmp_path):
+    run = created(tmp_path, fake_gh)
+    fake_gh.fail_ready("API rate limit exceeded", times=1)
+    d = run.final_release()
+    assert d.action == A.RELEASE
+    requests = ready_requests(run)
+    assert len(requests) == 2
+    assert [e["idempotency_key"][-3:] for e in requests] == [":a1", ":a2"]
+    assert all(e["purpose"] == "final" and e["deadline"] for e in requests)
+    assert requests[0]["watermark"] == requests[1]["watermark"]
+    assert fake_gh.is_draft() is False
+    assert run.guard()["phase"] == "released"
+
+
+def test_a_second_failure_ends_halted_and_a_changed_decision_stops_the_retry(
+    fake_gh, tmp_path
+):
+    run = created(tmp_path, fake_gh)
+    fake_gh.fail_ready("HTTP 401: Bad credentials", times=2)
+    run.final_release()
+    assert len(ready_requests(run)) == 2
+    assert run.of_type("terminal_halted")[-1]["reason"] == "draft_guard_release_failed"
+    assert fake_gh.is_draft() is True
+
+    other = created(tmp_path, fake_gh, name="other")
+    fake_gh.fail_ready("API rate limit exceeded", times=1)
+    # A re-trigger lands between the two attempts, so the fresh decision now holds.
+    other.final_release(between=lambda: other.rereview("fix-1"))
+    assert len(ready_requests(other)) == 1  # the retry was decided against
+    assert other.of_type("terminal_halted") == []
+
+
+def test_the_final_release_reports_a_moved_head(fake_gh, tmp_path):
+    run = created(tmp_path, fake_gh)
+    fake_gh.write("head_after_ready", TARGET)
+    d = run.final_release()
+    assert d.action == A.RELEASE
+    assert run.last_ready["ok"] is True
+    assert run.last_ready["head_matches"] is False
+
+
+# --- Guarded.evidence corners ----------------------------------------------------
+
+
+def test_a_ci_payload_for_another_head_proves_nothing_and_makes_no_ready_call(
+    fake_gh, tmp_path
+):
+    run = created(tmp_path, fake_gh)
+    payload = {"head_sha": TARGET, "state": "clean", "checks": [{"bucket": "pass"}]}
+    evidence = run.evidence(ci_payload=payload)
+    assert (evidence.ci_green_sha, evidence.ci_vacuous) == (None, False)
+    d = run.final_release(ci_payload=payload)
+    assert (d.action, d.reason) == (A.HOLD, "ci_green_sha_unknown")
+    assert run.ready_calls() == []
+
+
+def test_a_ci_payload_with_no_required_list_proves_nothing(fake_gh, tmp_path):
+    run = created(tmp_path, fake_gh)
+    for payload in (
+        {"head_sha": HEAD, "state": "clean"},
+        {"head_sha": HEAD, "state": "clean", "checks": None},
+        {"head_sha": HEAD, "state": "polling", "checks": []},
+        {"head_sha": "", "state": "clean", "checks": []},
+        [],  # not a dict at all
+    ):
+        evidence = run.evidence(ci_payload=payload)
+        assert (evidence.ci_green_sha, evidence.ci_vacuous) == (None, False), payload
+        d = run.final_release(ci_payload=payload)
+        assert (d.action, d.reason) == (A.HOLD, "ci_green_sha_unknown"), payload
+    assert run.ready_calls() == []
+
+
+def test_only_two_parsed_empty_lists_permit_ci_vacuous(fake_gh, tmp_path):
+    run = created(tmp_path, fake_gh)
+    payload = {"head_sha": HEAD, "state": "clean", "checks": []}
+    evidence = run.evidence(ci_payload=payload)
+    assert (evidence.ci_green_sha, evidence.ci_vacuous) == (None, True)
+    d = run.final_release(ci_payload=payload)
+    assert (d.action, d.reason) == (A.RELEASE, "final")
+    assert len(run.ready_calls()) == 1
+
+
+def test_evidence_follows_the_run_log(fake_gh, tmp_path):
+    run = created(tmp_path, fake_gh, reviewers=("augment", "codex"))
+    base = run.evidence()
+    assert (base.reviews_unanswered, base.rereview_pending) == (0, False)
+    assert (base.threads_blocking, base.threads_unanswered) == (0, 0)
+    assert base.pushes_unconfirmed == 0
+    assert base.security_review == "unobservable"  # Codex is configured
+    assert base.ci_green_sha == HEAD and base.ci_vacuous is False
+
+    run.append("rereview_requested", cycle_id=mg.RUN_CYCLE, reviewer="augment")
+    run.append("rereview_requested", cycle_id=mg.RUN_CYCLE, reviewer="codex")
+    assert run.evidence().reviews_unanswered == 2
+    assert run.evidence().rereview_pending is False  # initial triggers are not pushed
+    run.append("review_detected", reviewer="augment", head_sha=HEAD)
+    assert run.evidence().reviews_unanswered == 1
+    run.append("reviewer_absent", reviewer="codex")
+    assert run.evidence().reviews_unanswered == 0
+    run.rereview("fix-1")
+    assert run.evidence().rereview_pending is True
+    run.append("review_detected", reviewer="augment", head_sha=HEAD)
+    assert run.evidence().rereview_pending is False
+    assert run.evidence().final_head_reviewed is True
+
+    run.append("finding_verified", thread_id="t1", comment_id=11, severity="High")
+    run.append("route_decision", thread_id="t1", comment_id=11, route="fix")
+    run.append("finding_unverified", thread_id="t2", comment_id=12, severity="Medium")
+    evidence = run.evidence()
+    assert (evidence.threads_blocking, evidence.threads_unanswered) == (1, 2)
+    assert evidence.unverified_medium_plus_count == 1
+    run.append("reply_posted", comment_id=11)
+    run.append("reply_posted", comment_id=12)
+    run.append("thread_resolved", thread_id="t1")
+    evidence = run.evidence()
+    assert (evidence.threads_blocking, evidence.threads_unanswered) == (0, 0)
+
+    run.push_start("fix-1")
+    assert run.evidence().pushes_unconfirmed == 1
+
+
+def test_security_review_is_absent_without_codex_and_unobservable_with_it(
+    fake_gh, tmp_path
+):
+    plain = created(tmp_path, fake_gh, name="plain")
+    assert plain.evidence().security_review == "absent"
+    with_codex = created(
+        tmp_path, fake_gh, name="codex", reviewers=("augment", "codex")
+    )
+    assert with_codex.evidence().security_review == "unobservable"
+    d = with_codex.final_release()
+    assert (d.action, d.reason) == (A.HOLD, "review_pending")
+    assert d.notes == ("security_review_unobservable",)
+    assert with_codex.ready_calls() == []
+    # An explicit override still wins, so a scenario can model an answered security review.
+    d = with_codex.final_release(security_review="answered")
+    assert (d.action, d.reason) == (A.RELEASE, "final")
+
+
+def test_a_review_of_another_head_does_not_answer_a_stream(fake_gh, tmp_path):
+    run = created(tmp_path, fake_gh)
+    run.rereview("fix-1")
+    run.append(
+        "review_detected", reviewer="augment", head_sha=TARGET
+    )  # not the live head
+    evidence = run.evidence()
+    assert evidence.reviews_unanswered == 1
+    assert evidence.rereview_pending is True
+    run.append("review_detected", reviewer="augment", head_sha=HEAD)
+    evidence = run.evidence()
+    assert (evidence.reviews_unanswered, evidence.rereview_pending) == (0, False)

Codegraph context
index_state: fresh  checked_at: 2026-12-12T01:42:30Z  worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-1047  projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-1047
call codegraph only when index_state: fresh, never to widen scope
Q2b dependents (not in the diff), codegraph rows are leads confirmed by Grep:
- Guarded (extended; every old method kept): used only inside tests/pr_submit/test_merge_guard_scenarios.py (the module itself); tests/pr_submit/test_merge_guard_protocol.py imports FakeGh from tests/pr_submit/test_set_draft_state.py, not Guarded.
- request / mutate (changed signatures, all new arguments optional keywords): existing callers (engage, release, scenarios) pass the old positional or keyword arguments and still pass (39 scenario tests green, log t5-tests.log).
- Not reached by Task 5 on purpose: the rewrite of the old per-cycle scenarios (Task 6) and the new whole-run scenarios (Task 7); release and decide_resume stay until Task 11.
Delta diff from the previous reviewed tree (empty on the first review): diff --git a/.dev/tasks/to-do/TASK-WF-designSpecR1-20261212-013003/artifacts/t5-tests.log b/.dev/tasks/to-do/TASK-WF-designSpecR1-20261212-013003/artifacts/t5-tests.log
index 8cc4afb7e..fc4e84418 100644
--- a/.dev/tasks/to-do/TASK-WF-designSpecR1-20261212-013003/artifacts/t5-tests.log
+++ b/.dev/tasks/to-do/TASK-WF-designSpecR1-20261212-013003/artifacts/t5-tests.log
@@ -2,4 +2,4 @@
 ........................................................................ [ 98%]
 ..............................................                           [100%]
 
-================== 3712 passed, 1 skipped in 66.85s (0:01:06) ==================
+================== 3714 passed, 1 skipped in 65.47s (0:01:05) ==================
diff --git a/tests/pr_submit/test_merge_guard_scenarios.py b/tests/pr_submit/test_merge_guard_scenarios.py
index bcbe452b0..1dd750880 100644
--- a/tests/pr_submit/test_merge_guard_scenarios.py
+++ b/tests/pr_submit/test_merge_guard_scenarios.py
@@ -439,7 +439,9 @@ class Guarded:
 
     # The facts of FinalEvidence, built from the run log and one live read with the
     # rules of the design's section 6.4. A fact the driver cannot compute stays None.
-    def _stream_events(self, events, reviewer):
+    def _stream_events(self, events, reviewer, live_head):
+        """Event positions of one stream; a review answers only for the live head."""
+
         def at(event_type, **match):
             return [
                 i
@@ -455,14 +457,18 @@ class Guarded:
                 for i in at("rereview_requested", reviewer=reviewer)
                 if events[i].get("cycle_id") != mg.RUN_CYCLE
             ],
-            "done": at("review_detected", reviewer=reviewer),
+            "done": [
+                i
+                for i in at("review_detected", reviewer=reviewer)
+                if events[i].get("head_sha") == live_head
+            ],
             "absent": at("reviewer_absent", reviewer=reviewer),
         }
 
-    def _reviews_unanswered(self, events):
+    def _reviews_unanswered(self, events, live_head):
         count = 0
         for reviewer in self.reviewers:
-            s = self._stream_events(events, reviewer)
+            s = self._stream_events(events, reviewer, live_head)
             if not s["starts"]:
                 continue
             last = s["starts"][-1]
@@ -473,9 +479,9 @@ class Guarded:
             count += 1
         return count
 
-    def _rereview_pending(self, events):
+    def _rereview_pending(self, events, live_head):
         for reviewer in self.reviewers:
-            s = self._stream_events(events, reviewer)
+            s = self._stream_events(events, reviewer, live_head)
             if not s["pushed"]:
                 continue
             absent = s["absent"] and (not s["done"] or s["done"][-1] < s["absent"][-1])
@@ -555,10 +561,13 @@ class Guarded:
         read=None,
         ci_payload=None,
         wait_sha=None,
-        security_review="absent",
         **overrides,
     ):
-        """``FinalEvidence`` from the run log; any field can be overridden by keyword."""
+        """``FinalEvidence`` from the run log; any field can be overridden by keyword.
+
+        ``security_review`` is ``absent`` when Codex is not a configured stream and
+        ``unobservable`` otherwise (the signal is undefined until the probe row D7).
+        """
         read = read if read is not None else self.read()
         events = self.events()
         live_head = read.head_sha
@@ -579,12 +588,14 @@ class Guarded:
             if e["event_type"] == "review_detected" and e.get("head_sha")
         ]
         facts = {
-            "reviews_unanswered": self._reviews_unanswered(events),
-            "rereview_pending": self._rereview_pending(events),
+            "reviews_unanswered": self._reviews_unanswered(events, live_head),
+            "rereview_pending": self._rereview_pending(events, live_head),
             "threads_blocking": blocking,
             "threads_unanswered": unanswered,
             "pushes_unconfirmed": self._pushes_unconfirmed(events),
-            "security_review": security_review,
+            "security_review": (
+                "unobservable" if "codex" in self.reviewers else "absent"
+            ),
             "ci_green_sha": green,
             "ci_vacuous": vacuous,
             "final_head_reviewed": (
@@ -1619,7 +1630,8 @@ def test_evidence_follows_the_run_log(fake_gh, tmp_path):
     base = run.evidence()
     assert (base.reviews_unanswered, base.rereview_pending) == (0, False)
     assert (base.threads_blocking, base.threads_unanswered) == (0, 0)
-    assert base.pushes_unconfirmed == 0 and base.security_review == "absent"
+    assert base.pushes_unconfirmed == 0
+    assert base.security_review == "unobservable"  # Codex is configured
     assert base.ci_green_sha == HEAD and base.ci_vacuous is False
 
     run.append("rereview_requested", cycle_id=mg.RUN_CYCLE, reviewer="augment")
@@ -1650,3 +1662,35 @@ def test_evidence_follows_the_run_log(fake_gh, tmp_path):
 
     run.push_start("fix-1")
     assert run.evidence().pushes_unconfirmed == 1
+
+
+def test_security_review_is_absent_without_codex_and_unobservable_with_it(
+    fake_gh, tmp_path
+):
+    plain = created(tmp_path, fake_gh, name="plain")
+    assert plain.evidence().security_review == "absent"
+    with_codex = created(
+        tmp_path, fake_gh, name="codex", reviewers=("augment", "codex")
+    )
+    assert with_codex.evidence().security_review == "unobservable"
+    d = with_codex.final_release()
+    assert (d.action, d.reason) == (A.HOLD, "review_pending")
+    assert d.notes == ("security_review_unobservable",)
+    assert with_codex.ready_calls() == []
+    # An explicit override still wins, so a scenario can model an answered security review.
+    d = with_codex.final_release(security_review="answered")
+    assert (d.action, d.reason) == (A.RELEASE, "final")
+
+
+def test_a_review_of_another_head_does_not_answer_a_stream(fake_gh, tmp_path):
+    run = created(tmp_path, fake_gh)
+    run.rereview("fix-1")
+    run.append(
+        "review_detected", reviewer="augment", head_sha=TARGET
+    )  # not the live head
+    evidence = run.evidence()
+    assert evidence.reviews_unanswered == 1
+    assert evidence.rereview_pending is True
+    run.append("review_detected", reviewer="augment", head_sha=HEAD)
+    evidence = run.evidence()
+    assert (evidence.reviews_unanswered, evidence.rereview_pending) == (0, False)
Earlier blocking findings of this start (empty on the first review): F1.1 sev=blocking trigger=B4 ac=scope at=tests/pr_submit/test_merge_guard_scenarios.py:558 anchor="builds a `FinalEvidence` from the fake run log with one helper that follows the table of source section 6.4" chk=n,n,n,y family=evidence-6.4 fix=default security_review to "absent" only when "codex" is not in self.reviewers, else "unobservable" (source 6.4), and change the assertion at line 1622 to match first=A1 origin=new: the driver hardcodes security_review="absent" (lines 558 and 587) and test_evidence_follows_the_run_log asserts "absent" with reviewers=("augment","codex"); source 6.4 requires unobservable there, which makes final_release_decision hold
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
