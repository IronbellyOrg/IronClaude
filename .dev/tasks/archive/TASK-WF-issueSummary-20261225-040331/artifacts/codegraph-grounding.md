# Codegraph grounding

## Run state

- index_state: fresh (0 added, 0 modified, 0 removed since the index)
- checked_at: 2026-12-25T04:03Z
- worktree_root: the issue-1740 worktree (this checkout)
- projectPath: the same worktree root, passed on every call
- access mode: MCP tools (`codegraph_status`, `codegraph_callers`); ranges then Read
- tokens: none

## Resolved symbols

All in `scripts/worktree_cleanup.py` (6094 lines), each range Read on 2026-12-25:

- `_GIT_READ_SHAPES` 325-360, `_WORKTREE_READ_TAILS` 385-399, `_ORIGIN_REF_RE` 428
- `Runner` 442; `register_dropped` 478-485; `register_worktree` 487-488; `_check_git` 563-636; `_check_git_save` 638 onward; `run` 906-939
- `_development_branch` 2548-2565; `read_shadow_state` 2568-2611 (the existing pattern for a read of committed content on the development branch)
- `ArchiveResult` 2782-2809 (`dropped` 2806, `left_in_place` 2809)
- `_sha256` 2816-2821 (plain checksum); `digest_of` 2824-2835 (checksum over a type label)
- `split_for_limit` 3110-3135; `dropped_path_ok` 3138-3163
- `archive_worktree` 4365 onward; the dropped set 4517-4523; the "left out of the save" line 4539-4541; `digests_now` 4561; the returns that carry `digests_now` 4693-4695
- `RemovalResult` 4810-4815; `remove_worktree` 4893 onward; the save call 4955-4963; the re-check 5005-5074; the left-in-place stop 5169-5175; the clear 5176-5194
- `_safe_sha` 5227-5231; `_apply_removal` 5778-5831
- the `archive` action of `_one_worktree` 6030-6048; `runner.register_worktree(wt.path)` 5972
- the `--skip` help text near 5406

Docs: `src/superclaude/commands/worktrees.md` lines 17 and 44; `docs/user-guide/commands.md` lines 951, 956 and 963.

Tests: `tests/worktree_cleanup/test_runner.py`, `test_removal.py`, `test_safety.py` (355-378), `test_save_limit.py`, `test_verbs.py` (`World`).

## Dependents

- `archive_worktree`: called by `_one_worktree` (5952) and `remove_worktree` (4893). 2 of 2 shown.
- `remove_worktree`: called by `_apply_removal` (5778); two tests in `tests/worktree_cleanup/test_verbs.py` (1250, 1279) replace it through a callback. 3 of 3 shown.
- `_apply_removal` is the one path of both `retire` and `prune`, so a change in `remove_worktree` reaches both.

## Measurements (this checkout, 28,299 tracked files and 637 MB under `.dev/tasks`, machine under load)

- every 64-character value, one branch: 7.3 s (`git grep -I -h -o -E '[0-9a-f]{64}' HEAD -- .dev/tasks`)
- the same read in Python from the working tree: 17 s
- many fixed patterns (`-F -f -`, 150 lines): did not finish in 300 s
- one joined pattern on standard input (`-E -f -`, `a|b|...`), two branches: 2.4 s for 150 checksums, 4.0 s for 2000

## Pre-check

- Files named by the 6 tasks: 9 of 9 exist (`scripts/worktree_cleanup.py`, `src/superclaude/commands/worktrees.md`, `docs/user-guide/commands.md`, and `tests/worktree_cleanup/` files `test_runner.py`, `test_safety.py`, `test_removal.py`, `test_save_limit.py`, `test_verbs.py`, `test_archive.py`); `tests/worktree_cleanup/test_record_names.py` is new.
- Symbols named: all resolve at the ranges under "Resolved symbols".
- Dependents no task names: none. `_apply_removal` is named in Task 3; `_one_worktree` in Task 4.
- Not checked here: whether a test outside `tests/worktree_cleanup/` pins the doc sentences (Task 6 searches for it).

