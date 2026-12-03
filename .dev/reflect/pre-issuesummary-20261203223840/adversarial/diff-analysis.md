# Diff Analysis: UC-1 reviewer card (finding list) Comparison

## Metadata
- Generated: 2026-12-03 (orchestrator-compiled; Step 1 not delegated to a separate analytical agent, logged)
- Variants compared: 2 (V1 = reviewer-1 card, haiku/analyzer; V2 = reviewer-2 card, opus/qa)
- Focus: correctness, coverage, deviation-classification
- Total differences found: 16
- Categories: structural (2), content (9), contradictions (2), unique (4), shared assumptions (2)

## Structural Differences

| # | Area | V1 | V2 | Severity |
|---|------|----|----|----------|
| S-001 | Card shape | 5 findings, plus a verdict on the brief's F1-F6 | 10 findings, plus a verdict on the card under review | Low |
| S-002 | Grade mix | 4 Blocking, 1 Medium, 0 Note | 3 Blocking, 3 Medium, 4 Note | Medium |

## Content Differences

| # | Topic | V1 | V2 | Severity |
|---|-------|----|----|----------|
| C-001 | Config or cache lets same-user edits redirect the trusted list (R1-1 / R2-2) | Blocking (Safety): cache ids/SHA/fetch time editable, plus config can name an unprotected branch | Blocking (Safety): config can name any repo or branch; plan:22 reason is wrong; audit records only the SHA | High |
| C-002 | Other-repos ruleset test fixtures under Form A (R1-5 / R2-1) | Medium | Blocking (Missing); adds the review-count pin at test line 98 and the doc rule that the JSON, page and test change together | High |
| C-003 | Completion of the migration vs the plan's written runbook (R1-4 / R2-5) | Blocking (Missing): all 13 tasks can finish with nothing migrated | Medium: Task 12 acceptance cites issue 900 "Done when", which is not in the package | Medium |
| C-004 | Owner-run apply step cannot update existing IronClaude rulesets (R1-3) | Blocking (Decision) | not raised | High |
| C-005 | CODEOWNERS file is itself unowned under Form A (R1-2) | Blocking (Safety) | not raised | High |
| C-006 | Launch-account rule deleted with generate.py:211-219 (R2-3) | not raised | Blocking (Safety) | High |
| C-007 | Watcher no-GitHub-text rule vs Task 3 `text` field and Task 6 cache (R2-4) | not raised | Medium | Medium |
| C-008 | Exit code of `approvers_unreadable` in read-only commands (R2-6) | not raised | Medium | Medium |
| C-009 | Verdicts on the brief's F1-F6 | gives refine/agree/disagree per item | n/a | Low |

## Contradictions

| # | Point of Conflict | V1 Position | V2 Position | Impact |
|---|-------------------|-------------|-------------|--------|
| X-001 | Severity of the failing other-repos ruleset test | Medium (R1-5) | Blocking (Missing) (R2-1) | High (grade decides if text change alters a deliverable) |
| X-002 | Severity of the migration-completion gap | Blocking (Missing) (R1-4) | Medium (R2-5), and R2 treats the runbook as acceptable | Medium |

## Unique Contributions

| # | Variant | Contribution | Value Assessment |
|---|---------|--------------|------------------|
| U-001 | V1 | R1-3 apply-script refusal; R1-2 CODEOWNERS self-protection | High |
| U-002 | V2 | R2-3 launch-account rule, R2-4 no-text rule, R2-6 exit code | High/Medium |
| U-003 | V2 | R2-7 to R2-10 notes (pin positions, `resolve_exit` wording, missed test name, matrix rows) | Low |
| U-004 | V1 | Per-item verdicts on the brief's F1-F6 (not findings) | Low |

## Shared Assumptions

| A-NNN | Assumption | Source Agreement | Impact | Status |
|-------|-----------|------------------|--------|--------|
| A-001 | Plan lines 19-26 (documented scope-outs) can be challenged when the documentation itself is wrong; both cards treat plan:22 as open to challenge | C-001 | High | UNSTATED (promoted) |
| A-002 | Form A is the live path to be applied by the owner; neither card asks whether the apply step can reach it except R1-3 | C-002, C-004 | Medium | UNSTATED (promoted) |

## Summary
- Total structural differences: 2
- Total content differences: 9
- Total contradictions: 2
- Total unique contributions: 4
- Total shared assumptions surfaced: 2 (UNSTATED: 2, STATED: 0, CONTRADICTED: 0)
- Highest-severity items: C-001, C-002, C-004, C-005, C-006, X-001
