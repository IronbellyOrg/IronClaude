# A failure tells the user why

## In plain words

Background: Three results of the evaluation harness hide their cause today. When the user's settings file is corrupt, the check of the hooks prints "passed" and then stops the run without a reason. When an evaluation fails, its log is written into a temporary folder that is deleted right after, so nothing is left to read. And when the harness itself fails, only the name of the error class survives, not the message. This is part 5 of seven of issue 1763.
What each answer does: No answer needed.
Risks: A traceback (the list of code lines that led to an error) may contain private data; it stays in the local run folder and is not printed. Issue 924 plans edits to the same file `commands.py`, so the edits there are kept to two message functions and one argument.

Parent: issue 1763. Audit findings: C-0419, C-0434, C-0431. Estimated size: about 5 hours (an estimate, not measured).
Full requirements: `.dev/brainstorms/20261225-053020-issue-1763-eval-harness/merged-requirements.md`, "Deliverable 5". Interfaces: `.dev/issues/1763/design-spec.md`, section 2.5.

## What it delivers

1. C-0419: when the settings file cannot be read, `eval doctor` and `eval run` print FAILED with the reason. The check itself (`src/superclaude/cli/eval/coverage.py`, owned by issue 562) is not changed, only the two message functions in `src/superclaude/cli/eval/commands.py`.
2. C-0434: the runner (`src/superclaude/cli/eval/runner.py`) accepts an optional log path. The command passes the path it already allocates, `per-eval/<id>/logs.jsonl` in the run folder, so the log survives the removal of the temporary HOME on every ending (normal, error, timeout, interrupt). The summary row links the log.
3. C-0431: when a step of the harness fails, one `harness_failure` event with the step, the error class, the message and the traceback is written to that log.

Not included: failures raised before the runner starts keep only their class name.

## Acceptance checks

- With a corrupt settings file, both commands exit with code 2, print the parse error on stderr and never print "passed" for the hook check.
- After a run with a substitute executor, `per-eval/<id>/logs.jsonl` exists and is linked from the summary row, with and without `--keep-home`. The temporary HOME of a passed evaluation exists only with `--keep-home`.
- A failing step leaves its message and traceback in the log.
- `uv run pytest tests/cli/eval -q` and `make lint` pass. Only allowed files changed.
- The pull request has one line each for C-0419, C-0434 and C-0431 and says "Refs" with this sub-issue's number.

## Tests that fail before the change

| Test and file (under `tests/cli/eval/`) | It asserts | Why it fails today |
|---|---|---|
| `test_doctor_explains_corrupt_settings`, `test_coverage_gate_integration.py`, three corrupt forms (bytes that are not text; text that is not JSON; JSON whose top level is a list) | Exit code 2, no "passed" in the coverage line, the parse error on stderr | Prints "(passed)", then an empty list |
| `test_run_explains_corrupt_settings`, same file, same three forms | Exit code 2 and the parse error on stderr | The reason is never printed |
| `test_run_writes_and_links_the_log` (with and without `--keep-home`), `test_eval_run.py` | The log exists and the summary row links it in both runs; the HOME of a PASS exists only with `--keep-home` | No log file is written |
| `test_failure_event_has_message_and_traceback`, `test_runner_class.py` | An executor that raises `RuntimeError("spawn died")` gives one event with that message and a traceback | Only the class name survives |
| `test_timeout_log_is_written_with_a_real_home`, same file | The log at the given path holds `timeout_fired` | The path is cleared when the HOME is removed |

## Needs first

Part 1 (the same file `commands.py`, and the shared fixture `inject_executor`).

## Parallel or not

It may be built beside parts 2, 3, 4, 6 and 7 once part 1 is merged. It shares `commands.py` and `tests/cli/eval/test_eval_run.py` with part 1 only. It merges after parts 1, 2, 3, 4 and 7.

## Revision 1

- Replaces package: TASK-WF-plan05FailureRea-20261226-015223 (archived under .dev/tasks/archive/TASK-WF-plan05FailureRea-20261226-015223/)
- Review report: .dev/reflect/pre-plan05FailureRea-20261226020324/REPORT.md
- Fix map: ./artifacts/revision-log.md (diff: ./artifacts/plan.diff)

## Revision 2

- Replaces package: TASK-WF-plan05FailureRea-20261226-024729 (archived under .dev/tasks/archive/TASK-WF-plan05FailureRea-20261226-024729/)
- Review report: .dev/reflect/rereview2-plan05FailureRea-20261226/REPORT.md
- Fix map: ./artifacts/revision-log.md (diff: ./artifacts/plan.diff)
- route: medium
