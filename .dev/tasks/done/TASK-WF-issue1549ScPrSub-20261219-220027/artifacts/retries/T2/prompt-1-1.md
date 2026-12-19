e861d86d073b8de9e2435de207db5e6b002aa816
Review one task for spec compliance.

Task brief: 
## Task 2: Add `last_codex_reviewed_head` beside `codex_security_review`

In `src/superclaude/pr_submit/reviewers.py`, move the marker loop of `codex_security_review` (lines 217 to 257) into one private helper that returns the full head SHA of every completed `codex-security-review:v1` marker of a Codex-authored comment, in comment order. `codex_security_review` answers `answered` when the head it checks is in that list and `unobservable` otherwise, with the same results as today for every input (a payload that is not a dict, no Codex identity, an unusable head, a malformed or duplicate marker, another author). Add `last_codex_reviewed_head(payload, contract)` that returns the last entry of the list or `None`. Add a one-line `shortcut:` comment that comment order stands for time order and a marker timestamp is the upgrade. Export the new function in `src/superclaude/pr_submit/__init__.py` (the import list and `__all__`, next to `codex_security_review`).

Acceptance criteria:
- T2.AC1: `uv run pytest tests/pr_submit/test_codex_security_review.py` passes unchanged, so `codex_security_review` and its caller `fresh_poll_evidence` (reviewers.py line 288) behave as before.
- T2.AC2: `from superclaude.pr_submit import last_codex_reviewed_head` works, and the function returns `None` when no completed marker exists.

Global constraints: 
- Build small (Clay's order, in the source): reuse, delete first, no new wait loop, timer, flag, script, rules file or reference page; one small test per behaviour in the existing test file; no test that pins the wording of skill prose; no per-verb tables in prose. Do not follow `/sc:iteration-plan` or `/sc:iteration-clickup`.
- `FinalEvidence` keeps its fields and `final_release_decision` keeps its signature. The only new code symbol is one small helper that names the last commit Codex reviewed.
- Plain English in every changed text; no em or en dashes. The only `CHANGELOG.md` heading added starts with `Fixed:`.
- Edit `src/superclaude/` only, then run `make sync-dev`; never stage anything under `.claude/`. `--frozen-head` runs never toggle the draft and stay as they are.

Start sha: e861d86d073b8de9e2435de207db5e6b002aa816
Diff against the start snapshot: 
diff --git a/src/superclaude/pr_submit/reviewers.py b/src/superclaude/pr_submit/reviewers.py
index be420a467..7d92de389 100644
--- a/src/superclaude/pr_submit/reviewers.py
+++ b/src/superclaude/pr_submit/reviewers.py
@@ -231,12 +231,22 @@ def codex_security_review(
     # are not ranked against each other; upgrade when a trigger-time answer is needed.
     if not isinstance(payload, dict):
         return "unobservable"
-    identities = reviewer_identities(contract, "codex")
     head = _sha(
         current_head_sha if current_head_sha is not None else payload.get("head_sha")
     )
-    if not identities or head is None:
-        return "unobservable"
+    if head is not None and head in _completed_security_heads(payload, contract):
+        return "answered"
+    return "unobservable"
+
+
+def _completed_security_heads(payload: dict, contract: Any) -> list[str]:
+    """Full head SHA of every completed Codex security marker, in comment order."""
+    # shortcut: comment order stands for time order, so "last" is the last comment in
+    # the poll; upgrade to the marker's own timestamp if a poll ever returns them unordered.
+    identities = reviewer_identities(contract, "codex")
+    heads = []
+    if not identities or not isinstance(payload, dict):
+        return heads
     for comment in _augment_entries(payload.get("comments"), identities):
         body = comment.get("body")
         if not isinstance(body, str) or body.count(_SECURITY_TOKEN) != 1:
@@ -248,13 +258,17 @@ def codex_security_review(
             marker = json.loads(match[1], object_pairs_hook=_json_object)
         except (ValueError, RecursionError):
             continue
-        if (
-            isinstance(marker, dict)
-            and marker.get("status") == "completed"
-            and _sha(marker.get("headSha")) == head
-        ):
-            return "answered"
-    return "unobservable"
+        if isinstance(marker, dict) and marker.get("status") == "completed":
+            head = _sha(marker.get("headSha"))
+            if head is not None:
+                heads.append(head)
+    return heads
+
+
+def last_codex_reviewed_head(payload: dict, contract: Any) -> str | None:
+    """The head Codex last completed a security review of, or ``None`` when none did."""
+    heads = _completed_security_heads(payload, contract)
+    return heads[-1] if heads else None
 
 
 def open_bot_threads(
diff --git a/src/superclaude/pr_submit/__init__.py b/src/superclaude/pr_submit/__init__.py
index 488b72516..deb8eee79 100644
--- a/src/superclaude/pr_submit/__init__.py
+++ b/src/superclaude/pr_submit/__init__.py
@@ -120,6 +120,7 @@ from .reviewers import (
     codex_wait_outcome,
     dedup_groups,
     fresh_poll_evidence,
+    last_codex_reviewed_head,
     list_review_threads,
     merge_wait,
     open_bot_threads,
@@ -232,6 +233,7 @@ __all__ = [
     "merge_wait",
     "open_bot_threads",
     "fresh_poll_evidence",
+    "last_codex_reviewed_head",
     "dedup_groups",
     "pending_retriggers",
     # severity routing

Codegraph context:
index_state=fresh checked_at=2026-12-19T22:06:26Z worktree_root=/home/coder/workspaces/worktrees/IronClaude/issue-1549 projectPath=/home/coder/workspaces/worktrees/IronClaude/issue-1549
call codegraph only when index_state: fresh, never to widen scope
Q2b dependents not in the touched set (codegraph_callers on codex_security_review, confirmed by Read): fresh_poll_evidence (reviewers.py, same file, calls codex_security_review unchanged), tests/pr_submit/test_codex_security_review.py (many direct callers, unchanged and run: 17 passed or more), tests/pr_submit/test_merge_guard_scenarios.py (`security_of`, 2073). The new function is tested by Task 5.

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
