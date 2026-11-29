# Calibration Report

**Card under calibration:** t1-card.md
**Rubric:** /home/coder/.claude/skills/sc-reflect-protocol/refs/reflection-rubric.md
**Card tier:** 1

## Per-dimension scores

| Dimension | Score | Justification |
|---|---|---|
| Citation grounding | 0.65 | Candidate source lines check out, but scope/risk paragraphs lack anchors; pre-start [] result was not yet persisted. |
| Coverage completeness | 0.55 | 5/20 containment matches; card asserts substantive coverage without row mapping and omits density 0.75. |
| Deviation-classification clarity | 0.30 | Candidate findings left without category labels. |
| Risk surface coverage | 0.75 | Pins, alias boundaries, failover, discovery, golden hash covered; reserved eval-slot path not checked against 487 spec. |
| Recommendation actionability | 0.65 | Review is named but concrete file changes/verifiers are not. |

## Stage-2 trace

Arithmetic mean = (0.65 + 0.55 + 0.30 + 0.75 + 0.65) / 5 = 0.58. Five-dimension reflection rubric, not troubleshoot gated minimum. No caps. Verdict ESCALATE; low_confidence plus parsed-sparse, three domains and density 0.75. Calibrator class opus, T1 author tier2; backend independence is not proven.

## Verified evidence and caveats

source.md lines 16 and 21 match. coverage.md has 20 inferred rows and five matches. Reuse audit and three plan tasks exist; Task3 names golden hash. docs/reference/model-aliases.md lines 48-49 support frontmatter versus per-call model limit; policy lines 95-100 reject IDs except pins. Startup directory watch limitation not persisted in artifact at calibration time (current Context7 lookup later recorded by parent). Story step10 carries Decided block but route result publication is not explicit; B-002 remains candidate. No report file was written by read-only calibrator; parent persists this returned calibration.

## Recommendation

Tier2 review should adjudicate B-001/B-002, substantive coverage beyond lexical matching, and reserved eval slot-map location against issue487 spec. No source mutation or headless call by calibrator.
