f03a25d8f48c0af8c3cee5b091ee8646af642561
Review one task for spec compliance.

Task brief: ## Task 8: Update the worker-contract and lifecycle tests to the three channels

Depends on: Task 7

Edit tests/skills/test_worker_contract.py and tests/skills/test_task_workspace_lifecycle.py only. In tests/skills/test_worker_contract.py: `test_owner_records_are_given_in_chat_and_recorded_by_the_agent` (the pins near lines 4723 to 4738 for "one of these two channels, naming the exact scope" and "records without one of these two channels for that exact scope") now pin "one of these three channels" and "records without one of these three channels for that exact scope", and the decision D2 pin keeps the "extended to the dashboard channel by the owner on 2026-11-26" wording; `test_the_older_rules_carry_the_standing_order_reconciliations` (the WC-17 source-of-approval pin near line 4668) pins the sentence with the relay of the person's approval as WC-3 defines it, keeps the single "- **WC-17." line check; `test_issue_pipeline_duties_keep_production_confirmation_additions` (near line 5913) pins "or the coordinator's relay of the person's approval", "Reading a dashboard response or a relay in this flow is a code follow-up" and keeps the grant-row parenthetical and settlement-limit pins unchanged. In tests/skills/test_task_workspace_lifecycle.py, `test_session_confirmation_contract_and_documented_ruling` (lines 343 to 347) pins the new qa.md wording: the three-channel sentence of Task 3 and "a clear confirmation through any of the three channels is sufficient"; leave its other assertions. Do not weaken any check.

Acceptance criteria:
- T8.AC1: uv run pytest tests/skills/test_worker_contract.py tests/skills/test_task_workspace_lifecycle.py tests/skills/test_implement_severity_static.py passes; the two files contain no remaining pin of "one of these two channels" or "through either channel".
- T8.AC2: A throwaway mutation run (kept outside the repository, its output saved as ./artifacts/t8-mutation-check.log) shows each changed pin fails when its sentence is removed or the relay wording is dropped: the WC-3 three-channel sentence, the "records without one of these three channels" sentence, the WC-17 relay sentence, the Plan approval relay and code-follow-up sentences, and the qa.md three-channel pin.
Global constraints: - Work only in this checkout on ironbelly/issue-1223, starting from merge commit 9f048cc634d9c09236cdf9d510f58f977831a366. Never amend, rebase or rewrite that commit. The executor does not commit; after the executor and the independent final review finish, the top-level job commits this change as one separate follow-up commit with the required Co-Authored-By line, pushes only this feature branch and uses /sc:pr-submit --monitor 3. The independent final review, by fresh read-only reviewers, covers merge commit 9f048cc634d9c09236cdf9d510f58f977831a366 and this follow-up change together; the per-task reviews by fresh read-only reviewers are the executor's own, stated here once. The executor never pushes, merges, tags, releases, installs or updates a shared tool, calls Orca or binds a Run.
- Owner decision, relayed by the coordinator session COORD-IronClaude from the owner's words typed in the coordinator chat on 2026-12-08 at 00:38 UTC, and then ordered for this session by the owner in this session's own chat: "Coordinators relaying confirmations from their chat sessions from the user specific to what needs confirmed also counts. Refactor accordingly".
- Canonical wording, used verbatim wherever a task says "the canonical clause": a confirmation counts only when it is one of three channels, naming the exact scope: (a) chat, the person's own chat message in the current conversation; (b) dashboard, a dashboard response (unchanged definition); (c) relay, a coordinator's relay of the person's own confirmation from the coordinator's own chat session, which quotes the person's words and names the exact scope, recorded with the channel (relay), the relaying coordinator's name, the person's quoted words and the time. Only clause (b) waits for the release of the dashboard answer path; clauses (a) and (c) have no release gate. What never counts: another agent's message; a coordinator's own word, inference or summary; a relay that does not quote the person's words or is not specific to the exact scope; any file; silence; a generic go-ahead; an answer to a different question or a different scope; a row written by an agent's login; a row that the person's own login did not create.
- Short form, used in the restatements: "a chat message in the current conversation, a dashboard response, or a coordinator's relay of the person's own confirmation that quotes the person's words and names the exact scope".
- Change only text that states the confirmation rule, and its pins in tests. Keep every other production safeguard and every integration rule. Not edited: the S14 terminal-ask rule, the standing orders O1 to O9, WC-13, WC-20, the [ASK-RELAY] mechanism about worker asks, the Never bullet's grant-row parenthetical, imported historical .dev evidence and all code. The GitHub approval evidence of an issue plan stays as it is. Make no code change: reading a dashboard response or a relay in the plan-approval flow stays a stated code follow-up.
- Keep source and plugin mirror pairs byte-identical. Run make sync-dev, then make verify-sync. Stage .dev/tasks and the changed files explicitly; never stage generated .claude content and never run git add . Keep evidence under ./artifacts/.
Start sha: f03a25d8f48c0af8c3cee5b091ee8646af642561
Diff against the start snapshot: diff --git a/tests/skills/test_task_workspace_lifecycle.py b/tests/skills/test_task_workspace_lifecycle.py
index 477c19b9b..943505e1b 100644
--- a/tests/skills/test_task_workspace_lifecycle.py
+++ b/tests/skills/test_task_workspace_lifecycle.py
@@ -341,10 +341,15 @@ def test_session_confirmation_contract_and_documented_ruling(
 ):  # STATIC + CROSS
     qa, ledger, managed = _impl("refs/qa.md"), _impl("refs/ledger.md"), _managed()
     assert (
-        "a chat message in the current conversation, or a dashboard response"
+        "the three channels that `~/.claude/worker-contract.md` (wc-3) defines once: "
+        "a chat message in the current conversation, a dashboard response, or a "
+        "coordinator's relay of the person's own confirmation that quotes the "
+        "person's words and names the exact scope"
+    ) in qa.lower()
+    assert (
+        "a clear confirmation through any of the three channels is sufficient"
         in qa.lower()
     )
