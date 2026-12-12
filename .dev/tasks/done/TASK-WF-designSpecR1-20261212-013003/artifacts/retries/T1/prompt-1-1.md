0d8795a962820d5470e31e2c831f806f9fb9da19
Review one task for spec compliance.

Task brief: ## Task 1: Pre-flight, run cycle, fold fields, create-time reconcile, engage changes and the guard_status flip

Pre-flight first. Write `./artifacts/preflight.md` (in this package) with the output of read-only commands: `git fetch origin`; `git log origin/integration --oneline -- src/superclaude/skills/sc-pr-submit-protocol/scripts/set-draft-state.sh src/superclaude/skills/sc-pr-submit-protocol/SKILL.md src/superclaude/pr_submit/merge_guard.py`; `gh issue view 1153 --repo IronbellyOrg/IronClaude --json state,title`, and the same for 956 and 618. Record for each of the three issues landed or open, and for 1153 whether `--read` or the parsed read type changed on `origin/integration`. A not-landed 1153 is not a stop (see Constraints). End the file with the "PR body notes" section named in Constraints.

Edit `src/superclaude/pr_submit/merge_guard.py`, `tests/pr_submit/test_merge_guard.py`, `tests/pr_submit/test_merge_guard_scenarios.py` and `tests/pr_submit/test_merge_guard_protocol.py`. Source sections 4.1, 4.2 and 4.6.

Add the constants `RUN_CYCLE = "run"`, `PURPOSE_CREATED_DRAFT = "created_draft"`, `PURPOSE_FINAL = "final"`, `PURPOSE_POST_READY = "post_ready"` and `POST_READY_OUTCOMES` (clean, findings_fixable, findings_capped, pending, head_moved, auto_merge_armed). Add the member `GuardAction.POST_READY_WINDOW = "post_ready_window"`.

Extend `_new_record` and the fold (`fold_draft_guard`, `_fold_requested`, `_fold_settled`) with six fields and the rules of source section 4.2: `expected_head` (the first request's `expected_head`, then the `target_sha` of every later `push_completed`, any kind; a `push_completed` without a non-empty `target_sha` leaves it unchanged, so an upgraded guard with no `expected_head` stays unknown), `release_cause` (on a confirmed settle to ready, the `purpose` of the request with the same `idempotency_key`, kept in a local `purposes` dict passed beside `pending`; else the settle's own `cause`), `run_owned` (set on a confirmed settle to draft; cleared by a `skipped` settle that is not `not_applied`), `ready_calls` (a confirmed ready with `changed` true, plus a resolved failed ready attempt counted as landed), `progress_since_ready` (false on a counted ready, true on a `push_completed` whose `kind` is not `sync`; an absent kind means `fix`) and `redraft_pending` (true on a failed settle to draft while `run_owned` and `release_cause` is `final`; false on a confirmed settle to draft). The fold stays a single pass and stays plain data (`test_fold_state_is_plain_data` in `tests/pr_submit/test_merge_guard.py` must pass).

Add the first case of `_reconcile`: a dangling request with purpose `created_draft` and `original_is_draft` false, a live read showing a draft and zero observed transitions since the baseline, returns `RECONCILE` with reason `created_draft_confirmed` and cause `created_draft`; any other reading falls to the existing cases.

Change `guard_status`: no guard record with the guard on (mode draft, ordinal 3) returns `unavailable`. Flip every existing assertion that expects the old value: `tests/pr_submit/test_merge_guard_scenarios.py` near lines 633 and 954, and `tests/pr_submit/test_merge_guard_protocol.py` near line 344 inside `test_a_draft_guard_unavailable_halt_reports_unavailable` (its docstring near lines 339 to 340 too). Re-locate each by the text `== "released"` next to a `guard_status(` call and read the test before editing. Change `engage_decision`: row 7 returns `NOOP already_held` when the held cycle id is `run` (never `REBIND`); add row 6a (between rows 6 and 7) `NOOP finalized` when the phase is `released` and `release_cause` is `final`; split row 6 so that `release_pending` with `owned_draft` stays `RETRY_RELEASE`, `release_pending` with `run_owned` and `redraft_pending` returns `HOLD redraft_pending`, and any other `release_pending` stays `HOLD ownership_unproven`. Leave `release_decision` and `resume_decision` untouched in this task.

Update and add tests in `tests/pr_submit/test_merge_guard.py` (re-locate by name): `test_guard_status_mapping` and `test_failed_engage_reports_unavailable` for the new mapping; the key set of `test_fold_state_is_plain_data` extended with the six new fields (its plain-data type check stays); the field lists in the docstrings of `fold_draft_guard` and of `RunLog.rebuild_state` (in `src/superclaude/pr_submit/run_log.py`) updated to name them; each new fold field (including `release_cause` surviving a settle with cause `resume_reconciled`); `push_completed` with no `target_sha` leaving `expected_head` unchanged; `fix_cycle_id` still refusing to mint `run`; the `_reconcile` created-draft case and its fall-through; engage row 7 with held id `run` and caller ids `run`, `fix-1` and `ci-1`; engage row 6a and the split row 6.

Covers: REQ-1047001, REQ-1047003, REQ-1047008, REQ-1047009

