# Size stop, 2026-12-27 (plan line 23, coordinator condition 4)

## In plain words

Background: the owner's limit is 2,000 lines of code and prompt files. After Task 4 the count is 1,987, and Task 5 (the reader half of the step scripts and the scoring step) is not built. What each answer does: a higher limit lets Task 5 be built as planned; cuts alone do not free enough lines; stopping leaves the experiment unrunnable. Risks: the Task 5 size is an estimate, not a measurement.

## Count

| Part | Lines |
|---|---|
| Counted before this plan | 1,640 |
| `freeze.py` (aim 180) | 175 |
| `score.py`, net | 6 |
| `steps.py`, answering half only (aim 160 for the whole file) | 163 |
| `collect.py`, net | 3 |
| Total now | 1,987 |

- Task 5 estimate, not measured: 90 to 120 lines (reader packets 18, reader and check collect 20, check packets 12, freeze step 10, verify 8, decide 8, score 30). Projected total about 2,080 to 2,110, before review and trial fixes.
- Open review findings of Task 4 (`retries/T4/review-1.md`): one needs about 3 counted lines in `collect.py` (a part file stays behind when the reply-file rename fails); one is a missing test of the step `export` (no counted line).
- Stopped: no code is changed after this note until the coordinator answers.
