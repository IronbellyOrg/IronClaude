## In plain words

Background: issue 1301 reported that the issue templates name completion criteria and priority differently. This is Part A of two pull requests. Part A puts `## Priority` first and one `## Acceptance Criteria` heading in all eight issue-body templates, and adds a test that keeps them aligned. Part B (a second pull request) makes `/sc:issue --create` write the Priority issue field and the Project Priority field and check that field, labels and the body line agree.

What each answer does: no answer needed. This is a review request.

Risks: the Priority line moves to the top of every template, so tests that pinned the old order changed (listed below). Installed copies under `~/.claude/` keep the old layout until users run `superclaude update`; the reader that extracts criteria accepts both layouts.

## What changed

- Eight templates: the four create templates (`templates/issue-{bug,feature}-{simple,complex}.md`) and the four core templates (`ISSUE-HANDOFF.md`, `ISSUE-BACKLOG.md`, `ISSUE-STANDARD.md`, `ISSUE-FULL.md`) start with `## Priority`; the core templates rename `## Done when` to `## Acceptance Criteria` and drop the bold `**Priority.**` line.
- New test `tests/skills/test_issue_template_consistency.py` (28 items). It failed on the old layout (9 failed, 19 passed before the template edits) and passes now.
- `tests/skills/test_issue_criteria.py`: 8 new `SHAPES` rows (old and new layouts, edge cases). `issue_criteria.py` is unchanged.
- Pins updated with no assertion deleted or loosened: `tests/skills/test_issue_protocol.py`, `tests/cli/test_issue_body_templates.py`.
- `src/superclaude/core/ISSUE-TIERS.md`: new section `## Shared layout of issue bodies`.
- One sentence of `refs/create.md`, four rows of `SKILL.md`, one comment line of `src/superclaude/cli/sweep/ask_format.py`, three places of `docs/testing/release/G01-routing-help.md`.

## Files outside the issue's own allowed list

- The four extra files (`tests/cli/test_issue_body_templates.py`, `ISSUE-TIERS.md`, `ask_format.py`, `G01-routing-help.md`). Owner, relayed by the coordinator, 2026-12-22, chat: "1454 and 1301 - yes the plans can change the extra files".
- Three files added during the work, because pinned tests tie them to the create template: `src/superclaude/skills/sc-release-testing-protocol/templates/parent-body.md`, `.../templates/test-body.md` (the `## Priority` block moved to the top, no wording change) and `tests/skills/test_release_testing_file_tests.py` (one `startswith` pin). Owner, relayed by the coordinator (COORD-IronClaude), 2026-12-22, chat: "1301: Yes, move the priority block to the top".
- Owner direction on the layout, relayed 2026-12-22: "2b) if priority is at the top then it shouldn't come after anything".

## Checks

- Focused tests (nine files, including the new one): 2,523 passed. The release-testing tests: 1,105 passed. `tests/skills`, `tests/cli` and `tests/commands`: all pass except the checks listed as fixed above; `make lint`, `make sync-dev` and `make verify-sync` pass.
- Not run: the full `make test` suite (Part B runs it), and the live release test G01 (run it by name in the next release test; it is not selected by path for this change).

## Notes for the maintainer

- `## Fix approach` and `## Test plan` stay create-only sections, so the issue's own re-check command still lists different heading sets for those two names.
- Issue 971 (front matter) may also touch these templates: whichever pull request merges second rebases on `origin/integration`, reruns `tests/skills/test_issue_template_consistency.py` and the heading, marker, extraction and install tests, and reconciles the layout rule.
- The diff is above the issue's 300-line limit; the coordinator approved the two-part split (this is Part A, Tasks 1 to 15).
- Plan: `.dev/tasks/to-do/TASK-WF-designSpecR2-20261222-160730/` (ledger `progress.md`). The 15-issue template adherence audit is already appended to the issue body, so no audit work was done.

Refs #1301

🤖 Generated with [Claude Code](https://claude.com/claude-code)
