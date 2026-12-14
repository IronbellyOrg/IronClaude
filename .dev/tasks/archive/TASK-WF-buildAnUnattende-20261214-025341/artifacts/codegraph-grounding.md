# Codegraph grounding

## Run state

- index_state: fresh
- access: mcp
- checked_at: 2026-12-14T02:53:56Z
- worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-734
- projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-734
- codegraph version: 1.6.2 (matches the pin)
- tokens: none for the Python symbols; the command, skill and contract files are Markdown and are not indexed, so they were read with Read and Grep (floor, normal evidence)

## Resolved symbols

- tests/skills/test_worker_contract.py: P1_COMMANDS (line 997), P2_COMMANDS (line 1015), UNATTENDED_EXPECT (line 1032), UNATTENDED_COMMANDS (line 1254), _check_no_unattended_sections (line 1343), _unattended_section (line 1365), _check_unattended_section (line 1381), _check_p1_set (line 2302), _check_p2_set (line 2500), P2_NEW_BRIEF_ROWS (line 1463), WRITE_VERB_CLASSIFICATION audit (test_every_write_verb_hit_is_classified, line 4329)
- tests/skills/test_spec_panel_stoprule.py: expected_lines (line 89), drift (line 160), INSERTED_AFTER_TITLE (line 44), USAGE_AFTER and SECOND_USAGE (lines 65 and 78), test_variant_has_no_unattended_mode (line 248)
- src/superclaude/skills/sc-spec-panel-stoprule-protocol/scripts/stoprule.py: cmd_begin (line 401, exit 4 at a prior review 3), compute_verdict (line 1162, reasons confirmed, unresolved-prior, incomplete, none), render_reviser_brief (line 1358), render_escalation (line 1407), cmd_finalize (line 1547, the sentinel line carries review=N/3 spec=<12> confirmed=<n> reason=<r>), cmd_check_disposition (line 1823), exit constants (line 23: 0, 3, 4, 5, 6)

## Dependents

- _check_p2_set: test_p2_command_set_is_complete, test_p2_set_check_fails_when_a_command_file_is_missing, test_p2_set_check_fails_on_a_missing_extra_or_repeated_command (tests/skills/test_worker_contract.py:2513, 2545, 2540)
- _check_p1_set: test_p1_command_set_is_complete, test_p1_set_check_fails_on_a_missing_extra_or_repeated_command (2404, 2410); its upper bound is P1 plus P2, so a new name outside both fails it
- _check_no_unattended_sections: test_unattended_sections_match_the_listed_commands (1580), test_unattended_section_check_fails_on_unlisted_command (2084); it globs every command file, so the stoprule command must be in UNATTENDED_EXPECT the moment its section exists
- expected_lines: drift; drift: test_variant_equals_the_base_outside_the_replaced_blocks, test_drift_check_catches_a_changed_inherited_line, test_drift_check_catches_a_lost_final_newline (tests/skills/test_spec_panel_stoprule.py:255, 295, 313)
- Other readers of the stoprule files (no edit planned): tests/skills/test_stoprule_script.py, tests/review/test_review_stoprule_roundtrip.py (loads stoprule.py by path and builds reports from tests/skills/fixtures/stoprule/ctl-r1), tests/recommend/test_routing_refresh.py (lists spec-panel-stoprule among post-refresh additions)
- Mirrors that are byte copies today: plugins/superclaude/commands/spec-panel-stoprule.md and plugins/superclaude/skills/sc-spec-panel-stoprule-protocol (all files); plugins/superclaude/skills/sc-recommend/refs/HOW-WE-WORK.md is a byte copy of the core routing guide. WORKER-CONTRACT.md has no plugin copy.

## Pre-check

- Date: 2026-12-14, advisory, read-only (Read, Grep, test -e; the codegraph lookups above were done once at Wave 1 and 2).
- Files named by the tasks: 24 of 24 existing files were found; the one new file (tests/skills/test_spec_panel_stoprule_unattended.py) is absent, as planned.
- Symbols named by the tasks: _check_p1_set, _check_p2_set, P2_COMMANDS, _ORCA_NAME_RE, _P2_SET_DEFECTS, _check_no_unattended_sections (tests/skills/test_worker_contract.py) and INSERTED_AFTER_TITLE, SECOND_USAGE, expected_lines, drift, test_variant_has_no_unattended_mode (tests/skills/test_spec_panel_stoprule.py) all resolve. The base fixture has `## Boundaries` at line 449.
- Contract text: exactly one line starts "- From P2 " and exactly one line holds "so it has 13 rows"; no test pins the "13 rows" sentence (the only test reader of the touched person-mode and P2 wording is tests/skills/test_worker_contract.py).
- Make targets named: lint-architecture, sync-dev, verify-sync, lint all exist.
- Dependents of the touched symbols that no task names: none found. tests/recommend/test_routing_refresh.py and tests/skills/test_review_severity_rule.py read the stoprule files but only for names and cap text, which the plan leaves unchanged.
- Counts: 8 tasks, 4 phases, 8 of 8 tasks with acceptance criteria.
