---
schema: workflow-plan/1.2
source: ./source.md
strategy: systematic
depth: standard
slug: TASK-WF-issueSummary-20261201-203616
version: "1"
priority: Medium
created_date: "2026-12-01"
---

# Issue template update (#921): Lite, Standard and Full issue templates, tier rule 10, and the four /sc:issue templates

Source: ./source.md
Goal: A person or agent filing a handoff or backlog issue gets one of three decision-bearing templates (Lite, Standard, Full) chosen by the complexity tier rule; rule 10 names the tiers; and the four `/sc:issue --create` templates carry the owner-approved rewrite with the five bug-template gaps, with every pinned test and doc updated in step.

## Constraints

- The "Decided for this work" section of `./source.md` is the agreed spec; nothing in it waits for an owner answer. Where the summary says Recommendation, follow it.
- The final texts of the four `/sc:issue` templates and the base texts of the new family live in comments of GitHub issue 921, not on disk. Read them with `gh issue view 921 --repo IronbellyOrg/IronClaude --json comments --jq '.comments[<n minus 1>].body'` (comment n of the thread is array index n minus 1): comments 1 to 4 are Full part 1, Full part 2, Standard and Lite (each inside a four-backtick markdown fence); comments 6 to 9 are bug simple, bug complex, feature simple and feature complex; comment 10 is the judge review (section 7 lists the changes to apply to the new family); comment 11 is the five bug gaps; comment 12 is the tier rule. This is a read-only GitHub call. Never post, edit or label anything on GitHub.
- Edit only under `src/superclaude/`, `tests/`, `docs/` and `CHANGELOG.md`. Never edit `~/.claude/`, never hand-edit or stage anything under `.claude/` (git-ignored; `make sync-dev` regenerates it), and add no plugin copy of any issue file (`tests/cli/test_issue_body_templates.py` forbids one).
- Leave untouched: the sentence at `src/superclaude/skills/sc-issue-protocol/refs/create.md:82` (pinned byte for byte by `tests/skills/test_issue_worker_agents.py:34-40` and `tests/skills/test_issue_protocol.py:837`), the template table rows of `src/superclaude/skills/sc-issue-protocol/SKILL.md`, the three `src/superclaude/agents/issue-worker-t{1,2,3}.md` files, the Priority rule set table in `refs/create.md`, and `scripts/estimate_filter.py`.
- Out of scope: any scoring script or code that reads the complexity framework (issue 923 and its consumers), unifying the two unknown-value phrases (`Not known yet` in the `/sc:issue` templates, `N/A: <reason>` in the new family), and editing worker agents.
- No new core file may name the upstream repo, the fork repo, `clickup`, or contain `<!-- sc:issue:` in any form. Repo names in the templates are placeholders such as `<owner/repo>`.
- Find lines by text, not by number: PRs 966, 967, 968 and 1017 moved lines in `SKILL.md`, `commands/issue.md`, `refs/create.md` and `docs/designs/sc-issue-command.md`.
- Run Python through `uv run` only.

## Phase 1: Plan-block wording and the four /sc:issue templates

## Task 1: Rewrite the Fix approach and Test plan bullets in refs/create.md

In `src/superclaude/skills/sc-issue-protocol/refs/create.md`, under "Required plan sections (Priority, Fix approach, Test plan)", edit only the Priority, Fix approach and Test plan bullets (found by text, currently near lines 84 to 86; the sentence "At every depth ... every other section keeps the "Not known yet" rule" and the Priority rule set table stay unchanged). Before any edit, run `uv run pytest tests/cli/test_issue_body_templates.py tests/cli/test_how_we_work_install.py tests/commands/test_issue_command.py tests/skills/test_issue_protocol.py tests/skills/test_issue_worker_agents.py -q` and save its output to `./artifacts/t1-baseline.log`; it must pass before the first edit.

- Priority bullet: exactly one of Urgent, High, Medium or Low, a colon, then a one-line reason naming the trigger from the Priority rule set below it.
- Fix approach bullet: append "; the allowed files with an estimated diff size and one stop-and-ask sentence; and one line each for the drawback and the rollback" to the existing sentence.
- Test plan bullet: replace with "the tests to add or change (one of them fails without the change), the regression gate (each as a command), and how a reviewer verifies the result, as checkboxes that each name the command".

