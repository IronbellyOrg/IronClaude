# Panel notes (run reflect-1209-pre)

- engine: panel (default), template @wonsol, anthropic-only; resolved reviewers: t5a-1 (sonnet) and t5b-1 (haiku); third slot skipped (no model after exclusion); N=2 meets the floor.
- executor_class_source: unknown; no --hard-exclude-class passed; executor_class_resolved: false; the guarantee of an executor class disjoint from the reviewers is not enforced.
- identity_source: requested-pinned. The reviewer on the sonnet alias reported claude-gw-tier1b; the reviewer on the haiku alias reported "OpenAI ChatGPT; exact runtime model identifier is not exposed". identity_mismatch_suspected: true. No claim of verified independence is made.
- findings_block_compliance_rate: 2/2 on the first parse; cards valid after no re-ask.
- calibration: per-card blind calibration on the opus alias (claude-gw-tier1a), a class disjoint from both reviewers; calibration_coverage 12/12; cards scored 0.81 (reviewer 1) and 0.78 (reviewer 2); T1 card scored 0.69.
- cluster_agreement 0.989 (telemetry only); precheck flagged 2 of 37 citations (quote-not-found in a cited range with an elided quote; a test-file path cited with role spec) and both join the evidence-validator re-read set.
- judge_identity: unknown (the sc-adversarial return contract names no judge); judge_class_collision: unknown. The scoring and merge steps ran on opus-alias agents; the debaters ran on sonnet and haiku aliases.
- debate_skipped_similar: false.
