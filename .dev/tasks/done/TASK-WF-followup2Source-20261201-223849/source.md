# Follow-up 2 to pull request 1032 (issue 921): one route for the simple bug

Pull request 1044 (follow-up to 1032, issue 921, Refs #921) is open on the branch `clayphi/issue-921-followup`. Its one open review comment (Augment, on `src/superclaude/skills/sc-issue-protocol/templates/issue-bug-simple.md:63`) says the simple-bug template now plans through `/sc:troubleshoot ... --fix` and `/sc:implement <plan path>`, while the default `Bug, simple` row of `src/superclaude/skills/sc-issue-protocol/refs/chains.md` still runs `/sc:troubleshoot ... --depth quick` without `--fix` and hands a `REPORT.md` to `/sc:implement`. The owner has directed that the simple-bug route be unified on the plan route, so the two agree. Edit only under `src/superclaude/`, `docs/designs/` and `tests/`; then run `make sync-dev`. Never stage anything under `.claude/` or `.dev/issues/`.

## Fix 1: the `Bug, simple` row of `chains.md`

In `src/superclaude/skills/sc-issue-protocol/refs/chains.md` (line 14) replace the row so it has the same route as the `Bug, medium` row (line 15) and keeps its own model tier line `/model claude-gw-tier2`:

`| Bug, simple | \`/model claude-gw-tier2\` | 1. \`/sc:troubleshoot "<symptom>" --fix --context <S> --scope <scope>\` (plan route: after the report it offers to build the \`/sc:workflow\` package; the user accepts, and it then prints the \`/sc:implement\` command)<br>2. \`/sc:implement <plan path printed by step 1>\` |`

(the backslash marks only keep the backticks visible here; the row in the file has plain backticks and no backslashes). No row may contain both `--depth quick` and `--fix`.

## Fix 2: the note about `--depth quick` in `chains.md`

In the same file replace the note on line 21 (it says the simple bug row has no `--fix` and hands the report to `/sc:implement`) with: `- \`--depth quick\` with \`--fix\` is a STOP in \`/sc:troubleshoot\`, so no bug row combines them: the simple bug row runs at the default depth with \`--fix\`, like the medium row, and plans through \`/sc:workflow\` before \`/sc:implement\` (the same route as the Commands line of the two bug templates).` (again with plain backticks in the file).

## Fix 3: the design table that copies those rows

`docs/designs/sc-issue-command.md` holds a copy of the chain rows: the `Bug, simple` row at line 245 and the note at line 250 say the same as the old chains.md text. Change that row and that note to the same new text as Fix 1 and Fix 2, and add one line directly after the existing "Superseded 2026-11-18" note (line 253) reading: `- Superseded 2026-12-01: the Bug, simple row no longer runs \`--depth quick\` and hands a \`REPORT.md\` to \`/sc:implement\`; it runs \`--fix\` and hands the plan path, like the medium row (issue 921, review of pull request 1044).` Change nothing else in that file.

## Test

Add one test to `tests/skills/test_issue_protocol.py`, next to the other chains tests, asserting on the real text of `chains.md`: each of the three bug rows (`| Bug, simple |`, `| Bug, medium |`, `| Bug, complex |`) contains `--fix` and `/sc:implement <plan path printed by step 1>`, and no row of the table contains both `--depth quick` and `--fix`. If an existing test pins the old simple row, change it to the new text. `tests/skills/test_issue_worker_agents.py:464` holds the string `/sc:implement <REPORT.md path printed by step 1>` as a parser probe, not as a pin on the row: leave it alone unless it fails.

## Docs

Add one sentence to the existing follow-up bullet of `CHANGELOG.md` under `[Unreleased]` (the bullet that ends with `Refs #921`): before `Refs #921`, add "the default simple-bug chain row now plans the same way". No other doc changes.

## Done when

- `uv run pytest tests/cli/test_issue_body_templates.py tests/skills/test_issue_protocol.py tests/skills/test_issue_worker_agents.py tests/commands/test_issue_command.py tests/docs -q` passes.
- `make sync-dev` then `make verify-sync` report in sync, and `make lint` has no errors.
- The only tracked files changed are `src/superclaude/skills/sc-issue-protocol/refs/chains.md`, `docs/designs/sc-issue-command.md`, `tests/skills/test_issue_protocol.py` and `CHANGELOG.md`, plus the task package under `.dev/tasks/`.
