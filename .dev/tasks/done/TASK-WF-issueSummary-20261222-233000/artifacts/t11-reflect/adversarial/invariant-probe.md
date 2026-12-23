# Invariant Probe Results

## Round 2.5 - Fault-Finder Analysis

Fault-finder: one independent general-purpose subagent (read-only, not an advocate). Input: the emerging consensus after Round 2 (15 of 15 points agreed), the debate transcript, diff-analysis.md, both variants, spec.md, tasklist.md and t1-card.md. Categories probed: the 6 categories of the skill (state_variables, guard_conditions, count_divergence, collection_boundaries, interaction_effects, sufficiency_challenge). The fault-finder cited line numbers inside debate-transcript.md; the orchestrator replaced those with section names below because the transcript was edited after the probe ran.

| ID | Category | Assumption | Status | Severity | Evidence |
|----|----------|------------|--------|----------|----------|
| INV-001 | state_variables | The ids the cards cite (INF-001, T1-F1, "the coverage matrix") resolve for a reader of the merged card | UNADDRESSED | MEDIUM | INF-001 is defined only in t1-card.md:22 and T1-F1 only in t1-card.md:46; both cards put INF-001 in `refs` (variant-1-original.md:21, variant-2-original.md:15); the schema calls `refs` "requirement ids" (sc-reflect-protocol refs/reviewer-spec.md:39). Round 2 conceded only the "coverage matrix" and "T1-F1" wording and never decided what the merged `refs` holds |
| INV-002 | guard_conditions | The blocking rule given to the advocates (Decision, Missing, Safety) is a real protocol rule and "Missing" covers a constraint the plan omits | UNADDRESSED | HIGH | The rule was passed to advocates without a source (Round 2 header); the orchestrator and fault-finder found it is not in the reflect skill text. Schema: MAJOR with `blocking:false` counts as medium (refs/reviewer-spec.md:82), so the FAIL verdict depends on the blocking flag; advocate confidence in that flag was about 70 and about 65 percent |
| INV-003 | state_variables | The two reviewers' agreement on F1 (0.85 each) is independent corroboration | UNADDRESSED | MEDIUM | Briefs carry a verbatim Tier 1 card excerpt (refs/reviewer-spec.md:37), so both reviewers saw the Tier 1 view of INF-001; the transcript admits the Round 2 tables match number for number and that V1 repeats Tier 1 findings, but does not say the F1 agreement is anchored on Tier 1 (fault-finder marked it "ADDRESSED (partly)"; recorded here as UNADDRESSED because the status column takes only two values) |
| INV-004 | count_divergence | Line counts, spans and coverage figures agree across the cards and the sources | ADDRESSED | LOW | Every cited line checks out (spec.md:7, 8, 12; tasklist.md:7, 10, 14, 17; t1-card.md:22, 46-49); coverage arithmetic holds (2/2 parsed, 2/3 = 0.6667 union, 1/3 = 0.3333 density, t1-card.md:28-34); V1's "13 lines" and "18 lines" counts (variant-1-original.md:9) include a trailing empty line, true counts UNVERIFIED |
| INV-005 | collection_boundaries | "The file-name half of spec.md:12 is touched by Task 1" means the file half is covered | UNADDRESSED | MEDIUM | spec.md:12 says "one Python file `greeting.py`"; Task 1 names the file (tasklist.md:7); Task 2 says "Extend `greet`" and names no file (tasklist.md:14), so a second file would pass both criteria (tasklist.md:10, 17); "half covered" overstates the coverage |
| INV-006 | interaction_effects | F1 (blocking) and F2 (note) are separable | UNADDRESSED | HIGH | The case for F1 is that the plan's checks would pass with an external import; F2 says no verifier command or test file is named (tasklist.md:9-17); a new criterion for the package ban needs a stated way to check it, so fixing F1 without F2 gives a criterion just as unprovable |
| INV-007 | sufficiency_challenge | "Adding an acceptance criterion closes F1 alone" and "F1 alone justifies FAIL" | UNADDRESSED | HIGH | Falsifiers: (a) the new criterion has no verifier (INV-006); (b) the "one file" half stays uncovered (INV-005; tasklist.md:14); (c) the FAIL verdict depends on the blocking grade, which Tier 1 graded Medium (t1-card.md:46) and A-003 ended as a TIE with "neither card justifies it" |

