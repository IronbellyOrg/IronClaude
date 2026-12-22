# Codegraph grounding

## Run state

- index_state: fresh
- checked_at: 2026-12-22T05:31:15Z
- worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-1593
- projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-1593
- access: mcp (read-only lookups)
- tokens: none
- note: the design run had checked the index fresh at 2026-12-22T05:27:07Z; this workflow run checked it once more at the time above (5620 files, 0 changes) and did not repeat the check. This file was first written in the first plan package (archived as TASK-WF-designSpec-20261222-053020) and carried here by hand because `remediate.py` copies only the plan and its source.

## Resolved symbols

| Symbol or anchor | File | Used by task |
|---|---|---|
| `_open_gate`, `engage_decision`, `post_ready_decision`, `__all__` | src/superclaude/pr_submit/merge_guard.py (about lines 515, 574-580, 736, 869-898) | 1, 2 |
| `GuardRead` | src/superclaude/pr_submit/merge_guard.py | 1, 2 |
| `pr_open_ok` | src/superclaude/pr_submit/fsm.py (about lines 692-718, strip at 707) | 1, 2 |
| package import list and `__all__` merge-guard group | src/superclaude/pr_submit/__init__.py (about lines 74-103, 190-216) | 1 |
| exit table row, `merge_guard_live` | src/superclaude/skills/sc-pr-submit-protocol/refs/merge-guard.md (about lines 326-327, 352) | 3 |
| Output Contract table | src/superclaude/skills/sc-pr-submit-protocol/SKILL.md (about line 284) | 3 |
| stage-start delete, submit step 7, result block | src/superclaude/skills/sc-issue-protocol/templates/launch-prompt.md (about lines 32, 56, 68, 83-91) | 4, 5 |
| whole-file sha256 pin of launch-prompt.md | tests/skills/test_issue_protocol.py (about lines 2609-2623, 2669-2676) | 4, 5 |
| Post-merge finish, O3, handoff `worktree_path` | src/superclaude/core/WORKER-CONTRACT.md (about lines 330, 457, 462, 478-488) | 6 to 9 |
| decision-view exception | src/superclaude/output-styles/pragmatic.md (about line 46) | 11 |
| `branch-landed.sh` (tokens MERGED, OPEN, UNKNOWN, NONE, CLOSED) | src/superclaude/skills/sc-closeout-protocol/scripts/branch-landed.sh (fetch at about line 204) | 7, 10 |
| test anchors | tests/pr_submit/test_merge_guard.py, test_merge_guard_scenarios.py, test_merge_guard_protocol.py, test_pr_open_check.py; tests/skills/test_launch_prompt_handoff.py, test_worker_contract.py (about 6150, 6346-6900), test_issue_orca_worktree.py (about 1399), test_issue_protocol.py; tests/commands/test_sweep_command.py | 1 to 11 |

## Dependents

- `merged_read` (new): no existing caller; its consumers are the exit report text (task 3) and the test driver (task 2). `_open_gate` keeps its two callers (`_read_gate`, `post_ready_decision`) unchanged.
- `launch-prompt.md` stage-start text and body: pinned by tests/skills/test_worker_contract.py (about line 6150), tests/skills/test_issue_orca_worktree.py (about line 1399) and, as a whole file, tests/skills/test_issue_protocol.py (about lines 2609-2623); the reflect review found the last one (finding M-1) and tasks 4 and 5 now move it.
- WORKER-CONTRACT.md Post-merge finish: pinned by `_PM_ORDER`, `_PM_PHRASES`, `_PM_MUTATIONS`, the walkthrough list and `test_post_merge_finish_states_every_rule` in tests/skills/test_worker_contract.py (task 6 now names all eight affected locations).
- pragmatic.md decision bullet: four hashed sweep sub-bullets in tests/commands/test_sweep_command.py stay unchanged; the generated `pragmatic-helper.md` is checked by `src/superclaude/cli/pragmatic_helper.py --check`.

## Pre-check

Run after the first gate pass, read-only: all files the tasks name exist; every named symbol and test anchor resolves; `merged_read` did not exist yet (task 1 creates it). The pre-execution reflect review (`.dev/reflect/pre-designSpec1593-20261222053542/REPORT.md`) then found the unnamed dependents listed above (the five test locations of task 6, the launch-prompt hash pin of tasks 4 and 5) and the plan was repaired.
