# Codegraph grounding

## Run state

- index_state: fresh (codegraph_status: 5795 files, 0 added, 0 modified, 0 removed)
- checked_at: 2026-12-22T17:30:05Z
- worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-1620
- projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-1620
- access: mcp; cli version 1.6.2 equals the pin 1.6.2
- tokens: none (the index had 126916 references pending resolution at the start of the troubleshoot run; caller rows are leads and every call site below was confirmed with Grep)

## Resolved symbols

- src/superclaude/cli/sweep/classify.py: _exit_proof :273, _rule_orca_exit_proof :297, RULES :491, classify :516, classify_all :1052, _force_unknown :505, notes block :58 to :94 (NOTE_EXITED_UNREADABLE :86).
- src/superclaude/cli/coord_watch/observation.py: UNREAD_NOTES :85, FINGERPRINT_FIELDS :100.
- tests/sweep/test_classify.py helpers: make_ctx :137, orca :149, row :162; exited-row tests :788 to :855.
- tests/sweep/test_inbox_source.py helpers: message :52, reply :67, procs :133, root :145, read :161.
- src/superclaude/core/WORKER-CONTRACT.md: WC-6 list lines 86 to 96, per-type bullet line 145, S8 row line 180, ladder table lines 207 to 214, paragraph line 216, WC-14 line 73, WC-20 line 74 with sub-bullets to line 77, WC-15 line 78; WC-22 is unused.

## Dependents

- _exit_proof: callers _rule_orca_exit_proof (classify.py:298) and classify (classify.py:525), both call sites confirmed by Grep; transitive impact 53 symbols, mostly tests in tests/sweep/test_classify.py, plus tests/sweep/test_report.py `real` (:209) (impact report under the troubleshoot output directory, impact/impact.md).
- classify.py is used by 19 files, among them src/superclaude/cli/coord_watch/observation.py, tests/coord_watch/test_module.py and tests/coord_watch/test_observation.py (codegraph_node file mode).
- WORKER-CONTRACT.md has no code dependents; its pins are in tests/skills/test_worker_contract.py, tests/skills/test_launch_prompt_handoff.py (marker sentence exactly once, :267 to :278) and tests/skills/api_error_coordinator_sim.py (:68, L2 row regex).

## Pre-check

- All 16 files named by the tasks exist (checked 2026-12-22T17:30 to 17:35 UTC with test -e).
- The symbols named by the tasks resolve at the lines above. WC-22 does not exist yet.
- Dependents of the touched symbols that no task names: tests/sweep/test_probes_allowlist.py (exited rows with completedAt, :347 to :352) and tests/sweep/test_report.py:1664; both are covered by the Task 5 acceptance (uv run pytest tests/sweep in full) and the Task 9 run.
- The technical reference line 1715 (late worker_done with a sibling Dispatch) is deliberately not edited.
