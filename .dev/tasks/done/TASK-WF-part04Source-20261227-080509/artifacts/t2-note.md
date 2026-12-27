# Task 2 note: the version search and the eighth test file

## Version search (2026-12-27)

Search of `tests/`, `src/`, `docs/` and `plugins/` for a statement that 8 is the current guard version. No place states it now. Every line that still names version 8, found by `git grep -n -E "version 8|version: 8" -- docs tests src plugins`, names it as history:

- `docs/architecture/SUPERVISED-ORCHESTRATION-TECHNICAL-REFERENCE.md` line 230 (the history of the row, followed by version 9 as the current one).
- `docs/designs/sc-issue-launch-level-hook.md` lines 36, 174, 176, 464, 465 and 466 (the history of the versions, and rules and limits that version 8 added). Line 36 states 9 as required.
- `docs/developer-guide/branch-protection.md` line 133, `docs/developer-guide/release-pipeline.md` line 56 and `docs/user-guide/freshness-hooks.md` line 64 (each states 9 as current and names what version 8 did).
- `tests/skills/test_issue_orca_worktree.py` line 2354 (the new row that expects a script stamped 8 to be refused as stale).

The two guard scripts are byte-equal (`diff -q` prints nothing) and line 10 reads version 9.

## The eighth test file

The launch guard refuses a worker command that names `tests/cli/test_install_hooks.py`. The coordinator ran it in this checkout (messages msg_5a0eb15e8e6f and msg_d4065f0784e2, answering msg_b761e4aac14f):

`uv run --no-sync pytest tests/cli/test_install_hooks.py -q -p no:cacheprovider`

Last line, as reported by the coordinator: `56 passed, 1 warning in 30.69s`. The output was not captured by the worker.

## Test runs of the seven other files

- `./artifacts/t2-green-first.md`: first run, 5762 passed and 1 failed (a speed case on a 64 KB input over 3.5 s, at machine load 25 to 50).
- `./artifacts/t2-speed-rerun.md` and `./artifacts/t2-speed-rerun2.md`: reruns of the speed cases, one failure each, on two different inputs.
- `./artifacts/t2-speed-compare.md`: on both inputs the committed guard and the changed guard take the same time, so those failures follow the machine load.
- `./artifacts/t2-green.md`: the seven files again after the load fell, 5763 passed, exit 0.
