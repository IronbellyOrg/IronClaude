# Calibration Report (reviewer 3 card; returned by confidence-calibrator, persisted by the orchestrator)

**Card**: reviewer-cards/reviewer-3-card.md (mtime 2026-12-03T08:36:45Z) | **Tier**: 2 | **Mode**: pre | **Timestamp**: 2026-12-03T08:37:11Z

## Per-dimension scores

| Dimension | Score | Justification |
|---|---|---|
| 1. Citation grounding | 0.92 | every reachable cited line matches: `squash (#{number})` test:636, `pr {number} commit {index}` :621, squash has no message or date parameter :626-637, `Scratch.git` has no env parameter :546-557, base creates old.txt :584-588, PR 41 at :827 and :3721, fresh Scratch per test :744-746; design doc lines 77, 332, 429, 617, 632 verified; git wrapper :383-394 only records and forwards; minor deductions: findings 8 and 9 use R-labels the plan does not contain; settle.sh lines behind INF-020 openly not re-read |
| 2. Coverage completeness | 0.95 | verdicts for INF-008, 009, 010, 012, 013, 017, 018, 019, 020, 021; searched for stale wording outside the plan's named lines; re-derived the call counts (1 + 6 + 1 = 8, and 1); nothing material missed |
| 3. Deviation-classification clarity | 0.85 | one grade per finding with a one-line reason; finding 1 Blocking (Decision), finding 2 Medium (real), wording notes kept as Notes; finding 8 is closer to "no finding" |
| 4. Risk surface coverage | 0.88 | covers the fifth test, the hidden helper dependency, design-doc lines Task 8 misses, the plugin mirror and `make sync-dev` ordering and the `drop` precondition; did not weigh a force-pushed PR head or differing author times for a legitimate rebase |
| 5. Recommendation actionability | 0.93 | concrete fix with two alternatives; names `message=` and author-date support for `squash`; success criterion stated |

## Verification of the blocking finding (finding 1), by the calibrator

On today's script (branch-landed.sh:183-199) test 5 gives rc=1 then `same_sets 100` fails and match is `unchecked`, so it passes today. After the fix as worded at plan:86, `rebase_pairs 100` compares `merge~0` (the squash `squash (#N)`) with `head~0` (`pr N commit 1`), the pair is unequal, and as a loop that stops at the first unequal pair it returns 1 before reaching the root, so the result is `differs`; the plan's expectation of `unchecked` (plan:50), the Task 2 check (plan:54) and the Task 5 green log (plan:89) fail. Neither the plan nor source.md:12 says whether every pair is read first. The spec asks for "a pull request commit that cannot be read" (source.md:30) and the setup never gets there. A one-sentence plan fix, but it breaks the plan's own acceptance, so Blocking is justified for a pre-execution gate. Finding 2 confirmed; Task 5's "(if Task 6 is done)" condition is never true (finding 7).

## Confidence

- Mean: (0.92 + 0.95 + 0.85 + 0.88 + 0.93) / 5 = 0.906; adjustment -0.02 for the traced-but-not-executed core claim and the untraceable R-labels
- Self-reported: 0.85 (not used)
- **Calibrated C**: 0.89

## Escalation recommendation

Accept the card's blocking finding as confirmed. C = 0.89 is at or above the 0.85 floor and below the 0.90 strict ceiling. No escalation reason from the card's reliability; the plan itself fails this reviewer's gate on finding 1. No restriction given.

## Notes

Absent inputs: assertions_path, behaviour_definitions_path, tasklist_path, locus_path (no structural assertions evaluated, rows skipped). INF-020 (settle.sh line numbers) was not re-verified by the calibrator either.
