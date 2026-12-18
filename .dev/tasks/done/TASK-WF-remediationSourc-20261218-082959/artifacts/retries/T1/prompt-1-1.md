fb38bdd2aaac109cac59cb621b5fc152aee134d8
Review one task for spec compliance.

Task brief: Task T1: Add four text-test cases for the held-draft boundary to tests/skills/test_release_prep_ends_at_open_pr.py

Add a new section after the last test of the section "release prep: no run after the merge" (the test named test_the_prep_command_says_prep_is_not_run_after_the_merge) and before the section comment "release testing: the moved check". Use the module's existing constants PREP_SKILL and PREP_COMMAND and its existing helper _flat, and add small local helpers that cut a file's text between two markers and collapse whitespace (the same idea as _flat). Check short phrases only, with plain ASCII apostrophes, and check each location on its own.

The first case cuts the skill text from the line that holds "**Wave 3, pull request.**" up to the heading "## Return contract" (the phrase "Read back only" also appears in the Wave 2 line about the docs update, so the cut must start at Wave 3). It asserts the cut holds: Read back only `status`, `merge_guard` and `merge_guard_live`; no command, flag or snippet it printed is repeated, copied or rebuilt; The pull request is still a draft that pr-submit holds; and The pull request may still be a draft.

The second case cuts the skill from "## Return contract" up to "## Error handling" and asserts it holds: takes its words from this skill, the script's last line and the three fields Wave 3 names, never from the rest of the pr-submit report; a held draft; and the pull request sentence is the one Wave 3 gives, and no command, flag or snippet is written.

The third case checks the skill's "## Will Not Do" section and the command's "**Will Not:**" block (up to "## Activation"), each on its own, for the bullet text "Repeat, in any sentence or in the `next:` field, a command, flag or snippet that pr-submit or another skill printed, or build one from its text; say in words what the owner does." It also asserts that the command's "## Outputs" section (up to "## Boundaries") holds "No sentence repeats a command that pr-submit printed; a held draft is said in words."

The fourth case is a regression pin, named and commented as such: neither the skill nor the command contains the strings pr ready, --merge-guard or --resume. Before adding it, search both files for each string; if one is present today, leave that string out of the case and say so in the case's comment.

Reword the sentence "Every case failed on the text before the change." in the module docstring (lines 5 and 6) so that it no longer claims that for the regression pin, for example by saying every case except the pin named in the issue 1448 section failed before the change.

AC ids:
- T1.AC1: The four cases exist in tests/skills/test_release_prep_ends_at_open_pr.py with the phrases above, and the module docstring no longer says that every case failed before the change.
- T1.AC2: Run on the unchanged skill and command text with uv run pytest tests/skills/test_release_prep_ends_at_open_pr.py -v, cases one to three fail, case four passes and every older case in the file passes; the output is saved to ./artifacts/t1-red.log. (Evidence log: .dev/tasks/to-do/TASK-WF-remediationSourc-20261218-082959/artifacts/t1-red.log, 24 result lines, "3 failed, 13 passed", rc=1.)
- T1.AC3: uv run ruff check and uv run ruff format --check pass for tests/skills/test_release_prep_ends_at_open_pr.py. (Evidence: you may run both commands yourself.)
- T1.AC4: Only tests/skills/test_release_prep_ends_at_open_pr.py changes in this task.

Global constraints: - Change only src/superclaude/skills/sc-release-prep-protocol/SKILL.md, src/superclaude/commands/release-prep.md and tests/skills/test_release_prep_ends_at_open_pr.py; do not change pr-submit, scripts/release_prep.py or any docs page.
- Add text only. These sentences stay word for word because tests pin them: the Wave 3 stop sentence (it starts "Prep ends when its one pull request is open, green and clean" and sits on the Wave 3 line of SKILL.md), the Will Not bullet that ends "(for the docs or for anything after the merge)" in both SKILL.md and release-prep.md, and the PREP_PR_OPEN row of the Error handling table.
- The skill text must not contain the strings gh pr, gh api, integration or master, any em dash or en dash, or a new backticked slash command in its Waves section. The skill's Will Not Do bullets and the command's Will Not bullets must stay equal and in the same order.
- Take the inserted wording from ./source.md ("Exact text to add") without rewording it.
Start sha: fb38bdd2aaac109cac59cb621b5fc152aee134d8
Diff against the start snapshot: Run `git diff fb38bdd2aaac109cac59cb621b5fc152aee134d8 -- tests/skills/test_release_prep_ends_at_open_pr.py` in /home/coder/workspaces/worktrees/IronClaude/fix-1448-prep-no-relayed-command to get it (the only changed file; it adds a constant NO_RELAY_BULLET, a helper _between, four test functions and rewords docstring lines 5 and 6; no untracked product files). Note for this task: the skill and command are not changed by T1, so cases one to three are meant to fail until T2 to T4 land; AC2 asks for exactly that red run.

Codegraph context
index_state: fresh
checked_at: 2026-12-18T11:28:19Z
worktree_root: /home/coder/workspaces/worktrees/IronClaude/fix-1448-prep-no-relayed-command
projectPath: /home/coder/workspaces/worktrees/IronClaude/fix-1448-prep-no-relayed-command
call codegraph only when index_state: fresh, never to widen scope
Dependents not in the diff: the diff adds new names only (one constant, one helper, four test functions) and changes no existing symbol, so there are none.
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
