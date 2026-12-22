# Codegraph grounding

## Run state

- index_state: fresh
- checked_at: 2026-12-22T05:31:15Z
- worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-1593
- projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-1593
- access: mcp (read-only lookups)
- tokens: none
- note: the design run (/sc:design, step 2) had already checked the index fresh at 2026-12-22T05:27:07Z; this run checked it once more at the time above (5620 files, 0 changes) and did not repeat the check.

## Resolved symbols

Each row was read in the file before the plan named it (the design run and the Wave 0 existence check).

| Symbol or anchor | File | Used by task |
|---|---|---|
| `_open_gate`, `engage_decision`, `post_ready_decision`, `__all__` | src/superclaude/pr_submit/merge_guard.py (about lines 515, 574-580, 736, 869-898) | 1, 2 |
| `GuardRead` | src/superclaude/pr_submit/merge_guard.py | 1, 2 |
| `pr_open_ok` | src/superclaude/pr_submit/fsm.py (about lines 692-718, strip at 707) | 1, 2 |
| package import list and `__all__` merge-guard group | src/superclaude/pr_submit/__init__.py (about lines 74-103, 190-216) | 1 |
| exit table row, `merge_guard_live` | src/superclaude/skills/sc-pr-submit-protocol/refs/merge-guard.md (about lines 326-327, 352) | 3 |
| Output Contract table | src/superclaude/skills/sc-pr-submit-protocol/SKILL.md (about line 284) | 3 |
| stage-start delete, submit step 7, result block | src/superclaude/skills/sc-issue-protocol/templates/launch-prompt.md (about lines 32, 56, 68, 83-91) | 4, 5 |
| Post-merge finish, O3, handoff `worktree_path` | src/superclaude/core/WORKER-CONTRACT.md (about lines 330, 457, 462, 478-488) | 6 to 9 |
| decision-view exception | src/superclaude/output-styles/pragmatic.md (about line 46) | 11 |
| `branch-landed.sh` (tokens MERGED, OPEN, UNKNOWN, NONE, CLOSED) | src/superclaude/skills/sc-closeout-protocol/scripts/branch-landed.sh (fetch at about line 204) | 7, 10 |
| test anchors | tests/pr_submit/test_merge_guard.py (about 2161-2181), tests/pr_submit/test_merge_guard_scenarios.py (about 132-149, 2829), tests/pr_submit/test_merge_guard_protocol.py (about 312-317), tests/pr_submit/test_pr_open_check.py, tests/skills/test_launch_prompt_handoff.py (about 388), tests/skills/test_worker_contract.py (about 6150, 6346-6390, 6535-6800), tests/skills/test_issue_orca_worktree.py (about 1399), tests/commands/test_sweep_command.py (about 591-621) | 1 to 11 |

## Dependents

- `merged_read` (new): no existing caller; its consumers are the exit report text (task 3) and the test driver (task 2). `_open_gate` keeps its two callers (`_read_gate`, `post_ready_decision`) unchanged.
- `launch-prompt.md` stage-start text: pinned by tests/skills/test_worker_contract.py (about line 6150) and tests/skills/test_issue_orca_worktree.py (about line 1399); both move in task 5.
- WORKER-CONTRACT.md Post-merge finish: pinned by `_PM_ORDER`, `_PM_PHRASES`, `_PM_MUTATIONS` and `test_post_merge_finish_states_every_rule` in tests/skills/test_worker_contract.py; the Run note is mentioned by commands/closeout.md, sc-closeout-protocol/refs/result.md and sc-issue-protocol/refs/estimate.md (prose only, no code reader).
- pragmatic.md decision bullet: four hashed sweep sub-bullets in tests/commands/test_sweep_command.py stay unchanged; generated `pragmatic-helper.md` is checked by `src/superclaude/cli/pragmatic_helper.py --check`.

## Pre-check

Run after the gate passed, read-only, no plan edit (grep and file tests; codegraph rows were only leads).

- Files: all 17 files the tasks name exist.
- Symbols and anchors: `_open_gate` (merge_guard.py:574), `pr_open_ok` (fsm.py:692), `NEW_EXPORTS` (test_merge_guard.py:2161), `Guarded` driver (test_merge_guard_scenarios.py:60, `read` at 132, `live_read` at 147), `test_a_merged_pr_with_a_deleted_branch_halts_before_the_push` (:2829), `test_every_action_name_in_the_tables_is_a_guard_action` (test_merge_guard_protocol.py:312), `_PM_ORDER` (:6346), `_PM_PHRASES` (:6357), `_pm_problems` (:6535), `test_post_merge_finish_states_every_rule` (:6550), `_PM_MUTATIONS` (:6654), `test_c9_result_block_still_three_lines` (test_launch_prompt_handoff.py:388), the sweep style test (test_sweep_command.py:621). All resolve.
- `merged_read` does not exist yet (expected: task 1 creates it).
- Unnamed dependents: none found beyond the Dependents section.
- Gate facts: 6 phases (deep range 6 to 12), 12 tasks numbered 1 to 12, every block id on exactly one or more `Covers:` lines and nowhere else, no checkbox or numbered line, 8 `Start state:` bullets.
