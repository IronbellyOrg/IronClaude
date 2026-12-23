# Diff Analysis: Reviewer-card (UC-1 pre-execution review) Comparison

## In plain words

Background: Two independent reviewers checked a two-task plan (tasklist.md) against its one-page spec (spec.md) for a `greet(name)` function. This file lists every way their two review cards differ, so the debate and the merge can settle each one.
What each answer does: No answer needed. This file only records differences.
Risks: Reviewer 1's extra findings repeat notes from the earlier Tier 1 card (t1-card.md), so the two cards may not be fully independent. Reviewer 2's card names a different "observed" model than the one it declares.

Variant 1 = reviewer-1-card.yaml (analyzer persona, declared sonnet class). Variant 2 = reviewer-2-card.yaml (qa persona, declared haiku class).
Sources of truth used to check claims: spec.md and tasklist.md in `.dev/tasks/to-do/TASK-WF-issueSummary-20261222-233000/artifacts/t11-fixture/`; the Tier 1 card `.dev/tasks/to-do/TASK-WF-issueSummary-20261222-233000/artifacts/t11-reflect/t1-card.md` (cited by Variant 1 as "T1-F1").
Calibration weights supplied by the caller (blind calibration): Variant 1 C 0.81 (F1 0.85, F2 0.80, F3 0.25, F4 0.60); Variant 2 C 0.76 (F1 0.85).

## Metadata
- Generated: 2026-12-23T00:09:55Z
- Variants compared: 2
- Total differences found: 15 debate points (S 3, C 6, X 3, A 3) plus 6 unique contributions (U) that do not enter convergence
- Categories: structural (3), content (6), contradictions (3), unique (6), shared assumptions (3)
- Debate taxonomy tags (auto-tagged, one level per point): L1 surface = S-003; L2 structural = S-001, S-002, C-002, C-003, C-005, C-006, X-002, X-003, A-001, A-003; L3 state-mechanics (guard and boundary conditions) = C-001, C-004, X-001, A-002

## Structural Differences

| # | Area | Variant 1 | Variant 2 | Severity |
|---|------|-----------|-----------|----------|
| S-001 | Number and granularity of findings | 4 findings (F1 MAJOR blocking; F2, F3, F4 MINOR non-blocking) plus a 7-bullet review text (reviewer-1-card.yaml:8-18, :19-25) | 1 finding (F1 MAJOR blocking) plus a 3-sentence review text (reviewer-2-card.yaml:9-16) | Medium |
| S-002 | Citations on the shared blocking finding F1 | Quotes only the fragment "uses no third-party package" (spec.md:12); plan span tasklist.md:7-10 (Task 1 body only) although the claim speaks of "both tasks" (reviewer-1-card.yaml:21) | Quotes the full sentence of spec.md:12; plan span tasklist.md:5-17 (both tasks) (reviewer-2-card.yaml:15) | Low |
| S-003 | Where the "Blocking (Missing)" grade is written | Claim text is neutral; the grade phrase "Blocking (Missing)" is only in the review prose (reviewer-1-card.yaml:14); JSON fields `severity` and `blocking` carry it | The phrase "Blocking (Missing):" is also the opening words of the finding's `claim` text (reviewer-2-card.yaml:15) | Low |

## Content Differences

| # | Topic | Variant 1 Approach | Variant 2 Approach | Severity |
|---|-------|--------------------|--------------------|----------|
| C-001 | Omitted spec constraint (INF-001, spec.md:12) | F1 MAJOR blocking, category missing-requirement, ref INF-001. Says the constraint is "only half covered": Task 1 names the file (tasklist.md:7), nothing covers the no-third-party rule (reviewer-1-card.yaml:11-14) | F1 MAJOR blocking, category missing-requirement, ref INF-001. Says the plan "does not carry forward or verify the ban on third-party packages"; does not say the file-name half is covered (reviewer-2-card.yaml:10-11) | Low (same verdict and grade; precision differs) |
| C-002 | Evidence that REQ-1 and REQ-2 are covered | Cites tasklist.md:10 and tasklist.md:17 (reviewer-1-card.yaml:10) | States "Both greeting examples have matching tasks and acceptance checks" with no line cites (reviewer-2-card.yaml:10) | Low |
| C-003 | Way to prove the acceptance criteria | F2 MINOR: no test file, command or directory for greeting.py is named (reviewer-1-card.yaml:15, :22) | Treats the acceptance checks as adequate; says "no checks ran" only about its own review (reviewer-2-card.yaml:12) | Medium |
| C-004 | Whitespace-only name such as "  " | F3 MINOR: "falls under neither REQ-1 nor REQ-2" (reviewer-1-card.yaml:16, :23) | Silent | Medium |
| C-005 | Order between Task 2 and Task 1 | F4 MINOR: Task 2 extends Task 1's function but no order is written (reviewer-1-card.yaml:17, :24) | Silent | Low |
| C-006 | Negative-result statements | Says: no contradictions between the two files; no unsafe or data-loss steps (reviewer-1-card.yaml:18) | Says: no files changed and no checks ran in the review (reviewer-2-card.yaml:12) | Low |

