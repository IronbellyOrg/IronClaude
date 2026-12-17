# Diff Analysis: reviewer-card comparison (sc:reflect Tier 2, UC-1)

Variants (Mode A copies in this folder): V1 = variant-1-original.md (analyzer, sonnet), V2 = variant-2-original.md (qa, haiku), V3 = variant-3-original.md (refactorer, opus). Shared subject: the plan `.dev/tasks/to-do/TASK-WF-issueSummary-20261203-221811/TASK-WF-issueSummary-20261203-221811.md` against its source `.dev/tasks/to-do/TASK-WF-issueSummary-20261203-221811/source.md`. Focus areas: correctness, coverage, deviation-classification.

## Metadata

- Generated: 2026-12-03T22:50:00Z
- Variants compared: 3
- Total differences found: 12 diff points (S 2, C 7, X 1, A promoted 2)
- Categories: structural (2), content (7), contradictions (1), unique (5), shared assumptions (4 listed, 2 promoted)
- Similarity check: 12 diff points against about 30 comparable items (verdict, finding count, grade vocabulary, per-task checks, citations) is about 40 percent, above the 10 percent skip threshold, so the debate runs.

## Structural Differences

| # | Area | V1 | V2 | V3 | Severity | Level |
|---|------|----|----|----|----------|-------|
| S-001 | Card layout | findings, then a `held` list, then a trailing `note` | `findings: []`, a `checked` list, then counts | findings, then a `sound` list, then a trailing `note` | Low | L1 |
| S-002 | Verdict block fields | verdict, confidence, self-report, summary | adds `spec_units_audited`, `fully_covered`, `deviations` counts | verdict, confidence, self-report, summary | Low | L1 |

## Content Differences

| # | Topic | V1 | V2 | V3 | Severity | Level |
|---|-------|----|----|----|----------|-------|
| C-001 | Second-wake `ho.mark` refusal in Task 1 (plan line 35): is the refusal reason pinned, and what does it prove about the start-intent guard? | F1 Note: only "a HandoffError" is asserted; real reason is `execution-key-misplaced`; a bare assert could pass on an unrelated refusal | no finding; says the refusal checks "would fail if the helper guards allowed another reservation" | F1 Note: same reason, and adds that it is not the `intent-exists` path (that returns `blocked`, does not raise); the `create_start_intent` False check covers the intent | Medium | L3 |
| C-002 | Source cheatsheet cite "around lines 523-549" (source.md:18) | F2 Note: section really spans 523-578 | not raised | not raised | Low | L1 |
| C-003 | "one fault test" (source.md:11) versus two test functions (plan lines 30 and 49) | F3 Note: authorized expansion, same scenario | not raised | scope "stays within the spec" (no finding) | Low | L2 |
| C-004 | Where the shared helper is requested (plan lines 28-35 versus 47-49) | not raised | not raised | F2 Note: ask for the helper in Task 1 to avoid rework in Task 2 | Low | L2 |
| C-005 | Coverage matrix row INF-003 (unmapped by the 0.6 rule) | not addressed | says it is not a substantive omission (Constraints plan lines 19-22 carry it) | not addressed | Low | L2 |
| C-006 | Risk that `ar.init_dir` and `ho.create` point at one directory, weakening the no-second-store check | not raised | not raised | closing note | Low | L3 |
| C-007 | Plan's second wake is stricter than the coordinator's real recovery path (WORKER-CONTRACT.md:429) | closing note: stricter, every refusal still real | not raised | "plan order matches H6, H8, H9" (sound list) | Low | L2 |

## Contradictions

| # | Point of Conflict | V1 Position | V2 Position | V3 Position | Impact | Level |
|---|-------------------|-------------|-------------|-------------|--------|-------|
| X-001 | Is the plan's second-mark refusal assertion discriminating? | a bare `HandoffError` assert could pass vacuously on an unrelated refusal (F1) | the refusal checks "would fail if the helper guards allowed another reservation" | the refusal is not produced by the start-intent guard (F1); the separate `create_start_intent` False check is what covers the intent | Medium | L3 |

## Unique Contributions

| # | Variant | Contribution | Value |
|---|---------|--------------|-------|
| U-001 | V1 | Stale cheatsheet line cite (C-002) | Low |
| U-002 | V3 | Helper placement across tasks (C-004) | Medium |
| U-003 | V3 | Same-directory weakness of the no-second-store check (C-006) | Medium |
| U-004 | V1 | Recovery-path asymmetry versus H4 (C-007) | Low |
| U-005 | V2 | Explicit spec-unit audit counts (4 of 4 covered, 0 deviations) | Low |

## Shared Assumptions

All three cards end PASS with no Blocking finding. The preconditions that agreement rests on:

| A-NNN | Assumption | Source agreement | Classification | Promoted |
|-------|-----------|------------------|----------------|----------|
| A-001 | The plan's `_fields()` for issue 788 (stage `implement`, level `full`, input paths copied from the crash test's issue 9 shape) passes `validate_record` unchanged; nobody read `validate_record` | all three: "the planned test can pass" | UNSTATED | yes |
| A-002 | `uv run pytest tests/issue_pipeline/ -v` already passes before the change, so the acceptance command (plan line 60) is passable | all three | UNSTATED | yes |
| A-003 | `validate_record` accepts the Task 2 recovery mark with `ctx_788` and `run_788` | V1 states it; V3 states the forward move is allowed; existing `tests/issue_pipeline/test_handoff.py:603-614` does the same mark with other ids | STATED | no |
| A-004 | No command or test was run; the verdict is a read-only judgement | V2 and V3 say so | STATED | no |

### Promoted [SHARED-ASSUMPTION] diff points

| # | Assumption | Impact | Status | Level |
|---|-----------|--------|--------|-------|
| A-001 | `_fields()` shape for issue 788 validates | A wrong shape fails Task 1 at its first call | open | L3 (validation rule) |
| A-002 | The acceptance command passes today | An unrelated red test makes the acceptance criterion unpassable | open | L2 |

## Summary

- Total structural differences: 2
- Total content differences: 7
- Total contradictions: 1
- Total unique contributions: 5
- Total shared assumptions surfaced: 4 (UNSTATED 2, STATED 2, CONTRADICTED 0)
- Highest-severity items: C-001, X-001 (Medium)
- total_diff_points for convergence: 12
- Taxonomy coverage: L1 3 (S-001, S-002, C-002), L2 5 (C-003, C-004, C-005, C-007, A-002), L3 4 (C-001, C-006, X-001, A-001)
