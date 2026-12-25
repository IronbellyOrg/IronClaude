```yaml
contract_version: 1.9.0
status: partial
mode: pre
tier_reached: 1
confidence_calibrated: 0.87
citations_total: 117
citations_revalidated: 117
citations_dropped: 2
citations_inferred: 2
citation_budget_policy: full_reread
coverage_degraded: parsed-sparse
```

## In plain words

Background: this is the review of the work plan for sub-issue 1834 (the home-setup speed test of the evaluation harness must fail when its time budget is exceeded, and the review-panel test file moves to the folder where it belongs) before any code is changed. One reviewer read the plan against the sub-issue text and the real code, a second agent re-graded that review without seeing how it was formed, and a third re-read every cited line.
What each answer does: No answer needed. The plan passes this review with one Medium finding and no notes. The Medium finding is repaired once on a copy of the plan, as the plan tool's rules say.
Risks: this was the short form of the review (one reviewer, no panel), chosen by the plan's depth setting `quick`. Which tests fail before the change and pass after it was reasoned from the code and not run. Two of the reviewer's 117 citations did not hold and were dropped, which is why the status above says `partial`; neither carries a finding.

## Verdict

PASS (with notes): 0 blocking findings, 1 Medium finding, 0 Notes. Calibrated confidence 0.87.

The first reviewer graded finding F1 as blocking and its card says FAIL. The blind re-grade lowered F1 to Medium (`artifacts/t1-calibration.yaml`), and the re-graded value is the one this report uses: the plan does name the step (plan lines 19 and 24), so it is not absent; what is missing is a task check that proves it ran. The first reviewer's own card names the condition for the lower grade (the later commit step is known to run the checks), and the brief of the executing session orders the full run before each commit.

WARN: the driving text has no labelled requirement, only 12 requirements taken from its sentences (`coverage_degraded: parsed-sparse`). That normally forces the larger review with several reviewers; the explicit `--depth quick` overrides it, so this review stopped at the first tier.

Reviewed plan: `.dev/tasks/to-do/TASK-WF-plan07SpeedBudge-20261225-191239/TASK-WF-plan07SpeedBudge-20261225-191239.md` (sha256 `89d1531f9ad273ef1f2a3dc5f9ba971d1411988369304ef9e5c4f31c933ed433`).
Driving text: `.dev/tasks/to-do/TASK-WF-plan07SpeedBudge-20261225-191239/source.md` (sha256 `1f8969f55958fca20a987e10f1b88a36924f981bf6dbba26365ab5af26791d29`).

## Coverage

- Requirements with a label in the driving text: 0. Requirements taken from its sentences: 12 (all 12 quotes survived the re-read).
- Matched to a plan task by the word matcher: 9 of 12 (`coverage_pct_union` 0.75). On reading: INF-002 is covered (plan lines 35 and 41). INF-008 was matched by the word matcher only through shared command words and is in fact named in the plan's Constraints only (plan line 24), as is INF-009 (plan line 19): see F1. INF-010 (the text of the pull request) is not in the plan; the pull request is written by a later step outside the plan.
- Not turned into rows: the closing notes of the driving text ("Needs first", "Parallel or not").

## Inferred requirements (Pass 2)

