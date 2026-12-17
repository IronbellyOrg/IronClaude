# Calibration report (sc:reflect rubric, five dimensions) - T1 card

Persisted by the orchestrator main session from the calibrate-t1 agent's returned text (delivered in two messages because the first was truncated; the agent wrote no file). Card: ../t1-card.md. Rubric: /home/coder/.claude/skills/sc-reflect-protocol/refs/reflection-rubric.md. Calibrator class: sonnet (claude-gw-tier1b; disjoint from reviewer classes opus and haiku, but the same class as the orchestrator/executor, so the three-way partition is degraded).

## Per-dimension scores

| Dimension | Score | Justification |
|---|---|---|
| Citation grounding | 0.65 | Main claims verify; several constraint-bullet citations are wrong, one risk claim is false, one cannot be checked |
| Coverage completeness | 0.80 | All 15 inferred requirements mapped semantically; calibrator agrees on substance; no per-acceptance-criterion review, two real gaps not in a registry |
| Deviation-classification clarity | 0.45 | No Aligned/Refinement/Drift/Regression classification; findings graded Medium, Medium, Note; finding 3 is not a defect |
| Risk surface coverage | 0.55 | Names WC-3 never-counts, mirror drift, shipping boundary; misses several risks and misstates one |
| Recommendation actionability | 0.55 | Finding 2 concrete; finding 1 states a problem without a fix; no pass/fail call |

Stage summary: sum 3.00 / 5 = 0.60. **C (calibrated) = 0.60**. Self-reported 0.70. Delta -0.10.

## Evidence that did not verify

1. Wrong constraint-bullet numbers. Plan Constraints bullets: 1 work only in this checkout; 2 preserve both behaviours; 3 no rebase or force push; 4 keep evidence in ./artifacts/ and stage .dev/tasks; 5 execution authorized after review. The card cites bullet 4 for INF-002, INF-013, INF-014, INF-015 (actually 5) and bullet 5 for INF-011 (actually 4). Mappings hold; citations wrong.
2. False risk claim. The card said T1.AC1/AC2 do not name the never-counts line for the QA paragraph. T1.AC2 says the QA Ruling paragraph "retains eligibility, both confirmation channels, their release timing, never-counts reference, exact-scope acceptance and the current-run commit-boundary cost disclosure". The true residual gap is narrower: the criteria say "reference" and do not quote the never-counts wording that must survive.
3. Unverifiable (calibrator has Read only): card's claim that a Glob under /home/coder/.claude/templates found no task report template. The plan side of finding 1 verifies: Task 1 paragraph 2 and Task 2 paragraph 2 name "the existing task report template"/"the task report template" with no path.
4. No line numbers: card cites plan locations as "paragraph 2" or "AC1".

## Evidence that verified

- source.md is one line; the plan contains the quoted constraints.
- Finding 2 quote of T1.AC1 ("All other integration contract text is retained") is exact.
- WC-3 never-counts list exists at src/superclaude/core/WORKER-CONTRACT.md line 62 including "a coordinator's reply or relay of a message".
- The WC-17 conflict is real in that file at lines 67-71 (HEAD side lines 68-69 holds the standing-order O1 reviewed-plan exception; origin/master side lines 70-71 holds the "GitHub evidence or released dashboard response, never the coordinator's own word" sentence).

## Risks the card missed

- Task 2 says "Independent final review is executor-owned, not another task" and gives it no acceptance criterion; source and plan Goal require independent review before commit; an executor reviewing its own work is not independent and nothing produces evidence of it.
- No check that conflict-marker text (<<<<<<<, =======, >>>>>>>) is gone from all three conflicted files and the QA mirror.
- WC-17 integration-side "mismatch is refused and reported" sentence sits in a different position from the production side; the plan's retain-all language does not name it.
- A pre-existing make test or lint failure blocking the run (the plan covers the case; the card did not assess it).

## Notes

- Deterministic matrix: coverage_pct_union 0.3333, 10 of 15 rows unmapped, coverage_degraded parsed-sparse; calibrator agrees the lexical matcher under-matches.
- C = 0.60 is below 0.85 (rubric ESCALATE); S_dev_density 0.67 > 0.20; coverage_degraded forbids a Tier-1 stop.
- calibrator_diversity: calibrator class (sonnet) is disjoint from reviewer classes (opus, haiku) => full by the reviewer-disjoint rule; collides with the executor class => three-way partition degraded.
