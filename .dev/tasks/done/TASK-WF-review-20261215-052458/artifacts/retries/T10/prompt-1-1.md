ec92cdfb2bf059a5565b30dc46e811916dd470a3
Review one task for spec compliance.

Task brief:
## Task 10: Add a wave table with entry and exit criteria, and the extended metadata comment

Depends on: Task 9

Findings: R-13, R-24.

`SK/SKILL.md` lines 37 to 47 list the waves as bullets: wave 2 is one sentence (line 45) and nothing says when a wave ends, so with open `human` rows line 66 asks go or no-go on every `VERDICT` while line 73 calls the run `partial`. Replace the bullets by a wave table with the columns Wave, Ref, Commands, Template and Ends when, modelled on `src/superclaude/skills/sc-coordinator-protocol/SKILL.md` lines 57 to 68 and the Entry and Exit lines of `src/superclaude/skills/sc-workflow-protocol/SKILL.md` lines 43 to 63, and state the go or no-go rule for open `human` rows (ask go or no-go once, `status` is `partial` until the rows are posted or waived). Add the extended metadata HTML comment under the frontmatter as `src/superclaude/skills/sc-closeout-protocol/SKILL.md` lines 7 to 11 do (category, complexity, mcp-servers).

Acceptance criteria:
- T10.AC1: A new test in `tests/skills/test_release_testing_protocol.py` parses the wave table and asserts five rows (waves 0 to 4), that every ref and template named in it exists on disk, and that every ref of the file table is named in some row; it fails when a wave row is removed.
- T10.AC2: The Ends when text of wave 4 states that go or no-go is asked once and that open `human` rows keep `status: partial`; a test pins both phrases.
- T10.AC3: `SK/SKILL.md` has the metadata comment and the frontmatter test `test_frontmatter_has_name_description_and_tools_and_no_model` still passes.
- T10.AC4: `test_only_skill_md_wave_0_reads_the_identity_file_and_no_script_does` (`tests/skills/test_release_testing_protocol.py` lines 389 to 399) slices `SK/SKILL.md` on the text `**Wave 0` and `**Wave 1`; it is rewritten to slice the Wave 0 row of the new table (the row that starts `| 0`) and still asserts that only Wave 0 names the identity file and that no script reads it; it fails if the identity-file line appears in the Wave 1 row.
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
Start sha: ec92cdfb2bf059a5565b30dc46e811916dd470a3
Diff against the start snapshot: the unified diff is the file /tmp/rt-fix-z7RrL7Bq/diffs/T10-diff-1.patch (read all of it; it holds tracked and untracked changes against the start tree, outside .dev/tasks and .dev/issues). Repo-relative paths in it are relative to /home/coder/workspaces/worktrees/IronClaude/fix-release-testing.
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
