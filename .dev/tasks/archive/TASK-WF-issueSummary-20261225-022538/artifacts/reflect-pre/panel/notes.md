# Panel notes (reflect-pre-issue716-20261225)

- Valid findings-v2 blocks after the re-ask step: 2 of 2 (both valid on the first parse, no re-ask).
- Identity: identity_source is requested-pinned. Reviewer 2 was pinned to claude-haiku-5-5 and reported itself as "GPT-5, OpenAI API assistant": identity_mismatch_suspected true. Reviewer 1 (pin claude-sonnet-5-6) reported claude-gw-tier1b[1m], the gateway alias of the sonnet slot. The executor class is unknown. These notes make no claim of verified independence.
- Judge: the debate skill's return contract names no judge, so judge_identity and judge_class_collision are unknown. For the record: diff analysis, scoring, base selection and the combined-verdict plan ran in a debate-orchestrator agent started on class opus; the two advocates ran on sonnet and haiku (the classes of the cards they defended); the fault finder ran on opus; the executor of the combined verdict on sonnet. The calling session runs on a Fable model and did not score or judge; it copied the debate's outputs.
- Calibration coverage 9/9; cluster agreement 0.7373 (telemetry only).
- Citation pre-check: 19 checked, 0 flagged. Evidence validator: 45 of 45 citations re-read (full re-read though the count is above 20, stricter than the sampled policy asks), 0 dropped, 5 called weak support.
- Kept ids after the validator: reviewer-1 F1 to F5, reviewer-2 F1 and F2. The debate, not the validator, dropped reviewer-1 F6 and reviewer-2 F3.
- Order note: the manifest was initialised before tier_decision.yaml was written; the tier outcome (rule 4) was already fixed.