| INF id | Verbatim quote | Citation (file:line) | Match result |
|---|---|---|---|
| INF-001 | the `pytest.xfail` call in `tests/cli/eval/test_perf_home_setup.py` (lines 257-265) is removed, so the comparison with the budget decides. | .dev/tasks/to-do/TASK-WF-plan07SpeedBudge-20261225-191239/source.md:14 | matched: Task 1 |
| INF-002 | The opening text of the file is corrected. | .dev/tasks/to-do/TASK-WF-plan07SpeedBudge-20261225-191239/source.md:14 | no task matched by the word matcher; covered on reading (plan lines 35 and 41) |
| INF-003 | `tests/cli/eval/test_panel_slots.py` moves, unchanged, with `git mv` to `tests/cli/reflect/test_panel_slots.py`. | .dev/tasks/to-do/TASK-WF-plan07SpeedBudge-20261225-191239/source.md:15 | matched: Task 2 |
| INF-004 | Its entry in `tests/ci_support/timings.json` (line 644) is renamed and moved to its sorted place. | .dev/tasks/to-do/TASK-WF-plan07SpeedBudge-20261225-191239/source.md:15 | matched: Task 2 |
| INF-005 | With a budget below zero, the speed test fails with an assertion error and not with an expected failure. | .dev/tasks/to-do/TASK-WF-plan07SpeedBudge-20261225-191239/source.md:19 | matched: Task 1 |
| INF-006 | Before the move, the pull request shows the search `git grep -n -F 'test_panel_slots' -- . ':!.dev' ':!.claude-audit'`, and every hit is updated. | .dev/tasks/to-do/TASK-WF-plan07SpeedBudge-20261225-191239/source.md:20 | matched: Task 2 |
| INF-007 | `uv run pytest tests/cli/reflect/test_panel_slots.py` passes the same number of tests as the file did before the move. | .dev/tasks/to-do/TASK-WF-plan07SpeedBudge-20261225-191239/source.md:21 | matched: Task 2 |
| INF-008 | `uv run pytest tests/cli/eval -q` and `make lint` pass. | .dev/tasks/to-do/TASK-WF-plan07SpeedBudge-20261225-191239/source.md:22 | matched by the word matcher to Task 1 (false match on command words); on reading, in the Constraints only (plan line 24): F1 |
| INF-009 | Only allowed files changed. | .dev/tasks/to-do/TASK-WF-plan07SpeedBudge-20261225-191239/source.md:22 | no task matched; on reading, in the Constraints only (plan line 19): F1 |
| INF-010 | The pull request has one line each for C-1048 and C-1537 and says "Refs" with this sub-issue's number. | .dev/tasks/to-do/TASK-WF-plan07SpeedBudge-20261225-191239/source.md:23 | no task matched; belongs to the later pull request step, outside the plan |
| INF-011 | With a budget below zero and one round, the benchmark raises `AssertionError`; a raised expected failure counts as a failure of this test | .dev/tasks/to-do/TASK-WF-plan07SpeedBudge-20261225-191239/source.md:29 | matched: Task 1 |
| INF-012 | The same number of tests passes as before the move | .dev/tasks/to-do/TASK-WF-plan07SpeedBudge-20261225-191239/source.md:30 | matched: Task 2 |

No inferred row was dropped by the evidence validator.

## What was checked and found sound

- The expected-failure block sits where the plan says: the two sanity assertions (`tests/cli/eval/test_perf_home_setup.py:249-252`), the comment (`tests/cli/eval/test_perf_home_setup.py:254-256`), the `if p50 > BUDGET_SEC: pytest.xfail(...)` block (`tests/cli/eval/test_perf_home_setup.py:257-265`), the final assertion (`tests/cli/eval/test_perf_home_setup.py:267-269`).
- The benchmark reads its settings when it runs, so a test can replace them on the module: the round count (`tests/cli/eval/test_perf_home_setup.py:193`, `tests/cli/eval/test_perf_home_setup.py:249`) and the budget (`tests/cli/eval/test_perf_home_setup.py:257`, `tests/cli/eval/test_perf_home_setup.py:267`). With one round the sample-count assertion still holds, because both sides use the replaced value.
- The values the plan promises to keep are the real ones (`tests/cli/eval/test_perf_home_setup.py:78`, `tests/cli/eval/test_perf_home_setup.py:81`, `tests/cli/eval/test_perf_home_setup.py:84`).
- The new test fails before the change and passes after it: before, line 258 raises the expected-failure signal ahead of the final assertion and the planned catch turns it into a failure; after, the final assertion raises with the text "NFR-PERF1 budget breached" (`tests/cli/eval/test_perf_home_setup.py:268`), which the plan matches on (plan line 33). [INFERRED from how pytest behaves, not run.]
- The report is written before the assertions (`tests/cli/eval/test_perf_home_setup.py:242-244`) and goes to the temporary folder once the environment variable is removed (`tests/cli/eval/test_perf_home_setup.py:102-105`).
- The texts the plan corrects are there (`tests/cli/eval/test_perf_home_setup.py:39-47`, `tests/cli/eval/test_perf_home_setup.py:177-179`), and `pytest` stays in use (`tests/cli/eval/test_perf_home_setup.py:273`).
- The moved file tests the review panel (`tests/cli/eval/test_panel_slots.py:27`), computes the repository root three levels up (`tests/cli/eval/test_panel_slots.py:29`), which is the same from the new folder, and uses only its own fixtures (`tests/cli/eval/test_panel_slots.py:70-72`, `tests/cli/eval/test_panel_slots.py:75-77`). The new folder's shared setup has no automatic fixture and none with those names (`tests/cli/reflect/conftest.py:40`).
- The count of 31 tests matches the timing record (`tests/ci_support/timings.json:645`), and the timing entry is the only reference to the file outside `.dev` (`tests/ci_support/timings.json:644`).
- The new place of the timing entry is the sorted one: between `tests/ci_support/timings.json:852` and `tests/ci_support/timings.json:856`; the record is written with sorted keys (`scripts/ci_selection.py:606`, `scripts/ci_selection.py:614`).
- Tests are collected from the whole `tests` folder (`pyproject.toml:103`) and the file list is a folder walk (`scripts/ci_selection.py:128-139`), so the move changes no selection rule. A missing or stale timing key gets the mean duration (`scripts/ci_selection.py:365-373`), so a wrong timing key is caught by the plan's search and diff checks (plan lines 57 and 58), not by the three test files of plan line 59.

