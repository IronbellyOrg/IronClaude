bab279a99d2948c15f880191441e9b5e85b80408
Review one task for spec compliance.

Task brief: (Task 5 of the plan; AC ids T5.AC1, T5.AC2, ... in order of the Acceptance criteria list)
## Task 5: Read the advance marker comments

Depends on: Task 4

Edit `src/superclaude/cli/issue_watch/github.py`. `argv_comments` (line 298) builds its jq filter from `CLAIM_MARKER` (line 66); give it an optional `marker` argument that defaults to `CLAIM_MARKER`, so the claim read is unchanged. Add `advance_marker_comments(runner, budget, n, timeout_for, *, repo)` beside `marker_comments` (line 1019), returning `MarkerEvidence` for comments holding `ADVANCE_MARKER_PREFIX`, failing closed with the reason `marker_unreadable` like `marker_comments`. Add tests to `tests/issue_watch/test_github.py` (argv shape with and without a marker, the new read, failure closed) and keep `tests/issue_watch/test_marker_contract.py` passing.

Acceptance criteria:
- `marker_comments` issues the same argv as before for the claim marker (the existing tests of `test_github.py` pass unchanged).
- A failed or incomplete read of the advance comments returns the failure, never an empty tuple, so a failed read cannot let a coordinator move pass as a person's move.
- `github.py` stays read-only: `tests/issue_watch/test_security_invariants.py` still shows `complete.py` and `repo_init.py` as the only GitHub writers.

Global constraints:
## Constraints

