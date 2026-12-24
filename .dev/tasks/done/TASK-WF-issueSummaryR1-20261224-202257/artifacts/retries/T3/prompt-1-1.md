b01ea8b94f2eea9c7cd6264cbb2e43b428ef6181
Review one task for spec compliance.

Task brief: ## Task 3: Count a stopped Dispatch as ended

In `src/superclaude/cli/sweep/classify.py`, make `_settled` also accept the Orca outcome `stopped`, keep `_SETTLED_OUTCOMES` for contract `worker_status` words, and make `_kept_conflict` return False for a stopped row.

T3.AC1: A row with outcome `stopped`, liveness `exited` and unreadable fenced evidence has lifecycle `settled`, and `observe` (`src/superclaude/cli/coord_watch/observation.py`) reads that payload as complete. The test fails before the change.
T3.AC2: A row whose exit is only claimed (liveness `exited`, outcome `in_progress`) stays `running` and unread as today.
T3.AC3: A stopped row with a kept `blocked` contract copy stays `waiting on a person`.
T3.AC4: Start state: none, launch path unchanged: src/superclaude/cli/sweep/classify.py:138
Global constraints: ## Constraints

- Do item 7 (Tasks 1 and 2) first. It must be merged before the next release.
- Add no new sweep class.
- A worker that waits for its own background jobs or helpers is never shown as waiting because its turn ended. When the log cannot show that nothing is pending, today's 45 minute rule applies.
- Run only the affected test files while building; run the full suite once, right before the commit.
- No paid or live model tests. Do not run `superclaude install` and copy nothing into `~/.claude`.
- Edit under `src/` only, never `.claude/`.
Start sha: b01ea8b94f2eea9c7cd6264cbb2e43b428ef6181
Diff against the start snapshot: the full diff is in the file /tmp/impl-1699/T3.diff (115 lines); read all of it. Repository root: /home/coder/workspaces/worktrees/IronClaude/issue-1699.
Codegraph context
index_state: fresh; checked_at: 2026-12-24T20:30:16Z; worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-1699; projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-1699
call codegraph only when index_state: fresh, never to widen scope
Q2b found no dependent outside the diff that the change breaks.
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
