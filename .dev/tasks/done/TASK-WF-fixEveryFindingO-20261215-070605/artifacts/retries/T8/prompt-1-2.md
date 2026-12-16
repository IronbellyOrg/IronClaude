8657d9943b5e3703ed2aec1d66ebb58f3411334c
Review one task for spec compliance.

Task brief: the Task 8 text and its acceptance criteria with their ids T8.AC1, T8.AC2 and so on are in the file /home/coder/workspaces/worktrees/IronClaude/fix-release/.dev/tasks/to-do/TASK-WF-fixEveryFindingO-20261215-070605/artifacts/review-input/T8/brief.md (Read it; the ids are given there)
Global constraints: the section '## Global constraints' of that same file /home/coder/workspaces/worktrees/IronClaude/fix-release/.dev/tasks/to-do/TASK-WF-fixEveryFindingO-20261215-070605/artifacts/review-input/T8/brief.md (the plan's Constraints section)
Start sha: 8657d9943b5e3703ed2aec1d66ebb58f3411334c
Diff against the start snapshot: the unified diff of the task (product files only; start tree 8657d9943b5e3703ed2aec1d66ebb58f3411334c, reviewed tree e244be625aad0b9f2a4bb7045800bc348f05c526) is the file /home/coder/workspaces/worktrees/IronClaude/fix-release/.dev/tasks/to-do/TASK-WF-fixEveryFindingO-20261215-070605/artifacts/review-input/T8/diff-1-2.patch (Read it, and Read the real files under /home/coder/workspaces/worktrees/IronClaude/fix-release for full context; line numbers you cite are those of the current files).

Codegraph context
index_state: fresh; checked_at: 2026-12-15T16:51:06Z; worktree_root: /home/coder/workspaces/worktrees/IronClaude/fix-release; projectPath: /home/coder/workspaces/worktrees/IronClaude/fix-release
call codegraph only when index_state: fresh, never to widen scope
Q2b ran on the Grep/Read floor: the files of this unit are shell and Markdown, which codegraph does not index.
Delta diff from the previous reviewed tree (empty on the first review): the file /home/coder/workspaces/worktrees/IronClaude/fix-release/.dev/tasks/to-do/TASK-WF-fixEveryFindingO-20261215-070605/artifacts/review-input/T8/delta-1-2.patch
Earlier blocking findings of this start (empty on the first review): F1.1 sev=blocking trigger=B4 ac=scope at=src/superclaude/skills/sc-release-protocol/SKILL.md:131 anchor="prints `status: stopped` with `stop:` null and the reason in `next:`" chk=n,n,n,y family=failed-reads-stop-field fix=say the two rows that name an existing stop code are the exception first=A1 origin=new: rows 131 and 133 say stop CHECKS and stop PREP while the intro says every row prints stop null
F1.2 sev=blocking trigger=B2 ac=scope at=src/superclaude/skills/sc-release-protocol/scripts/release.sh:747 anchor=release.sh:747-748 chk=n,y,n,n family=failed-reads-claim fix=describe tag_compare_failed as the local tag commit could not be read first=A1 origin=new: row 118 says tag_compare_failed means the local tag does not name the merge, which is the MERGE_SHAPE tag_peel_differs stop
F1.3 sev=blocking trigger=B4 ac=scope at=src/superclaude/skills/sc-release-protocol/SKILL.md:43 anchor="the merge-back result is read from `gh pr view <m> --json state`" chk=n,n,n,y family=wave5-declined-tag fix=name the read command and add its registry row covers="the merge-back result is read from `gh pr view <m> --json state`" first=A1 origin=new: the read command is not named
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
