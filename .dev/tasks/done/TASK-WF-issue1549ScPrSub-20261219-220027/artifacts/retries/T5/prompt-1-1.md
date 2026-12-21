f2b6936873e807f637c7704f3d4b415c3dc04e25
Review one task for spec compliance.

Task brief: 
## Task 5: Add one test of `last_codex_reviewed_head`

Depends on: Task 2

In `tests/pr_submit/test_codex_security_review.py`, add one small test using the file's `comment`, `completed` and `payload` helpers: a payload with a completed marker of an older head and then a completed marker of a later head returns the later head, a payload whose only marker is `in_progress` or whose author is not Codex returns `None`.

Acceptance criteria:
- T5.AC1: `uv run pytest tests/pr_submit/test_codex_security_review.py` passes with the one added test, and the test fails if the function returns the first marker instead of the last.

Global constraints: 
- Build small (Clay's order, in the source): reuse, delete first, no new wait loop, timer, flag, script, rules file or reference page; one small test per behaviour in the existing test file; no test that pins the wording of skill prose; no per-verb tables in prose. Do not follow `/sc:iteration-plan` or `/sc:iteration-clickup`.
- `FinalEvidence` keeps its fields and `final_release_decision` keeps its signature. The only new code symbol is one small helper that names the last commit Codex reviewed.
- Plain English in every changed text; no em or en dashes. The only `CHANGELOG.md` heading added starts with `Fixed:`.
- Edit `src/superclaude/` only, then run `make sync-dev`; never stage anything under `.claude/`. `--frozen-head` runs never toggle the draft and stay as they are.

Start sha: f2b6936873e807f637c7704f3d4b415c3dc04e25
Diff against the start snapshot: 
diff --git a/tests/pr_submit/test_codex_security_review.py b/tests/pr_submit/test_codex_security_review.py
index 7c328d1bc..832a5c137 100644
--- a/tests/pr_submit/test_codex_security_review.py
+++ b/tests/pr_submit/test_codex_security_review.py
@@ -12,7 +12,11 @@ from types import SimpleNamespace
 
 import pytest
 
-from superclaude.pr_submit import DetectionContract, codex_security_review
+from superclaude.pr_submit import (
+    DetectionContract,
+    codex_security_review,
+    last_codex_reviewed_head,
+)
 
 CONTRACT = DetectionContract.load()
 CODEX = "chatgpt-codex-connector"
@@ -215,3 +219,15 @@ def test_a_non_string_body_is_skipped():
         payload(comment(None), comment(["x"]), comment(REAL_SUMMARY)), CONTRACT
     )
     assert got == "answered"
+
+
+def test_the_last_completed_marker_names_the_last_head_codex_reviewed():
+    unfinished = marker('{"headSha":"%s","status":"in_progress"}' % ("c" * 40))
+    comments = (
+        comment(completed(OTHER)),
+        comment(completed(HEAD)),
+        comment(unfinished),
+        comment(completed("d" * 40), login="octocat"),
+    )
+    assert last_codex_reviewed_head(payload(*comments), CONTRACT) == HEAD
+    assert last_codex_reviewed_head(payload(comment(unfinished)), CONTRACT) is None

Codegraph context:
index_state=fresh checked_at=2026-12-19T22:06:26Z worktree_root=/home/coder/workspaces/worktrees/IronClaude/issue-1549 projectPath=/home/coder/workspaces/worktrees/IronClaude/issue-1549
call codegraph only when index_state: fresh, never to widen scope
Q2b: the task changes a test file only; it imports `last_codex_reviewed_head` from superclaude.pr_submit (added by Task 2) and reuses the file's helpers `comment`, `completed`, `marker`, `payload`. Evidence the orchestrator ran (re-check it): `uv run pytest tests/pr_submit/test_codex_security_review.py` gives 46 passed.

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
