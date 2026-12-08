49b1b2afd3ba3bc0e268f83d2c139ed3e443bc97
Review one task for spec compliance.

Task brief: Read Task 1 (lines30-44) of /home/coder/workspaces/worktrees/IronClaude/issue-555-regression/.dev/tasks/to-do/TASK-WF-correctTheIssue5-20261202-180103/TASK-WF-correctTheIssue5-20261202-180103.md. Its eight acceptance bullets in source order are T1.AC1 through T1.AC8. Task2 is not yet implemented. Persist your independent AC marks and finding lines in /home/coder/workspaces/worktrees/IronClaude/issue-555-regression/.dev/tasks/to-do/TASK-WF-correctTheIssue5-20261202-180103/artifacts/task-1-review.md using the review-file header and AC/finding structure from this prompt; stub the header and AC sections first, then populate in place. Return that file path.
Global constraints: Read the same plan's Constraints (lines17-26), its source.md, and the dispatched scope: test-only delivery tests/swarm/test_tmux_detached.py; no product fixes, external calls, installations, settings changes, Git writes, or predecessor modifications. Read files in <=80-line chunks. Do not run tests; assess the actual current code and Task1's required evidence artifact, not implementer claims.
Start sha: 49b1b2afd3ba3bc0e268f83d2c139ed3e443bc97
Diff against the start snapshot: Read /home/coder/workspaces/worktrees/IronClaude/issue-555-regression/.dev/tasks/to-do/TASK-WF-correctTheIssue5-20261202-180103/artifacts/task-1.diff and current tests/swarm/test_tmux_detached.py. The required Task1 test-run evidence is artifacts/task-1-tests.txt in that package. Codegraph context: index_state=fresh; checked_at=2026-12-02T20:38:57Z; worktree_root=/home/coder/workspaces/worktrees/IronClaude/issue-555-regression; projectPath=/home/coder/workspaces/worktrees/IronClaude/issue-555-regression; call codegraph only when index_state: fresh, never to widen scope. Q2b graph plus Read located only same-file bundle-helper callers; the concrete live lifecycle is reserved for Task2, not an unrequested product dependent.
Delta diff from the previous reviewed tree (empty on the first review): empty
Earlier blocking findings of this start (empty on the first review): empty
Saved-probe re-check hit locations (may be empty): empty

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
