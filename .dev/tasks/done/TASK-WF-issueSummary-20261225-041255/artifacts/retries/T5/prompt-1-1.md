c5fd224be07032e76640a4442a51aced054f5a4a
Review one task for spec compliance.

Task brief: ## Task 5: Check pull request 1761 before the commit

Depends on: Task 3, Task 4

Before the commit, check whether pull request 1761 (the fix for issue 1685) has merged (R1:F1). If it has, merge `origin/integration` in and run `uv run pytest tests/sweep tests/asks` with both changes in. If it has not, report that the work is ready and wait.

Acceptance criteria:
- (R1:F1) Pull request 1761 is checked before the commit: if merged, `uv run pytest tests/sweep tests/asks` passes with `origin/integration` merged in; if not merged, the work is reported ready and the executor waits.

AC ids in source order: T5.AC1, the one bullet. The package folder for ./artifacts/ paths is .dev/tasks/to-do/TASK-WF-issueSummary-20261225-041255/. The record of the check and of the report is saved in ./artifacts/t5-pr1761.log.
Global constraints: ## Constraints

- This plan was made on 2026-12-25 against `origin/integration` at `46dd933c7`, before the change for issue 1685 (pull request 1761, open) landed. It touches only the files each task names; if that change merges first, the same edits apply to the merged code and the tests of `tests/sweep` and `tests/asks` are run with both changes in.
- Product code changes stay inside `_bash_answers` in `src/superclaude/cli/sweep/asks.py`. No other function, module, command, flag or report format changes.
- The rule that doubtful evidence leaves a question open stays: `_ask_result_answers` and `_exited_output` in `src/superclaude/cli/sweep/asks.py` are not edited.
- No existing test is deleted or weakened. The existing test `test_a_late_reply_never_closes_an_ask_sent_after_the_job_started` in `tests/sweep/test_asks.py` keeps passing unchanged.
- Run only the affected test files while building: `uv run pytest tests/sweep/test_asks.py` and `uv run pytest tests/asks/test_decision_cursor.py`.
Start sha: c5fd224be07032e76640a4442a51aced054f5a4a
Diff against the start snapshot: 
diff --git a/.dev/tasks/to-do/TASK-WF-issueSummary-20261225-041255/artifacts/t5-pr1761.log b/.dev/tasks/to-do/TASK-WF-issueSummary-20261225-041255/artifacts/t5-pr1761.log
new file mode 100644
index 000000000..04cda5de1
--- /dev/null
+++ b/.dev/tasks/to-do/TASK-WF-issueSummary-20261225-041255/artifacts/t5-pr1761.log
@@ -0,0 +1,8 @@
+2026-12-25T04:35:30Z
+$ gh pr view 1761 --repo IronbellyOrg/IronClaude --json number,state,mergedAt,closedAt,headRefName
+{"closedAt":"2026-12-25T04:29:43Z","headRefName":"ironbelly/issue-1685","mergedAt":null,"number":1761,"state":"CLOSED"}
+$ gh pr list --repo IronbellyOrg/IronClaude --head ironbelly/issue-1685 --state all --json number,state,mergedAt,title
+[{"mergedAt":null,"number":1761,"state":"CLOSED","title":"feat(asks): let Decide answer the questions of this coordinator's workers"}]
+$ gh pr list --repo IronbellyOrg/IronClaude --search 1685 --state all --json number,state,mergedAt,headRefName --limit 10
+[{"headRefName":"ironbelly/issue-1685-b","mergedAt":null,"number":1794,"state":"OPEN"},{"headRefName":"ironbelly/issue-1700","mergedAt":"2026-12-24T23:44:58Z","number":1753,"state":"MERGED"},{"headRefName":"ironbelly/issue-1685","mergedAt":null,"number":1761,"state":"CLOSED"}]
+Result: pull request 1761 is closed and not merged; its replacement 1794 is open and not merged. Reported ready to the coordinator with question msg_1095f27441da at 2026-12-25T04:36Z; no merge of origin/integration, no commit; the executor waits for the answer.

Codegraph context
index_state: fresh
checked_at: 2026-12-25T04:29:00Z
worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-1758
projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-1758
call codegraph only when index_state: fresh, never to widen scope
Dependents not in the diff: none. The task changes no code.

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