Acceptance criteria:
- T1.AC1: `./artifacts/preflight.md` exists, states landed or open for 1153, 956 and 618 with the command output it came from, lists the `git log origin/integration --oneline` output for `src/superclaude/skills/sc-pr-submit-protocol/scripts/set-draft-state.sh`, `src/superclaude/skills/sc-pr-submit-protocol/SKILL.md` and `src/superclaude/pr_submit/merge_guard.py`, and states whether `--read` or the parsed read type changed on `origin/integration`.
- T1.AC2: `uv run pytest tests/pr_submit/test_merge_guard.py tests/pr_submit/test_merge_guard_scenarios.py tests/pr_submit/test_merge_guard_protocol.py -v` passes, including the two purity tests and the three flipped `guard_status` assertions.
- T1.AC3: A hand-built event list with a created-draft request and settle folds to phase `held` with `owned_draft`, `run_owned` and `expected_head` set; adding a final ready request and a settle with cause `resume_reconciled` gives `release_cause == "final"` and `ready_calls == 1`.
- T1.AC4: `engage_decision` with a guard held under `run` returns `NOOP already_held` for caller ids `run`, `fix-1` and `ci-1`, and `REBIND` is still returned for a guard held under another id (old logs).
- T1.AC5: `guard_status(None, "draft", 3)` returns `unavailable`; `guard_status(None, "off", 3)` and any ordinal below 3 still return `off`.
- T1.AC6: `merge_guard.py` still contains `release_decision` and `resume_decision` unchanged in behaviour.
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
Start sha: 0d8795a962820d5470e31e2c831f806f9fb9da19
Diff against the start snapshot: diff --git a/.dev/tasks/to-do/TASK-WF-designSpecR1-20261212-013003/artifacts/preflight.md b/.dev/tasks/to-do/TASK-WF-designSpecR1-20261212-013003/artifacts/preflight.md
new file mode 100644
index 000000000..a289f1648
--- /dev/null
+++ b/.dev/tasks/to-do/TASK-WF-designSpecR1-20261212-013003/artifacts/preflight.md
@@ -0,0 +1,45 @@
+# Pre-flight (Task 1), read-only commands, run 2026-12-12T01:42:27Z
+
+## git fetch origin
+exit=0
+
+## git log origin/integration --oneline -- <script> <SKILL.md> <merge_guard.py>
+79801d3ba docs(pr-submit): correct the frozen-head CI-wait and fallback-offer claims (issue 1276)
+bce0ba6ff feat(pr-submit): add --frozen-head for pull requests whose head must not change
+90b52bab2 fix(workflow): address PR 1214 review findings (#1147)
+26e1ad822 Merge remote-tracking branch 'origin/integration' into ironbelly/issue-1147
+3621637cc fix(workflow): gate plan packages before publish (#1147)
+2852873e4 feat(pr-submit): raise the default Review Repair rounds to 4 and the hard cap to 6
+4ab620d1f fix(pr-submit): name an Augment review whose status marker is unreadable instead of polling silently (#382, #456) (#499)
+ed6074c47 fix(mcp): accept the LiteLLM proxy tool names alongside the direct names (#454) (#458)
+
+## per file, newest 3 commits on origin/integration
+- src/superclaude/skills/sc-pr-submit-protocol/scripts/set-draft-state.sh
+0b8a5801d feat(pr-submit): hold the PR as a draft while review fixes run (#375) (#428)
+- src/superclaude/skills/sc-pr-submit-protocol/SKILL.md
+79801d3ba docs(pr-submit): correct the frozen-head CI-wait and fallback-offer claims (issue 1276)
+bce0ba6ff feat(pr-submit): add --frozen-head for pull requests whose head must not change
+90b52bab2 fix(workflow): address PR 1214 review findings (#1147)
+- src/superclaude/pr_submit/merge_guard.py
+0b8a5801d feat(pr-submit): hold the PR as a draft while review fixes run (#375) (#428)
+
+## commits on origin/integration not in HEAD (count)
+104
+
+## gh issue view (read-only)
+- issue 1153
+{"state":"OPEN","title":"[BUG] /sc:pr-submit must check the pull request is still open before every remediation push"}
+- issue 956
+{"state":"OPEN","title":"[BUG] Automated PR descriptions bypass the repository template and omit its checklist"}
+- issue 618
+{"state":"OPEN","title":"Make IronClaude's ruff version follow the Coder image pin instead of its own"}
+
+## Findings (written by the executor from the output above)
+- Issue 1153 (shared pull-request state read): OPEN, not landed. `src/superclaude/skills/sc-pr-submit-protocol/scripts/set-draft-state.sh` and `src/superclaude/pr_submit/merge_guard.py` each last changed on origin/integration in 0b8a5801d (issue 375, the original guard), so `--read` and the parsed read type (`GuardRead`) did NOT change on origin/integration. The plan builds on the existing `--read` and `GuardRead`.
+- Issue 956: OPEN, not landed. Issue 618: OPEN, not landed.
+- `SKILL.md` changed on origin/integration after the branch point (the newest commits above: `--frozen-head`, issue 1276, the 1147 workflow gate); the script and `merge_guard.py` did not. Any merge of origin/integration happens at the commit step, never in the middle of this plan; expect a text conflict in `SKILL.md` (Task 9). The coordinator handles it at commit time.
+
+## PR body notes
+- Issue 1153 has not landed; the shared PR-state read it plans is not in this change. This change keeps `GuardRead` as the one parsed read type, so the author of 1153 must make any new read type wrap or equal `GuardRead`.
+- Release gates G4 and G5 (reviewer and CI behaviour on a draft and on a ready transition) stay unverified: the owner's disposable-pull-request probe was not run, and every probe cell of the three reviewer rows ships as `unknown` (the CI row's two cells are `not applicable`).
+- origin/integration is ahead of this branch (see the count above) and changed `SKILL.md`; the merge of integration into this branch happens at the commit step.
diff --git a/src/superclaude/pr_submit/merge_guard.py b/src/superclaude/pr_submit/merge_guard.py
index 2c390ced5..c6f190b53 100644
--- a/src/superclaude/pr_submit/merge_guard.py
+++ b/src/superclaude/pr_submit/merge_guard.py
@@ -40,6 +40,23 @@ BRANCH_AMBIGUOUS = "ambiguous"
 
 _CYCLE_KINDS = ("fix", "ci")
 _MIN_ORDINAL = 3  # the guard acts only at --monitor 3
+_PUSH_COMPLETED = "push_completed"
+
+# The whole-run guard: one reserved cycle id, the request purposes the fold reads,
+# and the closed list of post-ready window outcomes. ``fix_cycle_id`` never mints
+# ``run``, so no caller can mistake it for a fix or CI cycle.
+RUN_CYCLE = "run"
+PURPOSE_CREATED_DRAFT = "created_draft"
+PURPOSE_FINAL = "final"
+PURPOSE_POST_READY = "post_ready"
+POST_READY_OUTCOMES = (
+    "clean",
+    "findings_fixable",
+    "findings_capped",
+    "pending",
+    "head_moved",
+    "auto_merge_armed",
+)
 
 
 class GuardMode(str, Enum):
@@ -81,6 +98,7 @@ class GuardAction(str, Enum):
     RECONCILE = "reconcile"
     HALT_PR_NOT_OPEN = "halt_pr_not_open"
     HALT_UNAVAILABLE = "halt_unavailable"
+    POST_READY_WINDOW = "post_ready_window"
 
 
 @dataclass(frozen=True)
@@ -168,6 +186,12 @@ def _new_record(cycle_id: object, baseline: object, original_is_draft: object) -
         "failed_mutations": 0,
         "owned_draft": False,
         "disabled_cause": None,
+        "release_cause": None,
+        "run_owned": False,
+        "redraft_pending": False,
+        "ready_calls": 0,
+        "progress_since_ready": False,
+        "expected_head": None,
     }
 
 
@@ -176,7 +200,9 @@ def fold_draft_guard(events: object) -> dict | None:
 
     Fields: ``phase``, ``phase_before_request``, ``cycle_id``,
     ``original_is_draft``, ``baseline``, ``run_toggles``, ``unsettled``,
-    ``failed_mutations``, ``owned_draft``, ``disabled_cause``.
+    ``failed_mutations``, ``owned_draft``, ``disabled_cause``, ``release_cause``,
+    ``run_owned``, ``redraft_pending``, ``ready_calls``, ``progress_since_ready``
+    and ``expected_head``.
 
     ``original_is_draft`` and ``baseline`` come only from the first guard record
     (a first request, or a first skip), never from a later read. A settled
@@ -184,23 +210,45 @@ def fold_draft_guard(events: object) -> dict | None:
     phase to the one before the request; when that request was the first guard
     record the whole record is erased, so the next request is a first request
     again. Every other ``skipped`` settle copies the event's ``cause`` into
-    ``disabled_cause``.
+    ``disabled_cause`` and clears ``run_owned``.
+
+    ``expected_head`` is the first request's ``expected_head``, then the
+    ``target_sha`` of every later completed push of any kind; a push without a
+    non-empty ``target_sha`` leaves it unchanged. ``release_cause`` is the
+    ``purpose`` of the request a confirmed ready settle answers (else the settle's
+    own ``cause``), so a settle that resume reconciled keeps the request's purpose.
+    ``ready_calls`` counts confirmed ready calls that landed; ``progress_since_ready``
+    is false after each of them and true after a completed push that is not a
+    sync push.
     """
     record: dict | None = None
     pending: dict[str, str | None] = {}  # key -> phase before that request
+    purposes: dict[str, object] = {}  # key -> purpose of that request
     failed_open: dict[tuple, int] = {}  # (cycle, direction) -> failed, not yet resolved
     for event in _iter_events(events):
         event_type = event.get("event_type")
         if event_type == REQUESTED:
-            record = _fold_requested(record, pending, event)
+            record = _fold_requested(record, pending, event, purposes)
         elif event_type == SETTLED:
-            record = _fold_settled(record, pending, event, failed_open)
+            record = _fold_settled(record, pending, event, failed_open, purposes)
+        elif event_type == _PUSH_COMPLETED and record is not None:
+            _fold_push(record, event)
     if record is not None:
         record["unsettled"] = len(pending)
     return record
 
 
-def _fold_requested(record: dict | None, pending: dict, event: dict) -> dict:
+def _fold_push(record: dict, event: dict) -> None:
+    target_sha = event.get("target_sha")
+    if isinstance(target_sha, str) and target_sha:
+        record["expected_head"] = target_sha
+    if (event.get("kind") or "fix") != "sync":
+        record["progress_since_ready"] = True
+
+
+def _fold_requested(
+    record: dict | None, pending: dict, event: dict, purposes: dict
+) -> dict:
     to = event.get("to")
     key = event.get("idempotency_key")
     if record is None:
@@ -209,6 +257,9 @@ def _fold_requested(record: dict | None, pending: dict, event: dict) -> dict:
             event.get("timeline_baseline"),
             event.get("original_is_draft"),
         )
+        head = event.get("expected_head")
+        if isinstance(head, str) and head:
+            record["expected_head"] = head
         before = None
     else:
         before = record["phase"]
@@ -223,15 +274,21 @@ def _fold_requested(record: dict | None, pending: dict, event: dict) -> dict:
         record["phase_before_request"] = None
     if isinstance(key, str):
         pending[key] = before
+        purposes[key] = event.get("purpose")
     return record
 
 
 def _fold_settled(
-    record: dict | None, pending: dict, event: dict, failed_open: dict
+    record: dict | None,
+    pending: dict,
+    event: dict,
+    failed_open: dict,
+    purposes: dict,
 ) -> dict | None:
     key = event.get("idempotency_key")
     had_request = isinstance(key, str) and key in pending
     before = pending.pop(key, None) if had_request else None
+    purpose = purposes.pop(key, None) if isinstance(key, str) else None
     outcome = event.get("outcome")
     cause = event.get("cause")
     to = event.get("to")
@@ -253,6 +310,7 @@ def _fold_settled(
             )
         record["phase"] = Phase.DISABLED.value
         record["owned_draft"] = False
+        record["run_owned"] = False
         record["disabled_cause"] = cause
         return record
 
@@ -263,18 +321,29 @@ def _fold_settled(
         record["phase"] = Phase.RELEASE_PENDING.value
         record["failed_mutations"] += 1
         failed_open[scope] = failed_open.get(scope, 0) + 1
+        if (
+            to == Direction.DRAFT.value
+            and record["run_owned"]
+            and record["release_cause"] == PURPOSE_FINAL
+        ):
+            record["redraft_pending"] = True
         return record
     if outcome == "confirmed":
         if to == Direction.DRAFT.value:
             record["phase"] = Phase.HELD.value
             record["owned_draft"] = True
+            record["run_owned"] = True
+            record["redraft_pending"] = False
         else:
             record["phase"] = Phase.RELEASED.value
             record["owned_draft"] = False
+            record["release_cause"] = purpose if purpose is not None else cause
         if isinstance(event.get("cycle_id"), str):
             record["cycle_id"] = event["cycle_id"]  # a re-bound held guard follows it
         if changed:
             record["run_toggles"] += 1
+            if to == Direction.READY.value:
+                _count_ready(record)
         # A later confirmed settle of the same cycle and direction resolves the earlier
         # failed attempts: `changed` true means they changed nothing; `changed` false
         # means the PR was already in the target state, so one of them landed.
@@ -283,9 +352,17 @@ def _fold_settled(
             record["failed_mutations"] -= resolved
             if not changed:
                 record["run_toggles"] += 1
+                if to == Direction.READY.value:
+                    _count_ready(record)
     return record
 
 
+def _count_ready(record: dict) -> None:
+    """One ready call that landed: count it and start a new progress window."""
+    record["ready_calls"] += 1
+    record["progress_since_ready"] = False
+
+
 def pending_requests(events: object) -> list[dict]:
     """Guard requests with no matching settle, matched by ``idempotency_key``.
 
@@ -339,12 +416,13 @@ def _is_off(mode: object, ordinal: object) -> bool:
 def guard_status(guard: dict | None, mode: object, ordinal: object) -> str:
     """The ``merge_guard`` output field: first match wins.
 
-    ``off``, ``released``, ``held``, ``user_override`` or ``unavailable``.
+    ``off``, ``released``, ``held``, ``user_override`` or ``unavailable``. A run
+    with the guard on that never engaged has no record and reports ``unavailable``.
     """
     if guard is None and _is_off(mode, ordinal):
         return "off"
     if guard is None:
-        return "released"
+        return "unavailable"
     phase = _phase(guard)
     if phase == Phase.HELD.value:
         return "held"
@@ -433,9 +511,17 @@ def engage_decision(
     if phase == Phase.RELEASE_PENDING.value:
         if guard.get("owned_draft"):  # row 5
             return GuardDecision(GuardAction.RETRY_RELEASE, "release_pending")
+        if guard.get("run_owned") and guard.get("redraft_pending"):  # row 6
+            # The post-ready flow owns the retry of a failed re-draft.
+            return GuardDecision(GuardAction.HOLD, "redraft_pending")
         return GuardDecision(GuardAction.HOLD, "ownership_unproven")  # row 6
+    if phase == Phase.RELEASED.value and guard.get("release_cause") == PURPOSE_FINAL:
+        return GuardDecision(GuardAction.NOOP, "finalized")  # row 6a
     if phase == Phase.HELD.value:  # row 7
         held_cycle = guard.get("cycle_id")
+        if held_cycle == RUN_CYCLE:
+            # The whole-run guard is held from create or attach to the final decision.
+            return GuardDecision(GuardAction.NOOP, "already_held")
         if held_cycle not in (None, cycle_id):
             # A later cycle reuses the held draft: the guard must follow it, or resume
             # would judge the release against the earlier cycle's push.
@@ -497,9 +583,33 @@ def release_decision(
     return GuardDecision(GuardAction.HOLD, reason)  # row 9
 
 
+def _created_draft_confirmed(
+    guard: dict, request: dict, read: GuardRead | None
+) -> bool:
+    """A dangling create-time request whose PR is a draft with no toggle since the baseline."""
+    baseline = guard.get("baseline")
+    return (
+        request.get("purpose") == PURPOSE_CREATED_DRAFT
+        and request.get("original_is_draft") is False
+        and read is not None
+        and read.ok
+        and read.complete
+        and read.is_draft is True
+        and _is_int(read.transitions)
+        and _is_int(baseline)
+        and read.transitions - baseline == guard.get("run_toggles", 0)
+    )
+
+
 def _reconcile(guard: dict, read: GuardRead | None, pending: list) -> GuardDecision:
     """Resume row 3: settle the last unsettled request from the live state."""
     request = pending[-1]
+    if _created_draft_confirmed(guard, request, read):
+        return GuardDecision(
+            GuardAction.RECONCILE,
+            "created_draft_confirmed",
+            cause=PURPOSE_CREATED_DRAFT,
+        )
     if (
         read is None
         or classify_toggles(guard, read) in ("unreadable", "foreign")
diff --git a/src/superclaude/pr_submit/run_log.py b/src/superclaude/pr_submit/run_log.py
index 7d5517970..b635bef33 100644
--- a/src/superclaude/pr_submit/run_log.py
+++ b/src/superclaude/pr_submit/run_log.py
@@ -205,7 +205,9 @@ class RunLog:
           over the events, or ``None`` when the log holds no guard record. It is a
           plain dict (``phase``, ``phase_before_request``, ``cycle_id``,
           ``original_is_draft``, ``baseline``, ``run_toggles``, ``unsettled``,
-          ``failed_mutations``, ``owned_draft``, ``disabled_cause``).
+          ``failed_mutations``, ``owned_draft``, ``disabled_cause``,
+          ``release_cause``, ``run_owned``, ``redraft_pending``, ``ready_calls``,
+          ``progress_since_ready``, ``expected_head``).
 
         A log without ``kind`` fields, conflict-cycle events or guard events
         rebuilds every pre-existing key exactly as before, with the four #305 keys
diff --git a/tests/pr_submit/test_merge_guard.py b/tests/pr_submit/test_merge_guard.py
index daac1c992..a9791997f 100644
--- a/tests/pr_submit/test_merge_guard.py
+++ b/tests/pr_submit/test_merge_guard.py
@@ -21,7 +21,16 @@ def _key(cycle: str, to: str, attempt: int = 1) -> str:
     return f"guard:r1:{cycle}:{to}:a{attempt}"
 
 
-def req(to, *, cycle="fix-1", attempt=1, baseline=None, original=None):
+def req(
+    to,
+    *,
+    cycle="fix-1",
+    attempt=1,
+    baseline=None,
+    original=None,
+    purpose=None,
+    expected_head=None,
+):
     event = {
         "event_type": "draft_guard_requested",
         "run_id": "r1",
@@ -33,6 +42,10 @@ def req(to, *, cycle="fix-1", attempt=1, baseline=None, original=None):
         event["timeline_baseline"] = baseline
     if original is not None:
         event["original_is_draft"] = original
+    if purpose is not None:
+        event["purpose"] = purpose
+    if expected_head is not None:
+        event["expected_head"] = expected_head
     return event
 
 
@@ -470,9 +483,190 @@ def test_fold_state_is_plain_data():
         "failed_mutations",
         "owned_draft",
         "disabled_cause",
+        "release_cause",
+        "run_owned",
+        "redraft_pending",
+        "ready_calls",
+        "progress_since_ready",
+        "expected_head",
     }
 
 
+# --- whole-run guard fold fields ------------------------------------------------
+
+HEAD1 = "1" * 40
+HEAD2 = "2" * 40
+HEAD3 = "3" * 40
+
+
+def created_run(head=HEAD1):
+    """A run that created its PR as a draft: ownership request and settle, cycle `run`."""
+    return [
+        req(
+            "draft",
+            cycle=mg.RUN_CYCLE,
+            baseline=0,
+            original=False,
+            purpose=mg.PURPOSE_CREATED_DRAFT,
+            expected_head=head,
+        ),
+        settled("draft", "confirmed", cycle=mg.RUN_CYCLE, cause="created_draft"),
+    ]
+
+
+def final_ready(*, attempt=1, changed=True, cause=None, purpose=mg.PURPOSE_FINAL):
+    return [
+        req("ready", cycle=mg.RUN_CYCLE, attempt=attempt, purpose=purpose),
+        settled(
+            "ready",
+            "confirmed",
+            cycle=mg.RUN_CYCLE,
+            attempt=attempt,
+            changed=changed,
+            cause=cause,
+        ),
+    ]
+
+
+def test_the_run_cycle_is_reserved_and_never_minted():
+    assert mg.RUN_CYCLE == "run"
+    for kind in ("run", "sync", "conflict", "fix-1"):
+        with pytest.raises(ValueError):
+            mg.fix_cycle_id(kind, 1)
+    assert not conflicts.is_conflict_cycle(mg.RUN_CYCLE)
+    assert mg.GuardAction.POST_READY_WINDOW.value == "post_ready_window"
+    assert mg.POST_READY_OUTCOMES == (
+        "clean",
+        "findings_fixable",
+        "findings_capped",
+        "pending",
+        "head_moved",
+        "auto_merge_armed",
+    )
+
+
+def test_a_created_draft_folds_to_held_and_owned_with_the_expected_head():
+    state = mg.fold_draft_guard(created_run())
+    assert state["phase"] == "held"
+    assert state["owned_draft"] is True
+    assert state["run_owned"] is True
+    assert state["expected_head"] == HEAD1
+    assert state["cycle_id"] == mg.RUN_CYCLE
+    assert (state["ready_calls"], state["release_cause"]) == (0, None)
+    assert state["redraft_pending"] is False
+
+
+def test_the_final_ready_reads_its_cause_from_the_request_purpose():
+    state = mg.fold_draft_guard(created_run() + final_ready(cause="resume_reconciled"))
+    assert state["phase"] == "released"
+    assert state["release_cause"] == "final"  # the settle's own cause is not read
+    assert state["ready_calls"] == 1
+    assert state["progress_since_ready"] is False
+    assert state["owned_draft"] is False and state["run_owned"] is True
+
+
+def test_a_ready_without_a_request_purpose_takes_the_settle_cause():
+    events = created_run() + final_ready(purpose=None, cause="pushed")
+    assert mg.fold_draft_guard(events)["release_cause"] == "pushed"
+
+
+def test_a_ready_settle_that_changed_nothing_is_not_a_ready_call():
+    events = created_run() + final_ready(changed=False)
+    assert mg.fold_draft_guard(events)["ready_calls"] == 0
+
+
+def test_a_failed_ready_that_landed_is_one_call_after_its_retry():
+    events = created_run() + [
+        req("ready", cycle="run", purpose="final"),
+        settled("ready", "failed", cycle="run"),
+        req("ready", cycle="run", attempt=2, purpose="final"),
+        settled("ready", "confirmed", cycle="run", attempt=2, changed=False),
+    ]
+    state = mg.fold_draft_guard(events)
+    assert (state["ready_calls"], state["failed_mutations"]) == (1, 0)
+    assert state["release_cause"] == "final"
+
+
+def test_expected_head_follows_every_completed_push_and_ignores_a_blank_target():
+    events = created_run() + [
+        push_completed("fix-1", target_sha=HEAD2),
+        push_completed("sync-1", kind="sync", target_sha=HEAD3),
+    ]
+    assert mg.fold_draft_guard(events)["expected_head"] == HEAD3
+    no_target = created_run() + [
+        push_completed("fix-1"),
+        push_completed("fix-2", target_sha=""),
+        push_completed("fix-3", target_sha=None),
+    ]
+    assert mg.fold_draft_guard(no_target)["expected_head"] == HEAD1
+
+
+def test_an_upgraded_guard_without_an_expected_head_stays_unknown():
+    events = [
+        req("draft", baseline=2, original=False),
+        settled("draft", "confirmed", changed=True),
+        push_completed("fix-1"),
+    ]
+    assert mg.fold_draft_guard(events)["expected_head"] is None
+
+
+def test_progress_since_ready_ignores_sync_pushes_and_defaults_kind_to_fix():
+    ready = created_run() + final_ready()
+    assert mg.fold_draft_guard(ready)["progress_since_ready"] is False
+    after_sync = ready + [push_completed("sync-1", kind="sync", target_sha=HEAD2)]
+    assert mg.fold_draft_guard(after_sync)["progress_since_ready"] is False
+    after_fix = ready + [push_completed("fix-1", target_sha=HEAD2)]
+    assert mg.fold_draft_guard(after_fix)["progress_since_ready"] is True
+    after_ci = ready + [push_completed("ci-1", kind="ci", target_sha=HEAD2)]
+    assert mg.fold_draft_guard(after_ci)["progress_since_ready"] is True
+    second = after_fix + final_ready(attempt=2)
+    state = mg.fold_draft_guard(second)
+    assert (state["ready_calls"], state["progress_since_ready"]) == (2, False)
+
+
+def test_run_owned_is_set_by_a_confirmed_draft_and_cleared_by_a_skip():
+    owned = mg.fold_draft_guard(created_run())
+    assert owned["run_owned"] is True
+    overridden = mg.fold_draft_guard(
+        created_run()
+        + [settled("ready", "skipped", cause="user_override", with_key=False)]
+    )
+    assert (overridden["run_owned"], overridden["phase"]) == (False, "disabled")
+    # A not_applied skip of a later request leaves the earlier ownership alone.
+    later = mg.fold_draft_guard(
+        created_run()
+        + [req("ready", cycle="run", purpose="final")]
+        + [settled("ready", "skipped", cause="not_applied", cycle="run")]
+    )
+    assert later["run_owned"] is True and later["phase"] == "held"
+
+
+def test_a_failed_redraft_after_a_final_ready_sets_redraft_pending_until_it_lands():
+    ready = created_run() + final_ready()
+    failed = ready + [
+        req("draft", cycle="run", attempt=2, purpose=mg.PURPOSE_POST_READY),
+        settled("draft", "failed", cycle="run", attempt=2),
+    ]
+    state = mg.fold_draft_guard(failed)
+    assert state["redraft_pending"] is True and state["phase"] == "release_pending"
+    assert mg.guard_status(state, "draft", 3) == "unavailable"
+    landed = failed + [
+        req("draft", cycle="run", attempt=3, purpose=mg.PURPOSE_POST_READY),
+        settled("draft", "confirmed", cycle="run", attempt=3, changed=True),
+    ]
+    state = mg.fold_draft_guard(landed)
+    assert (state["redraft_pending"], state["phase"]) == (False, "held")
+    assert state["release_cause"] == "final"  # kept: only a later ready replaces it
+
+
+def test_a_failed_draft_before_any_final_ready_does_not_set_redraft_pending():
+    events = created_run() + [
+        req("draft", cycle="run", attempt=2),
+        settled("draft", "failed", cycle="run", attempt=2),
+    ]
+    assert mg.fold_draft_guard(events)["redraft_pending"] is False
+
+
 # --- guard_status ---------------------------------------------------------------
 
 
@@ -483,7 +677,9 @@ def _guard(phase, owned=False, cause=None):
 STATUS_CASES = [
     (None, "off", 3, "off"),
     (None, "draft", 2, "off"),
-    (None, "draft", 3, "released"),
+    (None, "draft", 3, "unavailable"),
+    (None, "draft", 4, "unavailable"),
+    (None, "off", 4, "off"),
     (_guard("held", True), "draft", 3, "held"),
     (_guard("held", True), "off", 3, "held"),
     (_guard("engage_pending", True), "draft", 3, "held"),
@@ -507,6 +703,8 @@ def test_failed_engage_reports_unavailable():
         [req("draft", baseline=1, original=False), settled("draft", "failed")]
     )
     assert mg.guard_status(state, "draft", 3) == "unavailable"
+    # A run that never engaged has no record at all and reports the same.
+    assert mg.guard_status(mg.fold_draft_guard([]), "draft", 3) == "unavailable"
 
 
 # --- pending_requests and held_cycle_published ----------------------------------
@@ -773,10 +971,60 @@ def test_engage_row_6_hold_when_ownership_unproven():
     )
 
 
+def test_engage_row_6_hold_when_a_failed_redraft_is_pending():
+    state = guard(
+        "release_pending",
+        owned_draft=False,
+        run_owned=True,
+        redraft_pending=True,
+        release_cause="final",
+    )
+    check(engage(guard=state), A.HOLD, "redraft_pending")
+    # Without the redraft flag, or without run ownership, the old reason stands.
+    no_flag = guard("release_pending", owned_draft=False, run_owned=True)
+    check(engage(guard=no_flag), A.HOLD, "ownership_unproven")
+    not_run_owned = guard("release_pending", owned_draft=False, redraft_pending=True)
+    check(engage(guard=not_run_owned), A.HOLD, "ownership_unproven")
+    # An owned draft with a pending release still retries (row 5 wins).
+    owned = guard("release_pending", run_owned=True, redraft_pending=True)
+    check(engage(guard=owned), A.RETRY_RELEASE, "release_pending")
+
+
+def test_engage_row_6a_a_finalized_guard_is_never_engaged_again():
+    state = guard("released", release_cause="final", owned_draft=False)
+    for caller in ("run", "fix-1", "ci-1"):
+        check(engage(guard=state, cycle_id=caller), A.NOOP, "finalized")
+    # A release by an older per-cycle rule still engages the next cycle.
+    old = guard("released", release_cause="pushed", run_toggles=2, owned_draft=False)
+    check(
+        engage(guard=old, cycle_id="fix-2", read=rd(transitions=4, is_draft=False)),
+        A.ENGAGE,
+        "engage",
+    )
+
+
 def test_engage_row_7_already_held():
     check(engage(guard=guard("held")), A.NOOP, "already_held")
 
 
+@pytest.mark.parametrize("caller", ["run", "fix-1", "ci-1"])
+def test_engage_row_7_a_guard_held_under_run_never_rebinds(caller):
+    check(
+        engage(guard=guard("held", cycle_id=mg.RUN_CYCLE), cycle_id=caller),
+        A.NOOP,
+        "already_held",
+    )
+
+
+@pytest.mark.parametrize("held", ["fix-1", "ci-2"])
+def test_engage_row_7_a_guard_held_under_another_id_still_rebinds(held):
+    check(
+        engage(guard=guard("held", cycle_id=held), cycle_id="run"),
+        A.REBIND,
+        "cycle_rebound",
+    )
+
+
 @pytest.mark.parametrize(
     "read", [rd(complete=False, is_draft=False), rd(transitions=None, is_draft=False)]
 )
@@ -1035,6 +1283,74 @@ def test_resume_row_3_reconcile_reasons(state, to, read, reason, cause):
     )
 
 
+CREATED_PENDING = guard(
+    "engage_pending",
+    cycle_id=mg.RUN_CYCLE,
+    baseline=0,
+    run_toggles=0,
+    unsettled=1,
+    owned_draft=False,
+)
+
+
+def created_draft_request(**fields):
+    request = req(
+        "draft",
+        cycle=mg.RUN_CYCLE,
+        baseline=0,
+        original=False,
+        purpose=mg.PURPOSE_CREATED_DRAFT,
+        expected_head=H,
+    )
+    request.update(fields)
+    return request
+
+
+def test_reconcile_a_dangling_created_draft_request_is_confirmed_unchanged():
+    check(
+        resume(
+            guard=CREATED_PENDING,
+            pending=[created_draft_request()],
+            read=rd(is_draft=True, transitions=0),
+        ),
+        A.RECONCILE,
+        "created_draft_confirmed",
+        cause="created_draft",
+    )
+
+
+@pytest.mark.parametrize(
+    ("request_fields", "read"),
+    [
+        ({"original_is_draft": True}, rd(is_draft=True, transitions=0)),
+        ({"purpose": "other"}, rd(is_draft=True, transitions=1)),
+        ({}, rd(is_draft=True, transitions=1)),
+        ({}, rd(is_draft=False, transitions=1)),
+        ({}, rd(is_draft=True, transitions=None)),
+        ({}, rd(is_draft=True, transitions=0, complete=False)),
+        ({}, rd(ok=False, state=None)),
+    ],
+)
+def test_reconcile_a_created_draft_request_falls_through_when_the_read_does_not_fit(
+    request_fields, read
+):
+    decision = resume(
+        guard=CREATED_PENDING,
+        pending=[created_draft_request(**request_fields)],
+        read=read,
+    )
+    assert decision.action == A.RECONCILE
+    assert decision.reason != "created_draft_confirmed"
+    assert decision.reason in {"ambiguous", "not_applied", "resume_reconciled"}
+
+
+def test_reconcile_created_draft_with_no_read_is_ambiguous():
+    decision = resume(
+        guard=CREATED_PENDING, pending=[created_draft_request()], read=None
+    )
+    check(decision, A.RECONCILE, "ambiguous")
+
+
 def test_resume_row_4_release_after_a_landed_recovered_push():
     check(resume(dangling_branch="landed"), A.RELEASE, "pushed", cause="pushed")
     check(
diff --git a/tests/pr_submit/test_merge_guard_protocol.py b/tests/pr_submit/test_merge_guard_protocol.py
index 23c547b8c..dea6c5457 100644
--- a/tests/pr_submit/test_merge_guard_protocol.py
+++ b/tests/pr_submit/test_merge_guard_protocol.py
@@ -337,11 +337,12 @@ def test_only_a_failed_or_incomplete_read_halts_at_engage():
 
 def test_a_draft_guard_unavailable_halt_reports_unavailable():
     """With no request appended (the engage read failed) the folded state is empty and
-    `guard_status` says `released`, so the ref states the halt reports `unavailable`."""
+    `guard_status` says `unavailable` too, in agreement with the halt reason the ref
+    states."""
     report = _section("Exit report")
     assert "reason `draft_guard_unavailable` reports `unavailable`" in report
     assert "whatever `guard_status` returns" in report
-    assert mg.guard_status(None, mg.GuardMode.DRAFT, 3) == "released"
+    assert mg.guard_status(None, mg.GuardMode.DRAFT, 3) == "unavailable"
 
 
 # --- the SKILL.md wiring (Wave 0 hook, flag row, output row, wave line) ----------
diff --git a/tests/pr_submit/test_merge_guard_scenarios.py b/tests/pr_submit/test_merge_guard_scenarios.py
index 05b0f084d..b9e3efb4c 100644
--- a/tests/pr_submit/test_merge_guard_scenarios.py
+++ b/tests/pr_submit/test_merge_guard_scenarios.py
@@ -630,7 +630,7 @@ def test_guard_engage_failure_blocks_edits(fake_gh, tmp_path):
     unread.edit("fix-1")
     assert unread.types() == ["terminal_halted"]
     assert unread.guard() is None
-    assert mg.guard_status(unread.guard(), unread.mode, unread.ordinal) == "released"
+    assert mg.guard_status(unread.guard(), unread.mode, unread.ordinal) == "unavailable"
     assert unread.status() == "unavailable"
     fake_gh.flag("fail_view", False)
 
@@ -951,7 +951,7 @@ def test_guard_script_contract_scoping_and_legacy_fold(fake_gh, tmp_path):
         legacy.append({"event_type": event_type, "run_id": "old", "cycle_id": "c1"})
     assert legacy.rebuild_state()["draft_guard"] is None
     assert mg.fold_draft_guard(legacy.read_events()) is None
-    assert mg.guard_status(None, mg.GuardMode.DRAFT, 3) == "released"
+    assert mg.guard_status(None, mg.GuardMode.DRAFT, 3) == "unavailable"
     assert mg.guard_status(None, mg.GuardMode.DRAFT, 2) == "off"
     # A new log folds the same way through RunLog and through the pure fold.
     new = Guarded(tmp_path, fake_gh, name="new")

Codegraph context
index_state: fresh  checked_at: 2026-12-12T01:42:30Z  worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-1047  projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-1047
call codegraph only when index_state: fresh, never to widen scope
Q2b dependents (not in the diff), codegraph rows are leads confirmed by Grep:
- guard_status (changed): callers outside the touched set: `src/superclaude/pr_submit/__init__.py` re-export (import only); test callers all in the touched test files.
- fold_draft_guard (changed): `src/superclaude/pr_submit/run_log.py:361` (`state["draft_guard"] = fold_draft_guard(events)`), shown/total 20/31, rest are tests in the touched files; its docstring list in run_log.py is in the diff.
- engage_decision (changed): `src/superclaude/pr_submit/__init__.py` re-export; tests only.
- Not reached by Task 1 on purpose: `release_decision` and `resume_decision` (unchanged by this task), the SKILL.md and refs prose (Tasks 8 to 10).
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
