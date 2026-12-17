4c8fee0a16a0c4c51ed34f5a0c33f45801f3880d
Review one task for spec compliance.

Task brief: ## Task 2: Add the final release, checkpoint and post-ready decisions to merge_guard.py

Depends on: Task 1

Edit `src/superclaude/pr_submit/merge_guard.py` and `tests/pr_submit/test_merge_guard.py`. Source sections 4.3, 4.4 and 4.5.

Add the frozen dataclass `FinalEvidence` with the ten fields of source section 4.3, each defaulting to `None` (`reviews_unanswered`, `rereview_pending`, `threads_blocking`, `threads_unanswered`, `pushes_unconfirmed`, `security_review`, `ci_green_sha`, `ci_vacuous`, `final_head_reviewed`, `unverified_medium_plus_count`; the last two are disclosure only and never gate).

Add `final_release_decision(*, mode, ordinal, guard, read, evidence)`: no cycle id, `_inert(mode, ordinal, RUN_CYCLE)`, and the 16 ordered rows of source section 4.3 (first match wins; reasons exactly as written there and returned from literal strings: `finalized`, `off`, `not_held`, `guard_unsettled`, `ownership_unproven`, `read_failed`, `pr_not_open`, `timeline_unreadable`, `user_override`, `auto_merge_armed`, `reviews_unanswered_unknown`, `rereview_pending_unknown`, `threads_blocking_unknown`, `threads_unanswered_unknown`, `pushes_unconfirmed_unknown`, `security_review_unknown`, `expected_head_unknown`, `ci_green_sha_unknown`, `push_unconfirmed`, `redraft_without_progress`, `review_pending`, `rereview_pending`, `threads_blocking`, `threads_unanswered`, `head_mismatch`, and `RELEASE` with cause `final`). The required facts are exactly the six facts of row 9 of source section 4.3, `guard["expected_head"]`, and CI (`ci_green_sha` is `None` and `ci_vacuous` is not true). It takes no round or cap input. `GuardAction.RELEASE` is returned from this one function, apart from the old `release_decision`, which stays until Task 11.

Add `checkpoint_decision(*, mode, ordinal, guard, read)` with the 7 rows of source section 4.4; it returns only `NOOP`, `HOLD`, `SKIP_USER_OVERRIDE` or `HALT_PR_NOT_OPEN`, and never `NOOP` for a guard in phase `engage_pending` or with an unsettled request.

Add `post_ready_outcome(*, auto_merge_armed, head_moved, findings, rounds_left, pending)` (any `None` input gives `pending`; precedence auto_merge_armed, head_moved, findings fixable or capped by `rounds_left`, pending, clean) and `post_ready_decision(*, guard, read, outcome)` with the 10 rows of source section 4.5 (an outcome other than `clean`, including an unknown string, ends in `ENGAGE` with reason `post_ready_<outcome>` and cause `post_ready`; `failed_mutations >= 2` gives `HOLD redraft_failed`).

Add tests, one per condition line of the three decision tables (20 for final release, 8 for checkpoint, 10 for post-ready; each count is the number of condition lines), plus: each required fact set to `None` in turn giving its `_unknown` reason; each failing value in turn; the `ci_green_sha` corners (empty, different from the expected head, `ci_vacuous` true with no SHA); a CI payload whose head differs from the wait SHA and one with no required list both reach the core as `ci_green_sha` `None` (the derivation itself is tested in Task 5); `ci_vacuous` `None` with a valid `ci_green_sha` releasing; each disclosure field set to `None` with everything else clean making a release; a clean run at the highest round count releasing; a parameterized `post_ready_outcome` test group (overlapping true inputs for each adjacent pair of the five priorities, both `rounds_left` branches (fixable and capped), clean, pending, and each input set to `None`); a second release with no non-sync push since the last ready holding `redraft_without_progress`; the security stream `pending` and `unobservable` holding; and a test that reads the module source and asserts that `GuardAction.RELEASE` is returned only from `final_release_decision` and the old `release_decision`.

Covers: REQ-1047002, REQ-1047004, REQ-1047006, REQ-1047007

