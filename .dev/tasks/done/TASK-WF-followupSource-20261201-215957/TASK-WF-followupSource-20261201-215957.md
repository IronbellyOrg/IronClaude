---
schema: workflow-plan/1.2
source: ./source.md
strategy: systematic
depth: quick
slug: TASK-WF-followupSource-20261201-215957
version: "1"
priority: Medium
created_date: "2026-12-01"
---

# Follow-up to pull request 1032 (issue 921): four review fixes

Source: ./source.md
Goal: The shipped issue-template guidance names the repository on every `gh issue` command, defines "area" for the Breadth factor, no longer hard-codes this repository's Makefile targets in the Full template, and tells bug issues to plan before they implement, with each fix pinned by a test.

## Constraints

- Edit only files under `src/superclaude/` and `tests/`, plus one line in `CHANGELOG.md`. Run `make sync-dev` after editing and never stage anything under `.claude/` (except `.claude/settings.json`) or `.dev/issues/`.
- The new core files must stay repository-neutral: `src/superclaude/core/ISSUE-TIERS.md` and `src/superclaude/core/ISSUE-FULL.md` name no repository, no `src/superclaude/`, no `/home/` and no "clickup" (`test_tiers_file_is_shipped_installed_and_names_no_forbidden_text` and the forbidden-text tests enforce this). Use the placeholder `<owner/repo>`, never a real repository name.
- Do not change the feature templates (`issue-feature-simple.md`, `issue-feature-complex.md`), the L5 line of `ISSUE-FULL.md`, or the existing pinned substrings `gh issue comment <number> --body-file <the cards copy>` and `--title "<title>" --body-file <the copy>`.
- Rule 10 in `src/superclaude/core/CLAUDE.md` stays exactly one line.

## Phase 1: Tier guide and rule 10

## Task 1: Define "area" and name the repository in ISSUE-TIERS.md

Edit `src/superclaude/core/ISSUE-TIERS.md`. Directly after the "Size anchors:" line (line 19) add one sentence: "An area is the first folder of a path (for example `docs` or `scripts`); where one folder holds separate parts side by side (one folder per skill, module or package), each part is its own area; two files in one area count once." Keep the Breadth row (line 12) unchanged, including its words "for a decision or a question" and "read or compared". In the "How to use the template" paragraph (line 36) append ` --repo <owner/repo>` to the end of `gh issue create --title "<title>" --body-file <the copy>` and to the end of `gh issue comment <number> --body-file <the cards copy>`, leaving the text before it unchanged.

Add tests to `tests/cli/test_issue_body_templates.py` next to `test_tiers_file_keeps_the_breadth_coupling_and_full_posting_rules` (line 239): one asserts the area sentence is in `ISSUE-TIERS.md`; one asserts that every `gh issue create` and `gh issue comment` command in the file continues, after its `--body-file <...>` argument, with ` --repo <owner/repo>`. The existing assertions at lines 253 and 263 must keep passing.

Acceptance criteria:
- `src/superclaude/core/ISSUE-TIERS.md` contains the area sentence exactly once, directly after the "Size anchors:" line, and still contains "for a decision or a question" and "read or compared".
- Both `gh issue` commands in `ISSUE-TIERS.md` end with ` --repo <owner/repo>`, and the file names no real repository (the forbidden-text test `test_tiers_file_is_shipped_installed_and_names_no_forbidden_text` still passes).
- The two new tests in `tests/cli/test_issue_body_templates.py` pass, and each fails when its line is reverted (the area sentence removed, or ` --repo <owner/repo>` removed from either command).
- `test_tiers_file_keeps_the_breadth_coupling_and_full_posting_rules` and `test_tiers_file_table_matches_the_complexity_framework` still pass.

## Task 2: Name the repository in rule 10 of the distributed CLAUDE.md

Depends on: Task 1

Edit rule 10 on line 43 of `src/superclaude/core/CLAUDE.md`: append ` --repo <owner/repo>` directly after `--body-file <the copy>` inside the `gh issue create ...` command, so the sentence reads `run \`gh issue create --title "<title>" --body-file <the copy> --repo <owner/repo>\`` and everything else on the line is unchanged (the clause "never edit the installed template" stays). Extend `test_claude_md_has_exactly_one_issue_rule_line` (line 256 of `tests/cli/test_issue_body_templates.py`) so it also asserts that the rule-10 line contains `--body-file <the copy> --repo <owner/repo>`; its existing pin `--title "<title>" --body-file <the copy>` (line 263) must still hold.

Acceptance criteria:
- Rule 10 in `src/superclaude/core/CLAUDE.md` is still a single line and contains `gh issue create --title "<title>" --body-file <the copy> --repo <owner/repo>`.
- `test_claude_md_has_exactly_one_issue_rule_line` passes with the new assertion and fails if ` --repo <owner/repo>` is removed from rule 10.
- `tests/commands/test_issue_command.py` (its `RULE_10_LINE` sentence pins the `/sc:issue` text, not the `gh` command) and `test_no_file_still_says_rule_10_is_unchanged` still pass.

