# Panel notes

- findings blocks valid on first parse: 2 of 2 (no re-ask).
- identity_source: requested-pinned. identity_mismatch_suspected: true. reviewer-1 pinned claude-sonnet-5-6, self-report claude-gw-tier1b[1m]; reviewer-2 pinned claude-haiku-5-5, self-report ChatGPT. No claim of verified independence is made.
- calibrator: opus (disjoint from reviewer classes sonnet, haiku); card scores 0.82 and 0.77.
- Order deviation: `review panel resolve` ran before the tier decision file was written.
- Step 5.0 probe: no separate no-op probe of the adversarial skill; a real Skill call was made (twice, the second a reload after context compaction; nothing was re-run).
- Debate: advocates on sonnet and haiku, fault-finder on opus, merge executor on sonnet. Both scoring passes were made by the same evaluator, the session orchestrator (fable), so the zero disagreements between passes prove little. No class collision with the reviewers for the calibrator or fault-finder.
- debate_skipped_similar: false. convergence 12/12, status BLOCKED_BY_INVARIANTS (INV-001 to INV-008 HIGH unaddressed).
- Orchestrator fact check: the advocates ended agreeing that the ledger sentence (plan line 45) was sound; the orchestrator's read of the live schedule and of `src/superclaude/cli/sweep/ledger.py:697-719` contradicts that for the `--add` job, so merged finding F10 stays Medium.
- Merge executor's note: the fault check's item INV-011 has a second part (inherited git environment variables) that no finding carries; it is listed as open in the report.
- Evidence validator: 51 citations, 2 dropped (F3 registry.py:13-31, F11 plan line 64), 0 findings dropped; cautions are in the report.
- The calibration sidecar for the `--kept` clustering was rebuilt from `panel/clusters.json` (19 scores), because the first sidecar was a temporary file.
