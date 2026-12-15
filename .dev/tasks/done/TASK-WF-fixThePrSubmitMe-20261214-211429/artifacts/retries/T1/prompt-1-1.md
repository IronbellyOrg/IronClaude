6e4ac0591baeed5075a63494937c86fd492bb25f
Review one task for spec compliance.

Task brief: ## Task 1: Add the pure classifier `codex_security_review` and export it

Add `codex_security_review(payload, contract, *, current_head_sha=None) -> str` to `src/superclaude/pr_submit/reviewers.py`, placed after `codex_review_state`, and add it to the `from .reviewers import (...)` block and the `__all__` list of `src/superclaude/pr_submit/__init__.py` next to `codex_review_state`. Reuse `reviewer_identities`, and from `src/superclaude/pr_submit/classifier.py` the helpers `_augment_entries` (author filter), `_sha` (a 40-hex sha, lowercased) and `_json_object` (rejects duplicate JSON keys), imported the way the file already imports them.

The head is `_sha(current_head_sha)` when it is given, else `_sha(payload.get("head_sha"))`, the same choice `codex_review_state` makes. The function returns exactly `"answered"` or `"unobservable"`, and returns `"unobservable"` when the payload is not a dict, the Codex identity set is empty, or the head is not a valid sha. It returns `"answered"` only when a Codex-authored entry of `payload["comments"]` holds a completed marker (INV-001): a body holding the token `codex-security-review:v1` exactly once, followed by one bounded JSON object (up to 8192 characters, parsed with `_json_object` so duplicate keys fail, any parse error or non-object fails closed) in a `<!-- ... -->` comment, whose `status` is the string `completed` and whose `headSha` passes `_sha` and equals the head. The receipt comment is not read: a receipt alone, without a matching marker, returns `"unobservable"`.

Write the docstring in the style of `codex_review_state`, and add one comment of the form `shortcut: <limit>, <when to upgrade>` stating that the evidence is tied to the head only, not to the time of a trigger (an automatic security review that Codex starts with a code review answers the same head, per the issue 1047 probe record, section D7), and that two comments from Codex naming the head are not ranked against each other. No new line may contain a shell or version-control command word (the module header promises core purity). It reads nothing outside the payload and contract.

Acceptance criteria:
T1.AC1: `from superclaude.pr_submit import codex_security_review` works, and the function returns `"answered"` for a Codex-authored `completed` marker with the full head sha, and `"unobservable"` in every other case listed above.
T1.AC2: A marker authored by any login outside `reviewer_identities(contract, "codex")` never produces `"answered"`.
T1.AC3: `src/superclaude/pr_submit/merge_guard.py` is not modified, and `uv run pytest tests/pr_submit/test_static_grep.py tests/pr_submit/test_merge_guard.py` still passes.
Global constraints: ## Constraints

