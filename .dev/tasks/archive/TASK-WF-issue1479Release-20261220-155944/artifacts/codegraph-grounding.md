# Codegraph grounding: TASK-WF-issue1479Release-20261220-155944

## Run state

- index_state: fresh (codegraph_status: 0 added, 0 modified, 0 removed)
- checked_at: 2026-12-20T15:59:59Z
- worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-1479
- projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-1479
- access: mcp
- tokens: graph:empty for every shell symbol (the index holds Python, YAML, JS, TS; no bash), so every shell symbol below was resolved with Grep and Read

## Resolved symbols

| Symbol | Where | How |
|---|---|---|
| `expand_rows` | `src/superclaude/skills/sc-release-testing-protocol/scripts/common.sh:407` (GnnC branch 435-442) | Grep, Read |
| `human_rows` | `common.sh:258` (unchanged) | Grep, Read |
| `step_entries` | `common.sh:341` (reused: modes `ab` and `c`) | Grep, Read |
| `append_row` | `common.sh:389` (reused) | Grep, Read |
| `cmd_rows` | `scripts/file-tests.sh:471` (calls `expand_rows` at 500; header 63-67, 87) | Grep, Read |
| `build_rows` | `scripts/record.sh:656` (calls `expand_rows` at 657; not edited) | Grep, Read |
| `prepare` refusal | `scripts/run-test.sh:101` (`R1 | A5 | G[0-9][0-9]C`) and header line 9 | Grep, Read |
| `tier_c_group_rows` | `tests/skills/test_release_testing_step_files.py:941` | codegraph_search |
| `test_the_catalogue_rows_are_the_ones_the_seed_paragraph_accounts_for` | `tests/skills/test_release_testing_step_files.py:1008` (only caller of `tier_c_group_rows`) | codegraph_callers |
| `row_counts`, `test_the_catalogue_expands_to_the_expected_row_count` | `tests/skills/test_release_testing_coverage.py:329`, `:438` | Grep, Read |
| `a5_problems` and its tests | `tests/skills/test_release_testing_step_files.py:43-128, 184, 243, 248` | Grep, Read |
| `test_no_text_file_holds_a_gh_workflow_run_or_a_coder_update_span` | `tests/skills/test_release_testing_protocol.py:995` | Grep, Read |
| `test_helpers_md_names_template_equals_only_with_a_template_build_full_form` | `tests/skills/test_release_testing_protocol.py:1104` | Grep, Read |
| reactions-row test with "makes it the active version" | `tests/skills/test_release_testing_protocol.py:1320-1333` | Grep, Read |
| `test_helpers_names_a5_as_needing_an_interactive_session_and_missing_without_one` | `tests/skills/test_release_testing_protocol.py:1503` | Grep, Read |
| file-tests expansion fixtures and tests | `tests/skills/test_release_testing_file_tests.py:860-887, 1104-1260, 1304, 1456-1510, 1542-1589, 1760, 1917` | Grep, Read |
| record fixture `ROW_NUMS` and the G01C tests | `tests/skills/test_release_testing_record.py:1012-1038, 1291-1306, 1457-1463, 1610-1616, 1833-1836, 1896-1910, 3125-3175` | Grep, Read |

## Dependents

- `expand_rows` is called by `file-tests.sh cmd_rows` (line 500) and `record.sh build_rows` (line 657). `build_rows` reads `id`, `safety`, `paths` and derives the group with `capture("^(?<g>G[0-9][0-9])C?$")` (record.sh:672): one row per group keeps that working without an edit; the record tests' fixture row `G01C` must move to a row the new expansion files.
- `run-test.sh` refusal case: `tests/skills/test_release_testing_run_test.py:205` tests the `A5` refusal only (stays).
- `rehearsal.md` line 79 names the GnnC rows; `RUNBOOK_ADDITIONS` (`test_release_testing_step_files.py:622`) pins it.

## Pre-check

- 24 named files exist (Grep/test -f); 33 named test functions each resolve to exactly one `def` under `tests/skills` (Grep; Python, so codegraph would also find them).
- One line reference corrected before reflect: the person-step asserts of the reactions-row test are at `tests/skills/test_release_testing_protocol.py:1320-1321` (the plan had 1332-1333).
- Dependents of `expand_rows` not edited by a task: `record.sh build_rows` (line 657), named in Task 1's acceptance criteria as a caller that must keep working.
- Result: 0 missing files, 0 unresolved symbols, 0 unnamed dependents.
