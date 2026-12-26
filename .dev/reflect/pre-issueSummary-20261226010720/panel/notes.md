# Panel notes

- Findings blocks valid after the first parse: 2 of 2 (no re-ask was needed).
- Scoring judge of the debate: debate-orchestrator agent on the sonnet class (claude-sonnet-5-6). It is not a Fable model and not a Tier 0 alias. Class collision: yes, with reviewer 1 (sonnet). Recorded, not hidden.
- Advocates, fault finder and merge executor also ran on the sonnet class.
- Identity: requested-pinned for reviewer 1. Reviewer 2 was pinned to claude-haiku-5-5 and its card reports gpt-6.1-sol (header line model_observed). identity_mismatch_suspected: true.
- Calibrators ran on the agent's own pin (claude-gw-tier1b) because the coordinator direction for this run says to avoid Opus where a step lets the orchestrator choose. calibrator_diversity: degraded.
- Executor class unknown; no claim of verified independence is made.
- debate_skipped_similar: false.
