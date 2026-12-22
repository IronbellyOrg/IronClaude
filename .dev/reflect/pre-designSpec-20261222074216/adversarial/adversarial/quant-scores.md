# Quantitative layer (scoring-protocol A.1), reviewer cards

Script: /tmp/w13_quant_cards.py (copy of the brainstorm run's counter, paths and variants changed; not part of the repository). Counts: statement units, scorable claims, concrete and vague indicators, H2 headings, references.

RC (manual, topic matching because the cards have no requirement ids). The 11 review-scope items come from the two reviewer briefs: (1) code-form walk of Task 4 against the real function, (2) citation check of plan lines, (3) task ordering and writer-without-reader check, (4) Constraint against task contradictions, (5) can each test fail, (6) coverage matrix against the spec body, (7) acceptance lines passable and their commands exist, (8) test list against the spec test table, (9) delivery items (PR body, design documents), (10) final lint and test gates, (11) adjudication of the Tier 1 findings.
- variant-1 covers 1, 2, 3, 5, 7, 9, 10, 11 = 8 of 11 (RC 0.7273). Not covered: 4, 6, 8.
- variant-2 covers 1, 2, 5, 6, 7, 8, 9, 10, 11 = 9 of 11 (RC 0.8182). Not covered: 3, 4.
IC: no contradiction found inside either card: 0 of 12 and 0 of 44 scorable claims (IC 1.0000 each).
SR: no vague indicator; concrete 35 and 189 (SR 1.0000 each).
DC: all references to section 3.3, 7.3, 7.4 and to REQ-821xxx or REQ-018/019 point at the spec, the issue criteria or the merged requirements, not inside the card, so they are excluded (external); no internal reference: DC 1.0000 each (the counter's default for no internal reference). Before this reclassification the counter reported DC 0.0000, caused only by treating those other-document references as internal.
SC: 4 H2 headings in each card (SC 1.0000 each).
quant_score = 0.30 RC + 0.25 IC + 0.15 SR + 0.15 DC + 0.15 SC: variant-1 0.9182, variant-2 0.9455.
