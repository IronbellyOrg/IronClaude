---
status: partial
tier_reached: 1
confidence: 0.9 (self-reported by the analyst; not independently calibrated)
caller: sc-pr-submit-protocol
---

# Troubleshoot report: rule tests pin too little (PR 1165, issue 1154)

## Summary

Two Augment findings on PR 1165 share one cause: the new rule tests pin each owner order's date and one key phrase, and for the coordinator wave table only two legacy phrases, so deleting an order's limit clause or the new O1/O2/O3 wording leaves them green.

## Diagnosis

Missing assertions, not a code defect. Evidence (read in this run by the analyst, `tier1-hypothesis` card returned in chat and not persisted):
- tests/skills/test_worker_contract.py:4468-4489 and 4497-4506 (`STANDING_ORDERS`, `_check_standing_orders`): only the date prefix and one key phrase are asserted.
- src/superclaude/core/WORKER-CONTRACT.md:309-316: the limit clauses after the key phrases are unread by any test.
- tests/skills/test_coordinator_protocol.py:413-415: SKILL.md is only checked for two absent legacy phrases; src/superclaude/skills/sc-coordinator-protocol/SKILL.md:62 and :65 carry the new wording.

## Proposed Fix

Test files only. Add a limit element to each `STANDING_ORDERS` row and assert it in the same bullet, with a per-order deletion test; assert the O1 wording in the SKILL.md wave 3 row and the O2/O3 wording in the wave 6 row, with negative tests on a copy.

## Grounding Gaps

- Documentation grounding (wave 1.5) and the diagnosability audit (wave 1.6) were skipped on purpose (`--no-doc-discovery`, `--no-diagnosability-audit`), and tier escalation was capped (`--no-escalate`), to bound cost on a small test change.
- The hypothesis card was not run through the independent confidence-calibrator and this report did not pass the evidence-validator wave; the two findings themselves were verified against live code by an independent evidence-validator read before this dispatch.
- No mutation experiment was run during diagnosis; the fix run proves the new pins by deletion tests.

## Next Steps

Tier 3 (`--fix` plan route) is not taken: the calling pr-submit run applies the test edit itself in its own fix state.
