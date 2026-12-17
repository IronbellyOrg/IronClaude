# Diff Analysis: reviewer-card Comparison (UC-1, tasklist for issue 1003)

## Metadata

- Generated: 2026-12-02
- Variants compared: 3 (variant-1 analyzer/sonnet, variant-2 qa/haiku, variant-3 refactorer/opus)
- Total differences found: 14 diff points (structural 1, content 9, contradictions 2, unique 3 are not counted twice, shared assumptions 2)
- Categories: structural (1), content (9), contradictions (2), unique (3), shared assumptions (2)

## Structural Differences

| # | Area | Variant 1 | Variant 2 | Variant 3 | Severity |
|---|------|-----------|-----------|-----------|----------|
| S-001 | Card form and grading vocabulary | Findings list, grades Medium/Note, verdict PASS | Deviation table with taxonomy class (Drift) plus an adherence summary, grade Blocking (Decision) | Findings list, grades Medium/Note, verdict PASS | Low |

## Content Differences

| # | Topic | Variant 1 approach | Variant 2 approach | Variant 3 approach | Severity |
|---|-------|--------------------|--------------------|--------------------|----------|
| C-001 | Task 4 scripted reports (round 2 finding on A_S3, round 3 on A_S2) | Traced against the real ledger code: exits 10, 10, 11 hold; no defect | Blocking: scripted blockers lie outside the changed-hunk surface the loop contract allows | Traced the script against the real commands: works; no objection to the report realism | High |
| C-002 | Task 1 acceptance names a test expected red until Task 3 | Medium (F2) | not raised | Note (F7), proposes merging the copy into each task | Medium |
| C-003 | Source of the `A_S2` anchor named in Task 4 | Medium (F3): defined in test_review_ledger.py:18, not test_review_cli.py | not raised | Note (F5): same fact | Low |
| C-004 | Task 5 check text (`--remediate`, `--depth quick` clause) | Note (F5): confirm no `--t2-engine` | not raised | Medium (F2): literal "no `--remediate`" and the depth clause break a naive absence check | Medium |
| C-005 | Scope of the "no fourth review" proof | Medium (F1): proves the driver, not a real coordinator | not raised | not raised | Medium |
| C-006 | Declined reason vs `rejected` action in Revise brief | not raised | not raised | Medium (F1): `declined <id>` must ride the `rejected` line or the parser refuses | Medium |
| C-007 | Re-review core step list at prompt line 37 not updated for the new bullet | not raised | not raised | Medium (F3) | Medium |
| C-008 | Two meanings of N in the Re-review brief | not raised | not raised | Medium, [INFERRED] (F4) | Low |
| C-009 | Coverage slice supplied to the reviewer lacks rows for prompt alignment, the test and the acceptance span | not raised | Note (F2) | not raised | Low |

## Contradictions

| # | Point of Conflict | Variant 1 | Variant 2 | Variant 3 | Impact |
|---|-------------------|-----------|-----------|-----------|--------|
| X-001 | Overall verdict | PASS | FAIL (one Blocking finding, C-001) | PASS | High |
| X-002 | Grade of the intentionally red test between Tasks 1 and 3 | Medium | not graded | Note | Low |

## Unique Contributions

| # | Variant | Contribution | Value Assessment |
|---|---------|--------------|------------------|
| U-001 | 3 | C-006, C-007, C-008 and the tier-file isolation point (F9): four prompt-text and test-isolation defects no other reviewer saw | High |
| U-002 | 2 | C-001: the claim that Task 4's scripted reports break the surface rule | Medium |
| U-003 | 1 | C-005: the boundary of what the loop test proves | Medium |

## Shared Assumptions

| # | Assumption | Source Agreement | Impact | Status |
|---|------------|------------------|--------|--------|
| A-001 | The stub reports in Task 4 are fixtures and need not obey the review-surface rule that a real reviewer obeys | All three variants treat the stub reports as test inputs; only variant 2 disputes it | High | UNSTATED (promoted) |
| A-002 | The pins named in the plan (rules_text, prompt_overrides, brief_placement, fold test) are the complete set of tests that read the prompt file | Variants 1 and 3 verify against them; none enumerates readers | Medium | UNSTATED (promoted); a Grep of `document_review_loop_prompts` in tests found five files, the plan names four of them plus `test_cli_install.py` is not named |

## Summary

- Total structural differences: 1
- Total content differences: 9
- Total contradictions: 2
- Total unique contributions: 3
- Total shared assumptions surfaced: 2 (UNSTATED: 2, STATED: 0, CONTRADICTED: 0)
- Highest-severity items: C-001, X-001, A-001
