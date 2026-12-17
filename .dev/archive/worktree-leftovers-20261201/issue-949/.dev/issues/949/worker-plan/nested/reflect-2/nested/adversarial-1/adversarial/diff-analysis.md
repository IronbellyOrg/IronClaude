# Diff Analysis: reviewer-card Comparison (Tier 2 review of the regenerated issue-949 plan)

## Metadata
- Variants compared: 3 (V1 = reviewer-1 analyzer, V2 = reviewer-2 qa, V3 = reviewer-3 refactorer)
- Subject: the plan `.dev/tasks/to-do/TASK-WF-designReport-20261130-204955/TASK-WF-designReport-20261130-204955.md` against its `source.md`
- Focus: correctness, coverage, deviation-classification
- Blocking grading rule: Blocking only for Decision, Missing or Safety with a named affected action; a real defect nothing named rests on is Medium; form only is a Note
- Counts: structural 3, content 18, contradictions 7, unique 5, shared assumptions 4

## Structural Differences

| # | Area | V1 | V2 | V3 | Level | Severity |
|---|------|----|----|----|-------|----------|
| S-001 | Verdict framing | summary says "four defects" and "one more Blocking", table has five Blocking rows | "FAIL", seven Blocking rows | "FAIL: 6 Blocking findings", six Blocking rows | L2 | Low |
| S-002 | Grade labels | `Blocking (Decision/Missing)` | same, plus a Deviations table that tags the same rows "Drift ... MEDIUM" | same as V1 | L1 | Low |
| S-003 | Evidence style | relative `test_x.py:NN` | full absolute paths | relative, many line ranges | L1 | Low |

## Content Differences

