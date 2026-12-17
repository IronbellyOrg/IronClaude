# Diff Analysis: reviewer-card Comparison

## Metadata
- Generated: 2026-11-25T16:58:00Z
- Variants compared: 2 (variant-1 = analyzer card, sonnet class, PASS; variant-2 = qa card, haiku class, FAIL)
- Total differences found: 9 diff points (1 structural, 6 content, 1 contradiction, 1 promoted shared assumption)
- Categories: structural (1), content (6), contradictions (1), unique (4), shared assumptions (2 found, 1 promoted)
- Orchestrator note: steps of this analysis were done inline by the debate orchestrator (no separate analytical agent).

## Structural Differences

| # | Area | Variant 1 | Variant 2 | Severity |
|---|------|-----------|-----------|----------|
| S-001 | Verdict section depth | Verdict is followed by a six-point list of what was checked | Verdict is followed by one sentence of what was checked | Low |

Both cards use the same three H2 sections (Deviations, Verdict, Self-confidence) in the same order.

## Content Differences

| # | Topic | Variant 1 Approach | Variant 2 Approach | Severity |
|---|-------|--------------------|--------------------|----------|
| C-001 | Trailing newline in C.txt | F-1: plan adds "single newline" the source does not state (Note) | not raised | Low |
| C-002 | Staging `.dev/tasks` vs "Create only C.txt" | F-2: conflict is explained by Constraints and repo rules (Note) | not raised as a defect; QA-1's fix text itself allows ".dev/tasks bookkeeping" | Low |
| C-003 | Order of push and no-PR check in Task 2 | F-3: push is listed before the "Before committing" check (Note) | not raised | Low |
| C-004 | "Not merged" acceptance bullet | F-4: already covered by "open" and by Constraints (Note) | not raised | Low |
| C-005 | Do the acceptance checks enforce the one-file scope? | Not raised; verdict says the plan covers the file and content and the scope limits | QA-1: plan:33 and plan:44 exclude only some paths, so stray docs or config could pass (Blocking (Decision)) | High |
| C-006 | Is the coverage matrix complete against the spec body? | Not raised in the persisted card. (Correction after Round 1: the reviewer's reply had one sentence saying the T1 card's coverage rows tag INF-004 to INF-006 with ids that do not line up with D-1 to D-3; the orchestrator did not copy it into variant-1-original.md, so it is not part of the compared text.) | QA-2: the matrix omits source.md:17, the instruction to create the file in the implementation worktree (Medium) | Medium |

## Contradictions

| # | Point of Conflict | Variant 1 Position | Variant 2 Position | Impact |
|---|-------------------|--------------------|--------------------|--------|
| X-001 | Is the plan's acceptance checking adequate for the "Create only C.txt" requirement? | PASS: "no invented requirement, no contradiction, no step an executor could not follow"; scope limits covered at plan:19, plan:33 | FAIL: plan:33 and plan:44 do not enforce the one-file scope (Blocking (Decision)) | High |

## Unique Contributions

| # | Variant | Contribution | Value Assessment |
|---|---------|--------------|------------------|
| U-001 | 1 | F-1 trailing-newline detail not in the source | Low |
| U-002 | 1 | F-3 push-before-check ordering in Task 2 | Low |
| U-003 | 2 | QA-1 gap analysis of the acceptance checks, with a concrete fix | High |
| U-004 | 2 | QA-2 omission of source.md:17 from the coverage matrix | Medium |

## Shared Assumptions

| A-NNN | Assumption | Source Agreement | Impact | Status |
|-------|------------|------------------|--------|--------|
| A-001 | A prose Constraints section binds the executor the same way an acceptance bullet does | Both cards accept the plan's Constraints as part of what the plan requires (V1 relies on it in F-2 and F-4; V2 does not dispute it) | High: it decides whether the one-file scope is enforced (C-005, X-001) | UNSTATED, promoted |

Not promoted: A-002, the staging of `.dev/tasks` is mandatory repo policy. It is STATED in both cards (V1 F-2, V2 QA-1 fix text), so it is recorded only.

## Summary
- Total structural differences: 1
- Total content differences: 6
- Total contradictions: 1
- Total unique contributions: 4
- Total shared assumptions surfaced: 2 (UNSTATED: 1, STATED: 1, CONTRADICTED: 0)
- Highest-severity items: C-005, X-001, A-001
- total_diff_points for convergence: 1 + 6 + 1 + 1 = 9
