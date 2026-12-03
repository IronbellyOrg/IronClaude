20b7a1cee4aeae970999f8a0e8027d78dfeeaff8
Review one task for spec compliance.

Task brief: Task 1 (T1): Add a drop option to the squash and merge_commit test helpers. In tests/skills/test_closeout_protocol.py, extend the Scratch.squash and Scratch.merge_commit helpers (defined near lines 626-655, next to pr_branch and rebase_merge) with an optional keyword argument drop of type tuple of file names, default empty. With names in drop, run the merge without checking its exit code (squash: git merge --squash; merge commit: git merge --no-ff --no-commit), restore each dropped path from the pre-merge base commit (git checkout HEAD -- path), and commit with the same message as today, so the merge commit exists but does not carry the pull request's change to that file. The simulated losses are the failure the fix must detect: a squash or two-parent merge that lost a file the pull request held. Every existing caller (without drop) must behave exactly as before. In the git wrapper of that file (the GIT_WRAPPER string, a Python triple-quoted string in which every backslash is doubled), add one guard after the logging line and before the final exec: when the environment variable FAKE_GIT_FAIL_REV is non-empty, the call is diff-tree and one of its arguments equals that value, the wrapper exits 1 (B1). The squash helper also accepts the keyword arguments message= and author_date=, each applied to that one call only (B2).
Acceptance criteria:
- T1.AC1: A small helper test in tests/skills/test_closeout_protocol.py builds a two-commit pull request that touches old.txt and keep.txt, calls squash with drop=("old.txt",) and shows with git diff-tree that the squash commit lists keep.txt but not old.txt; the same for merge_commit with drop.
- T1.AC2: Every existing test that calls squash or merge_commit without drop still passes (run uv run pytest tests/skills/test_closeout_protocol.py -k "truth").
Global constraints: Scope: only the files named in the tasks (the two closeout scripts under src/superclaude/skills/sc-closeout-protocol/scripts/, their byte-identical copies under plugins/superclaude/skills/sc-closeout-protocol/scripts/, docs/designs/sc-closeout.md, tests/skills/test_closeout_protocol.py). Out of scope, stated by issue 1120: the per-finding reconciliation of issue 674, evidence caps and evidence-policy decisions. Python commands use uv run. Never stage anything under .claude/ and never use git add -f on a .claude path. Task evidence goes under ./artifacts/ in this package (package-relative). (The other plan constraints concern branch-landed.sh and settle.sh and are not touched by this task.)
Start sha: 20b7a1cee4aeae970999f8a0e8027d78dfeeaff8
Diff against the start snapshot: The diff is the file /home/coder/workspaces/worktrees/IronClaude/issue-1120/.dev/tasks/to-do/TASK-WF-remediationSourc-20261203-090714/artifacts/diffs/T1-r1-1.diff (Read it; it is `git diff 20b7a1cee4aeae970999f8a0e8027d78dfeeaff8 -- tests/skills/test_closeout_protocol.py`, the only product file this task changed). Read the live file /home/coder/workspaces/worktrees/IronClaude/issue-1120/tests/skills/test_closeout_protocol.py for context.
Codegraph context: index_state: error; checked_at: 2026-12-03T09:14:05Z; worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-1120; projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-1120. call codegraph only when index_state: fresh, never to widen scope. Q2b ran on the Grep/Read floor: the dependents of the changed helpers (Scratch.git, Scratch.squash, Scratch.merge_commit, GIT_WRAPPER) are all inside tests/skills/test_closeout_protocol.py; the other `Scratch` classes under tests/ are unrelated. The run of -k "helper or truth" gave 29 passed.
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
