e210267b719b45a74bf27e7665af92068b1fe69f

# Family probe for review r1-1 of T1

Scope of every search: `.dev/tasks/to-do/TASK-WF-issue1793Deliver-20261226-010113/artifacts/t1-frozen-behaviours.md` (the one file the findings are in). The AC name no other file that holds such text.

## family overstated-coverage (F1.1, F1.2, F1.3)

- Defect form: a cell of the column "What the tests check" says more than the named test asserts.
- Search: `grep -n -E "line passes|The rows of the error table|number or URL" .dev/tasks/to-do/TASK-WF-issue1793Deliver-20261226-010113/artifacts/t1-frozen-behaviours.md`
- before: line 40 (row 1: "every ... line passes `--repo`" and "(number or URL)"), line 41 (row 2: "The rows of the error table by name").
- Coupled sites: none outside rows 1 and 2. I read the cells of rows 3 to 18 against the test bodies again and found no other cell of this form.

## family partial-row (F1.4, F1.5)

- Defect form: a row whose named tests cover only part of its behaviour, with no further test named and no statement of what is left without a test.
- Search: `grep -n -E "^\| (2|3|10) \|" .dev/tasks/to-do/TASK-WF-issue1793Deliver-20261226-010113/artifacts/t1-frozen-behaviours.md`
- before: line 41 (row 2), line 42 (row 3), line 49 (row 10; the reviewer graded row 10 as a minor, F1.6).
- Coupled sites: the sentence about the URL target in row 1 (line 40) is of the same kind and already says which part has no test of its own.

## family command-changed (F1.7)

- Defect form: the record says the baseline command ran unchanged while an option and a variable were added.
- Search: `grep -n -F "no:cacheprovider" .dev/tasks/to-do/TASK-WF-issue1793Deliver-20261226-010113/artifacts/t1-frozen-behaviours.md`
- before: line 61.
- Coupled sites: `./artifacts/t1-baseline-test.log` (the log of that run; replaced by a run of the exact command) and the quoted summary line and `rc=` line in part four.

## after the fix (same three searches)
- overstated-coverage after: 40  (line 40 now says command lines before Wave 1 only and URL only; row 2 no longer says the rows by name)
- partial-row after: rows 2 and 3 (lines 41, 42) name the further tests and say what no test pins; row 10 (line 49) unchanged, recorded as a minor
- command-changed after: 0 hits; the log is from a run of the exact command
