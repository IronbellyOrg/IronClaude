# Task 10 live check: not run (blocked, 2026-12-04)

This is not `live-check.md`. Task 10 needs `./artifacts/live-check.md` filled from real command output; none of the steps below ran, so that file was not written.

## Why it could not run in this session

- The session that ran Tasks 1 to 9 is a launched issue worker. It cannot admit a worker through a coordinator, run `superclaude contract keep` at admit on a live dispatch, or run the authorized `orca worktree rm`, and a hook blocks Orca commands here.
- The live check needs the new command installed in the Coordinator checkout, which only happens after this branch is merged and installed there.
- Task 10 says the executor never creates a new Run (owner decision list, Constraints). The check must use a dispatch admitted after Tasks 1 to 9 on the Run the coordinator is bound to.

## Steps still to run (by a coordinator session)

1. Admit a worker's result on the bound Run, with `superclaude contract keep --root <Coordinator checkout> --dispatch <id> --run <id> --from <absolute contract path> --task <id>`; record the exit code and the printed `root:` line.
2. Run `superclaude contract keep --check --root <Coordinator checkout> --dispatch <id>`; record its exit code. Record the coordinator's admit time.
3. Remove that worker's worktree with the authorized `orca worktree rm`.
4. Run `superclaude sweep run` from the Coordinator checkout and record the rows for that worker.
5. Write `./artifacts/live-check.md` with: the Run id and dispatch id; the exit codes and printed root; the sweep rows; the kept copy's `kept_at` beside Orca's `dispatch_started`, `dispatch_ended` and the recorded admit time (the measured delay against the 24-hour `KEPT_AT_SLACK`); a statement that the sweep wrote no file under `.dev/run-contracts/` and none outside `.dev/sweeps/`; and that the 194 contracts lost on the earlier Run stay unrecovered.
6. If the removed worker's row is not finished (for example because Orca no longer reports a settled outcome or the worker's worktree path after removal), record exactly what the sweep printed, keep Task 10 blocked and do not report a pass. If the measured admit delay contradicts the 24-hour slack, stop for an owner decision instead of changing the value.

## Offline evidence that exists instead (not a substitute)

The tests in `tests/cli/test_contract_keep.py`, `tests/sweep/test_probes_allowlist.py`, `tests/sweep/test_classify.py`, `tests/sweep/test_report.py` and `tests/sweep/test_readonly.py` run keep, remove a stand-in worktree and run the sweep against fake Orca answers. They show the code paths; they do not show what real Orca reports after a real removal.
