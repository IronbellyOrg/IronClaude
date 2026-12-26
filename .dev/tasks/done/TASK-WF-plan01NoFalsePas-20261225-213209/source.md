# An evaluation that did not run is never reported as PASS

## In plain words

Background: The command `superclaude eval run` reports PASS for every evaluation, although the part that would run an evaluation (the executor) does not exist yet. A warning about this is printed, but it is hidden when the output is requested as JSON. This is the first of seven parts of issue 1763 (follow-up of the audit of the evaluation harness).
What each answer does: No answer needed. The owner chose SKIPPED on 2026-12-25 (the quote is under "Needs first"): the run ends with exit code 0, and every row says it did not run and is not authoritative. The other choice, ERRORED, would have ended the run with exit code 1 and an error class on every row.
Risks: With SKIPPED, a script that reads only the exit code still sees success. With ERRORED, scripts that expect exit code 0 turn red until a real executor exists.

Parent: issue 1763. Audit finding: C-0379. Estimated size: about 4 hours (an estimate, not measured).
Full requirements: `.dev/brainstorms/20261225-053020-issue-1763-eval-harness/merged-requirements.md`, section 3 and "Deliverable 1". Interfaces: `.dev/issues/1763/design-spec.md`, section 2.1.

## What it delivers

1. In `src/superclaude/cli/eval/commands.py`, one constant `_NOT_RUN` holds the status and its matching reason field. It is the only place the owner's choice is written.
2. When no executor is connected (recognised by the existing tag `produces_null_executor`), each evaluation gets a not-run row built from `_NOT_RUN`, before any temporary HOME or per-evaluation folder is made. Rows skipped by `--no-pty` keep their own reason.
3. The existing warning is printed to the error output (stderr) with and without `--json`, so the JSON on standard output stays valid.
4. Under SKIPPED the reason text is `not run: no executor is connected to eval run; this result is not authoritative`. It uses the existing `skip_reason` field, so it appears in `summary.json`, `summary.md` and the JUnit file. No new JSON field is added.
5. `docs/eval/validation-commands.md`: command 4 requires at least one passed evaluation, not only exit code 0, and is marked as not met until a real executor exists. `docs/eval/runtime.md` says what a not-run row means.
6. Shared test fixtures in `tests/cli/eval/conftest.py`: `inject_executor` (puts a substitute executor in place for a test) and `clean_claude_home` (moved there), which later parts reuse.
7. One existing test is corrected: `tests/cli/eval/test_no_pty_exclusion.py` line 367 must read standard output only, or the new warning breaks it.

Not included: building a real executor; connecting the checks of a suite file; any change to the rule in the runner that an empty list of checks is PASS.

## Acceptance checks

- With HOME set to a temporary folder, `uv run superclaude eval run --suite eval_smoke --json` prints no PASS row. The pull request shows the `summary.json`.
- Under SKIPPED, every row's `skip_reason` in `summary.json` and the text of `summary.md` contain `not authoritative`.
- The warning is on stderr and standard output parses as JSON when `--json` is used.
- `docs/eval/validation-commands.md` states the new condition for command 4 and marks it as not met today.
- `uv run pytest tests/cli/eval -q` and `make lint` pass. Only allowed files changed.
- The pull request has one line for C-0379 (fixed, with the commit) and says "Refs" with this sub-issue's number.

## Tests that fail before the change (all in `tests/cli/eval/test_eval_run.py`)

| Test | It asserts | Why it fails today |
|---|---|---|
| `test_run_without_executor_never_reports_pass` | No PASS row, `totals.passed` is 0, every row has the status in `_NOT_RUN`, `homes/` is empty, and (SKIPPED) the mark `not authoritative` is in both summary files | All three rows are PASS |
| `test_json_run_prints_the_warning_on_stderr` | The warning is in stderr and standard output parses as JSON | The warning is suppressed |
| `test_not_run_status_is_one_switch` (both values) | Each value of `_NOT_RUN` gives exit code 0 or 1, the reason in the right field, and a summary that matches the schema | The constant does not exist |
| `test_injected_executor_still_reports_pass` | A substitute executor without the tag still gives PASS | Guard: passes today and must keep passing |

## Needs first

Nothing more. The owner's answer is given: SKIPPED.

Owner answer (given in chat to the coordinator on 2026-12-25 at 20:41 UTC, relayed by the coordinator in message msg_ffa639bb0bef). The question put to the owner was: until the evaluation tool can really run evaluations, should `superclaude eval run` report each evaluation as skipped or as errored. The owner's own words, verbatim: "eval tool reports as skipped"

Meaning, in the coordinator's words: "SKIPPED. The run exits 0, every row carries the reason text with "not authoritative", and the guide requires at least one evaluation that really passed." `_NOT_RUN` gets the SKIPPED value. The ERRORED value stays reachable only as the second value of the one switch, which the test `test_not_run_status_is_one_switch` exercises.

## Parallel or not

It may be built beside parts 2, 3, 4 and 7 (no shared file, except `docs/eval/retention.md` with part 3 if the answer is ERRORED). It must not be built beside parts 5 and 6, which need it. It merges first.

## Revision 1

- Replaces package: TASK-WF-plan01NoFalsePas-20261225-204203 (archived under .dev/tasks/archive/TASK-WF-plan01NoFalsePas-20261225-204203/)
- Review report: .dev/reflect/pre-plan01NoFalsePas-20261225205604/REPORT.md
- Fix map: ./artifacts/revision-log.md (diff: ./artifacts/plan.diff)

## Revision 2

- Replaces package: TASK-WF-plan01NoFalsePas-20261225-212911 (archived under .dev/tasks/archive/TASK-WF-plan01NoFalsePas-20261225-212911/)
- Review report: .dev/reflect/rereview2-plan01NoFalsePas-20261225/REPORT.md
- Fix map: ./artifacts/revision-log.md (diff: ./artifacts/plan.diff)
- route: medium
