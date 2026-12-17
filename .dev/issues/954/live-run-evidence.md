# Issue 954 live run, attempt 1 (2026-12-08, 17:05Z): criterion NOT met

Run run_194a4f5c4a71, dispatch ctx_4270b0399aa6 (task task_19e40ea0a3b0), worker_state succeeded. Worktree /home/coder/workspaces/worktrees/IronClaude/issue-1230 removed about 17:05Z. Coordinator checkout /home/coder/workspaces/worktrees/IronClaude/Coordinator at 199aa3860 (has PR 1207).

## What was observed
1. `ls /home/coder/workspaces/worktrees/IronClaude/Coordinator/.dev/run-contracts/ctx_4270b0399aa6/`: no such folder. No kept copy was ever written.
2. `uv run superclaude contract keep --check --root <Coordinator> --dispatch ctx_4270b0399aa6`: prints `Error: contract keep --check failed: kept folder is missing`, exit 1. The gate works: it flags that the worktree was removed before a copy was kept.
3. The worktree is gone (`ls` fails, `orca worktree list` has no issue-1230).
4. `superclaude sweep run --run run_194a4f5c4a71` from the Coordinator checkout, exit 0. Report: /home/coder/workspaces/worktrees/IronClaude/Coordinator/.dev/sweeps/20261208-170539-sweep.md; trimmed JSON in live-run/sweep-extract.json (key attempt_1_no_keep; the full 790 KB stdout is not committed). Row orca:ctx_4270b0399aa6 is "could not determine", source `contract ctx_4270b0399aa6` unscanned: "worktree removed: contract gone". Run counts: finished 0, could not determine 162, waiting on a person 1.
5. Sweep wrote only its own report file under .dev/sweeps/ (the Coordinator checkout has many other modified files from other work, so a full before/after diff was not clean; the before-snapshot was not taken in full, so "writes nothing else" is shown by the existing tests/sweep/test_readonly.py, not by this run).

## Reading
The fallback code did the right thing for a dispatch with no kept copy (specific reason, no false "finished"). The criterion "finished row from a kept copy after removal" is not shown, because keep did not run at admit. Cause is in the process, not yet shown to be in the code: the coordinator removed the worktree without running keep and `--check`. A copy of the contract exists at /home/coder/workspaces/worktrees/IronClaude/issue-770/.dev/issues/770/live-run/worker-worktree-1230/ (not a kept copy: no receipt).

## To finish the live run
Needs one more worker on the bound Run, admitted with `contract keep` run by the coordinator and `--check` exiting 0 before `orca worktree rm`. Then the sweep from the Coordinator checkout.

# Attempt 2 (2026-12-08, 17:10Z): criterion MET

Run run_194a4f5c4a71, dispatch ctx_95c1f22650c8 (task task_10bb79a20b5c), worker_state succeeded. Coordinator ran, in order: `contract keep` ("kept"), `contract keep --check` ("ok"), then removed worktree /home/coder/workspaces/worktrees/IronClaude/issue-1230. Contrast with attempt 1 (ctx_4270b0399aa6): no keep, row not finished.

## Observed
1. Kept folder /home/coder/workspaces/worktrees/IronClaude/Coordinator/.dev/run-contracts/ctx_95c1f22650c8/ holds return-contract.yaml (318 bytes) and receipt.yaml (dispatch_id, run_id, task_id, source_path, sha256, source_mtime_ns, kept_at 2026-12-08T17:10:05Z, admitted_status succeeded). `sha256sum` of the copy equals the receipt's sha256 (21a6a1d3...0031).
2. Worktree issue-1230 is gone (`ls` fails, not in `orca worktree list`).
3. `contract keep --check` run by me AFTER removal exits 1 "original is missing". That is expected: the gate is for before removal and compares the copy to the original; the coordinator's pre-removal run was "ok". Not a defect.
4. `superclaude sweep run --run run_194a4f5c4a71` from the Coordinator checkout, exit 0. Report: /home/coder/workspaces/worktrees/IronClaude/Coordinator/.dev/sweeps/20261208-171030-sweep.md; trimmed JSON: live-run/sweep-extract.json (key attempt_2_kept_copy).
   - Source `contract ctx_95c1f22650c8`: coverage "read (kept copy)".
   - Row orca:ctx_95c1f22650c8: class **finished**, rule finished, evidence "Orca outcome succeeded; parsed kept copy .../run-contracts/ctx_95c1f22650c8/return-contract.yaml worker_status succeeded".
   - Run counts: finished 1 (was 0 in attempt 1), could not determine 162, waiting on a person 1.
   - ctx_4270b0399aa6 (no kept copy) is still "could not determine", reason "worktree removed: contract gone".
5. Read-only: before/after `git status` of the Coordinator checkout is identical (snapshots taken with `git status --porcelain=v1 -uall | sort` before and after; diff was empty; the 700 KB snapshot files are not committed). The only new files under its .dev/ are the sweep's own outputs: .dev/sweeps/20261208-171030-sweep.json, ...sweep.md and latest.json.bak (latest.json is rewritten by design).

## Side note (not part of 954, pre-existing)
The finished row carries the note "invalid contract: missing keys blocked_question, reason". The sweep's contract validation (classify.py:152, from issue 1135) lists all seven WC-4 keys as expected even for a `succeeded` contract, where WORKER-CONTRACT.md says blocked_question and reason apply only when blocked or failed. It does not change the class and applies to live contracts too. Not fixed here; worth its own issue if the owner wants.

## GitHub writes: none. Cost: none.
