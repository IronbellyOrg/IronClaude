review: 3 of 3

# Re-review of the repaired plan (scope: changed lines plus prior blockers)

Candidate: `.dev/tasks/to-do/TASK-WF-issue774Fixes-20261203-141325/TASK-WF-issue774Fixes-20261203-141325.md`
Baseline: `.dev/tasks/archive/TASK-WF-issue774Fixes-20261203-140006/TASK-WF-issue774Fixes-20261203-140006.md`
Prior report: `.dev/tasks/archive/TASK-WF-issue774Fixes-20261203-140006/artifacts/reflect-1/REPORT.md` (review 2 of 3)
Reviewer: one `reflect-reviewer` agent (sonnet class requested; read-only, ran no commands). Its text is saved here in condensed form by the orchestrating session; the full diff is `artifacts/plan.diff`.

## Evidence block (from artifacts/plan.diff)

BEFORE (baseline) and AFTER (candidate) changes:

- slug line: `TASK-WF-issue774Fixes-20261203-140006` became `TASK-WF-issue774Fixes-20261203-141325`.
- Task 1 body, added: `Make the S3 row (line 159), the S6 row (line 162) and the "stall proof" wording at lines 85 and 87 agree: none may allow L4 after an ended turn alone, line 199 must not count a final agent turn without worker_done as positive proof, and such a worker goes to the person (L5).`
- Task 1 diff bullet: hunks allowed "only in lines 196-201 ... and at the Never bullet (line 442)" became "only in lines 85, 87, 159, 162 and 196-201 ... and at the Never bullet (line 442)".
- Task 5: the line list gained 665, 864 and 1748 with the sentence "Lines 665, 864 and 1748 repeat the restart cap ("rolling 60"): restate it as five restarts per worker counted across the lineage, no hourly limit."; a new acceptance bullet: `grep -n "rolling 60" docs/architecture/SUPERVISED-ORCHESTRATION-TECHNICAL-REFERENCE.md` finds nothing.
- Task 8: the grep pattern `always passes none` became `always passes .--pipeline none`.

## Prior blocking findings

- C-101: resolved. Task 1 now covers the S3 row (:159), the S6 row (:162), the "stall proof" wording at :85 and :87 and the proof at :199, and its diff check allows those hunks. Lines 48, 131 and 345 say only "Orca's stall proofs" and inherit the redefinition at :199. No conflict with Task 1's bullets or with Task 2.
- C-102: resolved. The new pattern matches the stale text (line 87 reads "the issue watcher always passes `--pipeline none`"; the dot matches the backtick); the six lines 21, 43, 45, 66, 78, 87 all contain it, so the grep can fail before the edit.
- C-103: resolved. Task 5 lists :665, :864 and :1748 and adds the `rolling 60` grep; those are the only three lines with "rolling 60" in the architecture reference.

## Follow-up candidates (none blocking)

- F1 (Medium): an implementer who follows Task 1 may reword the "stall proof" sentences at lines 85, 87 and 199 and break pins at `tests/skills/test_worker_contract.py` lines 229, 237 and 448, because the plan does not say to keep those phrases; Task 16's test run would catch it.
- F2 (Medium): line 864 of the architecture reference still lists "a transcript whose final agent turn sent no `worker_done`" as a positive stall proof, and Task 5 restates only the cap, so that row would contradict the revised line 199.
- F3 (minor, inherited C-104): "lines 443-447" in Task 16 still includes the dict key at 443 and the L1 pin at 446, and does not say to keep the pin at 448.
- C-105, C-106 and C-107 from the prior report are unchanged Medium findings; they were not re-checked.
- No newly discovered older severe defect.

## What was covered

The candidate in full and plan.diff; the prior report in full; WORKER-CONTRACT.md lines 75-94 and 155-205 plus greps for "stall proof", "ended turn", "rolling 60" and "per lineage"; the pins in tests/skills/test_worker_contract.py at lines 228-241, 425-459 and 4595-4609; the pattern hits in docs/designs/sc-issue-claim-pipeline-flag.md; architecture reference lines 665 and 1748 and the grep output for 864. Not re-read: the live text of lines 21, 43, 45, 66 and 78 of the design doc.

## Findings block

```findings-v1
{"id": "F1", "severity": "MINOR", "blocking": false, "category": "missing-requirement", "anchor": "line 199 must not count a final agent turn without `worker_done` as positive proof", "claim": "Rewording lines 85, 87 and 199 can break the pins at test_worker_contract.py lines 229, 237 and 448 because the plan does not say to keep those phrases, so the failure surfaces only in Task 16."}
{"id": "F2", "severity": "MINOR", "blocking": false, "category": "missing-requirement", "anchor": "restate it as five restarts per worker counted across the lineage, no hourly limit", "claim": "Line 864 of the architecture reference keeps listing a final agent turn without worker_done as a positive stall proof, and Task 5 restates only the cap, so that row contradicts the revised line 199."}
{"id": "F3", "severity": "MINOR", "blocking": false, "category": "other", "anchor": "replace the pin at lines 443-447", "claim": "The range includes the dict key at 443 and the L1 pin at 446 and does not say to keep the pin at 448, so an over-wide replacement drops live pins (inherited C-104)."}
{"prior": "C-101", "status": "resolved"}
{"prior": "C-102", "status": "resolved"}
{"prior": "C-103", "status": "resolved"}
```

Verdict: PASS
