43cde2791d4c6c8cdb902fc8df28f32bef7f23d4
Review one task for spec compliance.

Task brief: (Task 4 of the plan; AC ids T4.AC1, T4.AC2, ... in order of the Acceptance criteria list)
## Task 4: Add the Implement source check, the advance marker predicate and the audit reasons

Depends on: Task 2

Edit `src/superclaude/cli/issue_watch/predicates.py`: add `IMPLEMENT_SOURCE_STATUSES = ("Backlog", "Ready", "In review")` and `implement_source_check(status_name, seen_status)`, returning None when `status_name` is not Implement or `seen_status` is in the tuple, `implement_source_unknown` when `seen_status` is None and `implement_source_invalid` for any other value. Add the constant `ADVANCE_MARKER_PREFIX` (the text `sc:issue:advance` inside the HTML comment form) next to `CLAIM_MARKER` (line 14), and `advance_marker_newer(markers, own_login, since)`, which is True when an own-login advance marker comment has `marker_time` later than `since`. Edit `src/superclaude/cli/issue_watch/audit.py`: add the reasons `implement_source_unknown`, `implement_source_invalid`, `implement_coordinator_move` and `implement_level_none` to `REASON_TABLE` (line 25) as skips with exit 0, beside `level_gated`. Update `tests/issue_watch/test_audit.py` (the pinned reason count at lines 217 to 221 rises from 60 to 64 and the name tables near lines 84 and 148) and add the full Status matrix and the marker cases to `tests/issue_watch/test_predicates.py`.

Acceptance criteria:
- The matrix covers every Status word and None for both arguments; Backlog, Ready and In review pass, every other value fails and a missing value fails closed.
- `advance_marker_newer` ignores a marker by another login, a marker older than `since` and a comment without the marker.
- `audit.py` still rejects unknown reason words; the pinned count is exactly 64; `tests/issue_watch/test_audit.py` and `tests/issue_watch/test_predicates.py` pass.

Global constraints:
## Constraints

