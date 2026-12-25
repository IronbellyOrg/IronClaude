# Diff Analysis: reviewer card comparison

## Metadata

- Generated: 2026-12-25T03:58:00Z
- Variants compared: 2 (Variant 1 = reviewer 1, persona analyzer; Variant 2 = reviewer 2, persona qa)
- Subject of both cards: the plan `.dev/tasks/to-do/TASK-WF-issueSummary-20261225-033515/TASK-WF-issueSummary-20261225-033515.md` reviewed against `source.md` in the same folder
- Total differences found: 21
- Categories: structural (2), content (4), contradictions (1), unique (13), shared assumptions (1)
- Focus: correctness, coverage, deviation-classification

## Structural Differences

| # | Area | Variant 1 | Variant 2 | Severity |
|---|------|-----------|-----------|----------|
| S-001 | Presentation of findings | Prose findings F1 to F12 grouped as blocking, non-blocking, minor; no deviations table | One deviations table with one row, then an adherence summary | Low |
| S-002 | Account of what was checked | A "checked / not checked" list naming code files and stating which claims rest on tool knowledge | A count ("23 units audited, 22 adherent") with no list of the units | Medium |

## Content Differences

| # | Topic | Variant 1 Approach | Variant 2 Approach | Severity |
|---|-------|--------------------|--------------------|----------|
| C-001 | Review surface | Checks the plan's statements against the code (cleanup script, plan gate, sweep, evidence check, hooks, pinning tests) for Tasks 5 to 14 | Checks spec criteria against the acceptance bullets of the covering task; no code read is reported | High |
| C-002 | Basis of the FAIL verdict | 9 blocking findings, all in Phases 2 to 4 | 1 blocking finding, in Task 4 (restore writes without a flag) | Medium |
| C-003 | Severity labelling | Severity, blocking flag and category agree between prose and findings block | The table labels the finding Drift and MEDIUM; the findings block labels it contradiction, MAJOR and blocking | Medium |
| C-004 | Write-guard conditions | Does not examine whether every writing subcommand is behind a write flag (guard condition) | Flags that `restore` writes files with no write flag although the spec requires a flag "to write or remove anything" (guard condition gap) | High |

## Contradictions

| # | Point of Conflict | Variant 1 Position | Variant 2 Position | Impact |
|---|-------------------|--------------------|--------------------|--------|
| X-001 | Whether the plan's coverage of the later criteria holds (validation of acceptance checks) | "There are 9 blocking findings" touching REQ-1442009, 012, 013, 014, 015, 016, 017, 018 (missing steps, checks that cannot fail) | "Fully adherent in the written plan: 22" of 23 and "No additional substantive coverage gap was established" | High |

## Unique Contributions

| # | Variant | Contribution | Value Assessment |
|---|---------|--------------|------------------|
| U-001 | 1 | F1: unpushed commits and ignored files inside a `.dev` submodule are not checked or saved before worktree removal; Task 13's claim about Task 7 is false | High |
| U-002 | 1 | F2: a checked-out submodule's `.git` file makes the cleanup script keep the worktree ("holds another checkout"); no task changes it | High |
| U-003 | 1 | F3: Task 11's removal check cannot fail on a local scratch clone | High |
| U-004 | 1 | F4: the plan gate's committed-copy read sees nothing inside a submodule; Task 8 changes only the touched-package list | High |
| U-005 | 1 | F5: Task 5's hook test uses `--files` on an unstaged archive, which the hook never refuses | High |
| U-006 | 1 | F6: three more test files pin the "always staged" wording Task 13 rewords | High |
| U-007 | 1 | F7: a test that runs `git check-ignore` under `.dev/` fails once `.dev` is a submodule; Task 12's search misses it | Medium |
| U-008 | 1 | F8: Task 14 has no step for untracked and ignored files left in `.dev` in existing checkouts | High |
| U-009 | 1 | F9: converting the seven `.tgz` archives leaves `INDEX.tsv` and the README pointing at removed files | High |
| U-010 | 1 | F10: Task 10's acceptance asks for detection its design does not provide (non-blocking) | Medium |
| U-011 | 1 | F11: Task 9's workflow template would stop with "policy missing" in the new repository (non-blocking) | Medium |
| U-012 | 1 | F12: Task 6's tracked-file count does not move without a staging step (minor) | Low |
| U-013 | 2 | F1: `restore` writes files without the write flag the spec requires; the acceptance checks allow it | High |

## Shared Assumptions

| A-NNN | Assumption | Source Agreement | Impact | Status |
|-------|------------|------------------|--------|--------|
| A-001 | A defect in a task that cannot start until the owner answers a stop-and-ask question still counts as blocking for this plan today (both cards grade later-phase defects as blocking without discussing that those phases are gated) | Both cards return FAIL and mark findings blocking | High: it decides whether the plan is repaired now or the later phases are left for a later plan | UNSTATED, promoted |

Stated assumption, not promoted: both cards say no command or test was run and that tool behaviour is taken from knowledge (Variant 1 names F2, F5, F7, F8; Variant 2 says "runtime behavior remains unverified").

## Summary

- Total structural differences: 2
- Total content differences: 4
- Total contradictions: 1
- Total unique contributions: 13
- Total shared assumptions surfaced: 2 (UNSTATED: 1, STATED: 1, CONTRADICTED: 0)
- Highest-severity items: C-001, C-004, X-001, A-001, U-001 to U-006, U-008, U-009, U-013
- Taxonomy tags: S-001 L1 (presentation); S-002 L2; C-001 L2; C-002 L2; C-003 L1 (labelling); C-004 L3 (guard condition); X-001 L3 (validation of checks); A-001 L2
- Similarity check: the cards share no finding, so the variants are not substantially identical; the debate runs.
