5eca91fa11e9e3448f4ce14325b2af33ba1f7cc9
Review one task for spec compliance.

Task brief: Task T3: Add the Return contract paragraph to src/superclaude/skills/sc-release-prep-protocol/SKILL.md

Depends on: Task 2

Add one new paragraph directly after the existing Return contract paragraph (the one that starts "One line, printed last") and before the heading "## Error handling", separated by blank lines. Its text, word for word from ./source.md: Every sentence about the pull request takes its words from this skill, the script's last line and the three fields Wave 3 names, never from the rest of the pr-submit report. When pr-submit left the pull request a held draft, or did not release it, the pull request sentence is the one Wave 3 gives, and no command, flag or snippet is written. The limit of three sentences and the unchanged result line stay as they are.

The paragraph must name no E- code and hold no backticked RELEASE_PREP STOPPED template, because tests/skills/test_release_prep_recovery.py reads the Return contract section: its first STOPPED template must stay in the existing paragraph, the section names either no E- code or every code of the table, and it keeps the word "table".

AC ids:
- T3.AC1: The paragraph is in the Return contract section of src/superclaude/skills/sc-release-prep-protocol/SKILL.md after the existing paragraph and before "## Error handling", with the exact text above, and the existing Return contract paragraph is unchanged.
- T3.AC2: Case two of the new tests in tests/skills/test_release_prep_ends_at_open_pr.py passes.
- T3.AC3: tests/skills/test_release_prep_recovery.py still passes, including test_the_stopped_line_of_the_skill_matches_the_script_shape_for_every_code.
- T3.AC4: Start state: none, launch path unchanged: src/superclaude/commands/release-prep.md:74

Global constraints: - Change only src/superclaude/skills/sc-release-prep-protocol/SKILL.md, src/superclaude/commands/release-prep.md and tests/skills/test_release_prep_ends_at_open_pr.py; do not change pr-submit, scripts/release_prep.py or any docs page.
- Add text only. These sentences stay word for word because tests pin them: the Wave 3 stop sentence (it starts "Prep ends when its one pull request is open, green and clean" and sits on the Wave 3 line of SKILL.md), the Will Not bullet that ends "(for the docs or for anything after the merge)" in both SKILL.md and release-prep.md, and the PREP_PR_OPEN row of the Error handling table.
- The skill text must not contain the strings gh pr, gh api, integration or master, any em dash or en dash, or a new backticked slash command in its Waves section. The skill's Will Not Do bullets and the command's Will Not bullets must stay equal and in the same order.
- Take the inserted wording from ./source.md ("Exact text to add") without rewording it.
Start sha: 5eca91fa11e9e3448f4ce14325b2af33ba1f7cc9
Diff against the start snapshot: Run `git diff 5eca91fa11e9e3448f4ce14325b2af33ba1f7cc9 -- src tests` in /home/coder/workspaces/worktrees/IronClaude/fix-1448-prep-no-relayed-command to get it (one added paragraph in src/superclaude/skills/sc-release-prep-protocol/SKILL.md; no untracked product files). The source text for "word for word" is /home/coder/workspaces/worktrees/IronClaude/fix-1448-prep-no-relayed-command/.dev/tasks/to-do/TASK-WF-remediationSourc-20261218-082959/source.md. Case three of the new tests is meant to fail until a later task lands and is not part of this task.

Codegraph context
index_state: fresh
checked_at: 2026-12-18T11:28:19Z
worktree_root: /home/coder/workspaces/worktrees/IronClaude/fix-1448-prep-no-relayed-command
projectPath: /home/coder/workspaces/worktrees/IronClaude/fix-1448-prep-no-relayed-command
call codegraph only when index_state: fresh, never to widen scope
Dependents not in the diff: the diff adds one prose paragraph to a markdown file, which codegraph does not index (no symbol, no dependents). The test files that read that file are listed in the plan acceptance of Task 4.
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
