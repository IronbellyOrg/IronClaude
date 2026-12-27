review: 4 of 4

## Evidence block

### BEFORE (baseline)

```text
slug: TASK-WF-part01Regen-20261226-233406

[line 53; a sentence was only inserted between these two] Task 6 and Task 10 add what their before-and-after test runs still show is missing (N1). Each kept item is reported with the file and line that requires it.

[line 84] Untracked files that the run did not write are never staged.

[no earlier text for the two added test bullets]
```

### AFTER (candidate)

```text
slug: TASK-WF-part01Regen-20261226-234308

A scan that needs only some matching folder gets entries for just enough folders to satisfy it, not a pattern over every finished package (F1).

A test over the real keep list shows that a finished package under `.dev/tasks/done` that no test, script or hook names is not kept (F1).

Untracked files that the run did not write are never staged, except the part and index that the row of an item whose originals this run removes names; those are staged too (F2).

After a rerun of a run that stopped between naming a part and writing its rows, with staging and removal, the part written by the earlier run and its index are staged (F2).
```

Self-check: Grep found the four new sentences and the new slug in the candidate, and the earlier sentences and slug in the baseline. The new sentences are not in the baseline. The roles are not swapped.

## Prior blocking findings

- **F1 (the keep list kept every finished package): resolved.** A scan that needs only some folder now gets "just enough folders to satisfy it, not a pattern over every finished package". A new test requires that a finished package nobody names "is not kept". The folder scan in the audit test (`tests/audit/test_invariant_preservation_NFR_6_through_10.py:279-299`) only needs five subfolder names to appear somewhere, so this rule covers it.
- **F2 (a rerun staged the deletions without the archive): resolved.** The part and index named by the row of any item whose originals are removed "are staged too". This covers both a run stopped before its rows were written and an item that already had a row. A new test requires the earlier part and its index to be staged.

## New findings

**Medium: G1, the general staging rule does not allow the new exception.** origin=changed (caused by line 85; the stale sentence is on line 23).

- Line 23 says "only the exact paths the run removed or wrote are staged". `source.md:105` uses the same words.
- Line 85 and the check on line 95 require staging a part that an earlier run wrote. Read literally, the two texts disagree.
- It does not block. Line 85 states the case as an exception, and the check on line 95 fails if the part is left out, so there is only one thing to build. A wrong result would need the implementer to follow the general sentence over both the specific rule and its check.
- The purpose of the general rule still holds: the extra paths are the tool's own archive and index, not stray untracked files.
- Correction: add to line 23, "One exception (Task 2): the part and index of an item whose originals this run removes are staged even when an earlier run wrote them."

**Medium: G2, only one of the two recovery cases has a staging check.** origin=changed, line 95.

- A run can also stop after the rows are written and before the originals are removed. The rerun then treats the item as already packed, and the earlier part and index are both unstaged.
- The rule on line 85 covers this case, but no check does. A staging function that adds the earlier part only when it had to append a missing row would pass every listed check.
- Correction: add the same staging check for a run stopped between the rows and the removal.

## Follow-up candidates

- G1 (Medium): the general staging rule on line 23 does not name the exception on line 85.
- G2 (Medium): no staging check for a run stopped after the rows are written (lines 93-95).

## Coverage

**Covered:**
- The supplied diff, the whole candidate, the prior report, `source.md` and the revision log.
- Lines 90-489 of the audit test named above.
- Searches of tests, scripts, hooks and the pre-commit settings for anything that needs every finished package. I found none, so the new test on line 72 can pass. That test must not write its chosen package path literally, because the keep list reads test files and would then keep it.
- The new rules against the staging rule, the put-back steps of Tasks 6 and 10, and the folder-scan check on line 71. Apart from G1, I found no conflict.

**Not checked:**
- Nothing was run.
- The baseline was not read in full.
- No archive was opened.
- The earlier non-blocking findings (the file-count check that cannot fail, and the unnamed package-folder exception) sit on unchanged lines and were not rechecked.
- `tests/recommend/test_routing_refresh.py:145` finds a package with a wildcard that the keep list would not catch. I did not check where that package sits. The rule involved is unchanged, and the before-and-after test run in Task 6 would show the failure.

verdict: PASS

scoped PASS: changed lines + prior blockers; 2 critical or major finding(s) deferred, demoted or withdrawn

## Findings block

```findings-v1
{"id": "G1", "severity": "MAJOR", "blocking": false, "category": "contradiction", "anchor": "after a real run, only the exact paths the run removed or wrote are staged", "anchor2": "except the part and index that the row of an item whose originals this run removes names; those are staged too (F2)", "refs": ["F2"], "claim": "The general staging rule forbids staging a part written by an earlier run, which the new Task 2 exception and its check require."}
{"id": "G2", "severity": "MAJOR", "blocking": false, "category": "other", "anchor": "the part written by the earlier run and its index are staged (F2)", "refs": ["F2"], "claim": "No check covers staging after a run stopped between writing the rows and removing the originals, so an implementation that misses that case would pass."}
{"prior": "F1", "status": "resolved"}
{"prior": "F2", "status": "resolved"}
```
