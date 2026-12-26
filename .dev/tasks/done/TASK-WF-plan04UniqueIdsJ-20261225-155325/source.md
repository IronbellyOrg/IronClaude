# Evaluation ids are unique, and the totals of the XML report match its entries

## In plain words

Background: A suite file lists evaluations, each with an id. Today the loader accepts the same id twice. Two evaluations then write to the same folder, and `--eval E2` silently runs only one of them. Separately, the XML test report (JUnit format) counts an evaluation that timed out under "failures" but writes it as an "error" entry, so the totals do not match the entries. This is part 4 of seven of issue 1763.
What each answer does: No answer needed.
Risks: A private suite file that repeats an id stops loading (exit code 2), also in `eval list`. No suite shipped with the tool repeats an id today.

Parent: issue 1763. Audit findings: C-0427, C-0520. Estimated size: about 2 hours (an estimate, not measured).
Full requirements: `.dev/brainstorms/20261225-053020-issue-1763-eval-harness/merged-requirements.md`, "Deliverable 4". Interfaces: `.dev/issues/1763/design-spec.md`, section 2.4.

## What it delivers

1. `src/superclaude/cli/eval/loader.py` checks ids twice and raises the existing `SchemaError` (path `$.evals`) with a message that names every repeated id: the ids as written, before the capability checks, and the ids after expansion (an entry with parameter rows expands to `E2.1`, `E2.2` and so on).
2. `render_junit_xml` in `src/superclaude/cli/eval/run_report.py` counts TIMEOUT under `errors`, not under `failures`.

## Acceptance checks

- A suite with a repeated id is refused with exit code 2 and a message that names the id.
- Every suite file under `src/superclaude/cli/eval/suites/` still loads.
- For one row of each status, each total of the XML report equals the number of matching entries.
- `uv run pytest tests/cli/eval -q` and `make lint` pass. Only allowed files changed.
- The pull request has one line each for C-0427 and C-0520 and says "Refs" with this sub-issue's number.

## Tests that fail before the change

| Test and file (under `tests/cli/eval/`) | It asserts | Why it fails today |
|---|---|---|
| `test_load_rejects_duplicate_ids`, `test_suite_loader.py`, four cases: a repeated fixed id; a plain id beside the same id with parameter rows; a written id that equals an expanded one; two entries with parameter rows and the same base | `SchemaError` that names the id. Where the written ids themselves repeat (every case except the third), no capability check ran before the refusal | The suite loads |
| `test_every_shipped_suite_loads`, same file | All shipped suite files load | Guard: passes today and must keep passing |
| `test_junit_totals_match_the_entries`, `test_run_report.py` | For one row each of PASS, FAIL, ERRORED, TIMEOUT, INTERRUPTED and SKIPPED, each total equals the number of matching child elements | `failures` is 2 but there is one `<failure>` entry |

## Needs first

Nothing to build it.

## Parallel or not

It may be built beside every other part; it shares no file with any of them. It merges after part 1.

## Revision 1

- Replaces package: TASK-WF-plan04UniqueIdsJ-20261225-154135 (archived under .dev/tasks/archive/TASK-WF-plan04UniqueIdsJ-20261225-154135/)
- Review report: .dev/reflect/pre-plan04UniqueIdsJ-20261225154504/REPORT.md
- Fix map: ./artifacts/revision-log.md (diff: ./artifacts/plan.diff)
- route: medium
