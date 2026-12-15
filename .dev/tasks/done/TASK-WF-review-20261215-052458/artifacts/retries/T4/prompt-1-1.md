db78db932d4bfa0f272fc6994f80c5c9299837ca
Review one task for spec compliance.

Task brief:
## Task 4: Print a pr-submit line that carries --worktree instead of a cd line

Findings: R-19.

`SK/scripts/promote.sh` lines 636 to 639 (function `cmd_run`, the `NEXT open_pr` block) print a `cd <temporary checkout>` line followed by the `/sc:pr-submit --monitor 3 --frozen-head --head ...` line, and `SK/SKILL.md` line 60 tells the session to run both "as one call". `src/superclaude/commands/pr-submit.md` (Usage line 40, Options line 59) documents `--worktree <path>` for a branch that is checked out in another worktree, and the head check still compares that folder's branch and commit with the pull request head. Print one `/sc:pr-submit --monitor 3 --frozen-head --worktree <WT> --head <bookmark> --base <staging> --output-dir <WT>-pr-monitor --title ... --body ...` line and no `cd` line, and reword the `NEXT open_pr` reaction row of `SK/SKILL.md` and the cleanup sentence of `SK/refs/promote.md` (the `cd` line of `NEXT open_pr` names the checkout) to match. Both text edits replace existing lines in place and add no line, so they stay in the script pull request (Task 22) without meeting a line-cap test. Under `--worktree` pr-submit skips graph context and the oversized-pull-request fallback review (`src/superclaude/skills/sc-pr-submit-protocol/SKILL.md` lines 268 and 269), which changes what review row R1 covers: say that in one sentence next to the `NEXT open_pr` reaction row.

Acceptance criteria:
- T4.AC1: `tests/skills/test_release_testing_promote.py` (the pins near lines 669 to 673) asserts the printed output holds `--worktree` followed by the temporary checkout path and holds no line that starts with `cd `; the test fails on the old output.
- T4.AC2: `tests/skills/test_release_testing_protocol.py` (the pins near lines 711 to 713 and 1049 to 1053) asserts the reaction row names the `--worktree` line and no longer says "as one call" or names a `cd` line.
- T4.AC3: `SK/refs/promote.md` still tells the session how to remove a left-over temporary checkout (`git worktree remove <tmp-folder>`) in the drop procedure, with the path now read from the `--worktree` value.
- T4.AC4: `uv run pytest tests/skills/test_worker_contract.py -q` passes after the rewrite of the pinned `cd` sentence (its pins for this unit are at lines 3241 to 3262, 4669 to 4700 and 5044 to 5056; edit only a pinned line that moved).
- T4.AC5: The runtime effect of `--worktree` on a real promotion is recorded as UNVERIFIED until the rehearsal of Task 18 runs; the ledger line for R-19 says so.
Global constraints:

- Paths are repo-relative. `SK` means `src/superclaude/skills/sc-release-testing-protocol/`. `src/superclaude/` is the source of truth: edit there, run `make sync-dev`, never stage anything under `.claude/` (only `.claude/settings.json` is tracked), and never write a `src/superclaude/` path inside a command, skill, agent or hook text as something an agent must read.
- No size caps. Never add or keep a test, constant or sentence that limits the lines, files or size of a skill, command or reference. Pull request 1381 (issue 1379) removes the existing cap assertions (`SKILL_CAP`, `PROMOTE_CAP`, `RUN_CAP`, `COMMAND_CAP`, the template budgets) from `tests/skills/test_release_testing_protocol.py`, `tests/skills/test_release_testing_templates.py`, `tests/commands/test_release_testing_command.py` and the design document, and adds a detector test that fails on any line ceiling, file-count check or `*_CAP` number in the five release test files it names. Until it merges, do not touch those assertions and do not re-add them; every new test written here must pass that detector (no `len(...splitlines()) <=` check, no `*_CAP` constant). After it merges, merge `origin/integration` into the branch.
- Test runs while pull request 1381 is open (revision 1, finding B1): the tests that still hold a line cap are `tests/skills/test_release_testing_protocol.py::test_line_caps_are_asserted`, `tests/commands/test_release_testing_command.py::test_command_is_at_most_95_lines` and the budget line inside `test_body_template_keeps_the_create_headings_and_markers` of `tests/skills/test_release_testing_templates.py`. Acceptance runs of Tasks 6 to 14 deselect the first two by node id (`--deselect <node id>`) and say so in their output; they are not edited. The third is inside a test that also checks the 11 headings, so it is never deselected: the one edit that would break it (the lines added to `SK/templates/parent-body.md` in Task 12) is made only after pull request 1381 has merged and `origin/integration` has been merged into the branch. Task 1 starts with `git fetch origin` and, when 1381 has merged, merges `origin/integration` so no deselect is needed.
- Judge the skill against the real practice of the eight top skills (`sc-issue-protocol`, `sc-brainstorm-protocol`, `sc-workflow-protocol`, `sc-implement-protocol`, `sc-pr-submit-protocol`, `sc-post-release-protocol`, `sc-troubleshoot-protocol`, `sc-reflect-protocol`) and the developer guide checklist, and size each added part by what it needs.
- Every fix is proven by a test that fails before the change and passes after it, or by a read of the final text with its line. Run tests with `uv run pytest`, never `python -m` or `pip`.
- No `rm` in any command. Use `mktemp -d` for scratch folders and leave them. Never edit `CLAUDE.md`: a patch for it goes under `./artifacts/` and is named in the pull request body as waiting for its owner.
- Writing rules for every text added: plain English, no em dash and no en dash, times in US Central, real branch names (`integration`, `staging`, `master`) when talking to people and role words (`development`, `staging`, `release`) only inside skill text and code.
- Decisions taken without asking, to be listed under "Answered by the builder" in `.dev/issues/1384/progress.md`: the fix author route is an Orca worktree cut from `origin/<staging>` with an agent in it (the review's recommendation); the "11 files" wording is dropped because the owner order forbids file-count caps, so new refs, templates and one shared script file are allowed; the unit keeps its own limit of 2 fix cycles (3 passes) although the repo rule became 3 fix cycles (4 reviews) in pull request 1378, and flipping that would change `pass_cap`, the `of 3` and `of 2` text of `record.sh build`, the ESCALATE threshold and about 40 record tests; the row cap is raised to GitHub's documented 100 sub-issues per parent because that is a platform limit and not an invented size cap.
- Pull requests are cut from `integration`, never stacked, and opened with `/sc:pr-submit --monitor 3`. Nothing is merged or approved. A pull request that touches `promote.sh`, `record.sh` or `file-tests.sh` carries a `## Generator-Constraint Considered` section in its body.
- Extra ledger rows beyond the review: A-01 is the unit's stale quote of the repo review-loop rule and A-02 is the step file G03 that greps for the old rule text (a false FAIL on today's output style).
Start sha: db78db932d4bfa0f272fc6994f80c5c9299837ca
Diff against the start snapshot: the unified diff is the file /tmp/rt-fix-z7RrL7Bq/diffs/T4-diff-1.patch (read all of it; it holds tracked and untracked changes against the start tree, outside .dev/tasks and .dev/issues). Repo-relative paths in it are relative to /home/coder/workspaces/worktrees/IronClaude/fix-release-testing.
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
