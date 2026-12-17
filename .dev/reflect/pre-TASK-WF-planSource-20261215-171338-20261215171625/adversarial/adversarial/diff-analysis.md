# Diff Analysis: Reviewer-card (UC-1 pre-execution audit) Comparison

## Metadata
- Generated: 2026-12-15T17:34:00Z
- Variants compared: 2 (variant-1 = reviewer 1, analyzer persona, sonnet class, 11 findings, 48 lines; variant-2 = reviewer 2, qa persona, haiku pin (self-reported GPT-5.5), 4 findings, 49 lines)
- Subject of both cards: plan `.dev/tasks/to-do/TASK-WF-planSource-20261215-171338/TASK-WF-planSource-20261215-171338.md` against `.dev/tasks/to-do/TASK-WF-planSource-20261215-171338/source.md`
- Total differences found: 28 (plus 3 promoted shared assumptions)
- Categories: structural (3), content (15), contradictions (5), unique (9), shared assumptions (3 promoted of 3 UNSTATED)
- Taxonomy tag (AD-5): L1 surface, L2 structural, L3 state-mechanics; auto-tagged by signal terms, highest level wins. Counts over the 26 debate points (S + C + X + A): L1 = 5, L2 = 14, L3 = 7.
- Blind calibrator facts available to the analysis (from `t1-calibration.md` and the two reviewer calibrations): variant-1 C = 0.73; variant-2 C = 0.70; per-finding confidence V1 F1 0.85, F2 0.85, F3 0.30, F4 0.75, F5 0.65, F6 0.60, F7 0.55, F8 0.55, F9 0.40, F10 0.50, F11 0.70; V2 F1 0.88, F2 0.90, F3 0.45, F4 0.65.

## Structural Differences

| # | Area | Variant 1 | Variant 2 | Severity | Level |
|---|------|-----------|-----------|----------|-------|
| S-001 | Overall form | Prose findings F1 to F11 plus a findings block (presentation) | A deviations table with a Severity column, failure details, then the findings block (presentation) | Low | L1 |
| S-002 | Scope disclosure | "What the reviewer checked", citations that held and a list of what was not Read (organization of evidence) | "Adherence summary" counting 48 spec units and a Notes section; no per-file evidence list | Medium | L2 |
| S-003 | Severity labelling | One label set (findings block) | Two label sets that disagree (table HIGH/MEDIUM against block CRITICAL/MAJOR) (formatting) | Low | L1 |

## Content Differences

| # | Topic | Variant 1 Approach | Variant 2 Approach | Severity | Level |
|---|-------|--------------------|--------------------|----------|-------|
| C-001 | Task 12 recreates a job by remove-then-create and accepts a lost job on a failed create | F2, blocking; cites spec repair F4 (source.md:349) | F1, blocking (safety); same citation, and adds that recovery recreates the job enabled | High | L3 |
| C-002 | Task 12 returns `exists` for a row with no `reuseSession` key | F1, blocking; cites spec repair F2 (source.md:347) | F2, blocking; same citation | High | L3 |
| C-003 | Task 12 policy pin versus the harness inventory test (`test_callsite_inventory.py:484-502`) | F3, MAJOR non-blocking | Not raised | Medium | L2 |
| C-004 | Task 11 has no outcome when `orca automations create` lacks a create-disabled option | F4, MAJOR | Notes that it did not claim the option is unavailable | Medium | L2 |
| C-005 | Task 9 acceptance expects `record` and `clear` in `--help` but depends only on Task 7 | F5, MAJOR | Not raised | Medium | L2 |
| C-006 | Unreadable state directory maps to `unknown` (Task 1) but unwritable state directory exits 3 (Task 7) | F6, MAJOR | Not raised | Medium | L3 |
| C-007 | A terminal list with no `handle` field: spec says `unknown`; Task 4 pins nothing | F7, MAJOR | Not raised | Medium | L3 |
| C-008 | Task 5 asserts "the function" writes no file while Task 4 says it writes the first-seen record | F8, MINOR | Considered; read as scoped to the no-terminal branch, not blocking | Low | L2 |
| C-009 | Task 16 acceptance bans any absolute path other than the verb install path | F9, MINOR | Not raised | Low | L2 |
| C-010 | Task 14 acceptance compares with "a run on the branch point" with no method | F10, MINOR | Not raised | Low | L2 |
| C-011 | Task 10 does not say how a fake Orca drives `bind_run` and `discover_project_run` | F11, MINOR | Not raised | Low | L2 |
| C-012 | The answer step can write the first record before the alert step reads a corrupt waiting-state file | Not raised | F3, blocking (decision) | High | L3 |
| C-013 | Completeness of the Step 1B.0 coverage matrix | Not audited | F4, MAJOR non-blocking: no rows for the migration repairs, catalogue or routing-list updates | Medium | L2 |
| C-014 | Review scope actually covered | Lists files Read and files not Read | Claims all 16 task bodies checked, 44 of 48 units adherent | Medium | L2 |
| C-015 | Gate rules (no checkbox or numbered lines, REQ ids on `Covers:` lines only) | Verified, no defect | Verified, no defect | Low | L2 |

