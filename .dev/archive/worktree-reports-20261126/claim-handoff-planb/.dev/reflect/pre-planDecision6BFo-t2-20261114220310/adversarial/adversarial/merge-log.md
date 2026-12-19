# Merge Log

Executor: the orchestrator wrote merged-findings.md directly; the merge-executor agent was not dispatched (fallback; the merge is a table of ruled findings, with no document to splice).

| Step | Change | Source | Result |
|---|---|---|---|
| 1 | Base = V3 findings F1-F9 | V3 | M1, M2, M4, M12, M14-M17 kept; F5 as M13 minor |
| 2 | Merge V1 F1 into V3 F3 | V1, V3 | M4 |
| 3 | Add V2 F2 second half as M3 | V2 | PARTIAL medium |
| 4 | Add V2 F1, F3 as M5, M6 with severity downgraded | V2 | PARTIAL |
| 5 | Add V1 F2, F3, F4 as M7, M8, M9; reject V1 F5, F6 | V1 | M7, M8 PARTIAL minor, M9 CONFIRMED minor, M10, M11 REJECTED |
| 6 | Provenance tags and "Raised by" column | all | done |
| 7 | Validation: 17 IDs contiguous, every row has verdict, severity, task, citation, fix, source | | pass |
| 8 | Contradiction re-scan: overall FAIL consistent with M1, M2 blocking | | pass |
