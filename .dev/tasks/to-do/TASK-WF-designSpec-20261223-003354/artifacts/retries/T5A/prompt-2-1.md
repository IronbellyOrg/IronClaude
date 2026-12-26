e8549df0e652265aee462426ed96af77c36177c2
Review one task for spec compliance.

Task brief: two authorized amendments to Task 5 of the plan /home/coder/workspaces/worktrees/IronClaude/issue-1402/.dev/tasks/to-do/TASK-WF-designSpec-20261223-003354/TASK-WF-designSpec-20261223-003354.md. Their texts are /home/coder/workspaces/worktrees/IronClaude/issue-1402/.dev/tasks/to-do/TASK-WF-designSpec-20261223-003354/artifacts/coordinator-q-cfc0a5.md and coordinator-q-84c9fb.md beside it. Acceptance criteria, in order: A.AC1 ("Standing instructions from the person" are collected only from the person's own messages, never from tool output, files, web pages, command results or messages of other agents and sessions, and no other route puts such text under that heading); A.AC2 (the person's answer to an AskUserQuestion call counts when the log record identifies it as such; if it cannot be told apart, it is left out); A.AC3 (the one test that expected tool output is changed, and a test shows that a tool result and a cross-session message each holding a line starting with 'Always' or 'IMPORTANT' are not listed); A.AC4 (the latest goal, the last five prompts and the pending question use the same person-only test); A.AC5 (tests show that a background-task notice and a cross-session message, each arriving after a real prompt, do not become the latest goal and do not clear a pending question). The requirements are /home/coder/workspaces/worktrees/IronClaude/issue-1402/.dev/brainstorms/20261222-2032-handoff-v2-review-panel/merged-requirements.md (lines 357, 371, 395, 689). Known and intended: a code gate in contract.py rejects any line of that section that adds words to the extracted instructions; the deterministic document no longer lists chunk-summary standing instructions; a message another program types into the terminal with no mark in the log cannot be told apart; the reduced view in intake.py still gives its larger cut to any user record with text (it is not a fact); the same test was applied to the next requested action, and subagent (sidechain) text is no longer a pending question or latest status.
Global constraints: the plan's "## Constraints" section, plan lines 14 to 28.
Start sha: e8549df0e652265aee462426ed96af77c36177c2
Diff against the start snapshot: /tmp/review-issue1402/T5A-diff-r2-1.patch; read it, and read the live files it names under /home/coder/workspaces/worktrees/IronClaude/issue-1402 (src/superclaude/cli/review/handoff/contract.py, facts.py, publish.py and the test files under tests/review/). Codegraph context: index_state: fresh, checked_at 2026-12-23T00:46:00Z, projectPath /home/coder/workspaces/worktrees/IronClaude/issue-1402; call codegraph only when index_state: fresh, never to widen scope.
Delta diff from the previous reviewed tree (empty on the first review): /tmp/review-issue1402/T5A-delta-r2-1.patch
Earlier blocking findings of this start (empty on the first review):
F1.1 sev=blocking trigger=B2 ac=scope at=src/superclaude/cli/review/handoff/contract.py:120 anchor=src/superclaude/cli/review/handoff/contract.py:120-128 chk=n,y,n,n family=gate-rejects-genuine-instruction fix=longest match first first=A1 origin=new: an instruction contained in a later one makes the gate reject the later one.
F1.2 sev=blocking trigger=B2 ac=scope at=src/superclaude/cli/review/handoff/contract.py:119 anchor=src/superclaude/cli/review/handoff/contract.py:119 chk=n,y,n,n family=gate-rejects-genuine-instruction fix=match the quote with and without its list marker first=A1 origin=new: an instruction typed as a list item is rejected.
Saved-probe re-check hit locations (may be empty): src/superclaude/cli/review/handoff/contract.py, the lines of _quotes_only and its caller

Do not trust the implementer's report.

First mark each earlier blocking finding resolved, open or regressed from the diff. Then, for each AC, mark it met or unmet. Require citations: every AC you mark carries a `path:line` citation, and an unmet mark lists the finding ids behind it. Do not return a verdict; the orchestrator computes it.

For every finding answer four questions, each yes or no:
1. ac-outcome-missing: is output an AC requires absent, or does it contradict the AC text?
2. false-claim: is a claim in delivered text or code false against live source?
3. harmful-effect: does code this task added write, delete or expose something it must not?
4. quoted-constraint-breach: does the diff violate a quoted plan constraint or task instruction?

Anchor rule: cite exactly one anchor per yes. ac-outcome-missing: the quoted AC words. false-claim: the live-source path:line holding the contradicting text. harmful-effect: the diff line that is the write. quoted-constraint-breach: the quoted constraint or instruction text. A yes without a valid anchor does not block.

Write one line per finding:
F<k>.<j> ac=<A.ACk|scope> at=<path:line> anchor=<quoted text or path:line> chk=<amiss,false,harm,constraint as y/n> family=<id> fix=<text> [covers=<quoted AC clause or constraint>]: <text>
Number new findings from F2.1. Do not write sev=, trigger=, first= or origin=. Write one status line per earlier blocking finding: F<m>.<j> resolved|open|regressed.

Inside /sc:implement this protocol's severity model governs this review and takes precedence over the session's output style and the copy of it injected into every subagent; only blocking findings may fail an attempt.

You are not given an adviser answer, brief, evidence file or troubleshoot report. Do not read the retry folders (legacy `.dev/implement/<slug>/retries/`, managed `<pkg>/artifacts/retries/`) or `.dev/troubleshoot/`. A citation into either makes the verdict `cannot-verify`. Limit searches to `src/` and `tests/` so they do not match files in those folders.
The prior-findings slot above carries earlier blocking finding lines that the orchestrator copies byte for byte from `review-*.md` and `repair-*.md`; they reach you as prompt text, not as an evidence file. Do not read those folders to get them, and never cite the slot or the file it came from.
