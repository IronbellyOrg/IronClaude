```yaml
contract_version: 1.9.0
status: success
mode: pre
tier_reached: 1
confidence_calibrated: 0.91
citations_total: 38
citations_revalidated: 38
citations_dropped: 0
citations_inferred: 1
citation_budget_policy: full_reread
coverage_degraded: parsed-sparse
```

## In plain words

Background: this is the review of the work plan for sub-issue 1831 (the suite loader of the evaluation harness must refuse a suite file in which two evaluations end up with the same id, and the XML test report must count a timed-out evaluation under "errors") before any code is changed. One reviewer read the plan against the sub-issue text and the real code, a second agent re-graded that review without seeing how it was formed, and a third re-read every cited line.
What each answer does: No answer needed. The plan passes this review with one Medium finding and five notes. The Medium finding is repaired once on a copy of the plan, as the plan tool's rules say; notes are recorded and the plan is not changed for them.
Risks: this was the short form of the review (one reviewer, no panel), chosen by the plan's depth setting `quick`. Which tests fail before the change and pass after it was reasoned from the code and not run.

## Verdict

PASS (with notes): 0 blocking findings, 1 Medium finding, 5 Notes. Calibrated confidence 0.91. The Medium finding (F6) was found by the blind re-grade, not by the first reviewer; the re-grade recommends no higher grade for F1 to F5.

WARN: the driving text has no labelled requirement, only 13 requirements taken from its sentences (`coverage_degraded: parsed-sparse`). That normally forces the larger review with several reviewers; the explicit `--depth quick` overrides it, so this review stopped at the first tier.

Reviewed plan: `.dev/tasks/to-do/TASK-WF-plan04UniqueIdsJ-20261225-154135/TASK-WF-plan04UniqueIdsJ-20261225-154135.md` (sha256 `16c60451bd70cbe55c8fbc90fa2c1a168b56406c36c5b83d6e183d6123417ece`).
Driving text: `.dev/tasks/to-do/TASK-WF-plan04UniqueIdsJ-20261225-154135/source.md` (sha256 `881145258e7790ebe6ce40879b3d17d99fba81acaf5427cab58ac744c3983d4f`).

## Coverage

- Requirements with a label in the driving text: 0. Requirements taken from its sentences: 13 (all 13 quotes survived the re-read).
- Matched to a plan task by the word matcher: 10 of 13 (`coverage_pct_union` 0.7692). The 3 unmatched rows (INF-006, INF-008, INF-012) were read one by one and each is covered by the plan, so no requirement is left without a task.
- Not turned into rows: the closing notes of the driving text ("Needs first", "Parallel or not"). See F5.

## Inferred requirements (Pass 2)