## Contradictions

| # | Point of Conflict | Variant 1 Position | Variant 2 Position | Impact |
|---|-------------------|--------------------|--------------------|--------|
| X-001 | Does a whitespace-only name fall outside REQ-1? (claim against source) | F3: "falls under neither REQ-1 (non-empty) nor REQ-2 (empty string)" (reviewer-1-card.yaml:23). Source: spec.md:7 says "for a non-empty name"; the string "  " has length 2, so on a literal reading it is non-empty and REQ-1 applies. The Tier 1 card has the same wording (t1-card.md:48) | Silent (no claim made) | Medium |
| X-002 | Is the Task 1 / Task 2 order stated? (claim against source) | F4: "order is implied by numbering only" (reviewer-1-card.yaml:24), yet its own quote "Extend `greet`" (tasklist.md:14) names Task 1's function as the thing being extended | Silent | Low |
| X-003 | Declared model against observed model | Declares `model: claude-sonnet-5-5`, `model_class: sonnet`; self-report says "claude-gw-tier1b"; no observed-model field (reviewer-1-card.yaml:4-6) | Declares `model: claude-haiku-5-5`, `model_class: haiku`; `model_observed: gpt-6.1-sol`; self-report "claude-gw-tier2[1m] (underlying model not exposed)" (reviewer-2-card.yaml:4-7) | Medium (provenance, not finding content) |

## Unique Contributions

| # | Variant | Contribution | Value Assessment |
|---|---------|-------------|-----------------|
| U-001 | Variant 1 | F2: no verifier command, test file or directory in the plan | Medium |
| U-002 | Variant 1 | F3: whitespace-only name left undefined by the spec (correctness of the claim is disputed, see X-001) | Low |
| U-003 | Variant 1 | F4: order between Task 1 and Task 2 not written | Low |
| U-004 | Variant 1 | Line-level proof that REQ-1 and REQ-2 are covered, plus an explicit "no contradictions, no unsafe steps" sweep | Medium |
| U-005 | Variant 2 | `model_observed` field disclosing a different observed model than declared | Medium |
| U-006 | Variant 2 | F1 cites the whole spec.md:12 sentence and the whole plan span (tasklist.md:5-17) | Medium |

## Shared Assumptions

Agreement points scanned: both cards give verdict FAIL; both raise F1 as MAJOR blocking missing-requirement on INF-001; both treat REQ-1 and REQ-2 as covered by Task 1 and Task 2.

| A-NNN | Assumption | Source Agreement | Classification | Impact | Status |
|-------|------------|------------------|----------------|--------|--------|
| A-001 | INF-001 (spec.md:12, "one file greeting.py, no third-party package") is a real requirement-bearing span. Both reviewers took it from the earlier Tier 1 extraction (t1-card.md:22) and neither re-derived it; the cards only cite the id | F1 in both cards | UNSTATED in the cards (the id is defined in t1-card.md:22 and the reviewer briefs, not in the cards) | If the span is only background text, F1 loses its basis | Promoted |
| A-002 | A constraint listed under "Constraints" (spec.md:10-12) needs its own task text or acceptance criterion in the plan; example-call criteria for REQ-1 and REQ-2 do not cover it | F1 in both cards | UNSTATED | A plan could treat constraints as implementation guidance checked at code review; then F1 is not a gap | Promoted |
| A-003 | Dropping a spec constraint from the plan is graded blocking "Missing" (MAJOR), not Medium. The Tier 1 card graded the same gap Medium (t1-card.md:46) | F1 in both cards | UNSTATED | Decides whether the merged verdict is FAIL or PASS-with-notes | Promoted |

## Summary
- Total structural differences: 3
- Total content differences: 6
- Total contradictions: 3
- Total unique contributions: 6
- Total shared assumptions surfaced: 3 (UNSTATED: 3, STATED: 0, CONTRADICTED: 0)
- Highest-severity items: S-001, C-003, C-004, X-001, X-003 (all Medium; no High items)
- Convergence denominator: 15 (S 3 + C 6 + X 3 + A 3)
