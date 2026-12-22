# Codegraph grounding: TASK-WF-issueSummary-20261222-051733

## Run state

- index_state: fresh (status answer: 0 added, 0 modified, 0 removed)
- checked_at: 2026-12-22T05:17:00Z
- worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-1560
- projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-1560
- access: mcp
- note: the status answer also reports 200316 unresolved references from an interrupted index run, so caller and impact rows may be incomplete; no empty answer is read as "no callers"
- tokens: none

## Resolved symbols

Every file this plan changes is Markdown instruction text or a pytest module, so the work was resolved with Glob, Grep and Read (the floor), not with symbol lookups:

- src/superclaude/skills/sc-issue-protocol/refs/create.md: Wave 5 steps 1, 3 and 6b, and the line before Wave 0 that bounds self-assignment
- src/superclaude/skills/sc-issue-protocol/refs/labels.md: header paragraph, `## Mode label`, `## At run time` step 1, `## Output lines`
- src/superclaude/skills/sc-issue-protocol/refs/prepare.md: `## When it runs`, `## Repeat and partial failure`, `## Never`
- src/superclaude/skills/sc-issue-protocol/SKILL.md: create-mode bullet in the intro, Create mode step 6, the return contract paragraph naming `labels_applied` and `labels_missing`, the error table row for a missing mode label, `## Will`
- src/superclaude/commands/issue.md: the `--create` bullet, the `--prepare` options row, `**Will:**`
- tests/skills/test_issue_protocol.py: label and output-line tests near `test_labels_md_has_no_area_or_complexity_label_and_creates_only_the_mode_labels`
- tests/commands/test_issue_command.py: `test_prepare_boundaries_keep_every_old_will_not_line`

## Dependents

- `test_labels_md_has_no_area_or_complexity_label_and_creates_only_the_mode_labels` pins `gh label create` lines to exactly `bug` and `enhancement`: labels.md must gain no `gh label create` line.
- `test_labels_md_carries_the_three_output_lines_exactly` pins the line `not applied: label missing in repo: <name>`: it must stay as written, because `<name>` already covers the trigger label.
- `test_create_md_uses_the_output_line_prefixes_and_the_type_and_field_reasons` pins the `not applied: label missing in repo` prefix in create.md.
- `test_prepare_boundaries_keep_every_old_will_not_line` pins the `**Will:**` line "- With `--prepare`: assign the issue, apply the watcher's trigger label" and every `**Will Not:**` phrase of `--prepare`: those lines stay unchanged.
- The helper src/superclaude/skills/sc-issue-protocol/scripts/issue_prepare.py (`BUILTIN_TRIGGER_LABEL`) and src/superclaude/cli/issue_watch/ (`DEFAULT_TRIGGER_LABEL`, predicates, cycle, launch) are read-only references; no task edits them.
- No plugin mirror of the issue skill exists under plugins/superclaude/skills.

## Pre-check

Checked with Grep and Read (the floor): all 7 edit-target files exist; `BUILTIN_TRIGGER_LABEL`, `test_labels_md_has_no_area_or_complexity_label_and_creates_only_the_mode_labels` and `test_prepare_boundaries_keep_every_old_will_not_line` resolve; claim.md line 11 and issue.md line 16 exist for the two `Start state: none` bullets. Dependents of the touched text are the pinned tests listed above; none is unnamed in a task. 4 tasks checked, 0 findings.