- Every Project write stays with the coordinator under the issue's grant row. The launched agent only writes closed files under `.dev/issues/<N>/`; it never posts, labels or edits a Project field.
- Approval, assignment, trigger-label, approval-label and edit checks (`predicates.approval_of`, `predicates.is_intended_owner`, `predicates.unchanged_since`, `cycle._revalidate`) are not weakened. A person's comment or edit after the first approval still voids it (`edited_after_approval`); a re-run then needs a new approval and the design note says so.
- The ship gate `GOVERNED_LEVELS_ALLOWED` in `src/superclaude/cli/issue_watch/launch.py` is not changed. The file holds `True` (opened 2026-11-25); the summary's `False` is out of date. Implement obeys the same gate as the other Statuses.
- A missing or ambiguous tasklist stops the run with outcome `blocked`; no task selects a tasklist by name pattern, date or guess.
- Edit only under `src/superclaude/`, `plugins/superclaude/hooks/`, `tests/` and `docs/`. The `.claude/` copies are produced by `make sync-dev`.
- Automated checks use fake `gh` and Orca runners (the `World` helper of `tests/issue_pipeline/test_complete.py`, the `gh_world` fixture of `tests/issue_watch/test_cycle.py`, the harness of `tests/hooks/test_launch_level_guard.py`); no live issue or Project is touched.
- Coverage of the issue's acceptance criteria: Implement trigger and source Statuses (Tasks 2 to 6, 8), Full from Research, Spec, Plan and Implement (Tasks 8, 9, 11, 14), Full + Submit (Tasks 8, 9), Worktree to In review (Tasks 8, 10, 14), move out of In review (Tasks 6, 12, 14), in-session go-ahead (Tasks 9, 11, 12, 14). Findings: B1 to B3 in Tasks 3 and 6; B4 in Tasks 5, 6, 11; B5 and B6 in Tasks 8, 9, 14; B7 in Task 9; B8 and B9 in Task 8; B10 in Task 12; F-01 in Tasks 9 and 14; F-02 in Tasks 8, 9 and 14; F-03 in Task 12; F-04 in Task 6; F-05 in Tasks 9 and 14; F-06 in Task 13.
Start sha: bab279a99d2948c15f880191441e9b5e85b80408
Diff against the start snapshot:
diff --git a/src/superclaude/cli/issue_watch/github.py b/src/superclaude/cli/issue_watch/github.py
index 229f2bf51..5f5b24f7b 100644
--- a/src/superclaude/cli/issue_watch/github.py
+++ b/src/superclaude/cli/issue_watch/github.py
@@ -20,6 +20,7 @@ from email.utils import parsedate_to_datetime
 from typing import TypeVar
 
 from .predicates import (
+    ADVANCE_MARKER_PREFIX,
     APPROVAL_FIELD_LABEL,
     APPROVAL_FIELD_NAME,
     APPROVAL_FIELD_VALUE,
@@ -60,13 +61,21 @@ EVENTS_JQ = (
 )
 """G3 projection of one events page."""
 
+
 # json.dumps gives a jq string literal, so the marker text is never retyped (DF-21).
-MARKER_JQ = (
-    "[.[] | {id, login: .user.login, created_at, updated_at, "
-    f"marker: (.body | contains({json.dumps(CLAIM_MARKER)}))}}]"
-)
+def _marker_jq(marker: str) -> str:
+    return (
+        "[.[] | {id, login: .user.login, created_at, updated_at, "
+        f"marker: (.body | contains({json.dumps(marker)}))}}]"
+    )
+
+
+MARKER_JQ = _marker_jq(CLAIM_MARKER)
 """G4 projection of one comments page: the body becomes a boolean."""
 
+ADVANCE_MARKER_JQ = _marker_jq(ADVANCE_MARKER_PREFIX)
+"""G4 projection for the coordinator's advance comments (same shape as ``MARKER_JQ``)."""
+
 REREAD_JQ = (
     "{number, state, labels: ([.labels[].name] + [.issue_field_values[]? | "
     f"select(.issue_field_name == {json.dumps(APPROVAL_FIELD_NAME)} and "
@@ -295,9 +304,12 @@ def argv_events(n: int, page: int, repo: str = REPO) -> list[str]:
     return _argv_rest_page(n, "events", page, EVENTS_JQ, repo)
 
 
-def argv_comments(n: int, page: int, repo: str = REPO) -> list[str]:
+def argv_comments(
+    n: int, page: int, repo: str = REPO, marker: str = CLAIM_MARKER
+) -> list[str]:
     """G4: one page of the issue's comments, reduced to marker evidence (FR-009)."""
-    return _argv_rest_page(n, "comments", page, MARKER_JQ, repo)
+    jq = MARKER_JQ if marker == CLAIM_MARKER else _marker_jq(marker)
+    return _argv_rest_page(n, "comments", page, jq, repo)
 
 
 def _argv_graphql(
@@ -1041,6 +1053,32 @@ def marker_comments(
     )
 
 
+def advance_marker_comments(
+    runner: Runner,
+    budget: CallBudget,
+    n: int,
+    timeout_for: Callable[[], float | None],
+    *,
+    repo: str = REPO,
+) -> Read:
+    """G4 for the advance marker: ``MarkerEvidence`` whose ``marker`` flag is set for
+    comments holding ``ADVANCE_MARKER_PREFIX``.
+
+    Every failure, including an incomplete read, is ``marker_unreadable`` and never an
+    empty tuple, so a failed read cannot pass a coordinator move as a person's move.
+    """
+    return _rest_read(
+        runner,
+        budget,
+        timeout_for,
+        lambda page: argv_comments(n, page, repo, ADVANCE_MARKER_PREFIX),
+        _marker,
+        "marker_unreadable",
+        "marker_unreadable",
+        False,
+    )
+
+
 def edits(
     runner: Runner,
     budget: CallBudget,
diff --git a/tests/issue_watch/test_github.py b/tests/issue_watch/test_github.py
index babc75f2c..5c96bfafc 100644
--- a/tests/issue_watch/test_github.py
+++ b/tests/issue_watch/test_github.py
@@ -17,6 +17,7 @@ import pytest
 
 from superclaude.cli.issue_watch import github
 from superclaude.cli.issue_watch.predicates import (
+    ADVANCE_MARKER_PREFIX,
     CLAIM_MARKER,
     CommentEdit,
     DiscoveredIssue,
@@ -26,6 +27,7 @@ from superclaude.cli.issue_watch.predicates import (
     Login,
     MarkerEvidence,
     ProjectItem,
+    advance_marker_newer,
     approval_of,
 )
 
@@ -183,6 +185,50 @@ def test_g4_argv_is_literal__fr009() -> None:
     ]
 
 
+def test_g4_argv_with_the_advance_marker_changes_only_the_jq() -> None:
+    claim = github.argv_comments(7, 1)
+    advance = github.argv_comments(7, 1, marker=ADVANCE_MARKER_PREFIX)
+    assert advance[:-1] == claim[:-1]
+    assert advance[-1] == github.ADVANCE_MARKER_JQ != github.MARKER_JQ
+    assert json.dumps(ADVANCE_MARKER_PREFIX) in advance[-1]
+    assert github.argv_comments(7, 1, marker=CLAIM_MARKER) == claim
+
+
+def test_advance_marker_comments_flags_only_advance_comments(fake_runner) -> None:
+    runner = fake_runner(
+        {
+            tuple(github.argv_comments(42, 1, marker=ADVANCE_MARKER_PREFIX)): ok(
+                [
+                    marker_item(1, login="watcher-bot", marker=True),
+                    marker_item(2, login="other-user", marker=False),
+                ],
+            )
+        }
+    )
+    got = github.advance_marker_comments(runner, github.CallBudget(), 42, timeout)
+    assert got.reason is None
+    assert [(m.id, m.marker) for m in got.value] == [(1, True), (2, False)]
+    assert advance_marker_newer(got.value, "watcher-bot", STAMPED - timedelta(hours=1))
+    assert not advance_marker_newer(
+        got.value, "other-user", STAMPED - timedelta(hours=1)
+    )
+
+
+@pytest.mark.parametrize("reply", ["{}", "null", "not json"])
+def test_advance_marker_comments_fails_closed(fake_runner, reply: str) -> None:
+    argv = tuple(github.argv_comments(42, 1, marker=ADVANCE_MARKER_PREFIX))
+    runner = fake_runner({argv: result(stdout=reply, argv=argv)})
+    got = github.advance_marker_comments(runner, github.CallBudget(), 42, timeout)
+    assert (got.value, got.reason) == (None, "marker_unreadable")
+
+
+def test_advance_marker_comments_failed_call_is_not_an_empty_tuple(fake_runner) -> None:
+    argv = tuple(github.argv_comments(42, 1, marker=ADVANCE_MARKER_PREFIX))
+    runner = fake_runner({argv: result(returncode=1, stderr="boom", argv=argv)})
+    got = github.advance_marker_comments(runner, github.CallBudget(), 42, timeout)
+    assert got.value is None and got.reason == "marker_unreadable"
+
+
 REPO_VARS = ["-f", "owner=IronbellyOrg", "-f", "name=IronClaude"]
 
 
diff --git a/tests/issue_watch/test_security_invariants.py b/tests/issue_watch/test_security_invariants.py
index 7d6d4e774..cb7347120 100644
--- a/tests/issue_watch/test_security_invariants.py
+++ b/tests/issue_watch/test_security_invariants.py
@@ -274,7 +274,9 @@ def classify_argv(argv: object, worktree: object) -> str:
     # jq boolean ``contains(<marker>)`` of the G4 projection.
     for arg in argv:
         probe = (
-            arg.replace(".body | contains(", "", 1) if arg == github.MARKER_JQ else arg
+            arg.replace(".body | contains(", "", 1)
+            if arg in (github.MARKER_JQ, github.ADVANCE_MARKER_JQ)
+            else arg
         )
         assert not _TEXT_FIELD.search(probe), f"title or body field: {shown}"
 
@@ -295,7 +297,7 @@ def classify_argv(argv: object, worktree: object) -> str:
         assert _REST_PATH.fullmatch(argv[4]), shown
         assert argv[-2] == "--jq", shown
         if argv[4].endswith("/comments"):
-            assert argv[-1] == github.MARKER_JQ, shown
+            assert argv[-1] in (github.MARKER_JQ, github.ADVANCE_MARKER_JQ), shown
         elif argv[4].endswith("/events"):
             assert argv[-1] == github.EVENTS_JQ, shown
         else:

Codegraph context: index_state: fresh, checked_at: 2026-11-29T14:09:04Z, worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-891, projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-891. Call codegraph only when index_state: fresh, never to widen scope. Q2b: dependents listed in the Q2b section below, if any.
Q2b (Grep floor): dependents of argv_comments / marker_comments outside the diff: src/superclaude/cli/issue_watch/cycle.py (calls marker_comments; unchanged signature default). test_security_invariants.py was edited by the implementer to accept the new ADVANCE_MARKER_JQ (needed for the AC that it still passes).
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