| INF id | Verbatim quote | Citation (file:line) | Match result |
|---|---|---|---|
| INF-001 | A private suite file that repeats an id stops loading (exit code 2), also in `eval list`. | .dev/tasks/to-do/TASK-WF-plan04UniqueIdsJ-20261225-154135/source.md:7 | matched: Task 2 |
| INF-002 | `src/superclaude/cli/eval/loader.py` checks ids twice and raises the existing `SchemaError` (path `$.evals`) with a message that names every repeated id: the ids as written, before the capability checks, and the ids after expansion (an entry with parameter rows expands to `E2.1`, `E2.2` and so on). | .dev/tasks/to-do/TASK-WF-plan04UniqueIdsJ-20261225-154135/source.md:14 | matched: Task 1 |
| INF-003 | `render_junit_xml` in `src/superclaude/cli/eval/run_report.py` counts TIMEOUT under `errors`, not under `failures`. | .dev/tasks/to-do/TASK-WF-plan04UniqueIdsJ-20261225-154135/source.md:15 | matched: Task 2 |
| INF-004 | A suite with a repeated id is refused with exit code 2 and a message that names the id. | .dev/tasks/to-do/TASK-WF-plan04UniqueIdsJ-20261225-154135/source.md:19 | matched: Task 1 |
| INF-005 | Every suite file under `src/superclaude/cli/eval/suites/` still loads. | .dev/tasks/to-do/TASK-WF-plan04UniqueIdsJ-20261225-154135/source.md:20 | matched: Task 1 |
| INF-006 | For one row of each status, each total of the XML report equals the number of matching entries. | .dev/tasks/to-do/TASK-WF-plan04UniqueIdsJ-20261225-154135/source.md:21 | no task matched by the word matcher; covered on reading (plan line 55) |
| INF-007 | `uv run pytest tests/cli/eval -q` and `make lint` pass. | .dev/tasks/to-do/TASK-WF-plan04UniqueIdsJ-20261225-154135/source.md:22 | matched: Task 2 |
| INF-008 | Only allowed files changed. | .dev/tasks/to-do/TASK-WF-plan04UniqueIdsJ-20261225-154135/source.md:22 | no task matched by the word matcher; covered on reading (plan lines 19 and 66) |
| INF-009 | The pull request has one line each for C-0427 and C-0520 and says "Refs" with this sub-issue's number. | .dev/tasks/to-do/TASK-WF-plan04UniqueIdsJ-20261225-154135/source.md:23 | matched: Task 2 |
| INF-010 | four cases: a repeated fixed id; a plain id beside the same id with parameter rows; a written id that equals an expanded one; two entries with parameter rows and the same base | .dev/tasks/to-do/TASK-WF-plan04UniqueIdsJ-20261225-154135/source.md:29 | matched: Task 1 |
| INF-011 | Where the written ids themselves repeat (every case except the third), no capability check ran before the refusal | .dev/tasks/to-do/TASK-WF-plan04UniqueIdsJ-20261225-154135/source.md:29 | matched: Task 1 |
| INF-012 | Guard: passes today and must keep passing | .dev/tasks/to-do/TASK-WF-plan04UniqueIdsJ-20261225-154135/source.md:30 | no task matched by the word matcher; covered on reading (plan lines 35, 40 and 41) |
| INF-013 | For one row each of PASS, FAIL, ERRORED, TIMEOUT, INTERRUPTED and SKIPPED, each total equals the number of matching child elements | .dev/tasks/to-do/TASK-WF-plan04UniqueIdsJ-20261225-154135/source.md:31 | matched: Task 2 |

No inferred row was dropped by the evidence validator.

## What was checked and found sound

- The plan's description of the loader: the form of each written id is checked first (`src/superclaude/cli/eval/loader.py:533-534`), then the capability checks run (`src/superclaude/cli/eval/loader.py:539-540`), then entries with parameter rows are expanded (`src/superclaude/cli/eval/loader.py:545-547`), and nothing compares ids with each other before the result is built (`src/superclaude/cli/eval/loader.py:549`).
- `SchemaError` is a member of the tuple the commands catch (`src/superclaude/cli/eval/loader.py:379`); `eval list`, `eval describe` and `eval run` catch it, print the text and exit with the loader's code (`src/superclaude/cli/eval/commands.py:967-972`, `src/superclaude/cli/eval/commands.py:1282-1287`, `src/superclaude/cli/eval/commands.py:1780-1782`), which an existing test pins to 2 (`tests/cli/eval/test_suite_loader.py:141-145`).
- The plan's description of the XML report: `failures` adds the timed-out count (`src/superclaude/cli/eval/run_report.py:284`), `errors` leaves it out (`src/superclaude/cli/eval/run_report.py:285`), and a timed-out row is written as an `<error>` element (`src/superclaude/cli/eval/run_report.py:320-328`).
- The planned duplicate-id cases can be written: the id pattern accepts the written id `E2.1` (`src/superclaude/cli/eval/artifact_layout.py:110`), and the test's stand-in capability resolver reports nothing missing, so in the third case the capability checks pass and the refusal comes after expansion (`tests/cli/eval/test_suite_loader.py:58-68`).
- The planned XML test can be built with the existing helper, whose run-level skipped count takes SKIPPED and INTERRUPTED together (`tests/cli/eval/test_run_report.py:103`). The only existing assertion on a `failures` total has no timed-out row and holds before and after the change (`tests/cli/eval/test_run_report.py:412`).
- A read-only probe loaded all 18 suite files shipped with the tool; each loads and none has a repeated id after expansion.

