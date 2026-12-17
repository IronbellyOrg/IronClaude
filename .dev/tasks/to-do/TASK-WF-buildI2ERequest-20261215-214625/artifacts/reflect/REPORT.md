review: final, outside the 3-review cap

# Final plan review after the Medium pass (shortened form: one fresh `reflect-reviewer`, read only)

Verdict: PASS. Counts: blocking=0 medium=1 note=2. Candidate: ./TASK-WF-buildI2ERequest-20261215-214625.md. Baseline: the archived `.dev/tasks/archive/TASK-WF-buildI2ERequest-20261215-214340/`. The reviewer read the 36-line `diff -w` and the dependencies of the changed hunks.

Checked and found sound: the read-after-edit rule, the stop rule and the new read after a later edit are still stated (Constraints, untouched); Task 6's title and items agree after the removal of the apply-side edit; Task 8's F5 wording agrees with the verification and `refs/apply.md:7` and `:18` do not repeat the unreachable-case claim; Task 8's F4 bullet agrees with Task 3's; Task 11 does not clash with Tasks 12, 13 and 14; no em dash, numbered line, checkbox line or size number written as a limit was added.

## Follow-up candidates (never repaired by the plan; the executor applies the Medium one while running the tasks)

- N1 (Medium): the new Constraints sentence says a text edit forced after Task 11 reopens the read loop "and the ledger entry", but nothing updates Task 11's `Final order of events` section or the `Status: complete` line, so on that repair path Task 11's check that the ledger ends with that section and the rule "only the last task that appends" no longer hold. One sentence closes it: the reopened loop also rewrites that text's line in `Final order of events`, and the ledger ending is judged after the reopen.
- N2 (Note): the hash comparison of Task 11 has no recorded hash for `error-codes.json` (it has no reader of its own) and runs before the extra fresh read that makes its result moot.
- N3 (Note): Task 8's F4 bullet relies on Task 3 but its dependency line names Tasks 6 and 7 only, and its heading omits F4.

## Not checked

The cited code lines (`iterplan.py:2055-2060`, `apply.py:103-114`, `gh.py:673-681`); Tasks 1 to 5, 7, 9 and 10 beyond the unchanged diff; no test or lint was run.

## Findings block

```findings-v1
{"id": "N1", "severity": "MAJOR", "blocking": false, "category": "contradiction", "anchor": "reopens the read loop for that text and the ledger entry before that task finishes (M6)", "refs": [], "claim": "A reopen after Task 11 appends to the ledger after the Final order of events section and changes who last appends, but nothing updates that section or the Status line, so Task 11's 'ledger ends with' check and the 'only the last task that appends' rule no longer hold on that path."}
{"id": "N2", "severity": "MINOR", "blocking": false, "category": "other", "anchor": "compare the sha256 of its final file with the sha256 that the ledger records for the file its last reader was given (M2)", "refs": [], "claim": "The hash comparison has no recorded hash for error-codes.json, which has no reader of its own, and it runs before the extra fresh read that makes its result moot."}
{"id": "N3", "severity": "MINOR", "blocking": false, "category": "other", "anchor": "Depends on: Task 6, Task 7", "refs": [], "claim": "Task 8's F4 bullet relies on Task 3's F4 item but the dependency line omits Task 3 and still lists Task 6, whose wording Task 8 no longer uses."}
```
