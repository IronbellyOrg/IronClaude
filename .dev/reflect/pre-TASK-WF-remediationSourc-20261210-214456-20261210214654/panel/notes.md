# Panel notes (t2-engine panel, template @wonsol)

- Reviewers resolved: 2 of N_eff 3 (t5a-1 claude-sonnet-5-5 anchor, t5b-1 claude-haiku-5-5); slot t5c skipped (no model after opus exclusion). N=2 floor met.
- findings_block_compliance_rate: 1.0 (2/2 cards valid on the first parse; no re-ask). Valid blocks after re-ask: 2.
- calibration_coverage: 10/10; cluster_agreement 0.9818 (telemetry only).
- verify-citations pre-check: 22 checked, 2 flagged (missing-file / not-in-snapshot: tests/skills/test_worker_contract.py, artifacts/coverage.yaml); both joined the evidence-validator re-read set.
- identity_source: requested-pinned (the adapter only knows the model it asked for).
- identity_mismatch_suspected: false. Reviewer t5a-1 self-reports claude-sonnet-5-5 via claude-gw-tier1b (consistent with its pin). Reviewer t5b-1 (pin claude-haiku-5-5) says the identifier is unavailable to it: unverified, not contradicted. No claim of verified reviewer independence is made.
- judge_identity: sc-adversarial Steps 3-4 by the debate-orchestrator agent and Step 5 by merge-executor, inherited model (opus class); not a Fable model, not a Tier 0 alias. judge_class_collision: true with the executor class (opus); no collision with the reviewer classes (sonnet, haiku).
- debate_skipped_similar: false.
- Code of record note: the reviewers grounded in /tmp/integ-src (origin/integration f4aa02101), not the live checkout, because the plan targets that commit; the codegraph index is of this older checkout and was used for leads only.
