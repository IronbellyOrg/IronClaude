# Invariant Probe Results

## Round 2.5: Fault-Finder Analysis

One independent fault-finder (not an advocate) probed the agreed design in the scoring matrix of `debate-transcript.md`. "A" is today's third attempt. "B" adds the "what can be removed" rulings. The "hidden judge" is the reviewer neither side sees. The "in-run reviewer" is the review inside the third attempt that can trigger the one in-place repair. V1, V2 and V3 are the three `variant-*.md` drafts in this folder. Status and severity are the fault-finder's own, as returned.

| ID | Category | Assumption | Status | Severity | Evidence |
|----|----------|------------|--------|----------|----------|
| INV-001 | sufficiency_challenge | A FAIL means removal-first does not work; the line "B accepted at least as often as A" holds when B is no worse than A | UNADDRESSED | HIGH | Transcript, V1 and V2 Round 2 and row C-005: pass chances discussed cover only the size line. Fault-finder simulation (200,000 runs per setting, independent pairs, equal true acceptance): the acceptance line alone holds 56 to 58% of the time; with B smaller in every accepted pair, size and acceptance together pass 31% (64% acceptance) to 60% (81%); with B smaller 75% of the time, 19% to 38% |
| INV-002 | count_divergence | "17 of 24" and "71% of both-accepted pairs" are the same threshold | UNADDRESSED | HIGH | V2 Round 2 says "17/24 (71%)", V3 Round 2 says "at least 71%". 17/24 is 70.83%. With 24 both-accepted pairs one reading needs 17 wins, the other 18. The matrix says only "share rule" and does not record that the owner must see the change |
| INV-003 | guard_conditions | "Median at least 20% fewer added lines" and "median tokens no higher" each have one meaning | UNADDRESSED | HIGH | V1 line 145 uses a median of per-pair token ratios; row C-010 uses side-by-side medians; for added lines the matrix is silent. A pair where A adds zero lines divides by zero; only V3 line 31 handles it and that rule was not adopted |
| INV-004 | guard_conditions | Hidden checks plus the hidden judge can tell a good result from the failed attempt | UNADDRESSED | HIGH | Row C-002 says where checks come from, not what each must pass or fail on. V1 requires a fail on the failed attempt, V2 on the start files, V3 neither. V2's concession "tests plus reviewer together must reject the failed work" is not in the matrix |
| INV-005 | interaction_effects | Adding the repair changes nothing about seats or what is counted | UNADDRESSED | HIGH | The repair needs an in-run review, a probe and fix call and a fresh re-review (`refs/retry.md` lines 157 to 161). Row C-007 names no model for them and does not say whether the fixer sees the removal rulings. Row C-010 does not say that in-run review tokens count |
| INV-006 | sufficiency_challenge | The rulings block actually changes what B builds | UNADDRESSED | HIGH | Row A-003 tests only that prompts match apart from the block. No step checks that the block holds any removal or that the builder followed it. V2 line 143 names the risk and adds no measure |
| INV-007 | interaction_effects | The rule "the same large model never holds two seats in one test panel" is met | UNADDRESSED | HIGH | Both concrete proposals put Opus in one adviser seat and in B's helper seat (V1 lines 62 and 64; V2 Round 2 row C-007). No owner wording supports treating the helper as outside the panel |
| INV-008 | collection_boundaries | Leaving out broken pairs has no effect on the verdict | UNADDRESSED | MEDIUM | Row C-012 allows any number of left-out pairs. V2's cap (more than 3 excluded, V2 line 135) was dropped. No closed list says which outcomes are "broken" and which are "not accepted" |
| INV-009 | guard_conditions | The hidden judge passes its trial, or there is an agreed step when it does not | UNADDRESSED | MEDIUM | The full trial on 14 cases (V1 Round 2 concession) is not in the matrix. V1 says fix or stop, V2 line 132 drops the case. Dropping cases selects those where the judge agrees with history |
| INV-010 | state_variables | The freeze covers everything that defines A, B and the scorer | UNADDRESSED | MEDIUM | No matrix row says what is hashed. V1 line 161 and V3 line 45 list different sets. A depends on `refs/retry.md`, `refs/qa.md` and reused runner code, which can change when the branch takes in new work |
| INV-011 | state_variables | The saved snapshot archives last until the result is accepted | UNADDRESSED | MEDIUM | Row C-009 puts archives in an ignored folder inside this worktree; V1 line 80 says they vanish with the worktree; a merged worktree may be removed while its issue is open |
| INV-012 | count_divergence | The early PASS is well defined and saves paid runs | UNADDRESSED | LOW | Row C-003 does not say when it is checked or what "first 12" means with a left-out pair. V3 warns against combining it with the share rule. In the fault-finder's simulation it fires about 1% of the time at best |
| INV-013 | state_variables | The start files are still there to save | ADDRESSED | LOW | Rows X-003 and S-002 say save first. Time-critical: earliest cleanup risk 2026-12-26 |

## Summary

- **Total findings**: 13
- **ADDRESSED**: 1
- **UNADDRESSED**: 12
  - HIGH: 7
  - MEDIUM: 4
  - LOW: 1

## Gate result

CONVERGENCE BLOCKED: 7 HIGH-severity UNADDRESSED invariant(s) detected. Blocking items: INV-001, INV-002, INV-003, INV-004, INV-005, INV-006, INV-007. Depth is standard, so there is no third debate round. Each item is carried into `refactor-plan.md` as a required change to the merged specification, with the fault-finder's smallest fix:

| ID | Fix carried into the merge |
|---|---|
| INV-001 | State before the freeze the chance that the whole rule passes a truly better B. Owner decision needed: an allowance on the acceptance line, or a third result "inconclusive". Until decided, the specification marks it open |
| INV-002 | Freeze the integer test: wins x 24 >= 17 x both-accepted pairs, and both-accepted pairs >= 10. The owner sees the change before the freeze |
| INV-003 | Line cut = median over both-accepted pairs of (A minus B) divided by A; a pair with A at zero counts as a cut of zero. Token line = median of B against median of A over both-accepted pairs, named as such |
| INV-004 | A case is valid only if checks and judge both accept the historical accepted files, and every blocking fault of the second review is rejected by a named check or by the judge |
| INV-005 | Freeze a model for the in-run reviewer, fixer and re-reviewer that differs from the hidden judge; count their tokens in both sides; state that they see the same inputs on both sides and what B's fixer sees of the rulings |
| INV-006 | Record for every B run the number of non-"keep" rulings and how many removed parts came back; the pilot must show at least one followed removal before the freeze |
| INV-007 | The helper gets a model that holds no other seat in the run, or a small model |
| INV-008 | Closed list of "broken" outcomes (wrong model, outside read, service error, missing usage); all else is "not accepted"; no verdict after more than 3 left-out pairs |
| INV-009 | Trial the judge on all cases; one prompt fix using pilot cases only; stop if it still misses more than a frozen number of grades |
| INV-010 | Hash every file the runner reads; fail on any unlisted input |
| INV-011 | A second copy of the archives outside the worktree, hashes in the committed manifest |
| INV-012 | Drop the early PASS; size for up to 24 pairs with the reachability stop |

Not checked by the fault-finder: no snapshot was restored, no model was started, the case pool was not recounted. Its pass chances come from its own simulation, which ignores the line-cut and token lines and any link between runs of the same case.