Acceptance criteria:
- `./artifacts/t1-baseline.log` shows the five named test files passing before any edit.
- The three bullets in `refs/create.md` carry the wording above, and `git diff` of that file shows no change to the pinned plan-sections sentence at `:82`.
- `uv run pytest tests/skills/test_issue_worker_agents.py tests/skills/test_issue_protocol.py -q` still passes for the create.md-related checks (a failure that names a template heading is expected until Tasks 2 to 4 land and is not a Task 1 failure).

## Task 2: Rewrite the two feature templates from comments 8 and 9

Replace the body of `src/superclaude/skills/sc-issue-protocol/templates/issue-feature-simple.md` with the code block of comment 8 (3,330 characters) and of `issue-feature-complex.md` with the code block of comment 9 (4,510 characters), copied exactly. Keep every heading, marker and "Not known yet" intake rule those texts carry, and keep the plan block (Priority, Fix approach, Test plan) as the last three headings, in that order. The plan block text must be the same in the two feature templates and in the two bug templates of Task 3 (Task 4 pins that with a test).

Acceptance criteria:
- The two files match the code blocks of comments 8 and 9 character for character (compare with `diff` against a copy of the comment text saved under `./artifacts/t2-comment8.md` and `./artifacts/t2-comment9.md`).
- Each file still ends with its pinned last-line marker and the last three headings are Priority, Fix approach, Test plan, as `tests/skills/test_issue_protocol.py:746-845` expects.
- A fresh subagent given only the quick-depth rules of `refs/create.md` and the feature-simple template fills it for a sample feature into `./artifacts/t2-blind-fill-feature.md` without running `gh`, keeps every heading, and fills the plan block with no "Not known yet" in Priority, Fix approach or Test plan. If it cannot, fall back to the judge's cut of the summary (keep only the plan block's three changes) and say so in the ledger.

## Task 3: Rewrite the two bug templates from comments 6 and 7 with the five bug gaps

Replace the body of `src/superclaude/skills/sc-issue-protocol/templates/issue-bug-simple.md` with the code block of comment 6 (3,493 characters) and of `issue-bug-complex.md` with the code block of comment 7 (4,343 characters), then apply the five gaps of comment 11 to both, as the summary specifies:

- Fix approach starts with `/sc:troubleshoot`: the "Commands, in order" example becomes `/sc:troubleshoot "<symptom>" --scope <path>`, then `/sc:implement`, then `/sc:pr-submit --monitor 3`. Check `src/superclaude/commands/troubleshoot.md` first and use only flags that exist there (`--scope` must be one of them; if not, drop it).
- Test plan for a bug: under "Tests to add or change" the first item is a test that fails on today's code for the reason in Current Behavior, written first; the manual check is allowed only when no automated test fits.
- Root Cause: both bug templates carry `## Root Cause (from /sc:analyze)` in the part they share (one line with `path:line` and a tag, or "Not known yet"); remove the complex-only "For Development Team (Root Cause Analysis)" heading, so the complex template only adds a block on top of the simple one.
- Both bug templates get `## Acceptance Criteria` with one checkbox placeholder, placed after Expected Behavior.
- The Environment version line reads: Version: <package or tool version of the repo this bug is in, branch or commit, and the date you read it, or "Not known yet">.