Acceptance criteria:
- T2.AC1: `uv run pytest tests/pr_submit/test_merge_guard.py -v` passes with the new rows and the unchanged purity tests.
- T2.AC2: `final_release_decision` returns `RELEASE` only when the read is an open, owned, unchanged draft with no foreign toggle, no armed auto-merge, every required fact present and clean, `read.head_sha == guard["expected_head"]` and the CI proof equal to that head (or `ci_vacuous` true); every other input returns the HOLD, SKIP, HALT or NOOP of its row.
- T2.AC3: A guard with no `expected_head` holds with `expected_head_unknown`, and a disclosure field set to `None` with all else clean makes a release.
- T2.AC4: `checkpoint_decision` never returns `GuardAction.RELEASE`, and returns `HOLD guard_unsettled` for phase `engage_pending`.
- T2.AC5: `post_ready_outcome` returns `pending` when any input is `None`; a parameterized test group (overlapping true inputs for each adjacent pair of the five priorities, both `rounds_left` branches, clean, pending) fails when any two adjacent priorities are swapped in the function; `post_ready_decision` returns `NOOP clean` for a clean outcome and never returns `RELEASE`.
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
Start sha: 4c8fee0a16a0c4c51ed34f5a0c33f45801f3880d
Diff against the start snapshot: diff --git a/.dev/tasks/to-do/TASK-WF-designSpecR1-20261212-013003/artifacts/t2-lint.log b/.dev/tasks/to-do/TASK-WF-designSpecR1-20261212-013003/artifacts/t2-lint.log
new file mode 100644
index 000000000..4d367826b
--- /dev/null
+++ b/.dev/tasks/to-do/TASK-WF-designSpecR1-20261212-013003/artifacts/t2-lint.log
@@ -0,0 +1,2 @@
+All checks passed!
+71 files already formatted
diff --git a/.dev/tasks/to-do/TASK-WF-designSpecR1-20261212-013003/artifacts/t2-tests.log b/.dev/tasks/to-do/TASK-WF-designSpecR1-20261212-013003/artifacts/t2-tests.log
new file mode 100644
index 000000000..0b8be9cd6
--- /dev/null
+++ b/.dev/tasks/to-do/TASK-WF-designSpecR1-20261212-013003/artifacts/t2-tests.log
@@ -0,0 +1,5 @@
+........................................................................ [ 96%]
+........................................................................ [ 98%]
+..............................................                           [100%]
+
+======================= 3626 passed, 1 skipped in 54.57s =======================
diff --git a/src/superclaude/pr_submit/merge_guard.py b/src/superclaude/pr_submit/merge_guard.py
index c6f190b53..995d520f3 100644
--- a/src/superclaude/pr_submit/merge_guard.py
+++ b/src/superclaude/pr_submit/merge_guard.py
@@ -583,6 +583,185 @@ def release_decision(
     return GuardDecision(GuardAction.HOLD, reason)  # row 9
 
 
+@dataclass(frozen=True)
+class FinalEvidence:
+    """The facts the skill computes for the one final release decision.
+
+    ``None`` means unknown, and an unknown required fact holds the release. The last
+    two fields are disclosure only: they are printed in the exit report and never
+    gate anything.
+    """
+
+    reviews_unanswered: int | None = None  # started reviews with no attributed answer
+    rereview_pending: bool | None = None
+    threads_blocking: int | None = None  # fix-routed bot threads not resolved
+    threads_unanswered: int | None = None  # bot threads with no disposition reply
+    pushes_unconfirmed: int | None = None  # initiated pushes with no completed record
+    security_review: str | None = None  # answered | pending | unobservable | absent
+    ci_green_sha: str | None = None  # the head the CI wait proved green
+    ci_vacuous: bool | None = None  # proven repository without CI workflows
+    final_head_reviewed: bool | None = None  # disclosure only
+    unverified_medium_plus_count: int | None = None  # disclosure only
+
+
+def _read_gate(guard: dict | None, read: GuardRead) -> GuardDecision | None:
+    """The read, open-state and foreign-toggle rows shared by the whole-run decisions."""
+    if not read.ok:
+        return GuardDecision(GuardAction.HOLD, "read_failed")
+    if read.state != "OPEN":
+        return GuardDecision(GuardAction.HALT_PR_NOT_OPEN, "pr_not_open")
+    verdict = classify_toggles(guard, read)
+    if verdict == "unreadable":
+        return GuardDecision(GuardAction.HOLD, "timeline_unreadable")
+    if verdict == "foreign":
+        return GuardDecision(
+            GuardAction.SKIP_USER_OVERRIDE, "user_override", cause="user_override"
+        )
+    return None
+
+
+_REQUIRED_FACTS = (
+    "reviews_unanswered",
+    "rereview_pending",
+    "threads_blocking",
+    "threads_unanswered",
+    "pushes_unconfirmed",
+    "security_review",
+)
+
+
+def final_release_decision(
+    *,
+    mode: object,
+    ordinal: object,
+    guard: dict | None,
+    read: GuardRead,
+    evidence: FinalEvidence,
+) -> GuardDecision:
+    """Decide the one final ready call of a guarded run: first matching row wins.
+
+    This is the only function that returns ``GuardAction.RELEASE``. It takes no
+    cycle id and no round or cap input: a run that is clean at the last round
+    releases, and a run that halts at the cap never reaches it. A required fact that
+    is unknown (``None``) holds with ``<field>_unknown``.
+    """
+    inert = _inert(mode, ordinal, RUN_CYCLE)
+    if inert:  # row 1
+        return GuardDecision(GuardAction.NOOP, inert)
+    phase = _phase(guard)
+    if phase == Phase.RELEASED.value:  # row 2
+        return GuardDecision(GuardAction.NOOP, "finalized")
+    if phase == Phase.DISABLED.value:
+        return GuardDecision(GuardAction.NOOP, "off")
+    if phase == Phase.ENGAGE_PENDING.value or (guard or {}).get("unsettled", 0) > 0:
+        return GuardDecision(GuardAction.HOLD, "guard_unsettled")
+    if phase not in (Phase.HELD.value, Phase.RELEASE_PENDING.value):
+        return GuardDecision(GuardAction.NOOP, "not_held")
+    if guard.get("owned_draft") is not True:  # row 3
+        return GuardDecision(GuardAction.HOLD, "ownership_unproven")
+    gated = _read_gate(guard, read)  # rows 4 to 7
+    if gated:
+        return gated
+    if read.auto_merge_armed:  # row 8
+        return GuardDecision(GuardAction.HOLD, "auto_merge_armed")
+    for name in _REQUIRED_FACTS:  # row 9
+        if getattr(evidence, name) is None:
+            return GuardDecision(GuardAction.HOLD, f"{name}_unknown")
+    expected = guard.get("expected_head")
+    if expected is None:
+        return GuardDecision(GuardAction.HOLD, "expected_head_unknown")
+    vacuous = evidence.ci_vacuous is True
+    if evidence.ci_green_sha is None and not vacuous:
+        return GuardDecision(GuardAction.HOLD, "ci_green_sha_unknown")
+    if evidence.pushes_unconfirmed > 0:  # row 10
+        return GuardDecision(GuardAction.HOLD, "push_unconfirmed")
+    if guard.get("ready_calls", 0) >= 1 and not guard.get("progress_since_ready"):
+        return GuardDecision(GuardAction.HOLD, "redraft_without_progress")
+    if evidence.reviews_unanswered > 0:  # row 11
+        return GuardDecision(GuardAction.HOLD, "review_pending")
+    if evidence.security_review in ("pending", "unobservable"):
+        return GuardDecision(
+            GuardAction.HOLD,
+            "review_pending",
+            notes=(f"security_review_{evidence.security_review}",),
+        )
+    if evidence.rereview_pending:  # row 12
+        return GuardDecision(GuardAction.HOLD, "rereview_pending")
+    if evidence.threads_blocking > 0:  # row 13
+        return GuardDecision(GuardAction.HOLD, "threads_blocking")
+    if evidence.threads_unanswered > 0:  # row 14
+        return GuardDecision(GuardAction.HOLD, "threads_unanswered")
+    if read.head_sha != expected or (
+        not vacuous and evidence.ci_green_sha != expected
+    ):  # row 15
+        return GuardDecision(GuardAction.HOLD, "head_mismatch")
+    return GuardDecision(GuardAction.RELEASE, "final", cause=PURPOSE_FINAL)  # row 16
+
+
+def checkpoint_decision(
+    *, mode: object, ordinal: object, guard: dict | None, read: GuardRead
+) -> GuardDecision:
+    """Confirm the PR is still an open draft nobody else toggled; never releases."""
+    inert = _inert(mode, ordinal, RUN_CYCLE)
+    if inert:  # row 1
+        return GuardDecision(GuardAction.NOOP, inert)
+    phase = _phase(guard)
+    if not guard or phase in (Phase.RELEASED.value, Phase.DISABLED.value):  # row 2
+        return GuardDecision(GuardAction.NOOP, "not_held")
+    if phase == Phase.ENGAGE_PENDING.value or guard.get("unsettled", 0) > 0:
+        return GuardDecision(GuardAction.HOLD, "guard_unsettled")  # never NOOP
+    gated = _read_gate(guard, read)  # rows 3 to 6
+    if gated:
+        return gated
+    return GuardDecision(GuardAction.NOOP, "held_ok")  # row 7
+
+
+def post_ready_outcome(
+    *,
+    auto_merge_armed: object,
+    head_moved: object,
+    findings: object,
+    rounds_left: object,
+    pending: object,
+) -> str:
+    """Reduce the post-ready window facts to one outcome; an unknown fact is pending."""
+    facts = (auto_merge_armed, head_moved, findings, rounds_left, pending)
+    if any(fact is None for fact in facts):
+        return "pending"
+    if auto_merge_armed:
+        return "auto_merge_armed"
+    if head_moved:
+        return "head_moved"
+    if findings > 0:
+        return "findings_fixable" if rounds_left else "findings_capped"
+    if pending:
+        return "pending"
+    return "clean"
+
+
+def post_ready_decision(
+    *, guard: dict | None, read: GuardRead, outcome: object
+) -> GuardDecision:
+    """Decide what a non-clean post-ready outcome does: an owned re-draft, else report."""
+    if outcome == "clean":  # row 1
+        return GuardDecision(GuardAction.NOOP, "clean")
+    state = guard or {}
+    if state.get("release_cause") != PURPOSE_FINAL:  # row 2
+        return GuardDecision(GuardAction.NOOP, "not_final")
+    if not state.get("run_owned"):  # row 3
+        return GuardDecision(GuardAction.NOOP, "not_owned")
+    gated = _read_gate(guard, read)  # rows 4 to 7
+    if gated:
+        return gated
+    if read.is_draft is True:  # row 8
+        return GuardDecision(GuardAction.NOOP, "already_draft")
+    if state.get("failed_mutations", 0) >= 2:  # row 9
+        return GuardDecision(GuardAction.HOLD, "redraft_failed")
+    return GuardDecision(  # row 10
+        GuardAction.ENGAGE, f"post_ready_{outcome}", cause=PURPOSE_POST_READY
+    )
+
+
 def _created_draft_confirmed(
     guard: dict, request: dict, read: GuardRead | None
 ) -> bool:
diff --git a/tests/pr_submit/test_merge_guard.py b/tests/pr_submit/test_merge_guard.py
index a9791997f..3af772037 100644
--- a/tests/pr_submit/test_merge_guard.py
+++ b/tests/pr_submit/test_merge_guard.py
@@ -1182,6 +1182,615 @@ def test_disabled_guard_never_engages_or_releases():
     assert release(guard=state).action == A.NOOP
 
 
+# --- final_release_decision -----------------------------------------------------
+
+REQUIRED_FACTS = (
+    "reviews_unanswered",
+    "rereview_pending",
+    "threads_blocking",
+    "threads_unanswered",
+    "pushes_unconfirmed",
+    "security_review",
+)
+
+
+def run_guard(phase="held", **overrides):
+    """A guard held under the reserved run cycle, as a created PR folds."""
+    fields = {
+        "cycle_id": mg.RUN_CYCLE,
+        "run_owned": True,
+        "redraft_pending": False,
+        "release_cause": None,
+        "ready_calls": 0,
+        "progress_since_ready": False,
+        "expected_head": H,
+    }
+    fields.update(overrides)
+    return guard(phase, **fields)
+
+
+def clean_evidence(**overrides):
+    fields = {
+        "reviews_unanswered": 0,
+        "rereview_pending": False,
+        "threads_blocking": 0,
+        "threads_unanswered": 0,
+        "pushes_unconfirmed": 0,
+        "security_review": "absent",
+        "ci_green_sha": H,
+        "ci_vacuous": False,
+        "final_head_reviewed": True,
+        "unverified_medium_plus_count": 0,
+    }
+    fields.update(overrides)
+    return mg.FinalEvidence(**fields)
+
+
+def final(**overrides):
+    kwargs = {
+        "mode": "draft",
+        "ordinal": 3,
+        "guard": run_guard(),
+        "read": rd(),
+        "evidence": clean_evidence(),
+    }
+    kwargs.update(overrides)
+    return mg.final_release_decision(**kwargs)
+
+
+def test_final_evidence_defaults_to_unknown_and_is_frozen():
+    evidence = mg.FinalEvidence()
+    assert [getattr(evidence, name) for name in REQUIRED_FACTS] == [None] * 6
+    assert (evidence.ci_green_sha, evidence.ci_vacuous) == (None, None)
+    assert (evidence.final_head_reviewed, evidence.unverified_medium_plus_count) == (
+        None,
+        None,
+    )
+    with pytest.raises(AttributeError):
+        evidence.reviews_unanswered = 1
+
+
+# One test per condition line of the table in the design (20 lines, 16 rows).
+FINAL_ROW_CASES = {
+    "row_1_mode_off": ({"mode": "off"}, A.NOOP, "mode_off", None),
+    "row_1_ordinal": ({"ordinal": 2}, A.NOOP, "ordinal", None),
+    "row_2_released": (
+        {"guard": run_guard("released", owned_draft=False)},
+        A.NOOP,
+        "finalized",
+        None,
+    ),
+    "row_2_disabled": (
+        {"guard": run_guard("disabled", owned_draft=False)},
+        A.NOOP,
+        "off",
+        None,
+    ),
+    "row_2_engage_pending": (
+        {"guard": run_guard("engage_pending", unsettled=1)},
+        A.HOLD,
+        "guard_unsettled",
+        None,
+    ),
+    "row_2_unsettled_request": (
+        {"guard": run_guard("held", unsettled=1)},
+        A.HOLD,
+        "guard_unsettled",
+        None,
+    ),
+    "row_2_no_guard": ({"guard": None}, A.NOOP, "not_held", None),
+    "row_3_ownership_unproven": (
+        {"guard": run_guard(owned_draft=False)},
+        A.HOLD,
+        "ownership_unproven",
+        None,
+    ),
+    "row_4_read_failed": (
+        {"read": rd(ok=False, state=None)},
+        A.HOLD,
+        "read_failed",
+        None,
+    ),
+    "row_5_pr_not_open": (
+        {"read": rd(state="MERGED")},
+        A.HALT_PR_NOT_OPEN,
+        "pr_not_open",
+        None,
+    ),
+    "row_6_timeline_unreadable": (
+        {"read": rd(complete=False)},
+        A.HOLD,
+        "timeline_unreadable",
+        None,
+    ),
+    "row_7_foreign_toggle": (
+        {"read": rd(transitions=4)},
+        A.SKIP_USER_OVERRIDE,
+        "user_override",
+        "user_override",
+    ),
+    "row_8_auto_merge_armed": (
+        {"read": rd(auto_merge_armed=True)},
+        A.HOLD,
+        "auto_merge_armed",
+        None,
+    ),
+    "row_9_expected_head_unknown": (
+        {"guard": run_guard(expected_head=None)},
+        A.HOLD,
+        "expected_head_unknown",
+        None,
+    ),
+    "row_10_push_unconfirmed": (
+        {"evidence": clean_evidence(pushes_unconfirmed=1)},
+        A.HOLD,
+        "push_unconfirmed",
+        None,
+    ),
+    "row_10_redraft_without_progress": (
+        {"guard": run_guard(ready_calls=1, progress_since_ready=False)},
+        A.HOLD,
+        "redraft_without_progress",
+        None,
+    ),
+    "row_11_review_pending": (
+        {"evidence": clean_evidence(reviews_unanswered=1)},
+        A.HOLD,
+        "review_pending",
+        None,
+    ),
+    "row_12_rereview_pending": (
+        {"evidence": clean_evidence(rereview_pending=True)},
+        A.HOLD,
+        "rereview_pending",
+        None,
+    ),
+    "row_13_threads_blocking": (
+        {"evidence": clean_evidence(threads_blocking=2)},
+        A.HOLD,
+        "threads_blocking",
+        None,
+    ),
+    "row_14_threads_unanswered": (
+        {"evidence": clean_evidence(threads_unanswered=1)},
+        A.HOLD,
+        "threads_unanswered",
+        None,
+    ),
+    "row_15_head_moved": ({"read": rd(head_sha=T)}, A.HOLD, "head_mismatch", None),
+    "row_15_ci_proof_other_head": (
+        {"evidence": clean_evidence(ci_green_sha=T)},
+        A.HOLD,
+        "head_mismatch",
+        None,
+    ),
+    "row_16_release": ({}, A.RELEASE, "final", "final"),
+}
+
+
+@pytest.mark.parametrize("name", sorted(FINAL_ROW_CASES))
+def test_final_release_rows(name):
+    overrides, action, reason, cause = FINAL_ROW_CASES[name]
+    check(final(**overrides), action, reason, cause=cause)
+
+
+def test_final_release_row_9_every_unknown_required_fact_holds_with_its_reason():
+    for name in REQUIRED_FACTS:
+        decision = final(evidence=clean_evidence(**{name: None}))
+        check(decision, A.HOLD, f"{name}_unknown")
+    check(
+        final(evidence=clean_evidence(ci_green_sha=None, ci_vacuous=None)),
+        A.HOLD,
+        "ci_green_sha_unknown",
+    )
+    check(
+        final(evidence=clean_evidence(ci_green_sha=None, ci_vacuous=False)),
+        A.HOLD,
+        "ci_green_sha_unknown",
+    )
+
+
+def test_final_release_row_9_reports_the_first_unknown_in_the_documented_order():
+    everything_unknown = mg.FinalEvidence()
+    for position, name in enumerate(REQUIRED_FACTS):
+        known = {n: getattr(clean_evidence(), n) for n in REQUIRED_FACTS[:position]}
+        evidence = mg.FinalEvidence(**known)
+        check(final(evidence=evidence), A.HOLD, f"{name}_unknown")
+    check(final(evidence=everything_unknown), A.HOLD, "reviews_unanswered_unknown")
+    # expected_head comes after the six facts and before CI.
+    both = final(
+        guard=run_guard(expected_head=None),
+        evidence=clean_evidence(ci_green_sha=None),
+    )
+    check(both, A.HOLD, "expected_head_unknown")
+
+
+@pytest.mark.parametrize(
+    ("overrides", "reason"),
+    [
+        ({"reviews_unanswered": 3}, "review_pending"),
+        ({"security_review": "pending"}, "review_pending"),
+        ({"security_review": "unobservable"}, "review_pending"),
+        ({"rereview_pending": True}, "rereview_pending"),
+        ({"threads_blocking": 1}, "threads_blocking"),
+        ({"threads_unanswered": 4}, "threads_unanswered"),
+        ({"pushes_unconfirmed": 2}, "push_unconfirmed"),
+    ],
+)
+def test_final_release_each_failing_value_holds(overrides, reason):
+    decision = final(evidence=clean_evidence(**overrides))
+    assert (decision.action, decision.reason, decision.cause) == (A.HOLD, reason, None)
+
+
+def test_final_release_security_streams_note_their_value():
+    for value in ("pending", "unobservable"):
+        decision = final(evidence=clean_evidence(security_review=value))
+        assert decision.notes == (f"security_review_{value}",)
+    # An unanswered review is named without the security note.
+    both = final(
+        evidence=clean_evidence(reviews_unanswered=1, security_review="pending")
+    )
+    assert both.notes == ()
+    for value in ("answered", "absent"):
+        check(
+            final(evidence=clean_evidence(security_review=value)),
+            A.RELEASE,
+            "final",
+            cause="final",
+        )
+
+
+@pytest.mark.parametrize(
+    ("evidence", "expected_action", "reason"),
+    [
+        (clean_evidence(ci_green_sha=""), A.HOLD, "head_mismatch"),
+        (clean_evidence(ci_green_sha=T), A.HOLD, "head_mismatch"),
+        (clean_evidence(ci_green_sha=None, ci_vacuous=True), A.RELEASE, "final"),
+        (clean_evidence(ci_green_sha=T, ci_vacuous=True), A.RELEASE, "final"),
+        (clean_evidence(ci_green_sha=H, ci_vacuous=None), A.RELEASE, "final"),
+        (clean_evidence(ci_green_sha=H, ci_vacuous=False), A.RELEASE, "final"),
+    ],
+)
+def test_final_release_ci_proof_corners(evidence, expected_action, reason):
+    decision = final(evidence=evidence)
+    assert (decision.action, decision.reason) == (expected_action, reason)
+
+
+def test_final_release_ignores_the_two_disclosure_fields():
+    for fields in (
+        {"final_head_reviewed": None},
+        {"unverified_medium_plus_count": None},
+        {"final_head_reviewed": False, "unverified_medium_plus_count": 5},
+    ):
+        check(
+            final(evidence=clean_evidence(**fields)),
+            A.RELEASE,
+            "final",
+            cause="final",
+        )
+
+
+def test_final_release_has_no_round_input_so_a_clean_last_round_releases():
+    state = run_guard(round_counter=6, max_rounds=6)  # extra keys are never read
+    check(final(guard=state), A.RELEASE, "final", cause="final")
+
+
+def test_final_release_second_release_needs_progress_since_the_last_ready():
+    stuck = run_guard("held", ready_calls=1, progress_since_ready=False)
+    check(final(guard=stuck), A.HOLD, "redraft_without_progress")
+    moved = run_guard("held", ready_calls=1, progress_since_ready=True)
+    check(final(guard=moved), A.RELEASE, "final", cause="final")
+
+
+def test_final_release_retries_from_release_pending_when_owned():
+    state = run_guard("release_pending")
+    check(final(guard=state), A.RELEASE, "final", cause="final")
+
+
+# --- checkpoint_decision --------------------------------------------------------
+
+
+def checkpoint(**overrides):
+    kwargs = {"mode": "draft", "ordinal": 3, "guard": run_guard(), "read": rd()}
+    kwargs.update(overrides)
+    return mg.checkpoint_decision(**kwargs)
+
+
+CHECKPOINT_CASES = {
+    "row_1_mode_off": ({"mode": "off"}, A.NOOP, "mode_off", None),
+    "row_1_ordinal": ({"ordinal": 1}, A.NOOP, "ordinal", None),
+    "row_2_no_guard": ({"guard": None}, A.NOOP, "not_held", None),
+    "row_2_released": ({"guard": run_guard("released")}, A.NOOP, "not_held", None),
+    "row_2_disabled": ({"guard": run_guard("disabled")}, A.NOOP, "not_held", None),
+    "row_2_engage_pending": (
+        {"guard": run_guard("engage_pending", unsettled=1)},
+        A.HOLD,
+        "guard_unsettled",
+        None,
+    ),
+    "row_2_unsettled": (
+        {"guard": run_guard("held", unsettled=2)},
+        A.HOLD,
+        "guard_unsettled",
+        None,
+    ),
+    "row_3_read_failed": (
+        {"read": rd(ok=False, state=None)},
+        A.HOLD,
+        "read_failed",
+        None,
+    ),
+    "row_4_not_open": (
+        {"read": rd(state="CLOSED")},
+        A.HALT_PR_NOT_OPEN,
+        "pr_not_open",
+        None,
+    ),
+    "row_5_timeline_unreadable": (
+        {"read": rd(transitions=None)},
+        A.HOLD,
+        "timeline_unreadable",
+        None,
+    ),
+    "row_6_foreign": (
+        {"read": rd(transitions=5)},
+        A.SKIP_USER_OVERRIDE,
+        "user_override",
+        "user_override",
+    ),
+    "row_7_held_ok": ({}, A.NOOP, "held_ok", None),
+}
+
+
+@pytest.mark.parametrize("name", sorted(CHECKPOINT_CASES))
+def test_checkpoint_rows(name):
+    overrides, action, reason, cause = CHECKPOINT_CASES[name]
+    check(checkpoint(**overrides), action, reason, cause=cause)
+
+
+def test_checkpoint_never_releases_for_any_guard_or_read():
+    phases = ("engage_pending", "held", "release_pending", "released", "disabled")
+    reads = (
+        rd(),
+        rd(ok=False),
+        rd(state="MERGED"),
+        rd(transitions=9),
+        rd(is_draft=False),
+    )
+    for phase in phases:
+        for read in reads:
+            for state in (run_guard(phase), None):
+                decision = checkpoint(guard=state, read=read)
+                assert decision.action is not A.RELEASE
+                assert decision.action in {
+                    A.NOOP,
+                    A.HOLD,
+                    A.SKIP_USER_OVERRIDE,
+                    A.HALT_PR_NOT_OPEN,
+                }
+
+
+def test_checkpoint_never_answers_noop_for_an_unsettled_guard():
+    for phase in ("engage_pending", "held", "release_pending"):
+        decision = checkpoint(guard=run_guard(phase, unsettled=1))
+        check(decision, A.HOLD, "guard_unsettled")
+
+
+# --- post_ready_outcome and post_ready_decision ---------------------------------
+
+OUTCOME_FACTS = ("auto_merge_armed", "head_moved", "findings", "rounds_left", "pending")
+
+
+def outcome(**overrides):
+    facts = {
+        "auto_merge_armed": False,
+        "head_moved": False,
+        "findings": 0,
+        "rounds_left": True,
+        "pending": False,
+    }
+    facts.update(overrides)
+    return mg.post_ready_outcome(**facts)
+
+
+def test_post_ready_outcome_clean_and_each_single_fact():
+    assert outcome() == "clean"
+    assert outcome(auto_merge_armed=True) == "auto_merge_armed"
+    assert outcome(head_moved=True) == "head_moved"
+    assert outcome(findings=2) == "findings_fixable"
+    assert outcome(findings=2, rounds_left=False) == "findings_capped"
+    assert outcome(pending=True) == "pending"
+
+
+@pytest.mark.parametrize("name", OUTCOME_FACTS)
+def test_post_ready_outcome_any_unknown_input_is_pending(name):
+    assert outcome(**{name: None}) == "pending"
+    if name != "auto_merge_armed":
+        # An unknown input outranks even a known top-priority fact.
+        assert outcome(**{name: None, "auto_merge_armed": True}) == "pending"
+
+
+# The five priorities in order; a higher one wins over every lower one that is also true.
+PRIORITY_FACTS = [
+    ({"auto_merge_armed": True}, "auto_merge_armed"),
+    ({"head_moved": True}, "head_moved"),
+    ({"findings": 3}, "findings_fixable"),
+    ({"pending": True}, "pending"),
+]
+
+
+@pytest.mark.parametrize("rounds_left", [True, False])
+@pytest.mark.parametrize("high", range(len(PRIORITY_FACTS) - 1))
+def test_post_ready_outcome_precedence_holds_for_each_adjacent_pair(high, rounds_left):
+    """Swapping two adjacent priorities in the function makes one of these fail."""
+    for low in range(high + 1, len(PRIORITY_FACTS)):
+        facts = {"rounds_left": rounds_left}
+        facts.update(PRIORITY_FACTS[high][0])
+        facts.update(PRIORITY_FACTS[low][0])
+        expected = PRIORITY_FACTS[high][1]
+        if expected == "findings_fixable" and not rounds_left:
+            expected = "findings_capped"
+        assert outcome(**facts) == expected, (high, low, rounds_left)
+
+
+def test_post_ready_outcome_everything_true_is_the_top_priority_and_clean_is_last():
+    everything = {
+        "auto_merge_armed": True,
+        "head_moved": True,
+        "findings": 4,
+        "pending": True,
+    }
+    assert outcome(**everything) == "auto_merge_armed"
+    del everything["auto_merge_armed"]
+    assert outcome(**everything) == "head_moved"
+    del everything["head_moved"]
+    assert outcome(**everything) == "findings_fixable"
+    assert outcome(rounds_left=False, **everything) == "findings_capped"
+    del everything["findings"]
+    assert outcome(**everything) == "pending"
+    del everything["pending"]
+    assert outcome(**everything) == "clean"
+
+
+def test_post_ready_outcomes_are_members_of_the_closed_list():
+    reachable = {
+        outcome(),
+        outcome(auto_merge_armed=True),
+        outcome(head_moved=True),
+        outcome(findings=1),
+        outcome(findings=1, rounds_left=False),
+        outcome(pending=True),
+        outcome(findings=None),
+    }
+    assert reachable == set(mg.POST_READY_OUTCOMES)
+
+
+def window_guard(**overrides):
+    fields = {"release_cause": "final", "owned_draft": False, "run_toggles": 2}
+    fields.update(overrides)
+    return run_guard("released", **fields)
+
+
+def window(**overrides):
+    kwargs = {
+        "guard": window_guard(),
+        "read": rd(is_draft=False, transitions=4),
+        "outcome": "findings_fixable",
+    }
+    kwargs.update(overrides)
+    return mg.post_ready_decision(**kwargs)
+
+
+POST_READY_CASES = {
+    "row_1_clean": ({"outcome": "clean"}, A.NOOP, "clean", None),
+    "row_2_not_final": (
+        {"guard": window_guard(release_cause="pushed")},
+        A.NOOP,
+        "not_final",
+        None,
+    ),
+    "row_2_no_guard": ({"guard": None}, A.NOOP, "not_final", None),
+    "row_3_not_owned": (
+        {"guard": window_guard(run_owned=False)},
+        A.NOOP,
+        "not_owned",
+        None,
+    ),
+    "row_4_read_failed": (
+        {"read": rd(ok=False, state=None)},
+        A.HOLD,
+        "read_failed",
+        None,
+    ),
+    "row_5_not_open": (
+        {"read": rd(state="MERGED", is_draft=False, transitions=4)},
+        A.HALT_PR_NOT_OPEN,
+        "pr_not_open",
+        None,
+    ),
+    "row_6_timeline_unreadable": (
+        {"read": rd(is_draft=False, transitions=None)},
+        A.HOLD,
+        "timeline_unreadable",
+        None,
+    ),
+    "row_7_foreign": (
+        {"read": rd(is_draft=False, transitions=6)},
+        A.SKIP_USER_OVERRIDE,
+        "user_override",
+        "user_override",
+    ),
+    "row_9_redraft_failed": (
+        {"guard": window_guard(failed_mutations=2)},
+        A.HOLD,
+        "redraft_failed",
+        None,
+    ),
+    "row_10_findings": ({}, A.ENGAGE, "post_ready_findings_fixable", "post_ready"),
+    "row_10_head_moved": (
+        {"outcome": "head_moved"},
+        A.ENGAGE,
+        "post_ready_head_moved",
+        "post_ready",
+    ),
+    "row_10_unknown_outcome": (
+        {"outcome": "something_new"},
+        A.ENGAGE,
+        "post_ready_something_new",
+        "post_ready",
+    ),
+}
+
+
+@pytest.mark.parametrize("name", sorted(POST_READY_CASES))
+def test_post_ready_decision_rows(name):
+    overrides, action, reason, cause = POST_READY_CASES[name]
+    check(window(**overrides), action, reason, cause=cause)
+
+
+def test_post_ready_row_8_a_live_draft_is_already_redrafted():
+    # classify_toggles accepts the released guard only for a ready PR, so row 8 is
+    # reached with a guard whose phase does not pin the live state.
+    state = window_guard()
+    state["phase"] = "held"
+    decision = window(guard=state, read=rd(is_draft=True, transitions=4))
+    check(decision, A.NOOP, "already_draft")
+
+
+def test_post_ready_decision_never_releases():
+    for name in sorted(POST_READY_CASES):
+        overrides = POST_READY_CASES[name][0]
+        assert window(**overrides).action is not A.RELEASE
+    for value in mg.POST_READY_OUTCOMES + ("x",):
+        assert window(outcome=value).action is not A.RELEASE
+
+
+# --- the single release site ----------------------------------------------------
+
+
+def _function_sources():
+    import ast
+
+    tree = ast.parse(MODULE.read_text(encoding="utf-8"))
+    return {
+        node.name: ast.get_source_segment(MODULE.read_text(encoding="utf-8"), node)
+        for node in tree.body
+        if isinstance(node, ast.FunctionDef)
+    }
+
+
+def test_guard_action_release_is_returned_only_from_the_release_functions():
+    sources = _function_sources()
+    returning = {
+        name for name, source in sources.items() if "GuardAction.RELEASE" in source
+    }
+    # The old per-cycle release is removed with the last task of this change.
+    assert returning <= {"final_release_decision", "release_decision"}, returning
+    assert "final_release_decision" in returning
+    assert "GuardAction.RELEASE" not in sources["checkpoint_decision"]
+    assert "GuardAction.RELEASE" not in sources["post_ready_decision"]
+
+
 # --- resume_decision ------------------------------------------------------------

Codegraph context
index_state: fresh  checked_at: 2026-12-12T01:42:30Z  worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-1047  projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-1047
call codegraph only when index_state: fresh, never to widen scope
Q2b dependents (not in the diff), codegraph rows are leads confirmed by Grep:
- final_release_decision, checkpoint_decision, post_ready_outcome, post_ready_decision, FinalEvidence (all new): no caller exists yet; the skill prose and drivers that call them come in Tasks 3 to 9, the package re-export in Task 3.
- classify_toggles (read, unchanged): now also called by the new `_read_gate`; same file, no signature change.
- release_decision (unchanged): stays as the old per-cycle release until Task 11; the source-inspection test accepts both functions as the only `GuardAction.RELEASE` sites.
- Not reached by Task 2 on purpose: resume rows 3a/3b, exports, run_log.py (Task 3), the helper script (Task 4), prose (Tasks 8 to 10).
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
