3e8154f8fb100337a73e4e68ab54de09ee11e1e3
Review one task for spec compliance.

Task brief: Task T4: Add the Will Not bullet to the skill and the command and the Outputs sentence to src/superclaude/commands/release-prep.md

Depends on: Task 3

Add the same bullet as the last bullet of the "## Will Not Do" section of src/superclaude/skills/sc-release-prep-protocol/SKILL.md and as the last bullet of the "**Will Not:**" list in the Boundaries section of src/superclaude/commands/release-prep.md, identical in both files and in the same position, because tests/commands/test_release_prep_command.py compares the two bullet lists in order. The bullet text, word for word from ./source.md: Repeat, in any sentence or in the `next:` field, a command, flag or snippet that pr-submit or another skill printed, or build one from its text; say in words what the owner does. Do not reword the existing bullet that ends "(for the docs or for anything after the merge)" and do not use the word post-release in the new bullet.

In src/superclaude/commands/release-prep.md also append this sentence to the end of the "Outputs" paragraph that ends with the three-sentence limit (the paragraph that begins "One line, printed last and also after a stop"): No sentence repeats a command that pr-submit printed; a held draft is said in words.

AC ids:
- T4.AC1: The bullet is the last bullet of the Will Not Do section in SKILL.md and of the Will Not list in release-prep.md, with the exact text above in both files, and the older Will Not bullets are unchanged; the Outputs sentence ends the Outputs paragraph in release-prep.md.
- T4.AC2: Case three of the new tests in tests/skills/test_release_prep_ends_at_open_pr.py passes, and all four new cases and every older case in that file pass.
- T4.AC3: These files pass together: tests/skills/test_release_prep_protocol.py, tests/skills/test_release_prep_ends_at_open_pr.py, tests/skills/test_release_prep_runs_post_release.py, tests/skills/test_release_prep_recovery.py, tests/commands/test_release_prep_command.py, tests/docs/test_release_procedure.py, tests/release_prep/test_parity.py and tests/skills/test_worker_contract.py.
- T4.AC4: make sync-dev and make verify-sync pass and make lint passes; no file under .claude/ is staged.
- T4.AC5: git diff shows changes only in src/superclaude/skills/sc-release-prep-protocol/SKILL.md, src/superclaude/commands/release-prep.md and tests/skills/test_release_prep_ends_at_open_pr.py (plus the task package files).
- T4.AC6: Start state: none, launch path unchanged: src/superclaude/commands/release-prep.md:74

Global constraints: - Change only src/superclaude/skills/sc-release-prep-protocol/SKILL.md, src/superclaude/commands/release-prep.md and tests/skills/test_release_prep_ends_at_open_pr.py; do not change pr-submit, scripts/release_prep.py or any docs page.
- Add text only. These sentences stay word for word because tests pin them: the Wave 3 stop sentence (it starts "Prep ends when its one pull request is open, green and clean" and sits on the Wave 3 line of SKILL.md), the Will Not bullet that ends "(for the docs or for anything after the merge)" in both SKILL.md and release-prep.md, and the PREP_PR_OPEN row of the Error handling table.
- The skill text must not contain the strings gh pr, gh api, integration or master, any em dash or en dash, or a new backticked slash command in its Waves section. The skill's Will Not Do bullets and the command's Will Not bullets must stay equal and in the same order.
- Take the inserted wording from ./source.md ("Exact text to add") without rewording it.
Start sha: 3e8154f8fb100337a73e4e68ab54de09ee11e1e3
Diff against the start snapshot: Run `git diff 3e8154f8fb100337a73e4e68ab54de09ee11e1e3 -- src tests` in /home/coder/workspaces/worktrees/IronClaude/fix-1448-prep-no-relayed-command to get it (one added bullet in each of src/superclaude/skills/sc-release-prep-protocol/SKILL.md and src/superclaude/commands/release-prep.md, and one appended sentence in the Outputs paragraph of release-prep.md; no untracked product files). The source text for "word for word" is /home/coder/workspaces/worktrees/IronClaude/fix-1448-prep-no-relayed-command/.dev/tasks/to-do/TASK-WF-remediationSourc-20261218-082959/source.md. For the whole change since the start of the plan use `git diff HEAD -- src tests`. The logs of the acceptance commands are in /home/coder/workspaces/worktrees/IronClaude/fix-1448-prep-no-relayed-command/.dev/tasks/to-do/TASK-WF-remediationSourc-20261218-082959/artifacts/ as t4-test.log, t4-sync.log, t4-verify-sync.log and t4-lint.log; you may re-run the commands instead.

Codegraph context
index_state: fresh
checked_at: 2026-12-18T11:28:19Z
worktree_root: /home/coder/workspaces/worktrees/IronClaude/fix-1448-prep-no-relayed-command
projectPath: /home/coder/workspaces/worktrees/IronClaude/fix-1448-prep-no-relayed-command
call codegraph only when index_state: fresh, never to widen scope
Dependents not in the diff: the diff adds prose to two markdown files, which codegraph does not index (no symbol, no dependents). The test files that read them are the eight in T4.AC3.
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
