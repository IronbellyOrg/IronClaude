# Invariant Probe Results

## Round 2.5 — Fault-Finder Analysis

The fault-finder was a separate read-only agent. It read both round transcripts, the diff analysis, the plan, the spec and the code. It did not read the variant cards or the earlier merged card. The orchestrator re-checked every file:line it cites before promoting a NEW item; that check is noted in the last column.

| ID | Category | Assumption | Status | Severity | Evidence | Orchestrator check / promotion |
|----|----------|------------|--------|----------|----------|------|
| INV-001 | count_divergence | Consensus "C5 margin always passes for d <= about 100-120 s" | UNADDRESSED | MEDIUM | The sleep starts before the worker (tests/paid/test_terminal_asks_real.py:371-379). `delivered_at` is the send command's `now` (src/superclaude/cli/asks/commands.py:52, store.py:197), which comes after the automation's precheck (net.py:20 `PRECHECK_TIMEOUT_S`; relay.py:27 sweep up to 110 s) and agent start. The pass condition is w + U + e + 120 < 540, so the always-pass bound is w + e <= 120. A guaranteed pass needs e + r < 120, which nothing guarantees. | Folded into F3 (X-001). The grade stays Medium. The consensus wording is corrected in the merged card. |
| INV-002 | count_divergence | The workable sleep ceiling is 560-570 s | ADDRESSED | LOW | Delivery is S − w + r (tests/paid/timing.py:60-65; test_terminal_asks_real.py:122-128), so the ceiling is about 600 + w − r. The 560-570 s figure is a conservative guess, not a derived bound; S = 540 is safe. | Folded into F3 as a note. |
| INV-003 | state_variables | A ledger row with `delivered_at` exists when delivery succeeds | ADDRESSED | LOW | `ledger(suite)[ask_id]` (test_terminal_asks_real.py:100-101) raises KeyError, not AssertionError (:84-89). An `uncertain` row has no `delivered_at` (store.py:194-198). | Folded into the M1 and F2 fix guidance: read with `.get`. |
| INV-004 | guard_conditions | "Collect before the assert" alone fixes X-004 | UNADDRESSED | MEDIUM | Other early exits: test_terminal_asks_real.py:138, :378, :126-128, :384. The ledger file is outside the evidence (harness.py:550-571; test_terminal_asks_real.py:62, :100-101). `delivered_within_limit` is shared by C1-C4 and C6. | Folded into F2's consequence. F2 stays Blocking (a). |
| INV-005 | guard_conditions | The boundary rule misses only the `timeout` wrapper | UNADDRESSED | MEDIUM | Under plan:44 and timing.py:223, these also do not match: `sleep 540s`, `sleep  540` (double space), `bash -c 'sleep 540'` and `(sleep 540)`. Every miss is a recorded C5 FAIL (:378), never a false PASS. | Folded into F7 (C-004). The grade stays Medium. |
| INV-006 | interaction_effects | NEW: cutting to the first line BEFORE the strip (plan:30) keeps a prefix-only first line working | UNADDRESSED | MEDIUM | `_QUESTION_ARG` accepts a quoted multi-line value (src/superclaude/cli/sweep/asks.py:213). If the Bash question's first line is "DECISION NEEDED:", it strips to "" and is skipped by `not q` (asks.py:346). The result is a duplicate `rec:` ask; the old whole-text strip (asks.py:339, :234-236) handled this case. | Verified at asks.py:213, :234-236, :339, :346. Promoted as F13, Medium, fault-finder-raised. |
| INV-007 | state_variables | NEW: per-attempt cost totals from the evidence include all spend | UNADDRESSED | MEDIUM | `check_budget()` runs after the `yield` only when the case succeeds (test_terminal_asks_real.py:77-80). `save()` writes `total_usd` from the last check (harness.py:542-546, :552). C5's adopted automation sessions are counted only at the next admission (:78, :393-395). | Verified at test_terminal_asks_real.py:77-80, :90-91 and harness.py:552. Promoted as F14, Medium, fault-finder-raised. |
| INV-008 | collection_boundaries | "Rerun only the halted cases with `-k`" is well defined | ADDRESSED | LOW | The case that raised shows as failed and sets `halted` (test_terminal_asks_real.py:81-83). Only later cases skip (:74-75). Each rerun repeats setup (harness.py:247-304). A failed-case limit of at least 7 is correct (budget.py:163-166). | Folded into F8 and F4 as a note. |
| INV-009 | sufficiency_challenge | M2 is resolved by plan:60 | UNADDRESSED | MEDIUM | Things that could falsify it: the false arithmetic (INV-001); the model must pass the timeout (A-001; the prompt at test_terminal_asks_real.py:364-368 is its only carrier); the delay e (net.py:20; relay.py:27; commands.py:52); DELIVERY_LIMIT_S and the 720 s wait (harness.py:50, :515-522). Not falsified: the sleep does start before the worker (:371-379). | M2 stays resolved as a blocker. Its residual is F3, Medium. |
| INV-010 | sufficiency_challenge | M5 is resolved by `remove_net()` returning True or by a search of the global list | UNADDRESSED | MEDIUM | `install_real_net` raises before it sets `self.net_id` when the create reply has no id (harness.py:448-453). Then `remove_net()` returns True vacuously (harness.py:481-482), so `notes["automation_removed"]` is true. The `net.list_automations` call at harness.py:489-491 is outside any try. | Verified at harness.py:448-453, :481-482, :489-491. Promoted as F15, Medium, fault-finder-raised. M5 stays resolved. |
| INV-011 | interaction_effects | The Task 7 overrides leave the default budget tests intact | UNADDRESSED | MEDIUM | test_budget.py:19-30, :55-61, :64-68 hard-code the defaults. Plan:113 says only "the defaults with no variables set". | Folded into F6 (C-002). The grade stays Medium. |
| INV-012 | interaction_effects | Task 4's earlier start time works with the adopt filter | ADDRESSED | LOW | Suite sessions run under `iso_home` (harness.py:244-245, :465-470). A transcript with no usage fails closed (budget.py:114-116, :140-143). | Recorded under Checked and found sound. |

## Summary

- **Total findings**: 12
- **ADDRESSED**: 4 (INV-002, INV-003, INV-008, INV-012)
- **UNADDRESSED**: 8 (INV-001, INV-004, INV-005, INV-006, INV-007, INV-009, INV-010, INV-011)
  - HIGH: 0
  - MEDIUM: 8
  - LOW: 0

Invariant gate: there are no HIGH UNADDRESSED items, so convergence is not blocked. The gate logs a warning for the 8 MEDIUM UNADDRESSED items. Each one is folded into a merged finding or promoted as F13, F14 or F15.
