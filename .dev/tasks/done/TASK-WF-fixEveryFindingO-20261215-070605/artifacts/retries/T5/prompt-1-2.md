92010b4099c721e8ca1a36985115236d81addc34
Review one task for spec compliance.

Task brief: the Task 5 text and its acceptance criteria with their ids T5.AC1, T5.AC2 and so on are in the file /home/coder/workspaces/worktrees/IronClaude/fix-release/.dev/tasks/to-do/TASK-WF-fixEveryFindingO-20261215-070605/artifacts/review-input/T5/brief.md (Read it; the ids are given there)
Global constraints: the section '## Global constraints' of that same file /home/coder/workspaces/worktrees/IronClaude/fix-release/.dev/tasks/to-do/TASK-WF-fixEveryFindingO-20261215-070605/artifacts/review-input/T5/brief.md (the plan's Constraints section)
Start sha: 92010b4099c721e8ca1a36985115236d81addc34
Diff against the start snapshot: the unified diff of the task (product files only; start tree 92010b4099c721e8ca1a36985115236d81addc34, reviewed tree 0fd53cb5c8e5f3304c3c478fe2cf2002ad590c75) is the file /home/coder/workspaces/worktrees/IronClaude/fix-release/.dev/tasks/to-do/TASK-WF-fixEveryFindingO-20261215-070605/artifacts/review-input/T5/diff-1-2.patch (Read it, and Read the real files under /home/coder/workspaces/worktrees/IronClaude/fix-release for full context; line numbers you cite are those of the current files).

Codegraph context
index_state: fresh; checked_at: 2026-12-15T16:51:06Z; worktree_root: /home/coder/workspaces/worktrees/IronClaude/fix-release; projectPath: /home/coder/workspaces/worktrees/IronClaude/fix-release
call codegraph only when index_state: fresh, never to widen scope
Q2b ran on the Grep/Read floor: the files of this unit are shell and Markdown, which codegraph does not index.
Delta diff from the previous reviewed tree (empty on the first review): the file /home/coder/workspaces/worktrees/IronClaude/fix-release/.dev/tasks/to-do/TASK-WF-fixEveryFindingO-20261215-070605/artifacts/review-input/T5/delta-1-2.patch
Earlier blocking findings of this start (empty on the first review): F1.1 sev=blocking trigger=B1 ac=T5.AC1 at=tests/skills/test_release_protocol.py:1796 anchor="compares the two sides on at least 36 corpus rows" chk=y,n,n,n family=parity-selector fix=rename the comparison test so its name contains parity first=A1 origin=new: the -k parity command does not select the comparison test
F2.1 sev=blocking trigger=B1 ac=T5.AC2 at=.dev/issues/1385/findings-ledger.md:15 anchor="the failing output quoted in the ledger line of review M3" chk=y,n,n,n family=ledger-m3 fix=quote the mutation run in the M3 ledger line first=A1 origin=new: no mutation output in the ledger line
F3.1 sev=blocking trigger=B1 ac=T5.AC3 at=.dev/issues/1385/findings-ledger.md:15 anchor="Any disagreement found is listed in the ledger line of review M3 with the script change that fixed it" chk=y,n,n,n family=ledger-m3 fix=list the disagreements and script changes in the M3 ledger line first=A1 origin=new: the ledger line lists none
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
