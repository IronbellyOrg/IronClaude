# Codegraph grounding (sc:workflow, issue 771 settlement plan, final package)

## Run state

- index_state: fresh (checked once for the whole run, before the first plan of this run)
- checked_at: 2026-12-04T17:06:30Z
- worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-771-2
- projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-771-2
- access: mcp; codegraph 1.6.2 equals the guide pin 1.6.2. The contract, design document and spec are Markdown and are not indexed (floor: Read and Grep).

## Resolved symbols

- `_post_merge_block` and its six caller tests, `_PM_ORDER`, `_PM_PHRASES`, `_PM_MUTATIONS`, `_PM_WALKTHROUGH`, `_check_standing_orders` and `STANDING_ORDERS` in `tests/skills/test_worker_contract.py` (found by `codegraph_callers` and by Read and Grep of the file).
- Contract lines 305-318 (standing orders O1 to O8 and the closing sentence), 439, 446, 451 and 457 in `src/superclaude/core/WORKER-CONTRACT.md`.

## Dependents

The six callers of `_post_merge_block` and the 15 contract-reading test files named in Task 10 (dependents, not call sites).

## Pre-check

Files named by the tasks exist; symbols resolve. Found by the two reviews of this package's ancestors, not by this check: the standing-orders test pins exactly eight orders (fixed in Task 4), the closed-vocabulary test must admit `waiting-on-person` (fixed in Task 8). Not checked: whether the O9 key phrase can be written to occur once in the contract; the executor settles it.