## Findings

### F6. Medium: no planned test checks that the message names every repeated id

- **Location:** plan lines 34, 37 and 42.
- **Evidence:** plan line 37 requires a message that "names every repeated id (each written with `repr`, in the order of first appearance, separated by commas)" and plan line 42 repeats "names every repeated id". Each of the four cases on plan line 34 repeats one id only. Code that names only the first repeated id would pass every planned test.
- **Consequence:** a required behaviour of the driving text (`.dev/tasks/to-do/TASK-WF-plan04UniqueIdsJ-20261225-154135/source.md:14`) is built without a test that would fail if it broke. The plan states the behaviour correctly, so nothing built changes; one more case with two different repeated ids, in the test file the plan already edits, closes the gap.
- **Source:** found by the blind re-grade (`artifacts/t1-calibration.yaml`), accepted by the orchestrator after reading the three plan lines.

### F1. Note: more test files call the loader than "the two other" the plan names

- **Location:** plan line 44.
- **Evidence:** plan line 44 says "the two other test files that call `SuiteLoader.load`". The loader is also called in `tests/cli/eval/test_describe.py:83`, `tests/cli/eval/test_handoff_suite.py:28` and `tests/cli/eval/test_no_pty_exclusion.py:154`.
- **Consequence:** the label is wrong, the check is not: the full run on plan line 66 covers the other callers before the commit.

### F2. Note: the plan does not say that each test entry needs a `title`

- **Location:** plan line 34.
- **Evidence:** plan line 34 lists the id, the `requires` list and the parameter rows of each entry. Building an evaluation from an entry without `title` raises `ValueError` (`src/superclaude/cli/eval/models.py:124-126`). The pattern test the plan points to carries a `title` (`tests/cli/eval/test_suite_loader.py:198`).
- **Consequence:** an implementer who writes the entries from the sentence alone gets `ValueError` where the test expects the loader's refusal, and the red log would show failures for the wrong reason. Copying the pattern test avoids it.

### F3. Note: a suite addressed by its name, not its file, does not show the message

- **Location:** plan line 43.
- **Evidence:** when the `--suite` value is neither a file path nor a file name, the lookup by name loads the built-in suite files in turn and skips one that raises a loader error (`src/superclaude/cli/eval/commands.py:1117-1127`); the run then ends as "suite not found" with the usage exit code (`src/superclaude/cli/eval/commands.py:1773-1775`).
- **Consequence:** the exit code is still 2, the message does not name the id on that one route. The same holds today for every other loader error, and `commands.py` is outside the files this plan may change, so the plan is right to leave it.

### F4. Note: the quiet test output shows a passing test only by its absence from the failed list

- **Location:** plan line 40.
- **Evidence:** plan line 40 uses `uv run pytest tests/cli/eval/test_suite_loader.py -q` and says the log "shows" `test_every_shipped_suite_loads` passing. In quiet mode a passing test is a dot and a count [INFERRED from how pytest prints, not run here].
- **Consequence:** none for the check: four failures, all of the duplicate-id test, show the guard test passed.

### F5. Note: the plan has no line about merge order

- **Location:** plan (no line).
- **Evidence:** the driving text says "It merges after part 1." (`.dev/tasks/to-do/TASK-WF-plan04UniqueIdsJ-20261225-154135/source.md:39`). The plan does not mention merge order.
- **Consequence:** none for the build. Merge order is decided by the coordinator when the pull request is ready.

## Inferred-claim audit

