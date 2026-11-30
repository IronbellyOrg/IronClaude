start=5f1d79d1a0add48de8cd0a7dd48edb810501ecce
Review one task for spec compliance.

Task brief: Read the full Task 2 text at /home/coder/workspaces/worktrees/IronClaude/issue-926/.dev/tasks/to-do/TASK-WF-issueSummary-20261130-031007/TASK-WF-issueSummary-20261130-031007.md, lines 43-57. Its four Acceptance criteria bullets are T2.AC1, T2.AC2, T2.AC3 and T2.AC4 in order. Package root is /home/coder/workspaces/worktrees/IronClaude/issue-926/.dev/tasks/to-do/TASK-WF-issueSummary-20261130-031007. Task 1 is already complete; review only Task 2.
Global constraints: Read the same plan's verbatim Constraints section, lines 17-23, and source.md for the live/historical boundary and recorded decisions. Plan/source are immutable.
Start sha: 5f1d79d1a0add48de8cd0a7dd48edb810501ecce
Diff against the start snapshot: Read /home/coder/workspaces/worktrees/IronClaude/issue-926/.dev/tasks/to-do/TASK-WF-issueSummary-20261130-031007/artifacts/t2.diff and the current five documentation delivery files it names. New delivery files under artifacts/ are model-tier-check.json, gateway-observations.json, claim-evidence/{scout.md,accuracy-check.md,analyze-ccsession-tag.md,index.json}, t2-static-check.json, full-suite-limit.json, sync-dev.log, verify-sync.log, lint.log and full-pytest.log. Read their actual contents and the original claim files when byte identity matters. Task 1 outputs are referenced inputs, not new Task 2 changes. The original story is .dev/iterations/iteration-3/stories/926.md. Full pytest has completed; its actual outcome and any limitation are part of the delivered record. Codegraph context: index_state fresh; checked_at 2026-11-30T05:44:24Z; worktree_root /home/coder/workspaces/worktrees/IronClaude/issue-926; projectPath /home/coder/workspaces/worktrees/IronClaude/issue-926; call codegraph only when index_state: fresh, never to widen scope. Q2b used the Grep/Read floor: text/data consumers only, no runtime declaration changed. Retry mirror identity is required, not a new ladder behavior.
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
