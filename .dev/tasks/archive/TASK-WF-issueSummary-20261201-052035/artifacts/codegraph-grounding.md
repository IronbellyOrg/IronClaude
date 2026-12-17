# Codegraph grounding: TASK-WF-issueSummary-20261201-052035

## Run state

- index_state: not fresh (status reports "83167 references from an interrupted index run", so caller and impact edges may be missing)
- checked_at: 2026-12-01T05:21Z
- worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-590
- projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-590
- access: mcp (status only used); lookups not used
- token: graph:unresolved
- Floor used: Grep and Read. HEAD equals origin/integration (2eba2d81fabbfcc8e437470500e4b21cbb446237), so the worktree source is the current default-branch code.

## Resolved symbols

- `NOTE_NO_CONTRACT`: `src/superclaude/cli/sweep/classify.py:87`; set at `classify.py:342` (`_rule_fallback`).
- `_rule_finished`: `classify.py:273`; requires a parsed settled contract.
- `CLASSES` (8 fixed names): `src/superclaude/cli/sweep/models.py:86`.
- `_could_not_determine`: `src/superclaude/cli/sweep/report.py:328`; listed in `SECTIONS` (`report.py:547`).
- `COULD_NOT_JOIN` literal: `report.py:40` (pattern for a note literal kept in report.py).
- `to_json`: `report.py:615`; JSON `summary` key set pinned exactly by `tests/sweep/test_cli_contract.py:960-967`.
- `_orca_reads` docstring with obsolete `min(D, 50)`: `src/superclaude/cli/sweep/probes.py:1316-1317`.
- Bounds constants: `probes.py:108-116` (`WORKER_LIST_PAGE`, `WORKER_LIST_MAX_PAGES`, `SHOW_THREADS`); `Budget.__init__` `probes.py:160-169`.
- `WORKTREE_GONE_REASON`: `probes.py:1634`.

## Dependents

- `NOTE_NO_CONTRACT`: only `classify.py:342`; tests `tests/sweep/test_classify.py:94,645-673`.
- `_could_not_determine` / `## Could not determine` text: `tests/sweep/test_report.py:986` (source loss) and `:1272` (SP-16 line and Notes cell).
- JSON rows already carry notes (`report.py:651`); the JSON summary key set is exact (`test_cli_contract.py:960-967`), so no summary key is added.

## Pre-check

Checked with Grep and Read (floor; graph:unresolved):

- Task 1: baseline file `/home/coder/workspaces/IronClaude/.dev/sweeps/20261117-065633-sweep.md` exists; test names cited exist in `tests/sweep/test_probes_allowlist.py`.
- Task 2: `_could_not_determine` (`report.py:328`) and `COULD_NOT_JOIN` (`report.py:40`) exist; the literal also exists in classify as `NOTE_COULD_NOT_JOIN` (`classify.py:69`), the same duplicate-literal pattern.
- Task 3: helpers `crow` (169), `result_of` (238), `block` (480), `tables` (500) exist in `tests/sweep/test_report.py`; `test_sp16_literal_is_printed_under_could_not_determine` at line 1272.
- Task 4: `make sync-dev` (Makefile:109) and `make verify-sync` (:166) exist; SKILL.md does not describe classes, so only `sweep.md` is named.
- Task 5: `min(D, 50)` at `probes.py:1317`; constants at `probes.py:108-112`.
- Dependents of touched symbols with no task naming them: none found (`_could_not_determine` is referenced only by `SECTIONS`).

Count: 6 tasks checked, 0 unresolved names, 1 plan correction made (Task 4 narrowed to `sweep.md`).
