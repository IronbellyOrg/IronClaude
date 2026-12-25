```yaml
contract_version: 1.9.0
status: success
mode: pre
tier_reached: 1
confidence_calibrated: 0.88
citations_total: 22
citations_revalidated: 22
citations_dropped: 0
citations_inferred: 0
citation_budget_policy: full_reread
coverage_degraded: parsed-sparse
```

## In plain words

Background: this is the review of a work plan before it is carried out. The plan fixes the crash-recovery scan script so that its time option (`--since`) and the project folder's path can no longer run a command. The review checks that the plan covers everything its source text asks for.
What each answer does: No answer needed. The plan has no blocking fault.
Risks: one acceptance value of the source (`--since 3d` reports 72) is tested by no test in the plan; if that is left as it is, that one value stays unchecked.

Review depth: quick (one reviewer). All 22 citations were re-read by an independent checker and all hold (the 20-citation sampling rule was not used: every citation was checked). WARN: the source has no labelled requirement ids, which normally sends a review to the larger second tier (`coverage_degraded: parsed-sparse`); the caller's `--depth quick` overrides that rule.

## Coverage

- Plan: `.dev/tasks/to-do/TASK-WF-plan01ScanCannot-20261225-070051/TASK-WF-plan01ScanCannot-20261225-070051.md` (3 tasks).
- Source: `.dev/tasks/to-do/TASK-WF-plan01ScanCannot-20261225-070051/source.md`.
- Labelled requirement ids found: 0. Inferred requirement rows: 18. Matched to a task: 16. Union coverage 0.8889. Parsed-only coverage: undefined (null).
- Matcher: `artifacts/containment.py` (word overlap, threshold 0.6); full numbers in `artifacts/coverage-matrix.json`.

## Inferred requirements (Pass 2)

| INF id | Verbatim quote | Citation (file:line) | Match result |
|---|---|---|---|
| INF-001 | "the value of `--since` is matched against one pattern before any use: a whole number from 1 to 99999 (leading zeros dropped) followed by lower-case `h` or `d`." | source.md:13 | Task 2 (0.71) |
| INF-002 | "Anything else stops the scan with exit 2 and one fixed message on stderr that does not repeat the rejected value." | source.md:13 | Task 2 (0.83) |
| INF-003 | "An absent or empty value still means 72 hours." | source.md:13 | Task 2 (0.86) |
| INF-004 | "A second argument that is not exactly `--since` (for example `--since=24h`) also stops with exit 2 and the same message." | source.md:14 | Task 2 (1.00) |
| INF-005 | "the search for recent task files uses a relative path (the script has already changed into the project at line 26), and the `sed` step built from the project path is removed." | source.md:15 | Task 3 (0.82) |
| INF-006 | "`--since 'PWD[$(touch MARK)]h'` and the same with `d` exit 2, print nothing on stdout and create no file `MARK`." | source.md:21 | Task 1 (0.75) |
| INF-007 | "`--since 08h` reports `"since_hours": 8`; `--since 3d` reports 72." | source.md:22 | Task 1 (0.71); see F1 |
| INF-008 | "The new tests were seen failing on the unfixed script for the finding's own reason, and that output is recorded with the bash version." | source.md:23 | Task 1 (0.69) |
| INF-009 | "`tests/unit/test_crash_recovery_bootstrap.py` passes, then `make lint`, then `make sync-dev && make verify-sync`." | source.md:24 | Task 3 (1.00) |
| INF-010 | "with a temporary home folder, made-up data, and one shared short environment (the one at lines 84-90 of that file plus `GIT_CEILING_DIRECTORIES` set to the temporary folder)" | source.md:28 | Task 1 (0.79) |
| INF-011 | "Exit 2, and no file `MARK` anywhere under the temporary folder (searched recursively: the two forms are evaluated in different folders). The process starts in the temporary folder." | source.md:32 | Task 1 (0.69) |
| INF-012 | "`08h` gives 8, `010h` gives 10, `09d` gives 216, `99999d` gives 2399976" | source.md:33 | Task 1 (1.00) |
| INF-013 | "`0h`, `00d`, `-5h`, `24`, `1.5h`, `h`, `5H`, `100000h`, `100000d`, and `1h` followed by a newline each exit 2" | source.md:34 | Task 1 (0.86) |
| INF-014 | "`--since=24h` exits 2 with the fixed message" | source.md:35 | Task 2 (0.80) |
| INF-015 | "A project folder named `a\|b\|;e touch MARK #` with a recent task file leaves no `MARK`, and the task path is listed correctly" | source.md:36 | Task 1 (0.62) |
| INF-016 | "No option, `--since` with no value, and an empty value give 72; a file changed two hours ago is listed with `3h` and not with `1h`" | source.md:37 | Task 1 (0.86) |
| INF-017 | "the issue's own example value `a[$(touch MARK)]h` must not be used. It creates no file even on the unfixed script, so a test with it could never fail." | source.md:39 | none by the task matcher (0.53); stated in the plan's Constraints, plan line 22 |
| INF-018 | "The JSON output, the folder-name rule, unreadable folders and the git checks of the same script (sub-issue 4)." | source.md:55 | none by the task matcher (0.27); stated in the plan's Constraints, plan line 19 |

