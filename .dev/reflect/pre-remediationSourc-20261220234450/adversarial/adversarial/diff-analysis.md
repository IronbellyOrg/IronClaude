# Diff Analysis: reviewer-card Comparison (reflect pre-review of the issue 1153 plan)

## Metadata

- Generated: 2026-12-21T00:10Z (orchestrator-run diff pass; no sub-agent)
- Variants compared: 2
  - Variant 1: `variant-1-original.md` = reviewer 1 card (analyzer persona, pinned claude-sonnet-5-5), 5 findings, verdict FAIL
  - Variant 2: `variant-2-original.md` = reviewer 2 card (qa persona, pinned claude-haiku-5-5), 3 findings, verdict FAIL
- Subject of both cards: the plan `.dev/tasks/to-do/TASK-WF-remediationSourc-20261220-234135/TASK-WF-remediationSourc-20261220-234135.md` against its spec `.../source.md`
- Total differences found: 18
- Categories: structural (3), content (8), contradictions (2), unique (8), shared assumptions (3 enumerated, 2 promoted)

## Structural Differences

| # | Area | Variant 1 | Variant 2 | Severity |
|---|------|-----------|-----------|----------|
| S-001 | Section layout | Verdict, What I checked (per-file bullets with line anchors), Findings (F1-F5 prose), Findings block | Verdict, What I checked (scope paragraph), Findings (F1-F3 prose), Deviations table, Adherence summary, Findings block | Medium |
| S-002 | Verdict line | "FAIL. The plan's facts are true to the repository and the task order works. One real contradiction ... blocks it (F1)" | "FAIL", with "Two blocking gaps remain" | Low |
| S-003 | Extra summary blocks | none | Deviations table (Drift / MEDIUM / LOW) and an adherence summary (25 units, 23 covered) | Low |

## Content Differences

| # | Topic | Variant 1 Approach | Variant 2 Approach | Severity |
|---|-------|--------------------|--------------------|----------|
| C-001 | Files-scope contradiction (source.md:32 vs Tasks 2 and 4) | Names both unlisted test files (`test_conflicts_core.py`, `test_conflict_sync_protocol.py`), blocking, and gives a repair (move the step 10(d) pins to `test_pr_open_check.py` / `test_static_grep.py`; add the Task 2 file to Files or drop that test) | Same defect, blocking, does not name the files, offers no repair ("changes either the approved scope or the executor's required edits") | Medium |
| C-002 | Missing lint and type check (source.md:33) | F4, MAJOR, blocking false | F1, MAJOR, blocking true (category missing-requirement) | High |
| C-003 | REQ-1153001 / REQ-1153002 absent from every task | F3, MAJOR, not blocking | not reported | Medium |
| C-004 | Fenced remote read needs a leading `git` for `test_allowed_tools_cover_every_program` | F2, MAJOR, not blocking, cites the test at test_conflict_sync_protocol.py:724-746 and the allowed set at :40 | not reported | Medium |
| C-005 | Fake gh state read in the Task 6 scenario driver | F5, MINOR: fake `pr view` prints all of view.json, the driver must parse JSON | not reported | Low |
| C-006 | Coverage-matrix completeness | not reported | F3, MINOR: no rows for the blocked-status/no-waiver constraint (source.md:48-50) or the follow-up exclusion (source.md:57) | Low |
| C-007 | Depth of repository grounding | Reads fsm.py, conflicts.py, SKILL.md, conflict-mechanical.md, five test files and the fixtures; confirms line anchors | Reads plan and spec only ("No commands or tests were run"); no repository anchors checked | Medium |
| C-008 | Stance toward the Tier 1 card | Confirms both Tier 1 findings and extends them | Says the Tier 1 claim that neither gap blocks execution "is incorrect" | Medium |

## Contradictions

| # | Point of Conflict | Variant 1 Position | Variant 2 Position | Impact |
|---|-------------------|--------------------|--------------------|--------|
| X-001 | Does the missing lint/type check block execution? | `variant-1-original.md` F4: `"blocking":false` | `variant-2-original.md` F1: `"blocking":true` | High |
| X-002 | Model identity inside one card | (Variant 1 card: model claude-sonnet-5-5, self-report "claude-gw-tier1b (Claude ...)") | (Variant 2 card: model claude-haiku-5-5, self-report "OpenAI ChatGPT; exact model identifier is not exposed") | Medium (intra-variant, Variant 2) |

## Unique Contributions

| # | Variant | Contribution | Value Assessment |
|---|---------|--------------|------------------|
| U-001 | 1 | Checks that tests slicing SKILL.md from the Wave 6 line to Wave 6b still find their fragments after a new bullet is inserted | High |
| U-002 | 1 | Fence first-word test hazard (C-004) | High |
| U-003 | 1 | Missing REQ-ID traceability (C-003) | Medium |
| U-004 | 1 | Fake gh JSON parse (C-005) | Low |
| U-005 | 1 | Concrete repair options for the scope contradiction | Medium |
| U-006 | 2 | Coverage-matrix omission (C-006) | Low |
| U-007 | 2 | Deviations table and adherence summary with unit counts | Low |
| U-008 | 2 | Explicit per-finding grade reasoning ("Blocking (Missing)", "Blocking (Decision)") | Low |

## Shared Assumptions

| A-NNN | Assumption | Source Agreement | Classification | Promoted |
|-------|------------|------------------|----------------|----------|
| A-001 | The Files list and the scope line in source.md bind the plan | Both cards raise the scope contradiction (C-001) | STATED (source.md:32) | no |
| A-002 | A lint and type requirement must be a plan-level acceptance line, even though the `--submit` tail runs a regression gate (test and lint commands) after implementation | Both cards raise the lint gap (C-002) | UNSTATED | yes |
| A-003 | The plan must conform to `source.md` as the sole scope authority, not to the wider troubleshoot REPORT.md the source was written from | Both cards measure the plan against source.md only | UNSTATED | yes |

### Promoted shared-assumption diff points

| # | Assumption | Impact | Status |
|---|------------|--------|--------|
| A-002 | Plan-level lint acceptance is required despite a later regression gate | Decides whether finding C-002 is blocking or Medium | open |
| A-003 | source.md is the sole scope authority | Decides the repair for C-001 (move the tests, or widen Files) | open |

## Summary

- Total structural differences: 3
- Total content differences: 8
- Total contradictions: 2
- Total unique contributions: 8
- Total shared assumptions surfaced: 3 (UNSTATED: 2, STATED: 1, CONTRADICTED: 0)
- Highest-severity items: C-002, X-001
- Diff points for convergence (S + C + X + A): 15
- Taxonomy tags: L1 (S-002, S-003, X-002); L2 (S-001, C-001, C-002, C-003, C-006, C-007, C-008, X-001, A-002, A-003); L3 (C-004 allowed-program guard, C-005 state read)
