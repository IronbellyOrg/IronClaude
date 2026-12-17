# Diff Analysis: reflect reviewer-card comparison (UC-1 pre, plan TASK-WF-issueSummary-20261203-221804)

## Metadata
- Generated: 2026-12-03T22:58:00Z
- Variants compared: 2 (Variant 1 = reviewer-1-card.md, analyzer persona, haiku alias, self-report "OpenAI GPT"; Variant 2 = reviewer-2-card.md, qa persona, opus alias, self-report claude-gw-tier1a)
- Total differences found: 19
- Categories: structural (3), content (9), contradictions (3), unique (7), shared assumptions (3)
- Local fact checked while writing this analysis: `.claude/agents/` in this worktree holds no `rf-*` copy (`ls .claude/agents | grep rf-` prints nothing; `.claude/*` is gitignored by `.gitignore:127`).

## Structural Differences

| # | Area | Variant 1 | Variant 2 | Severity |
|---|------|-----------|-----------|----------|
| S-001 | Findings layout | One `###` section per finding with id, category, claim, grade, location, citations, severity, tag | One table row per finding (id, grade, claim, citations, tag) | Low |
| S-002 | Deviation-class label | Labels each finding `Drift` (taxonomy class) | No taxonomy class, grade only | Medium |
| S-003 | Closing sections | `Adherence summary` (per-task counts) and `Notes` | `What I confirmed holds` and `What I could not check` | Low |

## Content Differences

| # | Topic | Variant 1 | Variant 2 | Severity |
|---|-------|-----------|-----------|----------|
| C-001 | Task order vs the plan's own zero-match greps | R1: Tasks 3 and 4 fail their greps because `rf-team-lead.md` (deleted in Task 5) still names both agents | R2-04: same, and adds that Task 3's grep also fails on `rf-task-builder.md` (deleted in Task 4); Task 4's greps fail on `rf-team-lead.md` | Medium |
| C-002 | `review_severity_cap_edits.yaml` rows C-012 to C-017 | R2: rows point at deleted files, `tests/skills` run fails | R2-03: same, plus the 58-row pin, the byte-for-byte copy at `.dev/review-severity-rule/cap-edits.yaml`, and Task 5's "check" being too weak | Medium |
| C-003 | `tests/audit/test_hidden_input_guard.py` | R3: reads and asserts `rf-task-builder.md`, so Task 4's `tests/audit` run fails | R2-02: same, plus five audit fixture files and the lost NFR-CONV.3 rule check | Medium |
| C-004 | `make sync-dev` / `make verify-sync` after deleting an agent | Not raised | R2-01 (Blocking): sync-dev only copies, so a stale `.claude/agents/<name>.md` makes verify-sync fail | High |
| C-005 | When the retire data is written | Notes: a third release tag is not a defect | R2-05 (Blocking): retire data should go into each removal PR, not Task 7 after all three | High |
| C-006 | Own PR and worktree per removal | Not raised | R2-06 (Blocking): no step creates a worktree or PR; Tasks 1, 2, 6, 7 belong to no PR | Medium |
| C-007 | Task 1 acceptance (`none found` from a search that includes `tests`) | Tasks 1, 2, 6, 7 reported as having no blocking divergence | R2-07 (Blocking): the check fails for every remove row | High |
| C-008 | Task 1 dispositions of implement-retry-adviser and pm-agent | Not raised | R2-08 (Blocking): rule says `refactor` for a known defect, expected rows say `keep` | Medium |
| C-009 | Lower-grade items (pin-gate wording, Task 7 hash wording, design-step gap, coverage-matrix IDs, changelog vs release notes, Task 2 dependency) | Not raised | R2-09 to R2-14 (Medium and Note) | Low |

## Contradictions

| # | Point of Conflict | Variant 1 Position | Variant 2 Position | Impact |
|---|-------------------|--------------------|--------------------|--------|
| X-001 | Is Task 1 / Task 7 free of blocking defects? | "No blocking divergence identified: Tasks 1, 2, 6 and 7" (Adherence summary) | R2-07 blocks Task 1; R2-05 puts the retire-data step of Task 7 in the wrong place | High |
| X-002 | Internal to Variant 1: grade vs severity | Each finding says `Blocking (...)` in the grade and `severity: MEDIUM` | n/a | Medium |
| X-003 | Third retire-data tag | Notes: "not independently a defect (generator supports repeated tags)" | R2-10 (Medium): Task 7's check wording is wrong about which hashes an entry holds | Low |

## Unique Contributions

| # | Variant | Contribution | Value Assessment |
|---|---------|--------------|------------------|
| U-001 | 2 | R2-01 stale `.claude/agents` copy breaks `make verify-sync` | Medium (environment-dependent, see A-002) |
| U-002 | 2 | R2-05 retire data must travel with each removal PR | High |
| U-003 | 2 | R2-06 no PR or worktree step; Tasks 1, 2, 6, 7 unassigned | High |
| U-004 | 2 | R2-07 Task 1 acceptance check cannot pass | High |
| U-005 | 2 | R2-08 contradictory disposition rule for implement-retry-adviser and pm-agent | Medium |
| U-006 | 2 | Explicit "confirmed holds" and "not checked" lists | Medium |
| U-007 | 1 | Taxonomy class per finding and per-task adherence counts | Low |

## Shared Assumptions

| A-NNN | Assumption | Source Agreement | Impact | Status |
|-------|------------|------------------|--------|--------|
| A-001 | Every removal PR must pass the repo tests and the plan's own acceptance checks on its own, at the moment it merges (not only after all three removals) | Both treat a failing check inside Task 3 or Task 4 as a plan defect | High | UNSTATED, promoted |
| A-002 | The executor's checkout may already hold an earlier `make sync-dev` copy of the deleted agent under `.claude/agents/` | R2-01 depends on it; V1 never mentions `.claude/`; this worktree has no such copy | Medium | UNSTATED, promoted |
| A-003 | The plan's tests and fixtures (`tests/audit`, `tests/skills`, `tests/unit`) are in scope of "remove an agent" even though the issue text names only `tests/unit/test_cli_install.py` | Both cite test files the issue summary does not name | Medium | UNSTATED, promoted |

## Summary
- Total structural differences: 3
- Total content differences: 9
- Total contradictions: 3
- Total unique contributions: 7
- Total shared assumptions surfaced: 3 (UNSTATED: 3, STATED: 0, CONTRADICTED: 0)
- Highest-severity items: C-004, C-005, C-007, X-001
- Total diff points for convergence: S 3 + C 9 + X 3 + A 3 = 18
