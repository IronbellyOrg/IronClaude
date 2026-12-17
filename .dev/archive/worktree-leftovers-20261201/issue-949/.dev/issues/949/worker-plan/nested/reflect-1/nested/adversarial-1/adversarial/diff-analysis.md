# Diff Analysis: reviewer-card Comparison (Tier 2 review of the issue-949 workflow plan)

## Metadata
- Variants compared: 3 (V1 = reviewer-1 analyzer, V2 = reviewer-2 qa, V3 = reviewer-3 refactorer)
- Subject under review: the plan `.dev/tasks/to-do/TASK-WF-designReport-20261130-195848/TASK-WF-designReport-20261130-195848.md` against `source.md` (the design report)
- Focus: correctness, coverage, deviation-classification
- Blocking grading rule (output style): Blocking only for Decision, Missing or Safety with a named affected action; everything else Medium or Note
- Taxonomy levels: L1 surface, L2 structural, L3 state mechanics (auto-tagged below)
- Counts: structural 3, content 18, contradictions 7, unique 8, shared assumptions 5

## Structural Differences

| # | Area | V1 | V2 | V3 | Level | Severity |
|---|------|----|----|----|-------|----------|
| S-001 | Verdict framing | Summary says "one defect I would grade Blocking", table grades two (R1-F1, R1-F2) | "FAIL", five Blocking rows | "three ordering problems and one contradiction", three Blocking rows | L2 | Medium |
| S-002 | Grade labels | `Blocking (Missing/Decision)` | Rows start with a "Drift:" label yet carry `Blocking (...)` grades | `Blocking (Decision)` plus the tag "broken plan check" | L1 | Low |
| S-003 | Evidence style | `tasklist line N` and `source.md:N` | full absolute paths with line ranges | short `tasklist:N`, `source.md:N`, plus some `[INFERRED]` | L1 | Low |

## Content Differences

| # | Topic | V1 | V2 | V3 | Level | Severity |
|---|-------|----|----|----|-------|----------|
| C-001 | H2 input-hash recheck (the check `stale_prompt` did at launch) is in no task | Blocking (Missing), R1-F1: no task or acceptance check tests a mismatch | Blocking (Missing), R2-F3: Task 15 carries H2/H3 by reference but no check verifies changed hashes | Medium, R3-F9: no code or check, survives only as contract text | L3 | High |
| C-002 | H3 refusal of `full-submit` fires after `adopt-create` has written a `reserved` row | Blocking (Decision), R1-F2: next wake gets `uncertain-launch`, the issue can never start after A5 | not raised as such (R2-F3 lists H3 checks as untested) | Medium, R3-F6: gate holds while the switch is false; text refusal is in Task 15 | L3 | High |
| C-003 | Task 7 needs the `[launch]` section that Task 8 adds | Medium, R1-F3 | Blocking (Decision), R2-F2 | Blocking (Decision), R3-F2: `sections["launch"]` raises KeyError | L2 | High |
| C-004 | Suite is red between Task 7 and Task 9 (`test_the_brief_has_no_level_slot`) | Medium (inside R1-F3) | Blocking (inside R2-F2) | Medium, R3-F4 | L2 | Medium |
| C-005 | Task 2 acceptance check needs the Task 3 mark path (and Task 4 to reach `settled`) | Medium, R1-F4 | Blocking (Decision), R2-F2 | Blocking (Decision), R3-F3 | L2 | High |
| C-006 | Task 2 contradiction: identical retry returns `already` (line 48) but open-handoff rule returns `blocked` (line 49) | not raised | Blocking (Decision), R2-F1 | not raised | L3 | High |
| C-007 | `sets` applied atomically with the transition; H3 `approval_event_id` and H5 `cleanup.*` are same-state writes while `start-reserved` requires `cleanup.claim` | Medium, R1-F6 (ambiguous) | not raised | Blocking (Decision), R3-F1: `start-reserved` can never succeed | L3 | High |
| C-008 | Missing coordinator lifecycle tests (AC-12 simulated claim to Dispatch, AC-7 zero `pending`/`worker-start` for failed handoffs, foreign-agent counting) | prose-only note (INF-027..032 partly covered) | Blocking (Missing), R2-F4 | not raised | L2 | High |
| C-009 | No closing task runs full suite, lint, `make sync-dev`, `make verify-sync` | not raised | Blocking (Missing), R2-F5 | Medium, R3-F10 | L2 | Medium |
| C-010 | Task 14 edits docs that Constraints (line 21) exclude | Medium, R1-F7 | not raised | Medium, R3-F8 | L2 | Medium |
| C-011 | Crash between `pending` and `mark(start-reserved)` leaves an orphan nonce | Medium, R1-F5 (fail-safe, unstated) | not raised | not raised | L3 | Medium |
| C-012 | A `failed`/`blocked` handoff stays `handed-off` forever; Rule L then blocks later creates | not raised | not raised | Medium, R3-F5 | L3 | Medium |
| C-013 | Task 4 creates the intent inside `mark(start-reserved)`; source H7 says the coordinator creates it, and no verb does | not raised | not raised | Medium, R3-F7 | L2 | Medium |
| C-014 | `HandoffError` versus `ApprovalError` (`_run_record` catches only the latter) | not raised | not raised | Note, R3-F12 | L2 | Low |
| C-015 | Head lines versus `result.md` report place; full versus full-submit wording | not tested (R1 admits) | not raised | Note, R3-F11 | L1 | Low |
| C-016 | Constraint line 26 location of open facts; Task 19 foldable into Task 4 | not raised | not raised | Note, R3-F13 | L1 | Low |
| C-017 | `pending` blocks on a lock; held lock unhandled | Note, R1-F8 (unconfirmed) | not raised | not raised | L3 | Low |
| C-018 | Coverage-matrix mapping errors | INF-025 matrix row wrong | R2-F6 Medium: matrix omits requirement spans | names INF-003, INF-008 wrongly UNMAPPED; INF-036, 053, 004, 055 mis-mapped | L2 | Medium |

