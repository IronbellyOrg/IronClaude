# Re-review 2 of 3: plan TASK-WF-issueSummary-20261204-064938 against baseline TASK-WF-issueSummary-20261204-061559

Saved by the orchestrator from the reflect-reviewer's reply (opus alias, read-only), condensed. Candidate sha256 51b3f6e6d878a849dbdc76c3f3dcb36f9a5672925762753cbe33b234bb8542a4; baseline sha256 8f0f5b4a3f21b579c67432acbdcd2a4c4524e59e729d0349476de923ba32aef4.

**Verdict: FAIL.** B1, B2 and B3 of the prior report are resolved. One new Blocking finding was introduced by the B3 fix.

## Prior blocking findings

| id | status | evidence |
|----|--------|----------|
| B1 | resolved | candidate:101 allows the Task 6 text for a row with no `dispatch_ended` or no `dispatch_started`; candidate:112 has Task 6 update the affected tests |
| B2 | resolved | candidate:27 lists the second-Run decision with WORKER-CONTRACT.md:95-99; candidate:171 never creates a Run and stops blocked; candidate:175 names the bound Run |
| B3 | resolved | candidate:127, 129 replace the guard-refused-with-kept-copy test with a guard-refused row with no contract (WORKER-CONTRACT.md:327) |

## New findings

| id | grade | claim | citation |
|----|-------|-------|----------|
| NB-1 | Blocking (Decision), label HIGH | The new Task 7 test says a kept `blocked` copy with "a settled Orca outcome" is classified `blocked_contract` (waiting) by rule 1. The plan's own conflict rule (candidate:127) forces any kept copy that disagrees with a settled Orca outcome to could not determine; `blocked` maps to Orca `failed` (classify.py:123-128), so with Orca `succeeded` or `partial` rule 1 returns waiting and `classify` then forces the row to the fallback. The test fails for two of three settled outcomes, and the acceptance check "each case above passes" (candidate:132) rests on it. Fix: say "with Orca outcome `failed`" and add a case where a kept `blocked` copy with Orca `succeeded` is a `NOTE_KEPT_CONFLICT` row. | candidate:127, 129, 132; classify.py:103, 118-119, 123-128, 225-252, 446-454, 457-479; tests/sweep/test_classify.py:147-149, 790 |
| M-1 | Medium | The scope line (candidate:19) and Task 10's heading (candidate:167) still say "a new Run"; the body and acceptance (candidate:171, 175) use the bound Run; the plan does not say it reads issue-body.md:72 that way. | candidate:19, 27, 167, 171, 175 |
| N-1 | Note | "if the owner wants one, stop this task as blocked until the owner decides in chat" is circular (candidate:171). | candidate:171 |
| N-2 | Note | Task 5's acceptance points forward to a Task 6 text, and Task 6 updates "Task 8 tests" that depend on Task 6 (candidate:101, 112, 138). | candidate:101, 112, 119, 138 |
| N-3 | Note | "no kept copy is read for it" holds because keep cannot copy a contract that does not exist, not because code checks it (candidate:94-96, 127, 129). | candidate:94-96, 127, 129 |
| N-4 | Note | The owner-decision list still leaves out Task 7's stricter rule for kept copies (carried from Note N8). | candidate:27, 127 |

```findings
blocking: 1
label_high: 1
medium: 1
note: 4
verdict: FAIL
B1: resolved
B2: resolved
B3: resolved
new_blocking: NB-1
```
