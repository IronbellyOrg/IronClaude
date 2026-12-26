# Diff Analysis: plan review card comparison (second plan)

## Metadata
- Generated: 2026-12-26T02:05:00Z
- Variants compared: 2 (variant-1 = reviewer 1, analyzer; variant-2 = reviewer 2, qa)
- Total differences found: 19
- Categories: structural (1), content (6), contradictions (4), unique (6), shared assumptions (2)
- Focus: correctness, coverage, deviation-classification
- Subject of both cards: the plan `.dev/tasks/to-do/TASK-WF-issueSummaryR2-20261226-013847/TASK-WF-issueSummaryR2-20261226-013847.md` ("plan") against `source.md` in the same folder ("source").

## Structural Differences

| # | Area | Variant 1 | Variant 2 | Severity |
|---|---|---|---|---|
| S-001 | Grading layout | 17 findings in three grades (7 blocking, 8 Medium, 2 Note), a "checked with no defect" list and a "not checked" list | 10 findings, every one graded blocking, one block per finding with a "smallest fix"; no lower grade and no list of what was checked clean | Medium |

## Content Differences

| # | Topic | Variant 1 approach | Variant 2 approach | Severity |
|---|---|---|---|---|
| C-001 | Run folders under `.dev/issues/1459/draft-...` (plan:83, plan:103) against `refs/create.md:3` | Blocking (Decision), F5: stated reason is false; fix also names plan:28 and plan:135 | Blocking (Decision), F9: same; fix names the scratch-path rule and the final status allowance | Low (same conclusion) |
| C-002 | Comment sentence on what accepted bullet replies mean (source:93; plan:130, plan:134) | Blocking (Missing), F2 | Blocking (Missing), F1 | Low |
| C-003 | Acceptance check for the comment's other main limits (source:99; plan:134) | Blocking (Missing), F3 | Blocking (Missing), F2 | Low |
| C-004 | Pre-call check need not read a subagent's record (source:100; plan:64, plan:72) | Blocking (Missing), F4: also says no step creates a subagent first and plan:21 allows no other live call; fix: an existing reviewer subagent or one declared probe call | Blocking (Missing), F3: fix: resolve an existing subagent under the session's subagent directory and use the later reading route | Medium (the fixes differ on where the subagent comes from) |
| C-005 | Contamination check covers only Read calls and shell commands naming the files (source:101; plan:108) | Blocking (Decision), F7: count any tool call whose target covers those files | Blocking (Decision), F6: also treat an unresolved read as contaminated or unverifiable | Low |
| C-006 | Verdict "no action record" cannot pass Task 4 acceptance (plan:108, plan:114) | Blocking (Decision), F6: exempt folders with that verdict | Blocking (Decision), F8: add an unreadable-record branch that keeps the lookup failure and the observation identity | Low |

## Contradictions

| # | Point of conflict | Variant 1 position | Variant 2 position | Impact |
|---|---|---|---|---|
| X-001 | Checker exit code 2 counted as "not refused" (plan:62; `build_shortlist.py:154-156`) | Medium, F10: "it needs a broken fixture, so I grade it lower" | Blocking (Decision), F4: "correcting this changes which runs count as valid evidence"; acceptance can pass with zero refusals | High |
| X-002 | `before.txt` saved before the executor creates the run folder and `prompt.md` (plan:102-108) | Medium, F11: "The verdict does not use this" | Blocking (Decision), F5: "the correction changes the recorded account of what the observer changed" | Medium |
| X-003 | Final line break of the reply between the marker lines and the byte-identical save (plan:64-66, plan:108) | Medium, F13 | Blocking (Decision), F7: "the observation verdict otherwise depends on an undefined presentation choice" | High |
| X-004 | `grep -F -f` allowed as the quote check (plan:74) | Medium, F15 | Blocking (Decision), F10: "the permitted acceptance method can report success while the required prompt content is wrong" | Medium |

## Unique Contributions

| # | Variant | Contribution | Value |
|---|---|---|---|
| U-001 | 1 | Verdict "refused only" allows an observer that repeats the refused line in a message or a written-down respawn, which `refs/create.md:30` forbids (F1, blocking) | High |
| U-002 | 1 | Session start-up hooks add instructions, the branch name and the untracked file list to every subagent; the limits list is silent on this confounder (F8, Medium) | High |
| U-003 | 1 | The transcript holds one record per content block, not per message; the reader must group by message id (F9, Medium) | Medium |
| U-004 | 1 | The per-observation file and the summary file are not both told to carry both narrowing statements (F12, Medium) | Low |
| U-005 | 1 | Replies mixing `None` with other lines are counted, not named (F14, Medium; source:115) | Low |
| U-006 | 1 | Two notes: the observation upper bound is 18, not 36 (F16); the fixture generator is missing from the freeze list (F17) | Low |

## Shared Assumptions

| A-NNN | Assumption | Source agreement | Impact | Status |
|---|---|---|---|---|
| A-001 | State and guard: a subagent's transcript file is complete and readable at the moment the executor extracts it (right after the helper or observer returns). Both cards repair which transcript is read (C-004, C-006) and neither asks whether the file is fully written at that time or whether a late record can be missed. | C-004, C-006 | High: a transcript cut short gives a wrong reply or a wrong action record with no error | UNSTATED [SHARED-ASSUMPTION] |
| A-002 | Moving the run folders to `.dev/issues/draft-.../` (C-001) has no side effect: both cards assume the new location cannot collide with a real draft folder of this worktree, stays out of the commit, and is covered by the plan's cleanup and final status check once the allowed paths are edited. | C-001 | Medium | UNSTATED [SHARED-ASSUMPTION] |

## Summary
- Total structural differences: 1
- Total content differences: 6
- Total contradictions: 4
- Total unique contributions: 6
- Total shared assumptions surfaced: 2 (UNSTATED: 2, STATED: 0, CONTRADICTED: 0)
- Highest-severity items: X-001, X-003, U-001, U-002, A-001
- Similarity check: 19 difference points over 27 findings in total; far above the 10 percent threshold, so the debate runs.
