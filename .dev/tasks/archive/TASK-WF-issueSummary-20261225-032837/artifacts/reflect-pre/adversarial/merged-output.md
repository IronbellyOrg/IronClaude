<!-- Provenance: This document was produced by /sc:adversarial -->
<!-- Base: Variant 1 (sonnet:analyzer) -->
<!-- Merge date: 2026-12-27 -->

# Merged pre-execution review of the issue 716 leftovers plan

**Verdict: FAIL.** 7 findings, 2 blocking (M1, M2). fallback_mode: true (the second debate round and the hidden-assumption check were run by one agent).

A finding blocks only when fixing it changes what gets built or what a named check accepts, when a required step is missing, or when following the text is unsafe.

## Blocking

<!-- Source: Base (original, modified) - F1, Change #1 -->
### M1 (MAJOR): an existing test will fail and no task updates it

- **Why it blocks:** a step is missing and a named check cannot pass (plan line 145).
- **Evidence:** `tests/skills/test_coordinator_decide_step.py:111` asserts three table rows; plan lines 68 and 81 make six. Lines 116 and 119 pin phrases Task 2 rewrites.
- **Repair:** in Task 2, update that test (row count 6; keep or update the two phrases) and add it to Task 2's list of files that must pass.

<!-- Source: Base (original, modified) - F2, Change #2 -->
### M2 (MAJOR): the result reference file would still say the Run id field waits for issue 786

- **Why it blocks:** it changes what the builder writes; the instruction (plan line 72) and the check (plan line 82) pull against each other.
- **Evidence:** `refs/return-contract.md:34` keeps "Do not add either one before those issues land."
- **Repair:** have Task 2 also rewrite that sentence so it covers only the `round` field.

## Not blocking

<!-- Source: Base (original, modified) - F3, Change #3 -->
### M3 (MAJOR): two other user guides stay out of date

`docs/user-guide/flags.md:323` and `docs/user-guide/orchestrator-mode.md:105` still say only Wave 0 is built. Worth adding to Task 6; no named check depends on it.

<!-- Source: Base (original, modified) - F4, F5, Change #4; F6 (original) -->
### M4, M5, M6 (MINOR)

- M4: the guide's quoted sentence "Wave 0 is built." is not word for word in the command file (line 16). Task 6's fallback covers it.
- M5: plan lines 62 and 63 give no way to tell a first start from a resume. Always rebinding is safe.
- M6: plan line 99 does not say how the proxy port is read.

<!-- Source: Variant 2 (haiku:qa), F1 - merged per Change #5 -->
### M7 (MINOR)

Two rows of the review's own coverage matrix (INF-015, INF-022) name the wrong task. This is not a fault in the plan.

The full claims and line citations are in `merged-verdict.yaml` beside this file.
