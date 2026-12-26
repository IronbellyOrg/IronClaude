# Codegraph grounding

## Run state

- index_state: stale
- checked_at: 2026-12-26T11:30Z
- worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-1665
- projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-1665
- access: none (floor: Grep, Glob, Read)
- tokens: graph:stale (status reported "Changes since index: unknown" and pending references from an interrupted index run)

## Resolved symbols

- `src/superclaude/skills/sc-workflow-protocol/refs/remediation.md` line 69: the paragraph that starts `**Open owner decision (issue 1454, rule 3).**` (Read). The plugin copy `plugins/superclaude/skills/sc-workflow-protocol/refs/remediation.md` is byte-identical today (`cmp`).
- `tests/skills/test_workflow_remediation.py`: `test_remediation_ref_records_rule_3_as_an_open_owner_decision` (line 4070), `test_route_r0_and_mark_fail_unchanged_after_issue_1454` (4079), `test_repeat_handoff_preconditions_hold` (4114), strict expected-failure `test_repeat_handoff_option_is_recorded_not_built` (4121-4128) (Read).
- `tests/skills/test_turn_end_marker.py` lines 57-60: the `EXEMPT` entry keyed on the full line-69 paragraph; pause pattern `until the (user|owner|person) (approves|confirms|answers)` at line 33 (Read).
- `src/superclaude/cli/asks/decision_commands.py`: `MAX_RELAY_REGION_BYTES` (line 80), `_relay_lines` (535-599), the count at line 591 (Read).
- `tests/asks/test_decision_matching.py`: `test_a_question_region_is_cut_at_its_byte_cap_and_a_cut_refuses_the_window` (2036-2073) (Read).
- `tests/cli/eval/test_claude_process_adapter.py`: module description lines 9-13; the standard-input probe test at 440-463 (Read).

## Dependents

- `_relay_lines`: one production call site, `src/superclaude/cli/asks/decision_commands.py` line 699 (Grep over `src/`); tests call it directly in `tests/asks/test_decision_matching.py`.
- `remediation.md` wording pins: `tests/skills/test_workflow_remediation.py` (4070-4076), `tests/skills/test_turn_end_marker.py` (EXEMPT, 57-60), `tests/skills/test_issue_worker_agents.py` (line digests at 899-900 and 907-908, of the lines "5. **Place the new package.**" and "1. **Read the ids.**", not of line 69), and the mirror test `tests/commands/test_workflow_command.py::test_plugin_mirror_matches_src` (named by the source; not re-read).
- "throwaway probe": only `tests/cli/eval/test_claude_process_adapter.py` line 11 (Grep over src, plugins, tests, docs, scripts).

## Pre-check

- Tasks checked: 4. Every file a task names exists (Read or Grep in this run); every named symbol resolves at the cited lines.
- Dependents of touched symbols that no task names: 0. `tests/commands/test_workflow_command.py::test_plugin_mirror_matches_src` is named in Task 1's test command; its line numbers were not re-read (graph:stale, floor used).
- Simple plan: no (`remediate.py complexity` printed `{"simple": false}`).
