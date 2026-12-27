review: 2 of 4

# Plan re-review: part 4 of issue 1777

## In plain words

Background: the second check of the plan, after the three blocking faults were repaired.
What each answer does: No answer needed.
Risks: without a `SKILL.md` table row for the new script an existing test fails, and the planned pull request sentence overstates what this change breaks.

verdict: PASS

The reviewer was read-only and did not write the plan. All three prior blockers are resolved, and the allowed change of the frozen-file count from 7 to 8 weakens no check.

### N1: Medium
No step adds `scripts/atomic_file.py` to the files table of `SKILL.md`; `tests/skills/test_issue_protocol.py:160-170` requires every script to be named there. Add the row in Task 1.

### N2: Medium
The sentence "this change breaks the eval's recorded freeze" implies the hashes matched before; they already did not. Say that they already did not match and this change adds more differences.

## Findings block

```findings-v1
{"prior": "F1", "status": "resolved"}
{"prior": "F2", "status": "resolved"}
{"prior": "F3", "status": "resolved"}
{"id": "N1", "severity": "MAJOR", "blocking": false, "category": "missing-requirement", "anchor": "Add `atomic_file.py` with `write_text(path, text)`", "claim": "No step adds the new script to the SKILL.md files table, so an existing test fails."}
{"id": "N2", "severity": "MAJOR", "blocking": false, "category": "other", "anchor": "this change breaks the eval's recorded freeze (F3)", "claim": "The pull request text would imply the eval hashes matched before this change."}
```
