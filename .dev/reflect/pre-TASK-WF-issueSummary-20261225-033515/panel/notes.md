# Panel notes

- Valid findings blocks after the first parse: 2 of 2 reviewers (no re-ask needed).
- Identity: `requested-pinned`. Reviewer 1 was asked for claude-sonnet-5-6 and reported the gateway label `claude-gw-tier1b[1m]`; reviewer 2 was asked for claude-haiku-5-5 and reported `claude-gw-tier2[1m]`. The labels are gateway tiers, not model ids, so no mismatch is asserted and no claim of verified independence is made.
- Judge: the adversarial return contract names no judge. `judge_identity: unknown`, `judge_class_collision: unknown`. The orchestrator (claude-fable-5-2) scored the variants and the scoring validator checked the arithmetic; the advocates, fault-finder, merge executor and evidence validator ran as helpers whose model ids were not read.
- Debate: 7 of 8 points agreed (0.875), recorded as BLOCKED_BY_INVARIANTS because of INV-001 and INV-002; both are carried into the merged card (M2, the verdict summary and M11).
- Evidence validator: 90 citations re-read, 0 dropped, 1 imprecise; all 13 reviewer findings kept (`kept-ids.txt`). Finding M2 comes from the fault-finding pass and has no reviewer id.
- One grading call overrides both advocates (M8 kept blocking); the reason is in the merged card.
