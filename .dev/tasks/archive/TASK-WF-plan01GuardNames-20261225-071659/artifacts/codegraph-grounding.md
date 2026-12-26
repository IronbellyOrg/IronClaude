# Codegraph grounding

## Run state

This package is the regeneration of `TASK-WF-plan01GuardNames-20261225-062252` inside the same workflow run. The run's one readiness check is recorded in the archived package's `artifacts/codegraph-grounding.md`; it was not run again. All lookups for this regeneration used Grep, Glob and Read (the floor).

## Resolved symbols

Carried from the first package and re-read on 2026-12-25 for this plan:

- `src/superclaude/hooks/scripts/launch-level-guard.sh`: lines 10, 600, 645, 650 (confirmed by the review's citation check).
- `src/superclaude/hooks/scripts/require-orca-worktree-agent.sh`: line 145, refusal text lines 352 to 356 (read).
- `src/superclaude/skills/sc-issue-protocol/scripts/orca_worktree.py:1022`: `GUARD_VERSION_LINE` (confirmed by the citation check).
- `tests/hooks/test_launch_level_guard.py`: `ESCAPE_BASH` line 3267, `NONE_BASH` line 3306, used at lines 3367 to 3368 (searched).
- `tests/hooks/test_launch_level_guard_worker.py`: inline lists starting at lines 61, 109, 283 and 315 (read).
- `tests/hooks/test_require_orca_worktree_agent.py`: `BLOCK_MESSAGE` lines 31 to 37 (read).
- `src/superclaude/skills/sc-issue-protocol/templates/launch-prompt.md:93` and `src/superclaude/cli/issue_pipeline/templates/worker-brief.txt:53` (read).

## Dependents

- `docs/testing/release/a6-baseline.md:18-21` pins guard line numbers; `tests/skills/test_release_testing_baselines.py` checks them.
- `tests/ci_support/trials/S-04.txt:4373` lists the mirror test by name.
- `Makefile` targets `sync-dev` (line 125) and `verify-sync` (line 191) compare `src/superclaude/` with this checkout's generated copies.
- No plugin copy of either template exists; no test pins "no tool or command names" (search of `src`, `tests`, `plugins`, `docs`, `scripts`).
- 23 test files name `launch-prompt.md`; Task 4 runs the ones that read the two templates.

## Pre-check

2026-12-25, after the Wave 3 gate passed: every file the six tasks name exists (Glob and Read; no graph lookups). Dependents of the touched symbols that no task changes: `docs/testing/release/a6-baseline.md` (protected by the no-line-change constraint), `tests/ci_support/trials/S-04.txt` (protected by keeping the test name), `tests/cli/test_install_hooks.py` (plugin equality, run by CI only). Count: 0 named files missing, 3 dependents named and not changed.
