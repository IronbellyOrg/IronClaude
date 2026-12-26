# Panel notes (run pre-issueSummary-20261226013500)

- Template `@wonsol`, anthropic-only run: effective reviewer count 3, resolved 2. Slot `t5c` was skipped (no model available after exclusion). Contract telemetry records `reviewers_requested: 3`, `reviewers_resolved: 2`.
- Order slip: the panel was resolved and its manifest frozen before the Tier 1 calibration (`artifacts/t1-calibration.yaml`) and the tier decision (`artifacts/tier_decision.yaml`) were written. The sparse-labelling guard (11 inferred requirements against 8 numbered ones) forces Tier 2 whatever the calibration says, so the tier did not depend on the missing order.
- Findings blocks: 2 of 2 cards had a valid `findings-v2` block on first parse (`findings_block_compliance_rate: 1.0`).
- Reviewer 1 (`t5a-1`): pinned and observed model `claude-sonnet-5-6`.
- Reviewer 2 (`t5b-1`, stand-in): pinned `claude-haiku-5-5`, observed model `gpt-6.1-sol`, self-report `claude-fable-5-2`. `identity_mismatch_suspected: true`.
- Calibrator: agent `confidence-calibrator`, observed `claude-sonnet-5-6`, the same class as reviewer 1. `calibrator_diversity: degraded`.
- The launch guard of this session blocks messages to helper agents. Each reviewer's card was read from its transcript file with run 1's `artifacts/extract_card.py`; no card text was retyped.
- Citation pre-check (`panel/precheck.json`): 21 checked, 4 flagged `missing-file`. Three are real repository files outside the input snapshot (`release.sh` lines 553 and 648, `readme_template.md` line 418); one is reviewer 2's citation of its own brief. All four joined the evidence validator's re-read set; the three repository citations were kept, and the brief citation is not used in the report.
- Debate (Wave 4): advocates and the fault-finder ran on the session model (the Mode A default of the debate skill). The two scoring passes ran as agent `debate-orchestrator` with the alias `sonnet`. The debate skill's return contract names no judge, so the contract records `judge_identity: unknown` and `judge_class_collision: unknown`; the scoring alias is the same class as reviewer 1.
- Evidence validator (Wave 5): agent `evidence-validator`, observed `claude-sonnet-5-6`; 33 of 33 citations kept. Its caveat on the blocking finding F7: plan line 29 does point to `.dev/issues/1418/decisions.md`, which holds both required statements.
