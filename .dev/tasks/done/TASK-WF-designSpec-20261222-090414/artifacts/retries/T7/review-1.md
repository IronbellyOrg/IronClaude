a9aca9d30e27d67e0496de57bd82a3779a0f3451 tree=3b8e5dbd5fd3f2d8b745b549c9e4928d38a66f12
# T7 round 1 review

No earlier blocking findings exist, so there are no resolved, open or regressed marks.

## AC marks

- T7.AC1 met. `T7.AC1@/home/coder/workspaces/worktrees/IronClaude/issue-821/docs/designs/issue-watcher.md:509` is the T-16 row. It has the same six columns as T-15 on line 508. Line 906 reads "partly built by issue 821, launch-free `failed` entries trimmed above 1 MiB, every other state unbounded pending a durable completion record, which needs an owner decision."
- T7.AC2 met. `T7.AC2@/home/coder/workspaces/worktrees/IronClaude/issue-821/docs/designs/issue-watcher-setup.md:623` sits directly after `approvers_stale` on line 622. It gives exit code 0, kind warning, and the keys `store_bytes` and `trimmed_entries`.
  - It matches the live source. `audit.py:127` has `"store_size_limit": ("warning", 0)`. `cycle.py:2176-2178` writes the line after `save`, when `removed or size > record.STORE_SIZE_LIMIT`.
  - `_warn` (`cycle.py:1052`) does not touch `conds`, so the exit code is unchanged, as the row says.
- T7.AC3 met. `T7.AC3@/home/coder/workspaces/worktrees/IronClaude/issue-821/.dev/tasks/to-do/TASK-WF-designSpec-20261222-090414/artifacts/diffs/T7-r1-1.diff:3-45` has four hunks: line 576, line 623, line 509 and line 906. Nothing else changes in either document.
- T7.AC4 met. `T7.AC4@/home/coder/workspaces/worktrees/IronClaude/issue-821/docs/designs/issue-watcher-setup.md:576` says "80 names" and "lists 79".
  - The table holds 79 rows (lines 580-658).
  - `REASON_TABLE` gains one entry, `store_size_limit`.
- T7.AC5 unmet, finding F1.1.
  - `make lint` passes, per `t7-test.log:1`.
  - The one remaining failure, `test_the_watcher_record_module_is_not_edited`, is not shown to fail on a clean copy of `origin/integration`.
  - The log says it passes on an unedited checkout and in a scratch clone with the change committed (`t7-test.log:8`, `t6-test.log:3-6`).
  - M-1 allows only two outcomes: tests pass, or each failure fails identically on a clean `origin/integration` copy. Neither holds in this working tree.

## Findings

F1.1 ac=T7.AC5 at=/home/coder/workspaces/worktrees/IronClaude/issue-821/.dev/tasks/to-do/TASK-WF-designSpec-20261222-090414/artifacts/t7-test.log:8 anchor="`make lint` and `make test` pass, or each remaining failure is shown to fail identically on a clean copy of `origin/integration` (M-1)" chk=y,n,n,n family=m1-gate-evidence fix=Record the run of that one test on a clean `origin/integration` copy. Say plainly that it passes there and fails only while `record.py` differs from HEAD. Or show `make test` green on the committed tree. covers="each remaining failure is shown to fail identically on a clean copy of `origin/integration`": The remaining failure does not fail on a clean copy, so it is not "identical". The log gives a different kind of evidence (a pass in a scratch clone with the change committed). An earlier reviewer accepted that evidence at Task 6, so the orchestrator should decide whether it satisfies M-1.

## Notes (not blocking, no finding line)

- `issue-watcher.md:510` is an unchanged sentence. It says every transition function "returns a new `StoreDoc`" and that `test_record.py` has one case per row. `record.trim_store` (`record.py:948-974`) returns a tuple `(doc, removed, size)`, so the sentence no longer fits T-16 exactly. AC3 forbids editing that line, so this is only a note.
- `issue-watcher-setup.md:1054` has a second FU-11 row, unchanged. The brief names only the row in `issue-watcher.md`, so leaving it alone follows the brief.
- The test log says `make sync-dev` was run to fix missing mirror copies. That writes under gitignored `.claude/`, while the constraint says "Nothing under `.claude/` is edited". I did not grade it as a breach: it is the sanctioned generated copy, and the diff stages nothing there.

F1.1 sev=blocking trigger=B1 ac=T7.AC5 at=.dev/tasks/to-do/TASK-WF-designSpec-20261222-090414/artifacts/t7-test.log:8 anchor="`make lint` and `make test` pass, or each remaining failure is shown to fail identically on a clean copy of `origin/integration` (M-1)" chk=amiss=y,false=n,harm=n,constraint=n family=m1-gate-evidence fix=show make test green on a tree where the change is saved in a commit covers="each remaining failure is shown to fail identically on a clean copy of `origin/integration`" first=start origin=new: The one remaining failure, test_the_watcher_record_module_is_not_edited, passes on a clean copy, so it does not fail identically; the log offers a pass in a scratch clone instead. Parent Read-back: the AC clause is byte-present in plan line 129.
F1.1 resolved
