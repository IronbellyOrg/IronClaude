# Codegraph grounding: TASK-WF-issueSummary-20261204-061559

This package is the one regeneration of the run that built TASK-WF-issueSummary-20261204-053637 (archived). The readiness check is not run again (one check per run); the earlier record applies.

## Run state

- index_state: fresh (checked once this run, 2026-12-04T05:40:03Z, worktree_root and projectPath /home/coder/workspaces/worktrees/IronClaude/issue-954, access mcp)
- note: the earlier status answer carried a warning about references pending after an interrupted index run, so every graph row is a lead; every row used below was confirmed with Grep or Read.
- Source paths: `./source.md` repeats the earlier source plus "Revision 1"; its cheatsheet names the Coordinator checkout, and each path was read in this worktree.

## Resolved symbols

All symbols of the earlier grounding record resolved again at the same lines (probes.py `_read_contracts` 2015, `WORKTREE_GONE_REASON` 2001, `_yaml_top` 824, `_contract_from_text` 839, `ReadFailed` 150, `_stable` 692, `parse_time` 484; classify.py `_rule_finished` 359, `_contract_for` 663, `_source_flags` 916, `_force_unknown` 446, `_STATUS_OUTCOME` 123, `NOTE_INCONSISTENT` 79; commands.py `_find_root` 82, `_check_root` 91). New in this plan: `contract_status` (to be added next to `_yaml_top`, absent today), `src/superclaude/cli/contract.py` (absent today, created by Task 2), the `RULE_PHRASES` entries `worktrees` at tests/skills/test_worker_contract.py:488-497 and the checker `_check_rule` at :1247-1258.

## Dependents

- `ContractRecord` and `_read_contracts`: as in the earlier record (probes.py:851; tests/sweep/test_report.py, tests/sweep/test_classify.py:157; `_read_contracts` callers `collect` at probes.py:1901 and tests/sweep/test_probes_allowlist.py:2547, :2569).
- `_contract_for` is called by `classify_all` (classify.py:991); its three attachment paths (named, `under`, kept) are the ones Task 7 separates.
- `_source_flags` (classify.py:916-935) is the reason Task 5 drops the other unscanned rows of an accepted dispatch.
- WORKER-CONTRACT.md lines 292-293 are pinned by the `worktrees` entry (test_worker_contract.py:488-497); the phrase "bound to" occurs at lines 93, 367 and 438; the five phrases of the new `contract-keep` entry occur nowhere in the file today (grep count 0 each).
- `.gitignore` lines 83-85 contain `.dev/tasks` as a comment and two `!` lines; the `.dev/sweeps/` rule is at line 256.

## Pre-check

Run after Wave 3 passed (advisory; the plan was not edited by this step). Method: `test -e` on every file a task names, Grep for each existing symbol, and `sed` on each line number the plan cites.

- Files: all 17 existing files named by Tasks 1 to 10 exist; `src/superclaude/cli/contract.py` is absent, as planned.
- Symbols: every symbol listed above resolves at the cited line; WORKER-CONTRACT.md lines 292 and 293 hold the two pinned sentences.
- Unnamed dependents: none found beyond those listed.
- Unverified: whether Orca still reports a settled outcome after a worktree is removed (Task 10 has a stop-blocked branch for it).
