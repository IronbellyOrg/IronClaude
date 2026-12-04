# Invariant Probe Results (second review)

## Round 2.5: Fault-Finder Analysis

Fault-finder: independent `general-purpose` agent, class opus, read-only. Probed the emerging consensus (Task 9 replaced by the V3 text; Task 6 test rationale reworded; option (b) scope; record line cites; `"enabled": false` caveat; dry run before cron install). Condensed by the orchestrator; nothing added.

| ID | Category | Assumption | Status | Severity | Evidence |
|----|----------|------------|--------|----------|----------|
| INV-001 | guard_conditions | When Task 9 runs the runbook change is already in an open pull request. In fact Tasks 3 to 8 leave their edits uncommitted and the launch flow commits and pushes only "After the last step", so on a first run `gh pr diff` cannot list the runbook and the repaired Task 9 always takes the "none" case and ends partial; the consensus never says the success path cannot be reached | UNADDRESSED | MEDIUM | launch-prompt.md:13-17; plan:136-138; round-2-v3.md:5 |
| INV-002 | guard_conditions | Someone pushes the branch after a partial ending so the coordinator's follow-up can find a qualifying pull request. If the implement stage reuses the launch prompt's step 1, the worker stops when any pull request exists for the branch; V3 says only "after the push" and names no one to do it; today the branch has no pull request and no upstream | UNADDRESSED | MEDIUM | launch-prompt.md:15; round-2-v3.md:5; round-2-v2.md:5 (hole 1) |
| INV-003 | count_divergence | The acceptance check "exactly one line starts 'Runbook rewrite for issue 823:'" can be met inside the run; in the "none" case it finds zero lines and contradicts the partial ending unless scoped to "after the coordinator's follow-up commit" | UNADDRESSED | MEDIUM | round-2-v3.md:5 |
| INV-004 | sufficiency_challenge | Giving the follow-up line to the coordinator clears M-5 ("the follow-up fallback had no task"). The coordinator's step is prose inside Task 9 with no acceptance check the plan can verify, so source.md:42 is repeated in substance | UNADDRESSED | HIGH | source.md:42; round-2-v2.md:5; round-2-v3.md:5 |
| INV-005 | interaction_effects | The fixed prefix "Runbook rewrite for issue 823:" fits whatever name decision 3 gives; if the name goes before the colon (for example "(PR E)") the prefix check fails; V3 never says where the name goes | UNADDRESSED | LOW | plan:138; round-2-v3.md:5 |
| INV-006 | count_divergence | "one line of the live-test record" stays true; Task 7 edits section citations, the repair adds the line cites at lines 52, 94, 95, and Task 9 adds a line, so the scope sentence becomes false; lines 94 and 95 sit inside evidence "re-checked on 2026-12-02" | UNADDRESSED | LOW | plan:24; plan:114; live-test:52, :91, :94-95 |
| INV-007 | state_variables | Writing `"enabled": false` switches a repository off; with a failed first-run report dispatch runs the check again; the consensus fixes the Task 3 wording and section 9's `DISABLED` file is still reliable | ADDRESSED | MEDIUM | dispatch.py:435-443; plan:61, :67 |
| INV-008 | interaction_effects | The Task 6 gate and the new partial ending of Task 9 do not collide: if Task 6 ends blocked Task 9 never runs; the retry-gate test returns at once while the gate is False | ADDRESSED | LOW | plan:21, :100; test_auto_retry_gate.py:49-50, :32 |
| INV-009 | collection_boundaries | Under option (a) Task 2 changes nothing and nothing downstream reads `option-b-rule.md` | ADDRESSED | LOW | plan:48, :51, :61, :87 |
| INV-010 | state_variables | No test pins runbook wording that Tasks 3 to 5 remove | ADDRESSED | LOW | tests/review/fixtures/reflect_cards/yaml-deviation-class.yaml:22-38 |

## Summary
- Total findings: 10; ADDRESSED 4; UNADDRESSED 6 (HIGH 1: INV-004; MEDIUM 3: INV-001 to INV-003; LOW 2: INV-005, INV-006)
- Checked live by the fault-finder: the branch has no pull request and no upstream; the working tree has 62 changed files, so a file-list cap is not a concern for `gh pr diff`; not checked: `gh pr diff --name-only` on very large diffs; the implement-stage launch prompt does not exist yet.
- Gate result: CONVERGENCE BLOCKED_BY_INVARIANTS: 1 HIGH-severity UNADDRESSED invariant (INV-004); standard depth has no Round 3, so it is carried as `unaddressed_invariants` and the status is partial.
