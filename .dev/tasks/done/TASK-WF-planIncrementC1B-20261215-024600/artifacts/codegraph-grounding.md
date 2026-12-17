# Codegraph grounding

## Run state

- index_state: fresh
- checked_at: 2026-12-15T02:46:00Z
- worktree_root: /home/coder/workspaces/worktrees/IronClaude/iteration-clickup-build-c1
- projectPath: /home/coder/workspaces/worktrees/IronClaude/iteration-clickup-build-c1
- access mode: codegraph MCP tools (`codegraph_status`: 0 added, 0 modified, 0 removed since index)
- graph tokens: none

## Resolved symbols

- `tests/skills/test_iteration_clickup_protocol.py`: `MAX_SKILL_LINES` :44, `MAX_REF_LINES` :45, `MAX_SCAFFOLD_REF_LINES` :46, `SCAFFOLD_REFS` :47, `CODE_COUNT` :50, `TEMPLATES` :71, `check_sizes` :158, `check_file_table` :179, `check_template_rows` :192, `check_error_codes` :211, `check_class_a` :266, `check_class_p` :290, `_lines` :575, `copy` fixture :557, `_edit` :565, `_append` :571; size tests :474, :582, :588, :598.
- `tests/commands/test_iteration_clickup_command.py`: `SECTIONS` :21, `MAX_LINES` :78, `check_section_order` :141, `check_usage` :161, `check_text_rules` :223, `test_size_dashes_worker_rule_and_no_literal` :282, long-file case test :505.
- `src/superclaude/skills/sc-iteration-clickup-protocol/SKILL.md` (98 lines), `refs/errors.md` (38), `refs/files.md` (50), `refs/rollover.md`, `data/error-codes.json` (32 codes), `src/superclaude/commands/iteration-clickup.md` (87).
- Design text with the cap: `.dev/brainstorms/20261210-iteration-clickup-skill/design-spec.md` lines 67, 126 (DV-R8, DV-R9 goes after it), 132, 191, 193, 194, 216, 227, 244, 245, 792, 1248, 1249, 1306, 1308, 1311, 1319, 1325, 1337 (C-1 row, section 18), 1414. The published page `docs/designs/sc-iteration-clickup.md` holds the same text two lines earlier (65, 124, 130, 189, 191, 192, 214, 225, 242, 243, 790, 1246, 1247, 1304, 1306, 1309, 1317, 1323, 1335, 1412); read on 2026-12-15, the 2-line offset comes from the grounding line and blank line the page leaves out.
- Developer guide entry: `docs/developer-guide/SuperClaude-Developer-Guide-Commands-Skills-Agents.md:712`.

## Dependents

- `check_sizes`: its only callers are the four size tests of the protocol test (:474, :582, :588, :598); `codegraph_callers` over the revised design found no other caller.
- `check_error_codes` also exists in `tests/skills/iteration_clickup/test_data_files.py:123` and `tests/skills/test_iteration_plan_protocol.py:254`; C-1b changes only the one in the protocol test.
- The ClickUp protocol test imports seven names from `tests/skills/test_iteration_plan_protocol.py` (`DENY_BRANCHES`, `DENY_NAMES`, `_files`, `_frontmatter`, `_rel`, `_section`, `_table_rows`) and the command test imports two (`DENY_BRANCHES`, `DENY_NAMES`); that module is another branch's concern and is not edited.
- `tests/skills/iteration_clickup/test_data_files.py:58, 61-69, 161` reads `data/error-codes.json` (existence of each `told`, per-kind counts); the reworded sentences must keep every `told` non-empty.
- `tests/skills/test_turn_end_marker.py:30-41` scans skill text for turn-end marker phrases (for example "approve the plan"); the new `SKILL.md` text and the reworded sentences must not match without a `DECISION NEEDED:` line near.
- `tests/skills/test_worker_contract.py` scans skill text for the words `gh api` and `gh pr`; the new text must not hold them.
- `make verify-sync` compares `src/superclaude/` with `.claude/`; `make sync-dev` copies after the edits.

## Pre-check

Checked 2026-12-15 (Grep, Glob, Read; no second readiness check): every file the ten tasks name exists (SKILL.md, refs, data file, command, both test files, the planning test module and the return-contract, data-file, frontmatter, turn-end-marker and worker-contract tests, the design copy, the design page, the developer guide). Anchors read: SKILL.md has `## Error codes` (line 62), not yet `## Error handling` or `## Files of this skill`; the command has no `## Examples`; the cap constants exist only in the two test files (`MAX_LINES` at command test lines 78 and 224); `refs/files.md` is read by the protocol test at lines 180, 193, 637, 646 and 656 only. Dependents of `check_sizes`: its four size tests only. No dependent of the touched symbols is left unnamed by a task, except `tests/skills/iteration_clickup/test_data_files.py` `KIND_COUNTS` (per-kind counts), which the revised design lists but the brief's item 5 ("the two static tests") leaves out: not in any task, to be named as a deviation in the result file.
