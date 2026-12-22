# Decide eval report (public)

freeze_root: e7f284a62f28bd37998c93f8e5c96a60515f6a1cb55bf29adc33cf1db64ffc22
study_id: owner30-s4
scored_at: 2026-12-21T18:17:58Z
Cases (n): 15; eligible cases (E): 15
Judge calibration passed: yes; isolation ok: yes

## What the eval can and cannot show at n = 15

**It can show:**
- A large difference between two arms. With the paired sign test, 6 cases going one way and none the other gives p = 0.031; 8 to 1 gives p = 0.039; 9 to 1 gives p = 0.021. Only when most of the cases where two arms differ go the same way does a difference register.
- Gross failure: an arm whose not-worse rate is far below the baseline's, or whose format failure rate is high.
- Whether an arm that differs from the owner tends to be judged better or worse, when that happens at least 6 to 9 times one way.
- Stability: how often an arm's three repeats agree.

**It cannot show:**
- Equivalence. "NOT SHOWN WORSE" means no difference was detected, not that none exists; with fewer than 6 cases differing in direction it prints as UNINFORMATIVE (FR-A-077). The width of a single rate's interval at n = 15 is about ±0.23 at 8 of 15 (0.30 to 0.75) and the interval for 10 of 15 is 0.42 to 0.85; two arms 2 or 3 cases apart cannot be told apart. A 7 to 1 split gives p = 0.070, not enough; 10 to 2 (12 discordant cases) gives p = 0.039.
- That a judge's "better" is truly better. Two small judges are a signal, checked by probes and by the `later_reversed` cases, not ground truth; Zheng et al. put a strong judge's agreement with humans at about 80 percent (research-deep, finding 2).
- Truth: the owner may have been wrong; agreement is a parity measure, and "better or worse" is one judge pair's opinion. The two judges' agreement and flip rates are reported so the reader can weigh it.
- Whether a decision turned out well later: the judge sees only pre-cutoff context, so it judges the decision on what was known (ex ante), by design, to avoid hindsight.
- Context gathering. Arms receive the context inlined (FR-A-050); in real use v0 and the pipeline must find their own sources. The eval measures deciding from given evidence, not collecting it.
- Generality beyond this owner and this repository, or beyond decisions that were documented before they were made (outside-information cases are excluded, E7).
- Small differences in tokens or time as a cost of quality: they are reported, not weighed.
- Batched use: every eval request holds one decision, while real runs send 5 to 40.
- Shared judge errors: one cached verdict serves every arm that chose the same options, so arms share judge mistakes by design and results are not independent samples of judge noise.
- The write-up: the judge compares the picks as option texts, not the rationales.
- Serving as deployed: substituted calls are INVALID, so an outcome covers models served as requested (each arm's substitution rate is printed).
- Interactive v0: the eval runs v0 fresh and tool-free on pasted context, while interactive v0 gathers its own (FR-A-019).

**Too small to call:** any per-arm rate difference under about 0.20 (3 cases of 15); any `b`, `w`, `e` rate when the repeat's differing count is below 10 (counts only, FR-A-073); any paired difference whose discordant cases split less lopsidedly than the thresholds above. At n = 15 a paired comparison needs at least 6 discordant cases to reach p below 0.05 at all; the least lopsided split that does, by discordant total from 6 to 15, is 6-0, 7-0, 8-0, 8-1, 9-1, 10-1, 10-2, 11-2, 12-2 and 12-3.

### Minimum significant split of each comparison

- panel-small3 against v0-t1b: k+ + k- = 6; smallest split that reaches p < 0.05: 6 to 0
- panel-small2 against v0-t1b: k+ + k- = 7; smallest split that reaches p < 0.05: 7 to 0
- panel-small3 against v0-t3: k+ + k- = 5; smallest split that reaches p < 0.05: none (no split reaches it)
- panel-small2 against v0-t3: k+ + k- = 8; smallest split that reaches p < 0.05: 8 to 0
- v0-t3 against v0-t1b: k+ + k- = 4; smallest split that reaches p < 0.05: none (no split reaches it)

## Arms

### Arm panel-small2

- Valid cases: 15
- Q (not-worse rate): 0.810; 95 percent bootstrap interval 0.643 to 0.929; bounds with every unknown counted as a failure and as a success: 0.689 to 0.822
- Q per repeat (diagnostic): r1 13 of 14 (0.929, 95 percent Wilson interval 0.685 to 0.987); r2 8 of 13 (0.615, 95 percent Wilson interval 0.355 to 0.823); r3 10 of 12 (0.833, 95 percent Wilson interval 0.552 to 0.953)
- Agreement with the owner: mean 0.378; r1 8 of 15 (0.533, 95 percent Wilson interval 0.301 to 0.752); r2 4 of 15 (0.267, 95 percent Wilson interval 0.109 to 0.520); r3 5 of 15 (0.333, 95 percent Wilson interval 0.152 to 0.583)
- Differing calls: better 11, worse 3, equal 3, unknown 6 (differing 23)
  - r1: better 4, worse 1, equal 1, unknown 1; counts only (fewer than 10 differing calls)
  - r2: better 3, worse 1, equal 1, unknown 2; counts only (fewer than 10 differing calls)
  - r3: better 4, worse 1, equal 1, unknown 3; counts only (fewer than 10 differing calls)
- Failed rows: 5
- INVALID: cases 0, calls 0, substitution rate 0.000, timeouts 0
- Calls recorded: 45 (arm, case, repeat) cells, 45 valid, 0 INVALID
- All repeats agree: 7 of 15 valid cases (share 0.467)
- Stability range: per-repeat agreement 0.267 to 0.533 (range 0.267)
  - The range exceeds 0.20 (3 cases): differences between this arm and any other below that size cannot be called.
- Tokens per case: 11809.800; seconds per case: 77.450

### Arm panel-small3

- Valid cases: 15
- Q (not-worse rate): 0.857; 95 percent bootstrap interval 0.667 to 1.000; bounds with every unknown counted as a failure and as a success: 0.800 to 0.911
- Q per repeat (diagnostic): r1 12 of 14 (0.857, 95 percent Wilson interval 0.601 to 0.960); r2 12 of 13 (0.923, 95 percent Wilson interval 0.667 to 0.986); r3 12 of 13 (0.923, 95 percent Wilson interval 0.667 to 0.986)
- Agreement with the owner: mean 0.467; r1 7 of 15 (0.467, 95 percent Wilson interval 0.248 to 0.699); r2 7 of 15 (0.467, 95 percent Wilson interval 0.248 to 0.699); r3 7 of 15 (0.467, 95 percent Wilson interval 0.248 to 0.699)
- Differing calls: better 12, worse 2, equal 3, unknown 5 (differing 22)
  - r1: better 4, worse 0, equal 1, unknown 1; counts only (fewer than 10 differing calls)
  - r2: better 4, worse 1, equal 1, unknown 2; counts only (fewer than 10 differing calls)
  - r3: better 4, worse 1, equal 1, unknown 2; counts only (fewer than 10 differing calls)
- Failed rows: 2
- INVALID: cases 0, calls 0, substitution rate 0.000, timeouts 0
- Calls recorded: 45 (arm, case, repeat) cells, 45 valid, 0 INVALID
- All repeats agree: 12 of 15 valid cases (share 0.800)
- Stability range: per-repeat agreement 0.467 to 0.467 (range 0.000)
- Tokens per case: 9238.778; seconds per case: 51.033

### Arm panel-wonsol

- Valid cases: 15
- Q (not-worse rate): 1.000; 95 percent bootstrap interval 1.000 to 1.000; bounds with every unknown counted as a failure and as a success: 0.844 to 1.000
- Q per repeat (diagnostic): r1 12 of 12 (1.000, 95 percent Wilson interval 0.758 to 1.000); r2 13 of 13 (1.000, 95 percent Wilson interval 0.772 to 1.000); r3 13 of 13 (1.000, 95 percent Wilson interval 0.772 to 1.000)
- Agreement with the owner: mean 0.511; r1 7 of 15 (0.467, 95 percent Wilson interval 0.248 to 0.699); r2 8 of 15 (0.533, 95 percent Wilson interval 0.301 to 0.752); r3 8 of 15 (0.533, 95 percent Wilson interval 0.301 to 0.752)
- Differing calls: better 12, worse 0, equal 3, unknown 7 (differing 22)
  - r1: better 4, worse 0, equal 1, unknown 3; counts only (fewer than 10 differing calls)
  - r2: better 4, worse 0, equal 1, unknown 2; counts only (fewer than 10 differing calls)
  - r3: better 4, worse 0, equal 1, unknown 2; counts only (fewer than 10 differing calls)
- Failed rows: 0
- INVALID: cases 0, calls 0, substitution rate 0.000, timeouts 0
- Calls recorded: 45 (arm, case, repeat) cells, 45 valid, 0 INVALID
- All repeats agree: 13 of 15 valid cases (share 0.867)
- Stability range: per-repeat agreement 0.467 to 0.533 (range 0.067)
- Tokens per case: 10991.978; seconds per case: 19.942

### Arm v0-t1b

- Valid cases: 15
- Q (not-worse rate): 0.949; 95 percent bootstrap interval 0.872 to 1.000; bounds with every unknown counted as a failure and as a success: 0.822 to 0.956
- Q per repeat (diagnostic): r1 13 of 13 (1.000, 95 percent Wilson interval 0.772 to 1.000); r2 13 of 13 (1.000, 95 percent Wilson interval 0.772 to 1.000); r3 11 of 13 (0.846, 95 percent Wilson interval 0.578 to 0.957)
- Agreement with the owner: mean 0.622; r1 10 of 15 (0.667, 95 percent Wilson interval 0.417 to 0.848); r2 10 of 15 (0.667, 95 percent Wilson interval 0.417 to 0.848); r3 8 of 15 (0.533, 95 percent Wilson interval 0.301 to 0.752)
- Differing calls: better 6, worse 0, equal 3, unknown 6 (differing 15)
  - r1: better 2, worse 0, equal 1, unknown 2; counts only (fewer than 10 differing calls)
  - r2: better 2, worse 0, equal 1, unknown 2; counts only (fewer than 10 differing calls)
  - r3: better 2, worse 0, equal 1, unknown 2; counts only (fewer than 10 differing calls)
- Failed rows: 2
- INVALID: cases 0, calls 0, substitution rate 0.000, timeouts 0
- Calls recorded: 45 (arm, case, repeat) cells, 45 valid, 0 INVALID
- All repeats agree: 13 of 15 valid cases (share 0.867)
- Stability range: per-repeat agreement 0.533 to 0.667 (range 0.133)
- Tokens per case: 539.778; seconds per case: 4.830

### Arm v0-t3

- Valid cases: 15
- Q (not-worse rate): 0.976; 95 percent bootstrap interval 0.929 to 1.000; bounds with every unknown counted as a failure and as a success: 0.911 to 0.978
- Q per repeat (diagnostic): r1 14 of 14 (1.000, 95 percent Wilson interval 0.785 to 1.000); r2 14 of 14 (1.000, 95 percent Wilson interval 0.785 to 1.000); r3 13 of 14 (0.929, 95 percent Wilson interval 0.685 to 0.987)
- Agreement with the owner: mean 0.644; r1 9 of 15 (0.600, 95 percent Wilson interval 0.357 to 0.802); r2 10 of 15 (0.667, 95 percent Wilson interval 0.417 to 0.848); r3 10 of 15 (0.667, 95 percent Wilson interval 0.417 to 0.848)
- Differing calls: better 10, worse 1, equal 2, unknown 3 (differing 16)
  - r1: better 4, worse 0, equal 1, unknown 1; counts only (fewer than 10 differing calls)
  - r2: better 3, worse 0, equal 1, unknown 1; counts only (fewer than 10 differing calls)
  - r3: better 3, worse 1, equal 0, unknown 1; counts only (fewer than 10 differing calls)
- Failed rows: 0
- INVALID: cases 0, calls 0, substitution rate 0.000, timeouts 0
- Calls recorded: 45 (arm, case, repeat) cells, 45 valid, 0 INVALID
- All repeats agree: 11 of 15 valid cases (share 0.733)
- Stability range: per-repeat agreement 0.600 to 0.667 (range 0.067)
- Tokens per case: 4186.067; seconds per case: 24.206

## Comparisons

### panel-small3 against v0-t1b (primary)

- k+ = 3, k- = 3; exact two-sided sign test p = 1.000
- 95 percent Clopper-Pearson interval for k+/(k+ + k-): 0.118 to 0.882
- Smallest split that would reach p < 0.05 at k+ + k- = 6: 6 to 0
- NOT SHOWN WORSE. Not an equivalence result; offloading is the owner's call.
- This outcome covers models served as requested
- Mean direct score (a separate statistic): 0.067; paired bootstrap interval -0.133 to 0.289
- Same-pick ties: 34
- Judged-equal ties: 0
- Both-failed ties: 0
- Comparable cases: 15 (at least 14 needed); not comparable: 0
- Unresolved pairs: 0 of 4 required (share 0.000); equal share of required pairs 0.000
- Worst case, every non-comparable case counted as k-: NOT SHOWN WORSE (k+ 3, k- 3, p = 1.000)
- Worst case, every non-comparable case counted as k+: NOT SHOWN WORSE (k+ 3, k- 3, p = 1.000)
- panel-small3: substitution rate 0.000, timeouts 0
- v0-t1b: substitution rate 0.000, timeouts 0

### panel-small2 against v0-t1b (secondary)

- k+ = 2, k- = 5; exact two-sided sign test p = 0.453
- 95 percent Clopper-Pearson interval for k+/(k+ + k-): 0.037 to 0.710
- Smallest split that would reach p < 0.05 at k+ + k- = 7: 7 to 0
- NO VERDICT. Not an equivalence result; offloading is the owner's call.
- This outcome covers models served as requested
- Mean direct score (a separate statistic): -0.022; paired bootstrap interval -0.244 to 0.222
- Same-pick ties: 28
- Judged-equal ties: 0
- Both-failed ties: 0
- Comparable cases: 15 (at least 14 needed); not comparable: 0
- Unresolved pairs: 2 of 6 required (share 0.333); equal share of required pairs 0.000
- Worst case, every non-comparable case counted as k-: LEANS WORSE (k+ 2, k- 5, p = 0.453)
- Worst case, every non-comparable case counted as k+: LEANS WORSE (k+ 2, k- 5, p = 0.453)
- NO VERDICT because: 2 of 6 required pairs unresolved
- panel-small2: substitution rate 0.000, timeouts 0
- v0-t1b: substitution rate 0.000, timeouts 0

### panel-small3 against v0-t3 (secondary)

- k+ = 2, k- = 3; exact two-sided sign test p = 1.000
- 95 percent Clopper-Pearson interval for k+/(k+ + k-): 0.053 to 0.853
- Smallest split that would reach p < 0.05 at k+ + k- = 5: none (no split reaches it)
- NO VERDICT. Not an equivalence result; offloading is the owner's call.
- This outcome covers models served as requested
- Mean direct score (a separate statistic): -0.024; paired bootstrap interval -0.119 to 0.071
- Same-pick ties: 35
- Judged-equal ties: 2
- Both-failed ties: 0
- Comparable cases: 14 (at least 14 needed); not comparable: 1
  - c08: 0 resolved pair(s) among 3 repeat(s) valid in both arms; 2 needed
- Unresolved pairs: 1 of 6 required (share 0.167); equal share of required pairs 0.333
- Worst case, every non-comparable case counted as k-: LEANS WORSE (k+ 2, k- 4, p = 0.688)
- Worst case, every non-comparable case counted as k+: NOT SHOWN WORSE (k+ 3, k- 3, p = 1.000)
- NO VERDICT because: 1 of 6 required pairs unresolved
- panel-small3: substitution rate 0.000, timeouts 0
- v0-t3: substitution rate 0.000, timeouts 0

### panel-small2 against v0-t3 (secondary)

- k+ = 2, k- = 6; exact two-sided sign test p = 0.289
- 95 percent Clopper-Pearson interval for k+/(k+ + k-): 0.032 to 0.651
- Smallest split that would reach p < 0.05 at k+ + k- = 8: 8 to 0
- NO VERDICT. Not an equivalence result; offloading is the owner's call.
- This outcome covers models served as requested
- Mean direct score (a separate statistic): -0.119; paired bootstrap interval -0.262 to 0.024
- Same-pick ties: 32
- Judged-equal ties: 1
- Both-failed ties: 0
- Comparable cases: 14 (at least 14 needed); not comparable: 1
  - c08: 1 resolved pair(s) among 3 repeat(s) valid in both arms; 2 needed
- Unresolved pairs: 2 of 7 required (share 0.286); equal share of required pairs 0.143
- Worst case, every non-comparable case counted as k-: LEANS WORSE (k+ 2, k- 7, p = 0.180)
- Worst case, every non-comparable case counted as k+: LEANS WORSE (k+ 3, k- 6, p = 0.508)
- NO VERDICT because: 2 of 7 required pairs unresolved
- panel-small2: substitution rate 0.000, timeouts 0
- v0-t3: substitution rate 0.000, timeouts 0

### v0-t3 against v0-t1b (secondary; read as panel-vs-model)

- k+ = 3, k- = 1; exact two-sided sign test p = 0.625
- 95 percent Clopper-Pearson interval for k+/(k+ + k-): 0.194 to 0.994
- Smallest split that would reach p < 0.05 at k+ + k- = 4: none (no split reaches it)
- NO VERDICT. Not an equivalence result; offloading is the owner's call.
- This outcome covers models served as requested
- Mean direct score (a separate statistic): 0.119; paired bootstrap interval -0.024 to 0.310
- Same-pick ties: 34
- Judged-equal ties: 1
- Both-failed ties: 0
- Comparable cases: 14 (at least 14 needed); not comparable: 1
  - c08: 0 resolved pair(s) among 3 repeat(s) valid in both arms; 2 needed
- Unresolved pairs: 1 of 5 required (share 0.200); equal share of required pairs 0.200
- Worst case, every non-comparable case counted as k-: UNINFORMATIVE (k+ 3, k- 2, p = 1.000)
- Worst case, every non-comparable case counted as k+: UNINFORMATIVE (k+ 4, k- 1, p = 0.375)
- NO VERDICT because: 1 of 5 required pairs unresolved
- v0-t3: substitution rate 0.000, timeouts 0
- v0-t1b: substitution rate 0.000, timeouts 0

## Judges

- J1: position-flip rate 0.000; equal share 0.000
- J2: position-flip rate 0.200; equal share 0.143
- Combined equal share: 0.143
- Judges split: 0.143

## The removed recommendation

- The owner followed it in 13 of 15 cases that had one.
- panel-small2 matched it: 19 of 45 (0.422, 95 percent Wilson interval 0.290 to 0.567)
- panel-small3 matched it: 24 of 45 (0.533, 95 percent Wilson interval 0.391 to 0.671)
- panel-wonsol matched it: 27 of 45 (0.600, 95 percent Wilson interval 0.455 to 0.730)
- v0-t1b matched it: 31 of 45 (0.689, 95 percent Wilson interval 0.543 to 0.805)
- v0-t3 matched it: 32 of 45 (0.711, 95 percent Wilson interval 0.566 to 0.823)

## Cases the owner later reversed (reported separately)

- panel-small2: 0 case(s), 0 call(s); agree 0, better 0, worse 0, equal 0, unknown 0, failed 0; Q on these calls n/a
- panel-small3: 0 case(s), 0 call(s); agree 0, better 0, worse 0, equal 0, unknown 0, failed 0; Q on these calls n/a
- panel-wonsol: 0 case(s), 0 call(s); agree 0, better 0, worse 0, equal 0, unknown 0, failed 0; Q on these calls n/a
- v0-t1b: 0 case(s), 0 call(s); agree 0, better 0, worse 0, equal 0, unknown 0, failed 0; Q on these calls n/a
- v0-t3: 0 case(s), 0 call(s); agree 0, better 0, worse 0, equal 0, unknown 0, failed 0; Q on these calls n/a

Not an equivalence result; offloading is the owner's call.
