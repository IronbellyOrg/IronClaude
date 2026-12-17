# Panel notes (t2-engine panel, template @wonsol)

- Reviewers resolved: 2 of N_eff 3 (t5a-1 claude-sonnet-5-5 anchor, t5b-1 claude-haiku-5-5); slot t5c skipped (no model after opus exclusion). N=2 floor met.
- findings_block_compliance_rate: 1.0 (2/2 cards valid on the first parse; no re-ask). Valid blocks after re-ask: 2.
- calibration_coverage: 13/13; cluster_agreement 0.6024 (telemetry only).
- verify-citations pre-check: 28 checked, 0 flagged.
- identity_source: requested-pinned (the adapter only knows the model it asked for).
- identity_mismatch_suspected: true. Reviewer t5b-1 (pin claude-haiku-5-5) self-reports "OpenAI ChatGPT; exact runtime model identifier unavailable". Reviewer t5a-1 self-reports claude-gw-tier1b (consistent with its sonnet pin through the gateway). While identity is requested-pinned and one card disagrees with its pin, no claim of verified reviewer independence is made.
- judge_identity: sc-adversarial Step 3 scoring was done by the debate-orchestrator agent with an inherited model (opus class); not a Fable model, not a Tier 0 alias. judge_class_collision: true with the executor class (opus; this session authored the plan). The judge did not collide with either reviewer class (sonnet, haiku).
- debate_skipped_similar: false.
