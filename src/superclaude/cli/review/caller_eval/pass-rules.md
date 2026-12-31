# Pass rules

Frozen with the scorer before the first scored run. A later change means a rerun, not a rescore.

## Matching

1. A finding matches a known defect when it points at the same text (either side of a contradiction) and names
   the same wrong outcome. The same section alone is not a match.
2. A defect counts once per run; one finding may match several defects. Blocking recall also requires that the
   report marks the finding blocking.
3. The judge sees the full key, all grades.
4. A blocking finding with no match gets a second blind look: real, not real, unsure or setup. Real ones are
   listed as new and never added to the key during a study. Only "not real" lowers precision.
   - Every member finding of a spec-panel ledger row is matched on its own. For precision, the blocking members
     of one row that matched the same defects count once, and unmatched members of one row that state the same
     wrong outcome count once. Precision is 1 minus the "not real" groups over all counted groups.
   - "setup" is a finding whose only basis is a path the test removed. Setup findings are listed and counted
     apart and lower no measure. A run whose only blocking findings are setup counts as passed for false pass.
5. A second judge scores a seeded 25% of reports. It differs on a report when one of three sets differs: the
   known defects found, the known defects found by a blocking finding, and the blocking findings with no match.
   If it differs on more than 1 in 10 of them, scoring stops, and the rule is fixed before any rescoring. Other
   per-finding differences are listed in `score.md` and do not stop. A reflect report has no fixed finding ids,
   so the second judge is given the first judge's ids and summaries, not its matches.

## Adoption

Recommend a new default only when its target measure improves by more than the detectable change (or by replay
count), the lower bound on SPEC-44 recall is above minus 2 defects, and false passes and invalid runs do not
rise. Otherwise the switch stays at today's value. "No measurable difference" is written with the smallest
detectable change beside it, never as "equal".
