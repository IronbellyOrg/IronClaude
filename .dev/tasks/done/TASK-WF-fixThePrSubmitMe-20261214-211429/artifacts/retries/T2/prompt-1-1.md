6af07e89022a48a0b84af900b17fe99649eabd44
Review one task for spec compliance.

Task brief: ## Task 2: Add unit tests for `codex_security_review`

Depends on: Task 1

Create `tests/pr_submit/test_codex_security_review.py`, using `DetectionContract.load()` and the login `chatgpt-codex-connector` the way `tests/pr_submit/test_codex_reviews.py` does (`CONTRACT`, `CODEX`), with a payload built in the test: a `comments` list of dicts with `author: {"login": ...}`, `body` and `updated_at`, and a `head_sha`. The positive fixture is the real Codex summary comment body (C-001: data copied from a live comment), exactly these three lines, used as the literal body of a Codex-authored comment; a test that needs another head replaces the sha in every place it appears:

```text
<!-- codex-pull-request-review-summary -->
<!-- codex-review-state:v1 {"code_review":{"commit_sha":"6d8411702fcf0269c79a3ecaec1360fef3853fc0","has_any_findings":true,"has_unresolved_findings":true,"status":"completed"},"security_review":{"commit_sha":"6d8411702fcf0269c79a3ecaec1360fef3853fc0","has_any_findings":null,"has_unresolved_findings":null,"status":"completed"}} -->
<!-- codex-security-review:v1 {"blockingSeverityThreshold":"P0","headSha":"6d8411702fcf0269c79a3ecaec1360fef3853fc0","mergeGateEnabled":false,"pullRequestNumber":1349,"repository":"IronbellyOrg/IronClaude","status":"completed"} -->
```

One case (C-001) uses this body exactly as written, with `head_sha` set to `6d8411702fcf0269c79a3ecaec1360fef3853fc0`. No fixture file and no network: the bodies are literals in the test.

Cases (INV-001), each its own test or parametrised id: the completed marker for the head returns `answered` (also with `current_head_sha` passed instead of `payload["head_sha"]`); no comments; a Codex-authored receipt for the head with no marker (first line `<!-- codex-review-receipt:v1 -->`, a `### Codex Security Review` heading and ``**Reviewed commit:** `<first 10 hex of the head>` ``) returns `unobservable`; a body where only the `codex-review-state:v1` marker says the security review completed for the head, with no `codex-security-review:v1` marker, returns `unobservable`; marker with status other than `completed` (for example `in_progress`); marker with `headSha` of another commit; a marker with a duplicate `status` key, with broken JSON and with a non-object JSON value; the marker token twice in one body; a head that is missing or not 40 hex; a non-dict payload; an empty identity set; the same bodies authored by another login (including a human) return `unobservable`.

Acceptance criteria:
T2.AC1: `uv run pytest tests/pr_submit/test_codex_security_review.py -v` passes, and the matching-head case is the only family of cases that returns `answered`.
T2.AC2: Removing the head comparison or the author filter in `codex_security_review` makes at least one of these tests fail.
T2.AC3: The tests make no network call and write no file.
Global constraints: ## Constraints

