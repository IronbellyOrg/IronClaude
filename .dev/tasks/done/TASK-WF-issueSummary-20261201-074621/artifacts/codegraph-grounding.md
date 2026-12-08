# Codegraph grounding: TASK-WF-issueSummary-20261201-074621

Carried over from the archived package TASK-WF-issueSummary-20261201-073231 (which came from TASK-WF-issueSummary-20261201-052035) and updated after the Tier 2 review. This revise pass changed one clause in Task 6's acceptance bullet 1; no symbol, file or dependent the grounding names changed.

## Run state

- index_state: fresh. Re-checked 2026-12-01T06:29:10Z: "Changes since index: 0 added, 0 modified, 0 removed"; codegraph 1.6.2 equals the pin; no init or index process running; 188115 edges. Access: mcp.
- worktree_root and projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-590
- The first draft of the plan was written while the session-start index build was still finishing (an earlier check at 2026-12-01T05:21Z saw 83167 unresolved references, token graph:unresolved); that draft was grounded with Grep and Read. After 06:29Z the review used codegraph_node (report.py outline, commands.py, `_settled`), codegraph_callers (`_could_not_determine`: no callers, because it is referenced through the SECTIONS tuple, report.py:547) and codegraph_impact (`NOTE_NO_CONTRACT` reaches only `_rule_fallback`).
- HEAD equals origin/integration (2eba2d81fabbfcc8e437470500e4b21cbb446237), so the worktree source is the current default-branch code.

## Resolved symbols

- `NOTE_NO_CONTRACT`: `src/superclaude/cli/sweep/classify.py:87`; set at `classify.py:342` (`_rule_fallback`) only.
- `_settled`: `classify.py:114`; `_SETTLED_OUTCOMES` at `classify.py:99` includes `failed`.
- `_rule_finished`: `classify.py:273-293`; a guard-refused first line returns finished before any contract check (`classify.py:273-279`).
- `CLASSES` (8 fixed names): `src/superclaude/cli/sweep/models.py:86`.
- `_could_not_determine`: `report.py:328`; listed in `SECTIONS` (`report.py:547`).
- `COULD_NOT_JOIN` literal: `report.py:40`.
- `to_json`: `report.py:615`; `sources` entries carry `name` and `coverage` (`report.py:635-643`); JSON `summary` key set pinned by `tests/sweep/test_cli_contract.py:960-967`.
- `--run`, `--root`, `--output`, `DEFAULT_WINDOW = "6h"`: `commands.py:27, 222-244, 266-280`.
- worker-list source rows: `probes.py:1325-1347` (`orca worker-list <run>`, `read` or `unscanned`).
- `_orca_reads` docstring with the obsolete `min(D, 50)`: `probes.py:1317`; bounds constants `probes.py:108-112`; `Budget.__init__` `probes.py:160-169`.

## Dependents

- `NOTE_NO_CONTRACT`: only `classify.py:342`; tests `tests/sweep/test_classify.py:94, 645-673`.
- `_could_not_determine` text: `tests/sweep/test_report.py:986` and `:1272`; heading-order tests `test_report.py:545` and `:914` use fixtures without the note, so the new heading does not change them.
- `sweep.md` pins: `tests/commands/test_sweep_command.py:162-168, 523-532`.
- JSON rows already carry notes (`report.py:651`); the JSON summary key set is exact, so no summary key is added.

## Pre-check

Run twice, once for the first draft (Grep and Read, 6 tasks checked) and again as part of the Tier 2 review (`/home/coder/workspaces/worktrees/IronClaude/issue-590/.dev/reflect/pre-issuesummary-20261201062942-r2/REPORT.md`, 172 citations re-read). Result: every file, symbol and test the tasks name exists. Findings against the draft (3 Blocking, 9 Medium, 10 Note) are listed in that report; the Blocking ones were repaired in two cycles; one blocker (R3-1) stays open. The plan itself was never edited in place: each repair produced a new package and archived the one it replaced.

## Revise pass 2026-12-01T07:49:01Z

The owner-approved repair of R3-1 (Task 6 acceptance bullet 1) was made on a copy; the placed plan was re-reviewed (`/home/coder/workspaces/worktrees/IronClaude/issue-590/.dev/reflect/pre-issuesummary-20261201062942-r2/re-review-4.md`): R3-1 resolved, no new Blocking finding. No readiness check was repeated (one per run; the index state recorded above stands).
