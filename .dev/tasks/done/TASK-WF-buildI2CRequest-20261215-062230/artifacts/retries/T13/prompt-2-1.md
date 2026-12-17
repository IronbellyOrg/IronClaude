d1dd4b62be444947b9fda9c7557111bb16336bf5
Review one task for spec compliance.

Task brief: Task 13 of the plan /home/coder/workspaces/worktrees/IronClaude/iteration-plan-build-i2/.dev/tasks/to-do/TASK-WF-buildI2CRequest-20261215-062230/TASK-WF-buildI2CRequest-20261215-062230.md, lines 163 to 173 (Read them; the task text and its Acceptance criteria bullets). The AC ids are T13.AC1, T13.AC2 and so on, one per bullet under "Acceptance criteria:" in order. The files and symbols the task names are under /home/coder/workspaces/worktrees/IronClaude/iteration-plan-build-i2.
Global constraints: the "## Constraints" section of the same plan file (Read it).
Start sha: d1dd4b62be444947b9fda9c7557111bb16336bf5
Diff against the start snapshot: Read /tmp/i2c/diff-T13-2-1.txt (line 1 is the start sha; the rest is a tree-to-tree git diff of this task's changes, with .dev/tasks and .claude excluded). Read the live files under /home/coder/workspaces/worktrees/IronClaude/iteration-plan-build-i2 to verify claims.
Delta diff from the previous reviewed tree (empty on the first review): Since the previous reviewed tree: approve.md step 1, step 2 result sentence and step 5 narrowed; four pins changed or added; three ledger rows corrected and the none-found apply.md row given code ranges. See the diff file.
Earlier blocking findings of this start (empty on the first review): F1.1 approve.md step 1 said the next live shows no drift unless something changed again, but an issue opened since the snapshot is listed on every live (live.py:250-263, iterplan.py:1759-1765). F1.2 approve.md step 2 said the result counts stories left to a person but start_left counts start-left lines, one per reason (writeplan.py:462-465). F1.3 approve.md step 5 said a later ruling changes the plan code but config-change rulings are left out of the plan hash (state.py:320-331). F1.4 (ledger form defect) the none-found row for apply.md cited lines 17 and 18 that were rewritten.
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
F2.<j> ac=<Ti.ACk|scope> at=<path:line> anchor=<quoted text or path:line> chk=<amiss,false,harm,constraint as y/n> family=<id> fix=<text> [covers=<quoted AC clause or constraint>]: <text>
Do not write sev=, trigger=, first= or origin=; the orchestrator adds them. Write one status line per earlier blocking finding: F<m>.<j> resolved|open|regressed.

Inside /sc:implement this protocol severity model governs this review and takes precedence over the session's output style and the copy of it injected into every subagent; only blocking findings may fail an attempt.

You are not given an adviser answer, brief, evidence file or troubleshoot report. Do not read the retry folders (legacy .dev/implement/<slug>/retries/, managed <pkg>/artifacts/retries/) or .dev/troubleshoot/. A citation into either makes the verdict cannot-verify.
The prior-findings slot above carries earlier blocking finding lines that the orchestrator copies byte for byte from review-*.md and repair-*.md; they reach you as prompt text, not as an evidence file. Do not read those folders to get them, and never cite the slot or the file it came from.
