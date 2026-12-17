# HC3 unmask, sweep and classifier card, and HC4 effective-input card

## HC3

status: N/A with rationale.

Rationale: the fix adds or changes no parser, classifier or gate over generated artifacts. The proposed contract text explicitly forbids text matching as evidence of a suggestion ("text matching a suggestion proves nothing", quality-engineer card) and sends unclassifiable evidence to S11, so no heuristic is made hard-fatal. The sibling family of the reported token was swept in the HC2 ledger (contract-ledger.md: six executable gates plus the probe wording, K_true = 7 wordings, K_swept = 7 by the single definition they will reference).

- anchor_failure: coordinator held back a message because a grey suggestion looked like an unsent draft (issue 942; screen text never captured)
- K_true: 7 (WORKER-CONTRACT.md :124, :132, :139, :141, :174, :321, :323-324)
- K_swept: 7 by definition; none by fixtures, because no fixture can render a terminal here
- If a later change adds text-based prompt classification code, HC3 applies in full: near-miss negatives (a draft equal to the suggestion text, a hidden suggestion on a busy session), a full-artifact mixed fixture, and HALT/WARN/CONTINUE assertions per consumer.

## HC4

status: N/A with rationale.

Rationale: no independent review, audit or reflect gate in this change consumes an indirect selector to choose its surface; the reviewed surface is the contract file and its test file, named directly. The later `/sc:reflect --mode post` reads `--diff <baseline_ref>`, which is its own gate with its own proof.

## HC5

off_path_review_decision: required. Triggers present: a subprocess read decides a delivery action; string pins substitute for observing the real terminal (a mock substitutes for runtime I/O); the change controls whether text is typed into a person's session (data-loss risk for a person's unsent draft).

HC5 status: FAIL (required, not yet performed and not validly waived). It becomes PASS when an independent reviewer who did not write the change reviews it against captured D1-D8 results, for example `/sc:reflect --mode post` run with those captures as input.

## Run 2 note (HC3, HC4, HC5)

HC3 N/A and HC4 N/A: unchanged, the proposed fix still adds no parser, classifier or selector. HC5: off_path_review_decision stays `required` and is not performed: the change controls whether text is typed into a person's session, and string pins would stand in for observing the terminal. The four calibrators and the validator are reviews of the cards and the report, not an off-path review of the implemented change. HC5 status: FAIL (required, not performed, not waived). It becomes PASS when an independent reviewer who did not write the change reviews it against the captured reads, for example `/sc:reflect --mode post` after the implementation exists.
