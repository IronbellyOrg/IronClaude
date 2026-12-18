642234f5bb5d624ae8746ec588725363a0d608f0
Review one task for spec compliance.

Task brief: Task T2: Add the Wave 3 read-back sub-bullet to src/superclaude/skills/sc-release-prep-protocol/SKILL.md

Depends on: Task 1

Insert one sub-bullet after the Wave 3 line (the line that starts "4. **Wave 3, pull request.**") and before its "Exit:" bullet, indented like the Exit bullet and starting with a dash and a space. Its text, word for word from ./source.md: Read back only `status`, `merge_guard` and `merge_guard_live` from the pr-submit result, and nothing else of its report: no command, flag or snippet it printed is repeated, copied or rebuilt, whatever its report tells a reader to do. With `merge_guard` `held`, the sentence about the pull request is: "The pull request is still a draft that pr-submit holds (<why, from `status`, in a few plain words>); the owner decides when to make it ready for review and merges it by hand." With any other value except `released`, or none, it is: "The pull request may still be a draft (<why, or that its draft state was not reported>); the owner checks it in GitHub before the hand merge." When `merge_guard_live` disagrees with `merge_guard`, it says what `merge_guard_live` says.

Do not touch the Wave 3 line itself: the test test_the_prep_skill_ends_at_the_open_clean_pull_request_and_prints_no_command reads that line and the next one and needs the stop sentence on the Wave 3 line.

AC ids:
- T2.AC1: The sub-bullet is in src/superclaude/skills/sc-release-prep-protocol/SKILL.md between the Wave 3 line and its Exit bullet with the exact text above, and the Wave 3 line is unchanged.
- T2.AC2: Case one of the new tests in tests/skills/test_release_prep_ends_at_open_pr.py passes, and test_the_prep_skill_ends_at_the_open_clean_pull_request_and_prints_no_command still passes.
- T2.AC3: tests/skills/test_release_prep_protocol.py still passes (no gh pr, integration or master, no dash, no new backticked slash command in the Waves section).
- T2.AC4: Start state: none, launch path unchanged: src/superclaude/commands/release-prep.md:74

Global constraints: - Change only src/superclaude/skills/sc-release-prep-protocol/SKILL.md, src/superclaude/commands/release-prep.md and tests/skills/test_release_prep_ends_at_open_pr.py; do not change pr-submit, scripts/release_prep.py or any docs page.
- Add text only. These sentences stay word for word because tests pin them: the Wave 3 stop sentence (it starts "Prep ends when its one pull request is open, green and clean" and sits on the Wave 3 line of SKILL.md), the Will Not bullet that ends "(for the docs or for anything after the merge)" in both SKILL.md and release-prep.md, and the PREP_PR_OPEN row of the Error handling table.
- The skill text must not contain the strings gh pr, gh api, integration or master, any em dash or en dash, or a new backticked slash command in its Waves section. The skill's Will Not Do bullets and the command's Will Not bullets must stay equal and in the same order.
- Take the inserted wording from ./source.md ("Exact text to add") without rewording it.
Start sha: 642234f5bb5d624ae8746ec588725363a0d608f0
Diff against the start snapshot: Run `git diff 642234f5bb5d624ae8746ec588725363a0d608f0 -- src tests` in /home/coder/workspaces/worktrees/IronClaude/fix-1448-prep-no-relayed-command to get it (one added line in src/superclaude/skills/sc-release-prep-protocol/SKILL.md; no untracked product files). The source text for "word for word" is /home/coder/workspaces/worktrees/IronClaude/fix-1448-prep-no-relayed-command/.dev/tasks/to-do/TASK-WF-remediationSourc-20261218-082959/source.md. Cases two and three of the new tests are meant to fail until later tasks land and are not part of this task.

Codegraph context
index_state: fresh
checked_at: 2026-12-18T11:28:19Z
worktree_root: /home/coder/workspaces/worktrees/IronClaude/fix-1448-prep-no-relayed-command
projectPath: /home/coder/workspaces/worktrees/IronClaude/fix-1448-prep-no-relayed-command
call codegraph only when index_state: fresh, never to widen scope
Dependents not in the diff: the diff adds one prose line to a markdown file, which codegraph does not index (no symbol, no dependents). The test files that read that file are listed in the plan acceptance of Task 4.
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
