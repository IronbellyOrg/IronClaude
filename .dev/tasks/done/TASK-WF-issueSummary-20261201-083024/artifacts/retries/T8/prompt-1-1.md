7785d020a09561a32021a8886ab1c8fbeb216e09
Review one task for spec compliance.

Task brief: Task 8: Update the cap in the setup guide. In `docs/designs/issue-watcher-setup.md` change the cap from 6 to 50 at line 215 ("At most 6 would-launch decisions are made in any 24 hours"), line 234 ("the day cap of 6 launches in 24 hours"), line 366 (`day_cap` row: "6 launches already count in the last 24 hours") and line 443 (`day_cap_used` row: "out of 6"). Leave the FU-11 estimate at line 679 as written.
Acceptance criteria: T8.AC1: The four statements say 50, and line 679 is unchanged. T8.AC2: No other line in the file changes.
Global constraints: Change the one production constant only (done in Task 1). Do not rescale unrelated sixes (exit code 6, "six fields" of the cron schedule and similar). The FU-11 store-growth estimate (about 2,200 a year) is optional and stays out of scope. Edit nothing under `.claude/`. (Implementer note: a repo-wide search for cap statements found one more explicit statement of the cap that the plan did not list: line 569, "The watcher starts at most one session per cycle and at most 6 in 24 hours", which now says 50. It is a statement of this same cap, and leaving it would make the guide contradict itself. T8.AC2 says no other line changes; judge whether this fifth line is a correct fix of the goal ("The issue watcher allows up to 50 counted claim launches per repository in a rolling 24-hour window ... the four watcher documents updated") or a breach of T8.AC2.)
Start sha: 7785d020a09561a32021a8886ab1c8fbeb216e09
Diff against the start snapshot: run `git diff 7785d020a09561a32021a8886ab1c8fbeb216e09 -- docs/ src/ tests/` in /home/coder/workspaces/worktrees/IronClaude/issue-1013 (it changes five lines of `docs/designs/issue-watcher-setup.md`: 215, 234, 366, 443 and 569).
Codegraph context: index_state: fresh; checked_at: 2026-12-01T08:33:33Z; worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-1013; projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-1013. Call codegraph only when index_state: fresh, never to widen scope. Q2b dependents not in the diff: none (documentation only).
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
