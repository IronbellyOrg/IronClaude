# Codegraph grounding: TASK-WF-issueSummary-20261203-081431

## Run state

- index_state: not used (graph:unresolved)
- checked_at: 2026-12-03T08:14Z
- worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-785
- projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-785
- access mode: MCP `codegraph_status` only
- note: `codegraph_status` reported 186360 references pending resolution from an interrupted index run, so caller and impact rows would be incomplete. Grep, Glob and Read did every lookup below (floor, normal evidence).

## Resolved symbols

- `src/superclaude/skills/sc-coordinator-protocol/`: absent in this checkout and in `origin/integration` (`c0cbdc6c2`; `git ls-tree` search for `sc-coordinator`, `commands/sc/coordinator`, `test_coordinator` found nothing).
- `src/superclaude/core/WORKER-CONTRACT.md`: present; holds `### Run rule`, `WC-8`, `WC-13` (read).
- `src/superclaude/skills/sc-sweep-protocol/SKILL.md`: present; model for a skill with an `allowed-tools` frontmatter line and `## Boundaries` (read).
- `src/superclaude/skills/sc-closeout-protocol/`: present; `tests/skills/test_closeout_protocol.py` is the model for a script test with a fake `orca` first on `PATH` (read lines 1-50).
- `src/superclaude/hooks/scripts/launch-level-guard.sh`: present (not changed by this plan).
- No file under `src/superclaude` contains the text `skills get` (Grep, no match).

## Dependents

- A new skill directory has no existing callers. `tests/skills/test_worker_contract.py` reads `WORKER-CONTRACT.md`; this plan does not edit that file, so it is unaffected.
- The Coder launch prompt (`templates/VSCode-AIDev02/image/bin/coordinator-ensure`, other repository) is the one future caller; it is not checkable from this repository.

## Pre-check

Floor lookups (Glob, Grep, Read), read-only:

- Files the tasks modify or read that exist: `src/superclaude/core/WORKER-CONTRACT.md`, `src/superclaude/hooks/scripts/launch-level-guard.sh`, `src/superclaude/skills/sc-sweep-protocol/SKILL.md`, `tests/skills/test_closeout_protocol.py`, `tests/skills/test_worker_contract.py`.
- Files the tasks create (absent today, as intended): everything under `src/superclaude/skills/sc-coordinator-protocol/`, `tests/skills/test_coordinator_guide_load.py`, `tests/skills/test_coordinator_startup_contract.py`.
- Labels Task 2 and Task 4 rely on, confirmed in `WORKER-CONTRACT.md`: `### Run rule`, `WC-8`, `WC-13`.
- Dependents of touched symbols with no task naming them: none found (no existing file references `sc-coordinator-protocol` or `skills get`).
- Not checkable here: the Coder `coordinator-ensure` path (other repository).