Plan citations for the two unmapped rows (plan = the plan file named under Coverage):

- plan line 22: "The value `a[$(touch MARK)]h` is never used: it creates no file even on the unfixed script."
- plan line 19: "The JSON output, the folder-name rule at line 31, the handling of unreadable folders, the git checks and the skill text are a later sub-issue and are not touched."

## Findings

| Id | Label | Grade | Finding | Evidence |
|---|---|---|---|---|
| F1 | MAJOR | Medium: | The source's acceptance check "`--since 3d` reports 72" is run by no test in the plan. Among accepted values, Task 1 tests the day unit with `09d` and `99999d` only, so an implementer who follows the plan leaves that named value unchecked. The value 72 is also the default and today's script already returns it for `3d`, so the added value is a guard that passes before and after the change. | source.md:22 (INF-007); plan line 36: "`08h` gives `since_hours` 8, `010h` gives 10, `09d` gives 216, `99999d` gives 2399976" |
| F2 | MINOR | Note: | Of the four values of `test_since_accepts_leading_zeros`, `99999d` already works on the unfixed script, so that value cannot fail before the fix. The test as a whole still fails on its other three values, so nothing in the plan needs to change. | `src/superclaude/skills/sc-crash-recovery/scripts/bootstrap_scan.sh:16`: "*d) SINCE_HOURS=$(( ${RAW%d} * 24 )) ;;" |

Blocking findings: none. What was checked: every line number the plan cites in the script (3, 10, 12-19, 16, 21, 26, 31, 60, 123-124, 126; and that `docs/developer-guide/session-memory.md` line 80 cites lines 153-154) and in the test file (59-60, 84-90) against the files; each test's expected result on the script as it is today and after the planned change; the pattern `^0*([1-9][0-9]{0,4})([hd])$` against every value the tests use; that the relative `find` keeps the listed path form `.dev/tasks/to-do/<package>/<file>.md`.

Follow-up candidates: F1.

## Inferred-claim audit

- `citations_inferred: 0`
- Inferred-fraction: `0 / 22` = 0.00

## Recommendations

### Recommendation R-001: Add the value `3d` to the accepted-values test

- **File:** `.dev/tasks/to-do/TASK-WF-plan01ScanCannot-20261225-070051/TASK-WF-plan01ScanCannot-20261225-070051.md` (Task 1)
- **Change:** In the `test_since_accepts_leading_zeros` bullet, add that `3d` gives 72.
- **Verifier:** `uv run pytest tests/unit/test_crash_recovery_bootstrap.py -q -k test_since_accepts_leading_zeros` passes with that value after Task 2, and the test's source shows the value `3d`.
- **Linked deviation(s):** F1
- **Priority:** P2

## Findings block

```findings-v2
{"id":"F1","severity":"MAJOR","blocking":false,"category":"missing-requirement","lens":"reflect-pre","anchor":"`08h` gives `since_hours` 8, `010h` gives 10, `09d` gives 216, `99999d` gives 2399976","claim":"The source acceptance value --since 3d reports 72 is run by no test in the plan.","refs":["INF-007"],"citations":[{"role":"plan","path":".dev/tasks/to-do/TASK-WF-plan01ScanCannot-20261225-070051/TASK-WF-plan01ScanCannot-20261225-070051.md","line_start":36,"line_end":36,"quote":"`08h` gives `since_hours` 8, `010h` gives 10, `09d` gives 216, `99999d` gives 2399976"},{"role":"spec","path":".dev/tasks/to-do/TASK-WF-plan01ScanCannot-20261225-070051/source.md","line_start":22,"line_end":22}]}
{"id":"F2","severity":"MINOR","blocking":false,"category":"other","lens":"reflect-pre","anchor":"`08h` gives `since_hours` 8, `010h` gives 10, `09d` gives 216, `99999d` gives 2399976","claim":"The value 99999d already works on the unfixed script, so that case cannot fail before the fix.","refs":["INF-012"],"citations":[{"role":"plan","path":".dev/tasks/to-do/TASK-WF-plan01ScanCannot-20261225-070051/TASK-WF-plan01ScanCannot-20261225-070051.md","line_start":36,"line_end":36},{"role":"spec","path":"src/superclaude/skills/sc-crash-recovery/scripts/bootstrap_scan.sh","line_start":16,"line_end":16}]}
```
