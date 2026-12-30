# Pass rules

Frozen with the scorer before the first scored run. A later change means a rerun, not a rescore.

## Matching

1. A finding matches a known defect when it points at the same text (either side of a contradiction) and names
   the same wrong outcome. The same section alone is not a match.
2. A defect counts once per run; one finding may match several defects. Blocking recall also requires that the
   report marks the finding blocking.
3. The judge sees the full key, all grades.
4. A blocking finding with no match gets a second blind look: real, not real or unsure. Real ones are listed as
   new and never added to the key during a study. Only "not real" lowers precision.
5. A second judge scores a seeded 25% of reports. If more than 1 in 10 of them differ in any match, scoring
   stops, and the rule is fixed before any rescoring.

## Adoption

Recommend a new default only when its target measure improves by more than the detectable change (or by replay
count), the lower bound on SPEC-44 recall is above minus 2 defects, and false passes and invalid runs do not
rise. Otherwise the switch stays at today's value. "No measurable difference" is written with the smallest
detectable change beside it, never as "equal".
