# Codegraph grounding: TASK-WF-designSpec-20261204-172756

## Run state

- index_state: fresh (MCP `codegraph_status`: 0 added, 0 modified, 0 removed)
- access: mcp (lookup tools listed)
- checked_at: 2026-12-04T17:28:03Z (status call at the start of Wave 1)
- worktree_root / projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-1183
- tokens: none for the status; `graph:unresolved` for the `_headline` call in `.dev/estimation/tools/launch_before_after.py:132` (loaded by path, no graph edge; found by the design's Grep)

## Resolved symbols

Read or outlined on 2026-12-04; graph rows were leads, lines were confirmed by Grep or Read.

| Symbol | Place |
|---|---|
| `_COMPLEXITY_LINE`, `_TYPE_LINE` | `src/superclaude/skills/sc-issue-protocol/scripts/estimate_lookup.py:706`, `:707` |
| `_show` | same file `:765` |
| `definitions_hash` (standalone twin), `load_constants`, `check_table` | same file `:804`, `:820`, `:960` |
| `_class_basis`, `_set_line` | same file `:1264`, `:1315` |
| `_headline`, `_apply`, `_finish`, `_headline_lines` | same file `:1470`, `:1510`, `:1568`, `:1586`; the call to `_headline` is at `:1552` |
| `definitions_hash`, `build`, `run`, `EstimateTableError`, `CONSTANTS_KEY`, `FENCE` | `src/superclaude/cli/estimate/estimate_table.py:50`, `:78`, `:132`, `:46`, `:36`, `:37`; the `policies` dict is at `:119-125` |
| text anchors | `src/superclaude/skills/sc-issue-protocol/refs/estimate.md:33`, `:40`, `:63`; `.../refs/claim.md:68` (Step 4b, `claim.md:N+4` against the design); `.../SKILL.md:107`; `docs/designs/issue-watcher-status-pipelines.md:77`; `.dev/estimation/evidence/estimator-status.md:7` |

## Dependents

| Symbol | Dependents (graph rows, def-line level) |
|---|---|
| `_headline` (lookup script) | `_apply` (`estimate_lookup.py:1510`); outside caller `.dev/estimation/tools/launch_before_after.py:132` (Grep); `apply_estimate` reaches it through `_apply` |
| `definitions_hash` (table builder) | `build` (`estimate_table.py:78`); tests `tests/estimate/test_estimate_table.py:182`, `:189`, `:196`, `:210`, `:225`; `tests/skills/test_issue_estimate_apply.py:190` (`_write_env`), `:577` |
| `build` (table builder) | `run` (`estimate_table.py:132`); `tests/estimate/test_estimate_table.py:130` |
| `estimate_table.py` as a file | `src/superclaude/cli/estimate/cli.py`, `tests/estimate/test_estimate_table.py`, `tests/skills/test_issue_estimate_apply.py` |

Caller rows give definition lines, not call sites; no task below cites a call site that was not read in the design (`LK:1552`).

## Pre-check

Run 2026-12-04 before the reflect call, read-only (Grep, Read and one batched file-exists check; no new readiness check).

- Files named by tasks: all 23 exist (lookup script, table builder, rebuild module, its CLI, `brief.py`, the three ref and skill texts, the shipped table, the design doc, the five test files, the four evidence files, the before-and-after tool, the snapshot `table.json`).
- Symbols: `_COMPLEXITY_LINE` (706), `_TYPE_LINE` (707), `_show` (765), `format_decimal` (317), `_dec` (754), `_set_line` (1315), `_refusal` (1347), `_look_up` (1388), `_headline` (1470), `_apply` (1510), `_finish` (1568), `apply_estimate` (1668), `class_figures` (1087), `RECORD_RESULT_KEYS` (720), `definitions_hash` (LK 804, ET 50), `load_constants` (820), `build` (ET 78), `run` (ET 132) resolve. The class p50 statement `hours, source = format_decimal(_dec(evaluated["active"]["p50"])), "class_p50"` is at LK 1484. `RESULT_KEYS` is defined in `tests/skills/test_issue_estimate_apply.py`, not in the lookup script; tasks only say it must not change.
- Test names and helpers cited exist: `test_phase_2_sets_the_total_and_a_complex_word` (1226), `test_phase_3_with_a_non_integer_p50_prints_a_plain_decimal` (1342), `test_every_class_of_the_shipped_table_gets_the_phase_3_headline_under_the_shipped_constants` (739), `_summary_with_type` (286), `_edit_table` (280), `test_header_has_exactly_the_listed_fields` (112), `test_shipped_table_matches_the_registry_and_the_definitions` (225), the record CLI test (486), the end-to-end claim test (452), the brief spec-judgment test (103).
- Text anchors confirmed: `refs/estimate.md` lines 33, 40, 63; `refs/claim.md` line 68; `SKILL.md` line 107; `estimator-status.md` line 7; the stale `to-do` path at `dataset-rebuild-20261203.md:47` and `launch-before-after.md:154`; the band sentence at `band-simple-medium.md:24`.
- Dependents no task names directly: `tests/skills/test_issue_estimate_apply.py:190` (`_write_env`) calls the table builder's `definitions_hash` (covered by the full apply-test runs of Tasks 5 and 13); `tests/skills/test_issue_estimate_apply.py:577` (twin hash cross-check, named in Task 5). Nothing else found that depends on the hours string format besides the tool named in Tasks 1 and 3.
- Result: 0 missing files, 0 unresolved symbols. Plan is not edited by this step.
