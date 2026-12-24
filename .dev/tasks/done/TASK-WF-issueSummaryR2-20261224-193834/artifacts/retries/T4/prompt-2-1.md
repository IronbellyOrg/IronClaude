2a0ab3428bef5a26c986187297bdfc902fc8716e
Review one task for spec compliance.

Task brief: Task T4 of the plan at /home/coder/workspaces/worktrees/IronClaude/issue-1717/.dev/tasks/to-do/TASK-WF-issueSummaryR2-20261224-193834/TASK-WF-issueSummaryR2-20261224-193834.md, section "## Task 4: Take GLM out of the live test model lists and prove a call by name still works" (read that section: its text is the brief). Its AC ids are the bullets under its "Acceptance criteria:" in order: T4.AC1 to T4.AC4.
Global constraints: the "## Constraints" section of the same plan file.
Start sha: 2a0ab3428bef5a26c986187297bdfc902fc8716e
Diff against the start snapshot: read the whole file /home/coder/workspaces/worktrees/IronClaude/issue-1717/.dev/tasks/to-do/TASK-WF-issueSummaryR2-20261224-193834/artifacts/t4-review.diff
Codegraph context: index_state: fresh; checked_at: 2026-12-24T20:05:25Z; worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-1717; projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-1717. call codegraph only when index_state: fresh, never to widen scope. Dependents of ClaudeProcessAdapter not in the diff: none found outside tests. The saved test runs are artifacts/t4-eval-tests.log (the T4.AC3 command) and artifacts/t4-shim-tests.log in the same plan folder. Do not rerun the two shim test files (they take about ten minutes); they are unchanged since that run.
Delta diff from the previous reviewed tree (empty on the first review): read the file /home/coder/workspaces/worktrees/IronClaude/issue-1717/.dev/tasks/to-do/TASK-WF-issueSummaryR2-20261224-193834/artifacts/t4-delta.diff
Earlier blocking findings of this start (empty on the first review):
F1.1 sev=blocking trigger=B4 ac=scope at=tests/swarm/test_e2e_real_proxy.py:323 anchor="and the comments are brought up to date" chk=n,y,n,y family=stale-aienv-comment fix=Say that GPT 6 Luna does not come from .aienv and has not been checked on this proxy; correct the heading at line 56 and the pin_model text to match covers="the comments are brought up to date" first=A1 origin=new: The test description calls gpt-6-luna "a second real .aienv model", and the heading over it says the same. The file header lists no such model in .aienv.
Saved-probe re-check hit locations (may be empty): tests/swarm/test_e2e_real_proxy.py lines 6, 11, 12, 56, 57, 77, 79, 99, 324, 349, 394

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
