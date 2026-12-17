# Blind calibration (confidence-calibrator, sonnet class, disjoint from the reviewer classes haiku and opus)

calibrator_model_class: sonnet (alias claude-gw-tier1b, which is also the executor's class: the executor/calibrator partition is weakened, noted in telemetry)
calibrator_diversity: full (calibrator class not in the reviewer classes)

| card | persona / class | self-reported | calibrated C | dim1 | dim2 | dim3 | dim4 | dim5 | verdict | reason |
|---|---|---|---|---|---|---|---|---|---|---|
| reviewer-1-card.md | analyzer / haiku | 0.97 | 0.76 | 0.90 | 0.75 | 0.60 | 0.75 | 0.80 | ESCALATE | low_confidence (C < 0.85) |
| reviewer-2-card.md | qa / opus | 0.80 | 0.82 | 0.95 | 0.85 | 0.60 | 0.80 | 0.90 | ESCALATE | low_confidence (C < 0.85) |

Calibrator notes that matter downstream (verbatim substance):
- Card 1 F1 (PR not assigned): real; Major fits better than Blocking (the PR is opened after the run). F2 (coordinator_tools skipped on the menu path): the code path is real, but `case()` still runs `suite.save(...)` in its `finally` (test_terminal_asks_real.py:100-101), and `Suite.save` (harness.py:750-771) copies the coordinator screen and every transcript, so R4 and A4 are met through the transcripts; only the structured note is missing. F3 (no first-failure stop): a plan ambiguity, not drift; the spec asks for no first-failure stop, the existing cap is two failed cases, and the override `IRONCLAUDE_PAID_MAX_FAILED_CASES` exists (budget.py:49).
- Card 2: F1 to F5 hold against the plan text; the grading rationale is weak for most findings; no false-positive discussion of the two-string menu test.
- Card 1 header oddity: the card says model_class haiku but `reviewer_model_self_report` says "OpenAI API assistant"; record `identity_mismatch_suspected: true`.
