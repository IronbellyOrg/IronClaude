158b69f607c5bbae6c55943f00e039b1c2b5d1fb
Review one task for spec compliance.

Task brief: T20 (Task 20: Gate: the owner runs the first live test and records it in docs/designs/issue-pipeline-fu1.md). This item is a gate, not work an agent does; an executor never runs the test, never runs an Orca write verb and never fills in a result. Source: /home/coder/workspaces/worktrees/IronClaude/claim-handoff-planb/.dev/tasks/to-do/TASK-WF-planDecision6BFo-20261114-174909-planB/plan-b-gated-tasks.md lines 23-33.
AC ids:
- T20.AC1: `docs/designs/issue-pipeline-fu1.md` holds one `RECORDED:` line for each of the preconditions a to k and no `PENDING:` line: `grep -c "^RECORDED: [a-k] " docs/designs/issue-pipeline-fu1.md` prints 11 and `grep -c "^PENDING: " docs/designs/issue-pipeline-fu1.md` prints 0. A precondition that could not be measured is recorded as `RECORDED: <letter> NOT MEASURABLE: <reason>`, with the owner's name.
- T20.AC2: The record names who ran it: `grep -c "^RUN BY OWNER: " docs/designs/issue-pipeline-fu1.md` prints 1.
Global constraints: Plan only. File order is the gate. No push, PR, GitHub write or Orca write verb is authorized by this plan. Every command is run with `uv run`. Never edit `.claude/` mirrors.
Start sha: 158b69f607c5bbae6c55943f00e039b1c2b5d1fb
Diff against the start snapshot: (empty: no product edit was made for this gate task; the ACs are met or unmet by the live state of docs/designs/issue-pipeline-fu1.md, which the reviewer must read and grep itself. Codegraph context: index_state: fresh, checked_at: 2026-11-17T05:53:42Z, worktree_root and projectPath: /home/coder/workspaces/worktrees/IronClaude/claim-handoff-planb; call codegraph only when index_state: fresh, never to widen scope. Q2b: no symbols changed.)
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
