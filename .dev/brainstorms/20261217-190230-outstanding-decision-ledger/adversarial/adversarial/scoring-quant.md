# Quantitative scoring (deterministic)

| Metric (weight) | Variant A | Variant B | Variant C |
|---|---|---|---|
| RC (0.3) | 1.0000 | 1.0000 | 1.0000 |
| IC (0.25) | 0.9184 | 0.9048 | 0.9863 |
| SR (0.15) | 1.0000 | 1.0000 | 1.0000 |
| DC (0.15) | 1.0000 | 1.0000 | 1.0000 |
| SC (0.15) | 1.0000 | 0.9286 | 0.9286 |
| quant_score | 0.9796 | 0.9655 | 0.9859 |

Computation details:
- A: RC 5/5 ids; IC 4 intra-variant contradictions over 49 scorable claim lines; SR 937 concrete vs 0 vague; DC 51/51 references resolved; SC 14 H2 sections (max 14)
- B: RC 5/5 ids; IC 4 intra-variant contradictions over 42 scorable claim lines; SR 738 concrete vs 0 vague; DC 41/41 references resolved; SC 13 H2 sections (max 14)
- C: RC 5/5 ids; IC 1 intra-variant contradictions over 73 scorable claim lines; SR 232 concrete vs 0 vague; DC 25/25 references resolved; SC 13 H2 sections (max 14)

Deterministic quantitative layer (scoring-protocol.md A.1) for the issue 989 adversarial run.

usage: quant.py <adversarial-dir>
Writes scoring-quant.md and scoring-quant.json. Same input, same output.
Documented proxies (the protocol says 'computed from artifact text'):
  RC  source requirement ids = every REQ-\d+ in seed-brief.md; matched when the variant contains the id.
  IC  1 - intra-variant contradictions / scorable claims. Intra-variant contradictions come from the
      diff analysis rows labelled 'Intra-A', 'Intra-B', 'Intra-C' (X-001's intra-B note counted for B).
      Scorable claim = a non-heading line with must/never/exactly/always/shall/refuse/requires.
  SR  concrete = numbers, `code spans`, file paths; vague = the vague words listed in A.1. SR = c/(c+v).
  DC  internal references (FR-/NFR-/R<n>/D<n>/O-<n>/section n.m) that resolve to a definition in the file.
  SC  H2 count / max H2 count.

