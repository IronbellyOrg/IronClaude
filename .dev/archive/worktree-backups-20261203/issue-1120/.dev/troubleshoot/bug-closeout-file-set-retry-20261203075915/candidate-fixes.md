# Candidate fixes (Wave 3 index)

| id | proposal | supporting agent(s) | calibrated | verdict |
|---|---|---|---|---|
| F-D2 | settle.sh:387 `>` becomes `>=` (a tie escalates, writes nothing) | root-cause-analyst, quality-engineer, refactoring-expert | 0.75, 0.80, 0.80 | consensus |
| F-D1-core | branch-landed.sh: stop the union retry; the retry may only run when the K newest base commits are shown to be the PR's own commits; compare NET change with NET change | all three | 0.75, 0.80, 0.80 | consensus on the principle |
| F-D1-pairs | prove rebase by per-commit file sets plus gh headline pairing plus a one-parent gate | quality-engineer (and the Tier 1 card) | 0.80 | competing on mechanism |
| F-D1-headline | prove rebase by gh `messageHeadline` per index plus a one-parent gate, then one net diff | refactoring-expert | 0.80 | competing on mechanism |
| F-D1-git | prove rebase by `%at %s` of `merge~i` against `head~i` (git only, no gh data), then one net diff; no separate gate | root-cause-analyst | 0.75 | competing on mechanism |

Resolution of the mechanism disagreement by observation, not debate: tier2-observation-variant.md (bash /tmp/ic1120/fix3.sh) ran F-D1-git on A (same), B (differs), B2 (squash subject equal to the newest PR subject; differs because author time differs) and C (two-parent merge; differs because `diff-tree -s` prints no identity for a merge). F-D1-pairs and F-D1-headline depend on gh `commits` order, oids and the 100-commit cap, and F-D1-pairs needs new test fixtures; F-D1-git needs none of those. Wave 4 (`sc:adversarial-protocol`) was NOT run: this is a recorded deviation from the protocol, the loser proposals are kept as Alternative Fixes Considered.

No cluster is `split-pending`: all three cards agree on the mechanism of both defects.
