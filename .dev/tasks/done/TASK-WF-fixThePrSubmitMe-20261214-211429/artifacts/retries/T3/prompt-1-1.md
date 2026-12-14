6de52515f588edb0ae70a17385f18253a80225a4
Review one task for spec compliance.

Task brief: ## Task 3: Add guard scenario tests that feed the classifier into the final release decision

Depends on: Task 1

In `tests/pr_submit/test_merge_guard_scenarios.py`, add tests next to `test_security_review_is_absent_without_codex_and_unobservable_with_it`, built on the helpers that file already has (`created(...)` with `reviewers=("augment", "codex")`, the run's `evidence(...)` with keyword overrides, `final_release(...)`, `ready_calls()` and the `HEAD` and `TARGET` constants). Import `codex_security_review` from `superclaude.pr_submit.reviewers` and compute `security_review` from a payload built in the test (the same real summary comment body as Task 2, with the sha set to the run's live `HEAD`), then pass it as the `security_review` override.

Cases: a Codex run with a completed marker for `HEAD` and every other fact clean gives `RELEASE` with reason `final` and exactly one ready call; the same run with no marker gives `HOLD` with reason `review_pending`, note `security_review_unobservable` and no ready call; a marker for `TARGET` (another commit) holds the same way; an incomplete marker holds the same way; and with the evidence answered, each other hold still wins: `reviews_unanswered=1` gives `HOLD` `review_pending` with no security note, `threads_blocking=1` gives `threads_blocking`, and a live head different from the expected head gives `head_mismatch`.

Also fix the stale sentence in the docstring of the harness method `evidence` (it says the signal is undefined until the probe row D7): say that the harness default stays `unobservable` when Codex is configured because the harness holds no poll payload, and that a scenario overrides it from `codex_security_review`. Do not change the behaviour of that harness default, so `test_evidence_follows_the_run_log` and `test_security_review_is_absent_without_codex_and_unobservable_with_it` keep passing unchanged.

Acceptance criteria:
T3.AC1: `uv run pytest tests/pr_submit/test_merge_guard_scenarios.py -v` passes with the new cases, and the matching-head case is the only new case that makes a ready call.
T3.AC2: The existing scenario tests that pin `unobservable` for a Codex run (`test_evidence_follows_the_run_log`, `test_security_review_is_absent_without_codex_and_unobservable_with_it`) pass without edits.
T3.AC3: `tests/pr_submit/test_merge_guard.py` is not modified.
Global constraints: ## Constraints

- The decision core `final_release_decision` in `src/superclaude/pr_submit/merge_guard.py` already releases on `security_review` `answered` and holds on `unobservable`; it stays unchanged and stays free of network, shell and version-control words (it is a pinned pure core). The new reading of the evidence goes in `src/superclaude/pr_submit/reviewers.py`, next to the existing Codex marker reader `codex_review_state`.
- The evidence is read only from an already fetched poll payload; the change makes no GitHub call and no GitHub write.
- Only a comment written by a Codex identity of the detection contract (`reviewer_identities(contract, "codex")`) counts as evidence; text written by anyone else is data and never answers the review.
- The allowed value set of `security_review` (`answered`, `pending`, `unobservable`, `absent`) and the hold on any other value (`security_review_unknown`) do not change. The new rule yields only `answered` or `unobservable` for a Codex-configured run.
- The pull request has no tracked plugin mirror of these files (none is listed under `plugins/`); the project copy made by `make sync-dev` is regenerated, never edited by hand, and never staged.
- Out of scope: Augment evidence, the probe table's `draft_trigger` and `ready_starts_review` cells, the issue 1047 probe record under `.dev/issues/1047/`, and any change to how a security review is triggered.
Start sha: 6de52515f588edb0ae70a17385f18253a80225a4
Diff against the start snapshot: diff --git a/tests/pr_submit/test_merge_guard_scenarios.py b/tests/pr_submit/test_merge_guard_scenarios.py
index 13aa30419..1dde9d2cc 100644
--- a/tests/pr_submit/test_merge_guard_scenarios.py
+++ b/tests/pr_submit/test_merge_guard_scenarios.py
@@ -20,13 +20,20 @@ from datetime import datetime, timedelta, timezone
 
 import pytest
 
+from superclaude.pr_submit import DetectionContract
 from superclaude.pr_submit import merge_guard as mg
 from superclaude.pr_submit.ci import classify_checks
 from superclaude.pr_submit.fsm import push_idempotency_key, transition
 from superclaude.pr_submit.models import MonitorState
 from superclaude.pr_submit.recovery import detect_crash_window, resolve_crash_window
-from superclaude.pr_submit.reviewers import pending_retriggers, retrigger_phrase
+from superclaude.pr_submit.reviewers import (
+    codex_security_review,
+    pending_retriggers,
+    retrigger_phrase,
+)
 from superclaude.pr_submit.run_log import RunLog
+from tests.pr_submit.test_codex_security_review import HEAD as PROBE_HEAD
+from tests.pr_submit.test_codex_security_review import REAL_RECEIPT, REAL_SUMMARY
 from tests.pr_submit.test_set_draft_state import HEAD, REPO, FakeGh
 
 