## Findings

### F1. Medium: the three closing checks of the driving text are in no task's acceptance criteria

- **Location:** plan lines 19 and 24 (Constraints); nothing under plan lines 37-43 or 53-59.
- **Evidence:** the driving text makes these acceptance checks: "`uv run pytest tests/cli/eval -q` and `make lint` pass. Only allowed files changed." (`.dev/tasks/to-do/TASK-WF-plan07SpeedBudge-20261225-191239/source.md:22`). The plan names the two commands only as something that runs "once, before the commit" (plan line 24) and lists the allowed files only in the Constraints (plan line 19). Task 1 runs one file (plan lines 38 and 39); Task 2 runs the moved file and three other files (plan lines 56 and 59). No acceptance line asks for the full run, the lint run, the format check or a comparison of the changed files with the allowed list.
- **Consequence:** the executor's reviewer checks each task against its acceptance criteria only, so the plan can be reported done with no saved proof of the full run, the lint run or the file list. The step itself is ordered (plan line 24, and the executing session's brief orders the full run before each commit), which is why this is Medium and not blocking.
- **Fix:** one closing task whose acceptance criteria save the output of `uv run pytest tests/cli/eval -q`, `make lint` and `uv run ruff format --check src/ tests/`, and compare the changed files outside `.dev/` with the list on plan line 19. The comparison must leave out `.dev/`, or it flags the plan's own evidence files (remark of the blind re-grade).
- **Source:** found by the first reviewer as blocking (`t1-card.md`), lowered to Medium by the blind re-grade (`artifacts/t1-calibration.yaml`).

## Dropped citations

- The first reviewer's card says a search for the two folder names hit `.github/workflows/test.yml` lines 56 and 97. Neither line holds either folder name, so both citations were dropped and the sentence is not used in this report. The conclusion it sat under (no rule selects tests by folder name) rests on the other citations of that bullet.

## Inferred-claim audit

- `citations_inferred: 2`
- Inferred-fraction: `2 / 117` = 0.02
- [INFERRED] The before and after results of the planned test come from reading the code. No test was run. The plan's own first step runs it and saves the output, so a wrong guess shows at once.
- [INFERRED] How `pytest.xfail`, `pytest.raises` and `pytest.fail` behave was judged from knowledge of pytest, not from its installed source.

## Recommendations

### Recommendation R-001: Add one closing task with the three checks

- **File:** the plan (after Task 2)
- **Change:** A third task that runs the full evaluation harness tests, the lint run and the format check once, saves each output under `./artifacts/`, and compares the changed files outside `.dev/` with the allowed list.
- **Verifier:** The saved outputs show the runs passing and the file comparison shows only the four allowed files.
- **Linked deviation(s):** F1
- **Priority:** P1

## Findings block

```findings-v2
{"id":"F1","severity":"MAJOR","blocking":false,"category":"other","lens":"reflect-pre","claim":"The full run of the evaluation harness tests, the lint run and the allowed-files check are named in the Constraints only and are in no task's acceptance criteria.","anchor":"The full `uv run pytest tests/cli/eval -q`, `make lint` and `uv run ruff format --check src/ tests/` run once, before the commit.","refs":["INF-008","INF-009"],"citations":[{"role":"plan","path":".dev/tasks/to-do/TASK-WF-plan07SpeedBudge-20261225-191239/TASK-WF-plan07SpeedBudge-20261225-191239.md","line_start":24,"line_end":24}]}
```
