# Calibration Report (reviewer 2 card; returned by confidence-calibrator, persisted by the orchestrator)

**Card**: reviewer-cards/reviewer-2-card.md (mtime 2026-12-03T08:37:09Z) | **Tier**: 2 | **Mode**: pre | **Timestamp**: 2026-12-03T08:37:11Z

## Verification of the card's citations and the two blocking findings

- Blocking finding 1 (INF-016 test contradicts Task 5) holds: plan:50 uses `commits=100` and expects `unchecked`; plan:86 says `rebase_pairs` returns 1 on the first empty or unequal pair and that a squash fails on its author time or subject; the squash is checked at i=0 and rejected there so the loop never reaches an unreadable ancestor and the result stays `differs`; plan:54 says the same command passes after Task 5, contradicting plan:50 and plan:86; source.md:30 asks for a retry case whose identity call fails and the fixture cannot deliver it. Checked from the plan text only (branch-landed.sh not read by this calibrator).
- Blocking finding 2 (no check for "no new lint or type errors") holds: source.md:34 holds the requirement; the matrix has rows only up to source lines 32 and 33 (coverage-matrix.txt:19-22); Task 8 (plan:125-128) runs `make lint`, `make verify-sync` and pytest; Makefile:48-50 shows `lint` runs `lint-architecture` and `uv run ruff check .` only; pyproject.toml lists mypy in the dev extras with a `[tool.mypy]` section (lines 55 and 210); no planned task runs it. The gap is real; how blocking it is can be argued because the change is mostly shell scripts and one test file.
- Remaining claims check out: Task 5's `-k` filter does not select the Task 3 or Task 4 tests (plan:53, :89); source.md:19-20 name two plugin copies and Task 7 delivers both; source.md:49 holds the downstream-closure sentence and no task carries it; Task 6 (plan:97) edits the reopen-guard comment while source.md:13 and :18 limit the change to line 387.

## Per-dimension scores

| Dimension | Score | Justification |
|---|---|---|
| Citation grounding | 0.95 | every plan, source, matrix and Makefile citation opened matches; finding 1 rests on plan:86's description of the script |
| Coverage completeness | 0.88 | verdict for all 21 matrix rows and Tasks 1-8; finds three spans outside the matrix; does not mention that Task 2's own acceptance lines contradict each other (plan:53 and :54) |
| Deviation-classification clarity | 0.80 | two Blocking grades each with a Decision or Missing tag; finding 3 hedges; finding 4 graded a cosmetic Note but is an edit outside "line 387 only" and could count as Drift; finding 2's Blocking grade defensible but the lowest-risk of the set |
| Risk surface coverage | 0.85 | finds the self-defeating green check, the unverified no-new-errors requirement, the Task 5 filter that skips Tasks 3 and 4 and the downstream-closure restriction; no blast radius beyond the two scripts |
| Recommendation actionability | 0.75 | finding 1 says the fixture must reach an identity read and make it fail, not how; finding 2 names the gap but not the command (for example `uv run mypy` over touched Python against a baseline) |

## Stage-2 trace and confidence

mean(five) = (0.95 + 0.88 + 0.80 + 0.85 + 0.75) / 5 = 0.846; no gated minimum or cap in the five-dimension rubric. Self-reported 0.95 (not used). **Calibrated C**: 0.85 (rounded from 0.846; delta -0.10).

## Escalation recommendation

Verdict STOP for this card (C = 0.85 meets the medium-confidence floor; below the strict 0.90 ceiling; "C < 0.85 is an automatic ESCALATE" does not fire). Margin is the thinnest possible: the unrounded mean 0.846 would fall below the floor if the parent applies the rule unrounded. S_scope, S_domains and S_dev_density are for the parent. No restriction.

## Notes

The card's grade for finding 1 is correct and is the more serious blocker: Task 2's own acceptance (plan:53-54) cannot be satisfied as written. Absent inputs: assertions_path, behaviour_definitions_path, tasklist_path, locus_path, flags_context. Not checked: branch-landed.sh and the test helpers were not read by this calibrator; nothing was run.