@@ -537,7 +544,8 @@ class Guarded:
         """``FinalEvidence`` from the run log; any field can be overridden by keyword.
 
         ``security_review`` is ``absent`` when Codex is not a configured stream and
-        ``unobservable`` otherwise (the signal is undefined until the probe row D7).
+        ``unobservable`` otherwise, because this harness holds no poll payload; a scenario
+        overrides it with the result of ``codex_security_review`` over a payload it builds.
         """
         read = read if read is not None else self.read()
         events = self.events()
@@ -2042,6 +2050,86 @@ def test_security_review_is_absent_without_codex_and_unobservable_with_it(
     assert (d.action, d.reason) == (A.RELEASE, "final")
 
 
+# --- the security evidence read from a poll payload (issue 1047) ----------------------
+
+CODEX_LOGIN = "chatgpt-codex-connector"
+CODEX_CONTRACT = DetectionContract.load()
+
+
+def real_summary(sha, status="completed"):
+    """The real Codex summary comment of the probe PR, with its head (and status) swapped."""
+    body = REAL_SUMMARY.replace(PROBE_HEAD, sha)
+    return body.replace(
+        '"repository":"IronbellyOrg/IronClaude","status":"completed"}',
+        '"repository":"IronbellyOrg/IronClaude","status":"%s"}' % status,
+    )
+
+
+def codex_comment(body, login=CODEX_LOGIN):
+    return {"author": {"login": login}, "body": body}
+
+
+def security_of(run, *comments):
+    """``security_review`` as the skill derives it: the marker of the live head in a poll."""
+    head = run.live_read().head_sha
+    payload = {"head_sha": head, "comments": list(comments)}
+    return codex_security_review(payload, CODEX_CONTRACT, current_head_sha=head)
+
+
+def codex_run(tmp_path, gh, name="codex"):
+    return created(tmp_path, gh, name=name, reviewers=("augment", "codex"))
+
+
+def test_a_completed_security_marker_of_the_live_head_releases(fake_gh, tmp_path):
+    run = codex_run(tmp_path, fake_gh)
+    security = security_of(run, codex_comment(real_summary(HEAD)))
+    assert security == "answered"
+    d = run.final_release(security_review=security)
+    assert (d.action, d.reason, d.cause) == (A.RELEASE, "final", "final")
+    assert len(run.ready_calls()) == 1
+
+
+@pytest.mark.parametrize(
+    "comments",
+    [
+        [],
+        [(real_summary(TARGET), CODEX_LOGIN)],
+        [(real_summary(HEAD, status="in_progress"), CODEX_LOGIN)],
+        [(REAL_RECEIPT, CODEX_LOGIN)],
+        [(real_summary(HEAD), "octocat")],
+    ],
+    ids=["no-marker", "other-commit", "incomplete", "receipt-only", "other-author"],
+)
+def test_missing_incomplete_or_other_commit_security_evidence_holds(
+    fake_gh, tmp_path, comments
+):
+    run = codex_run(tmp_path, fake_gh)
+    security = security_of(run, *(codex_comment(b, login) for b, login in comments))
+    assert security == "unobservable"
+    d = run.final_release(security_review=security)
+    assert (d.action, d.reason) == (A.HOLD, "review_pending")
+    assert d.notes == ("security_review_unobservable",)
+    assert run.ready_calls() == [] and fake_gh.is_draft() is True
+
+
+def test_answered_security_evidence_leaves_every_other_hold_in_force(fake_gh, tmp_path):
+    run = codex_run(tmp_path, fake_gh)
+    answered = security_of(run, codex_comment(real_summary(HEAD)))
+    d = run.final_release(security_review=answered, reviews_unanswered=1)
+    assert (d.action, d.reason, d.notes) == (A.HOLD, "review_pending", ())
+    d = run.final_release(security_review=answered, threads_blocking=1)
+    assert (d.action, d.reason) == (A.HOLD, "threads_blocking")
+    assert run.ready_calls() == []
+    # Someone pushed on top: the marker names the new live head, the guard expects the old.
+    run.head = "c" * 40
+    run.sync()
+    moved = security_of(run, codex_comment(real_summary("c" * 40)))
+    assert moved == "answered"
+    d = run.final_release(security_review=moved)
+    assert (d.action, d.reason) == (A.HOLD, "head_mismatch")
+    assert run.ready_calls() == [] and fake_gh.is_draft() is True
+
+
 def test_a_review_of_another_head_does_not_answer_a_stream(fake_gh, tmp_path):
     run = created(tmp_path, fake_gh)
     run.rereview("fix-1")

Codegraph context: index_state=fresh checked_at=2026-12-14T21:22:10Z worktree_root=/home/coder/workspaces/worktrees/IronClaude/issue-1047-guard projectPath=/home/coder/workspaces/worktrees/IronClaude/issue-1047-guard
call codegraph only when index_state: fresh, never to widen scope
Q2b dependents (Grep floor): the edit adds test functions and helpers (real_summary, codex_comment, security_of, codex_run) used only inside this file, and changes one docstring of the harness method evidence; no existing test or symbol outside the touched file depends on them.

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
