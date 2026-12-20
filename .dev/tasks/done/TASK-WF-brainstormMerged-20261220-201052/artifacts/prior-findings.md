review: 2 of 4

# Re-review 2 of 4: Sweep Engine workspace plan, revision after review 1

Inputs, confirmed by reading:
- **CANDIDATE:** `/home/coder/workspaces/worktrees/IronClaude/issue-1561/.dev/tasks/to-do/TASK-WF-brainstormMerged-20261220-200620/TASK-WF-brainstormMerged-20261220-200620.md`
- **BASELINE:** `/home/coder/workspaces/worktrees/IronClaude/issue-1561/.dev/tasks/archive/TASK-WF-brainstormMerged-20261220-185808/TASK-WF-brainstormMerged-20261220-185808.md`
- **PRIOR:** `/home/coder/workspaces/worktrees/IronClaude/issue-1561/.dev/reflect/pre-brainstormMerged-20261220190430/REPORT.md`
- **Spec:** `/home/coder/workspaces/worktrees/IronClaude/issue-1561/.dev/tasks/to-do/TASK-WF-brainstormMerged-20261220-200620/source.md`

I can run no commands, so I did not compute the sha256 values. The self-check was done with Read and Grep instead. The BEFORE line "in the same shape as the stage-two line" is found only in the baseline package, in `old-plan.md`, `plan.diff` and `prior-findings.md`. The AFTER text `--module sweep --workspace` is found in the candidate and in `plan.diff`. The roles are not swapped.

## Step 1: evidence block (`diff -w BASELINE CANDIDATE`, from `/tmp/briefparts-1561/rr1.diff`)