- `citations_inferred: 1`
- Inferred-fraction: `1 / 38` = 0.03
- [INFERRED] The before and after results of the planned tests (four failing cases; `failures` 2 then 1) come from reading the code paths cited above. No test was run. The plan's own first step in each task runs them and saves the output, so a wrong guess shows at once.

## Recommendations

### Recommendation R-001: Add one test case with two different repeated ids

- **File:** `tests/cli/eval/test_suite_loader.py` (through the plan: plan line 34)
- **Change:** One more case in `test_load_rejects_duplicate_ids` whose entries repeat two different ids, asserting that the message contains both, in the order of first appearance.
- **Verifier:** The case fails in the red log and passes in the green log.
- **Linked deviation(s):** F6
- **Priority:** P1

### Recommendation R-002: Read the five notes before the first edit

- **File:** n/a
- **Change:** None to the plan (notes are not repaired). When building, give every test entry a `title` (F2).
- **Verifier:** The red log shows the duplicate-id cases failing because no `SchemaError` was raised, not because of a `ValueError`.
- **Linked deviation(s):** F1, F2, F3, F4, F5
- **Priority:** P2

## Findings block

```findings-v2
{"id":"F6","severity":"MAJOR","blocking":false,"category":"other","lens":"reflect-pre","claim":"Each planned duplicate-id case repeats one id only, so no test checks that the message names every repeated id in order of first appearance.","anchor":"Each case is a list of `evals` entries, the id the message must name, and whether the written ids themselves repeat.","refs":["INF-002"],"citations":[{"role":"plan","path":".dev/tasks/to-do/TASK-WF-plan04UniqueIdsJ-20261225-154135/TASK-WF-plan04UniqueIdsJ-20261225-154135.md","line_start":34,"line_end":34}]}
{"id":"F1","severity":"MINOR","blocking":false,"category":"other","lens":"reflect-pre","claim":"More test files call the loader than the two the plan names as the other callers.","refs":[],"citations":[{"role":"plan","path":".dev/tasks/to-do/TASK-WF-plan04UniqueIdsJ-20261225-154135/TASK-WF-plan04UniqueIdsJ-20261225-154135.md","line_start":44,"line_end":44}]}
{"id":"F2","severity":"MINOR","blocking":false,"category":"other","lens":"reflect-pre","claim":"The plan does not say that each test entry needs a title.","refs":["INF-010"],"citations":[{"role":"plan","path":".dev/tasks/to-do/TASK-WF-plan04UniqueIdsJ-20261225-154135/TASK-WF-plan04UniqueIdsJ-20261225-154135.md","line_start":34,"line_end":34}]}
{"id":"F3","severity":"MINOR","blocking":false,"category":"other","lens":"reflect-pre","claim":"A suite addressed by name ends as not found, exit code 2, without the message that names the id.","refs":["INF-004"],"citations":[{"role":"plan","path":".dev/tasks/to-do/TASK-WF-plan04UniqueIdsJ-20261225-154135/TASK-WF-plan04UniqueIdsJ-20261225-154135.md","line_start":43,"line_end":43}]}
{"id":"F4","severity":"MINOR","blocking":false,"category":"other","lens":"reflect-pre","claim":"Quiet test output shows a passing test only by its absence from the failed list.","refs":["INF-012"],"citations":[{"role":"plan","path":".dev/tasks/to-do/TASK-WF-plan04UniqueIdsJ-20261225-154135/TASK-WF-plan04UniqueIdsJ-20261225-154135.md","line_start":40,"line_end":40}]}
{"id":"F5","severity":"MINOR","blocking":false,"category":"other","lens":"reflect-pre","claim":"The plan has no line about the merge order the driving text names.","refs":[],"citations":[{"role":"plan","path":".dev/tasks/to-do/TASK-WF-plan04UniqueIdsJ-20261225-154135/TASK-WF-plan04UniqueIdsJ-20261225-154135.md","line_start":45,"line_end":45}]}
```
