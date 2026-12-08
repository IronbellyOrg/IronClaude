# Invariant Probe Results

## Round 2.5 — Fault-Finder Analysis

The fault-finder was a read-only agent that advocated for no variant. In its output, Status means the status against the PLAN. "After merge" means whether the merged card's consensus now carries the item. For the gate that counts, see the Reconciliation section.

| ID | Category | Assumption | Status | Severity | Evidence | After merge |
|----|----------|------------|--------|----------|----------|-------------|
| INV-001 | sufficiency_challenge | Fixing Task 3's event alone lets a working C5 pass | UNADDRESSED | HIGH | net.py:18 `*/5` wall-clock trigger with no phase link to the sleep start. Worker lag d comes from harness.py:328 (6 s), harness.py:340-358 (first-run loop, 45 s cap) and test_terminal_asks_real.py:137 (marker wait up to 180 s). `delivered_at` is the pass-start `now` (commands.py:52, relay.py:233,241, store.py:197), and the sweep can take up to 110 s (relay.py:27-28). Usable span under the two-condition check is about 35 s of each 300 s, so about 10-15 % of working runs pass | Carried as merged finding M2 (Blocking) |
| INV-002 | sufficiency_challenge | The 600000 ms Bash timeout covers the C5 sleep, so the window really is 240 s | UNADDRESSED | HIGH | harness.py:67-70 ties the 600000 ms timeout to `orchestration check --wait` only. test_terminal_asks_real.py:366-367 gives no timeout. harness.py:173-184 sets permissions only. The 120 s default is the fault-finder's own knowledge and is not in the repo | Carried in M2 |
| INV-003 | sufficiency_challenge | First-line comparison alone removes both the duplicate and the "Use A" hiding | ADDRESSED only if both sides are cut to their first line before the whitespace collapse | MEDIUM | asks.py:107, :136, :213 (a quoted `--question` can span lines) | Carried in M3's consequence |
| INV-004 | sufficiency_challenge | Raising ADMIT_* alone makes the lifted budget effective | UNADDRESSED | HIGH | budget.py:153,158 (admit); harness.py:548; budget.py:146,148 (record caps); budget.py:165 and test_terminal_asks_real.py:74-75 (two failures halt the suite and skip later cases) | Carried as M4 and M6 (Blocking) |
| INV-005 | interaction_effects | The two-condition check coexists with the 90 s wait and the single-relay assert | PARTLY ADDRESSED | MEDIUM | The open-window unit test describes a state that cannot occur at assert time. An "indeterminate" outcome has no Task 8 row (plan:117) or spec outcome (source.md:11), and its AssertionError counts toward the failure cap (test_terminal_asks_real.py:84-89). The fixture at test_harness.py:381-394 has no timestamps | Carried in M1's consequence |
| INV-006 | interaction_effects | A longer sleep (the fix for INV-001) fits the other plan parts | UNADDRESSED | MEDIUM | It needs an explicit timeout of at most 600000 ms in the prompt (test_terminal_asks_real.py:366), a new needle for Task 2's exact match, and a delivery of about 515 s against DELIVERY_LIMIT_S 600 (harness.py:50). wait_relay waits 720 s (harness.py:520) | Carried in M2 and M7 consequences |
| INV-007 | interaction_effects | Task 7's environment variables leave the free tests unchanged | UNADDRESSED | LOW | test_budget.py:19-30,55-62 change meaning if the caps are read at import time and the variables stay exported. plan:107 contradicts itself. harness.py:526-529 carry-over variables are not named. `take_retry` is called only from test_budget.py:70 | Carried in M9 and M10. The import-time hazard is not promoted (see below) |
| INV-008 | state_variables | Task 4's earlier start time is safe | ADDRESSED | LOW | harness.py:470 filters the real-home folder of a unique scratch worktree | Listed under "Checked and found sound" |
| INV-009 | count_divergence | Task 8 cleanup acceptance detects a leftover automation | UNADDRESSED | HIGH | harness.py:441; test_harness.py:275 asserts the name starts with `ironclaude-ask-net-c5-`; net.py:60 (global list); harness.py:489-491 (in-test check by id) | Carried as M5 (Blocking) |
| INV-010 | guard_conditions | Task 2's exact match is a harmless tightening | UNADDRESSED | MEDIUM | `sleep 240 && echo done`, `timeout ...` or `cd ... && sleep 240` gives None, so the case fails falsely at test_terminal_asks_real.py:378 | Carried as M7 (Medium) |
| INV-011 | collection_boundaries | A delivery time from the ledger is exact | UNADDRESSED | LOW | commands.py:18-19 (rounded to the second; a lower bound). The window helper must pair the tool use and the result by id | Carried in M1's consequence |
| INV-012 | sufficiency_challenge | Task 6 fails fast | UNADDRESSED | LOW | harness.py:515-522 still waits 720 s | Carried as M12 (Note) |

## Summary

- **Total findings**: 12
- **ADDRESSED (against the plan)**: 1 (INV-008). INV-003 and INV-005 are partly addressed.
- **UNADDRESSED (against the plan)**: 9
  - HIGH: 4 (INV-001, INV-002, INV-004, INV-009)
  - MEDIUM: 2 (INV-006, INV-010)
  - LOW: 3 (INV-007, INV-011, INV-012)

## Reconciliation with the consensus (invariant gate)

The gate asks whether the debate consensus leaves a HIGH violation unhandled. Each of the four HIGH items is now a Blocking finding in the merged card:
- INV-001 and INV-002 are M2. The fault-finder's computation settled the U-001 split as Blocking.
- INV-004 is M4 and M6.
- INV-009 is M5.

No HIGH item is left outside the merged card, so the gate count of HIGH plus UNADDRESSED is 0 after reconciliation. MEDIUM items INV-006 and INV-010 are logged as warnings and carried in M2 and M7.

## Fault-finder NEW items and their disposition

- **NEW-1**: the "indeterminate" C5 outcome has no Task 8 row. It is a constraint on the merged fix, not a defect in the plan, so it is folded into M1's consequence and not promoted.
- **NEW-2**: the sleep needs an explicit timeout, and the `delivered_at` lag behind the tick is about 60 s. Variant 3 F2 already names the explicit timeout, so this is folded into M2 as evidence. The 120 s default timeout is not proven from the repo.
- **NEW-3**: the free tests depend on the environment when the cap variables stay exported. This depends on how Task 7 is implemented (import-time reading), and no plan line requires import-time reading. Not promoted. It is recorded as an observation under M10.
