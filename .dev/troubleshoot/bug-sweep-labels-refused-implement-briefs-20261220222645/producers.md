observation-kind: string

The observed datum is the label `frozen` (POLICY_FROZEN) and the evidence text "frozen plan: ...". Producers found by searching the repo for the token and the evidence text (markdown excluded).

## Producers

| id | line | statement | exit statement | before/after started marker | wall-time compatible | cheap observable | surviving |
|---|---|---|---|---|---|---|---|
| P1 | src/superclaude/cli/sweep/classify.py:308 | evidence = "frozen plan: contract worker_status failed with STOP code " | none taken before it for a failed contract with a non-empty `_freeze_codes` | n/a | yes | unit test classify() evidence | yes |
| P2 | src/superclaude/cli/sweep/classify.py:535 | return POLICY_FROZEN (failed + freeze codes) | none | n/a | yes | unit test policy_of() | yes |
| P3 | src/superclaude/cli/sweep/classify.py:539 | return POLICY_FROZEN (blocked + freeze codes or sc:implement command) | none | n/a | yes | unit test policy_of() | yes |

Row count 3 equals the hit count 3 (the `POLICY_FROZEN` definition at :102 is the value, not a producer). P1 and P2 share the `_freeze_codes` filter; P3 adds the implement-command fallback.

## Mechanism rows
