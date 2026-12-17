# Round 1: Advocate 2 (card 2, qa lens; model alias haiku)

<!-- Provenance: text of the advocate-2-r1 idle notification (its returned result). The harness truncated it inside weakness 2; the rest of weaknesses_identified, concessions and shared_assumption_responses (A-001..A-004) were not delivered, and the launch-level guard blocks asking the agent for them. Nothing below was edited except that absolute repo paths are shortened to repo-relative ones. -->

## position_summary

Card 2 correctly identifies two **Blocking (Decision)** defects: Task 11 requires a passing test before its shipped table is repaired, and Task 3 requires an existing-behaviour test to fail for preserving that behaviour. Card 1 provides the stronger explanation of the first defect, but misses the second; neither finding is merely wording because correcting each changes a named acceptance check.

## steelman

Card 1's strongest argument is that the temporary table mismatch is not automatically a plan defect, but **requiring a successful lookup test during that mismatch is**. The plan explicitly expects one table test to fail after Task 6, yet Task 11 separately requires the record-test file to pass before Task 13 rebuilds the table. That distinction is supported by `.dev/tasks/to-do/TASK-WF-designSpec-20261204-172756/TASK-WF-designSpec-20261204-172756.md:158`, `:219`, and `:238`.

Its code explanation is also sound: without a checked table, lookup returns before assigning class results, including the thin-class flag and overhead. See `src/superclaude/skills/sc-issue-protocol/scripts/estimate_lookup.py:1410-1412`, `:1435-1449`. Card 1 therefore correctly distinguishes a planned temporary failure from an acceptance check placed where it cannot pass.

## strengths_claimed

1. **Card 2's exact-total finding identifies a separate impossible acceptance check.** Task 3 requires the preservation test to keep both values at `7.125`, then requires that test to fail before the change because the headline is unrounded. See the plan `:100-111`. The current code already starts with the exact total and substitutes a class median only for a non-thin adopted class, so the requested thin-class test preserves existing behaviour. See `estimate_lookup.py:1477-1484`. Correcting the required pre-change result changes an acceptance check, making QA-02 Blocking rather than Note.

2. **Card 2 correctly limits the stale-table finding to the contradictory test gate.** The shipped-files record test explicitly supplies the shipped table and definitions, then requires class-derived results. See `tests/skills/test_issue_estimate_record.py:486-510`. Task 6's expected failure does not excuse Task 11's separate requirement that this file pass. The consequence is an execution stop or an unnecessary change to a correct test, not incorrect final estimator behaviour.

3. **Card 2 separates coverage evidence from implementation coverage.** Its coverage note does not claim missing implementation: the plan owns the phase-2 assertion, worker-rule preservation, rounding examples, exact-total preservation, and evidence-command checks. See the plan `:91`, `:103-105`, `:173`, `:201`, and `:209`. Treating an incomplete reviewer coverage list as Note is appropriate when those tests have owners.

## weaknesses_identified

1. **Card 1 misses the exact-total acceptance contradiction.** Its single-blocker verdict does not account for Task 3's explicit requirement that the preservation test fail for producing the very unrounded value that Task 3 requires it to retain. This remains a separate Blocking finding even after fixing the table-regeneration order.

2. **Card 1's evidence-path finding is real, not merely cosmetic.** Tasks 13 [truncated by the harness]
