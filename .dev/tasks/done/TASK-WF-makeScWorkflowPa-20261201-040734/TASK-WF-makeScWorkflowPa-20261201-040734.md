---
schema: workflow-plan/1.2
source: ./source.md
strategy: systematic
depth: quick
slug: TASK-WF-makeScWorkflowPa-20261201-040734
version: "1"
priority: Medium
created_date: "2026-12-01"
---

# Pass the workflow depth to the Wave 4 reflect call when it is quick

Source: ./source.md
Goal: A `/sc:workflow --depth quick` run gives its Wave 4 `/sc:reflect --mode pre` call `--depth quick`, so the review stays in Tier 1; standard and deep runs and the unattended call behave as before.

## Constraints

- Edit only the workflow protocol and its tracked plugin mirror; do not touch the issue claim summary, reflect's input or the shared complexity system (issues 899 and 923).
- Standard and deep runs must still pass no `--depth` flag to reflect: passing `deep` would force Tier 2 and passing `standard` is a no-op, so only quick is forwarded.

## Phase 1: Forward quick to reflect

## Task 1: Add the quick-depth clause to the Wave 4 reflect call in the workflow protocol

In `src/superclaude/skills/sc-workflow-protocol/SKILL.md`, section `## Wave 4 — Reflect` (the paragraph that begins "Final step of plan generation" and the `--unattended` paragraph after it), add the rule: when the workflow run's depth is `quick`, the reflect call also passes `--depth quick`, in the interactive call and in the `--unattended` call; for `standard` and `deep` the call is unchanged and passes no `--depth`. Give the reason in one line (reflect's Step 1B.2b: an explicit `--depth quick` overrides the `parsed-sparse` Tier 2 rule). Keep the existing call text `/sc:reflect --mode pre --spec <pkg>/source.md --tasklist <pkg>/<id>.md` and the sentence "no `--remediate`" as they are. Update `plugins/superclaude/skills/sc-workflow-protocol/SKILL.md` to the identical text.

Acceptance criteria:
- The Wave 4 section of `src/superclaude/skills/sc-workflow-protocol/SKILL.md` states that a quick run passes `--depth quick` and that standard and deep pass no `--depth`.
- The Wave 4 section still contains `/sc:reflect --mode pre --spec <pkg>/source.md --tasklist <pkg>/<id>.md`, `--unattended --output <report-dir>/nested/reflect-<n>/` and "no `--remediate`".
- `plugins/superclaude/skills/sc-workflow-protocol/SKILL.md` is byte-identical to the src file, so `test_plugin_mirror_matches_src` in `tests/commands/test_workflow_command.py` still passes.

## Task 2: Add regression tests for the quick, standard, deep and unattended reflect calls

Depends on: Task 1

In `tests/commands/test_workflow_command.py`, add tests that read the Wave 4 section of `src/superclaude/skills/sc-workflow-protocol/SKILL.md` and assert: the quick rule names `--depth quick` for the reflect call; the standard and deep depths are stated to pass no `--depth`; the unattended call text still holds `--unattended --output <report-dir>/nested/reflect-` and no `--remediate`; and the base call text is unchanged.

Acceptance criteria:
- `uv run pytest tests/commands/test_workflow_command.py -v` passes with the new tests.
- With Task 1's edit temporarily reverted in the working tree (`git checkout HEAD -- src/superclaude/skills/sc-workflow-protocol/SKILL.md`, then re-applied), the quick-path test fails; that failing run is saved under `./artifacts/`.
