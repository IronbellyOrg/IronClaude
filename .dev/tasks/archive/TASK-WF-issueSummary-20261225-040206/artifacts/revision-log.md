# Revision 1 log

- old package: TASK-WF-issueSummary-20261225-031620
- new package: TASK-WF-issueSummary-20261225-040206
- old plan sha256: fca8d79f6a7ee388483f5c72781005e0754a44e52b2301fd31ea4c671a68ccf0
- review report: .dev/reflect/pre-issue-775-20261225032113/REPORT.md
- finding_counts: {"blocking": 7, "label_high": 0, "medium": 4, "note": 4}

## Fix map

## Fix map

```fixmap-v1
{"id": "M1", "action": "applied", "reason": "Line 50 (Task 1 check) now counts only entries outside the package that were not there when the task started."}
{"id": "M2", "action": "applied", "reason": "Lines 60 (guide wording), 62 (issue form paragraph) and 69 (Task 2 check) now say a new comment or a later edit cancels according to who wrote the comment, not who edited it."}
{"id": "M3", "action": "applied", "reason": "Lines 152 and 154 (Task 5 work) and 163 (Task 5 check) now cover the guide sentence near line 310 and the design sentence near line 1002."}
{"id": "M4", "action": "applied", "reason": "Lines 110 (per-call timeout), 120 (one 240 s deadline inside the 255 s child limit), 135 (new check), 150 (new limit) and 161 (limit count removed) bound the notice step."}
{"id": "M5", "action": "applied", "reason": "Lines 21, 38, 40, 49 and 81 make the owner's yes count only when it answers a message stating the first-batch effect, and allow sending one new Q1 message that states it."}
{"id": "M6", "action": "applied", "reason": "Lines 114 (re-read the newest approval event before posting, with failure handling), 116 (rate limit), 124 (tests), 132 (check) and 150 (remaining window) stop a notice on a fresh approval."}
{"id": "M7", "action": "applied", "reason": "Line 15 (goal) and line 150 (limits) now state that two overlapping runs on one machine can post twice."}
```
