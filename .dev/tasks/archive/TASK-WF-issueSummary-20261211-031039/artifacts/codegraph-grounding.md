# Codegraph grounding: TASK-WF-issueSummary-20261211-031039

## Run state

- index_state: stale (token `graph:stale`): `codegraph_status` reported 664 files added since the last index and 212278 unresolved references from an interrupted index run.
- checked_at: 2026-12-11T03:10Z
- worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-1088
- projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-1088
- access: mcp (status tool answered); no lookup tool was used because the index is not fresh.
- Floor in use: Grep, Glob and Read for every lookup below. Shell sources and Markdown are not symbol-indexed in any case.

## Resolved symbols

Read from the files on disk in this checkout (HEAD 8ba750f63; the accuracy check of the issue used origin/integration c7bc579e0, which is not an ancestor of HEAD, so line numbers differ):

- `src/superclaude/skills/sc-closeout-protocol/scripts/settle.sh`: header lines 6-19 (purpose, usage), `cmd_check` lines 129-160 (the `known` regex at 134, the item loop at 136), `cmd_entry` lines 1133-1199 under the comment at 1129-1131, usage string at line 1327, dispatch line 1334. `--issue-open` is parsed only in `cmd_entry` (line 1144). `once`, `need_value`, `parse_pr`, `set_match`, `resolve_repo` are shared helpers still used by the other steps.
- `src/superclaude/skills/sc-closeout-protocol/SKILL.md`: description line 3, item list lines 18-22, files table line 42, wave 2 (c) line 66, wave 3 line 68, error rows 84-89 and 93, will-do line 108.
- `src/superclaude/skills/sc-closeout-protocol/refs/settle.md`: line table row 23, token sets lines 30 and 32, `--issue-open` sentence line 36, entry sentence rows 55-56, `all three` row 61, check sentence line 71, U1 line 113.
- `src/superclaude/skills/sc-closeout-protocol/refs/result.md`: field row 20, check paragraph line 39, `--issue-open` rule line 41, direct-call row line 66, line 68.
- `src/superclaude/skills/sc-closeout-protocol/templates/result.md`: `entry:` block lines 22-25.
- `src/superclaude/skills/sc-closeout-protocol/PROVENANCE.md`: rows at lines 40, 41, 56 and the scope line 84.
- `src/superclaude/commands/closeout.md`: lines 4, 9, 14, 17, 28, 38, 42, 49, 65.
- `tests/skills/test_closeout_protocol.py`: `FAKE_SUPERCLAUDE` 406-417, `GOOD_LINES` 3194, check tests 3201-3256, entry tests 3262-3301, hand-run tests 3490-3544, bad-argument list 3547-3567, secret tests 3570-3581 and 4022-4042, `_settle_why_tokens` 3740, result template test 3919-3945, writes test 4179-4204, not-merged matrix 4547-4711.
- `tests/commands/test_closeout_command.py`: `OPTION_ROWS` line 14, argument-hint test line 59, STOP-rules test lines 74-88, mirror test line 135.
- `docs/designs/sc-closeout.md`: items list lines 37-41, D10 line 66, D17 line 73, usage and options lines 145-168, step lines 180-207, section 5 opening lines 307-309, section 5.3 lines 360-375, sentence rows 407-413, U1 and risk row lines 631-656, rows 681-750.

## Dependents

Found with Grep over the checkout (patterns `entry-key`, `settle.sh entry`, `issue-open`, `report-entry`, `work report entry`):

- Byte copies: every file under `plugins/superclaude/skills/sc-closeout-protocol/` and `plugins/superclaude/commands/closeout.md` is identical to its `src/superclaude/` file today (`diff -rq` printed nothing), as is `plugins/superclaude/skills/sc-recommend/refs/HOW-WE-WORK.md` against `src/superclaude/core/HOW-WE-WORK.md`.
- Callers of the entry step: only the skill text (`SKILL.md` wave 2 (c)) and the tests. `src/superclaude/skills/sc-coordinator-protocol/refs/closeout.md` has no `entry` or `three` word, so the coordinator wiring does not pass `--entry-key`.
- Docs that name the entry step or `--entry-key`: `docs/user-guide/commands.md` (lines 103, 383, 388, 398, 406, 408, 410, 419), `docs/user-guide/orchestrator-mode.md` (lines 15, 84, 92, 98, 100), `src/superclaude/core/HOW-WE-WORK.md` line 297 and its plugin copy, `CHANGELOG.md` line 66 (under `[Unreleased]`), `docs/designs/sc-closeout.md`.
- Not a dependent: `src/superclaude/skills/sc-coordinator-protocol/{SKILL.md,refs/return-contract.md,templates/entry.md}` name `superclaude coordinator report-entry` (the coordinator's own report, a different verb); `src/superclaude/cli/sweep/classify.py` `_entry_keys` is a tab-map helper. Both stay.
- Not present in this checkout (named by the accuracy check on origin/integration): `docs/user-guide/flags.md` entry lines, `docs/architecture/SUPERVISED-ORCHESTRATION-TECHNICAL-REFERENCE.md` line 216, `docs/testing/master-51f0c9a1/sysop/E10-coordinator-worker-contract-closeout.md`. Grep found no entry-step text in the first two here and the third file does not exist here. The plan therefore carries a whole-tree re-check task instead of editing them.
- Tests that read the changed text: `tests/commands/test_closeout_command.py`, `tests/skills/test_closeout_protocol.py`, and for the routing guide `tests/core/test_how_we_work_routing_table.py`, `tests/commands/test_routing_plugin_parity.py` (they parse or compare HOW-WE-WORK; none names `--entry-key`).
- Open issue 1053 (state OPEN, read 2026-12-11) edits `docs/designs/sc-closeout.md` section 5.4, the `--match` paragraph, and the sentence "before any other read or write of the step" in `refs/settle.md` line 36, `SKILL.md`, the `settle.sh` header and the design doc. Its text says: if it is built before 1088, add nothing for the entry step.

## Pre-check

Floor lookups (Grep, Read, `test -e`), no codegraph (index stale):

- Files named by the 16 tasks: 19 of 19 exist (checked with `test -e`).
- Symbols named: `cmd_check`, `cmd_entry`, `cmd_task`, `once`, `need_value`, `parse_pr`, `set_match`, `resolve_repo` found in `settle.sh`; `FAKE_SUPERCLAUDE`, `install_superclaude`, `sc_log`, `GOOD_LINES`, `_settle_why_tokens`, `NOT_MERGED_REFUSAL`, `UNREADABLE_PULL_REQUEST`, `NOT_MERGED_PRECEDENCE`, `OPTION_ROWS` found in the tests.
- Make targets `sync-dev` and `verify-sync` exist in the Makefile.
- Dependents of the touched symbols that no task names: none found. `tests/worktree_cleanup/test_rules.py` has an unrelated `issue-open` case name; `src/superclaude/cli/sweep/classify.py` `_entry_keys` is unrelated.
- Open point for the executor: the accuracy check lists three files that are absent from this checkout (Task 16 re-checks the tree on the real base and logs each decision).
