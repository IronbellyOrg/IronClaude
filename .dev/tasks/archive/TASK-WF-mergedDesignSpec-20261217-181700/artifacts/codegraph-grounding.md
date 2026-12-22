# Codegraph grounding: TASK-WF-mergedDesignSpec-20261217-181700

## Run state

- index_state: fresh
- checked_at: 2026-12-17T18:17:30Z (codegraph_status: 6001 files, 83577 nodes, 257534 edges, latest file indexed 2026-12-17T18:10:08Z, 0 added, 0 modified, 0 removed)
- worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-917
- projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-917
- access mode: MCP tools (`codegraph_status`, `codegraph_search`, `codegraph_node` with `symbolsOnly: true`, `codegraph_callers`)
- graph tokens: none (all lookups answered; `resolve_panel` is not a symbol of the package, answered by Grep and Read)

## Resolved symbols

| Name | Where | How resolved |
|---|---|---|
| `detect_asks` | `src/superclaude/cli/sweep/asks.py:338` | codegraph search, then Read of lines 281 to 291 and the definition |
| `store.observe` | `src/superclaude/cli/asks/store.py:104` | codegraph node outline of store.py |
| `needs_relay`, `payload_hash`, `_excluded`, `begin_relay`, `finish_relay`, `pending_relays` | `src/superclaude/cli/asks/store.py:78, 63, 88, 209, 231, 196` | codegraph node outline |
| `relay._scan` | `src/superclaude/cli/asks/relay.py:379` | codegraph callers of `observe` |
| `gateway_alias` | `src/superclaude/skills/ccsession-tag/models.py:336` | codegraph search |
| panel validator (one `fixed` slot, 1 to 8 reviewers) and fixed slot takes the first candidate | `src/superclaude/cli/review/panel.py:245-248`, `:556-557` | Read |
| review group module list (`panel_cmd` ... `fixcheck_cmd`) | `src/superclaude/cli/review/__init__.py:19-31` | Read; `decide_cmd` is not in it yet (plan 1 adds it) |

Files named by the plan that do not exist yet: everything under `src/superclaude/cli/review/decide/`, `src/superclaude/commands/decide.md`, `src/superclaude/skills/sc-decide-protocol/`, `tests/review/decide/` (all created by plan 1, which is not implemented); all `decide-*` agent files; `src/superclaude/cli/review/decide/pipeline/`, `.../invoke/`, `.../eval/decide_arm.py` (created by this plan).

## Dependents

| Changed symbol or file | Dependents found | Where |
|---|---|---|
| `store.observe`, `store.py` | `relay._scan` (src/superclaude/cli/asks/relay.py:379); store.py is imported by 19 files, among them `src/superclaude/cli/asks/commands.py`, `src/superclaude/cli/asks/module.py`, `src/superclaude/cli/asks/relay.py`, `tests/asks/test_asks.py`, `tests/asks/test_failclosed_sentinels.py`, `tests/asks/test_module_check.py`, `tests/asks/test_module_relay.py`, `tests/lifecycle/conftest.py` | codegraph callers (12 of 27 shown, all but `_scan` are tests in `tests/asks/test_asks.py`) |
| `asks.detect_asks`, `asks.py` | `_tail_from_bytes` (src/superclaude/cli/sweep/probes.py:923); `tests/paid/test_harness.py:2416`; sweep tests `tests/sweep/test_asks.py`, `tests/sweep/test_terminal_ask.py`, `tests/sweep/test_relay_contract.py`, `tests/sweep/test_report.py` | codegraph callers; `ls tests/sweep` |
| any new file in `src/superclaude/agents/` | `tests/agents/test_agent_frontmatter_policy.py` (`test_every_agent_file_has_a_body_pin_and_every_pin_a_file`: every agent file needs an entry in the `_BODY_SHA256` pin table; the file's docstring and `_OWNER_YES` say a change to the pinned rules needs the issue 769 owner's yes before the table is edited); `tests/skills/test_model_alias_policy.py` (picker ids only under `src/superclaude/agents/`, the review data folder and the eval slots folder); `tests/unit/test_cli_install.py` (`_PACKAGE_RESOURCES` is a presence check of the 4.3.5 baseline, extra agent files do not fail it) | Read and Grep of the three test files |
| `WORKER-CONTRACT.md` | `tests/skills/test_worker_contract.py`, `tests/skills/test_coordinator_protocol.py` | file names from Grep for `reflect-reviewer` and `ls tests/skills`; contents not read |
| `sc-coordinator-protocol/SKILL.md` and its `refs/` (`chain.md`, `closeout.md`, `merge-gate.md`) | `tests/skills/test_coordinator_protocol.py`, `tests/skills/test_coordinator_guide_load.py`, `tests/skills/test_coordinator_return_contract.py`, `tests/skills/test_coordinator_startup_contract.py` | `ls tests/skills` |

