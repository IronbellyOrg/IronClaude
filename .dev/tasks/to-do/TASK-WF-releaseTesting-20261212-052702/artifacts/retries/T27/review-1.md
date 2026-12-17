# t27 review: HOW-WE-WORK rows for /sc:release-testing

Reviewer: independent. Diff: /tmp/rt-diffs/t27.diff. Worktree: /home/coder/workspaces/worktrees/IronClaude/release-testing-skill (branch clayphi/issue-1267-skill). Read-only; nothing edited, staged or committed.

## Verdict: PASS (no Blocking findings)

## What I checked

- Placement: the job row is line 238 of src/superclaude/core/HOW-WE-WORK.md, directly after the `/sc:post-release` row (237). The Other commands row is line 305, between `/sc:pm` and `/sc:sweep` (alphabetical).
- Plugin copy: `cmp src/superclaude/core/HOW-WE-WORK.md plugins/superclaude/skills/sc-recommend/refs/HOW-WE-WORK.md` printed nothing (identical). Both diffs carry the same hash (28950dee0..ab143a782).
- Tests: `release-testing` is in `_OTHER_COMMANDS` (tests/core/test_how_we_work_routing_table.py) and in `_POST_REFRESH_ADDITIONS` (tests/recommend/test_routing_refresh.py).
- Added lines: no em or en dash, and none of the words integration, master, main (grep on the `+` lines returned nothing). The rows say "the development branch" and "the staging branch" only.
- Facts, each checked against src/superclaude/commands/release-testing.md and src/superclaude/skills/sc-release-testing-protocol/SKILL.md (plus refs/run.md and refs/promote.md for the waiver and flow rules):
  - Flags `--commit <sha>` and `--team <path>`, both optional: matches. Without `--commit`, the tip of the development branch: matches (Options table; Wave 1).
  - `--team` names the team file that proposes assignees: matches.
  - One development commit on the staging branch through a pull request pinned to that commit: matches (command Promotes bullet; SKILL Wave 1, `--frozen-head`).
  - Parent issue plus one issue per catalogue test; runs `agent` and `live` rows; posts evidence: matches.
  - At most 2 fix cycles: matches (command; SKILL Wave 3 "at most 2 fix cycles (3 passes)").
  - Posts the owner's go or no-go record that `sc:release` checks: matches (command Records bullet and Related Commands).
  - Never runs a `human` row: matches. A person or the orchestrator, never a worker: matches (command intro).
  - Asks who each issue is assigned to, then go or no-go once: matches (Will list).
  - Order sentence: `sc:release-prep` then `/sc:release-testing` then `sc:release` then `/sc:post-release`. Matches the required order. The command file says release-prep runs before this command and `/sc:release` runs the record check on what this command recorded. `/sc:post-release` after release is the existing row's own premise (it takes an existing tag).
- Tests: `uv run pytest tests/core tests/commands tests/recommend -q` gave 998 passed, 2 failed. See N4: both failures are caused by another task's edit to CLAUDE.md, not by this diff.

## Findings

### M1 (Medium): the waiver wording suggests any test can be waived with the owner's words
The job row says it "never runs a `human` test or waives a test without the owner's own words". The sources are stricter: SKILL.md "Will Not Do" and refs/run.md say a safety row (C1, U1 to U3, A1 to A6) is never waived at all, and "Never ask the owner to waive a safety row". The row reads as if the owner's words are enough for any test. A reader routing from this table could offer a safety-row waiver. Not Blocking: it is an imprecision, the skill itself refuses it. Suggested wording: "never runs a `human` test, never waives a safety test, and waives no other test without the owner's own words".

### N1 (Note): "asks first" is attached to the go or no-go too
Job row: "Changes files and posts to GitHub, and asks first: who each issue is assigned to, and the owner's go or no-go." Only the assignee question comes before filing; go or no-go comes at the end. The Other commands row has the order right ("asks first who each issue is assigned to, then asks for go or no-go once"). Wording only.

### N2 (Note): "Changes files" is loose
The skill keeps its working files in a private temporary directory outside the checkout (command, Outputs). What changes is the repository on GitHub (staging branch, issues, fix pull requests, posted record) and, per the CLAUDE.md edit in the worktree, a temporary checkout made by `promote.sh`. "Changes files" is not false but may suggest edits to the user's working tree. The command file's own phrase is that it "opens issues, merges pull requests". Neither new row says it merges pull requests (it does, through `promote.sh`); the "puts one commit on the staging branch" wording implies it.

### N3 (Note): slash usage in the order sentence is uneven
`sc:release-prep` and `sc:release` have no leading slash, `/sc:release-testing` and `/sc:post-release` do. This looks deliberate: neither `release.md` nor `release-prep.md` exists in src/superclaude/commands in this checkout, and the tests resolve any `/sc:<name>` token to a command file, so a slash would fail them. It reads oddly but is safe. Both names appear in the command file (Related Commands), so the claim is sourced.

### N4 (Note): two failing tests are not from this diff
`tests/core/test_project_claude_md_absolute_rules.py::test_rule_section_is_unchanged[### Parallel Development with Git Worktrees]` and `::test_claude_md_does_not_grow` fail (CLAUDE.md is 18747 bytes, ceiling 18563; section hash changed, "needs the issue 769 owner's yes"). `git diff CLAUDE.md` shows an uncommitted edit by another task (the exception list now names the `promote.sh` checkout). This diff does not touch CLAUDE.md. The acceptance command is red until that other change gets the owner's yes or is reverted, so the caller should not read the red as this task's fault. The other 998 tests pass.

## Routing-table block question
Leaving the command out of the routing-table block (lines 323 to 358) and giving it only a job row plus an Other commands row is consistent with the tests:
- `_EXPECTED_IDS <= set(ids)` (test line 197) is a subset check, so not adding a routing id fails nothing; adding one is also allowed.
- The Other commands test (lines 287 to 299) pins the first-cell members to `_OTHER_COMMANDS`, which now includes `sc:release-testing`. It forbids `sc:post-release`, `sc:help`, `sc:cli-eval`, `sc:init-lite`, `sc:validate-tests` there, because those live in the routing block; nothing forbids the reverse.
- The prose job table (starting line 226) is not a marker block and no test pins its rows.
Difference from post-release: `/sc:post-release` has a prose row and a routing-block row (id `post-release`, test S13) and no Other row. `release-testing` has a prose row and an Other row, no routing row. That follows the task as written; the effect is that `/sc:recommend` has no outcome route for release testing and can reach it only through the Other commands list ("entries can be referenced by outcome routes"). Note-level, not a defect.

## Blocking
None.
