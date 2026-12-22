---
schema: workflow-plan/1.2
source: ./source.md
strategy: systematic
depth: quick
slug: TASK-WF-issueSummary-20261222-052628
version: "1"
priority: Medium
created_date: "2026-12-22"
---

# Request the issue-watch trigger label by default in /sc:issue --create

Source: ./source.md
Goal: Creating a feature or bug issue with `/sc:issue --create`, without `--prepare`, requests the existing `issue-watch:trigger` label next to the mode label; a missing label is reported and never created; assignment, Status, Pipeline and approval stay behind explicit `--prepare`, and the instruction tests fail before the change and pass after it.

## Constraints

- Edit only these files: `src/superclaude/skills/sc-issue-protocol/refs/create.md`, `src/superclaude/skills/sc-issue-protocol/refs/labels.md`, `src/superclaude/skills/sc-issue-protocol/refs/prepare.md`, `src/superclaude/skills/sc-issue-protocol/SKILL.md`, `src/superclaude/commands/issue.md`, `tests/skills/test_issue_protocol.py` and `tests/commands/test_issue_command.py`. The source's 150-line diff budget is an estimate; if the change needs clearly more, stop and report instead of widening scope.
- The trigger label name is the fixed built-in `issue-watch:trigger` (the value of `BUILTIN_TRIGGER_LABEL` in `src/superclaude/skills/sc-issue-protocol/scripts/issue_prepare.py`). shortcut: a repository whose watcher config names another trigger label is not covered; upgrade when such a repository files issues through `--create`.
- Do not edit `src/superclaude/skills/sc-issue-protocol/scripts/issue_prepare.py` or anything under `src/superclaude/cli/issue_watch/`; the watcher's eligibility rules (assignment, human approval, eligible Status, nonempty Pipeline for Ready and Implement) stay unchanged. Do not call `issue_prepare.py` by default to obtain the label, because it also assigns the issue.
- Do not add a `gh label create` line anywhere: the skill never creates a label, and an existing test pins the one-time creation lines to `bug` and `enhancement`.
- Edit only under `src/` and `tests/`; the `.claude/` copies are regenerated from `src/` by the repository's sync step and are not edited or staged.
- Known follow-up, not edited here (R1:F3): `docs/user-guide/flags.md` (line 259) and `docs/designs/sc-issue-command.md` (line 228) describe create as applying only the mode label and will be stale; mention both in the pull request description.

## Phase 1: Default creation requests the trigger label

## Task 1: Request the trigger label in the create Wave 5 steps

Covers: REQ-1560001, REQ-1560002, REQ-1560003

Edit `src/superclaude/skills/sc-issue-protocol/refs/create.md`, Wave 5, in three places:

- Step 1 (labels, currently "Labels = the mode label only"): rewrite it so the wanted labels are the mode label (`enhancement` for feature, `bug` for bug) and `issue-watch:trigger`, each intersected with the repo labels in `scout.md`. The step must say the trigger label is requested whether or not `--prepare` was typed, that it is the watcher's discovery marker only and grants no assignment, Status, Pipeline or approval, and that a missing label is listed in the final output, never created (B7) and never stops the issue from being created. Keep "No label for the area or for the complexity is requested."
- Step 3 (`gh issue create`): pass the mode label and the trigger label as two separate `--label "<name>"` arguments, each only when step 1 kept that label.
- Step 6b (prepare): add one sentence saying that with `--prepare` the trigger label is normally already on the issue, so the helper reports it as already present, and that only `--prepare` assigns the issue or sets Status or Pipeline.

Acceptance criteria:
- `refs/create.md` step 1 names `enhancement`, `bug` and `issue-watch:trigger`, contains the exact words "whether or not `--prepare` was typed" and "grants no assignment, Status, Pipeline or approval", and still says a missing label is "never created".
- `refs/create.md` step 3 shows two `--label` arguments, one per wanted label, and still carries `--type "<name>"` handling unchanged.
- The `not applied: label missing in repo` prefix is still present in `refs/create.md` (the existing test `test_create_md_uses_the_output_line_prefixes_and_the_type_and_field_reasons` keeps passing).
- Step 6b still says `--prepare` runs only for an existing issue and never for the Duplicate stop or the comment-instead branch.
- Start state: none, launch path unchanged: src/superclaude/skills/sc-issue-protocol/refs/claim.md:11

## Phase 2: Align the surrounding instructions

## Task 2: Describe the default trigger label in labels.md and prepare.md

Depends on: Task 1

Covers: REQ-1560001, REQ-1560002, REQ-1560003

Edit two files:

- `src/superclaude/skills/sc-issue-protocol/refs/labels.md`: in the opening paragraph, stop calling the trigger label part of what `--prepare` sets; say create requests it by default as the watcher's discovery marker (not a classification) and that only the Status and the Pipeline remain `--prepare` setup. Add a `## Trigger label` section after `## Mode label` stating that every created feature or bug issue requests `issue-watch:trigger`, with or without `--prepare`, that a repository without it gets `not applied: label missing in repo: issue-watch:trigger` and the issue is still created, and that the label is created by the watcher's repository setup, never by this skill. In `## At run time` step 1, make the wanted labels the mode label and the trigger label, each passed as its own `--label` and each listed as `not applied` when the repo lacks it. Do not add a `gh label create` line, and leave the `not applied: label missing in repo: <name>` line under `## Output lines` exactly as written.
- `src/superclaude/skills/sc-issue-protocol/refs/prepare.md`: in `## When it runs`, add one bullet saying that for create the trigger label is already requested by default at Wave 5 step 1, so the helper's label write is a no-op (`already:`) when the label is on the issue and a first application when it is not, and that the default path never runs the helper's assignee, Status or Pipeline writes. Leave `## Never` and `## Repeat and partial failure` unchanged.