| # | Topic | V1 | V2 | V3 | Level | Severity |
|---|-------|----|----|----|-------|----------|
| C-001 | Existing tests pin the old launch wording that Tasks 12, 13 and 15 rewrite | Blocking (Decision) R1-F1 | Blocking (Missing) R2-F2 | Blocking (Missing) R3-F1 | L2 | High |
| C-002 | Plugin mirror of the guard must stay byte-identical; Constraints exclude `plugins/` | Blocking (Decision) R1-F2 | Blocking (Decision) R2-F3 | Blocking (Decision) R3-F2 | L2 | High |
| C-003 | Task 4 AC-10 ("second mark returns intent-exists") cannot be reached | Blocking (Decision) R1-F3 | not confirmed as impossible (notes on T1-F3) | Blocking (Decision) R3-F3 | L3 | High |
| C-004 | `handoff-create` has no flags for the `worktree` object (status, first_tab, warnings) | Blocking (Missing) R1-F4 | Blocking (Missing) R2-F4 | Blocking (Missing) R3-F4 | L2 | High |
| C-005 | Task 13 edit list leaves SKILL.md lines that say the claim launches | Blocking (Missing) R1-F5 | Blocking (Decision) R2-F5 | Blocking (Missing) R3-F5 | L2 | High |
| C-006 | Task 13 acceptance 1 relies on Task 18's text test, a later task | not raised | Blocking (Decision) R2-F6 | Blocking (Decision) R3-F6 | L2 | High |
| C-007 | Task 1 requires a non-empty `worktree_key` for `ready`, but a new worktree has `match_key: null` | not raised | Blocking (Decision) R2-F1 | not raised | L3 | High |
| C-008 | INV-015 (stored Dispatch id equals Orca's row) has no carrier in Task 4 or Task 12 | not raised | Blocking (Missing) R2-F7 | Medium R3-F11 | L2 | Medium |
| C-009 | `claim_started_at` optional for failed records, so failed ids collide and `already` hides a later failure | Medium R1-F6 | not established (clarification note) | Medium R3-F7 | L3 | Medium |
| C-010 | Closed vocabularies (`reason`, `error_code`) are never listed | Medium R1-F7 | not blocking | Medium R3-F13 | L2 | Medium |
| C-011 | No way to settle a record stuck at `handed-off` (after `adopt-create`) or `start-reserved` | Medium R1-F8 | inherited limitation, not a plan deviation | Medium R3-F8 | L3 | Medium |
| C-012 | Contract liveness text keys on `Command:` lines a governed agent lacks | Medium (inferred) R1-F9 | advisory A1 | Medium R3-F12 | L2 | Medium |
| C-013 | Task 15 lacks `Depends on: Task 8` | Note R1-F10 | note | Note R3-F15c | L1 | Low |
| C-014 | Task 6 concurrency results omit `lock-held` | not raised | mentioned as weakness, not blocker | Medium R3-F9 | L3 | Medium |
| C-015 | Governed brief keeps `[head]` lines that forbid commit and push; "one boolean" claim in Task 19 is false | not raised | not raised | Medium R3-F10 | L2 | Medium |
| C-016 | Adoption row keyed by issue and stage blocks any second governed start | not raised | not raised | advisory Medium R3-F14 | L3 | Medium |
| C-017 | Task 5 cites a helper (test_launch_level_guard_worker.py:253) as a test | Note | not raised | Note R3-F15b | L1 | Low |
| C-018 | Coverage rows INF-003 to INF-068 are false negatives of the word matcher | agrees | agrees | agrees | L2 | Low |

## Contradictions

| # | Point of Conflict | Position A | Position B | Impact |
|---|-------------------|-----------|-----------|--------|
| X-001 | Is AC-10 unreachable? | V1, V3: yes (Blocking Decision) | V2: not unconditional; reachable by a fresh-revision same-state call and the crash case | High |
| X-002 | Grade of the missing INV-015 check | V2: Blocking (Missing) | V3: Medium | Medium |
| X-003 | Is Task 13 acceptance 1 a forward check? | V2, V3: yes, Blocking | V1: not raised | High |
| X-004 | Do failed ids collide? | V1, V3: yes, Medium | V2: not established | Low |
| X-005 | Is the stuck-record settle gap a plan defect? | V1, V3: Medium plan gap | V2: inherited design limitation, not a plan deviation | Medium |
| X-006 | Label of the Task 13 edit-list finding | V1, V3: Missing | V2: Decision | Low |
| X-007 | Does `T1-F10` (form notes) hold? | V1, V3: Note | V2: "not broken checks" | Low |

## Unique Contributions

| # | Variant | Contribution | Value |
|---|---------|-------------|-------|
| U-001 | V2 | null `worktree_key` on a created worktree (C-007) | High |
| U-002 | V3 | `lock-held` in the concurrency acceptance (C-014) | Medium |
| U-003 | V3 | governed brief head lines versus commit and push (C-015) | Medium |
| U-004 | V3 | adoption row blocks a second attempt (C-016) | Medium |
| U-005 | V2 | INV-015 record-side check missing from Task 12's observation list (C-008) | Medium |

## Shared Assumptions

| # | Assumption | Source agreement | Classification | Promoted |
|---|-----------|------------------|----------------|----------|
| A-001 | The test lines, plan lines and code lines the cards cite are current and unmodified since the cards were written | all three cite `file:NN` | UNSTATED | yes |
| A-002 | The executor runs each task's acceptance checks at that task's own checkpoint, and Task 19's `uv run pytest` is a real gate | basis of C-001, C-002, C-005, C-006 | UNSTATED | yes |
| A-003 | A Blocking grade needs a named affected action: an edit outside the Constraints (the plugin mirror) is a Decision finding, not a Safety one | all three grade C-002 Decision | STATED | no |
| A-004 | Record-side behaviour can be fully specified from plan text because `handoff.py` does not exist yet, so state-machine findings (C-003) rest on reading the plan, not on code | R1, R3 say so; V2 reads it differently | UNSTATED | yes |

## Summary
- Total structural differences: 3
- Total content differences: 18
- Total contradictions: 7
- Total unique contributions: 5
- Total shared assumptions surfaced: 4 (UNSTATED: 3, STATED: 1, CONTRADICTED: 0)
- Highest-severity items: C-001 to C-007, X-001, X-003
- Taxonomy coverage: L1 = S-002, S-003, C-013, C-017; L2 = S-001, C-001, C-002, C-004, C-005, C-006, C-008, C-010, C-012, C-015, C-018; L3 = C-003, C-007, C-009, C-011, C-014, C-016, A-001, A-002, A-004. All three levels are covered.
