# Task 1: new runbook assertions, before and after the edit

Command both times: `uv run pytest tests/engine/test_runbook.py -q -p no:cacheprovider`

## Before the runbook edit (new tests written, runbook untouched): `./t1-red.log`

- 7 failed, 24 passed.
- Failing: the one-row-per-gate test, the date-source-status test, and the five new tests for the "Cutover live", "LC4", "LC8", "Stage-two line form" and "Inbox source" rows.

## After the runbook edit: `./t1-green.log`

- 31 passed.

## What the coordinator added to the plan's Task 1

- F2: the "Inbox source" row names the refused-report notice; the test reads those words.
- F3: `pending`, `send_refusals` and the event file names were read before the `LC4` row states them; output in `./t1-host-readings.txt`.

## Differences between a reading and what was reported

- The coordinator reported the build change at about 03:32Z. The saved previous crontab file has modification time 03:35:59Z. Both are written in the "Cutover live" row, each with its kind.
