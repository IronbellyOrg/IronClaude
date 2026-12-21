# Diff Analysis: UC-1 pre-execution reviewer cards Comparison

Variants (input order): V1 = reviewer-1-card.yaml (analyzer, sonnet class, calibrated 0.81), V2 = reviewer-2-card.yaml (qa, haiku class, calibrated 0.76), V3 = reviewer-3-card.yaml (refactorer, opus class, calibrated 0.89).
Plan under review: TASK-WF-remediationSourc-20261220-224049.md ("plan"); spec: source.md ("spec"). Plan lines cited below were re-read in this run.

## Metadata
- Generated: 2026-12-20
- Variants compared: 3
- Total differences found: 20 (diff points that enter the convergence denominator)
- Categories: structural (3), content (8), contradictions (4), unique (8 rows, tracked in the Unique Contributions table, not in the denominator), shared assumptions (5, all promoted)

## Structural Differences

| # | Area | V1 | V2 | V3 | Severity | Level |
|---|------|----|----|----|----------|-------|
| S-001 | Card schema (top-level keys: reviewer, persona, model_class, verdict, calibration_hint, findings, checked, self-report) | identical | identical | identical | Low | L1 (formatting) |
| S-002 | Number and grade mix of findings | 3 findings: 1 Blocking(Decision), 1 Medium, 1 Note | 3 findings: 2 Blocking(Missing), 1 Medium | 3 findings: 1 Blocking(Decision), 2 Medium | Medium | L2 (organization) |
| S-003 | Depth of the `checked` section | 8 entries (traces of rule 4, policy_of, case counts, Task 5 join, consumers, probe, spec coverage) | 6 entries (shorter, no code traces) | 10 entries (adds design-minimality and dependency-order review) | Low | L2 (organization) |

## Content Differences

| # | Topic | V1 approach | V2 approach | V3 approach | Severity | Level |
|---|-------|-------------|-------------|-------------|----------|-------|
| C-001 | Task 3 bullet "Run against the code before Tasks 1 and 2, the None cases fail" (plan:62, plan:68): unobservable in task order | R1-F1 Blocking(Decision); fix: reword to rely on probe_before.txt, or temp copy | qa-1 Blocking(Missing); fix: add non-destructive procedure, or write tests before the edits | R3-1 Blocking(Decision); fix: reword to probe_before.txt, or move Tasks 3 and 4 ahead of 1 and 2 | High | L3 (state of code at the time Task 3 runs; transition order) |
| C-002 | spec "No new lint or type errors introduced" (source.md:32): no plan task gates types | not raised; says spec coverage maps to Tasks 3 to 5 | qa-2 Blocking(Missing); Makefile:47-50 runs lint-architecture and ruff only | not raised; notes `make lint` baseline unknown | High | L2 (gate / interface) |
| C-003 | WORKER-CONTRACT.md line 362 becomes stale after the fix | R1-F2 Medium: stale sentence, no follow-up recorded | not raised | not raised | Medium | L2 (documentation dependency) |
| C-004 | Task 5 second test: D2 contract path not stated (plan:92) | `checked`: distinct report folders run and run2 are "required and present" | not raised | R3-2 Medium: D2 contract must sit at /w1/.dev/reports/run2/return-contract.yaml or `_contract_for` attaches none (classify.py:723-742) | Medium | L3 (guard: join key with two rows in one worktree) |
| C-005 | No test pins "whole token, never substring" (plan:20, plan:64) | not raised | not raised | R3-3 Medium: add a near-miss such as E-NO-SOURCES or E-LEGACY-X | Medium | L3 (boundary: token boundary) |
| C-006 | Coverage matrix omits two requirement-bearing spans (source.md:9, source.md:17 wording) | not raised | qa-3 Medium | not raised | Low | L2 (traceability artifact) |
| C-007 | Blocked record that names only an exempt code and no `/sc:implement` command | R1-F3 Note: extra case, no spec need | not raised | not raised | Low | L3 (guard condition, `other_codes` path) |
| C-008 | Design minimality and consumer blast radius | `checked`: consumers report.py, observation.py, observe/view.py, contract.py read only the policy value | not covered | `checked`: one constant read by both sites; a helper would have one caller; blocked branch cannot derive from `_freeze_codes` alone | Low | L2 (component) |

## Contradictions

