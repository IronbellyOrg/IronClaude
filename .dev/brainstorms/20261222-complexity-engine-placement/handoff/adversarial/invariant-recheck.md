# Invariant Probe Results

## In plain words

Background: This recheck covers only the seven previously open findings. The final proposed rules answer those counterexamples. No scoring experiment or implementation was assessed.

What each answer does: No answer needed.

Risks: Before scoring, specify and freeze evidence support and severe-conflict rules, verify what each reader received and prove private answers are inaccessible. The separate filing problem remains open: a comment can fail after creation. Scoring cannot recover the original record (round3-V2.md:20; round3-V5.md:20).

## Round 2.5: Fault-Finder Analysis, rechecked after final arguments

| ID | Category | Assumption | Status | Severity | Evidence |
|----|----------|------------|--------|----------|----------|
| INV-002 | state_variables | One filing score can seed every replay of the same evidence. | ADDRESSED | HIGH | A supported 2-to-1 split settles under majority but stays unresolved under the disagreement rule. An unrelated edit preserves both outcomes separately. Claim must match the original method, rule, reader assignment, repeat, rubric and filing revision. A missing or mismatched record means a claim miss, not a borrowed result. A skipped reader is not an agreeing reader (round3-V2.md:9; round3-V3.md:9; round3-V5.md:9). |
| INV-004 | guard_conditions | Three identical factor scores mean no material conflict remains inside that factor. | ADDRESSED | HIGH | Three scores of 1 cite publication, changed checks and unattended operation separately. The revised rule checks the statements against the same requested work before voting. With other factors totaling 3, three concurrent effects trigger Medium in the illustration; mutually exclusive alternatives do not add up. If both readings remain possible, withhold rather than accept Simple. This handles cited conflicts, not facts missed by every reader (round3-V2.md:10,31; round3-V4.md:10; round3-V5.md:10; ENGINE-EXPLAINED.md:34,47-51). |
| INV-006 | count_divergence | Three calls to one model versus three to different models measures the gain from adding readers. | ADDRESSED | HIGH | A mixed triple can beat a same-model triple even when one reading beats both. The selected test compares a preselected single reading with three of that model, then compares triples for diversity, then varies only the rule on identical replies. Repeat whole groups equally for stability. Pooling the three stability repeats into one triple would leave just one group, so the alternative shorthand is not equivalent (round3-V1.md:11,52; round3-V2.md:11,19,45; convergence-round3.json:145-161). |
| INV-008 | collection_boundaries | Complete triples alone suffice to estimate every method’s usable coverage. | ADDRESSED | HIGH | Two readers agree, no further check triggers and the third abstains. The designated single and agreeing pair can answer; the three-reader vote cannot. Keep all cases and slot outcomes, distinguish not required from missing, and record the unseen warning as unknown. Count warnings separately from correctness, without projecting complete cases onto missing ones (round3-V2.md:12; round3-V3.md:12,14; round3-V4.md:12). |
| INV-009 | interaction_effects | A count-only change cannot make a previously harmless evidence gap decisive. | ADDRESSED | HIGH | In the illustration, totals 5 and 6 both give Simple. One extra counted point makes 6 and 7 possible. Carrying the unsupported alternative and rechecking all combinations, conflicts and serious warnings now withholds the claim. No new reading or challenge is allowed on unchanged evidence (round3-V2.md:13; round3-V3.md:13; round3-V5.md:13). |
| INV-010 | interaction_effects | Matching the final reader and disputes alone isolates the effect of seeing opposing arguments. | ADDRESSED | MEDIUM | If the disputed scores are 0 and 2 but 1 is right, both the blind and exposed reader can now choose 1. They face the same evidence, quotation and abstention rules. If allowed answers differ, report only the combined effect. This needs a live comparison, not replay (round3-V2.md:18; round3-V3.md:15; round3-V5.md:15,20-21). |
| INV-012 | sufficiency_challenge | A verified level identifies which individual answers were right. | ADDRESSED | HIGH | In the parallel proposal §1, both (yes, no) and (no, yes) yield Medium. Independent outcome checks, scope attribution, verified citations and sealed references (CONSOLIDATED-APPROACH.md:24-25) support a level comparison. A second check requires evidence for the exact factor, question and scope before crediting dissent or a changed answer. Without it, report unresolved factors and reference coverage, score the verified level only and count warnings as rule triggers, not correct answers (round3-V2.md:14; round3-V3.md:14; round3-V5.md:14). |

## Summary

- **Total findings**: 7 rechecked (6 HIGH, 1 MEDIUM, 0 LOW)
- **ADDRESSED**: 7
- **UNADDRESSED**: 0
  - HIGH: 0
  - MEDIUM: 0
  - LOW: 0
- **Open HIGH IDs**: None among the seven scoring findings.
- **Residual disagreement**: The final tally settled 19 of 19 points, 18 unanimously. Only section order drew a dissenting vote (convergence-round3.json:2-7,19-35). The arguments still differ on testing without a safeguard and when to test specialists or challenges. Keep safeguards fixed for the main comparison. Deferring live tests may leave those effects unknown; replay cannot rule them out (round3-V2.md:19-21; round3-V4.md:25; round3-V5.md:21).
- **Verdict**: PASS for the revised comparison design on these seven findings only. This does not establish accuracy or readiness to score.