Acceptance criteria:
- Both bug templates contain `/sc:troubleshoot` in Fix approach, `## Root Cause (from /sc:analyze)`, `## Acceptance Criteria` directly after Expected Behavior, the new Version line, and no "Root Cause Analysis" heading (`grep -n "Root Cause Analysis" src/superclaude/skills/sc-issue-protocol/templates/issue-bug-*.md` prints nothing).
- `extract_items(body)` in `src/superclaude/skills/sc-issue-protocol/scripts/issue_criteria.py:288` returns the items of a filled bug body's Acceptance Criteria section (call it from `uv run python -c` with the script's directory on the path, and record the result in `./artifacts/t3-criteria.log`); the script itself is not edited.
- The plan block (Priority to Test plan) is byte-identical across all four templates (checked by Task 4's test).
- A fresh subagent fills the bug-simple template for a sample bug into `./artifacts/t3-blind-fill-bug.md` without running `gh`, keeps every heading and fills the plan block.

## Task 4: Update the template pins in tests and the design doc

Depends on: Task 2, Task 3

In `tests/skills/test_issue_protocol.py` update `_BUG_SIMPLE_BODY` and `BUG_COMPLEX` (around lines 48 to 73) so the simple bug heading list gains `Root Cause (from /sc:analyze)` and `Acceptance Criteria` in the positions the new template uses, and `BUG_COMPLEX` is that list plus only its added block (no "For Development Team (Root Cause Analysis)"). Update the feature heading lists and the plan-block checks (around lines 746 to 845) for any heading the new feature texts changed. Add new tests: the plan block is byte-identical in all four templates; both bug templates name `/sc:troubleshoot` and every `--flag` they use exists in `src/superclaude/commands/troubleshoot.md`; the first "Tests to add or change" item of both bug templates asks for a test that fails today. In `docs/designs/sc-issue-command.md` update the section table (around lines 281 to 288, bug rows at 283 and 284) and the note on the plan block to list the new headings and say the plan block now carries allowed files with a diff estimate, a stop-and-ask sentence, drawback and rollback.

Acceptance criteria:
- `uv run pytest tests/skills/test_issue_protocol.py tests/skills/test_issue_worker_agents.py tests/skills/test_issue_estimate_filter.py -q` passes, and the new tests fail when one plan-block character is changed in one template (try it once, then undo it).
- `docs/designs/sc-issue-command.md` section table matches the four template heading lists in the tests (Grep for "Root Cause Analysis" in that file finds no remaining claim about a complex-only root-cause heading).
- `tests/skills/fixtures/issue_create/issue-*.json` fixtures still load in the existing tests (the fixtures and `scripts/estimate_filter.py` are not edited).

## Phase 2: New core issue-template family

## Task 5: Put the Lite body into the two stubs

Replace `src/superclaude/core/ISSUE-BACKLOG.md` with the Lite code block of comment 4 (1,151 characters) with the judge's changes of comment 10 section 7 applied: a Priority line with one line for each of Urgent, High, Medium and Low after the TL;DR; "who needs it" in the TL;DR; the bridge phrase `N/A: not known: <what was searched>` and the sentence "Priority, the plan and Done when are never N/A"; the closing marker `<!-- issue-template: lite -->` as the last non-empty line. Write `src/superclaude/core/ISSUE-HANDOFF.md` with the same body but its last `##` heading "Who it is for" (placeholder: the person or agent this is handed to) instead of "Pick-up note". Each file keeps exactly four `##` headings in the existing order with non-empty text directly under each, so the pin at `tests/cli/test_issue_body_templates.py:38-46` keeps passing unchanged. The file header comment names the tier choice by complexity and scope and points to `ISSUE-TIERS.md` (written in Task 8) for the factors. Do not point at `~/.claude/skills/sc-issue-protocol/refs/create.md`.

Acceptance criteria:
- `uv run pytest tests/cli/test_issue_body_templates.py -q` passes with `_HEADINGS` unchanged.
- A new parametrized test in `tests/cli/test_issue_body_templates.py` asserts the last non-empty line of each stub is `<!-- issue-template: lite -->` and that neither stub contains `<!-- sc:issue:`, "clickup", "SuperClaude-Org", "SuperClaude_Framework" or "IronbellyOrg".
- A fresh subagent fills `ISSUE-HANDOFF.md` from a sample case into `./artifacts/t5-blind-fill-lite.md` with no help, keeps every heading and the marker, and leaves Priority filled.

## Task 6: Add ISSUE-STANDARD.md

Depends on: Task 5

Create `src/superclaude/core/ISSUE-STANDARD.md` from the Standard code block of comment 3 (4,687 characters) with the judge's changes of comment 10 section 7 applied: a Priority line (one line for each of Urgent, High, Medium and Low) after the TL;DR; the bridge phrase `N/A: not known: <what was searched>` with the sentence "Priority, the plan and Done when are never N/A"; "who needs it" in the TL;DR; optional hours with no Complexity word; an ordered Steps item labelled "a proposal until the owner answers"; "a test that fails without the change" in Done when; the sentence "nothing is posted, pushed or merged without the owner's typed go in chat"; the four Priority levels written into the file itself. Add `ISSUE-STANDARD.md` to `KNOWN_CORE_FILES` in `src/superclaude/cli/install_core.py` (the frozenset at the top of the file, kept in alphabetical order). The file ends with `<!-- issue-template: standard -->` as its last non-empty line and names the markers `sc:issue:claim` and `sc:issue:accuracy-check` only as bare words inside a "never write" sentence.

Acceptance criteria:
- `uv run pytest tests/cli/test_how_we_work_install.py tests/cli/test_issue_body_templates.py -q` passes, including `test_known_core_set_matches_shipped` with the new name.
- A new test asserts the file's last non-empty line is `<!-- issue-template: standard -->`, that it contains no `<!-- sc:issue:`, "clickup", "SuperClaude-Org", "SuperClaude_Framework" or "IronbellyOrg", that it has the four Priority level words, and that it contains "a test that fails without the change".
- `install_core.install_core_files` copies the file byte for byte (extend the shipped-and-installed test's name list to cover it).
- A fresh subagent fills the Standard template from a sample case into `./artifacts/t6-blind-fill-standard.md`, keeps every heading, fills Priority, the plan and Done when, and leaves the marker as the last line.

## Task 7: Add ISSUE-FULL.md with the body skeleton, the cards skeleton and the fill guide

Depends on: Task 6

Create `src/superclaude/core/ISSUE-FULL.md` from comment 1 (Full part 1, the issue body skeleton, 20,361 characters) and comment 2 (Full part 2, the decision-cards comment skeleton, 4,407 characters; first comment headed exactly "Decision cards D1 to D{{N}}" with its ballot-box emoji, and the body links it by that heading), with the judge's Full-only changes of comment 10 section 7 applied: a Priority line in the T0 metadata; the bridge phrase and "Priority, the plan and Done when are never N/A"; "who needs it" in the TL;DR; optional hours with no Complexity word; an ordered Steps item labelled "a proposal until the owner answers"; a defect-facts sentence in the fact register; optional success-measure and documentation checks; a portable repo-ban line (no `src/superclaude/` path and no home path); and no Type or Suggested label in the metadata. In the fill guide add: when the case is large, keep "Done when" inside the first 20,000 characters of the body, because closeout reads only that much (`src/superclaude/skills/sc-closeout-protocol/scripts/settle.sh:931,972`). The body part ends with `<!-- issue-template: full -->`; the cards part ends with `<!-- issue-template: decision-cards -->`, which is the file's last non-empty line. Add `ISSUE-FULL.md` to `KNOWN_CORE_FILES`.

Acceptance criteria:
- `uv run pytest tests/cli/test_how_we_work_install.py tests/cli/test_issue_body_templates.py -q` passes.
- A new test asserts: both markers are present once each, the body marker comes before the cards marker, the file's last non-empty line is the cards marker, the heading "Decision cards D1 to D{{N}}" appears in the cards part and is linked from the body part, the 20,000-character guide sentence is present, and the file contains no `<!-- sc:issue:`, "clickup", "SuperClaude-Org", "SuperClaude_Framework", "IronbellyOrg", `src/superclaude/` or `/home/` text.
- The character count of the file is reported in `./artifacts/t7-size.log` (expected about 24,800 characters of template, plus the guide).

## Task 8: Add ISSUE-TIERS.md with the shipped tier text

Depends on: Task 7

Create `src/superclaude/core/ISSUE-TIERS.md` as one short core file holding the tier rule of section 4 of `./source.md`: the seven factor names (Size, Breadth, Unknowns, Consequence, Coupling, Authority, Options) with the 0 to 3 scale, one line per factor saying what it measures (read the anchors in `docs/reference/complexity-framework.md` lines 27 to 170 and condense them; do not link to that file as the only source because installed copies cannot read `docs/`), the four-row tier table (None, Lite, Standard, Full) read from the top with the first matching row winning, and the rules: score each decision on its own, the issue's tier is the highest tier any one decision reaches, the number of decisions never raises it, the cutoffs are provisional so an agent may go one tier up when unsure, tier None needs no template, and Lite is `ISSUE-BACKLOG.md` for parked work or `ISSUE-HANDOFF.md` for handed-over work, Standard is `ISSUE-STANDARD.md`, Full is `ISSUE-FULL.md`. Add `ISSUE-TIERS.md` to `KNOWN_CORE_FILES`. Write no scoring script. Do not add an issue-template marker to this file: it is guidance, not a body to copy.

Acceptance criteria:
- `ISSUE-TIERS.md` is in `KNOWN_CORE_FILES`, `uv run pytest tests/cli/test_how_we_work_install.py -q` passes, and it contains no `<!-- sc:issue:`, "clickup", "SuperClaude-Org", "SuperClaude_Framework" or "IronbellyOrg".
- A new test in `tests/cli/test_issue_body_templates.py` asserts the file names all seven factors, all four tier names and the three template file names, and the sentence that the number of decisions never raises the tier.
- The table rows agree with the tier table of `./source.md` section 4 and with `docs/reference/complexity-framework.md` lines 356 to 369 (a reader comparing the three finds no different cutoff).

## Phase 3: Rule 10 and its lockstep sentences

## Task 9: Change rule 10, SKILL.md, commands/issue.md and RULE_10_LINE together

Depends on: Task 8

In `src/superclaude/core/CLAUDE.md` rewrite rule 10 (the single line starting "10. **Issues**", currently line 43) to pick the template by tier: tier by complexity and scope (read `~/.claude/ISSUE-TIERS.md`), none needs no template, Lite is `~/.claude/ISSUE-HANDOFF.md` for work handed to another person or agent or `~/.claude/ISSUE-BACKLOG.md` for parked work, Standard is `~/.claude/ISSUE-STANDARD.md`, Full is `~/.claude/ISSUE-FULL.md`; it keeps copy to a temporary file, "fill every section", `gh issue create --title "<title>" --body-file <the copy>` and "never edit the installed template", and stays one line. Do not add a wait for the owner's typed go to rule 10 itself (the Standard and Full files already carry it). Then change the sentence "rule 10 itself is unchanged and still governs issues filed without `/sc:issue`" to say the same new thing in all three places: `src/superclaude/skills/sc-issue-protocol/SKILL.md` (found by text, currently line 20), `src/superclaude/commands/issue.md` (currently line 21) and `RULE_10_LINE` in `tests/commands/test_issue_command.py` (lines 15 to 20), keeping one fixed wording shared by the three. Update `test_claude_md_has_exactly_one_issue_rule_line` in `tests/cli/test_issue_body_templates.py` on purpose: keep the one-line, "10. **Issues**", "9. **Temporal**" neighbour, `--title "<title>" --body-file <the copy>`, "never edit the installed template" and "fill every section" assertions, keep the handoff and backlog path checks and their order, and add assertions that the rule names the three tiers, "none" and the three new file paths.

Acceptance criteria:
- `uv run pytest tests/cli/test_issue_body_templates.py tests/commands/test_issue_command.py tests/cli/test_how_we_work_install.py -q` passes, and Grep for "rule 10 itself is unchanged" over `src/` and `tests/` finds nothing.
- The three copies of the sentence are identical (`tests/commands/test_issue_command.py` already compares the command and the skill with `RULE_10_LINE`).
- Rule 10 is still a single line and names Lite, Standard, Full and "none".

## Phase 4: Docs, changelog and sync

## Task 10: Update the docs and the changelog

Depends on: Task 9

In `docs/developer-guide/technical-architecture.md` (around lines 34 and 35) add the new core files to the file list; in `docs/testing/v5.0.0/user/D05-routing-core-files-issue-templates.md` edit only lines that state current behaviour ("four headings each" near lines 22, 61, 291 and 317), or leave the file as release history and say so in the ledger; add one `CHANGELOG.md` entry for the three-tier issue template family, rule 10 by tier, the four rewritten `/sc:issue` templates and the five bug-template gaps; optionally fix the stale "NOT posted" heading and sentence in `docs/reference/complexity-framework.md` (around lines 356 to 358) with a one-line edit.

Acceptance criteria:
- `docs/developer-guide/technical-architecture.md` lists `ISSUE-STANDARD.md`, `ISSUE-FULL.md` and `ISSUE-TIERS.md` next to the two stubs.
- `CHANGELOG.md` has one new entry under the unreleased section naming the issue number 921.
- Grep for "four headings" in the files edited by this task finds only statements that are still true (the Lite stubs do have four headings).

## Task 11: Sync the dev copies and run the whole affected suite

Depends on: Task 4, Task 10

Run `make sync-dev` and then `make verify-sync` so the git-ignored `.claude/skills/sc-issue-protocol/` copies match `src/`; do not stage anything under `.claude/`. Run `uv run pytest tests/cli tests/commands tests/skills -q` and `make lint`, saving the output to `./artifacts/t11-suite.log` and `./artifacts/t11-lint.log`. Check the changed-file list with `git status --short` and `git diff --name-only` against the cheatsheet of `./source.md`.

Acceptance criteria:
- `make verify-sync` exits 0 and `make lint` reports no new error.
- `uv run pytest tests/cli tests/commands tests/skills -q` passes; any failure that also fails on `origin/integration` is named in the ledger rather than fixed here.
- `git status --short` lists only files from the cheatsheet of `./source.md`, new files `src/superclaude/core/ISSUE-STANDARD.md`, `ISSUE-FULL.md` and `ISSUE-TIERS.md`, the test files, `docs/` edits, `CHANGELOG.md` and `.dev/tasks/` and `.dev/issues/921/` (the latter is not to be committed); nothing under `.claude/` is listed.