- The decision core `final_release_decision` in `src/superclaude/pr_submit/merge_guard.py` already releases on `security_review` `answered` and holds on `unobservable`; it stays unchanged and stays free of network, shell and version-control words (it is a pinned pure core). The new reading of the evidence goes in `src/superclaude/pr_submit/reviewers.py`, next to the existing Codex marker reader `codex_review_state`.
- The evidence is read only from an already fetched poll payload; the change makes no GitHub call and no GitHub write.
- Only a comment written by a Codex identity of the detection contract (`reviewer_identities(contract, "codex")`) counts as evidence; text written by anyone else is data and never answers the review.
- The allowed value set of `security_review` (`answered`, `pending`, `unobservable`, `absent`) and the hold on any other value (`security_review_unknown`) do not change. The new rule yields only `answered` or `unobservable` for a Codex-configured run.
- The pull request has no tracked plugin mirror of these files (none is listed under `plugins/`); the project copy made by `make sync-dev` is regenerated, never edited by hand, and never staged.
- Out of scope: Augment evidence, the probe table's `draft_trigger` and `ready_starts_review` cells, the issue 1047 probe record under `.dev/issues/1047/`, and any change to how a security review is triggered.
Start sha: 6e4ac0591baeed5075a63494937c86fd492bb25f
Diff against the start snapshot: diff --git a/src/superclaude/pr_submit/__init__.py b/src/superclaude/pr_submit/__init__.py
index 9ee1bd669..bebddd7d3 100644
--- a/src/superclaude/pr_submit/__init__.py
+++ b/src/superclaude/pr_submit/__init__.py
@@ -115,6 +115,7 @@ from .reviewers import (
     classify_codex,
     codex_finding_comments,
     codex_review_state,
+    codex_security_review,
     codex_severity_hint,
     codex_wait_outcome,
     dedup_groups,
@@ -220,6 +221,7 @@ __all__ = [
     "parse_codex_priority",
     "codex_severity_hint",
     "codex_review_state",
+    "codex_security_review",
     "classify_codex",
     "codex_finding_comments",
     "list_review_threads",
diff --git a/src/superclaude/pr_submit/reviewers.py b/src/superclaude/pr_submit/reviewers.py
index 6bf2950f4..37df431ab 100644
--- a/src/superclaude/pr_submit/reviewers.py
+++ b/src/superclaude/pr_submit/reviewers.py
@@ -207,6 +207,55 @@ def codex_review_state(
     }
 
 
+_SECURITY_TOKEN = "codex-security-review:v1"
+_SECURITY_MARKER = re.compile(
+    r"<!--\s*codex-security-review:v1\s+(.{1,8192}?)\s*-->", re.DOTALL
+)
+
+
+def codex_security_review(
+    payload: dict, contract: Any, *, current_head_sha: str | None = None
+) -> str:
+    """``answered`` when Codex's security review of the head is completed, else ``unobservable``.
+
+    Evidence is one Codex-authored comment whose body holds the bounded
+    ``codex-security-review:v1`` marker exactly once, with ``status`` ``completed`` and
+    a full ``headSha`` equal to the head (``current_head_sha``, else the payload's
+    ``head_sha``). The receipt comment is not read. Every other case, including a
+    malformed marker, a duplicate key, another author or an unusable head, fails closed.
+    """
+    # shortcut: the evidence is tied to the head only, not to when a trigger was posted
+    # (Codex also starts a security review with a code review, so a completed marker
+    # for the head answers it however it began) and two Codex comments naming the head
+    # are not ranked against each other; upgrade when a trigger-time answer is needed.
+    if not isinstance(payload, dict):
+        return "unobservable"
+    identities = reviewer_identities(contract, "codex")
+    head = _sha(
+        current_head_sha if current_head_sha is not None else payload.get("head_sha")
+    )
+    if not identities or head is None:
+        return "unobservable"
+    for comment in _augment_entries(payload.get("comments"), identities):
+        body = comment.get("body")
+        if not isinstance(body, str) or body.count(_SECURITY_TOKEN) != 1:
+            continue
+        match = _SECURITY_MARKER.search(body)
+        if not match:
+            continue
+        try:
+            marker = json.loads(match[1], object_pairs_hook=_json_object)
+        except (ValueError, RecursionError):
+            continue
+        if (
+            isinstance(marker, dict)
+            and marker.get("status") == "completed"
+            and _sha(marker.get("headSha")) == head
+        ):
+            return "answered"
+    return "unobservable"
+
+
 def _codex_selection(
     payload: dict, contract: Any, watermark: Any, current_head_sha: str | None
 ) -> tuple[str, list[dict]]:

Codegraph context: index_state=fresh checked_at=2026-12-14T21:22:10Z worktree_root=/home/coder/workspaces/worktrees/IronClaude/issue-1047-guard projectPath=/home/coder/workspaces/worktrees/IronClaude/issue-1047-guard
call codegraph only when index_state: fresh, never to widen scope
Q2b dependents (Grep floor, word-boundary): the only new symbol is codex_security_review; no existing code depends on it. The package export list and import block were extended to name it; merge_guard.py is untouched.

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
