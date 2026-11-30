bfdd062bcbda1e6b8e4bd7b3317b320e09376694
Review one task for spec compliance.

Task brief: ## Task 3: Decide whether the Status mover is authorized, and add the audit reason

Depends on: Task 2

In `src/superclaude/cli/issue_watch/predicates.py` add `implement_mover_check(events, project_id, approvers)` returning None when the move is authorized and `"implement_mover_unauthorized"` otherwise. Only events whose `project_id` equals the configured project count; the newest of them by `created_at` (a later position in the sequence wins a tie) decides, and the move is authorized only when that event has `status == "Implement"`, `automated` false, `actor_type == "User"` and an `actor_id` greater than 0 that is in `approvers`. No event for the project, an event for another project only, a newest event that is not a move to Implement, a Bot, a deleted actor, an automated move and a non-approver all give the reason.

In `src/superclaude/cli/issue_watch/audit.py` add `"implement_mover_unauthorized": ("skip", 0)` to `REASON_TABLE` beside `implement_coordinator_move`. In `tests/issue_watch/test_audit.py` add the name to the expected-name list and the `("skip", 0)` row to the expected-table dict (both near the existing `implement_coordinator_move` entries), and raise the pinned reason count from 64 to 65 (the pin test renamed `test_reasons_pin_64_names__ac14_fr020_nfr006` becomes the 65 form). Add the predicate matrix to `tests/issue_watch/test_predicates.py`: authorized approver, non-approver user, bot, automated move, deleted actor, no event, newest event not Implement, event for another project only, and an older approved move followed by a newer non-approver move (the newest decides).

Acceptance criteria:
- `predicates.implement_mover_check` returns None only for the authorized case and the closed reason for every other case of the matrix, which is one parametrized test in `tests/issue_watch/test_predicates.py`.
- `audit.REASON_TABLE` holds `implement_mover_unauthorized` as a skip with exit 0, `audit.py` still rejects unknown reason words, and the pinned count in `tests/issue_watch/test_audit.py` is exactly 65.
- `uv run pytest tests/issue_watch/test_audit.py tests/issue_watch/test_predicates.py -q` passes.

AC ids:
T3.AC1: `predicates.implement_mover_check` returns None only for the authorized case and the closed reason for every other case of the matrix, which is one parametrized test in `tests/issue_watch/test_predicates.py`.
T3.AC2: `audit.REASON_TABLE` holds `implement_mover_unauthorized` as a skip with exit 0, `audit.py` still rejects unknown reason words, and the pinned count in `tests/issue_watch/test_audit.py` is exactly 65.
T3.AC3: `uv run pytest tests/issue_watch/test_audit.py tests/issue_watch/test_predicates.py -q` passes.
Global constraints: ## Constraints