Acceptance criteria:
- `refs/labels.md` contains a `## Trigger label` heading, the string `issue-watch:trigger` in that section and in `## At run time` step 1, and the exact words "with or without `--prepare`".
- `gh label create` appears in `refs/labels.md` only for `bug` and `enhancement` (the existing test `test_labels_md_has_no_area_or_complexity_label_and_creates_only_the_mode_labels` keeps passing), and the line `not applied: label missing in repo: <name>` is unchanged (`test_labels_md_carries_the_three_output_lines_exactly` keeps passing).
- `refs/prepare.md` has the new `## When it runs` bullet, and its `## Never` paragraph still lists writing the `Approved` field, recording a grant row or any approval, and moving a Status that is neither empty nor Backlog.
- Explicit `--prepare` behavior is unchanged: the helper call, its output lines and its return-contract values in `refs/prepare.md` are untouched.

## Task 3: Align SKILL.md and the command file with the new default

Depends on: Task 1

Covers: REQ-1560001, REQ-1560002, REQ-1560003

Edit two files:

- `src/superclaude/skills/sc-issue-protocol/SKILL.md`: in the `--create` bullet of the intro, add that the watcher's `issue-watch:trigger` label is requested by default and that assignment, Status, Pipeline and approval need `--prepare` (keep "no self-assignment except with `--prepare` (B6)"); in Create mode step 6 (Wave 5, post) replace "apply only the mode label, and only when it exists in `<R>`" with applying the mode label and `issue-watch:trigger`, each only when it exists in `<R>`; in the return contract paragraph change "`labels_applied` and `labels_missing` cover the mode label only" to say they cover the mode label and, in create mode, the trigger label; in the Error handling table change the row "The mode label is missing in the repo" to cover the mode label or the trigger label with the same `not applied: label missing in repo: <name>` output; add one bullet under `## Will` for the default trigger label request. Keep every `--prepare` line, including the `## Will` and `## Will Not` lines about `--prepare`, unchanged.
- `src/superclaude/commands/issue.md`: add the trigger label to the `--create` bullet (the line that ends "and a mode label" in the intro) and rewrite the `**Will:**` line "On create: set the issue type and the Complexity field, apply only the mode label that already exists in the repo" so it applies the mode label and the `issue-watch:trigger` label, each only when it already exists in the repo. In the `--prepare` row of the Options table add that create already requests the trigger label by default. Do not change the `**Will:**` line that starts "With `--prepare`: assign the issue, apply the watcher's trigger label" or any `**Will Not:**` line. Leave the front-matter `description` unchanged.

Acceptance criteria:
- `SKILL.md` contains the exact words "`labels_applied` and `labels_missing` cover the mode label and, in create mode, the trigger label" and no longer contains "apply only the mode label".
- `SKILL.md` still contains "no self-assignment except with `--prepare` (B6)", and its `## Will Not` bullet "With `--prepare`: write the `Approved` field, record a grant row or any approval" is unchanged.
- `commands/issue.md` names `issue-watch:trigger` in the intro `--create` bullet and in the create `**Will:**` line, no longer contains "apply only the mode label", and `test_prepare_boundaries_keep_every_old_will_not_line` keeps passing.
- Callers of the command text keep working: `test_prepare_examples_outputs_and_default_level_are_documented` and the `--prepare` row checks in `tests/commands/test_issue_command.py` keep passing with the Options table row edited.
- Start state: none, launch path unchanged: src/superclaude/commands/issue.md:16

## Phase 3: Regression checks

## Task 4: Add default-label regression tests that fail before the change

Depends on: Task 1, Task 2, Task 3

Covers: REQ-1560001, REQ-1560002, REQ-1560003, REQ-1560004

Add tests next to the existing label tests, reading the files with the helpers each test module already uses (`_text` and the `REFS`, `SKILL` constants):

- In `tests/skills/test_issue_protocol.py`, after `test_labels_md_has_no_area_or_complexity_label_and_creates_only_the_mode_labels`, add tests that read `refs/create.md` step 1 and step 3 and check that: both modes' labels and `issue-watch:trigger` are requested without `--prepare`; step 3 passes two `--label` arguments; a missing label is listed as `not applied: label missing in repo` and never created, without stopping the issue; step 1 says the label "grants no assignment, Status, Pipeline or approval"; `refs/labels.md` has the `## Trigger label` section and no extra `gh label create`; `refs/prepare.md` still holds the `--prepare` boundaries (assignee, Status, Pipeline, `Approved` never written); and `SKILL.md` return contract covers the trigger label.
- In `tests/commands/test_issue_command.py`, next to `test_prepare_boundaries_keep_every_old_will_not_line`, add one test that the `--create` bullet and the create `**Will:**` line name `issue-watch:trigger`, while the `--prepare` Will line and every `**Will Not:**` phrase are still present.

Acceptance criteria:
- `uv run pytest tests/skills/test_issue_protocol.py -v` passes with the new tests, and each new test fails when its target text is reverted (check by exporting the whole `origin/integration` tree into a temporary directory (for example with `git archive`), copying the two edited test files over it, running the new tests there; keep in the plan package's `artifacts/` only the pass and fail summary lines of that run).
- `uv run pytest tests/commands/test_issue_command.py -v` passes, including the new command-file test.
- `uv run pytest` and the repository's lint and sync checks named in `CLAUDE.md` (`make lint`, `make sync-dev`, `make verify-sync`) pass or are shown to fail identically on a clean copy of `origin/integration`.
- The diff touches only the seven files listed under Constraints.
