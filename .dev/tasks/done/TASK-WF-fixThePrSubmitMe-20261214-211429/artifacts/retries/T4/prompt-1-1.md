0236aa797c978cdce019bd4f09c913968494d2ea
Review one task for spec compliance.

Task brief: ## Task 4: Update `refs/merge-guard.md` and its pinned wording tests

Depends on: Task 1

Edit `src/superclaude/skills/sc-pr-submit-protocol/refs/merge-guard.md`, in three places, and update the tests that pin the old wording in `tests/pr_submit/test_merge_guard_protocol.py` in the same change so no test fails between the two edits:

- The `security_review` row of the evidence table in section 5 step 2 (line 204 on `integration`): `absent` when Codex is not configured; otherwise the result of `codex_security_review(payload, contract, current_head_sha=<live head>)` over one fresh comment poll taken right before the evidence is built (INV-002: the same poll script and flags the skill already uses for the reviewer polls, run once more at that point, because the poll that ended the Codex wait can predate Codex's security answer by up to several minutes): `answered` when a Codex-authored `codex-security-review:v1` marker with `status` `completed` and the full `headSha` names the live head, else `unobservable`, so a missing, incomplete or other-commit answer, or a security review still running at that moment, holds that round. There is no bounded wait. Keep the sentence that lists the four values and that any other value is unknown and holds `security_review_unknown`.
- The Codex security review row of the probe table in section 8 (line 395): the answer signal becomes `security_review`: `answered` from the completed `codex-security-review:v1` marker for the head on a fresh poll, else `unobservable` (INV-002); the vendor note no longer says the completion signal is unknown.
- The observation bullet "Codex security review" in section 8 (lines 409 to 415): replace the last sentence ("The code still treats `security_review` as `unobservable`; defining it is a code change, not a table edit.") with one that says the final decision now reads the `codex-security-review:v1` marker for the head through `codex_security_review`, not the receipt, and that a change of the vendor's marker format makes the guard hold until the code is updated (INV-002).

Tests in `tests/pr_submit/test_merge_guard_protocol.py`: update the assertion at lines 1208 to 1211 (the cell text that starts "`security_review`: `unobservable` until the evidence value is defined in code") to the new cell text; extend `test_the_security_review_row_names_its_four_values_and_holds_any_other` (line 234) so it also requires `codex_security_review`, `codex-security-review:v1`, `headSha` and the words `fresh` and `poll` in the evidence subsection (INV-002); keep the four-value and `security_review_unknown` assertions. Do not reword anything else that other tests in that file pin (run the whole file).

Acceptance criteria:
T4.AC1: `uv run pytest tests/pr_submit` passes, then `uv run pytest` (the full suite) passes, and `make lint` passes.
T4.AC2: After `make sync-dev`, `make verify-sync` reports the source and the project copy in agreement, and `git status` shows no staged path under the project copy folder.
T4.AC3: The reference no longer says `security_review` is `unobservable` "until then" or that defining it is a code change, and it names `codex_security_review` as the function the skill calls.
T4.AC4: `grep -n "src/superclaude" src/superclaude/skills/sc-pr-submit-protocol/refs/merge-guard.md` adds no new hit (an installed primitive must not point at a `src/superclaude/` path).
Global constraints: ## Constraints

- The decision core `final_release_decision` in `src/superclaude/pr_submit/merge_guard.py` already releases on `security_review` `answered` and holds on `unobservable`; it stays unchanged and stays free of network, shell and version-control words (it is a pinned pure core). The new reading of the evidence goes in `src/superclaude/pr_submit/reviewers.py`, next to the existing Codex marker reader `codex_review_state`.
- The evidence is read only from an already fetched poll payload; the change makes no GitHub call and no GitHub write.
- Only a comment written by a Codex identity of the detection contract (`reviewer_identities(contract, "codex")`) counts as evidence; text written by anyone else is data and never answers the review.
- The allowed value set of `security_review` (`answered`, `pending`, `unobservable`, `absent`) and the hold on any other value (`security_review_unknown`) do not change. The new rule yields only `answered` or `unobservable` for a Codex-configured run.
- The pull request has no tracked plugin mirror of these files (none is listed under `plugins/`); the project copy made by `make sync-dev` is regenerated, never edited by hand, and never staged.
- Out of scope: Augment evidence, the probe table's `draft_trigger` and `ready_starts_review` cells, the issue 1047 probe record under `.dev/issues/1047/`, and any change to how a security review is triggered.
Start sha: 0236aa797c978cdce019bd4f09c913968494d2ea
Diff against the start snapshot: diff --git a/src/superclaude/skills/sc-pr-submit-protocol/refs/merge-guard.md b/src/superclaude/skills/sc-pr-submit-protocol/refs/merge-guard.md
index 55247b299..7585f0231 100644
--- a/src/superclaude/skills/sc-pr-submit-protocol/refs/merge-guard.md
+++ b/src/superclaude/skills/sc-pr-submit-protocol/refs/merge-guard.md
@@ -201,7 +201,7 @@ stays held.
    | `threads_blocking` | A verified finding routed to a fix whose thread is not resolved. |
    | `threads_unanswered` | A bot finding root with no reply (0 after the disposition replies unless a reply failed). |
    | `pushes_unconfirmed` | A push that was initiated and neither completed nor recorded as aborted or not landed, using the crash-recovery pairing. |
-   | `security_review` | `absent` when Codex is not configured; otherwise the value the probe table (section 8) defines, `unobservable` until then. The value is one of `answered`, `pending`, `unobservable` or `absent`; any other value is unknown and holds `security_review_unknown`. |
+   | `security_review` | `absent` when Codex is not configured; otherwise the result of `codex_security_review(payload, contract, current_head_sha=<live head>)` over one fresh comment poll taken right before the evidence is built (run `scripts/poll-augment-review.sh` once more in the foreground, always `--repo "$REPO"`, because the poll that ended the Codex wait can predate Codex's security answer by several minutes): `answered` when a Codex-authored `codex-security-review:v1` marker with `status` `completed` and the full `headSha` names the live head, else `unobservable`, so a missing, incomplete or other-commit marker, or a security review still running at that moment, holds the release. There is no bounded wait, and the receipt comment is not read. The value is one of `answered`, `pending`, `unobservable` or `absent`; any other value is unknown and holds `security_review_unknown`. |
    | `ci_green_sha` | The head of the CI wait payload, only when it is non-empty, equal to the wait SHA and to the live head, and the payload holds a non-empty check list. |
    | `ci_vacuous` | True only when the required list and the all-checks list both parsed as empty on the final head. |
    | `final_head_reviewed`, `unverified_medium_plus_count` | Disclosure only: the head of each reviewer's last attributed review against the live head, and the count of unverified findings of Medium or higher. They never gate. |
@@ -392,7 +392,7 @@ documentation edit, not a code change.
 |---|---|---|---|---|
 | Augment | unknown | unknown | existing classifier | Automatic review "when a PR comes out of draft"; `auggie review` is a comment trigger. |
 | Codex code review | yes | no | existing classifier | The page states no draft behaviour; `@codex review` is a comment trigger. |
-| Codex security review | yes | no | `security_review`: `unobservable` until the evidence value is defined in code; the probe found its signature (below) | `@codex security review` is a comment trigger; the completion signal is unknown. |
+| Codex security review | yes | no | `security_review`: `answered` from the completed `codex-security-review:v1` marker for the head on a fresh poll, else `unobservable` (below) | `@codex security review` is a comment trigger. |
 | CI on this repository | yes | no | `ci_vacuous` / `ci_green_sha` | Three workflows run on `pull_request` with no draft condition and no `ready_for_review` type (files read). |
 
 What the probe observed (the cells above restate it):
@@ -411,8 +411,10 @@ What the probe observed (the cells above restate it):
   is a comment starting with `<!-- codex-review-receipt:v1 -->` and the heading "Codex Security
   Review" that names the reviewed commit, plus the `security_review` object (`commit_sha`, `status`) of
   the `codex-review-state:v1` marker. Because a code review sets that object too, only a receipt comment
-  newer than the trigger and naming the head tells a trigger's answer from an earlier one. The code still
-  treats `security_review` as `unobservable`; defining it is a code change, not a table edit.
+  newer than the trigger and naming the head tells a trigger's answer from an earlier one. The final
+  decision uses neither the receipt nor the trigger time: it reads the `codex-security-review:v1` marker
+  (`headSha`, `status`) of the head through `codex_security_review` on a fresh poll, and a change of the
+  vendor's marker format makes the guard hold until the code is updated.
 - CI: all workflows that match the changed paths ran on the draft head; the ready call, the return to
   draft and a second ready call started no run.
 - `isDraft` was correct in every read. `mergeStateStatus` said "blocked" both as a draft and as ready,
diff --git a/tests/pr_submit/test_merge_guard_protocol.py b/tests/pr_submit/test_merge_guard_protocol.py
index 6983f0e78..18dd3cb28 100644
--- a/tests/pr_submit/test_merge_guard_protocol.py
+++ b/tests/pr_submit/test_merge_guard_protocol.py
@@ -236,6 +236,15 @@ def test_the_security_review_row_names_its_four_values_and_holds_any_other():
     for value in ("answered", "pending", "unobservable", "absent"):
         assert f"`{value}`" in final, value
     assert "any other value is unknown and holds `security_review_unknown`" in final
+    # issue 1047: the value comes from the completed marker of the head on a fresh poll
+    for phrase in (
+        "`codex_security_review(payload, contract, current_head_sha=<live head>)`",
+        "one fresh comment poll taken right before the evidence is built",
+        "`codex-security-review:v1` marker",
+        "full `headSha` names the live head",
+        "There is no bounded wait",
+    ):
+        assert phrase in final, phrase
 
 
 def test_resume_runs_below_ordinal_3_and_with_the_flag_off_and_uses_published():
@@ -1205,10 +1214,15 @@ def test_the_probe_table_records_the_observed_values_of_the_2026_12_14_probe():
         "`@codex security review` is a comment trigger"
         in rows["Codex security review"][-1]
     )
-    # the code still treats the security review as unobservable (a code change defines it)
+    # issue 1047: the security review is answered by the completed marker of the head
     assert rows["Codex security review"][2].startswith(
-        "`security_review`: `unobservable` until the evidence value is defined in code"
+        "`security_review`: `answered` from the completed `codex-security-review:v1` marker"
     )
+    assert "the completion signal is unknown" not in rows["Codex security review"][-1]
+    observed_bullet = _section("Probe table").split("- Codex security review:")[1]
+    observed_bullet = observed_bullet.split("- CI:")[0]
+    assert "through `codex_security_review` on a fresh poll" in observed_bullet
+    assert "defining it is a code change" not in observed_bullet
 
 
 def test_the_rules_for_unknown_are_stated():

Codegraph context: index_state=fresh checked_at=2026-12-14T21:22:10Z worktree_root=/home/coder/workspaces/worktrees/IronClaude/issue-1047-guard projectPath=/home/coder/workspaces/worktrees/IronClaude/issue-1047-guard
call codegraph only when index_state: fresh, never to widen scope
Q2b dependents (Grep floor, word-boundary): no other file in src, docs, tests or plugins holds the replaced wording (security_review unobservable until the evidence value is defined, the completion signal is unknown, defining it is a code change); the two tests that pinned it are in the touched set and were updated.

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
