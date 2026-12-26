48885f3668ab0b7ca249b72120a82507d29c24da
Review one task for spec compliance.

Task brief: Task 5 ("Make the `--skip` rule one setting, shipped as \"a skipped file is still protected\"") of the plan /home/coder/workspaces/worktrees/IronClaude/issue-1740/.dev/tasks/to-do/TASK-WF-issueSummary-20261225-045533/TASK-WF-issueSummary-20261225-045533.md, lines 120 to 133: read them in full. AC ids: T5.AC1 to T5.AC5 = plan lines 129 to 133, one per line in order.
Global constraints: The `## Constraints` section of the same plan file, lines 17 to 30: read it in full.
Start sha: 48885f3668ab0b7ca249b72120a82507d29c24da
Diff against the start snapshot: Run `git diff 48885f3668ab0b7ca249b72120a82507d29c24da -- scripts/worktree_cleanup.py tests/worktree_cleanup/test_safety.py` in /home/coder/workspaces/worktrees/IronClaude/issue-1740 (read-only). Touched files: scripts/worktree_cleanup.py, tests/worktree_cleanup/test_safety.py. Do not run any command that changes a file, and never run the script's retire, prune or archive actions outside pytest; you may run `uv run pytest tests/worktree_cleanup/test_safety.py tests/worktree_cleanup/test_save_limit.py -q -p no:cacheprovider` with PYTHONDONTWRITEBYTECODE=1 (about half a minute; its last run, with tests/worktree_cleanup/test_record_names.py added, is saved in the package file artifacts/t5-test.log).
Codegraph context
index_state: fresh
checked_at: 2026-12-25T05:19:42Z
worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-1740
projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-1740
call codegraph only when index_state: fresh, never to widen scope
Dependents not in the diff: none. `_record_stop` gained an optional third parameter `skips`; its only callers are the two calls in `remove_worktree`, both in the diff (confirmed by Grep). `_archive_record_lines` (Task 4) does not call `_record_stop`. `normalize_skips` and `skip_matches` are unchanged.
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
