# Calibration Report

**Card under calibration:** reviewer-3.md
**Rubric:** /home/coder/.claude/skills/sc-reflect-protocol/refs/reflection-rubric.md
**Card tier:** 2

## Per-dimension scores

| Dimension | Score | Justification |
|---|---|---|
| Citation grounding | 0.80 | Twelve sampled citations for F1-F3 match. F1 overstates contradiction; F4-F6 largely unchecked. |
| Coverage completeness | 0.70 | Eleven INF rows and three cross-slice concerns asserted without row map; gaps explicitly listed. |
| Deviation-classification clarity | 0.75 | One category each, but all Drift including a hash note; muddled minor labels. |
| Risk surface coverage | 0.85 | Sync failure, exception drift and wrong ID authority are concrete risks. F1 risk is conditional. |
| Recommendation actionability | 0.55 | No recommendation section; most implied fixes lack concrete success criteria. |

## Stage-2 trace

Mean=(0.80+0.70+0.75+0.85+0.55)/5=0.73. Reflection's five-way mean applies, not troubleshoot gated-minimum or C-rules. No assertions_path supplied. Calibrator diversity degraded, actual backend unknown.

## Confidence

Calibrated: 0.73. No self-reported numeric confidence, therefore no delta. Blind read-only calibrator returned this report; parent persisted it.

## Escalation recommendation

ESCALATE under reflection C<0.85 threshold. Before merge weighs F1, treat it as an unchecked slot-data destination, not proof the spec contradicts it.

## Notes

F1 supported: plan42/46/55 reserves cli/eval/slots; story41 requires checking spec; grounding21 searched only current files; spec590 identifies cliEval and621 puts framework code under cli/lab. Unsupported overstatement: spec194's slots/<env>.yaml is relative, and621 concerns code, not slot data. Campaign data outside SRC is not scanned by policy. No proof of future failure for lab slot maps.

F2 grounded: Makefile126-130 copies,218-226 rejects extras; plan29 gives no scratch location and60 requires verify-sync. Makefile348-352 unchecked.

F3 grounded: plan20, auggie-reviewer6 opus, sc-bare-review5 sonnet, story38's named removable exception requirement; plan42-47 has no named test. eval-suite-author6 unchecked. Story572 meant the issue572 row at story38.

F5 partly checked: policy24 lacks fable. F4 and F6 not checked. Citation shorthand limits sampling. The actual campaign layout must be read separately before destination adjudication. No runtime, nested discovery, global/source equality or live gateway claim is validated.