- Every Project write stays with the coordinator under the issue's grant row. The launched agent only writes closed files under `.dev/issues/<N>/`; it never posts, labels or edits a Project field.
- Approval, assignment, trigger-label, approval-label and edit checks (`predicates.approval_of`, `predicates.is_intended_owner`, `predicates.unchanged_since`, `cycle._revalidate`) are not weakened. A person's comment or edit after the first approval still voids it (`edited_after_approval`); a re-run then needs a new approval and the design note says so.
- The ship gate `GOVERNED_LEVELS_ALLOWED` in `src/superclaude/cli/issue_watch/launch.py` is not changed. The file holds `True` (opened 2026-11-25); the summary's `False` is out of date. Implement obeys the same gate as the other Statuses.
- A missing or ambiguous tasklist stops the run with outcome `blocked`; no task selects a tasklist by name pattern, date or guess.
- Edit only under `src/superclaude/`, `plugins/superclaude/hooks/`, `tests/` and `docs/`. The `.claude/` copies are produced by `make sync-dev`.
- Automated checks use fake `gh` and Orca runners (the `World` helper of `tests/issue_pipeline/test_complete.py`, the `gh_world` fixture of `tests/issue_watch/test_cycle.py`, the harness of `tests/hooks/test_launch_level_guard.py`); no live issue or Project is touched.
- Coverage of the issue's acceptance criteria: Implement trigger and source Statuses (Tasks 2 to 6, 8), Full from Research, Spec, Plan and Implement (Tasks 8, 9, 11, 14), Full + Submit (Tasks 8, 9), Worktree to In review (Tasks 8, 10, 14), move out of In review (Tasks 6, 12, 14), in-session go-ahead (Tasks 9, 11, 12, 14). Findings: B1 to B3 in Tasks 3 and 6; B4 in Tasks 5, 6, 11; B5 and B6 in Tasks 8, 9, 14; B7 in Task 9; B8 and B9 in Task 8; B10 in Task 12; F-01 in Tasks 9 and 14; F-02 in Tasks 8, 9 and 14; F-03 in Task 12; F-04 in Task 6; F-05 in Tasks 9 and 14; F-06 in Task 13.
Start sha: 43cde2791d4c6c8cdb902fc8df28f32bef7f23d4
Diff against the start snapshot:
diff --git a/src/superclaude/cli/issue_watch/audit.py b/src/superclaude/cli/issue_watch/audit.py
index ba239267d..422c095b9 100644
--- a/src/superclaude/cli/issue_watch/audit.py
+++ b/src/superclaude/cli/issue_watch/audit.py
@@ -82,6 +82,11 @@ REASON_TABLE: dict[str, tuple[str, int]] = {
     "edits_unreadable": ("skip", 0),
     # The ship gate (R33): a Pipeline other than None while the gate is closed.
     "level_gated": ("skip", 0),
+    # Implement trigger (issue 891): source Status, coordinator move, level none.
+    "implement_source_unknown": ("skip", 0),
+    "implement_source_invalid": ("skip", 0),
+    "implement_coordinator_move": ("skip", 0),
+    "implement_level_none": ("skip", 0),
     # Entry reasons.
     "prompt_invalid": ("entry", 7),
     "revalidation_transient": ("entry", 7),
diff --git a/src/superclaude/cli/issue_watch/predicates.py b/src/superclaude/cli/issue_watch/predicates.py
index 780db1fae..b2fe749bd 100644
--- a/src/superclaude/cli/issue_watch/predicates.py
+++ b/src/superclaude/cli/issue_watch/predicates.py
@@ -14,6 +14,9 @@ from datetime import datetime, timedelta, timezone
 CLAIM_MARKER = "<!-- sc:issue:claim -->"
 """Claim-comment marker; ``github.MARKER_JQ`` is built from this constant."""
 
+ADVANCE_MARKER_PREFIX = "<!-- sc:issue:advance"
+"""Start of the coordinator's advance comment, ``<!-- sc:issue:advance issue=N ... -->``."""
+
 APPROVAL_FIELD_NAME = "Approved"
 """The organization issue field whose value ``Yes`` is the approval (R35)."""
 
@@ -313,6 +316,36 @@ def project_check(items: Iterable[ProjectItem], project_id: str) -> str | None:
     return "project_mismatch"
 
 
+IMPLEMENT_SOURCE_STATUSES: tuple[str, ...] = ("Backlog", "Ready", "In review")
+
+
+def implement_source_check(
+    status_name: str | None, seen_status: str | None
+) -> str | None:
+    """Return a skip reason unless an Implement item came from an allowed Status.
+
+    None when ``status_name`` is not Implement or ``seen_status`` (the last Status
+    the watcher observed) is a source Status; ``implement_source_unknown`` when
+    there is no record; ``implement_source_invalid`` for any other value.
+    """
+    if status_name != "Implement" or seen_status in IMPLEMENT_SOURCE_STATUSES:
+        return None
+    return (
+        "implement_source_unknown"
+        if seen_status is None
+        else "implement_source_invalid"
+    )
+
+
+def advance_marker_newer(
+    markers: Iterable[MarkerEvidence], own_login: str, since: datetime
+) -> bool:
+    """Return True when an own-login advance marker is later than ``since``."""
+    return any(
+        m.marker and m.login == own_login and marker_time(m) > since for m in markers
+    )
+
+
 def live_item(items: Iterable[ProjectItem], project_id: str) -> ProjectItem | None:
     """The one non-archived item of ``project_id``, or None for zero or several."""
     matching = [i for i in items if not i.is_archived and i.project_id == project_id]
diff --git a/tests/issue_watch/test_audit.py b/tests/issue_watch/test_audit.py
index 30852485c..6a870fdf4 100644
--- a/tests/issue_watch/test_audit.py
+++ b/tests/issue_watch/test_audit.py
@@ -1,6 +1,6 @@
 """Tests for the audit log: reason table pin, line builders, writer, rotation.
 
-The 60 reason names and the (kind, exit) table below are literal copies of the
+The 64 reason names and the (kind, exit) table below are literal copies of the
 closed reason table (spec lines 330-358 plus the five proposals DF-02, DF-03,
 DF-22 and DF-57, and the two Gate C proposals ``cycle_complete`` (exit 0) and
 ``cycle_crashed`` (exit 1), fix findings C-2 and C-3). They are never imported
@@ -35,7 +35,7 @@ from .conftest import FakeClock
 MIB = 1024 * 1024
 ROTATE_AT = 5 * MIB
 
-# The 60 reason names, in the order of the reason table.
+# The 64 reason names, in the order of the reason table.
 EXPECTED_NAMES = [
     "config_invalid",
     "approvers_invalid",
@@ -82,6 +82,10 @@ EXPECTED_NAMES = [
     "marker_unreadable",
     "edits_unreadable",
     "level_gated",
+    "implement_source_unknown",
+    "implement_source_invalid",
+    "implement_coordinator_move",
+    "implement_level_none",
     "prompt_invalid",
     "revalidation_transient",
     "attempts_exhausted",
@@ -146,6 +150,10 @@ EXPECTED_TABLE = {
     "marker_unreadable": ("skip", 0),
     "edits_unreadable": ("skip", 0),
     "level_gated": ("skip", 0),
+    "implement_source_unknown": ("skip", 0),
+    "implement_source_invalid": ("skip", 0),
+    "implement_coordinator_move": ("skip", 0),
+    "implement_level_none": ("skip", 0),
     "prompt_invalid": ("entry", 7),
     "revalidation_transient": ("entry", 7),
     "attempts_exhausted": ("entry", 0),
@@ -213,12 +221,12 @@ def names_in(directory) -> list[str]:
 # ---------------------------------------------------------------- reason table
 
 
-def test_reasons_pin_60_names__ac14_fr020_nfr006():
-    assert len(EXPECTED_NAMES) == 60
-    assert len(set(EXPECTED_NAMES)) == 60
+def test_reasons_pin_64_names__ac14_fr020_nfr006():
+    assert len(EXPECTED_NAMES) == 64
+    assert len(set(EXPECTED_NAMES)) == 64
     assert isinstance(REASONS, frozenset)
     assert REASONS == frozenset(EXPECTED_NAMES)
-    assert len(REASON_TABLE) == 60
+    assert len(REASON_TABLE) == 64
     assert list(REASON_TABLE) == EXPECTED_NAMES
 
 
diff --git a/tests/issue_watch/test_predicates.py b/tests/issue_watch/test_predicates.py
index 6c39e84f1..1a9906d77 100644
--- a/tests/issue_watch/test_predicates.py
+++ b/tests/issue_watch/test_predicates.py
@@ -13,15 +13,19 @@ import pytest
 
 from superclaude.cli.issue_watch.audit import REASONS
 from superclaude.cli.issue_watch.predicates import (
+    ADVANCE_MARKER_PREFIX,
+    IMPLEMENT_SOURCE_STATUSES,
     CommentEdit,
     DiscoveredIssue,
     EditEvidence,
     LabelEvent,
     MarkerEvidence,
     ProjectItem,
+    advance_marker_newer,
     approval_of,
     eligibility_order,
     format_utc,
+    implement_source_check,
     is_intended_owner,
     marker_in_window,
     parse_utc,
@@ -592,6 +596,87 @@ def test_fr009_no_pending_at_and_no_approval_never_counts() -> None:
     assert in_window(marker(), pending_at=None, approved_at=None) is False
 
 
+# --- implement_source_check and advance_marker_newer (issue 891) -------------
+
+ALL_STATUSES = [
+    "Backlog",
+    "Ready",
+    "Research",
+    "Spec",
+    "Plan",
+    "Implement",
+    "Debug",
+    "In progress",
+    "In review",
+    "Done",
+    "Triage",
+    None,
+]
+
+
+@pytest.mark.parametrize("seen", ALL_STATUSES)
+@pytest.mark.parametrize("status", ALL_STATUSES)
+def test_implement_source_check_full_matrix(status, seen) -> None:
+    """Only an Implement item is judged; Backlog, Ready and In review pass."""
+    result = implement_source_check(status, seen)
+    if status != "Implement" or seen in ("Backlog", "Ready", "In review"):
+        assert result is None
+    elif seen is None:
+        assert result == "implement_source_unknown"
+    else:
+        assert result == "implement_source_invalid"
+
+
+def test_implement_source_check_reasons_are_audit_reasons() -> None:
+    assert IMPLEMENT_SOURCE_STATUSES == ("Backlog", "Ready", "In review")
+    for seen in (None, "Plan"):
+        assert implement_source_check("Implement", seen) in REASONS
+
+
+def test_implement_source_check_near_miss_fails_closed() -> None:
+    assert (
+        implement_source_check("Implement", "In review ") == "implement_source_invalid"
+    )
+    assert implement_source_check("Implement", "") == "implement_source_invalid"
+
+
+def advance(*, login: str = OWN_LOGIN, created: int = 6000, has_marker: bool = True):
+    return marker(login=login, created=created, has_marker=has_marker)
+
+
+def test_advance_marker_prefix_is_an_html_comment_start() -> None:
+    assert ADVANCE_MARKER_PREFIX.startswith("<!--")
+    assert "sc:issue:advance" in ADVANCE_MARKER_PREFIX
+
+
+def test_advance_marker_newer_own_login_later_counts() -> None:
+    assert advance_marker_newer([advance(created=6000)], OWN_LOGIN, at(5000)) is True
+
+
+def test_advance_marker_newer_uses_the_later_of_created_and_updated() -> None:
+    edited = marker(created=100, updated=6000)
+    assert advance_marker_newer([edited], OWN_LOGIN, at(5000)) is True
+
+
+@pytest.mark.parametrize(
+    "evidence",
+    [
+        pytest.param(advance(login="mallory"), id="other-login"),
+        pytest.param(advance(created=4000), id="older"),
+        pytest.param(advance(created=5000), id="equal-time"),
+        pytest.param(advance(has_marker=False), id="no-marker"),
+    ],
+)
+def test_advance_marker_newer_ignores(evidence) -> None:
+    assert advance_marker_newer([evidence], OWN_LOGIN, at(5000)) is False
+
+
+def test_advance_marker_newer_empty_and_mixed() -> None:
+    assert advance_marker_newer([], OWN_LOGIN, at(5000)) is False
+    mixed = [advance(login="mallory"), advance(created=1), advance(created=7000)]
+    assert advance_marker_newer(mixed, OWN_LOGIN, at(5000)) is True
+
+
 # --- eligibility_order -------------------------------------------------------
 
 

Codegraph context: index_state: fresh, checked_at: 2026-11-29T14:09:04Z, worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-891, projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-891. Call codegraph only when index_state: fresh, never to widen scope. Q2b: dependents listed in the Q2b section below, if any.
Q2b (Grep floor): dependents of predicates.py / audit.REASON_TABLE outside the diff: cycle.py and github.py use predicates (Tasks 5 and 6 wire the new names). Note: ruff format also touched Task 2/3 lines in predicates.py/test_predicates.py (earlier tasks in this run); judge Task 4 only on the Task 4 additions.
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
