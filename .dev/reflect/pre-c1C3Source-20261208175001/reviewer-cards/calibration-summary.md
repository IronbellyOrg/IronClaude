# Blind calibration (confidence-calibrator, sonnet class, disjoint from the reviewer classes haiku and opus)

calibrator_model_class: sonnet (alias claude-gw-tier1b, which is also the executor's class: the executor/calibrator partition is weakened, noted in telemetry)
calibrator_diversity: full (calibrator class not in the reviewer classes)

| card | persona / class | self-reported | calibrated C | verdict |
|---|---|---|---|---|
| reviewer-1-card.md | analyzer / haiku | 0.98 | 0.86 | ACCEPT (C >= 0.85) |
| reviewer-2-card.md | qa / opus | 0.85 | 0.90 | ACCEPT (C >= 0.85) |

Notes:
- The calibrator ran blind (cards only, no formation context). Per-dimension scores stay in the calibrator reply and are not copied here.
- Card 1's header says model_class haiku, but its `reviewer_model_self_report` says "OpenAI GPT; exact model identifier unavailable": recorded as `identity_mismatch_suspected: true`.
- Both calibrated scores are at or above 0.85, so no confidence-based escalation applies; the tier was already 2 through the parse-density guard.
