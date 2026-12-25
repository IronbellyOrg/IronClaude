# Diff Analysis: reviewer card comparison

## Metadata

- Generated: 2026-12-25T04:36:00Z
- Variants compared: 2 (Variant 1 = reviewer 1, persona analyzer; Variant 2 = reviewer 2, persona qa)
- Subject of both cards: the plan `.dev/tasks/to-do/TASK-WF-issueSummary-20261225-041602/TASK-WF-issueSummary-20261225-041602.md` reviewed against `source.md` in the same folder (the second review, of the regenerated plan)
- Total differences found: 25
- Categories: structural (2), content (5), contradictions (2), unique (15), shared assumptions (1)
- Focus: correctness, coverage, deviation-classification

## Structural Differences

| # | Area | Variant 1 | Variant 2 | Severity |
|---|------|-----------|-----------|----------|
| S-001 | Presentation of findings | Fifteen prose findings F1 to F15 in one section, the last six tagged "(not blocking)" in the heading | One finding in one paragraph that carries its own grade, evidence and repair | Low |
| S-002 | Account of what was checked | Names the code files it read, the test files it did not open, and says which findings rest on knowledge of git | Names the plan and spec checks it made (19 acceptance criteria, 13 carried-forward findings, 6 tool behaviours, 4 candidate findings); reports no code read | Medium |

## Content Differences

| # | Topic | Variant 1 Approach | Variant 2 Approach | Severity |
|---|-------|--------------------|--------------------|----------|
| C-001 | Review surface | Checks the plan's statements against the code (cleanup script, plan gate, sweep, bulky-file rules, issue launcher, ignore rules) and against how git behaves | Checks each spec criterion against the acceptance bullets of the covering task | High |
| C-002 | Basis of the FAIL verdict | 9 blocking findings, in Tasks 3, 5, 8, 9, 11, 12 and 15 | 1 blocking finding, in Tasks 7 and 8 | Medium |
| C-003 | Severity label of the one shared finding (Task 8 needs a removal command Task 7 never observes) | F5, labelled CRITICAL and blocking; also names two more unobserved behaviours (`orca worktree rm`, `git clean` inside a submodule) | F1, labelled MAJOR and blocking; limited to the fallback removal and the unforced removal after it; cites plan line 160 and spec lines 83-84 | Low |
| C-004 | Stated repair | Only F4 states a repair (use `git check-ignore -q` and expect exit code 1) | Its finding states the repair: "Add a probe case that observes the fallback procedure and verifies subsequent unforced removal" | Medium |
| C-005 | Check of the first review's findings | Does not report on the 13 carried-forward findings | Reports that it checked all 13 carried-forward findings and the six tool behaviours the spec requires execution to observe, and found them handled | Medium |

## Contradictions

| # | Point of Conflict | Variant 1 Position | Variant 2 Position | Impact |
|---|-------------------|--------------------|--------------------|--------|
| X-001 | Whether the acceptance checks of the tasks other than 7 and 8 hold (validation of the checks) | "There are 9 blocking findings": checks that cannot pass or cannot fail in Tasks 3, 5, 9, 11, 12 and 15 | "Checked all 19 acceptance criteria against the covering tasks' acceptance bullets" and "One blocking gap remains" | High |
| X-002 | Whether Task 12's pass condition can fail (guard on the scratch test) | F8: "nothing attempts removal, so 'no worktree was removed while...' (line 219) is always true" and one stated reason is false | "The scratch test now has failure conditions independent of actual removal, and separate fixture tests cover removal. I found no additional blocking gap in those candidates." | High |

## Unique Contributions

| # | Variant | Contribution | Value Assessment |
|---|---------|--------------|------------------|
| U-001 | 1 | F1: a second packing run in the same period can overwrite an archive whose originals are already removed | High |
| U-002 | 1 | F2: unsaved work is defined by commits "on any branch"; commits with no branch (normal in a submodule) and stashes are missed | High |
| U-003 | 1 | F3: packing has no tracked-only limit or secret scan, so ignored secret files can enter a committed archive | High |
| U-004 | 1 | F4: `git check-ignore -v` prints a matching `!` rule, so Task 5's first check cannot pass | High |
| U-005 | 1 | F6: Task 9 names no compare commit inside `.dev`; one reading passes every test and still misses a failed package | High |
| U-006 | 1 | F7: `git config --file` does not follow include files, so the sweep's new inspection has a hole | High |
| U-007 | 1 | F8: Task 12 states a false reason for not testing removal, and one pass condition cannot fail | High |
| U-008 | 1 | F9: Task 15 never compares the new repository's content with what it stops tracking | High |
| U-009 | 1 | F10: no `.dev` branch and push model (not blocking) | Medium |
| U-010 | 1 | F11: no search of product code that asks the main repository about `.dev` (not blocking) | Medium |
| U-011 | 1 | F12: the archive folder is never named and the finish date source is unstated (not blocking) | Medium |
| U-012 | 1 | F13: Task 14 changes rule text installed for every project (not blocking) | Medium |
| U-013 | 1 | F14: the new repository's ignore rules content is never checked (not blocking) | Medium |
| U-014 | 1 | F15: no step if git refuses to fetch a submodule into a non-empty folder (not blocking) | Medium |
| U-015 | 2 | The repair of the shared finding, with the consuming acceptance check (plan line 160) and the spec lines (83-84) that require it | Medium |

## Shared Assumptions

| A-NNN | Assumption | Source Agreement | Impact | Status |
|-------|------------|------------------|--------|--------|
| A-001 | A defect in a task that cannot start until the owner answers a stop-and-ask question still counts as blocking for this plan today (every blocking finding of both cards sits behind the first stop-and-ask point, at Task 3; neither card discusses it) | Both cards return FAIL and mark findings blocking | High: it decides whether the plan is repaired now or approved for Phase 1 with the later phases left open | UNSTATED, promoted |

Stated assumption, not promoted: both cards say no command or test was run and that git behaviour is taken from knowledge (Variant 1: "it rests on git's documentation as I know it, and a run should confirm it"; Variant 2: "Actual Git and hook behaviour remains unverified").

## Summary

- Total structural differences: 2
- Total content differences: 5
- Total contradictions: 2
- Total unique contributions: 15
- Total shared assumptions surfaced: 2 (UNSTATED: 1, STATED: 1, CONTRADICTED: 0)
- Highest-severity items: C-001, X-001, X-002, A-001, U-001 to U-008
- Taxonomy tags: S-001 L1 (presentation); S-002 L2; C-001 L2; C-002 L2; C-003 L1 (labelling); C-004 L2; C-005 L2; X-001 L3 (validation of acceptance checks); X-002 L3 (guard condition of a pass rule); A-001 L2
- Similarity check: the cards share one finding of sixteen, so the variants are not substantially identical; the debate runs.
