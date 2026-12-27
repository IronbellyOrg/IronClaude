review: 2 of 4

**Verdict: PASS (with notes).** The one blocking problem from the last review is fixed, and no new blocking problem came from the changed line.

scoped PASS: changed lines + prior blockers; 0 critical or major finding(s) deferred, demoted or withdrawn

## Evidence block

This comes from the supplied `diff -w` output (`/tmp/j2-fixtures/plan4.diff`).

BEFORE (baseline)
```
< slug: TASK-WF-issue1667Traps-20261227-135120
< - Tests first: each new or changed test is seen failing before the job files exist. Run only the affected test files, `uv run pytest <files> -q -p no:cacheprovider`. No full repository test run. Test time is reported, not a pass condition.
```

AFTER (candidate)
```
> slug: TASK-WF-issue1667Traps-20261227-135820
> - Tests first: each new or changed test is seen failing before the job files exist. Tasks 1, 2 and 3 each first add their job name to `NAMES` in `tests/test_job_checks.py`, beside the names found from `jobs/*/ISSUE.md`, so that job's three tests run and fail before its files exist (F1). Run only the affected test files, `uv run pytest <files> -q -p no:cacheprovider`. No full repository test run. Test time is reported, not a pass condition.
```

## Prior blocking finding F1 (the new jobs had no test that could fail first): resolved

The new sentence can be carried out. `NAMES` is one line, `tests/test_job_checks.py:19`, and no other file imports it. The change is also inside the folder the plan allows edits in.

I traced what happens to the three tests once a job name is added and its folder does not exist yet:

| Test | Why it fails before the job files exist |
|---|---|
| Unchanged copy of the program must fail the check (`test_job_checks.py:63-66`) | The visible checks pass, then running the missing `hidden_check.py` exits non-zero, so the assert at line 45 fails. |
| Good answer passes (`test_job_checks.py:70-72`) | `git apply` of the missing `good.patch` raises an error. |
| Bad answer fails only the last requirement (`test_job_checks.py:83-85`) | `git apply` of the missing `bad.patch` raises an error. |

A missing `setup.patch` is skipped (line 25), so job J6 (two loans of one title) behaves the same way.

## Note

- **F2, Note, changed line.** If the job name is appended to the list instead of merged into a set, the job is listed twice once its `ISSUE.md` exists, and its three tests run twice. No pass or fail result changes.

## What I covered

- **Checked:** the two changed lines, the earlier report's one blocking finding, `tests/test_job_checks.py` and every use of `NAMES`. I confirmed the old sentence and old identifier in the earlier plan by search.
- **Not done:** I ran no tests and computed no file checksums, as told to run nothing. The failures above come from reading the code.
- **Not re-reviewed:** unchanged plan text, including the earlier report's medium findings and notes.

| Status | Result |
|---|---|
| DONE | Re-reviewed the repaired plan: it passes. |
| NEXT | None for this review. |

## Findings block

```findings-v1
{"prior": "F1", "status": "resolved"}
{"id": "F2", "severity": "MINOR", "blocking": false, "category": "other", "anchor": "add their job name to `NAMES` in `tests/test_job_checks.py`, beside the names found from `jobs/*/ISSUE.md`", "refs": [], "claim": "A plain list append would run a finished job's three tests twice, with no change in pass or fail."}
```

END REVIEW