| # | Point of Conflict | V1 position | V2 position | V3 position | Impact |
|---|-------------------|-------------|-------------|-------------|--------|
| X-001 | Is every spec acceptance item delivered by a task? | `checked` bullet 7: the spec's four required test groups map to Tasks 3, 4, 5; "No Drift or Regression" | qa-2: source.md:32 has no task | silent | Medium |
| X-002 | Does Task 5 text fix the D2 contract join? | `checked` bullet 5: the plan's distinct folders are "required and present" | silent | R3-2: the plan gives no D2 contract path, so D2 may get no contract | Medium |
| X-003 | blocking_reason label for the same finding (C-001) | Decision | Missing | Decision (calibrator: Missing fits better) | Low |
| X-004 | How much of the nine None cases does probe_before.txt evidence? | R1-F1: "lines 1-6 and 12 show policy=frozen for these cases" (line 12 is the blocked no-code control row) | silent | R3-1: "probe_before.txt shows all nine of those rows as frozen" | Medium |

## Unique Contributions

| # | Variant | Contribution | Value Assessment |
|---|---------|-------------|-----------------|
| U-001 | V2 | qa-2: the only card that finds the type-error half of source.md:32 has no gate (Makefile:47-50) | High |
| U-002 | V3 | R3-2: D2 contract path needed for Task 5 test 2 (classify.py:723-742) | Medium |
| U-003 | V3 | R3-3: near-miss case to pin the whole-token rule | Medium |
| U-004 | V1 | R1-F2: stale WORKER-CONTRACT.md:362 sentence | Medium |
| U-005 | V1 | R1-F3: blocked, exempt code only, no command case | Low |
| U-006 | V2 | qa-3: coverage-matrix traceability omissions | Low |
| U-007 | V3 | `checked` design-minimality argument (blocked branch cannot derive from `_freeze_codes`; resume pin) | Medium |
| U-008 | V1 | `checked` consumer scan across report.py, observation.py, observe/view.py, contract.py | Medium |

## Shared Assumptions

| A-NNN | Assumption | Source Agreement | Impact | Classification | Status | Level |
|-------|------------|------------------|--------|----------------|--------|-------|
| A-001 | Tasks run in written order, so classify.py is already fixed when Task 3 runs (state of the code at Task 3) | all three raise C-001 on this basis | High | UNSTATED | Promoted | L3 (state) |
| A-002 | probe_before.txt is representative pre-fix evidence for every None case of Task 3 (it covers 6 of the 9) | V1 and V3 lean on it for their fixes; V2 does not contest | Medium | UNSTATED | Promoted | L3 (invariant on counts) |
| A-003 | `_stop_codes` returns whole tokens (regex `\bE-[A-Z0-9]+(?:-[A-Z0-9]+)*\b`, classify.py:109 and :184-186), so an equality test on tokens is a whole-token test | V1 and V3 trace `_stop_codes` for blocked_question and for the near-miss | Medium | UNSTATED | Promoted | L3 (boundary) |
| A-004 | One Blocking finding makes the card verdict FAIL | all three give FAIL | Low | STATED | Not promoted (documented only) | L1 |
| A-005 | The baseline lint and type state of the two files is clean, so "no new errors" is checkable | V2 and V3 mention baseline unknown; V1 silent | Medium | UNSTATED | Promoted | L3 (guard) |

Promoted A-NNN: A-001, A-002, A-003, A-005 (4); A-004 is STATED and not promoted. Denominator note: the convergence denominator is S (3) + C (8) + X (4) + A promoted (4) = 19 points. (Metadata above counted A-004 in "shared assumptions (5)"; the denominator uses the 4 promoted.)

## Summary
- Total structural differences: 3
- Total content differences: 8
- Total contradictions: 4
- Total unique contributions: 8
- Total shared assumptions surfaced: 5 (UNSTATED: 4, STATED: 1, CONTRADICTED: 0)
- Highest-severity items: C-001, C-002
- Taxonomy coverage in the diff set: L1: S-001, X-003, A-004; L2: S-002, S-003, C-002, C-003, C-006, C-008, X-001; L3: C-001, C-004, C-005, C-007, X-002, X-004, A-001, A-002, A-003, A-005
- Similarity check: differences far exceed 10% of comparable items (each card raises findings the others do not), so the "variants substantially identical" skip does not apply.
