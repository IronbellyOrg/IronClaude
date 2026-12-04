cf72779242004dd121a5df2751421b48207118f0
Review one task for spec compliance.

Task brief: ## Task 2: Update the test that pins the push paragraph

Depends on: Task 1

In `tests/skills/test_worker_contract.py`, `test_the_push_rule_names_full_submit_and_grants_the_coordinator_nothing_on_the_pipeline` (lines 4418-4460 and following) asserts the sentence "That go is given before the commits exist. ... A worker or the coordinator never types the run line." as one string (lines 4437-4444). Change that assertion to the corrected sentence of Task 1, and add one assertion that the coordinator is still barred (the corrected sentence contains "never the coordinator") so a mutation that drops the coordinator from the prohibition fails. The pins `full-submit-exception-governed-agent`, `-never-as-worker`, `-wc9` and `-pr-top-level` (lines 93-116) and the notice sentence at line 5016 stay as they are.

Acceptance criteria:
- `uv run pytest tests/skills/test_worker_contract.py -q` passes with the corrected contract text.
- Restoring the old sentence "A worker or the coordinator never types the run line." in `src/superclaude/core/WORKER-CONTRACT.md` makes `test_the_push_rule_names_full_submit_and_grants_the_coordinator_nothing_on_the_pipeline` fail, and removing "never the coordinator" from the new sentence also makes it fail.

AC ids: T2.AC1 = bullet 1; T2.AC2 = bullet 2
Global constraints: - Text only. `src/superclaude/cli/issue_pipeline/handoff.py` (`SUBMIT_AUTHORIZED = True`) and `src/superclaude/skills/sc-issue-protocol/templates/launch-prompt.md` keep their behavior; no code change.
- The corrected text must not widen approval: the Full Submit go stays limited to a governed work agent at level `full-submit` running `/sc:pr-submit --monitor 3` in its own top-level session; every other worker and the coordinator stay barred, and a merge, a force push and a push to the default or a protected branch stay uncovered.
- Edit `src/superclaude/` sources only; never stage or edit anything under `.claude/` (run `make sync-dev` only if a later step needs the dev copy).
- Find each sentence by its content, because the line numbers in the issue have moved.
Start sha: cf72779242004dd121a5df2751421b48207118f0
Diff against the start snapshot: diff --git a/tests/skills/test_worker_contract.py b/tests/skills/test_worker_contract.py
index e8a573650..a91ddcf71 100644
--- a/tests/skills/test_worker_contract.py
+++ b/tests/skills/test_worker_contract.py
@@ -4439,9 +4439,12 @@ def test_the_push_rule_names_full_submit_and_grants_the_coordinator_nothing_on_t
         "first push, its pull request and the fast-forward fix pushes of the one "
         "`/sc:pr-submit --monitor 3` run the launched agent starts in its own "
         "top-level session; it never covers a merge, a force push, a push to the "
-        "default or a protected branch, a branch deletion or any other push. A "
-        "worker or the coordinator never types the run line."
+        "default or a protected branch, a branch deletion or any other push. No "
+        "worker other than the governed work agent at level `full-submit` types "
+        "the run line, and never the coordinator."
     ) in section
+    # the coordinator stays barred from the run line
+    assert "types the run line, and never the coordinator." in section
     assert (
         "The go ends when that run ends, when the pull request is merged or "
         "closed, or when the branch head moves to a commit the run did not make; "


Codegraph context:
index_state: fresh
checked_at: 2026-12-03T14:18:30Z
worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-1144
projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-1144
call codegraph only when index_state: fresh, never to widen scope
Q2b dependents (Grep, floor): the edited test reads src/superclaude/core/WORKER-CONTRACT.md (changed by T1); no other file references the changed assertion.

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
