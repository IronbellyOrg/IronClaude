# Diff Analysis: reflect reviewer cards comparison (second review, regenerated plan TASK-WF-designSpecR1-20261222-230129)

## Metadata

- Generated: 2026-12-22T23:30:00Z
- Variants compared: 2 (V1 = reviewer-1 analyzer card with 7 findings, V2 = reviewer-2 qa card with 11 findings; saved as `variant-1-original.md` and `variant-2-original.md`)
- Subject: plan `.dev/tasks/to-do/TASK-WF-designSpecR1-20261222-230129/TASK-WF-designSpecR1-20261222-230129.md` against its source `.dev/tasks/to-do/TASK-WF-designSpecR1-20261222-230129/source.md` (spec plus a closing "Revision 1" section)
- Total differences found: 2 structural, 13 content, 3 contradictions, 11 unique contributions, 3 shared assumptions
- Focus: correctness, coverage, deviation-classification
- Debate denominator (S + C + X + promoted A) = 2 + 13 + 3 + 2 = 20 points (A-003 is STATED and not promoted). Unique contributions (U) are valued here and debated through their C row.

Reading note for advocates: line numbers below are the card authors' own; verify each against the file before relying on it. `PLAN` and `SPEC` are the plan and `source.md` of the package folder above. Code files cited by the cards are under the repository root of this worktree. Context: this plan replaced an earlier plan after a first review (`.dev/reflect/pre-designSpec-20261222215123/REPORT.md`); the first review's debate is in `.dev/reflect/pre-designSpec-20261222215123/adversarial/adversarial/`. The plan gate (`~/.claude/skills/sc-workflow-protocol/refs/quality-gates.md` lines 22 and 30) bars a verification-only task and bars the issue's REQ ids anywhere in the plan except on `Covers:` lines.

## Structural Differences

| # | Area | V1 (analyzer) | V2 (qa) | Severity |
|---|------|---------------|---------|----------|
| S-001 | Card framing | Summary confirms, refines or does not confirm Tier 1 findings by id; 7 findings F1 to F7 | Summary does the same and adds a list of further findings; each claim opens with a grade word (`Blocking (Decision):`, `Medium:`, `Note:`); 11 findings F1 to F11 | Low |
| S-002 | Blocking designation | 2 blocking (F1, F2), 3 non-blocking MAJOR (F3, F4, F5), 2 MINOR (F6, F7) | 9 blocking (F1 to F9), 1 non-blocking MAJOR (F10), 1 MINOR (F11) | Medium |

## Content Differences

