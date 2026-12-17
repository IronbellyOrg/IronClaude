# Diff Analysis: reflect reviewer cards comparison

## Metadata

- Generated: 2026-12-03T12:35Z
- Variants compared: 2 (V1 = reviewer 1 analyzer card, 10 findings N1-N10; V2 = reviewer 2 qa card, 6 findings QA-1..QA-6)
- Total differences found: 31
- Categories: structural (2), content (15), contradictions (3), unique (8), shared assumptions (3)

## Structural Differences

| # | Area | V1 | V2 | Severity |
|---|---|---|---|---|
| S-001 | Sections | Findings, status of each first-pass finding F1..F6, unchecked list | Findings, coverage audit of the spec | Low |
| S-002 | Labels | Grade only (Blocking(Missing/Decision/Safety), Medium, Note) | Same grades plus a "Drift" category column and a HIGH/MEDIUM severity column that disagrees with the grade in one row | Low |

## Content Differences

| # | Topic | V1 approach | V2 approach | Severity |
|---|---|---|---|---|
| C-001 | Plugin copies of the hooks | N2: Blocking (Missing); guard and identity hook copies; names 4 tests incl. tests/cli/test_install_hooks.py; executable bit | QA-1 (first half): Blocking (Missing); guard copy and the stamp test only | Low (same conclusion) |
| C-002 | Abbreviated `--force` | N3: Blocking (Decision); did not run git | QA-4: Blocking (Safety); relies on first-pass scratch run | Low (same conclusion) |
| C-003 | Forced add outside command position | N4: Blocking (Decision); `find -exec`, `rebase -x` | not raised | High |
| C-004 | Design-table message ids needed by Task 3 tests | N1: Blocking (Missing); move the two table rows into Task 3 | not raised | High |
| C-005 | Existing tests broken by a branch-bound FS record | N5: Medium; FS binding at test_launch_level_guard.py:783 and push rows :2303-2310 | QA-1 (second half): Blocking (Missing); worker test test_launch_level_guard_worker.py:369-395 runs branchless `pending --level full-submit` | Medium (different tests, different grade) |
| C-006 | Diagnostic for branchless/non-canonical pushes | N5: place the new class after PROTECTED and PUSHFORM so `git push origin HEAD` keeps LL-PUSH-FORM | QA-2: Blocking (Decision); "every push by LL-PUSH-BRANCH" cannot hold; require denial, with LL-PUSH-BRANCH only for permitted canonical pushes | Medium |
| C-007 | `..` in the branch rule | N9: Note | QA-3: Blocking (Decision) | Medium |
| C-008 | Older guard reading a new record | not raised as a test gap | QA-5: Medium; add a pre-change-guard compatibility case | Low |
| C-009 | Older identity hook | N7: Medium; every Bash call of an FS session blocked; add a version stamp/check | not raised | Low |
| C-010 | Residual push-from-script gap | N6: Medium; owner decision | not raised | Medium |
| C-011 | Source spans missing from the matrix | not raised | QA-6: Medium; source.md:7, source.md:14 | Low |
| C-012 | One-word-record statements in docs/code | N8: Medium; orca_worktree.py:61, :1649, design doc :73-74; refutes brief.py:161 | not raised | Low |
| C-013 | Record format precision | N10: Note; newline and read bound | not raised | Low |
| C-014 | Task 2 read-limit instruction | F3 status: Medium; LIMIT is shared | not raised | Low |
| C-015 | Reviewer identity | self-report matches the pinned model | self-report says an OpenAI GPT model while the card header pins the haiku-class alias | Low |

## Contradictions

| # | Point of Conflict | V1 Position | V2 Position | Impact |
|---|---|---|---|---|
| X-001 | Grade of the `..` inconsistency between Task 1 acceptance (plan line 34) and the Constraints rule (plan line 22) | Note | Blocking (Decision) | Medium |
| X-002 | Grade of breakage of existing tests by the new record | Medium (N5) | Blocking (Missing) (QA-1) | Medium |
| X-003 | Grade of the "every push by LL-PUSH-BRANCH" acceptance bullet | Medium within N5 (class order only) | QA-2 text says Blocking (Decision), its evidence column says MEDIUM | Medium |

## Unique Contributions

| # | Variant | Contribution | Value Assessment |
|---|---|---|---|
| U-001 | V1 | N4: detect forced add in the whole-text scan as well as the subcommand table | High |
| U-002 | V1 | N1: Task 3 tests read the design table, so the two rows must move into Task 3 | High |
| U-003 | V1 | N6: pre-push hook left unchanged leaves a script-push gap | Medium |
| U-004 | V1 | N7: older identity hook | Medium |
| U-005 | V1 | N8 and N10: more one-word-record statements; exact record format | Low |
| U-006 | V2 | QA-5: older-guard compatibility test | Medium |
| U-007 | V2 | QA-6: two source spans absent from the matrix | Low |
| U-008 | V2 | QA-1: the worker test that pins a one-word full-submit record | High |

## Shared Assumptions

| A-NNN | Assumption | Source Agreement | Impact | Status |
|---|---|---|---|---|
| A-001 | The two-line record (word, then `branch=<name>`) is the right carrier for the approved branch; no variant weighs a sidecar file or a separate field | Both review Tasks 1 to 3 on that format | High (it fixes Tasks 1 to 3 and the older-copy behaviour) | UNSTATED, promoted |
| A-002 | Binding the remote destination name is enough: a push of any local ref to the recorded branch name is acceptable | Both accept the canonical-push regex `src:dest` | Medium | UNSTATED, promoted |
| A-003 | The plan's scope rule "edit src/, tests/ and docs only" can coexist with copying hooks into plugins/ | QA-1 notes the tension; N2 does not | Medium | STATED (QA-1), not promoted |

## Summary

- Total structural differences: 2
- Total content differences: 15
- Total contradictions: 3
- Total unique contributions: 8
- Total shared assumptions surfaced: 3 (UNSTATED: 2, STATED: 1, CONTRADICTED: 0)
- Highest-severity items: C-003, C-004, C-008 (unique blocking), X-001, X-002, X-003
