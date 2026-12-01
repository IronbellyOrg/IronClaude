5b54889d08a20fc86a22877dfafec986e4174947
Review one task for spec compliance.

Task brief: Task 7 of the plan /home/coder/workspaces/worktrees/IronClaude/issue-1030/.dev/tasks/to-do/TASK-WF-remediationSourc-20261201-224834/TASK-WF-remediationSourc-20261201-224834.md, lines 115 to 124 (Read that range for the task text). AC ids: T7.AC1 = the first bullet under 'Acceptance criteria:' (line 122, test_closeout_plugin_mirror_is_a_byte_copy_of_src passes, and branch-landed.sh in src and its plugin copy are byte-identical to the version at the baseline commit), T7.AC2 = line 123 (make lint, make verify-sync and the three test files, including test_every_write_verb_hit_is_classified, all pass, and ./artifacts/t7-positive-witness.log holds that output, with the -k not_merged cases listed as passed for all five steps), T7.AC3 = line 124 (no path under the local sync output folder appears in the working-tree changes, and the log ends with the live check result or `live check pending`). The saved output of the commands is /home/coder/workspaces/worktrees/IronClaude/issue-1030/.dev/tasks/to-do/TASK-WF-remediationSourc-20261201-224834/artifacts/t7-positive-witness.log (an untracked file this task created; read it in full). The plan names rsync for the copy; rsync is not installed in this environment, so the log shows the failed rsync call and then the same copy made with cp -a (it keeps modes, and both trees hold the same file set). The baseline commit for branch-landed.sh is the current HEAD ca3435a9b, which is the integration tip merged into this branch before this task.
Global constraints: Plan lines 17 to 23 of the same file (the '## Constraints' section: edit only the listed paths; one merge predicate; placements keep existing pinned tests; no em dash or en dash; run Python tools with UV; no commit and no push).
Start sha: 5b54889d08a20fc86a22877dfafec986e4174947
Diff against the start snapshot: The full diff of the task's tracked changes (the plugin copy of the skill, 5 files) is the file /home/coder/workspaces/worktrees/IronClaude/issue-1030/.dev/tasks/to-do/TASK-WF-remediationSourc-20261201-224834/artifacts/review/T7-diff.patch (git diff of plugins/ against the start snapshot). Read it with the Read tool, and read the log named in the task brief. Codegraph context: index_state: stale, checked_at: 2026-12-01T22:53:08Z, worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-1030, projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-1030. Call codegraph only when index_state: fresh, never to widen scope. Q2b ran on the Grep/Read floor: this task copies files and changes no symbol; the one dependent is tests/commands/test_closeout_command.py, whose run is in the log.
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
