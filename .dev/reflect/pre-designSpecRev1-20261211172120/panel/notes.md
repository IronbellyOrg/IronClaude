# Panel notes (run reflect-1209-pre2)

- engine: panel (default), template @wonsol, anthropic-only; resolved reviewers: t5a-1 (sonnet) and t5b-1 (haiku); third slot skipped (no model after exclusion); N=2 meets the floor.
- executor_class_source: unknown; no --hard-exclude-class passed; executor_class_resolved: false; the guarantee of an executor class disjoint from the reviewers is not enforced.
- identity_source: requested-pinned; identity_mismatch_suspected: true (same slot pair as run 1; run 1 saw the haiku slot report "OpenAI ChatGPT"). No claim of verified independence is made.
- findings_block_compliance_rate: 0/2 on the first parse (reviewer 1: claims over 300 characters and a quote under 12 characters; reviewer 2: absolute citation paths); each reviewer was re-asked once through SendMessage and returned a valid block. First-parse copies are kept as reviewer-cards/*.first-parse.yaml.
- calibration: per-card blind calibration on the opus alias, a class disjoint from both reviewers; calibration_coverage 9/9; cards scored 0.74 (reviewer 1) and 0.76 (reviewer 2); T1 card scored 0.73.
- cluster_agreement 0.284 (telemetry only); precheck flagged 3 of 26 citations (one quote-not-found, two test paths not in the snapshot); the evidence validator re-read all three.
- judge_identity: unknown; judge_class_collision: unknown. The scoring and merge steps ran on opus-alias agents; the debaters ran on sonnet and haiku aliases.
- debate_skipped_similar: false.
