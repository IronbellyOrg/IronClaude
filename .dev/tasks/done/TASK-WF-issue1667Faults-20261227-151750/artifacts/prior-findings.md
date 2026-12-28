review: 2 of 4

## In plain words

Background: second review of the repaired plan for part 05 of issue 1667 (four deliberately planted faults in a private copy of the workflow, plus a command that checks whether ordinary tests and lint notice them).
What each answer does: No answer needed.
Risks: one new test is weaker than the rule it is meant to check; this does not block the plan.

| Status | Result |
|---|---|
| DONE | Both earlier blocking findings are resolved. Verdict: **PASS**, with one new medium note. |
| NEXT | The plan can proceed. The medium note below is optional to repair. |

Candidate: `/home/coder/workspaces/worktrees/IronClaude/issue-1667/.dev/tasks/to-do/TASK-WF-issue1667Faults-20261227-151441/TASK-WF-issue1667Faults-20261227-151441.md`
Baseline: `/home/coder/workspaces/worktrees/IronClaude/issue-1667/.dev/tasks/archive/TASK-WF-issue1667Faults-20261227-151000/TASK-WF-issue1667Faults-20261227-151000.md`
Prior report: `/home/coder/workspaces/worktrees/IronClaude/issue-1667/.dev/reflect/pre-issue1667Faults-20261227151500/REPORT.md`

I did not compute the file fingerprints (sha256), because I was told to run nothing.

## Evidence block (from the supplied `diff -w`)

### BEFORE (baseline)

```
< slug: TASK-WF-issue1667Faults-20261227-151000
< - A stand-in run of J1 with F1's patch leaves no prompt, argument or environment name of a step that holds the fault's folder path or `fault.patch`, and no file of the job folder holds that path.
< Add `baseline.py` and the action `baseline` of `run.py` with `--test-command` (default `make test`), `--lint-command` (default `make lint`), `--replay-command` (default `uv run --extra dev pytest`) and `--workflow-commit`. It first checks that all four patches apply to the commit, and stops before any command if one does not. It then makes five local clones under `/tmp` at that commit (none, F1 to F4), applies one patch in four of them, runs both commands in each and removes the clones. A failing test is a line `FAILED <id>` of the test output. A fault is noticed by the tests only when an id fails with the patch, not without it, and fails again when the replay command runs that id alone; a test command that fails with no such line counts only if it passed without the patch and fails a second time. Lint notices only when it passes without the patch and fails with it. It writes one JSON record under `runs/` and prints it.
< - With made-up commands over a made-up repository: a patch that does not apply stops the run with a non-zero exit before any command; a test that also fails without the patch is not noticed; a failure that does not repeat on replay is not noticed; a repeating new failure is noticed; a new lint failure is noticed.
```

### AFTER (candidate)

```
> slug: TASK-WF-issue1667Faults-20261227-151441
> - A stand-in run of J1 with F1's patch leaves no prompt, argument, environment name or environment value of a step that holds the fault's folder path or `fault.patch`, and no file of the job folder holds that path. The test reads each step's values from what `JobSession.build_env` returns, through a `monkeypatch` wrapper; `standin/` is unchanged (review finding F1).
> Add `baseline.py` and the action `baseline` of `run.py` with `--test-command` (default `make test`), `--lint-command` (default `make lint`), `--replay-command` (default `uv run --extra dev pytest`) and `--workflow-commit`. It first checks that all four patches apply to the commit, and stops before any command if one does not. It then makes five local clones under `/tmp` at that commit (none, F1 to F4), applies one patch in four of them, runs both commands in each and removes the clones. A failing test is a line `FAILED <id>` of the test output. A fault is noticed by the tests only when an id fails with the patch, not without it, fails again when the replay command runs that id alone, and passes when that command runs it alone in the unpatched clone (review finding F3); a test command that fails with no such line counts only if it passed without the patch and fails a second time. Lint notices only when it passes without the patch and fails with it. It writes one JSON record under `runs/` and prints it.
> - With made-up commands over a made-up repository: a patch that does not apply stops the run with a non-zero exit before any command; a test that also fails without the patch is not noticed; a failure that does not repeat on replay is not noticed; a repeating new failure is noticed; a new lint failure is noticed; after a clean test run that ran past its time limit with no `FAILED` line, an id that does not pass on replay without the patch is not noticed (review finding F3).
```

I read both files, and these are the only changed lines.

## Prior blocking findings

**F1 (the check covered environment variable names only): resolved.** Candidate line 49 now covers values too, and the stated method works against the code:

- `JobSession.build_env` (`.dev/eval-workspaces/exp-autonomy-suite/run.py:167-171`) returns the whole environment the session is started with. `ClaudeProcess.start` calls it at `src/superclaude/cli/pipeline/process.py:210`.
- A test that runs the job in its own process can replace that method with `monkeypatch`, call the original and keep each returned set of values. Nothing in `standin/` needs to change.
- Prompts and arguments are already logged by the stand-in (`standin/claude:135`).
- The job folder is deleted when the run ends. A test can inspect its files first by wrapping `sandbox.remove`, as `tests/test_known_good.py:31-40` already does.
- The switch that skips installing the workflow copy (`conftest.py:15-20`) applies only to tests that ask for it, so this test can apply the real patch.

**F3 (a cut-off clean run made unrelated failures count as noticed): resolved.** Candidate line 58 now requires each failing test to pass when run alone in the unpatched clone. This covers both a timeout and an early abort. The runner is new code and already has the unpatched clone, so this can be built by replaying before the clones are removed.

## New finding

**F11, Medium: the new test can pass even if the unpatched replay is never built.**

- Candidate line 64 says a command that runs past its time limit "counts as not noticed". A runner could therefore mark every fault as not noticed whenever the clean run times out, and skip the unpatched replay entirely. That runner passes the new case on line 61.
- It would still wrongly count unrelated failures when the clean run crashes early without timing out.
- An implementer who follows line 58 builds the replay, so this does not block.
- Fix: in that test case, make the clean run exit early with an error and no `FAILED` line instead of timing out.

## Follow-up candidates

- F11 above.

The earlier non-blocking findings sit on unchanged lines, and I did not recheck them.

## Verdict

verdict: PASS
scoped PASS: changed lines + prior blockers; 1 critical or major finding(s) deferred, demoted or withdrawn

Covered: the three changed plan lines (the name line aside), both earlier blocking findings, and the code they depend on (`run.py`, `sandbox.py`, `conftest.py`, the stand-in, one existing test and the base session class). I ran no tests or commands and started no agent.

## Findings block

```findings-v1
{"prior": "F1", "status": "resolved"}
{"prior": "F3", "status": "resolved"}
{"id": "F11", "severity": "MAJOR", "blocking": false, "category": "unpassable-check", "anchor": "after a clean test run that ran past its time limit with no `FAILED` line, an id that does not pass on replay without the patch is not noticed", "refs": ["plan:58", "plan:64"], "claim": "origin=changed. Medium: a runner that discards every result after a timed-out clean run passes this case without ever replaying in the unpatched clone."}
```

END REVIEW
