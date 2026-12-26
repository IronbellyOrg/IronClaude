# Panel notes (run pre-issueSummary-20261226003905)

- Template `@wonsol`, anthropic-only run: effective reviewer count 3, resolved 2. Slot `t5c` was skipped ("no model available for tier5c after exclusion"). The `resolved` payload in `panel/manifest.json` records `reviewers_requested: 2`; by the rule it should read 3. The manifest stage is already committed, so the value is corrected here and in the contract telemetry, not in the manifest.
- Findings blocks: 2 of 2 cards had a valid `findings-v2` block on first parse (`findings_block_compliance_rate: 1.0`).
- Reviewer 1 (`t5a-1`): pinned and observed model `claude-sonnet-5-6`; self-report "claude-gw-tier1b[1m] (described to me as Claude Fable 5.2)".
- Reviewer 2 (`t5b-1`, stand-in): pinned `claude-haiku-5-5`, observed model `gpt-6.1-sol`, self-report `claude-fable-5-2`. `identity_mismatch_suspected: true`.
- Calibrator: agent `confidence-calibrator` runs on alias `claude-gw-tier1b`, the same alias as the sonnet reviewer slot. `calibrator_diversity: degraded` (not disjoint from reviewer 1's class).
- The launch guard of this session blocks messages to helper agents. Each reviewer's card was read from its transcript file with `artifacts/extract_card.py`; no card text was retyped.
- Citation pre-check (`panel/precheck.json`): 21 checked, 1 flagged `missing-file` (reviewer 2, finding F3, citation of the reviewer brief with role `plan`). It joins the evidence validator's re-read set.
- Debate (Wave 4): advocates and the fault-finder run on the session model (the Mode A default of the debate skill). The two scoring passes run as agent `debate-orchestrator` with the alias `sonnet`. The debate skill's return contract names no judge, so the contract records `judge_identity: unknown` and `judge_class_collision: unknown`; for the record, the scoring alias is the same class as reviewer 1.
