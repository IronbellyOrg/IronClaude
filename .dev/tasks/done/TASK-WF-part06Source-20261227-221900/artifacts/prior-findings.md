# Plan review: TASK-WF-part06Source-20261227-221517

Review method: one independent read-only `reflect-reviewer` sub-agent; the full reflect waves were not run. Verdict: FAIL.

## Findings

- F1 Blocking (Decision): Task 2 corrects only G15's expected results, but `docs/testing/release/G15-freshness-hooks.md:17` reuses Step 2 of `docs/testing/release/guides/D09-hooks-freshness-pragmatic.md:49`, which runs `ls` on the deleted script, so that release step fails. Fix: G15 reuses only Step 1 and gives its own registration listing without the `ls`.
- F2 Blocking (Decision): `make verify-sync` cannot pass in this checkout after the deletion, because the ignored copy `.claude/hooks/freshness-file-changed.sh` stays and `make sync-dev` only copies (`Makefile:124-129`, `Makefile:265-272`). Fix: no file under `.claude/` may be deleted or edited by the worker (it is a project hook copy), so run `make sync-dev` and `make verify-sync` only on a fresh copy of the tracked sources, name the leftover copy, and leave its removal to the coordinator.
- F3 Blocking (Missing): removing `freshness-pre-edit.sh` lines 104-112 leaves an `else` directly before `fi`, a syntax error. Fix: remove lines 103-112.
- F4 Medium: `docs/testing/release/G15-freshness-hooks.md:178` still expects the `0` line about consumed change rows, which nothing prints after the change.
- F5 Note: `freshness-user-prompt.sh:238-239` (`FIRST_THREE`, `DROPPED`) and the comment at line 206 belong to the removed truncation.
- F6 Note: `docs/testing/release/G15-freshness-hooks.md:7` says five of the eight hooks; it becomes four of the seven.
- F7 Note: `docs/designs/worktree-write-boundary.md:26` counts 22 files in its table.
