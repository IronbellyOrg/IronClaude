c9e19d37a11af4e8e19ce957fe2fda29faceb286
Review one task for spec compliance.

Task brief: Task 6 of the plan /home/coder/workspaces/worktrees/IronClaude/issue-1030/.dev/tasks/to-do/TASK-WF-remediationSourc-20261201-224834/TASK-WF-remediationSourc-20261201-224834.md, lines 102 to 111 (Read that range for the task text). AC ids: T6.AC1 = the first bullet under 'Acceptance criteria:' (line 109, a search for `settle.sh entry` in src/superclaude/skills/sc-closeout-protocol/ and docs/designs/sc-closeout.md shows `--pr` in every call shape that is meant to be run), T6.AC2 = line 110 (`uv run pytest tests/skills/test_closeout_protocol.py -q` passes in full, including the matrix of Task 1), T6.AC3 = line 111 (no em dash or en dash appears in any line this task added). Note for the reviewer: an earlier task already added the why=not_merged row of the SKILL.md error-handling table and the refs/settle.md rows, so Task 6 confirms them rather than adding them again. Task 7 is reserved for other work.
Global constraints: Plan lines 17 to 23 of the same file (the '## Constraints' section: edit only the listed paths; one merge predicate; placements keep existing pinned tests; no em dash or en dash; run Python tools with UV; no commit and no push).
Start sha: c9e19d37a11af4e8e19ce957fe2fda29faceb286
Diff against the start snapshot: The full diff is the file /home/coder/workspaces/worktrees/IronClaude/issue-1030/.dev/tasks/to-do/TASK-WF-remediationSourc-20261201-224834/artifacts/review/T6-diff.patch (git diff of the touched tracked files against the start snapshot). Read it with the Read tool. The task also created one untracked file, the saved output of the AC2 command: /home/coder/workspaces/worktrees/IronClaude/issue-1030/.dev/tasks/to-do/TASK-WF-remediationSourc-20261201-224834/artifacts/t6-test-run.log (read it in full; its second line is the command that was run). Codegraph context: index_state: stale, checked_at: 2026-12-01T22:53:08Z, worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-1030, projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-1030. Call codegraph only when index_state: fresh, never to widen scope. Q2b ran on the Grep/Read floor: this task changes only prose and script comments, no symbol.
Delta diff from the previous reviewed tree (empty on the first review): The delta diff from the previous reviewed tree is the file /home/coder/workspaces/worktrees/IronClaude/issue-1030/.dev/tasks/to-do/TASK-WF-remediationSourc-20261201-224834/artifacts/review/T6-delta-2-1.patch (it adds the saved test run log t6-test-run.log).
Earlier blocking findings of this start (empty on the first review): F1.1 sev=blocking trigger=B1 ac=T6.AC2 at=tests/skills/test_closeout_protocol.py:1 anchor="`uv run pytest tests/skills/test_closeout_protocol.py -q` passes in full, including the matrix of Task 1" chk=y,n,n,n family=unverified-test-run fix=orchestrator runs `uv run pytest tests/skills/test_closeout_protocol.py -q` and supplies the output covers="passes in full, including the matrix of Task 1" first=A1 origin=new: no test-run evidence was available to this reviewer, and no shell tool was available to run it.
Saved-probe re-check hit locations (may be empty): probe unverified-test-run: .dev/tasks/to-do/TASK-WF-remediationSourc-20261201-224834/artifacts/t6-test-run.log:17 and :18 (summary and rc lines)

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