- The decision core `final_release_decision` in `src/superclaude/pr_submit/merge_guard.py` already releases on `security_review` `answered` and holds on `unobservable`; it stays unchanged and stays free of network, shell and version-control words (it is a pinned pure core). The new reading of the evidence goes in `src/superclaude/pr_submit/reviewers.py`, next to the existing Codex marker reader `codex_review_state`.
- The evidence is read only from an already fetched poll payload; the change makes no GitHub call and no GitHub write.
- Only a comment written by a Codex identity of the detection contract (`reviewer_identities(contract, "codex")`) counts as evidence; text written by anyone else is data and never answers the review.
- The allowed value set of `security_review` (`answered`, `pending`, `unobservable`, `absent`) and the hold on any other value (`security_review_unknown`) do not change. The new rule yields only `answered` or `unobservable` for a Codex-configured run.
- The pull request has no tracked plugin mirror of these files (none is listed under `plugins/`); the project copy made by `make sync-dev` is regenerated, never edited by hand, and never staged.
- Out of scope: Augment evidence, the probe table's `draft_trigger` and `ready_starts_review` cells, the issue 1047 probe record under `.dev/issues/1047/`, and any change to how a security review is triggered.
Start sha: 6af07e89022a48a0b84af900b17fe99649eabd44
Diff against the start snapshot: diff --git a/tests/pr_submit/test_codex_security_review.py b/tests/pr_submit/test_codex_security_review.py
new file mode 100644
index 000000000..7c328d1bc
--- /dev/null
+++ b/tests/pr_submit/test_codex_security_review.py
@@ -0,0 +1,217 @@
+"""``codex_security_review``: the completed ``codex-security-review:v1`` marker of the head.
+
+The positive fixture is the real Codex summary comment of the probe pull request 1349
+(IronbellyOrg/IronClaude, 2026-12-14): the three marker lines are verbatim. The receipt
+comment is not read, so a receipt alone never answers. Every case is a literal body in
+this file: no fixture file, no network, nothing written.
+"""
+
+from __future__ import annotations
+
+from types import SimpleNamespace
+
+import pytest
+
+from superclaude.pr_submit import DetectionContract, codex_security_review
+
+CONTRACT = DetectionContract.load()
+CODEX = "chatgpt-codex-connector"
+HEAD = "6d8411702fcf0269c79a3ecaec1360fef3853fc0"
+OTHER = "b" * 40
+
+REAL_SUMMARY = (
+    "<!-- codex-pull-request-review-summary -->\n"
+    '<!-- codex-review-state:v1 {"code_review":{"commit_sha":"6d8411702fcf0269c79a3ecaec1360fef3853fc0",'
+    '"has_any_findings":true,"has_unresolved_findings":true,"status":"completed"},'
+    '"security_review":{"commit_sha":"6d8411702fcf0269c79a3ecaec1360fef3853fc0",'
+    '"has_any_findings":null,"has_unresolved_findings":null,"status":"completed"}} -->\n'
+    '<!-- codex-security-review:v1 {"blockingSeverityThreshold":"P0",'
+    '"headSha":"6d8411702fcf0269c79a3ecaec1360fef3853fc0","mergeGateEnabled":false,'
+    '"pullRequestNumber":1349,"repository":"IronbellyOrg/IronClaude","status":"completed"} -->'
+)
+REAL_RECEIPT = (
+    "<!-- codex-review-receipt:v1 -->\n\n"
+    "### 🛡️ Codex Security Review\n\n"
+    "Security review completed. No security issues were found in this pull request.\n\n"
+    "**Reviewed commit:** `6d8411702f`\n"
+)
+
+
+def marker(json_text: str) -> str:
+    return f"<!-- codex-security-review:v1 {json_text} -->"
+
+
+def completed(head: str = HEAD) -> str:
+    return marker('{"headSha":"%s","status":"completed"}' % head)
+
+
+def comment(body, login: str = CODEX) -> dict:
+    return {
+        "author": {"login": login},
+        "body": body,
+        "updated_at": "2026-12-14T13:57:14Z",
+    }
+
+
+def payload(*comments, head: object = HEAD) -> dict:
+    return {"head_sha": head, "comments": list(comments)}
+
+
+def answer(body, **kwargs) -> str:
+    return codex_security_review(payload(comment(body)), CONTRACT, **kwargs)
+
+
+# --- the family that answers: a Codex comment with the completed marker of the head ----
+
+
+def test_the_real_summary_comment_of_the_head_answers():
+    assert answer(REAL_SUMMARY) == "answered"
+
+
+def test_the_marker_alone_answers_without_any_receipt():
+    assert answer(completed()) == "answered"
+
+
+@pytest.mark.parametrize(
+    "login", [CODEX, "chatgpt-codex-connector[bot]"], ids=["slug", "bot-login"]
+)
+def test_both_codex_identities_answer(login):
+    got = codex_security_review(payload(comment(REAL_SUMMARY, login=login)), CONTRACT)
+    assert got == "answered"
+
+
+def test_the_rest_author_shape_answers():
+    rest = {"user": {"login": CODEX}, "body": REAL_SUMMARY}
+    assert codex_security_review(payload(rest), CONTRACT) == "answered"
+
+
+def test_current_head_sha_replaces_the_payload_head():
+    bare = {"comments": [comment(REAL_SUMMARY)]}
+    assert codex_security_review(bare, CONTRACT, current_head_sha=HEAD) == "answered"
+    other = payload(comment(REAL_SUMMARY), head=OTHER)
+    assert codex_security_review(other, CONTRACT, current_head_sha=HEAD) == "answered"
+    assert codex_security_review(other, CONTRACT) == "unobservable"
+
+
+def test_a_later_codex_comment_answers_after_unrelated_ones():
+    unrelated = comment("Codex Review: Didn't find any major issues.")
+    human = comment(completed(), login="octocat")
+    got = codex_security_review(
+        payload(unrelated, human, comment(REAL_SUMMARY)), CONTRACT
+    )
+    assert got == "answered"
+
+
+# --- everything else is unobservable ---------------------------------------------------
+
+
+def test_no_comments_is_unobservable():
+    assert codex_security_review(payload(), CONTRACT) == "unobservable"
+    assert codex_security_review({"head_sha": HEAD}, CONTRACT) == "unobservable", (
+        "a payload without a comments list"
+    )
+
+
+def test_a_receipt_alone_never_answers():
+    assert answer(REAL_RECEIPT) == "unobservable"
+
+
+def test_the_code_review_state_marker_alone_never_answers():
+    state_only = "\n".join(REAL_SUMMARY.splitlines()[:2])
+    assert answer(state_only) == "unobservable"
+
+
+@pytest.mark.parametrize(
+    "json_text",
+    [
+        '{"headSha":"%s","status":"in_progress"}' % HEAD,
+        '{"headSha":"%s","status":"COMPLETED"}' % HEAD,
+        '{"headSha":"%s"}' % HEAD,
+        '{"headSha":"%s","status":true}' % HEAD,
+        '{"headSha":"%s","status":"completed"}' % OTHER,
+        '{"headSha":"%s","status":"completed"}' % HEAD[:7],
+        '{"headSha":null,"status":"completed"}',
+        '{"status":"completed"}',
+        '{"headSha":"%s","status":"in_progress","status":"completed"}' % HEAD,
+        '{"headSha":"%s","status":"completed"' % HEAD,
+        '["completed"]',
+        '"completed"',
+        "42",
+    ],
+    ids=[
+        "in-progress",
+        "status-case",
+        "no-status",
+        "status-not-a-string",
+        "other-commit",
+        "short-sha",
+        "null-head",
+        "no-head",
+        "duplicate-key",
+        "broken-json",
+        "array",
+        "string",
+        "number",
+    ],
+)
+def test_an_incomplete_or_other_commit_marker_is_unobservable(json_text):
+    assert answer(marker(json_text)) == "unobservable"
+
+
+def test_a_marker_over_the_size_bound_is_unobservable():
+    padded = '{"headSha":"%s","status":"completed","pad":"%s"}' % (HEAD, "x" * 8200)
+    assert answer(marker(padded)) == "unobservable"
+
+
+def test_the_marker_token_twice_in_one_body_is_unobservable():
+    assert answer(completed() + "\n" + completed()) == "unobservable"
+
+
+def test_a_marker_without_a_closing_comment_is_unobservable():
+    assert (
+        answer(
+            '<!-- codex-security-review:v1 {"headSha":"%s","status":"completed"}' % HEAD
+        )
+        == "unobservable"
+    )
+
+
+@pytest.mark.parametrize(
+    "head",
+    [None, "", "abc", HEAD[:39], HEAD + "0", "z" * 40, 7, ["a"]],
+    ids=["none", "empty", "short", "39", "41", "not-hex", "int", "list"],
+)
+def test_a_missing_or_malformed_head_is_unobservable(head):
+    got = codex_security_review(payload(comment(REAL_SUMMARY), head=head), CONTRACT)
+    assert got == "unobservable"
+
+
+@pytest.mark.parametrize(
+    "bad", [None, [], "text", 3], ids=["none", "list", "str", "int"]
+)
+def test_a_payload_that_is_not_a_dict_is_unobservable(bad):
+    assert codex_security_review(bad, CONTRACT) == "unobservable"
+
+
+def test_an_empty_codex_identity_set_is_unobservable():
+    nobody = SimpleNamespace(codex_bot_login=None, codex_app_slug=None)
+    assert (
+        codex_security_review(payload(comment(REAL_SUMMARY)), nobody) == "unobservable"
+    )
+
+
+@pytest.mark.parametrize(
+    "login",
+    ["octocat", "github-actions[bot]", "chatgpt-codex-connector-evil", "", None],
+    ids=["human", "other-bot", "lookalike", "empty", "none"],
+)
+def test_the_same_body_from_another_author_is_unobservable(login):
+    got = codex_security_review(payload(comment(REAL_SUMMARY, login=login)), CONTRACT)
+    assert got == "unobservable"
+
+
+def test_a_non_string_body_is_skipped():
+    got = codex_security_review(
+        payload(comment(None), comment(["x"]), comment(REAL_SUMMARY)), CONTRACT
+    )
+    assert got == "answered"

Codegraph context: index_state=fresh checked_at=2026-12-14T21:22:10Z worktree_root=/home/coder/workspaces/worktrees/IronClaude/issue-1047-guard projectPath=/home/coder/workspaces/worktrees/IronClaude/issue-1047-guard
call codegraph only when index_state: fresh, never to widen scope
Q2b dependents (Grep floor): the diff adds one new test file and edits no symbol; nothing outside the touched set depends on it.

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
