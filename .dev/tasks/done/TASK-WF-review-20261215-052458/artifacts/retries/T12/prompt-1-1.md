70944aa28d9548463a180a79f514482ee6387a7f
Review one task for spec compliance.

Task brief:
## Task 12: Give each file the session writes a stub, name the private folder, and fill the empty headings

Depends on: Task 11

Findings: R-17, R-25.

The evidence file, the assignee table file and the waiver comment body have no stub (`SK/refs/run.md` lines 15 and 47, `SK/SKILL.md` line 42) and the command promises "a private temporary directory outside the checkout" (`src/superclaude/commands/release-testing.md` line 54) that the skill never makes; the evidence form is checked only after the fact (`bad_form`) and a file can land in the checkout. Add `SK/templates/evidence.md` (the `RESULT <id> <40-hex> PASS|FAIL|SKIP` line, who ran it and where, the commands with exit codes, and the `FINDING` line form), `SK/templates/assignees.md` (the `parent <login>` line and one `<row> <login|->` line form) and `SK/templates/waiver.md` (the `WAIVE <id>[,<id>...] <40-hex> "<words>" <reason>` first line). Make Wave 0 create the private folder with `mktemp -d` under the system temporary folder (name it once, for example `WORK`) and say every working file goes there and never into the checkout, as `src/superclaude/skills/sc-closeout-protocol/SKILL.md` lines 44 and 50 do. `SK/templates/parent-body.md` has six empty headings (lines 3 to 4, 10 to 12 and 15) kept for the 11-heading audit; write one real line under each (for example `## Problem Statement`: why a candidate needs testing, `## Out of Scope`: fixes of anything but Blocking findings) so none is empty, keeping all 11 headings and the closing marker. The file is at the 20-line budget that `test_body_template_keeps_the_create_headings_and_markers` (`tests/skills/test_release_testing_templates.py` line 76) still asserts while pull request 1381 is open, and that test also checks the 11 headings, so it is never deselected: make this one edit only after pull request 1381 has merged and `origin/integration` is merged into the branch (finding R-25 stays OWNER-GATED in the ledger, waiting for that merge, until then).

Acceptance criteria:
- T12.AC1: `tests/skills/test_release_testing_templates.py` asserts the three new templates exist, each starts with a stub comment as `SK/templates/result.md` does, and the evidence stub's first line passes the same regular expression `record.sh` uses for `FIRST_RE` (a test imports the pattern text from the script header or re-derives it and runs `record.sh result` against a filled stub in the existing scratch harness).
- T12.AC2: The same file asserts `SK/templates/parent-body.md` still has the 11 headings of `src/superclaude/skills/sc-issue-protocol/templates/issue-feature-simple.md`, and ends with its two markers; the further assertion that no heading is directly followed by another heading is added together with the parent-body edit, after pull request 1381 has merged (until then the ledger line for R-25 is OWNER-GATED, waiting for that merge).
- T12.AC3: A test in `tests/skills/test_release_testing_protocol.py` asserts Wave 0 of `SK/SKILL.md` names `mktemp -d` and that the three stubs are named in the file table.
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
Start sha: 70944aa28d9548463a180a79f514482ee6387a7f
Diff against the start snapshot: the unified diff is the file /tmp/rt-fix-z7RrL7Bq/diffs/T12-diff-1.patch (read all of it; it holds tracked and untracked changes against the start tree, outside .dev/tasks and .dev/issues). Repo-relative paths in it are relative to /home/coder/workspaces/worktrees/IronClaude/fix-release-testing.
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
