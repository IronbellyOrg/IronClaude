# Coordinator permission for one edit outside the plan's file list (issue 1728)

Recorded 2026-12-24 from the chat message of the coordinator, word for word:

> Coordinator (issue 1728): yes, add that one entry (jev_trial.py, TARGET = 20, 'filings the trial records') to the list in tests/skills/test_decide_pipeline_suite.py. The permission covers that one line in that one file, nothing else there. Do not edit the plan for it: write my permission into the package's notes and tell the reviewer of Task 7 and the final reviewer, so the edit is not reported as out of scope. Then go on.

## What it covers

- One entry added to `LISTED_USES` in `tests/skills/test_decide_pipeline_suite.py`: file `skills/sc-issue-protocol/scripts/jev_trial.py`, line piece `TARGET = 20`, meaning `filings the trial records`. The formatter writes this one entry over five lines, as it does for the entries around it.
- Nothing else in that file. The plan and `source.md` are unchanged.

## Why it was needed

The plan says "Existing tests are not edited; if one breaks, stop and ask." The first full run (`./full-pytest-run1.log`) had 51,357 passed and 2 failed: `test_an_entry_of_the_exit_code_list_whose_use_is_gone_fails` and `test_group[exit-code collision]`, both because `TARGET = 20` was not on that list.
