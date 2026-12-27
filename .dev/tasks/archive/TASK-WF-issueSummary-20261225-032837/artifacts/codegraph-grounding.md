# Codegraph grounding

## Run state

- index_state: fresh (MCP status at this run: "Changes since index: 0 added, 0 modified, 0 removed", 6338 files)
- checked_at: 2026-12-25T03:27:00Z
- worktree_root: the checkout this package lives in (branch `ironbelly/issue-716`)
- projectPath: the same worktree root
- access: mcp
- tokens: none recorded. The files this plan changes are Markdown skill, command, rule and guide files plus static test modules. Codegraph does not index Markdown, and the test modules were read directly, so every lookup below used Read and Grep (the permanent floor).

## Resolved symbols

| Named by the source | Resolved to | How |
|---|---|---|
| the coordinator skill | `src/superclaude/skills/sc-coordinator-protocol/SKILL.md` (118 lines; Wave 0 exit 0 bullet at line 48, pinned sentence at line 51, file table lines 21 to 36, wave table lines 57 to 68, allowed commands table lines 76 to 80), `refs/` (10 files), `templates/` (3 files), `scripts/load-guide.sh` | Read (whole file) |
| the second "go to Wave 1" sentence | `src/superclaude/skills/sc-coordinator-protocol/refs/orca-guide.md` line 13 | Read (whole file) |
| the seven placeholder files | `refs/wake.md`, `start-worker.md`, `plan-approval.md`, `chain.md`, `pull-request.md`, `merge-gate.md`, `closeout.md`: line 3 of each reads "Scaffolding: this file is a placeholder. The wave body is owned by a later child of issue 716." | Grep |
| the `/sc:coordinator` command | `src/superclaude/commands/coordinator.md` (75 lines; line 4 description, line 16 what is built, line 32 outputs) | Read (whole file) |
| the worker rules file | `src/superclaude/core/WORKER-CONTRACT.md`: `### Run rule` at line 100, lookup bullets at lines 105 and 106, A1b at line 198, A3 at line 200, `Input veto` at line 202, the relayed-Ruling bullet at line 203, "A duplicate ack" at line 204, the skill file deletion rule at line 446 | Read of each range |
| skill layout test | `tests/skills/test_coordinator_protocol.py` (806 lines): `WRITING_WAVES` (line 20), `BUILT_WAVES` (line 28), `check_refs` (line 158; `Scaffolding` at 168, the three-digit issue pattern at 169), `check_orca_commands`, `_deny_reason`, `check_text_rules` (the word "interrupt" only under Will Not Do), the count 14 at line 369, `entry.md` at line 465 | Read (whole file) |
| startup-order test | `tests/skills/test_coordinator_startup_contract.py` (277 lines): `check_ordering`, `DISPATCH_VERBS` (includes `run-create`), `LATER_WAVE_RULE` (line 29), `test_real_skill_passes_every_check` | Read (whole file) |
| result block test | `tests/skills/test_coordinator_return_contract.py::test_the_block_has_no_round_and_no_run_id` (line 89) reads the keys of the block, not the "Not in the block yet" prose | Grep, Read of the range |
| command file test | `tests/commands/test_coordinator_command.py` (171 lines): `check_boundaries`, `test_the_command_takes_no_flags`; no test pins line 16 or line 32 | Read (whole file) |
| worker rules test | `tests/skills/test_worker_contract.py`: `RULE_PHRASES` (line 25), `liveness-acks` (line 565), `_check_rule` (line 1436), `_patched_copy` (line 1845), `test_api_error_check_fails_when_individual_clause_removed` (lines 1865 to 1894), `test_rule_check_fails_when_rule_removed` (lines 1914 to 1921) | Grep, Read of the ranges |
| the port source | `src/superclaude/skills/ccsession-tag/ccsession` lines 1393 to 1395 export `ANTHROPIC_BASE_URL="http://127.0.0.1:$CC_SHIM_PORT"` | Read of the range |
| the sync commands | `Makefile`: `sync-dev` at line 125 (copy only), `verify-sync` at line 191 (`diff -rq` at line 203) | Grep |
| the user guide | `docs/user-guide/commands.md` lines 48, 555 and 559 | Grep, Read of line 559 |
| issues 1158, 1159, 786, 1152 | all OPEN on 2026-12-25 (`gh issue view <n> --repo IronbellyOrg/IronClaude`) | Bash |

## Dependents

| Changed text | Dependents that must keep working or be updated |
|---|---|
| `SKILL.md` new Run rule step, Wave 0 exit 0 bullet, three new allowed rows | `check_ordering` (one `## Wave N` heading only; `LATER_WAVE_RULE` stays in the Wave 0 section; no dispatch verb or `run-create` before the Wave 0 heading), `check_orca_commands` and `check_orca_deny` (every command is a table row; at most 12 rows), `check_skill_md` (fewer than 200 lines), `check_text_rules`, `tests/skills/test_coordinator_guide_load.py`, `tests/skills/test_primitive_dual_surface_lookup.py` |
| `refs/orca-guide.md` line 13 | `check_refusal` and `check_precedence` (needles elsewhere in the file), `check_refs` (60-line cap for a built ref); no test pins "go to Wave 1" (Grep over `tests/`) |
| `SKILL.md` Will Do and Will Not Do bullets (not changed) | `tests/commands/test_coordinator_command.py::check_boundaries` |
| `templates/entry.md` removed, wave 9 row and file table changed | `WRITING_WAVES`, the count 14, `test_a_template_that_is_not_stub_first_fails`, `check_refs` (the ref's `Template:` line equals the wave table cell), `check_wave_table` (commands cell at least 4 characters), and the generated copy under `.claude/` that `make verify-sync` compares |
| `refs/return-contract.md` | `tests/skills/test_coordinator_return_contract.py` (five keys, no round, no Run id), `check_refs` |
| line 3 of the seven placeholder files | `check_refs` (`Scaffolding`, an issue number of exactly three digits: "issue 1158" alone does not match), 25-line cap |
| `refs/merge-gate.md` line 6 and wave 7 row | `check_refs_agree_with_orders` (`standing order O5`, `typed go`) |
| `WORKER-CONTRACT.md` new bullet after line 203 | `tests/skills/test_worker_contract.py` (pinned phrases; the `terminal send` checks at lines 2348, 5402, 6113 and 6711 are scoped to other sections), `tests/skills/test_coordinator_startup_contract.py::check_precedence` |
| `src/superclaude/commands/coordinator.md` lines 4, 16 and 32 | `tests/commands/test_coordinator_command.py` (100-line cap, glossary, boundaries); `docs/user-guide/commands.md` line 555 quotes line 16 |
| `docs/user-guide/commands.md` lines 48, 555, 559 | links to the section anchor at lines 48, 571 and 618 of the same file; no test pins the text (Grep over `tests/`) |

No copy of the coordinator skill or of the worker rules file exists under `plugins/` (Grep). The gitignored `.claude/` copies are refreshed by `make sync-dev`.

## Pre-check

- Tasks checked: 6 of 6.
- Files named by the tasks: all exist on disk (Glob and Read), except the two files the plan creates (the status record of Task 1) and none other.
- Symbols named by the tasks: all found (Grep and Read of the test files and the skill text).
- Dependents no task names: none that pin the changed text. Two documentation files mention the coordinator skill folder without stating what is built; line 3 of `refs/watch.md` stays as it is.
- Not checked: the three decide and shadow test files were searched for the pinned words only and not read in full; no test was run in this step.