-    assert "a clear confirmation through either channel is sufficient" in qa.lower()
     assert "MUST automatically append" in qa and "MUST automatically append" in ledger
     assert "missing/ambiguous confirmation" in qa and "STOP `E-NO-RULING`" in qa
     assert "executor-invented approval" in qa and "unchanged" in qa
diff --git a/tests/skills/test_worker_contract.py b/tests/skills/test_worker_contract.py
index d00c64ac2..22416149b 100644
--- a/tests/skills/test_worker_contract.py
+++ b/tests/skills/test_worker_contract.py
@@ -4666,7 +4666,8 @@ def test_the_older_rules_carry_the_standing_order_reconciliations():
     # line is not duplicated by a merge (the checks above read only the first match)
     assert (
         "the GitHub evidence the issue-pipeline rules accept or, once the dashboard "
-        "answer path is released, the person's dashboard response as WC-3 defines it; "
+        "answer path is released, the person's dashboard response, or the "
+        "coordinator's relay of the person's approval, each as WC-3 defines it; "
         "the coordinator's own word is never the approval"
     ) in wc17
     assert sum(ln.startswith("- **WC-17.") for ln in text.splitlines()) == 1
@@ -4725,7 +4726,7 @@ def test_owner_records_are_given_in_chat_and_recorded_by_the_agent():
     assert "still written by the owner" not in text
     assert (
         "A confirmation of a Ruling, a grant row or a pass record counts only when "
-        "it is one of these two channels, naming the exact scope"
+        "it is one of these three channels, naming the exact scope"
     ) in text
     assert (
         "the person is never asked to write a file (decision D2 as amended "
@@ -4733,7 +4734,7 @@ def test_owner_records_are_given_in_chat_and_recorded_by_the_agent():
     ) in text
     assert (
         "A Ruling line, grant row or pass record that the coordinator or a worker "
-        "records without one of these two channels for that exact scope is "
+        "records without one of these three channels for that exact scope is "
         '"executor-invented approval".'
     ) in text
 
@@ -5915,7 +5916,11 @@ def test_issue_pipeline_duties_keep_production_confirmation_additions():
     plan = _bullet("- **Plan approval.**")
     assert "never the coordinator's own word" in plan
     assert "once the dashboard answer path is released" in plan
-    assert "Reading a dashboard response in this flow is a code follow-up" in plan
+    assert "or the coordinator's relay of the person's approval" in plan
+    assert (
+        "Reading a dashboard response or a relay in this flow is a code follow-up"
+        in plan
+    )
     never = _bullet("- **Never:**")
     parenthetical = (
         "post an issue write without that issue's grant row (a grant row is recorded "

Codegraph context
index_state: fresh
checked_at: 2026-12-08T01:58:55Z
worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-1223
projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-1223
call codegraph only when index_state: fresh, never to widen scope
Q2b dependents not in the diff (Grep floor: the changed text is Markdown, no symbol has call edges; files that mention the pattern below):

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
