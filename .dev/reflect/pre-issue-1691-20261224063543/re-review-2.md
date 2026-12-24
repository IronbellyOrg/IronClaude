review: 2 of 4

## Verdict

**PASS (with notes).** The one blocking finding from the first review is fixed, and no new blocking finding was found. Two Medium points do not block.

scoped PASS: changed lines + prior blockers; 0 critical or major finding(s) deferred, demoted or withdrawn

## Step 1: changed lines

BEFORE (baseline)
```
< slug: TASK-WF-issueSummary-20261224-063239
```

AFTER (candidate)
```
> slug: TASK-WF-issueSummary-20261224-064840
> A file skipped as a whole records no test ids (F1). So an expected entry is also a problem when its file (for a rename line, the new id's file) is in `skipped_files` of any candidate `record.json`, whether or not a rename pair applies and whatever the ledger says. The problem line names the whole entry (F1).
>
> - A passed test renamed into a file skipped as a whole makes the command exit 1 and name both ids, in one test with two plain lines and one with a rename line plus a ledger row that approves a loss (F1).
```

## Prior finding F1: resolved

The recorder only lists a file skipped as a whole in `skipped_files` and collects no ids from it (`tests/ci_support/record.py:136-141`); the comparison reads only recorded results (`scripts/ci_selection.py:1093-1094`). Both required cases are closed by the new rule, and the new acceptance line tells a fixed tool from an unfixed one. The existing test helper writes no `skipped_files` (`tests/ci_support/test_selection_check.py:795-797`), so the new tests must add it and the code must tolerate its absence.

## Follow-up candidates (Medium, not blocking)

Medium: F4: the new rule also refuses a plain removal when that test's file is now skipped as a whole, even with an approving ledger row, until the expected line is deleted. The tool cannot tell it from a passed test turned into a skip; narrowing the rule risks reopening F1. The guide should say so.

Medium: F5: the guide and help text instructions leave out the new rule and its limit: Task 4 asks the guide to say every new test that did not pass is refused, which is not true for an unlisted file skipped as a whole, and no task asks the guide or help text to say that a listed entry in a skipped file now fails.

## Coverage

Read: the revised plan, the earlier plan, the first review, the source summary, the recorder, the comparison code, the compare tests and guide line 88. No commands or tests were run.

## Findings block

```findings-v1
{"prior": "F1", "status": "resolved"}
{"id": "F4", "severity": "MINOR", "blocking": false, "category": "other", "anchor": "whether or not a rename pair applies and whatever the ledger says.", "refs": ["REQ-1691001"], "claim": "A listed entry for a test that was only removed, in a file now skipped as a whole, fails the comparison even with an approving ledger row until the expected line is deleted."}
{"id": "F5", "severity": "MINOR", "blocking": false, "category": "missing-requirement", "anchor": "a new test that did not pass is refused whatever the expected file or the ledger says", "anchor2": "A file skipped as a whole records no test ids (F1).", "refs": ["REQ-1691005"], "claim": "The guide and help text instructions omit that listed entries in skipped files now fail and that an unlisted new test in such a file is never seen."}
```
