# Codegraph grounding

## Run state

- index_state: not fresh (codegraph_status reports 192619 references pending from an interrupted index run); token graph:stale
- checked_at: 2026-12-03
- worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-799
- access mode: Grep, Glob and Read (floor)

## Resolved symbols

- `src/superclaude/core/WORKER-CONTRACT.md` line 423: bullet `**Not-done result.**` in `### Issue pipeline duties` (the only tracked copy under src or plugins).
- `tests/skills/test_worker_contract.py`: `_duties()` (line 4344), `_bullet()` (4539), `_post_merge_block()` (4876), `_PM_PHRASES["not_done"]` and `["exception_limits"]` pin phrases of the bullet.

## Dependents

- `_PM_PHRASES["not_done"]` pins: `issue.handback: remaining`, the `remaining.md` path, the run-workflow-then-implement sentence, `still exists in orca worktree list`, `when either check fails it tells the person and sends nothing`, `idle-prompt probe`, `never carries issue text`, `so a repeated closeout result sends nothing more`, `It creates no Task and starts no worker, and it never uses continue.md`. Edits must keep every one of these contiguous strings.
- `test_never_bullet_carries_the_post_merge_limits`: Never bullet already bans issue text in a not-done instruction.

## Pre-check

4 tasks checked: both named files exist, the Not-done bullet and the test helpers (`_duties`, `_post_merge_block`, `_PM_PHRASES`) resolve, and the only dependents are the pinned phrase lists named above (all kept by Task 1 to Task 3). 0 unnamed dependents found.