| # | Topic | V1 approach | V2 approach | Severity |
|---|-------|-------------|-------------|----------|
| C-001 | Size fit order: Task 9's fixture (100 x 235 x about 86 bytes, about 2,021,000 bytes) alone exceeds the 1.75 MiB budget, so Task 5's step 1 drops every progress row and Task 9's "keeps progress rows for the first worktrees" cannot pass | F1 blocking (the spec's own order causes it; the fix is to reorder or reword) | F1 blocking (the fix must respect the drop-progress-first order) | Low (same conclusion; the fix direction differs) |
| C-002 | Task 3's check expects phase `running` for two complete, one blocked, one untouched task; the spec defines `blocked` as any blocked task and none running | F2 blocking | F3 blocking | Low (same conclusion) |
| C-003 | `unknown_worktree(reason)` and a None progress row carry no `worktreeKey` or `label`, so unread worktrees have no identity or sort key | F4 non-blocking | F5 blocking (Missing) | Medium (grade differs) |
| C-004 | Task 13 exports "the consumed progress object (the fields `parse_consumer` keeps)" while the spec says the snapshot holds the document unchanged | F5 non-blocking | F6 blocking (Decision) | Medium (grade differs) |
| C-005 | Task 11 puts the 30 s future-clock rule in `parse_sweep`, which has no clock; the clock lives in `build_view` next to the 1 s skew rule; which rule wins is unstated | F3 non-blocking | not raised as such | Medium |
| C-006 | Task 11's tests cover a future `observedAt` and keeping the previous object, but not a future `generatedAt` or keeping the retained object's age | not raised | F7 blocking (Missing) | Medium |
| C-007 | Task 12 corrects comments about the ten-minute sweep but not the `--sweep-max-age` help string that repeats it (`commands.py:530`) | F7 MINOR | F11 MINOR | Low (same conclusion) |
| C-008 | Task 9 requires emptying `packages` lists but its check lets only `progress` and `packages_omitted` differ | not raised | F2 blocking (Decision) | Medium |
| C-009 | Task 3 must return `PackageFacts`, which is introduced only in Task 4 | not raised | F4 blocking (Decision) | Medium |
| C-010 | No task carries the spec's live screen check against known fixture counts (WP8) | not raised | F8 blocking (Missing), to be attached to the rendering task | Medium |
| C-011 | Task 13's Known measure is known worktrees over discovered worktrees; the requirements define active over active plus unknown | not raised | F9 blocking (Decision) | Medium |
| C-012 | Task 8's allow-list names brainstorm reads that Task 10 adds; Task 10's check uses Task 8's test while depending only on Task 7 | F6 MINOR | not raised | Low |
| C-013 | The coverage matrix of the review omits the requirement that project stage counts use words not indexes | not raised | F10 non-blocking | Low (about the review's own matrix, not the plan) |

## Contradictions

| # | Point of Conflict | V1 Position | V2 Position | Impact |
|---|-------------------|-------------|-------------|--------|
| X-001 | Is the missing identity of an unknown worktree row (C-003) a blocking defect? | No: the implementer can derive key and label; no named check changes | Yes: unknown-row creation takes only a reason and the spec requires key and label | Medium |
| X-002 | Is the Task 13 export wording (C-004) a blocking defect? | No: non-blocking | Yes: a tolerated optional field would vanish from the snapshot while the listed checks pass | Medium |
| X-003 | Does the plan need a live screen check (C-010)? | Not raised | Yes, attached to the rendering task | High: `quality-gates.md:22` bars a verification-only task and allows only a final task that runs the shipped command unchanged in a named start state from a Launch contexts block that `source.md` lacks, so a live check can only be an acceptance bullet of an existing task, and only if it can pass there |

## Unique Contributions

| # | Variant | Contribution | Value Assessment |
|---|---------|--------------|------------------|
| U-001 | V1 | C-005 clock location and precedence (`parse_sweep` has no clock) | Medium |
| U-002 | V1 | C-012 Task 8 / Task 10 ordering | Low |
| U-003 | V2 | C-006 future `generatedAt` and retained-age tests | Medium |
| U-004 | V2 | C-008 Task 9 wording contradiction | Medium |
| U-005 | V2 | C-009 `PackageFacts` introduced after its first use | Medium |
| U-006 | V2 | C-010 live screen check | Medium |
| U-007 | V2 | C-011 Known denominator | Medium |
| U-008 | V2 | C-013 matrix omission | Low |
| U-009 | V2 | F8 / C-010 attached to the rendering task | Medium |
| U-010 | V1 | C-001 and C-002 are found by both; V1 adds that the fix of C-001 is an owner-level choice because the spec fixes the order | Medium |
| U-011 | V2 | C-003 identity inputs for unknown rows | Medium |

## Shared Assumptions

| A-NNN | Assumption | Source Agreement | Impact | Status |
|-------|------------|------------------|--------|--------|
| A-001 | The plan, spec and code lines the cards cite are as on disk now | Every citation | Wrong lines would drop findings at the evidence gate | UNSTATED, promoted |
| A-002 | The size arithmetic holds: about 86 bytes per package entry, 235 entries per worktree, 100 worktrees, a 1.75 MiB budget (1,835,008 bytes), and the budget is applied to the whole sweep file | C-001 (both cards) | If the entry size is smaller the check could pass; the missing order rule stands either way | UNSTATED, promoted |
| A-003 | `source.md` including its closing Revision 1 section is the contract; where the two differ the Revision wins | C-001, C-002, C-008 | A plan sentence that follows the Revision is not a deviation from the spec | STATED (Revision 1 text), not promoted |

## Summary

- Total structural differences: 2
- Total content differences: 13
- Total contradictions: 3
- Total unique contributions: 11
- Total shared assumptions surfaced: 3 (UNSTATED: 2, STATED: 1, CONTRADICTED: 0)
- Highest-severity items: C-001, C-002, C-008, C-010, X-003
