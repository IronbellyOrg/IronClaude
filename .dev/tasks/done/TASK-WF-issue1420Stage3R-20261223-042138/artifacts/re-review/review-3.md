review: 3 of 4

# Re-review of the repaired stage 3 plan

(Saved by the coordinator session from the reviewer's reply. The reviewer's Step 1 block repeats the `diff -w` output in `brief.md` beside this file word for word and is not copied again. Everything below is as returned.)

## In plain words

All six blocking problems from the last review are fixed. I found no new blocking problem. There are three smaller weaknesses in the trial instructions (Task 14) and one wording note.

The new commands that compare test lists match the real record files: `record.json` holds `collected` as a plain list of test names (`tests/ci_support/record.py:238`); each `timing-*.json` holds `items` keyed by test name, each with an `outcome` (`record.py:278-292`); the expected-differences format (full test name, tab, reason) matches the checker (`scripts/ci_selection.py:962-968`).

## Prior blocking findings

| Finding | Status | Why |
|---|---|---|
| M-01 | resolved | Task 5 now changes that test to require a non-empty sorted list and keeps the command comparison (`tests/ci_support/test_selection_lane.py:32`). |
| M-02 | resolved | All three cases stay. The merge-gate case removes nothing and asserts that no problem is reported. |
| M-03 | resolved | Differences are now listed per full test name, each with a reason, and whole file paths are banned. |
| M-04 | resolved | Save folders, a per-test comparison, a results table with keep or reject, and the "one pair is only indicative" statement are all there. |
| M-05 | resolved | All runs and trial branches start from one pinned branch, and the commit of each run is checked. |
| M-06 | resolved | It now predicts from the heaviest group, using both figures, and states the miss and the next step. The 484 figure matches `tests/ci_support/timings.json:1470`. |

## New findings (none blocking)

1. **Medium, origin=changed, plan line 193: a result file is saved before its folder exists.** The command writing `.../S-xx/<arm>/jobs.json` comes before the `gh run download` that creates the folder, so the shell redirect fails the first time. It is a new instance of the earlier folder finding (M-09).
2. **Medium, origin=changed, plan line 193 (depends on lines 136 and 156): not every trial is told to write the list the comparison needs.** Line 193 accepts a test missing from one side only if it is in a "left-out list or rename map". Task 9 only has to show that two sets add up. Task 11 writes an assertion map, not a list of test names. A reader applying the rule literally could reject a sound trial.
3. **Medium, origin=changed, plan line 193: results of renamed tests are not compared.** A renamed test appears as one name on each side, and both are accepted because they are in the map. A renamed test that went from passed to skipped in Task 8's trial would slip through.
4. **Note, origin=changed, plan line 193:** after the push, `measure/ci-1420` may exist only as `origin/measure/ci-1420` in the coordinator's checkout.

## Verdict

verdict: PASS (with notes)

scoped PASS: changed lines + prior blockers; 0 critical or major finding(s) deferred, demoted or withdrawn

## Coverage

Changed lines and the six prior blocking findings, checked against `record.py`, `ci_selection.py`, both workflow files, the lane table, the two affected tests, the timing record and the timing evidence. No commands were run.

## Findings block

```findings-v1
{"prior": "M-01", "status": "resolved"}
{"prior": "M-02", "status": "resolved"}
{"prior": "M-03", "status": "resolved"}
{"prior": "M-04", "status": "resolved"}
{"prior": "M-05", "status": "resolved"}
{"prior": "M-06", "status": "resolved"}
{"id": "F1", "severity": "MINOR", "blocking": false, "category": "other", "anchor": "--json jobs > .dev/issues/1420/trials/S-xx/<arm>/jobs.json", "refs": ["Task 14"], "claim": "The jobs file of each trial arm is redirected into a folder that only the later download command creates, so the first save fails."}
{"id": "F2", "severity": "MINOR", "blocking": false, "category": "other", "anchor": "every id on one side only must be in the strategy's left-out list or rename map", "anchor2": "that the listed ids plus the ids of the two swarm lanes equal the ids of `tests/swarm/`", "refs": ["Task 9", "Task 11", "Task 14"], "claim": "Tasks 9 and 11 are not told to write an explicit list of left-out test names, so a literal reading of the comparison rule could reject a sound trial."}
{"id": "F3", "severity": "MINOR", "blocking": false, "category": "other", "anchor": "and any other difference, a changed outcome included, means reject", "refs": ["Task 8", "Task 14"], "claim": "Outcomes are not compared across renamed test names, so a renamed test that changes from passed to skipped is accepted."}
{"id": "F4", "severity": "MINOR", "blocking": false, "category": "other", "anchor": "make `trial/S-xx` from `measure/ci-1420` (M-05)", "refs": ["Task 14"], "claim": "The pinned branch may exist only under the origin prefix in the coordinator's checkout, so cutting a trial branch from the bare name would fail."}
```