## Contradictions

| # | Point of Conflict | Variant 1 Position | Variant 2 Position | Impact |
|---|-------------------|--------------------|--------------------|--------|
| X-001 | Whether the first-seen record write before a corrupt state-file read is a blocking defect (the plan says the answer step writes only the first-seen record and the alert step alone touches the state file; source.md:85 lists unreadable "state files" as `unknown`) | F6 treats exit-code semantics for unreadable and unwritable state as MAJOR non-blocking and does not raise the write order | F3 says blocking: the write cannot be undone when the alert step later finds the file corrupt | High |
| X-002 | What `shape_ok` does with a placeholder (`tests/engine/callsites.py:190-197`) | F3 says any placeholder word matches, so any removal template admits the harness argv | Not stated; the repository code only treats an unknown word (`None`) as matching any placeholder and tests a literal word against its pattern | Medium |
| X-003 | Whether Task 16 inherits the Task 9 dependency hole | F5 says Task 16 inherits it | Not stated; plan line 250 gives Task 16 `Depends on: Task 7, Task 8, Task 10, Task 15` | Low |
| X-004 | Severity of the same findings inside variant 2 | Not applicable | Table says F1 HIGH, F2 MEDIUM, F3 HIGH, F4 MEDIUM; findings block says CRITICAL, MAJOR, MAJOR, MAJOR | Low |
| X-005 | Reviewer identity | Reports claude-gw-tier1b, consistent with the sonnet pin | Reports GPT-5.5 against the claude-haiku-5-5 pin | Low |

## Unique Contributions

| # | Variant | Contribution | Value Assessment |
|---|---------|--------------|------------------|
| U-001 | Variant 1 | Missing-handle-field case not pinned (F7) | Medium |
| U-002 | Variant 1 | Exit-3 versus `unknown` conflict on an unreadable and unwritable state directory (F6) | Medium |
| U-003 | Variant 1 | Task 9 to Task 8 dependency hole (F5) | High |
| U-004 | Variant 1 | Harness inventory test conflict when adding a removal template (F3), with the argv shape check | Medium |
| U-005 | Variant 1 | Task 10 fake-Orca test mechanics (F11) | Low |
| U-006 | Variant 2 | Write-before-read order of the first-seen record and the state file (F3) | Medium |
| U-007 | Variant 2 | A failed recovery recreates the job through `install_net` with default arguments, so a job that was off comes back on, against source.md:183 | High |
| U-008 | Variant 2 | Coverage matrix has no rows for the migration repairs (F4) | Low |
| U-009 | Variant 2 | Adherence summary over 48 spec units | Low |

## Shared Assumptions

| A-NNN | Assumption | Source Agreement | Impact | Status |
|-------|------------|------------------|--------|--------|
| A-001 | The "Plan review findings to settle" repairs F1 to F10 and M-a to M-f at the end of source.md bind the plan: a plan line that departs from them is a defect | Both cards cite source.md:347 and :349 as authoritative | High | UNSTATED (promoted) |
| A-002 | Plan line numbers cited by the cards are the real file line numbers of the tasklist (the card header says the brief's hunk lines minus 36 for variant 1) | Both cite plan lines 194-203 for Task 12 | Low | UNSTATED (promoted) |
| A-003 | A job created under the fixed name cannot coexist with the old job of that name, so "create before remove" is not available without a verify or rename step | Both treat remove-then-create as the only path the plan allows; neither checks whether Orca allows two jobs with one name | High | UNSTATED (promoted) |

## Summary
- Total structural differences: 3
- Total content differences: 15
- Total contradictions: 5
- Total unique contributions: 9
- Total shared assumptions surfaced: 3 (UNSTATED: 3, STATED: 0, CONTRADICTED: 0)
- Highest-severity items: C-001, C-002, C-012, X-001, A-001, A-003, U-003, U-007
