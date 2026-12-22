# Codegraph grounding: TASK-WF-mergedDesignSpec-20261217-195910

## Run state

- index_state: fresh
- checked_at: 2026-12-17T20:02:18Z (codegraph_status: 6019 files, 83655 nodes, 257701 edges, latest file indexed 2026-12-17T20:01:05Z, 0 added, 0 modified, 0 removed)
- worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-917
- projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-917
- access mode: MCP tools for the readiness check; this plan is a regeneration of the package TASK-WF-mergedDesignSpec-20261217-181700 after the owner's addenda 1 and 2, and its symbol lookups were taken over from that package's note (index fresh at 2026-12-17T18:17:30Z) and re-checked by file existence (below)
- graph tokens: none

## Resolved symbols

Taken over from the earlier note of the superseded package (archived at `.dev/tasks/archive/TASK-WF-mergedDesignSpec-20261217-181700/artifacts/codegraph-grounding.md`); the files below were re-checked to exist at this checkout.

| Name | Where |
|---|---|
| `detect_asks` | `src/superclaude/cli/sweep/asks.py:338` |
| `store.observe` and its siblings | `src/superclaude/cli/asks/store.py` |
| `relay._scan` (caller of `observe`) | `src/superclaude/cli/asks/relay.py:379` |
| panel validator and fixed slot | `src/superclaude/cli/review/panel.py:245-248`, `:556-557` |
| `gateway_alias` | `src/superclaude/skills/ccsession-tag/models.py:336` |

Re-checked present (29 of 29 named existing files and folders): the sweep, asks, panel, telemetry, process and tier files, `WORKER-CONTRACT.md`, the coordinator skill, the test files named in the plan, and the owner direction addenda. Absent as expected, created by plan 1 or by this plan: `src/superclaude/cli/review/decide/`, `src/superclaude/skills/sc-decide-protocol/`, `src/superclaude/commands/decide.md`, the `decide-*` agent files, `invoke/shadow.py`.

New in this regeneration: `src/superclaude/skills/sc-coordinator-protocol/refs/relay-handling.md` (created by Task 23, edited by Task 27); the test `tests/skills/test_coordinator_protocol.py` asserts exactly 14 table paths (line 369), which Task 23 edits in place.

## Dependents

| Changed symbol or file | Dependents | Where |
|---|---|---|
| `store.observe`, `store.py`, `asks.detect_asks` | `relay._scan`, `commands.py`, `module.py`, `probes._tail_from_bytes`, `tests/asks/*`, `tests/sweep/*`, `tests/paid/test_harness.py` | earlier note |
| any new file in `src/superclaude/agents/` | `tests/agents/test_agent_frontmatter_policy.py`, `tests/skills/test_model_alias_policy.py`, `tests/unit/test_cli_install.py` | earlier note (gate G-769) |
| `WORKER-CONTRACT.md`, coordinator `SKILL.md` | `tests/skills/test_worker_contract.py`, `tests/skills/test_coordinator_protocol.py`, `test_coordinator_guide_load.py`, `test_coordinator_return_contract.py`, `test_coordinator_startup_contract.py` | `ls tests/skills` |

## Pre-check

Run after the gate passed (file existence by `[ -e ]`; no second readiness check): every file and folder the plan names as existing was found (29 of 29); the files the plan creates were found absent. The three dependents lists are carried over from the earlier note and were not re-run; this is not a graph failure, only a carried list. The one fact the pre-check corrected: the owner's note calls the quote-check sentence of `decide-spec.md` "line 201", but the sentence is in the "Script check" paragraph at line 231 at this checkout; Task 15 and the source name the paragraph, not the number.
