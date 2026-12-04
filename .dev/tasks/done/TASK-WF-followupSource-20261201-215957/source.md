# Follow-up to pull request 1032 (issue 921): four review fixes

Pull request 1032 (three issue template tiers) is merged into `integration`. Its second review round found four problems that an independent validator confirmed or partly confirmed against the merged code. This follow-up fixes exactly those. Refs #921. Work from a branch cut from `origin/integration` (already created: `clayphi/issue-921-followup`). Edit only under `src/superclaude/` and `tests/`; then run `make sync-dev`. Never stage anything under `.claude/` or `.dev/issues/`.

## Fix 1: define "area" in `src/superclaude/core/ISSUE-TIERS.md`

The Breadth row (line 12) says "areas of the repository" and never says what an area is, so two readers can score the same files differently. Add one neutral sentence directly after the anchors line (the line that starts "Size anchors:", about line 19): "An area is the first folder of a path (for example `docs` or `scripts`); where one folder holds separate parts side by side (one folder per skill, module or package), each part is its own area; two files in one area count once." Keep the Breadth row's existing words "for a decision or a question" and "read or compared" (a test pins them). The file must stay repository-neutral: no repository name, no `src/superclaude/`, no `/home/`, no "clickup" (a test forbids them).

## Fix 2: name the repository on every `gh issue` command that issue-template guidance gives

Without `--repo`, `gh` in a fork checkout can pick the parent repository and post to the wrong one. Append ` --repo <owner/repo>` at the end of each of these three commands, keeping the existing text before it unchanged (tests pin the substrings `gh issue comment <number> --body-file <the cards copy>` and `--title "<title>" --body-file <the copy>`):

- `gh issue create --title "<title>" --body-file <the copy>` in `src/superclaude/core/ISSUE-TIERS.md` (line 36);
- `gh issue comment <number> --body-file <the cards copy>` in the same paragraph of `src/superclaude/core/ISSUE-TIERS.md`;
- `gh issue create --title "<title>" --body-file <the copy>` in rule 10 of `src/superclaude/core/CLAUDE.md` (line 43; rule 10 stays one line).

Use the placeholder `<owner/repo>`, never a real repository name.

## Fix 3: make the Full template's gates fit any repository (`src/superclaude/core/ISSUE-FULL.md`)

In the layered definition of done (about lines 229 to 234) and the guardrails paragraph (about line 118), three items name this repository's Makefile targets, which do not exist elsewhere:

- L2 line `- [ ] **L2, sync:** \`make sync-dev\` then \`make verify-sync\` report no drift` becomes `- [ ] **L2, sync:** {{REQUIRED. the command that regenerates and verifies generated or mirrored files, and what a clean result is; or N/A: no generated files}}`.
- L4 line `- [ ] **L4, lint:** \`make lint\`` becomes `- [ ] **L4, lint:** {{REQUIRED. the lint or type-check command; or N/A: none configured}}`.
- In the guardrails paragraph, "plus whatever `make sync-dev` regenerates under ignored paths" becomes "plus {{OPTIONAL. files the repository's sync step regenerates under ignored paths; or N/A: none}}".

Leave the L5 line alone. The fill guide at the top of the file must still keep "Done when" inside the first 20,000 characters and the file must still end with the same markers.

## Fix 4: bug templates plan before they implement

In both `src/superclaude/skills/sc-issue-protocol/templates/issue-bug-complex.md` (line 93) and `issue-bug-simple.md` (line 63), the Commands line is now `Commands, in order: /sc:troubleshoot "<symptom>" --scope <path>, then /sc:implement, then /sc:pr-submit --monitor 3.` Without `--fix`, `/sc:troubleshoot` stops at a report and offers no written plan, so a large bug fix would go straight to `/sc:implement`. Change it, identically in both files (a test requires the two plan blocks to be byte-identical), to: `Commands, in order: /sc:troubleshoot "<symptom>" --scope <path> --fix, then /sc:implement <plan path printed by the planning step>, then /sc:pr-submit --monitor 3.` The line must still start with `/sc:troubleshoot ` and use only flags that exist in `src/superclaude/commands/troubleshoot.md` (`--fix` does). Do not change the feature templates.

## Tests

Update or add tests, in the existing files `tests/cli/test_issue_body_templates.py` and `tests/skills/test_issue_protocol.py`, so each fix is pinned: the "area" sentence is in ISSUE-TIERS.md; every `gh issue create` and `gh issue comment` command in ISSUE-TIERS.md and in rule 10 ends with ` --repo <owner/repo>` (and the file still names no real repository); ISSUE-FULL.md no longer contains `make sync-dev`, `make verify-sync` or `make lint`, and its L2 and L4 lines are `{{REQUIRED...` placeholders with an N/A option; both bug templates carry the new Commands line including `--fix`. If an existing test pins the old text, change that test to the new text.

## Docs

Add one line under `[Unreleased]` in `CHANGELOG.md` describing the follow-up (the four fixes, Refs #921). No other doc changes.

## Done when

- `uv run pytest tests/cli/test_issue_body_templates.py tests/skills/test_issue_protocol.py tests/commands/test_issue_command.py tests/docs -q` passes.
- `make sync-dev` then `make verify-sync` report in sync, and `make lint` has no errors.
- `git diff origin/integration --stat` lists only files named above (plus the task package under `.dev/tasks/`).
