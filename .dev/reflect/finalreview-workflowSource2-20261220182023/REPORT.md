review: final, outside the 4-review cap

<!-- Final review of TASK-WF-workflowSource2-20261220-181924 after its Medium pass, by a reflect-reviewer agent (sonnet), read-only; saved verbatim by the coordinator. Baseline: .dev/tasks/archive/TASK-WF-workflowSource2-20261220-181213/TASK-WF-workflowSource2-20261220-181213.md. Diff: diff-w.txt beside this file. -->

## Evidence block

The only substantive change is one clause added at the end of the Task 6 reuse-entries bullet. The `slug:` line also changes, which is expected for a new package.

BEFORE (baseline), line 102, tail:
```
... so the folders the live parts use exist.
```

AFTER (candidate), line 102, tail:
```
... so the folders the live parts use exist; G04 Step 3 is skipped when G02 Step 3 ran in the same pass, because both make `/tmp/d06` and the D06 block refuses an existing folder (R1:F1).
```

Source: `.dev/reflect/finalreview-workflowSource2-20261220182023/diff-w.txt`.

## Findings

No blocking finding. The new clause matches the three source documents it depends on.

- **D06 block.** `docs/testing/v5.0.0/user/D06-plan-implement-review-cap.md:70` refuses an existing `/tmp/d06` with `remove /tmp/d06 first; false`. The clause's reason is therefore true: running both reuse blocks in one pass makes the second one fail.
- **G04 source.** `docs/testing/release/G04-troubleshoot-analyze.md:55` already says to use the same fixture and not recreate it if the G02 run left `/tmp/d06` in place. The clause follows that text.
- **G02 source.** `docs/testing/release/G02-plan-implement.md:83-91` makes `/tmp/d06/proj`, and its Tier C steps use it. The "remove afterwards" sentence at line 91 and line 59 of G04 is prose outside the reuse `Do` block. The plan's `check` runs only the `Do` block, so nothing removes the folder before G04's live part. The shared-folder wording at plan line 99 ("keeps G02 then G04") agrees with this order.
- **Reset rule.** A later `ready` empties `/tmp` (plan line 102). In a pass where G02 Step 3 did not run, or in a later pass, G04 Step 3 still runs normally. The clause does not leave G04 without a fixture.

Note-level items (form only; nothing named rests on them):

- **N1, Note:** "in the same pass" is not defined in the plan. The surrounding bullet ties each reuse run to a `ready`, and a `ready` empties `/tmp`, so "pass" reads as "between two `ready` runs". Anchor: plan line 102.
- **N2, Note:** the trailing "(R1:F1)" is a review id left in plan text. It changes no behaviour and no value a program reads.

## Follow-up candidates

- Optional wording: replace "in the same pass" with "since the last `ready`" in plan line 102.
- Optional wording: drop "(R1:F1)" from the plan line, since `artifacts/revision-log.md` already records the fix map.

## Remaining or rejected Medium ids

- R1:F1 is repaired and was not re-graded.
- The six unreadable Medium findings of `.dev/reflect/pre-workflowSource2-20261220171904/REPORT.md` are recorded in the revision log as unresolved, not repaired. They are reported as open and were not graded.
- The review report names 7 Medium findings. R1:F1 is the only one the repair pass addressed.

verdict: PASS

## Coverage

- Read the full diff file and `artifacts/revision-log.md`.
- Read the candidate plan at lines 85-104 (Tasks 5 and 6) and grepped it for every mention of `d06` and G04.
- Read `docs/testing/release/G02-plan-implement.md` lines 70-104 and `docs/testing/release/G04-troubleshoot-analyze.md` lines 40-69.
- Read `docs/testing/v5.0.0/user/D06-plan-implement-review-cap.md` lines 55-89.
- Not covered: unchanged parts of the plan outside Tasks 5 and 6, and the earlier review reports. The brief limits this review to the changed hunk and what it depends on.

## Findings block

```findings-v1
{"id": "F1", "severity": "MINOR", "blocking": false, "category": "other", "anchor": "G04 Step 3 is skipped when G02 Step 3 ran in the same pass", "refs": [], "claim": "Note: 'the same pass' is undefined (it reads as 'since the last ready', which empties /tmp), and the trailing review id (R1:F1) is stray text; behaviour is correct against the G02, G04 and D06 sources."}
```
