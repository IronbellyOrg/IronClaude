---
schema: workflow-plan/1.2
source: ./source.md
strategy: systematic
depth: quick
slug: TASK-WF-plan04UniqueIdsJ-20261225-155325
version: "1"
priority: Medium
created_date: "2026-12-25"
---

# Evaluation ids are unique, and the totals of the XML report match its entries

Source: ./source.md
Goal: The suite loader of `superclaude eval` refuses a suite file in which two evaluations end up with the same id, with a message that names every repeated id, and the XML test report counts a timed-out evaluation under `errors`, so each total equals the number of its entries.

## Constraints

- Only these files change: `src/superclaude/cli/eval/loader.py`, `src/superclaude/cli/eval/run_report.py`, `tests/cli/eval/test_suite_loader.py`, `tests/cli/eval/test_run_report.py`. Evidence goes under `./artifacts/`.
- `src/superclaude/cli/eval/commands.py`, `src/superclaude/cli/eval/coverage.py`, `src/superclaude/cli/eval/reporter.py`, `src/superclaude/cli/eval/models.py` and every file under `src/superclaude/cli/eval/suites/` are not edited.
- The refusal uses the existing `SchemaError` class of `src/superclaude/cli/eval/loader.py`; no new exception class and no new exit code.
- No real evaluation run and no model call.
- The machine is busy: while building, run only the test files a task names (`uv run pytest <file> -q`). The full `uv run pytest tests/cli/eval -q`, `make lint` and `uv run ruff format --check src/ tests/` run once, before the commit.
- Use `uv` for every Python command.

## Phase 1: The loader refuses a repeated id

## Task 1: Make `SuiteLoader.load` in `src/superclaude/cli/eval/loader.py` raise `SchemaError` for a repeated id, before the capability checks and again after expansion

Audit finding C-0427. `SuiteLoader.load` checks the form of every written id (the loop over `raw_evals` that calls `validate_eval_id`), then calls `_check_capabilities` for every entry, then expands entries that have `parameterize` rows into `<id>.1`, `<id>.2` and so on with `_expand_entry`. Nothing compares the ids with each other, so a suite with the same id twice loads, both evaluations write to the same folder and `--eval <id>` picks only one.

First add two tests to `tests/cli/eval/test_suite_loader.py`, run the file and save the output. The file already has the stub `_RecordingResolver` (it records every `resolve` call in `.calls`) and the pattern of replacing `superclaude.cli.eval.loader._validate_manifest_dict` with `unittest.mock.patch` so that `SuiteLoader(...).load("/dev/null")` reads a dictionary written in the test (see `test_load_rejects_unsafe_id_before_capability_resolver_runs`).

- `test_load_rejects_duplicate_ids`, one test with five cases (F6) through `pytest.mark.parametrize`. Each case is a list of `evals` entries, the id or ids (F6) the message must name, and whether the written ids themselves repeat. Every entry has `"requires": ["cap.x"]` so a capability check would be recorded if it ran. The cases: (a) two entries with id `E1`, names `E1`, written ids repeat; (b) an entry `E2` without rows beside an entry `E2` with two `parameterize` rows, names `E2`, written ids repeat; (c) an entry with the written id `E2.1` beside an entry `E2` with two `parameterize` rows, names `E2.1`, written ids do not repeat; (d) two entries `E2`, each with `parameterize` rows, names `E2`, written ids repeat; (e) (F6) entries with the ids `E3`, `E1`, `E1`, `E3` in that order, names `E3` then `E1`, written ids repeat. The test asserts that `load` raises `SchemaError`, that the exception's `violations` hold exactly one pair whose path is `$.evals` and whose message contains each expected id in quotes as `repr` writes it (for example `'E2.1'`), in the order the case names them (F6), and, for the cases whose written ids repeat, that the resolver's `.calls` list is empty.
- `test_every_shipped_suite_loads`: for every `*.yaml` file in the folder of the package `superclaude.cli.eval.suites` (take the folder from `SCHEMA_PATH.parent`, imported from `superclaude.cli.eval.suites`), `SuiteLoader().load(path)` returns without an exception and the expanded ids of the result are all different. It asserts that the folder holds at least one such file, so the test cannot pass on an empty list.

Then change `load`: right after the loop that calls `validate_eval_id` on the written ids and before the loop that calls `_check_capabilities`, collect the ids that occur more than once among the written ids; if there are any, raise `SchemaError(manifest_path, ...)` with one `_Violation` whose `path` is `$.evals` and whose message names every repeated id (each written with `repr`, in the order of first appearance, separated by commas) and says that the id is written more than once. After the expansion loop and before the `ParsedSuite` is built, do the same over the ids of the expanded `EvalSpec` list, with a message that says the ids are equal after expansion. Use one small private helper in the module for "ids that occur more than once, in order of first appearance" so the two checks share it. Update the numbered gate list in the `SuiteLoader` class docstring, the comments in `load` and the `Raises:` entry for `SchemaError` in the `load` docstring so they describe the two new checks. `_expand_entry`, `_check_capabilities`, `validate_manifest` and `validate_eval_id` are not edited.

