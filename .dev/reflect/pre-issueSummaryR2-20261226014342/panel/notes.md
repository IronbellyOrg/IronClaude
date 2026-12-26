# Panel notes

- Findings blocks valid after the first parse: 2 of 2 (no re-ask was needed).
- Scoring judge of the debate: debate-orchestrator agent on the sonnet class (claude-sonnet-5-6). It is not a Fable model and not a Tier 0 alias. Class collision: yes, with reviewer 1 (sonnet). Recorded, not hidden.
- Advocates, fault finder and merge executor also ran on the sonnet class.
- Identity: requested-pinned for reviewer 1 (its card reports the gateway alias claude-gw-tier1b). Reviewer 2 was pinned to claude-haiku-5-5 and its card reports gpt-6.1-sol (header line model_observed). identity_mismatch_suspected: true.
- Calibrators ran on the agent's own pin (claude-gw-tier1b) because the coordinator direction for this run says to avoid Opus where a step lets the orchestrator choose. calibrator_diversity: degraded.
- Executor class unknown; no claim of verified independence is made.
- debate_skipped_similar: false.
- The scoring formula selected variant-2 as base (0.95 against 0.80) although variant-1 won more debate points (9 against 3, 5 merges); the margin is above 5 percent, so the formula decides. The merged card carries variant-1's unique findings.
- Two merged findings (M10, M17) come from the fault-finding pass (INV-001, INV-005), not from a reviewer card, so they have no entry in panel/cards and no kept-id line.
- The scoring agent left two scratch files in the comparison folder (a generator script for the scoring record and a copy of the rendered scoring block). The orchestrator removed them by mistake during clean-up; the scoring record, the report with the rendered block and the validated output are all kept and the gate was rerun by the orchestrator with exit code 0.