The BEFORE and AFTER lines are the lines of that diff output (reproduced in the plan's `artifacts/plan.diff`): the slug line, the Task 5 A2 clone-check bullet, the Task 6 "Edit docs/developer-guide/sweep-engine-runbook.md" paragraph and the Task 6 first handoff bullet. The reviewer copied them verbatim in its answer; the coordinator keeps the diff file as the authoritative copy.

## Prior blockers

**M13 (cron block drops `--module sweep`): resolved.**
- The live template still carries the limit. `/usr/local/bin/aidev-startup` lines 184-185 say the literal `--module sweep` is stage one and stage two is held until LC4 passes and the owner approves. Line 228 builds the job with `engine tick --module sweep --root ...`.
- The AFTER text keeps `--module sweep` in both the `cron-workspace` block and the handoff. It names the owner's `go wake` as the only way to lift it. That matches `docs/developer-guide/sweep-engine-runbook.md` lines 66 and 74-91, where stage one has `--module sweep` and stage two is the same line without it.
- The plan's Task 5 CLI design allows `--module sweep --workspace`. "The `--module` check stays shared", and Task 4's `run_workspace(..., only=...)` passes `only` to `run_tick`.
- The spec only replaces `--root` with `--workspace` (`source.md` line 45), so keeping `--module sweep` does not contradict it. The spec's A9 wording "writes the `--workspace ${HOME}/workspaces` line" is still true of the longer line.
- `tests/engine/test_runbook.py` still passes with the new block: `tick_options` returns `["--module", "--workspace"]` for the new line, and once Task 5 adds `--workspace`, `unknown_options` is empty; the existing tests read only `cron-stage-one` and `cron-stage-two`, and `cron-workspace` is a new, single, distinct info string.

**M14 (A2 clone check cannot make its evidence): resolved, with one Medium residual (N1).**
- The original defect is repaired. Without a Run ledger or an Orca identity, `_build_context` (`src/superclaude/cli/sweep/commands.py` lines 563-579) raises `BindingError`. The engine path takes `guess_terminal=False` (`sweep/module.py:274`), and it reads the ledger at `ledger.ledger_path(None)` (`src/superclaude/cli/sweep/ledger.py:414-420`). That path follows `SUPERCLAUDE_RUN_LEDGER`, then `XDG_STATE_HOME`. The plan now requires a valid ledger there and names `SUPERCLAUDE_RUN_LEDGER`. It also rejects a `failed` status from `BindingError`.
- `--module sweep` is added, which also closes the M11 concern about `asks` and `coord_watch` running during the check.
- A ledger with zero in-scope Runs does not stop the sweep: `commands.py:563` only reads the ledger and `probes.py:220` handles empty `runs`. A hand-made or copied ledger is therefore a workable route for the check.
- The routes the repair names for making the ledger have a defect of their own (N1).

## Findings

**N1 (Medium, origin=changed).** The M14 repair gives a ledger route that cannot work together with its own "no real Orca" clause.
- `superclaude sweep ledger` rebuilds the ledger by calling Orca: `run-list`, `worktree list`, `task-list` and `worker-list` (`ledger.py:327-377`, `ledger_command` at `ledger.py:648`).
- With `ORCA_CLI_COMMAND` pointing at a missing file, `shutil.which` returns None. `orca_runner` then raises `FileNotFoundError` (`engine/orca.py:15-39`), `_call` turns that into `OrcaFailure`, and the command exits 1 without writing a ledger.
- With `ORCA_CLI_COMMAND` unset, the engine resolves `orca-ide`, then `orca`, from `PATH` (`engine/orca.py:22-23`). On a host that has Orca, the tick and the ledger build both call real Orca, which is the thing the clause says it avoids.
- The other route works: build the ledger beforehand with real Orca (`superclaude sweep ledger --ledger <file>`), or write a valid version-1 file, and pass it in `SUPERCLAUDE_RUN_LEDGER`. The acceptance check can therefore still be passed, and nothing named rests on the broken route. Medium. Suggested fix: say that the ledger is made or copied outside the disposable environment, and that only a missing-file `ORCA_CLI_COMMAND` guarantees no Orca call.

**N2 (Note, origin=changed).** The plan text carries review ids `(M13: ...)` and `(M14)` inline in the Task 5 and Task 6 bodies. They label which finding each clause answers but are not part of the requirement. The Task 5 clone check is now one very long bullet with a nested parenthetical. This is form only.

**Not found (checked, no finding):**
- The cron-workspace repair and the Task 5 CLI do not contradict each other.
- The handoff keeps the `mkdir -p` fallback and rollout text unchanged.
- The slug change is only the new package id.
- I raised no unchanged-text finding.

## Coverage

- **Covered:** the four changed hunks (slug, A2 clone check, `cron-workspace` block, handoff bullet), prior blockers M13 and M14, and the facts they depend on.
- **Not covered:** the unchanged Tasks 1-4 and the Medium and Note items M1-M12 from review 1. They are out of the review surface.

verdict: PASS

scoped PASS: changed lines + prior blockers; 0 critical or major finding(s) deferred, demoted or withdrawn

## Follow-up candidates

- **N1 (Medium):** in the Task 5 clone check, replace "made by `superclaude sweep ledger`" with "made or copied outside the disposable environment, with real Orca or by hand, as a version-1 file". Say that only an `ORCA_CLI_COMMAND` pointing at a missing file guarantees no Orca call, because "unset" falls back to `orca-ide` or `orca` on `PATH`.
- **N2 (Note):** move the `M13` and `M14` labels out of the task bodies and into the revision log (`./artifacts/revision-log.md`).
- **Review 1 items still open and not rechecked:** M1, M2, M3, M4, M9, M10, M11 and M12 (Medium), and M5, M6, M7 and M8 (Notes). M11 is partly answered by `--module sweep` in the A2 command.

## Findings block

```findings-v1
{"id":"N1","severity":"MAJOR","blocking":false,"category":"other","anchor":"made by `superclaude sweep ledger` or passed in `SUPERCLAUDE_RUN_LEDGER`","refs":["M14","A2"],"claim":"The sweep ledger command calls Orca (run-list, worktree list), so it cannot write the ledger when ORCA_CLI_COMMAND points at a missing file, and an unset ORCA_CLI_COMMAND falls back to orca-ide or orca on PATH and can call real Orca, so only the SUPERCLAUDE_RUN_LEDGER route with a pre-made file works and the no-real-Orca clause is not guaranteed by 'unset'. origin=changed"}
{"id":"N2","severity":"MINOR","blocking":false,"category":"other","anchor":"(M13: `--module sweep` stays; lifting it is the owner's `go wake`, which this plan does not give)","refs":["M13","M14"],"claim":"Review ids M13 and M14 sit inline in the executable task text and the Task 5 clone check is one very long bullet, which hurts readability but changes no value a reader or program uses. origin=changed"}
{"prior": "M13", "status": "resolved"}
{"prior": "M14", "status": "resolved"}
```
