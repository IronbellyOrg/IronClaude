# Codegraph grounding

## Run state

- index_state: not fresh (the issue analysis recorded `graph:stale` at 2026-12-02T05:14:41Z, and a codegraph init/index process was running at 2026-12-02T05:21Z, pid 1823335); the guarded CLI status was not run
- worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-725
- access: Grep, Glob, Read floor (no codegraph lookups made)
- token: graph:stale

## Resolved symbols

- `RULE_PHRASES`, `_check_rule`, `_patched_copy`, `test_contract_states_rule`, `test_rule_check_fails_when_rule_removed` in `tests/skills/test_worker_contract.py`
- `test_guide_is_ascii_except_the_ruling_example` in `tests/core/test_how_we_work_routing_table.py`
- Contract headings `### WC-3`, `### WC-13`, `### WC-16`, `### WC-17` in `src/superclaude/core/WORKER-CONTRACT.md`; `### WC-18` does not exist yet
- Guide section `## Orca coordination` in `src/superclaude/core/HOW-WE-WORK.md`; plugin copy is byte-identical today

## Dependents

- `RULE_PHRASES` is iterated by two parametrized tests and by the loops near lines 1254 and 1270 of `tests/skills/test_worker_contract.py`, so each new entry is exercised by existing tests.
- The plugin copy `plugins/superclaude/skills/sc-recommend/refs/HOW-WE-WORK.md` mirrors the guide.
- No in-repo standing-coordinator prompt builder was found by Grep; work-agent builders (`brief.py`, `worker-brief.txt`, `orca_worktree.py`, `launch-prompt.md`) are not coordinator builders.

## Pre-check

All 13 files named by tasks exist; the symbols above resolve; no dependent of the touched symbols is unnamed by a task. Graph unavailable, Grep and Read used.
