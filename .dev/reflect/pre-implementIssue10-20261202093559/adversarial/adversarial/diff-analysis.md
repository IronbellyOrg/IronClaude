# Diff Analysis: reviewer-card comparison (reflect Wave 4, UC-1 plan review for issue 1009)

## Metadata

- Generated: 2026-12-02T09:50:00Z
- Variants compared: 3 (variant-1 = reviewer 1 analyzer/sonnet, variant-2 = reviewer 2 qa/haiku, variant-3 = reviewer 3 refactorer/opus)
- Calibrated confidence per card (Wave 3C): V1 0.69, V2 0.64, V3 0.75
- Focus: correctness, coverage, deviation-classification
- Total differences found: 17
- Categories: structural (1), content (6), contradictions (2), unique (8), shared assumptions (3)

## Structural Differences

| # | Area | V1 | V2 | V3 | Severity |
|---|------|----|----|----|----------|
| S-001 | Card form | Findings F1-F7 with grade, action, claim, fix | Findings F1-F3 in a deviation-table style, with checked and unverified lists | Findings F1-F10 with grade, action, claim, fix | Low |

## Content Differences

| # | Topic | V1 approach | V2 approach | V3 approach | Severity |
|---|-------|-------------|-------------|-------------|----------|
| C-001 | Legs A/B assert "whatever relation Task 1 recorded" (plan line 43), so the test cannot fail on "same template" | F2 Blocking (Decision); assert template_sha256 equality, wait when different | F1 Blocking (Decision); recorded mismatch must not be a passing result | F2 Blocking (Decision); leg waits, never passes on the difference | Low (all agree) |
| C-002 | Leg C sends a findings-v2 report through `review merge`, which parses findings-v1 only (ledger.py:128, findings.py:126) | F1 Blocking (Decision); Task 1 records whether merge accepts v2, reflect half waits for 1002 | F2 Blocking (Decision); no fix given | F1 Blocking (Decision); merge only the spec-panel report now, run reflect's report through findings_v2.parse_block and cluster route, joint merge waits for 1002 | Medium (fix differs) |
| C-003 | Leg D "same input to both callers' parse path" | F3 Blocking (Decision): false symmetry for v2-only rules | not raised | F7 Medium: may be impossible; GRADING_STATEMENT may be prose | Medium (grade differs) |
| C-004 | Task 4 dependency (it lists which legs run or wait) | F5 Medium: add Depends on Task 3 | not raised | judged acceptable ("goes stale only if F1 changes leg C") | Medium |
| C-005 | Legs A/B command placeholders and environment | F4 Medium: placeholders unvalued, reviewer list may differ for flag reasons | not raised | F5 Medium: `--kind` placeholder not valid (first or re-review), env and config overrides change the result; F6 Medium: `--hard-exclude-class` value decides pass or fail | Low |
| C-006 | Coverage matrix completeness | not raised | F3 Medium: matrix omits requirement-bearing spans (G-A sequence, PR destination, coordinator-only link-back, two-file allowlist, mock restriction, contract and Wave 4R preservation, baseline-not-fresh, deletion prohibitions); several are in the plan | not raised | Low |

## Contradictions

| # | Point of Conflict | V1 position | V2 position | V3 position | Impact |
|---|-------------------|-------------|-------------|-------------|--------|
| X-001 | Grade of the leg D defect | Blocking (Decision) (F3) | silent | Medium (F7) | Medium |
| X-002 | Whether Task 4 needs `Depends on: Task 3` | Yes (F5, Medium) | silent | No: Task 1 records the leg decisions, acceptable | Low |

## Unique Contributions

| # | Variant | Contribution | Value Assessment |
|---|---------|--------------|------------------|
| U-001 | V3 | F3 Blocking (Decision): Task 4's check "git diff origin/integration --stat lists only docs/reference/review-panel-callers.md" lists more than one file once the test file or the always-staged `.dev/tasks` package exists (plan:73, plan:85) | High |
| U-002 | V3 | F4 Blocking (Safety), unverified: Task 1 reads PR state "from gh pr view output" with no `--repo IronbellyOrg/IronClaude`; project rule forbids a gh call that resolves to the upstream parent | High |
| U-003 | V3 | F8 Medium: Task 5 writes `./artifacts/...` "from the repo root", which can mean the never-staged project-root `artifacts/` | Medium |
| U-004 | V3 | F9 Note: scope rule "only two repo paths may change" contradicts package files written by Tasks 1 and 5 | Low |
| U-005 | V3 | F10 Note: spec-panel's one-reviewer fallback is not an "off-switch" | Low |
| U-006 | V2 | F3 coverage-matrix omissions (see C-006) and one unverified unit: PR destination is stated in the source, Task 5 prepares notes only | Medium |
| U-007 | V1 | F6 Note: document's "Checked against" commit differs from the plan's; F7 Note: no test or src file pins review-panel-callers | Low |
| U-008 | V3 | Checked: leg E can run today; tests/cli/reflect/test_verdict_mapping.py has exactly 38 `def test_` lines; every pytest path in Task 5 exists | Medium |

## Shared Assumptions

| A-NNN | Assumption | Source Agreement | Impact | Status |
|-------|------------|------------------|--------|--------|
| A-001 | The plan's decomposition into legs A to E in one test file is the right shape for the spec's "one cross-caller test" | All three audit legs A to D and none challenges the number of legs or the 350-line estimate | Medium | UNSTATED (promoted) |
| A-002 | Findings read from the checked-out tree at `ef96fe409` stay valid when RP-5 and RP-10 merge | V1, V3 cite current-code lines; leg waits are keyed to issue numbers | Medium | STATED (plan Task 1) |
| A-003 | Line-level claims are true as read; no reviewer ran code or tests | All three cards cite lines only; V2 says so explicitly | Low | UNSTATED (promoted) |

## Summary

- Total structural differences: 1
- Total content differences: 6
- Total contradictions: 2
- Total unique contributions: 8
- Total shared assumptions surfaced: 3 (UNSTATED: 2, STATED: 1, CONTRADICTED: 0)
- Highest-severity items: C-002, X-001, U-001, U-002
