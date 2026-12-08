# Refactoring plan (run 2)

Base: reviewer 3 card (variant 3). Merge by the orchestrator (no `merge-executor` agent was used; disclosed in the return contract).

## Non-base strengths to integrate

| Source | Item | Target in base | Rationale (debate) |
|---|---|---|---|
| V1 | Task 7's guard-refused ordering concern (R1-F4) | Replaced by Blocking B3 after the invariant probe showed rule 1 comes first and a guard-refused body has no contract | Round 1 and 2, INV-001 |
| V1 | Task 1 `contract_status` wording (R1-F5) | Note N3 | Round 1 DP-10 |
| V2 | "Named in the brief" also reads the result body (R2-F2) | Medium M2 | Round 2: V2 moved it to Medium |
| V2 | Fallback activation, sweep-root layout (R2-F1) | Medium M1, with the Orca-path half marked INFERRED | Round 2: V1 conceded the code fact, kept Medium |
| V2 | Storage-ancestor symlink (advocate NEW-1) | Medium M5 | Round 2: all three agree Medium |
| V3 (base) | Task 10 new-Run rule; Task 6 vs Task 5; shared reasons; `--from` wording | B2, B1, M3, M4 | Round 2 |

## Base weaknesses

- V3 graded Task 6 vs Task 5 and the new-Run rule Blocking: kept. V3 graded the real-clock trap and the slack circularity Medium: both moved to Note after Round 2.

## Changes not being made

- V2's Blocking grade for fallback activation, shared reasons, `--from` wording and the conflict force: not taken; every advocate except V2 graded them Medium and V2 itself moved four of them to Medium.
- V3's Medium for the real-clock trap: not taken (Note).
