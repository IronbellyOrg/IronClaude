# Invariant Probe Results

## Round 2.5 — Fault-Finder Analysis

Fault-finder: independent general-purpose agent on the sonnet class (not an advocate). Its first reply was truncated inside INV-007; the tail (INV-007 end, INV-008, INV-009) was requested and is included. Evidence column shortened to repo-relative paths by the orchestrator.

| ID | Category | Assumption | Status | Severity | Evidence |
|----|----------|------------|--------|----------|----------|
| INV-001 | guard_conditions | The ordering fix for variant 1 F2 is a wording change | UNADDRESSED | MEDIUM | The source starts `orca serve` first (source.md:27) and says the guard runs before every mutating step (source.md:29); the plan copies both (plan:32, plan:60) and lists `serve` as a mutating verb. The fix must say `serve` is exempt from the guard; its only protection is `env -i` plus a free-port check |
| INV-002 | collection_boundaries | Restricting the line rule to fenced lines changes nothing else | UNADDRESSED | HIGH | `_fenced_lines` (tests/docs/test_release_procedure.py:55) returns `[]` when no fence exists; with a fenced-only rule a procedure with zero fences passes vacuously; plan:60 has no non-empty assertion; the same hole applies to a fenced-scoped guard-command check |
| INV-003 | sufficiency_challenge | Adding presence checks for the two guard commands makes the guard secure | UNADDRESSED | HIGH | Presence passes when the strings sit in prose or in the Guard section while no step calls them (plan:40, plan:60); order and the runtime-id comparison (plan:32, plan:34) are invisible to a text check; counter-example: guard commands listed under `## Guard`, Steps 2-8 never invoking the guard |
| INV-004 | interaction_effects | Task 5's negative tests still bite after Tasks 3 and 4 change | UNADDRESSED | MEDIUM | plan:82 lists nine mutations and none for a removed guard command, a live Run id used in an instruction (F4), or a prose line with no fence; "remove `env -i` from a mutating command line" fails the checker only if the line is fenced |
| INV-005 | sufficiency_challenge | F4 is fixed by checking the ids appear "in a sentence that says they must not appear" | UNADDRESSED | MEDIUM | The plan has no sentence splitter or negation pattern (plan:40, plan:60); a table cell or bullet with the id plus "must not appear" can sit next to an instruction that uses the id; the checker must scope this to one line |
| INV-006 | state_variables | The literal live runtime id stays valid and the result check uses it | UNADDRESSED | MEDIUM | plan:22 records the id as read on 2026-12-01; Task 4 (plan:71) only requires the disposable id to differ from the file's own `Live runtime id:`, so a mistyped live id passes; `LIVE_RUNTIME_ID` is declared in Task 3 (plan:60) but unused in Task 4 |
| INV-007 | count_divergence | "The eight steps of the source" is accurate (plan:35) | UNADDRESSED | LOW | source.md:37-44 has eight numbered steps with step 1 the isolation proof; the plan lists seven after Step 0; Task 6 is not affected (documentation-index.md:103-104; tests/org_rulesets/test_page.py:172-180 pin only branch-protection entries) |
| INV-008 | collection_boundaries | A result file with five observation rows passes `_check_result` correctly | UNADDRESSED | MEDIUM | plan:71 checks rows `O1` to `O5` and, for PASS or FAIL, a non-empty `Output excerpt`; it does not say how a row is found; a substring match for `O1` lets the "How to fill this in" prose stand in for a row; a NOT RUN file with zero data rows passes; a table-row parser is needed |
| INV-009 | guard_conditions | The contract-link check (plan:71) stays valid | ADDRESSED | LOW | src/superclaude/core/WORKER-CONTRACT.md:94 carries both phrases on one line today; the check passes; it pins wording only |

## Summary

- **Total findings**: 9
- **ADDRESSED**: 1
- **UNADDRESSED**: 8
  - HIGH: 2 (INV-002, INV-003)
  - MEDIUM: 5 (INV-001, INV-004, INV-005, INV-006, INV-008)
  - LOW: 1 (INV-007)

## Gate evaluation (orchestrator)

- HIGH + UNADDRESSED = 2 (INV-002, INV-003): convergence is BLOCKED_BY_INVARIANTS on the strict reading of the gate.
- Depth `standard` has no Round 3, so the two items were not debated by the advocates. They are resolved by the judge in the refactor plan: INV-002 is addressed by the required condition "the repaired line rule asserts at least one fenced block and at least one command line before it asserts anything else" (refactor-plan.md, change R-2); INV-003 is addressed by the required condition "the guard commands must appear in document order before the first `run-create` or `run-use` command line" (refactor-plan.md, change R-1), which a text check can verify, and by the residual limit that only the manual Step 0 proves runtime isolation (recorded as accepted risk).
- After the merge the gate is re-evaluated: HIGH + UNADDRESSED = 0 (both items carry a written remedy in the merged verdict). This is a judge resolution, not an advocate agreement, and is recorded as such in the return contract.
- MEDIUM items INV-001, INV-004, INV-005, INV-006, INV-008 are warnings; they are carried into the merged verdict as repair conditions of the findings they refine.
