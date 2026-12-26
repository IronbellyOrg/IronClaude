# Diff Analysis: reviewer-card Comparison

## Metadata
- Generated: 2026-12-26T00:56:33Z
- Variants compared: 2
- Total differences found: 17
- Categories: structural (3), content (3), contradictions (1), unique (9), shared assumptions (1)
- Variant 1: `variant-1-original.md`, copy of `reviewer-cards/reviewer-1-card.yaml` (persona analyzer, 7 findings F1 to F7)
- Variant 2: `variant-2-original.md`, copy of `reviewer-cards/reviewer-2-card.yaml` (persona qa, 3 findings F1 to F3)
- Focus areas: correctness, coverage, deviation-classification
- Subject of both cards: the plan `.dev/tasks/to-do/TASK-WF-issueSummary-20261226-003123/TASK-WF-issueSummary-20261226-003123.md` reviewed against `.dev/tasks/to-do/TASK-WF-issueSummary-20261226-003123/source.md`
- Blind calibration (confidence-calibrator, attached for weighting): Variant 1 card 0.68; per finding F1 0.90, F2 0.87, F3 0.72, F4 0.80, F5 0.65, F6 0.70, F7 0.55. Variant 2 card 0.76; per finding F1 0.80, F2 0.45, F3 0.55.

## Structural Differences

| # | Area | Variant 1 | Variant 2 | Severity |
|---|------|-----------|-----------|----------|
| S-001 | Header and presentation (formatting) | Three header fields (persona, model_class, model); prose verdict line; one bold heading per finding with bullets | Four header fields (adds model_observed); opens with a two-row status table; findings as one numbered list | Low |
| S-002 | Section ordering and wording style | Verdict, scope note, "What I checked", findings F1 to F7, one "Noted, not a finding" line, findings block | Status table, verdict, findings 1 to 3 each ending with a suggested correction, two closing statements, findings block | Low |
| S-003 | Finding granularity and organization | 7 findings (5 blocking, 2 minor); test-pin defects split into three findings (F1, F2, F3) | 3 findings (2 blocking, 1 non-blocking); no test-pin findings | Medium |

## Content Differences

| # | Topic | Variant 1 Approach | Variant 2 Approach | Severity |
|---|-------|--------------------|--------------------|----------|
| C-001 | Task 2 acceptance check and the pointer files (validation rule of plan line 71) | F4, blocking: plan line 71 excuses only files of Tasks 3 to 8, but `WORKER-CONTRACT.md` and `start-worker.md` (plan line 43) are changed only by Task 9. Cites plan 71 and 43 | F1, blocking: same defect; names only the coordinator reference; also cites plan 195-198 and `src/superclaude/skills/sc-coordinator-protocol/refs/start-worker.md:1-8`; proposes "Tasks 3 to 9" | Low |
| C-002 | Task 2 trim and the stop-and-ask guard conditions of `src/superclaude/core/HOW-WE-WORK.md:415` | F5, blocking: the trim drops "several worktrees" and "a worktree missing from `orca worktree list`"; no listed check covers them; adds "I found no test that pins these words". Cites plan 67-70 only in the block | F2, blocking: same defect; cites plan 67-70 and the guide line 415 in the block; proposes keeping the conditions while trimming explanatory wording | Low |
| C-003 | Overall verdict and blocker count | "Should not be built as written": 5 blocking, 2 minor | "FAIL": 2 blocking, 1 non-blocking | Medium |

## Contradictions

| # | Point of Conflict | Variant 1 Position | Variant 2 Position | Impact |
|---|-------------------|--------------------|--------------------|--------|
| X-001 | Completeness of the blocking set after a review of "relevant existing instructions and tests" | Three further blockers exist in pinned tests: launch-prompt checksum (F1), `CLAUDE.md` section checksum (F2), `CLAUDE.md` byte ceiling (F3) | States it reviewed the relevant tests and found exactly two blocking defects; names none of the three pins | High |

## Unique Contributions

| # | Variant | Contribution | Value Assessment |
|---|---------|--------------|------------------|
| U-001 | Variant 1 | F1: Task 7 edits `launch-prompt.md`, pinned whole by sha256 in `tests/skills/test_issue_protocol.py`, while requiring that test to pass unchanged | High |
| U-002 | Variant 1 | F2: Task 3 edits `CLAUDE.md` line 155 inside a section pinned by sha256 in `tests/core/test_project_claude_md_absolute_rules.py` | High |
| U-003 | Variant 1 | F3: `CLAUDE.md` is near its tested 18846-byte ceiling; Task 3's added text exceeds the room | High |
| U-004 | Variant 1 | F6 (minor): new examples `issue-289-wtrule` have no login and would set off the new warning | Medium |
| U-005 | Variant 1 | F7 (minor): a login with a run of 2 to 4 digits has no valid name for work with no issue | Low |
| U-006 | Variant 1 | Note, not a finding: `docs/user-guide/commands.md:1665` still shows an old branch prefix; outside the issue's file list | Low |
| U-007 | Variant 2 | F3 (MAJOR label, non-blocking): `source.md:34` names lint, formatting and a final bounded-diff review that no task or handoff carries | Medium |
| U-008 | Variant 2 | Statement that all eight numbered requirements map to tasks and the two unmatched inferred requirements are covered in substance | Low |
| U-009 | Variant 2 | A concrete correction attached to every finding | Low |

## Shared Assumptions

| # | Agreement Source | Assumption | Classification | Promoted |
|---|------------------|------------|----------------|----------|
| A-001 | C-002 (both cards ask to keep the two stop cases) | The two stop cases can be kept inside the guide section's tested 500-word boundary (the section is at 499 words) together with the new naming text; neither card checks this limit | UNSTATED | Yes |
| (not promoted) | C-001 | Acceptance checks are evaluated at the end of each task, in task order, so Task 2's check runs before Task 9 | STATED (Variant 2: "before reaching the task that fixes it") | No |
| (not promoted) | C-002 | "Any other state: stop and ask" does not already cover the two named cases, because all the listed positive checks can pass in those states | STATED (both cards) | No |

### Promoted shared assumptions

| # | Assumption | Impact | Status |
|---|------------|--------|--------|
| A-001 [SHARED-ASSUMPTION] | Keeping the two stop cases fits the 500-word boundary of the guide section | If false, the agreed correction for C-002 cannot be applied as proposed and the limit itself becomes a question for the coordinator | Open for debate |

## Taxonomy tags (AD-5)

| Diff point | Level | Signal |
|------------|-------|--------|
| S-001 | L1 | formatting, presentation |
| S-002 | L1 | wording, style |
| S-003 | L2 | organization |
| C-001 | L3 | validation rule |
| C-002 | L3 | guard |
| C-003 | L2 | default (no signal) |
| X-001 | L2 | default (no signal) |
| A-001 | L3 | boundary |

## Summary
- Total structural differences: 3
- Total content differences: 3
- Total contradictions: 1
- Total unique contributions: 9
- Total shared assumptions surfaced: 3 (UNSTATED: 1, STATED: 2, CONTRADICTED: 0)
- Highest-severity items: X-001 (High); U-001, U-002, U-003 (High value)
- Similarity check: 17 differences over 10 findings; far above the 10% threshold, so the debate runs.
