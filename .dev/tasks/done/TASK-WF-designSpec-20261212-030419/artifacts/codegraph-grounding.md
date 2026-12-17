# Codegraph grounding (workflow run TASK-WF-designSpec-20261212-022207)

## Run state

- index_state: fresh (MCP `codegraph_status`: 5296 files, changes since index 0 added, 0 modified, 0 removed)
- checked_at: 2026-12-12T02:22:07Z
- worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-1078
- projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-1078
- access: mcp
- tokens: graph:empty for every markdown target (markdown is not indexed; Glob, Grep and Read were the floor for the contract, the two skill references, the routing guide and the architecture reference)
- no `pgrep -f 'codegraph\.js (init|index)'` line at the check

## Resolved symbols

Resolved with `codegraph_node {file, symbolsOnly:true}` on `tests/skills/test_confirmation_channels.py` (30 symbols, no other indexed file depends on it):

- constants: `CHANNELS` (:22), `SCOPE` (:33), `RELAY_QUOTES` (:37), `NO_RELAY_GATE` (:38), `NEVER_COUNTS` (:39), `TIMING` (:50), `RULING_REGEX` (:54), `RELAY` (:56), `NEGATORS` (:57), `CLAUSE_C_DEFINITION` (:60)
- helpers: `_never_counts_line` (:65), `missing_from_contract` (:73), `_contract` (:91), `_ruling_paragraph` (:196)
- tests: `test_contract_defines_the_three_channels_the_nothing_else_list_and_the_timing` (:95), `test_contract_names_the_owner_rule_and_the_recording_rule` (:99), `test_the_checker_fails_when_a_required_piece_is_removed` (:158), `test_the_ruling_paragraph_keeps_the_three_channels_and_the_commit_boundary` (:206), `test_no_rule_text_lets_a_coordinator_relay_count` (:240), `test_ledger_ruling_regex_matches_the_chat_and_the_dashboard_example` (:251)

Targets that exist (all read live; the plugin mirrors of `ledger.md`, `qa.md` and `HOW-WE-WORK.md` are `cmp`-identical to their sources before any edit): `src/superclaude/core/WORKER-CONTRACT.md`, `src/superclaude/core/HOW-WE-WORK.md`, `src/superclaude/skills/sc-implement-protocol/refs/ledger.md`, `src/superclaude/skills/sc-implement-protocol/refs/qa.md`, `plugins/superclaude/skills/sc-implement-protocol/refs/ledger.md`, `plugins/superclaude/skills/sc-implement-protocol/refs/qa.md`, `plugins/superclaude/skills/sc-recommend/refs/HOW-WE-WORK.md`, `docs/architecture/SUPERVISED-ORCHESTRATION-TECHNICAL-REFERENCE.md`, `tests/skills/test_confirmation_channels.py`, `tests/skills/test_worker_contract.py`.

## Dependents

Found with Grep (word-boundary and literal patterns), then Read; codegraph has no edges for markdown, so none of these is a graph row.

- `WORKER-CONTRACT.md` is read by `tests/skills/test_confirmation_channels.py` (`_CONTRACT`) and by `tests/skills/test_worker_contract.py` (freeze strings pinned at :549 to :552, kept by the freeze edits); the architecture reference cites its lines (nothing after line 330 is cited outside `.dev/`, so the freeze edits shift no citation, and WC-3 gets no new line).
- `refs/ledger.md` and `refs/qa.md` are read by `tests/skills/test_confirmation_channels.py`, `tests/skills/test_implement_severity_static.py` (55 references), `tests/skills/test_implement_commit_rules.py` and `tests/skills/test_implement_saved_prompt_rule.py`; their plugin copies are compared in `test_confirmation_channels.py` (qa Ruling paragraph only today).
- `HOW-WE-WORK.md` is read by `tests/core/test_how_we_work_routing_table.py`, `tests/commands/test_routing_plugin_parity.py`, `tests/cli/test_how_we_work_install.py` and `tests/skills/test_sc_recommend_routing_contract.py`; its plugin copy must stay byte-equal.

## Pre-check

Run after the Wave 3 gate (standard depth, full gate passed: no numbered or checkbox line, `REQ-1078001` only on five `Covers:` lines, four phases, seven tasks, `Depends on` names only lower tasks, no absolute path, no `.dev/tasks/to-do/` prefix) and before the reflect call. Read-only; the plan was not edited.

- Files named by tasks: all ten exist at the paths the tasks name (sizes read with `ls -l`); the three plugin copies equal their sources today.
- Symbols named by Task 7: `CHANNELS`, `CLAUSE_C_DEFINITION`, `missing_from_contract`, `RULING_REGEX`, `_contract`, `_ruling_paragraph` and the three named tests resolve in `tests/skills/test_confirmation_channels.py` (codegraph symbol outline, lines in section Resolved symbols).
- Dependents named by tasks: `tests/skills/test_worker_contract.py` (Task 1 and 2), `tests/skills/test_implement_severity_static.py` and `tests/skills/test_implement_commit_rules.py` (Task 3 and 4), `tests/core/test_how_we_work_routing_table.py`, `tests/commands/test_routing_plugin_parity.py`, `tests/cli/test_how_we_work_install.py`, `tests/skills/test_sc_recommend_routing_contract.py` (Task 5). Found with Grep, not with graph rows.
- Dependents no task names: `docs/designs/issue-watcher.md` and `tests/skills/fixtures/stoprule/ctl-r1/` cite WC-3 lines 55 to 67; the plan adds no line in that range, so they stay valid. Other test files from the 41-file Grep (for example `tests/docs/test_onboarding_deck.py`, `tests/skills/test_coordinator_startup_contract.py`) mention the same files by name; whether any pins text in the edited lines is not confirmed here and is covered by running the related tests.
- graph:empty for every markdown lookup (markdown is not indexed).
