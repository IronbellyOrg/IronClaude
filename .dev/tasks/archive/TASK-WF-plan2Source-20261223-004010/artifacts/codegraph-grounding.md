# Codegraph grounding: TASK-WF-plan2Source-20261223-004010

## Run state

- index_state: fresh (MCP `codegraph_status`: 0 added, 0 modified, 0 removed; 5946 files)
- checked_at: 2026-12-23T00:41:00Z
- worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-917
- projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-917
- access: mcp (seven tools listed)
- degraded tokens: none. The CLI pin check (`codegraph --version`) was not needed: MCP access is not affected by it.

## Resolved symbols

Rows are leads; every line cited by the plan was read in the file first.

- `src/superclaude/cli/asks/decision_decide.py`: `BUILD_REFUSALS` (line 20), `ROUTE_TOKENS` (44), `build_refusal` (148), `build_request` (202), `is_repeat` (277), `_rule` (353; the `unknown_config` check is at line 382), `route` (401), `reply_text` (455).
- `src/superclaude/cli/asks/decide_commands.py`: `build_command` (242), `route_command` (339; pipeline and config of the `decided` line at 363 to 369), `reply_text_command` (476), `delivered_command` (580), `sent_command` (732).
- `src/superclaude/cli/review/decide/commands.py`: `_forward_guarded` (96; the command decorator at line 99), `decide_group` (24); `intake` and `finalize` forward to `contract.py`.
- `src/superclaude/cli/sweep/asks.py`: `MACHINE_PREFIXES` (39, with `[coordinator` at 46), `_INJECTED_PREFIXES` (51), `_file_asks` (479), `_file_blocks` (447).
- `src/superclaude/cli/asks/store.py`: `observe` (reopen branch at 241 to 249, `re_relay`).
- `src/superclaude/cli/asks/relay.py`: `format_body` (424; `Asked again` line at 454).
- `src/superclaude/cli/sweep/ask_format.py`: `CATEGORIES` (31).
- Absent (expected, built by this plan): `src/superclaude/cli/review/decide/pipeline/`, `invoke/`, `eval/decide_arm.py`, `eval/canary.py`, `src/superclaude/skills/sc-decide-protocol/panels/`, `templates/`.

## Dependents

- `build_request`: `decide_commands.py:252` (the `run` of `build_command`); tests `tests/asks/test_decision_decide_build.py`, `tests/asks/test_decision_decide_route.py`, `tests/asks/test_decision_decide_commands.py`.
- `build_refusal`: `decide_commands.py:252`; tests `tests/asks/test_decision_decide_build.py`.
- `route` (the pure rule): `decide_commands.py:349`; tests `tests/asks/test_decision_decide_route.py`.
- `is_repeat`: `decide_commands.py:349`; tests `tests/asks/test_decision_decide_route.py`.
- `decide_commands.py` is used by `src/superclaude/cli/asks/commands.py` and `tests/asks/test_decision_decide_commands.py`.
- `docs/reference/decision-ledger.md` is kept equal to `ROUTE_TOKENS`, `BUILD_REFUSALS` and `RESERVED_WORDS` by `tests/asks/test_decision_decide_docs.py`, and its examples are parsed by `tests/asks/test_spec_examples.py`.
- `MACHINE_PREFIXES`: `tests/sweep/test_coordinator_prefix.py`, `tests/asks/test_decision_matching.py`, `tests/asks/test_decision_authority.py`.
- `WORKER-CONTRACT.md` paragraph "Decide on a relayed Dispatch question": `tests/skills/test_worker_contract_decide.py`.

## Pre-check

Pre-check (2026-12-23, read-only): every repo path a task edits as an existing file exists; every `file:line` cited in a `Start state:` bullet was read and holds what the bullet claims (`decide_commands.py:242` and `:339`, `commands.py:99`, `decide.md:19`, `closeout.md:9`, `watch.md:12`, `WORKER-CONTRACT.md:199`, `CLAUDE.md:37`). The 37 paths that do not exist yet are files the plan creates (the `pipeline/`, `invoke/` and `eval/` modules, the panels, role refs, new tests and `decision_shadow.py`). Symbols named by Tasks 22 and 25 (`build_refusal`, `build_request`, `route`, `is_repeat`, `_rule8` of `scripts/worktree_cleanup.py`) resolve. Dependents of `build_request`, `build_refusal`, `route` and `is_repeat` are the two `run` closures of `decide_commands.py` and the `tests/asks/test_decision_decide_*.py` files, all named in Task 22. No dependent that no task names was found.