Acceptance criteria:
- `./artifacts/t1-red.log` holds the output of `uv run pytest tests/cli/eval/test_suite_loader.py -q` taken after adding the two tests and before changing `load`; it shows the five cases (F6) of `test_load_rejects_duplicate_ids` failing and `test_every_shipped_suite_loads` passing.
- `./artifacts/t1-green.log` holds the output of the same command after the change, with every test in the file passing.
- A suite whose written ids repeat is refused before any call to the capability resolver; a suite whose ids are equal only after expansion (case c) is refused after expansion. Both refusals are a `SchemaError` with the path `$.evals` and a message that names every repeated id.
- `SchemaError` stays a member of the tuple `SuiteLoaderError`, which `src/superclaude/cli/eval/commands.py` already turns into exit code 2 in `eval run`, `eval list` and `eval describe`; `commands.py` is not edited and the existing test `test_schema_error_maps_to_exit_code_two` passes without an edit.
- `./artifacts/t1-callers.log` holds the output of `uv run pytest tests/cli/eval/test_schema_id_rejection.py tests/cli/eval/test_path_traversal.py -q`, the two other test files that call `SuiteLoader.load`, with every test passing.
- Start state: none, launch path unchanged: src/superclaude/cli/eval/commands.py:1780

## Phase 2: The XML report's totals match its entries

## Task 2: Count TIMEOUT under `errors` in `render_junit_xml` in `src/superclaude/cli/eval/run_report.py`, and write the pull request notes

Depends on: Task 1

Audit finding C-0520. `render_junit_xml` writes a TIMEOUT row as an `<error>` entry (its own docstring says so), but the `failures` attribute of `<testsuite>` is `totals.failed + totals.timeout` and the `errors` attribute is `totals.errored + totals.interrupted`. With one FAIL and one TIMEOUT row the report says `failures="2"` and holds one `<failure>` entry.

First add `test_junit_totals_match_the_entries` to `tests/cli/eval/test_run_report.py`, run only this test and save the failing output. The file already has the helpers `_pass_outcome`, `_fail_outcome`, `_skipped_outcome` and `_summary` (which fills `RunTotals` from the statuses of the rows). The test builds one row for each of PASS, FAIL, ERRORED, TIMEOUT, INTERRUPTED and SKIPPED (the ERRORED, TIMEOUT and INTERRUPTED rows as `EvalOutcome(eval_id=..., title=..., status=..., duration_sec=1.0)`), renders the summary with `render_junit_xml`, parses it with `xml.etree.ElementTree`, and asserts: the `tests` attribute equals the number of `<testcase>` elements (6); the `failures` attribute equals the number of `testcase/failure` elements (1); the `errors` attribute equals the number of `testcase/error` elements (3); the `skipped` attribute equals the number of `testcase/skipped` elements (1).

Then change the two attribute lines in `render_junit_xml`: `failures` becomes `totals.failed`, `errors` becomes `totals.errored + totals.interrupted + totals.timeout`. Change nothing else in the function; its docstring already describes the entries correctly.

Write `./artifacts/pr-notes.md` for the pull request text. It holds one line for each of the audit findings C-0427 and C-0520 saying what changed, the lines `Refs IronbellyOrg/IronClaude#1831` and `Refs IronbellyOrg/IronClaude#1763`, and one line saying that a private suite file that repeats an id now stops loading with exit code 2.

Acceptance criteria:
- `./artifacts/t2-red.log` holds the output of `uv run pytest tests/cli/eval/test_run_report.py -q -k test_junit_totals_match_the_entries` taken before the change, showing the test failing on the `failures` total.
- `./artifacts/t2-green.log` holds the output of `uv run pytest tests/cli/eval/test_run_report.py tests/cli/eval/test_reporter.py tests/cli/eval/test_reporter_contract.py -q` after the change, with every test passing. These are the three test files that call `render_junit_xml`; the existing tests `test_junit_testsuite_attributes_reflect_counts` and `test_to_junit_matches_module_renderer` pass without an edit.
- `src/superclaude/cli/eval/reporter.py`, whose method `to_junit` calls `render_junit_xml`, is not edited.
- `./artifacts/pr-notes.md` exists and holds the two finding lines, the two `Refs` lines and the line about a private suite file.
- Before the commit, `uv run pytest tests/cli/eval -q`, `make lint` and `uv run ruff format --check src/ tests/` pass, and `git status --porcelain --untracked-files=all` lists, outside `.dev/`, only the four files under Constraints. If the full run or `make lint` fails only in files outside those four, edit nothing, record the failure in `./artifacts/pr-notes.md` and stop for the coordinator.
