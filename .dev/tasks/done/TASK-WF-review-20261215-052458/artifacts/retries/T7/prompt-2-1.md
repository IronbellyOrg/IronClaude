aa6f12822f8fa72f1b15b6ac75307a7c8ebeb757
Review one task for spec compliance.

Task brief:
## Task 7: Put a DECISION NEEDED line at every place the skill waits for the owner

Depends on: Task 6

Findings: R-03.

The skill ends a turn on the owner at five kinds of wait in eight places: the assignee table (`SK/SKILL.md` lines 42, 55, 57, 58), the pull request approval (line 61), `ESCALATE` (line 64 and `SK/refs/run.md` line 43), the follow-up question (line 65 and `SK/refs/run.md` line 53) and go or no-go (line 66 and `SK/refs/run.md` line 57). `/sc:sweep` finds a wait only by a line that starts exactly `DECISION NEEDED:` (`src/superclaude/cli/sweep/asks.py`, `MARKER`), outside a fenced block, and `tests/skills/test_turn_end_marker.py` requires it within a window of 8 lines after a pause phrase. Follow the sibling `src/superclaude/skills/sc-release-protocol/SKILL.md` lines 55 to 63: at each place write that the session ends its message with a last line `DECISION NEEDED: <the question>`, state it once as a general rule above the reactions table, and never write the marker as an inline code span at the start of a reaction cell (`tests/skills/test_release_testing_protocol.py` line 640 fails on a backticked all-capital word that is not an output line unless `DECISION` is added to `NOT_OUTPUT` at lines 84 to 94).

Acceptance criteria:
- T7.AC1: A new test `test_every_owner_wait_names_the_decision_marker` in `tests/skills/test_release_testing_protocol.py` finds each of the five wait kinds in `SK/SKILL.md` and `SK/refs/run.md` and asserts the marker is named within the same block; it fails on the current text.
- T7.AC2: `uv run pytest tests/skills/test_turn_end_marker.py tests/sweep/test_asks.py tests/skills/test_release_testing_protocol.py -q` passes.
- T7.AC3: `src/superclaude/commands/release-testing.md` states in its Outputs or Boundaries that the session ends each wait with a `DECISION NEEDED:` line, and `tests/commands/test_release_testing_command.py` pins the sentence.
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
Start sha: aa6f12822f8fa72f1b15b6ac75307a7c8ebeb757
Diff against the start snapshot: the unified diff is the file /tmp/rt-fix-z7RrL7Bq/diffs/T7-diff-2.patch (read all of it; it holds tracked and untracked changes against the start tree, outside .dev/tasks and .dev/issues). Repo-relative paths in it are relative to /home/coder/workspaces/worktrees/IronClaude/fix-release-testing.
Delta diff from the previous reviewed tree (empty on the first review): the delta diff is the file /tmp/rt-fix-z7RrL7Bq/diffs/T7-delta-1.patch (the previous reviewed tree to the current tree)
Earlier blocking findings of this start (empty on the first review): F1.1 sev=blocking trigger=B2 ac=scope at=src/superclaude/skills/sc-release-testing-protocol/SKILL.md:77 anchor="Print the block of `templates/result.md` last, also after a stop" chk=n,y,n,n family=result-block-vs-marker fix=say in the general rule and in the Outputs sentence that on a wait the DECISION NEEDED line follows the result block, and settle the order in the Return contract first=start origin=new: the rule says the waiting message ends with the marker line while the Return contract says the result block is printed last and status partial covers a wait, so one message cannot follow both
Saved-probe re-check hit locations (may be empty): src/superclaude/skills/sc-release-testing-protocol/SKILL.md:55, src/superclaude/skills/sc-release-testing-protocol/SKILL.md:77, src/superclaude/commands/release-testing.md:54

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
