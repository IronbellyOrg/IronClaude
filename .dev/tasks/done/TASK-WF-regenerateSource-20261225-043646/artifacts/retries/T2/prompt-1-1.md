0e802ef3a6875a482cc8bb03fa8f6aea174d3df8
Review one task for spec compliance.

Task brief: the whole section `## Task 2` of the plan file /home/coder/workspaces/worktrees/IronClaude/issue-1368/.dev/tasks/to-do/TASK-WF-regenerateSource-20261225-043646/TASK-WF-regenerateSource-20261225-043646.md (read it in full; the AC ids are T2.AC1, T2.AC2, ... in the order of the items under its `Acceptance criteria:` line)
Global constraints: the whole section `## Constraints` of the same plan file /home/coder/workspaces/worktrees/IronClaude/issue-1368/.dev/tasks/to-do/TASK-WF-regenerateSource-20261225-043646/TASK-WF-regenerateSource-20261225-043646.md
Start sha: 0e802ef3a6875a482cc8bb03fa8f6aea174d3df8
Diff against the start snapshot: saved in the file /home/coder/workspaces/worktrees/IronClaude/issue-1368/.dev/tasks/to-do/TASK-WF-regenerateSource-20261225-043646/artifacts/diffs/T2-r1-1.diff (read it in full; it is `git diff` of the start snapshot against the reviewed tree d131dd573743f652e0ff51715e2673cae0b85a2e, new files included, for the touched files: src/superclaude/cli/coord_standing/branch.py, tests/cli/test_coordinator_standing_branch.py). The working tree at /home/coder/workspaces/worktrees/IronClaude/issue-1368 holds the reviewed state of those files.
Codegraph context
index_state: fresh
checked_at: 2026-12-25T04:58:38Z
worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-1368
projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-1368
call codegraph only when index_state: fresh, never to widen scope
Q2b dependents not in the diff: none. Both files are new (src/superclaude/cli/coord_standing/branch.py and its test file); Grep for `coord_standing.branch`, `branch_state` and `from . import branch` over src/ and tests/ finds only the new test file.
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
