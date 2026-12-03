271a4389513aaf1932ea1a60df6edce5617a51ad
Review one task for spec compliance.

Task brief: Task 6 of the plan /home/coder/workspaces/worktrees/IronClaude/issue-881/.dev/tasks/to-do/TASK-WF-regenerateSource-20261203-133034/TASK-WF-regenerateSource-20261203-133034.md: the section "## Task 6: Save symlinks as symlinks and nested git folders as .git-embedded without following links or leaking secrets", its body and its "Acceptance criteria:" bullets, numbered T6.AC1, T6.AC2 and so on in source order. Read that section of the plan file yourself.
Global constraints: the plan's "## Constraints" section in /home/coder/workspaces/worktrees/IronClaude/issue-881/.dev/tasks/to-do/TASK-WF-regenerateSource-20261203-133034/TASK-WF-regenerateSource-20261203-133034.md (read it).
Start sha: 271a4389513aaf1932ea1a60df6edce5617a51ad
Diff against the start snapshot: the file /tmp/claude-1000/impl881/T6-diff.txt (the output of `git diff 271a4389513aaf1932ea1a60df6edce5617a51ad -- scripts/worktree_cleanup.py tests/worktree_cleanup/test_archive.py tests/worktree_cleanup/test_removal.py`). Codegraph context: index_state: stale, checked_at: 2026-12-03T13:42:00Z, worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-881, projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-881. Call codegraph only when index_state: fresh, never to widen scope. Q2b ran on the Grep/Read floor: dependents of the changed symbols are in the touched files or their tests unless the diff file lists otherwise.
Delta diff from the previous reviewed tree (empty on the first review): 
Earlier blocking findings of this start (empty on the first review): F1.1 sev=blocking trigger=B3 ac=scope at=scripts/worktree_cleanup.py:2446 anchor=scripts/worktree_cleanup.py:2446 chk=n,n,y,n family=nested-objects-unscanned fix=refuse when objects/ holds any file that is not a loose object, a pack with its index, or a known info file first=start origin=new: expand_nested lists every file under the nested .git including objects/, and the scan reads only what git cat-file resolves; an unresolved file under objects/ is published unscanned.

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