Counts per category (fault-finder): state_variables 2, guard_conditions 1, count_divergence 1, collection_boundaries 1, interaction_effects 1, sufficiency_challenge 1.

## Summary

- **Total findings**: 7
- **ADDRESSED**: 1
- **UNADDRESSED**: 6
  - HIGH: 3 (INV-002, INV-006, INV-007)
  - MEDIUM: 3 (INV-001, INV-003, INV-005)
  - LOW: 0

Gate result at the end of Round 2.5: CONVERGENCE BLOCKED: 3 HIGH-severity UNADDRESSED invariant(s) detected. Blocking items: INV-002, INV-006, INV-007. The orchestrator therefore ran one extra resolution round (Round 2.6) instead of declaring convergence.

## Round 2.6 - Resolution of the flagged items

Both advocates were asked, in parallel and read-only, to rule on INV-001, INV-002, INV-003, INV-005, INV-006 and INV-007 (RESOLVED, ACCEPTED-RISK or DISPUTE). The orchestrator also verified INV-002's source before the round: the Decision / Missing / Safety text is the quality-gate section of the active Pragmatic output style that all agents of this session run under (the cards' own "Blocking (Missing)" label uses it); the reflect skill does not define it and only consumes the resulting grades (sc-reflect-protocol SKILL.md:851, refs/reviewer-spec.md:82).

| ID | Variant 1 advocate | Variant 2 advocate | Resolution carried into the merge | Status after Round 2.6 |
|----|--------------------|--------------------|-----------------------------------|------------------------|
| INV-001 | RESOLVED: keep `refs:["INF-001"]`, add citation t1-card.md:22, replace "the coverage matrix" with "the Tier 1 coverage table (t1-card.md:9-24)" | RESOLVED: keep `refs:["INF-001"]`, name the pointer in the claim ("spec.md:12 constraint (INF-001 in t1-card.md:22)"), drop "the coverage matrix" | Keep `refs:["INF-001"]`; claim names spec.md:12 and points to t1-card.md:22; drop "coverage matrix" and "T1-F1" wording | ADDRESSED |
| INV-002 | DISPUTE (partly): the rule exists in the output style; the valid kernel is that blocking is a judgment; the merged verdict should name the Missing prong and its source | RESOLVED: verified downstream use (reviewer-spec.md:82, SKILL.md:851); merged text states the Missing prong it relies on (constraint named by the spec that tasklist.md:3 declares as its source; no criterion covers it) and admits the stretch | Merged verdict states the Missing prong, names the output-style source, and records the grade as a judgment of about 65 percent | ADDRESSED (residual judgment recorded) |
| INV-003 | ACCEPTED-RISK: do not count two confirmations; rest F1 on file evidence alone | RESOLVED: agreement is not independent; rest the verdict on spec.md:12, tasklist.md:7, :10, :17 | Merged verdict rests F1 on file evidence and states the two reviewers are not independent (both saw the Tier 1 excerpt) | ADDRESSED |
| INV-005 | RESOLVED: finding is right; reword to "Task 1 names `greeting.py` (tasklist.md:7), but no criterion checks that it is the only file, and no criterion checks the package ban" | RESOLVED: finding is right; "the plan names the file in Task 1 but states neither the one-file limit nor the package ban" | F1 claim covers both halves of spec.md:12; "half covered" is dropped | ADDRESSED |
| INV-006 | RESOLVED: keep F1 and F2 separate, F1 fix text says "name how to check it (see F2)" | RESOLVED: keep separate, F1 criterion must name its check (for example an import scan of greeting.py); F2 says it supports F1 | F1 and F2 stay separate with a cross-reference both ways | ADDRESSED |
| INV-007 | ACCEPTED-RISK, narrower claim: "closing F1 needs a criterion for the ban and for one-file, plus a stated check (F2)"; grade is a judgment | ACCEPTED-RISK (partly RESOLVED): "one checkable criterion covering both halves closes F1"; point (c) stays, a false FAIL costs one plan revision, a missed omission costs unchecked code | Claim narrowed as above; verdict FAIL kept with confidence about 65 percent, recorded as a judgment call | ADDRESSED (residual judgment recorded) |

After Round 2.6: count(HIGH + UNADDRESSED) = 0. The residual risk is one named judgment, recorded in the merged verdict: whether a spec constraint counts under the "Missing" prong ("named by the task, the template or the acceptance criteria"); the Tier 1 card graded the same gap Medium.
