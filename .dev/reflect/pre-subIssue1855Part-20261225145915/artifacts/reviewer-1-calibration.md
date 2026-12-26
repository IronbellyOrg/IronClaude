# Calibration of reviewer 1's card (blind, calibrator on the opus class)

Saved by the orchestrator from the calibrator's reply (timestamp supplied 2026-12-25T15:20:00Z).

```yaml
calibration:
  card: reviewer-1
  calibrated: 0.69
  dimensions:
    citation_grounding: 0.90
    coverage_completeness: 0.78
    deviation_classification_clarity: 0.35
    risk_surface_coverage: 0.75
    recommendation_actionability: 0.65
  per_finding:
    F1: 0.88
    F2: 0.85
    F3: 0.87
    F4: 0.60
    F5: 0.90
    F6: 0.65
    F7: 0.90
    F8: 0.97
    F9: 0.88
    F10: 0.65
```

Notes of the calibrator:

- F4: "found in neither requirements nor design" is too strong. REQ:159 already has readers judge "from the history up to the collection date". The exact cutoff instant and the collector's filtering rule are new.
- F6: PLAN:35 does not contain "fewer than 6"; that text is at REQ:12. The conflict is possible, not certain.
- F10: REQ:292 gives the number twice, but PLAN:116 can be read as covering both.
- Prose of finding 2: "each past claim" is too broad; REQ:123 at first sends the readers only claims that are not presumed good.
- All other finding citations support their claims. The fifteen case sets (F8) and the arithmetic for pass lines 2 and 5 were recounted and are right. The ledger rule at ledger.md:127 is confirmed.
- Not verified by the calibrator: the claim.md line range, the gateway names in `src/superclaude/agents/`, the no-dash statement.
- Model mismatch: the card header says `claude-sonnet-5-6`, its last line reports `claude-gw-tier1b[1m]`. (Orchestrator's note: the reviewer's session log records `claude-sonnet-5-6` as the answering model.)
