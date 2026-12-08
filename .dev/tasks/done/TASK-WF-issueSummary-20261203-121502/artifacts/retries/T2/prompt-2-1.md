1e975f37f886699b52cd74510c7f631d88d718d1
Review one task for spec compliance.

Task brief: Task 2 of the plan /home/coder/workspaces/worktrees/IronClaude/issue-799/.dev/tasks/to-do/TASK-WF-issueSummary-20261203-121502/TASK-WF-issueSummary-20261203-121502.md ("## Task 2: Tell the same agent to start round n on branch `issue-<N>-r<n>`"). Read that section from the plan: its body and its two "Acceptance criteria" bullets are the task text; AC ids are T2.AC1 (the bullet holds the branch name `issue-<N>-r<n>`, the words "from the current base", "same worktree" and "leaving the merged branch untouched") and T2.AC2 (the run-workflow-then-implement sentence is still found as one contiguous string, and "It creates no Task and starts no worker, and it never uses `continue.md`" is unchanged). Only Task 2 is in scope; Task 1 was already reviewed; Tasks 3 and 4 are not done yet.
Global constraints: the plan's "## Constraints" section in the same plan file (four bullets, quoted there).
Start sha: 1e975f37f886699b52cd74510c7f631d88d718d1
Diff against the start snapshot: run `git diff 1e975f37f886699b52cd74510c7f631d88d718d1 -- src/superclaude/core/WORKER-CONTRACT.md tests/skills/test_worker_contract.py` in /home/coder/workspaces/worktrees/IronClaude/issue-799 (read-only; it prints one removed and one added line, the "**Not-done result.**" bullet near line 423). Codegraph context: index_state: stale, checked_at 2026-12-03T12:23Z, worktree_root /home/coder/workspaces/worktrees/IronClaude/issue-799, projectPath /home/coder/workspaces/worktrees/IronClaude/issue-799; call codegraph only when index_state: fresh, never to widen scope. Q2b ran on the Grep/Read floor: the dependents of this edit are the pinned phrase lists `_PM_PHRASES["not_done"]` and `_PM_PHRASES["exception_limits"]` and `test_post_merge_finish_has_no_terminal_send_text_and_adds_no_task` in tests/skills/test_worker_contract.py (not in the diff); the round rule comes from src/superclaude/cli/issue_pipeline/templates/worker-brief.txt line 39.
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
