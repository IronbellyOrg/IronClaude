# Error codes

The 32 codes. The long sentences (meaning, what the person is told, the plan-run and S9 variants) are in `data/error-codes.json`. Exit "none" means no block is printed.

| Code | Exit | Kind | Steps |
|---|---|---|---|
| `E-CLK-NOT-A-PERSON-SESSION` | none | stop-no-block | before S0 |
| `E-CLK-RUN-NOT-FOUND` | 2 | stop | before S0 |
| `E-CLK-RUN-LOCKED` | 4 | stop | any writing step |
| `E-CLK-CONFIG-MISSING` | 2 | stop | S0 |
| `E-CLK-CONFIG-INVALID` | 2 | stop | S0 |
| `E-CLK-NO-TOKEN` | 2 | stop | S0 |
| `E-CLK-PLAN-NOT-READY` | 4 | stop | S0, every resume |
| `E-CLK-PLAN-SHAPE` | 2 | stop | S0, S2 |
| `E-CLK-NEEDS-PLAN-SKILL` | 2 | stop | S0 |
| `E-CLK-AUTH` | 4 | stop | any step with a ClickUp call |
| `E-CLK-LIST` | 2 | stop | S0 |
| `E-CLK-NO-DUE-DATE` | 2 | stop | S0 |
| `E-CLK-WRITER` | 4 | stop | S0 |
| `E-CLK-STATE-INVALID` | 4 | stop | S0 to S9 |
| `E-CLK-ITERATION-KEY` | 5 | wait | S0 of a plan-run start |
| `E-CLK-PREVIOUS-MISSING` | 2 | stop | S0 |
| `E-CLK-IMPORT-UNMATCHED` | 4 | stop | S0, S2 |
| `E-CLK-PAGE-CAP` | 3 | stop | S1, S2, S6, S9 |
| `E-CLK-RATE-LIMITED` | 3 | stop | S0, S1, S6 to S9 |
| `E-CLK-READ` | 3 | stop | S0, S1, S6 to S9 |
| `E-CLK-AMBIGUOUS` | 5 | wait | S2, S6 |
| `E-CLK-WORKER-STALLED` | 4 | stop | S3 |
| `E-CLK-TEXT-CHECK` | 4 | stop | S3 |
| `E-CLK-APPROVAL-REFUSED` | 4 | stop | S5, C-0 probe write half, C-0 probe-delete line |
| `E-CLK-APPROVAL-STALE` | 4 | stop | S6 to S8, probe --cleanup |
| `E-CLK-NOT-APPROVED` | 4 | stop | S6 to S8, probe --cleanup |
| `E-CLK-DELETE-REFUSED` | 4 | stop | C-0 probe, probe --cleanup |
| `E-CLK-UNMAPPED-MATCH` | 4 | stop | S2, S6 |
| `E-CLK-WRITE-UNKNOWN` | 1 | stop | S6 to S8, C-0 probe |
| `E-CLK-WRITE-FAILED` | 1 | finding | S6 to S8 |
| `E-CLK-DRIFT` | 1 | finding | S6 to S8 |
| `E-CLK-DUPLICATE-FOUND` | 1 | finding | S9 |