Repo fact found while grounding and not in the source: adding the eleven seat files and the constant agent files makes `test_every_agent_file_has_a_body_pin_and_every_pin_a_file` fail until pins are added, and the test file says that edit needs the issue 769 owner's yes. The plan carries this as an owner gate (G-769).

## Pre-check

Run after the gate passed (Grep, Glob and Read; no second readiness check):

- Files the tasks edit that exist today: `src/superclaude/cli/sweep/asks.py` (`_INJECTED_PREFIXES` at lines 35 to 42, `detect_asks` at 338), `src/superclaude/cli/asks/store.py` (`observe` at 104; row field `delivery` with value `open` at line 153), `src/superclaude/cli/asks/relay.py` (`_scan` at 379), `src/superclaude/cli/sweep/report.py`, `src/superclaude/cli/sweep/probes.py`, `src/superclaude/core/WORKER-CONTRACT.md`, `src/superclaude/skills/sc-coordinator-protocol/SKILL.md` and its `refs/` folder, `tests/agents/test_agent_frontmatter_policy.py`: all found.
- Files the tasks only read that exist today: `src/superclaude/cli/review/panel.py` (lines 245 to 248, 556 to 557), `src/superclaude/cli/review/telemetry.py` (lines 122 to 132: `_EVIDENCE_KEYS`, `EVIDENCE_PROOFS`, `EVIDENCE_STATUSES`), `src/superclaude/cli/pipeline/process.py` (lines 178 and 182: the environment is copied and only updated), `src/superclaude/cli/review/data/review-tiers.default.json`, `docs/reference/model-aliases.md`.
- Test dependents found and named in tasks: `tests/asks/test_asks.py`, `tests/asks/test_module_relay.py`, `tests/sweep/test_asks.py`, `tests/sweep/test_relay_contract.py`, `tests/paid/test_harness.py` (the positive control of `detect_asks`), `tests/agents/test_agent_frontmatter_policy.py`, `tests/skills/test_model_alias_policy.py`, `tests/unit/test_cli_install.py`, `tests/review/test_review_cli.py`, `tests/review/test_review_panel.py`, `tests/review/test_review_default_template.py`, `tests/review/test_review_telemetry.py`, `tests/skills/test_coordinator_protocol.py`, `tests/skills/test_coordinator_guide_load.py`, `tests/skills/test_coordinator_return_contract.py`, `tests/skills/test_coordinator_startup_contract.py`, `tests/skills/test_worker_contract.py`.
- Files the plan names that plan 1 creates (not present today, listed as plan 1 preconditions in the Constraints): `src/superclaude/cli/review/decide/{commands.py,contract.py,eval/runner.py,eval/freeze.py,eval/cli.py}`, `src/superclaude/commands/decide.md`, `src/superclaude/skills/sc-decide-protocol/{SKILL.md,refs/v0-prompt.md}`, `tests/skills/test_decide_v0_primitive.py`.
- Dependents of touched symbols that no task names: `src/superclaude/cli/asks/commands.py` and `src/superclaude/cli/asks/module.py` are named in Task 21 as dependents of the store; `tests/lifecycle/conftest.py` imports `store.py` and is not named (low risk: the store change keeps the ledger format readable, Task 21 acceptance).
- Count: 29 tasks, 10 phases, 17 existing files edited or read, 5 plan 1 preconditions.