- Edit only under `src/superclaude/`, `plugins/superclaude/hooks/`, `tests/` and `docs/`. The `.claude/` copies are produced by `make sync-dev`.
- Scope of the actor rule is the re-arm path of `cycle._rearm` only: a first claim at Implement and the other four Statuses (Research, Spec, Plan, Debug) keep their current behaviour, and the design note states that limit.
- The approval, assignment, label and edit checks (`predicates.approval_of`, `predicates.is_intended_owner`, `predicates.unchanged_since`, `cycle._revalidate`), the ship gate `GOVERNED_LEVELS_ALLOWED` in `src/superclaude/cli/issue_watch/launch.py`, the advance-marker rule (`predicates.advance_marker_newer`, `implement_coordinator_move`), the `_launch` ordering, the day cap and the origin check are not changed.
- The watcher and the coordinator share one `gh` login, so the coordinator's own moves are told apart by the advance marker, never by the actor of the Status change.
- The new GraphQL read is read only: the query holds no mutation, takes the repository as the two variables `$owner` and `$name`, and `tests/issue_watch/test_security_invariants.py` still shows `complete.py` and `repo_init.py` as the only GitHub writers.
- Automated checks use fake `gh` and Orca runners (the `gh_world` fixture of `tests/issue_watch/conftest.py`); no live issue or Project is touched.
- Focused suites that must pass: `tests/issue_watch`, `tests/issue_pipeline`, `tests/skills/test_worker_contract.py` and `tests/commands/test_issue_command.py`; `make lint` and `make verify-sync` pass.
Start sha: bfdd062bcbda1e6b8e4bd7b3317b320e09376694
Diff against the start snapshot: diff --git a/src/superclaude/cli/issue_watch/audit.py b/src/superclaude/cli/issue_watch/audit.py
index 422c095b9..b59c3ad92 100644
--- a/src/superclaude/cli/issue_watch/audit.py
+++ b/src/superclaude/cli/issue_watch/audit.py
@@ -86,6 +86,7 @@ REASON_TABLE: dict[str, tuple[str, int]] = {
     "implement_source_unknown": ("skip", 0),
     "implement_source_invalid": ("skip", 0),
     "implement_coordinator_move": ("skip", 0),
+    "implement_mover_unauthorized": ("skip", 0),
     "implement_level_none": ("skip", 0),
     # Entry reasons.
     "prompt_invalid": ("entry", 7),
diff --git a/src/superclaude/cli/issue_watch/predicates.py b/src/superclaude/cli/issue_watch/predicates.py
index 8f50db359..51d6463bd 100644
--- a/src/superclaude/cli/issue_watch/predicates.py
+++ b/src/superclaude/cli/issue_watch/predicates.py
@@ -364,6 +364,41 @@ def advance_marker_newer(
     )
 
 
+IMPLEMENT_MOVER_UNAUTHORIZED = "implement_mover_unauthorized"
+"""Skip reason of a re-arm whose Status mover is not an authorized person (issue 891)."""
+
+
+def implement_mover_check(
+    events: Iterable[StatusEvent], project_id: str, approvers: Collection[int]
+) -> str | None:
+    """None when the move that re-arms an issue was an approver's, else the reason.
+
+    Only the Status changes of the configured Project count. The newest of them by
+    ``created_at`` decides (a later position in ``events`` wins a tie), and the move
+    is authorized only when it is to ``Implement``, was not automated, and its actor
+    is a ``User`` with a ``databaseId`` on the approver allow-list. No event for the
+    Project, a newest event that is not a move to Implement, a bot, a deleted actor,
+    an automated move and a non-approver all give ``implement_mover_unauthorized``.
+    """
+    newest: StatusEvent | None = None
+    for event in events:
+        if event.project_id == project_id and (
+            newest is None or event.created_at >= newest.created_at
+        ):
+            newest = event
+    if (
+        project_id
+        and newest is not None
+        and newest.status == "Implement"
+        and not newest.automated
+        and newest.actor_type == "User"
+        and newest.actor_id > 0
+        and newest.actor_id in approvers
+    ):
+        return None
+    return IMPLEMENT_MOVER_UNAUTHORIZED
+
+
 def live_item(items: Iterable[ProjectItem], project_id: str) -> ProjectItem | None:
     """The one non-archived item of ``project_id``, or None for zero or several."""
     matching = [i for i in items if not i.is_archived and i.project_id == project_id]
diff --git a/tests/issue_watch/test_audit.py b/tests/issue_watch/test_audit.py
index 6a870fdf4..5210fbb92 100644
--- a/tests/issue_watch/test_audit.py
+++ b/tests/issue_watch/test_audit.py
@@ -1,6 +1,6 @@
 """Tests for the audit log: reason table pin, line builders, writer, rotation.
 
-The 64 reason names and the (kind, exit) table below are literal copies of the
+The 65 reason names and the (kind, exit) table below are literal copies of the
 closed reason table (spec lines 330-358 plus the five proposals DF-02, DF-03,
 DF-22 and DF-57, and the two Gate C proposals ``cycle_complete`` (exit 0) and
 ``cycle_crashed`` (exit 1), fix findings C-2 and C-3). They are never imported
@@ -35,7 +35,7 @@ from .conftest import FakeClock
 MIB = 1024 * 1024
 ROTATE_AT = 5 * MIB
 
-# The 64 reason names, in the order of the reason table.
+# The 65 reason names, in the order of the reason table.
 EXPECTED_NAMES = [
     "config_invalid",
     "approvers_invalid",
@@ -85,6 +85,7 @@ EXPECTED_NAMES = [
     "implement_source_unknown",
     "implement_source_invalid",
     "implement_coordinator_move",
+    "implement_mover_unauthorized",
     "implement_level_none",
     "prompt_invalid",
     "revalidation_transient",
@@ -153,6 +154,7 @@ EXPECTED_TABLE = {
     "implement_source_unknown": ("skip", 0),
     "implement_source_invalid": ("skip", 0),
     "implement_coordinator_move": ("skip", 0),
+    "implement_mover_unauthorized": ("skip", 0),
     "implement_level_none": ("skip", 0),
     "prompt_invalid": ("entry", 7),
     "revalidation_transient": ("entry", 7),
@@ -221,12 +223,12 @@ def names_in(directory) -> list[str]:
 # ---------------------------------------------------------------- reason table
 
 
-def test_reasons_pin_64_names__ac14_fr020_nfr006():
-    assert len(EXPECTED_NAMES) == 64
-    assert len(set(EXPECTED_NAMES)) == 64
+def test_reasons_pin_65_names__ac14_fr020_nfr006():
+    assert len(EXPECTED_NAMES) == 65
+    assert len(set(EXPECTED_NAMES)) == 65
     assert isinstance(REASONS, frozenset)
     assert REASONS == frozenset(EXPECTED_NAMES)
-    assert len(REASON_TABLE) == 64
+    assert len(REASON_TABLE) == 65
     assert list(REASON_TABLE) == EXPECTED_NAMES
 
 
diff --git a/tests/issue_watch/test_predicates.py b/tests/issue_watch/test_predicates.py
index 1a9906d77..5b9b82753 100644
--- a/tests/issue_watch/test_predicates.py
+++ b/tests/issue_watch/test_predicates.py
@@ -21,10 +21,12 @@ from superclaude.cli.issue_watch.predicates import (
     LabelEvent,
     MarkerEvidence,
     ProjectItem,
+    StatusEvent,
     advance_marker_newer,
     approval_of,
     eligibility_order,
     format_utc,
+    implement_mover_check,
     implement_source_check,
     is_intended_owner,
     marker_in_window,
@@ -677,6 +679,100 @@ def test_advance_marker_newer_empty_and_mixed() -> None:
     assert advance_marker_newer(mixed, OWN_LOGIN, at(5000)) is True
 
 
+# --- implement_mover_check (issue 891 follow-up) -------------------------------
+
+PROJECT = "PVT_test_project_0001"
+UNAUTHORIZED = "implement_mover_unauthorized"
+
+
+def move(
+    seconds: int = 100,
+    *,
+    status: str = "Implement",
+    automated: bool = False,
+    actor_id: int = APPROVER_ID,
+    actor_type: str | None = "User",
+    project: str | None = PROJECT,
+) -> StatusEvent:
+    """Build one ``StatusEvent`` at ``T0`` plus ``seconds``."""
+    return StatusEvent(
+        created_at=at(seconds),
+        status=status,
+        previous_status="In review",
+        automated=automated,
+        actor_id=actor_id,
+        actor_type=actor_type,
+        actor_login="alice",
+        project_id=project,
+    )
+
+
+@pytest.mark.parametrize(
+    ("events", "expected"),
+    [
+        pytest.param([move()], None, id="authorized-approver-move"),
+        pytest.param(
+            [move(actor_id=OUTSIDER_ID)], UNAUTHORIZED, id="non-approver-user"
+        ),
+        pytest.param([move(actor_id=0, actor_type="Bot")], UNAUTHORIZED, id="bot"),
+        pytest.param([move(actor_type="Bot")], UNAUTHORIZED, id="bot-type-with-an-id"),
+        pytest.param(
+            [move(actor_id=0, actor_type=None)], UNAUTHORIZED, id="deleted-actor"
+        ),
+        pytest.param([move(automated=True)], UNAUTHORIZED, id="automated-move"),
+        pytest.param([], UNAUTHORIZED, id="no-event"),
+        pytest.param([move(status="Plan")], UNAUTHORIZED, id="newest-not-implement"),
+        pytest.param(
+            [move(project="PVT_other")], UNAUTHORIZED, id="other-project-only"
+        ),
+        pytest.param([move(project=None)], UNAUTHORIZED, id="event-without-project"),
+        pytest.param(
+            [move(100), move(200, actor_id=OUTSIDER_ID)],
+            UNAUTHORIZED,
+            id="older-approved-then-newer-non-approver",
+        ),
+        pytest.param(
+            [move(200, actor_id=OUTSIDER_ID), move(100)],
+            UNAUTHORIZED,
+            id="newest-by-time-not-by-position",
+        ),
+        pytest.param(
+            [move(100, actor_id=OUTSIDER_ID), move(200)],
+            None,
+            id="older-non-approver-then-newer-approver",
+        ),
+        pytest.param(
+            [move(100, actor_id=OUTSIDER_ID), move(100)],
+            None,
+            id="tie-the-later-position-wins-approver",
+        ),
+        pytest.param(
+            [move(100), move(100, actor_id=OUTSIDER_ID)],
+            UNAUTHORIZED,
+            id="tie-the-later-position-wins-non-approver",
+        ),
+        pytest.param(
+            [move(100), move(300, project="PVT_other", actor_id=OUTSIDER_ID)],
+            None,
+            id="a-newer-event-of-another-project-is-ignored",
+        ),
+        pytest.param(
+            [move(100), move(200, status="In review"), move(300)],
+            None,
+            id="newest-is-an-approver-move-after-other-statuses",
+        ),
+    ],
+)
+def test_implement_mover_check_matrix__i891(events, expected) -> None:
+    assert implement_mover_check(events, PROJECT, frozenset({APPROVER_ID})) == expected
+
+
+def test_implement_mover_check_reason_is_an_audit_reason_and_no_project_fails_closed():
+    assert UNAUTHORIZED in REASONS
+    assert implement_mover_check([move(project="")], "", {APPROVER_ID}) == UNAUTHORIZED
+    assert implement_mover_check([move()], PROJECT, set()) == UNAUTHORIZED
+
+
 # --- eligibility_order -------------------------------------------------------
 
 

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
