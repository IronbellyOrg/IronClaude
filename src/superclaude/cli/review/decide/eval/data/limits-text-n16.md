**It can show:**
- A large difference between two arms. With the paired sign test, 6 cases going one way and none the other gives p = 0.031; 8 to 1 gives p = 0.039; 9 to 1 gives p = 0.021. Only when most of the cases where two arms differ go the same way does a difference register.
- Gross failure: an arm whose not-worse rate is far below the baseline's, or whose format failure rate is high.
- Whether an arm that differs from the owner tends to be judged better or worse, when that happens at least 6 to 9 times one way.
- Stability: how often an arm's three repeats agree.

**It cannot show:**
- Equivalence. "NOT SHOWN WORSE" means no difference was detected, not that none exists; with fewer than 6 cases differing in direction it prints as UNINFORMATIVE (FR-A-077). The width of a single rate's interval at n = 16 is about ±0.22 at 8 of 16 (0.28 to 0.72) and the interval for 11 of 16 is 0.44 to 0.86; two arms 2 or 3 cases apart cannot be told apart. A 7 to 1 split gives p = 0.070, not enough; 10 to 2 (12 discordant cases) gives p = 0.039.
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

**Too small to call:** any per-arm rate difference under about 0.20 (3 cases of 16); any `b`, `w`, `e` rate when the repeat's differing count is below 10 (counts only, FR-A-073); any paired difference whose discordant cases split less lopsidedly than the thresholds above. At n = 16 a paired comparison needs at least 6 discordant cases to reach p below 0.05 at all; the least lopsided split that does, by discordant total from 6 to 16, is 6-0, 7-0, 8-0, 8-1, 9-1, 10-1, 10-2, 11-2, 12-2, 12-3 and 13-3.
