2b464e511cd88f23dcf455cd1c568bd60880e98a
Review one task for spec compliance.

Task brief: 
## Task 1: Make `final_release_decision` release when a review is missing and name it

In `src/superclaude/pr_submit/merge_guard.py`, change `final_release_decision` (lines 596 to 671). Delete the three holds that read review answers: `reviews_unanswered > 0` (reason `review_pending`), `security_review` of `pending` or `unobservable` (reason `review_pending` with a note) and `rereview_pending`. Keep every `<field>_unknown` hold, including the check that `security_review` is one of its four values, and keep every other hold unchanged (unconfirmed pushes, `redraft_without_progress`, `threads_blocking`, `threads_unanswered`, `head_mismatch`, `auto_merge_armed`, ownership, read and timeline rows).

Build the notes of what is missing and put them on the `RELEASE` answer (`reason "final"`, cause `PURPOSE_FINAL`, `notes` of `GuardDecision`): `review_unanswered` when `reviews_unanswered > 0`, `rereview_pending` when it is true, and `security_review_<value>` when the value is `pending` or `unobservable`, in that order. Update the docstring (it says a run that halts at the cap never reaches the decision) and the comments of the three `FinalEvidence` fields so they say these facts never hold and only name what is missing.

Acceptance criteria:
- T1.AC1: With evidence that is clean except `reviews_unanswered=1`, `rereview_pending=True` and `security_review="unobservable"`, the answer is `RELEASE` with reason `final`, cause `final` and `notes` equal to `("review_unanswered", "rereview_pending", "security_review_unobservable")`.
- T1.AC2: A `None` required fact and a `security_review` outside its four values still hold with `<field>_unknown`, in the same order as before.
- T1.AC3: `threads_blocking`, `threads_unanswered`, `pushes_unconfirmed`, `head_mismatch` and the guard rows give the same answers as before; `scripts/set-draft-state.sh` and `FinalEvidence` are not changed.
- T1.AC4: The callers that run this decision, `final` in `tests/pr_submit/test_merge_guard.py` and `final_release` and `_ready_call` in `tests/pr_submit/test_merge_guard_scenarios.py`, are updated by Tasks 3 and 4.

Global constraints: 
- Build small (Clay's order, in the source): reuse, delete first, no new wait loop, timer, flag, script, rules file or reference page; one small test per behaviour in the existing test file; no test that pins the wording of skill prose; no per-verb tables in prose. Do not follow `/sc:iteration-plan` or `/sc:iteration-clickup`.
- `FinalEvidence` keeps its fields and `final_release_decision` keeps its signature. The only new code symbol is one small helper that names the last commit Codex reviewed.
- Plain English in every changed text; no em or en dashes. The only `CHANGELOG.md` heading added starts with `Fixed:`.
- Edit `src/superclaude/` only, then run `make sync-dev`; never stage anything under `.claude/`. `--frozen-head` runs never toggle the draft and stay as they are.

Start sha: 2b464e511cd88f23dcf455cd1c568bd60880e98a
Diff against the start snapshot: 
diff --git a/src/superclaude/pr_submit/merge_guard.py b/src/superclaude/pr_submit/merge_guard.py
index 1ff385424..239c7f610 100644
--- a/src/superclaude/pr_submit/merge_guard.py
+++ b/src/superclaude/pr_submit/merge_guard.py
@@ -556,6 +556,8 @@ class FinalEvidence:
     gate anything.
     """
 
+    # The first two and ``security_review`` never hold the release; they only name what
+    # is missing in the notes of the RELEASE answer. ``None`` still holds (unknown).
     reviews_unanswered: int | None = None  # started reviews with no attributed answer
     rereview_pending: bool | None = None
     threads_blocking: int | None = None  # fix-routed bot threads not resolved
@@ -604,9 +606,11 @@ def final_release_decision(
     """Decide the one final ready call of a guarded run: first matching row wins.
 
     This is the only function that returns ``GuardAction.RELEASE``. It takes no
-    cycle id and no round or cap input: a run that is clean at the last round
-    releases, and a run that halts at the cap never reaches it. A required fact that
-    is unknown (``None``, or a ``security_review`` outside its four values) holds with
+    cycle id and no round or cap input: a run at the last round, or one whose reviewer
+    never answered, releases when CI is green and no thread is open. An unanswered
+    review, a pending re-review and a security review that is not ``answered`` do not
+    hold; the RELEASE answer names each in ``notes``. A required fact that is unknown
+    (``None``, or a ``security_review`` outside its four values) holds with
     ``<field>_unknown``.
     """
     inert = _inert(mode, ordinal, RUN_CYCLE)
@@ -650,16 +654,8 @@ def final_release_decision(
         return GuardDecision(GuardAction.HOLD, "push_unconfirmed")
     if guard.get("ready_calls", 0) >= 1 and not guard.get("progress_since_ready"):
         return GuardDecision(GuardAction.HOLD, "redraft_without_progress")
-    if evidence.reviews_unanswered > 0:  # row 11
-        return GuardDecision(GuardAction.HOLD, "review_pending")
-    if evidence.security_review in ("pending", "unobservable"):
-        return GuardDecision(
-            GuardAction.HOLD,
-            "review_pending",
-            notes=(f"security_review_{evidence.security_review}",),
-        )
-    if evidence.rereview_pending:  # row 12
-        return GuardDecision(GuardAction.HOLD, "rereview_pending")
+    # Rows 11 and 12 (unanswered reviews, pending re-review, security review) no longer
+    # hold: they are named in the notes of the RELEASE answer below.
     if evidence.threads_blocking > 0:  # row 13
         return GuardDecision(GuardAction.HOLD, "threads_blocking")
     if evidence.threads_unanswered > 0:  # row 14
@@ -668,7 +664,18 @@ def final_release_decision(
         not vacuous and evidence.ci_green_sha != expected
     ):  # row 15
         return GuardDecision(GuardAction.HOLD, "head_mismatch")
-    return GuardDecision(GuardAction.RELEASE, "final", cause=PURPOSE_FINAL)  # row 16
+    missing = (
+        ("review_unanswered", evidence.reviews_unanswered > 0),
+        ("rereview_pending", evidence.rereview_pending),
+        (
+            f"security_review_{evidence.security_review}",
+            evidence.security_review in ("pending", "unobservable"),
+        ),
+    )
+    notes = tuple(note for note, is_missing in missing if is_missing)
+    return GuardDecision(
+        GuardAction.RELEASE, "final", cause=PURPOSE_FINAL, notes=notes
+    )  # row 16
 
 
 def checkpoint_decision(

Codegraph context:
index_state=fresh checked_at=2026-12-19T22:06:26Z worktree_root=/home/coder/workspaces/worktrees/IronClaude/issue-1549 projectPath=/home/coder/workspaces/worktrees/IronClaude/issue-1549
call codegraph only when index_state: fresh, never to widen scope
Q2b dependents of final_release_decision not in the touched set (codegraph_callers, confirmed by Read): tests/pr_submit/test_merge_guard.py (`final`, line 1164), tests/pr_submit/test_merge_guard_scenarios.py (`final_release` 633, `_ready_call` 594), src/superclaude/pr_submit/__init__.py (re-export). The tests that pin the removed holds are updated by Tasks 3 and 4 of the plan; the docs by Task 9; the prose by Tasks 6 and 7.

Delta diff from the previous reviewed tree (empty on the first review): (empty)
Earlier blocking findings of this start (empty on the first review): (empty)
Saved-probe re-check hit locations (may be empty): (none)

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
