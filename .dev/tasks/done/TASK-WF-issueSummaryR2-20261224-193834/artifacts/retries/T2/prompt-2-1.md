cc04755e5b9e778f7b47c3c06aa7c2e5cd9908c8
Review one task for spec compliance.

Task brief: Task T2 of the plan at /home/coder/workspaces/worktrees/IronClaude/issue-1717/.dev/tasks/to-do/TASK-WF-issueSummaryR2-20261224-193834/TASK-WF-issueSummaryR2-20261224-193834.md, section "## Task 2: Leave GLM slots out of the worker pool" (read that section: its text is the brief). Its AC ids are the bullets under its "Acceptance criteria:" in order: T2.AC1 to T2.AC4.
Global constraints: the "## Constraints" section of the same plan file.
Start sha: cc04755e5b9e778f7b47c3c06aa7c2e5cd9908c8
Diff against the start snapshot: read the whole file /home/coder/workspaces/worktrees/IronClaude/issue-1717/.dev/tasks/to-do/TASK-WF-issueSummaryR2-20261224-193834/artifacts/t2-review.diff
Codegraph context: index_state: fresh; checked_at: 2026-12-24T20:05:25Z; worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-1717; projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-1717. call codegraph only when index_state: fresh, never to widen scope. Dependents of read_env_for_pool not in the diff: src/superclaude/cli/reflect/ensemble.py (_lazy_openai_factory). The saved test run of the two folders, made with `env -u T2ProxyKey`, is /home/coder/workspaces/worktrees/IronClaude/issue-1717/.dev/tasks/to-do/TASK-WF-issueSummaryR2-20261224-193834/artifacts/t2-tests.log.
Delta diff from the previous reviewed tree (empty on the first review): read the file /home/coder/workspaces/worktrees/IronClaude/issue-1717/.dev/tasks/to-do/TASK-WF-issueSummaryR2-20261224-193834/artifacts/t2-delta.diff
Earlier blocking findings of this start (empty on the first review):
F1.1 sev=blocking trigger=B2 ac=scope at=src/superclaude/cli/swarm/transports/openai_compat.py:206 anchor=src/superclaude/skills/ccsession-tag/local-gateway-alias-proxy.py:758 chk=n,y,n,n family=overbroad-glm-claim fix=Narrow the sentence to what this function does first=A1 origin=new: The new docstring says "GLM is never picked automatically". The gateway shim still runs GLM automatically when no other model can.
Saved-probe re-check hit locations (may be empty): src/superclaude/cli/swarm/transports/openai_compat.py:206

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
