# Blind calibration of the T1 card (Wave 1D)

Calibrator: `confidence-calibrator`, model class opus (disjoint from the reviewer classes sonnet and haiku; `calibrator_diversity: full`). Input: the card `t1-card.md` only.

```yaml
calibration:
  citation_grounding: 0.60
  coverage_completeness: 0.75
  deviation_classification_clarity: 0.40
  risk_surface_coverage: 0.60
  recommendation_actionability: 0.35
  C: 0.54
  calibrator_model_class: opus
```

Calibrator notes (kept as returned):

- The card's spec line numbers are wrong: R-1 to R-10 are at `source.md:16-25` (the card says 22 to 31), INF-004 is at `source.md:29` (card: 38), INF-005 at `source.md:10` (card: 11).
- The card attributes to the plan a claim that comes from the spec (the behaviour test "fails when the driver starts using another planning-run file" is spec `source.md:17`; the plan says only "stops using").
- `plan_hash` starts at `scripts/lib/inputs.py:334` (card: 346); `write_contract` starts at `state.py:771`. The join on `base` (`state.py:776`, `:781`), `iterclick.py:937` and `:2342`, and the single "router" use at page 125 and copy 127 were confirmed.
- Risks the card missed: the spec says tests that pin an old sentence are updated (`source.md:19`) but Task 5 lets only two data files be edited (plan line 86); Task 8 does not check that the planning copy is identical before it overwrites it (plan line 126); the exit-code line at `docs/designs/sc-iteration-clickup.md:499` also carries a claim.
- Risks carry no category labels and name no concrete change plus check.

Effect: `C = 0.54 < 0.85`, which would itself escalate (rule 6); rule 4 had already fired. The card's wrong line numbers are corrected here; reviewers audit the plan, not the card's numbers.
