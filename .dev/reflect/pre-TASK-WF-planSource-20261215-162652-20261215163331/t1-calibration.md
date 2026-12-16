# T1 card blind calibration (confidence-calibrator, class opus; reviewers are sonnet and haiku, so calibrator_diversity: full)

C = 0.67 (arithmetic mean of 0.80, 0.75, 0.35, 0.75, 0.70)

| Dimension | Score |
|---|---|
| Citation grounding | 0.80 |
| Coverage completeness | 0.75 |
| Deviation-classification clarity | 0.35 |
| Risk surface coverage | 0.75 |
| Recommendation actionability | 0.70 |

Calibrator notes (saved by the orchestrator from the agent's returned text):

- Cited lines in the tasklist, source.md, tests/asks/test_asks.py, tests/engine/test_callsite_inventory.py, tests/skills/test_worker_contract.py and artifacts/coverage-matrix.json were re-Read; none failed outright.
- F5 of the card overreaches: the MUST-to-may mutation test covers only rules named `peer-...` (tests/skills/test_worker_contract.py:1822-1826), so a non-peer rule needs no MUST.
- F1 of the card overreaches: tasklist:149 has its own hedge ("until then the check covers the four of this phase"); the real gap is that Task 10's acceptance (tasklist:163-167) never re-checks `--help`.
- The card does not use the four-category deviation vocabulary (dimension score 0.35); Tasks 1, 2, 3, 6 and 11 get no explicit review.
- Not checked: INF rows other than those the card names; whether F3 (hand-run `decide` unguarded) is right.