## Contradictions

| # | Point of Conflict | Position A | Position B | Impact |
|---|-------------------|-----------|-----------|--------|
| X-001 | Grade of the Task 7/8 order | V1: Medium | V2, V3: Blocking (Decision) | High |
| X-002 | Grade of the missing H2 recheck | V1, V2: Blocking (Missing) | V3: Medium | High |
| X-003 | Grade of `sets` atomicity and same-state writes | V1: Medium | V3: Blocking (Decision) | High |
| X-004 | Grade of H3 `full-submit` refusal point | V1: Blocking (Decision) | V3: Medium | High |
| X-005 | Does Task 15 carry H2/H3? | V1: "Task 15 says only validate" | V2: "carries H2/H3 by reference"; V3: "survives only as contract text" | Medium |
| X-006 | V1 summary versus V1 table | "one defect Blocking" | table shows two Blocking rows | Low |
| X-007 | Grade of the Task 2 to Task 3 dependency | V1: Medium | V2, V3: Blocking (Decision) | High |

## Unique Contributions

| # | Variant | Contribution | Value |
|---|---------|-------------|-------|
| U-001 | V2 | Task 2 `already` versus `blocked` contradiction (C-006) | High |
| U-002 | V2 | Missing coordinator lifecycle acceptance tests (C-008) | High |
| U-003 | V1 | Orphan nonce between `pending` and `start-reserved` is fail-safe but unstated (C-011) | Medium |
| U-004 | V3 | No `handed-off` to `settled` transition for failed outcomes (C-012) | Medium |
| U-005 | V3 | Intent creation has no CLI verb (C-013) | Medium |
| U-006 | V3 | `HandoffError` not caught by `_run_record` (C-014) | Low |
| U-007 | V3 | Named coverage-matrix corrections with INF ids (C-018) | Medium |
| U-008 | V1 | Honest list of findings it did not test (T1-F9, F11 to F13) | Low |

## Shared Assumptions

| # | Assumption | Source agreement | Classification | Promoted |
|---|-----------|------------------|----------------|----------|
| A-001 | Plan lines and `source.md` lines quoted by all three variants are current and unmodified since the plan was written | All cite `tasklist:N` and `source.md:N` | UNSTATED | yes |
| A-002 | A text-agreement test (Task 18) is enough evidence for state-machine and guard behaviour that lives in contract prose (H1 to H10) | V1, V2, V3 treat Task 15 text plus Task 18 as the only vehicle | UNSTATED | yes |
| A-003 | The executor runs tasks in numeric order, and each task's acceptance checks run at that task's own checkpoint | Basis of C-003, C-004, C-005 | UNSTATED | yes |
| A-004 | The grading rule is "Blocking only for Decision, Missing or Safety with a named affected action" | All three label rows with it | STATED | no |
| A-005 | The thirteen T1 findings (T1-F1 to T1-F13) are the baseline each card confirms or regrades | V1, V3 say so; V2 does not | STATED | no |

## Summary
- Total structural differences: 3
- Total content differences: 18
- Total contradictions: 7
- Total unique contributions: 8
- Total shared assumptions surfaced: 5 (UNSTATED: 3, STATED: 2, CONTRADICTED: 0)
- Highest-severity items: C-001, C-002, C-003, C-005, C-006, C-007, C-008, X-001, X-002, X-003, X-004, X-007
- Taxonomy coverage: L1 = S-002, S-003, C-015, C-016; L2 = S-001, C-003, C-004, C-005, C-008, C-009, C-010, C-013, C-014, C-018; L3 = C-001, C-002, C-006, C-007, C-011, C-012, C-017, A-001, A-002 (A-003 defaults to L2). All three levels are covered.
