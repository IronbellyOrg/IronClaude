# Diff Analysis: reviewer-card comparison (UC-2 post-execution audit, zero-setup watcher + R36 removal)

## Metadata
- Generated: 2026-11-20 (depth quick)
- Variants compared: 3 (variant-1 = reviewer 1 analyzer, calibrated 0.70; variant-2 = reviewer 2 qa, calibrated 0.80; variant-3 = reviewer 3 refactorer, calibrated 0.90)
- Categories: structural (2), content (7), contradictions (7), unique (6), shared assumptions (3)

## Structural Differences
| # | Area | V1 | V2 | V3 | Severity |
|---|---|---|---|---|---|
| S-001 | Per-task rows | prose lines, evidence as path:line, [INFERRED] tag on unread rows | table with one evidence cell per task, no [INFERRED] tags | bullet lines, partial [INFERRED] tags | Low |
| S-002 | Deviation section | 5 entries, all Notes except one authorized | 4 entries, all "Regression", D1-D3 HIGH | 6 entries, 1 blocking regression, 1 medium drift, notes | Medium |

## Content Differences
| # | Topic | V1 | V2 | V3 | Severity |
|---|---|---|---|---|---|
| C-001 | Verdict basis | read ~17 of 28 tasks live, rest from ledger | read tests and sources, cites test line per task | read sources, ~20 tasks live | Medium |
| C-002 | Dispatcher runtime defects | none | signal-killed child, fractional-second brake, deadline overrun | deadline overrun only (Medium) | High |
| C-003 | Doc state | R11 row and ledger path stale | none | runbook manual fallback still tells operators to use label approval and config key labels.approval | High |
| C-004 | Test adequacy | not read | Task 11 spec-judgment test is rendering-only | not read | Medium |
| C-005 | Reuse / duplication | none | none | five reuse misses (valid_repo, _json helpers, atomic write, private import, duplicated warning test) | Low |
| C-006 | Safety scan | github.py read-only confirmed; two --method lines not opened | none | full scan: writers only complete.py and repo_init.py, subprocess only runner.py | Medium |
| C-007 | Verdict on whole | no regressions found | FAIL | one blocking doc regression, rest advisory | High |

## Contradictions
| # | Point of Conflict | V1 | V2 | V3 | Impact |
|---|---|---|---|---|---|
| X-001 | T23 loop cap met? | met | partially (regression: no deadline over setup, signal kill, timestamp) | partially (drift: cap only stops starting children) | High |
| X-002 | T26 documentation met? | met [INFERRED] | met | partially (regression: runbook stale on label approval) | High |
| X-003 | T9 warning always printed? | partially (suppressed when account excluded) | met | met | Low |
| X-004 | T11 acceptance test for spec judgment | met [INFERRED] | partially (test passes route as input) | met | Medium |
| X-005 | T28 record complete? | partially (R11 row, to-do ledger path) | met | met | Low |
| X-006 | run-all exit 1 outside the plan | Note drift | met | met | Low |
| X-007 | Severity of the same 270 s cap finding | not raised as defect (advisory only) | HIGH regression | Medium drift | High |

## Unique Contributions
| # | Variant | Contribution | Value |
|---|---|---|---|
| U-001 | V2 | A child killed by a signal (negative exit code, timed_out false) bypasses the store check at dispatch.py:449 | High |
| U-002 | V2 | Fractional-second `since` vs whole-second stored timestamps can let a second launch through after a timeout | Medium |
| U-003 | V3 | Host config /home/coder/.config/superclaude/issue-watch.json may now fail to load (labels.approval rejected) | High |
| U-004 | V3 | complete.py ignores the `outcome:` value inside the result file; Status moves on the caller's --outcome | Medium |
| U-005 | V3 | Repo name from Orca registry not validated before building the config path; temp files without O_NOFOLLOW; approval field name configurable in one place, hard-coded in another | Low |
| U-006 | V1,V3 | Diff includes unrelated untracked files from other sessions (.dev/reflect/pre-planDecision6BFo-*, .dev/troubleshoot/...); launch-prompt.md header says "Four blocks" | Low |

## Shared Assumptions
| A-NNN | Assumption | Source Agreement | Impact | Status |
|---|---|---|---|---|
| A-001 | The R36 removal is the owner's intended end state, so missing value-time code is not a deviation | all three treat it as authorized | High | STATED (brief) |
| A-002 | The uncommitted working tree is a stable review target | all three read live files; V2 flags no isolated snapshot | Medium | UNSTATED (V2 notes it only as a gap) |
| A-003 | The ledger's per-task evidence can stand in for unread files | V1 and V3 use it for unread tasks | Medium | STATED (V1, V3 mark [INFERRED]) |

## Summary
- Total structural differences: 2; content: 7; contradictions: 7; unique contributions: 6; shared assumptions: 3 (UNSTATED 1, STATED 2, CONTRADICTED 0)
- Highest-severity items: C-002, C-003, C-007, X-001, X-002, X-007, U-001, U-003