## Phase 2: Full template gates and bug templates

## Task 3: Make the Full template's sync and lint gates placeholders

Edit `src/superclaude/core/ISSUE-FULL.md`. In the layered definition of done (lines 229 to 234) change the L2 item to `**L2, sync:** {{REQUIRED. the command that regenerates and verifies generated or mirrored files, and what a clean result is; or N/A: no generated files}}` and the L4 item to `**L4, lint:** {{REQUIRED. the lint or type-check command; or N/A: none configured}}`, each keeping its existing checkbox prefix and bold label. In the guardrails paragraph (line 118) replace "plus whatever `make sync-dev` regenerates under ignored paths" with "plus {{OPTIONAL. files the repository's sync step regenerates under ignored paths; or N/A: none}}". Leave the L1, L3, L5 and L6 items alone. Add a test to `tests/cli/test_issue_body_templates.py` (next to `test_full_file_guide_and_judge_changes`, line 165) asserting that `ISSUE-FULL.md` contains none of `make sync-dev`, `make verify-sync` and `make lint`, and that its L2 and L4 items are `{{REQUIRED.` placeholders that offer an `N/A:` option.

Acceptance criteria:
- `src/superclaude/core/ISSUE-FULL.md` contains none of `make sync-dev`, `make verify-sync` and `make lint`; its L2 and L4 items and the guardrails (a) clause read exactly as given above.
- The new test passes and fails if any of the three Makefile phrases is put back.
- `test_full_file_has_both_markers_once_body_before_cards`, `test_full_file_body_links_the_cards_by_their_exact_heading`, `test_full_file_guide_and_judge_changes` and `test_new_tier_file_is_shipped_installed_and_ends_with_its_marker` still pass, so the markers are unchanged and "Done when" stays inside the first 20,000 characters.

## Task 4: Send bug issues through the fix plan before implementation

Edit `src/superclaude/skills/sc-issue-protocol/templates/issue-bug-complex.md` (line 93) and `src/superclaude/skills/sc-issue-protocol/templates/issue-bug-simple.md` (line 63), identically: replace the Commands line with `Commands, in order: /sc:troubleshoot "<symptom>" --scope <path> --fix, then /sc:implement <plan path printed by the planning step>, then /sc:pr-submit --monitor 3.` Leave every other line of both files, and both feature templates, unchanged. In `tests/skills/test_issue_protocol.py` add a parametrized test next to `test_bug_fix_approach_starts_with_troubleshoot_and_uses_real_flags` (line 889), over `_BUG_STEMS`, asserting the Commands line contains ` --fix, then /sc:implement <plan path printed by the planning step>`. The existing flag test must keep passing: `--fix` exists in `src/superclaude/commands/troubleshoot.md`.

Acceptance criteria:
- Both bug templates carry the new Commands line byte for byte, and `test_plan_block_is_identical_in_each_pair_and_across_all_four` still passes.
- `test_bug_fix_approach_starts_with_troubleshoot_and_uses_real_flags` passes for both bug templates, and the new test passes and fails if `--fix` is removed from either template.
- `test_feature_commands_line_keeps_the_generic_route` still passes, and `make sync-dev` followed by `make verify-sync` reports `.claude/` in sync with `src/superclaude/`.

## Phase 3: Changelog and whole-follow-up check

## Task 5: Record the follow-up in the changelog and run the related checks

Depends on: Task 4

Add one bullet under `## [Unreleased]` in `CHANGELOG.md`, below the existing issue 921 section, describing the follow-up: area defined in `ISSUE-TIERS.md`, `--repo <owner/repo>` on the `gh issue` commands of `ISSUE-TIERS.md` and rule 10, Makefile gates in `ISSUE-FULL.md` turned into placeholders, bug templates now plan through `/sc:troubleshoot --fix`; end it with `Refs #921`. Change no other doc.

Acceptance criteria:
- `CHANGELOG.md` has exactly one new bullet naming the four fixes and `Refs #921`, and no other line of `CHANGELOG.md` changes.
- `uv run pytest tests/cli/test_issue_body_templates.py tests/skills/test_issue_protocol.py tests/commands/test_issue_command.py tests/docs -q` passes.
- `make verify-sync` reports in sync and `make lint` reports no errors.
- `git diff origin/integration --stat` lists only `CHANGELOG.md`, `src/superclaude/core/CLAUDE.md`, `src/superclaude/core/ISSUE-TIERS.md`, `src/superclaude/core/ISSUE-FULL.md`, the two bug templates, the two test files named above and files under `.dev/tasks/`.
