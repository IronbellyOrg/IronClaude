Implementer claims for attempt 3 of Task 2 (claims, not facts).
- Product code: reapplied unchanged from attempt 2 (models.py and probes.py equal the attempt 2 checkpoint).
- Tests: the 21-log test now makes agent-10 the oldest log, in the middle of the name order; one new test for a log older than the window alone; one new test for the tie rule (equal times, picked by file name).
- The 21-log test was run with the sort key of _helper_request_runs changed three ways, then restored:
  sort changed to: key=lambda item: item[1].name
  1 failed, 25 deselected, 1 warning in 2.02s
  sort changed to: key=lambda item: item[1].name, reverse=True
  1 failed, 25 deselected, 1 warning in 0.94s
  sort changed to: key=lambda item: (item[0], item[1].name)
  1 failed, 25 deselected, 1 warning in 0.69s
  original sort restored:
  1 passed, 25 deselected, 1 warning in 0.56s
- After the restore: tests/sweep 1938 passed; the new file with the four named files 674 passed; ruff check and format clean.
