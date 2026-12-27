# Codegraph grounding

## Run state

- index_state: fresh (MCP status: "Changes since index: 0 added, 0 modified, 0 removed"; it also reports 46747 pending references from an interrupted index run, so caller and impact edges may be incomplete)
- checked_at: 2026-12-25T02:25:38Z
- worktree_root: the checkout this package lives in (branch `ironbelly/issue-716`)
- projectPath: the same worktree root
- access: mcp
- tokens: none recorded. The files this plan changes are Markdown skill, command and rule files plus two static test modules. Codegraph does not index Markdown, and the two test modules were read whole, so every lookup below used Read and Grep (the permanent floor).

## Resolved symbols

| Named by the source | Resolved to | How |
|---|---|---|
| the coordinator skill | `src/superclaude/skills/sc-coordinator-protocol/SKILL.md` (118 lines), `refs/` (10 files), `templates/` (3 files), `scripts/load-guide.sh` | Read, file listing |
| the `/sc:coordinator` command | `src/superclaude/commands/coordinator.md` (75 lines) | Read |
| the worker rules file | `src/superclaude/core/WORKER-CONTRACT.md`: `### Run rule` at line 100, its lookup bullets at lines 105 and 106, the typed-copy bullets A1b at line 198 and A3 at line 200, `Input veto` at line 202 | Grep, Read |
| skill layout test | `tests/skills/test_coordinator_protocol.py`: `WRITING_WAVES` (line 20), `check_file_table`, `check_templates_named`, `check_refs`, `check_orca_commands`, `_deny_reason`, `MAX_ALLOWED_ROWS = 12` | Read (whole file) |
| startup-order test | `tests/skills/test_coordinator_startup_contract.py`: `check_ordering`, `DISPATCH_VERBS`, `WAVE_HEADING`, `LATER_WAVE_RULE` | Read (whole file) |
| result block test | `tests/skills/test_coordinator_return_contract.py`: `KEYS`, `test_the_block_has_no_round_and_no_run_id` | Read (whole file) |
| command file test | `tests/commands/test_coordinator_command.py`: `check_boundaries` compares the command's Will and Will Not bullets with the skill's | Read (whole file) |
| worker rules test | `tests/skills/test_worker_contract.py`: the `liveness-acks` phrase list (line 568 on), `test_issue_pipeline_duties_allow_no_typing_into_a_worker_prompt` (line 5396) | Grep, Read of the two ranges |
| issue 786 (item C5, shrunk on 2026-12-03) | read with `gh issue view 786`; state OPEN | Bash |
| the owner's addition to item C12 | comment of 2026-12-03 on issue 716, saved in `.dev/issues/716/issue.json` | Bash |

## Dependents

| Changed text | Dependents that must keep working or be updated |
|---|---|
| `SKILL.md` new Run rule step and three new rows of the allowed Orca commands table | `check_ordering` (only one `## Wave N` heading may exist, Wave 0), `check_orca_commands` and `check_orca_deny` (every command in the folder is a table row; at most 12 rows; a `run-create` command needs the owner's line), `check_skill_md` (fewer than 200 lines), `check_no_vendored_guide` (no file over 200 lines), `tests/skills/test_coordinator_guide_load.py`, `tests/skills/test_primitive_dual_surface_lookup.py` |
| `SKILL.md` Will Do and Will Not Do bullets | `tests/commands/test_coordinator_command.py::check_boundaries` (the command file's bullets must stay equal) |
| `templates/entry.md` removed, wave 9 row and file table changed | `WRITING_WAVES`, `test_every_listed_file_exists_and_every_file_is_listed` (count 14), `test_a_template_that_is_not_stub_first_fails` (uses `entry.md`), `check_refs` (the ref's `Template:` line must equal the wave table cell), `check_wave_table` (commands cell at least 4 characters) |
| `refs/return-contract.md` | `tests/skills/test_coordinator_return_contract.py` (five keys, no round, no Run id) |
| `refs/merge-gate.md` and wave 7 row | `check_refs_agree_with_orders` (needs `standing order O5` and `typed go`), `check_refs` (25-line cap, `Scaffolding`, an owning issue number) |
| `WORKER-CONTRACT.md` new line near line 202 | `tests/skills/test_worker_contract.py` (pinned phrases; `terminal send` is only allowed in named bullets of the Issue pipeline duties section, which this change does not touch), `tests/skills/test_coordinator_startup_contract.py::check_precedence` (rule labels) |
| `src/superclaude/commands/coordinator.md` lines 16 and 32 | `tests/commands/test_coordinator_command.py` |
| `docs/user-guide/commands.md` line 559 | none found by Grep |

No copy of the coordinator skill or of the worker rules file exists under `plugins/` (checked with `ls` and Grep). The gitignored `.claude/` copies are refreshed by `make sync-dev`.

## Pre-check

Done with Read and Grep (Markdown is not indexed), no new readiness check.

- Tasks checked: 5. Files named by tasks that exist: all (the coordinator `SKILL.md`, `refs/return-contract.md`, `refs/merge-gate.md`, `templates/entry.md`, `commands/coordinator.md`, `core/WORKER-CONTRACT.md`, the four test modules and `docs/user-guide/commands.md`).
- Symbols named by tasks that resolve: `check_ordering`, `check_text_rules`, `check_refs`, `check_refs_agree_with_orders`, `_deny_reason`, `WRITING_WAVES`, `test_twelve_allowed_rows_pass_and_a_thirteenth_fails`, `test_the_block_has_no_round_and_no_run_id`, `test_the_command_takes_no_flags`, `test_boundaries_match_the_skill_will_do_and_will_not_do`, `test_issue_pipeline_duties_allow_no_typing_into_a_worker_prompt`, `test_a_template_that_is_not_stub_first_fails`, `test_every_listed_file_exists_and_every_file_is_listed`: all found.
- Dependents no task names: `docs/developer-guide/SuperClaude-Developer-Guide-Commands-Skills-Agents.md` line 918 points readers at `SKILL.md` for what is built and needs no change; `docs/testing/` and `docs/designs/` files mention the dropped commands as history and Task 5 says they stay.
- Not checked: the other tests in `tests/skills/test_worker_contract.py` that count `terminal send` (lines 2348, 6113, 6711) were not read in full; Task 3 runs the whole file.
