---
schema: workflow-plan/1.2
source: ./source.md
strategy: systematic
depth: quick
slug: TASK-WF-followup2Source-20261201-223849
version: "1"
priority: Medium
created_date: "2026-12-01"
---

# Follow-up 2 to pull request 1032 (issue 921): one route for the simple bug

Source: ./source.md
Goal: The default `Bug, simple` chain row, its note and the design-table copy of them plan through `/sc:troubleshoot ... --fix` and `/sc:implement <plan path>`, the same route as the two bug templates, with a test that pins it.

## Constraints

- Edit only `src/superclaude/skills/sc-issue-protocol/refs/chains.md`, `docs/designs/sc-issue-command.md`, `tests/skills/test_issue_protocol.py` and `CHANGELOG.md`; run `make sync-dev` after editing; never stage anything under `.claude/` (except `.claude/settings.json`) or `.dev/issues/`.
- No row of the chain table may contain both `--depth quick` and `--fix`.
- Leave the `Bug, medium` and `Bug, complex` rows, the feature rows and the stage chains unchanged.
- Leave `tests/skills/test_issue_worker_agents.py:464` alone unless it fails: it holds a parser-probe string, not a pin on the row.

## Phase 1: Chain rows and their copy

## Task 1: Unify the simple-bug row and its note in chains.md, with a test

Edit `src/superclaude/skills/sc-issue-protocol/refs/chains.md`. Replace the `Bug, simple` row (line 14) with the row `| Bug, simple | `/model claude-gw-tier2` | 1. `/sc:troubleshoot "<symptom>" --fix --context <S> --scope <scope>` (plan route: after the report it offers to build the `/sc:workflow` package; the user accepts, and it then prints the `/sc:implement` command)<br>2. `/sc:implement <plan path printed by step 1>` |` (plain backticks), which is the `Bug, medium` row of line 15 with the `/model claude-gw-tier2` tier line kept. Replace the note on line 21 with: `- `--depth quick` with `--fix` is a STOP in `/sc:troubleshoot`, so no bug row combines them: the simple bug row runs at the default depth with `--fix`, like the medium row, and plans through `/sc:workflow` before `/sc:implement` (the same route as the Commands line of the two bug templates).` Add one test to `tests/skills/test_issue_protocol.py` directly after `test_feature_simple_row_plans_directly_from_the_summary` (line 1002), using the existing `chain_rows` helper on the text of `chains.md`: each of the rows starting `| Bug, simple |`, `| Bug, medium |` and `| Bug, complex |` contains `--fix` and `/sc:implement <plan path printed by step 1>`, and no row of the table contains both `--depth quick` and `--fix`.

Acceptance criteria:
- `src/superclaude/skills/sc-issue-protocol/refs/chains.md` has the new `Bug, simple` row exactly as given, with the tier line `/model claude-gw-tier2`, and the new note in place of the old one; the `Bug, medium` and `Bug, complex` rows are byte for byte unchanged.
- The new test in `tests/skills/test_issue_protocol.py` passes and fails when `--fix` is removed from the simple row or when `--depth quick` is put back into it.
- `test_every_chain_flag_exists_in_its_command`, `test_brainstorm_steps_have_no_handoff_and_use_default_models`, `test_feature_simple_row_plans_directly_from_the_summary` and `tests/skills/test_issue_worker_agents.py` still pass, and `make sync-dev` then `make verify-sync` report in sync.

## Task 2: Update the design-table copy of the chain rows

Depends on: Task 1

Edit `docs/designs/sc-issue-command.md`. Change the `Bug, simple` row (line 245) and the note about `--depth quick` with `--fix` (line 250) to the same new text as Task 1, and add one line directly after the existing "Superseded 2026-11-18" note (line 253): `- Superseded 2026-12-01: the Bug, simple row no longer runs `--depth quick` and hands a `REPORT.md` to `/sc:implement`; it runs `--fix` and hands the plan path, like the medium row (issue 921, review of pull request 1044).` Change nothing else in that file.

Acceptance criteria:
- `docs/designs/sc-issue-command.md` has the new `Bug, simple` row, the new note and the new "Superseded 2026-12-01" line, and `git diff` of that file shows only those three places.
- The `Bug, simple` row of the design table and the `Bug, simple` row of `src/superclaude/skills/sc-issue-protocol/refs/chains.md` read the same after the leading whitespace of the table is ignored.
- The tests under `tests/docs` and `tests/skills/test_issue_protocol.py` still pass.

## Phase 2: Changelog and whole-follow-up check

## Task 3: Extend the follow-up changelog bullet and run the related checks

Depends on: Task 2

In `CHANGELOG.md` under `## [Unreleased]`, in the existing bullet that starts "Follow-up fixes after review of that change" and ends with `Refs #921`, add before `Refs #921` the sentence "The default simple-bug chain row now plans the same way." Change no other line of `CHANGELOG.md`.

Acceptance criteria:
- `CHANGELOG.md` differs from the file at the start of this task in exactly that one bullet, which still ends with `Refs #921` and now holds the new sentence.
- `uv run pytest tests/cli/test_issue_body_templates.py tests/skills/test_issue_protocol.py tests/skills/test_issue_worker_agents.py tests/commands/test_issue_command.py tests/docs -q` passes.
- `make verify-sync` reports in sync and `make lint` reports no errors.
- The tracked files changed by this plan are only `src/superclaude/skills/sc-issue-protocol/refs/chains.md`, `docs/designs/sc-issue-command.md`, `tests/skills/test_issue_protocol.py` and `CHANGELOG.md`.
