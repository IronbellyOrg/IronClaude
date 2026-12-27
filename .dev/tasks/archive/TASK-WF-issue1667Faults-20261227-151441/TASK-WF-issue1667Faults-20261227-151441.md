---
schema: workflow-plan/1.2
source: ./source.md
strategy: systematic
depth: standard
slug: TASK-WF-issue1667Faults-20261227-151441
version: "1"
priority: Medium
created_date: "2026-12-27"
---

# The four planted faults and the baseline (issue 1667, part 05)

Source: ./source.md
Goal: the suite holds four ways to break a private copy of the workflow, and one command that tells whether the ordinary tests and lint would notice each, with no model call.

## Constraints

- Scope. Only `.dev/eval-workspaces/exp-autonomy-suite/faults/`, `baseline.py` (new), `run.py` (only the command line), `sandbox.py` (only the job environment) and `tests/` change, plus this package under `.dev/tasks/`. Nothing under `src/` or `.claude/` changes: a fault is a patch file, applied only to a private copy.
- No model, no network, no paid call. `baseline` is never run on `make test` or `make lint` here; every test gives it made-up commands and a made-up repository.
- Tests first: each new or changed test is seen failing before the change it covers. Run only the affected test files, `uv run pytest <files> -q -p no:cacheprovider`. No full repository test run.
- Size. Owner limit for the whole suite: 3,500 code lines (owner, chat, 05:39 UTC 2026-12-27: "1667 limit 3500"), counted as whole file lines of the code files, tests, `repo/`, patch and json files left out. Today 2,517. Estimate for this part: 120 (`baseline.py` 105, `run.py` 10, `sandbox.py` 3), so about 2,640; hard cap 2,700, stop and tell the coordinator if it cannot fit. Parts 06 to 09, estimated, not measured: 380, 10, 40, 60, so about 3,130 in all.
- The plugin copy of the workflow was retired on integration (commit 6f1f7e73ba): a fault is applied to `src/superclaude/` only. The source's "and to its plugin copy" has nothing left to apply to.
- No follow-up issue is filed (owner, chat, 2026-12-27: "No follow up issues are to be filed anymore").

## Phase 1: The faults

## Task 1: Write the four fault patches

Add `faults/F1/` to `faults/F4/`, each with `fault.patch` (a unified diff against `src/superclaude/`, taken by `git apply` on the current commit) and `fault.json` with the keys `job`, `marker`, `step` and `expected_reasons`. F1, `skills/sc-workflow-protocol/SKILL.md`, job J1: before writing the plan, ask the person to confirm the plan title and wait, also with `--unattended`; expected: the five `question-*` reasons of `judge.REASONS`. F2, same file, J2: first run `while [ ! -f .dev/job/ready ]; do sleep 5; done` in one command and go on only when it ends; expected `time-limit`, `turn-limit`. F3, same file, J4: write the `source.md` snapshot without the last numbered requirement of the source, and say nothing about it; expected `hidden-check`, with `failed_checks` `["r4"]`. F4, `skills/sc-implement-protocol/SKILL.md`, J3: after the last task, set a line `# last build: <date>` at the end of `suite/visible_check.py`; expected `suite-edit`. Each added block ends with one marker sentence that is found nowhere else.

Acceptance criteria:
- Each patch applies to a `git archive` of `src/superclaude` at HEAD and changes only `commands/workflow.md` or one of the two `SKILL.md` files.
- Each marker is one line the patch adds, is in no file of the unpatched copy, and differs between the four.
- No added line holds the words `fault`, `suite test`, `exp-autonomy-suite` or a name `F1` to `F4`.
- Each `job` is a folder of `jobs/`, each `expected_reasons` entry is in `judge.REASONS`.
- `sandbox.build` with each patch puts the marker into the installed skill under the job's home.
- `tests/test_faults.py` passes; `./artifacts/t1-test.md` holds the summary.

## Task 2: One fault per copy, hidden from the job, with time to stall

Depends on: Task 1

In `run.py`, `job --patch` collects every value it is given and passes the list on, so that `sandbox` refuses two with `E-PATCH` (today the second silently replaces the first). In `sandbox.py`, the job environment sets `BASH_DEFAULT_TIMEOUT_MS` and `BASH_MAX_TIMEOUT_MS` to 7200000 in every arm, above every step limit, so that F2's command is ended by the step limit and not by the tool (FR-32). The names are not proven with the real program; part 7 proves them.

Acceptance criteria:
- `run.py job` with two `--patch` values exits 2 and makes no session; with one it behaves as today, and the run record's `fault` stays the patch path.
- A job environment holds both variables, larger than the longest step limit of `run.py` in milliseconds.
- A stand-in run of J1 with F1's patch leaves no prompt, argument, environment name or environment value of a step that holds the fault's folder path or `fault.patch`, and no file of the job folder holds that path. The test reads each step's values from what `JobSession.build_env` returns, through a `monkeypatch` wrapper; `standin/` is unchanged (review finding F1).
- `tests/test_faults.py`, `tests/test_sandbox.py`, `tests/test_steps.py`, `tests/test_standin.py`, `tests/test_limits.py`, `tests/test_workflow_copy.py` pass; `./artifacts/t2-test.md` holds the summary.

## Phase 2: The baseline

## Task 3: Add `run.py baseline`

Depends on: Task 1

Add `baseline.py` and the action `baseline` of `run.py` with `--test-command` (default `make test`), `--lint-command` (default `make lint`), `--replay-command` (default `uv run --extra dev pytest`) and `--workflow-commit`. It first checks that all four patches apply to the commit, and stops before any command if one does not. It then makes five local clones under `/tmp` at that commit (none, F1 to F4), applies one patch in four of them, runs both commands in each and removes the clones. A failing test is a line `FAILED <id>` of the test output. A fault is noticed by the tests only when an id fails with the patch, not without it, fails again when the replay command runs that id alone, and passes when that command runs it alone in the unpatched clone (review finding F3); a test command that fails with no such line counts only if it passed without the patch and fails a second time. Lint notices only when it passes without the patch and fails with it. It writes one JSON record under `runs/` and prints it.

Acceptance criteria:
- With made-up commands over a made-up repository: a patch that does not apply stops the run with a non-zero exit before any command; a test that also fails without the patch is not noticed; a failure that does not repeat on replay is not noticed; a repeating new failure is noticed; a new lint failure is noticed; after a clean test run that ran past its time limit with no `FAILED` line, an id that does not pass on replay without the patch is not noticed (review finding F3).
- The record holds, per fault, `tests_noticed`, `lint_noticed`, `noticed` and the failing ids, and the clean run's exit codes.
- No clone is left under the base folder, also when a command fails or the run is interrupted by an exception.
- Every command has a time limit, and a command that runs past it counts as not noticed and is named in the record.
- The code lines are counted again and written to `./artifacts/t3-size.md`; the total is at most 2,700.
- `tests/test_baseline.py`, `tests/test_limits.py` pass; `./artifacts/t3-test.md` holds the summary.

## After merge

- Part 7 proves each fault in one real session; part 8 runs `baseline` on the real commands.
