# Diff Analysis: reviewer card Comparison

## Metadata
- Generated: 2026-12-25T15:14:00Z
- Variants compared: 2
- Total differences found: 17
- Categories: structural (2), content (4), contradictions (2), unique (9), shared assumptions (2)
- Variant 1: `variant-1-original.md` (reviewer 1, analyzer lens, model class sonnet). Variant 2: `variant-2-original.md` (reviewer 2, qa lens, model class haiku).
- Both variants review the same plan (PLAN = `.dev/tasks/to-do/TASK-WF-subIssue1855Part-20261225-145401/TASK-WF-subIssue1855Part-20261225-145401.md`) against the same sources (SRC = `source.md` of that package, SUB = `.dev/issues/1673/sub-issues/01-analysis-plan.md`, REQ = `.dev/brainstorms/20261225-135601-issue-1673-claim-preflight/merged-requirements.md`, DESIGN = `.dev/brainstorms/20261225-135601-issue-1673-claim-preflight/design-spec.md`). Both give the verdict FAIL.
- Focus areas: correctness, coverage, deviation-classification.

## Structural Differences

| # | Area | Variant 1 | Variant 2 | Severity | Level |
|---|------|-----------|-----------|----------|-------|
| S-001 | Section layout and presentation | Verdict line, `## Blocking`, `## Not blocking`, `## What I checked`, findings block. One numbered item per finding, with line references inline. | `## In plain words`, `## Findings` with one sub-heading per finding and an `Evidence:` list of full paths, `## What I checked`, a DONE / NEXT table, findings block. | Low | L1 |
| S-002 | Finding granularity | 10 findings: 2 blocking, 5 MAJOR not blocking, 3 MINOR. | 3 findings: 2 blocking, 1 MAJOR not blocking. | Medium | L2 |

## Content Differences

| # | Topic | Variant 1 Approach | Variant 2 Approach | Severity | Level |
|---|-------|--------------------|--------------------|----------|-------|
| C-001 | The rule "pass numbers are stated once" (SUB:26): which instance breaks it, and what the Task 4 check (PLAN:104) guards | F6: the words "fewer than 6" reach the `In plain words` section through Task 1 (PLAN:35, REQ:12); only Task 4's search would catch it and no edit removes it. Graded not blocking because the general rule at PLAN:22 already binds Task 1. | F2: "one quarter" is repeated inside section 6 (the pass line and the sentence "Decide's answer: one quarter stands"), and the Task 4 check skips section 6, so the check passes an output that states a pass number twice. Graded blocking. | Medium | L3 (the Task 4 search is a validation rule with an excluded range) |
| C-002 | Overall coverage of the plan beyond the listed defects | "I disagree with the earlier reader's view that the plan covers every requirement": lists gaps in the reader case file, the answerer wording, the cutoff rule and the cross-references. | "The remaining acceptance areas have corresponding tasks"; the only further item is that the review's own coverage table lacks rows (F3). | Medium | L2 |
| C-003 | Evidence breadth | Read the ledger rules, checked the reader model names in `src/superclaude/agents/`, checked that copied text holds no dashes, checked the arithmetic of the made-up sets for pass lines 2 and 5. | Checked the answer quotations, the final-task dependency, the order of the changed-copy hash check, and the arithmetic of the made-up examples. | Low | L2 |
| C-004 | Where the first fingerprint is written (`artifacts/plan.sha256` instead of a raw `progress.md` line) | Classified in so many words: a necessary departure that the plan declares, not a defect; asks that the approver be told. | Not classified. It checked "the changed-copy hash-check sequence" and raised nothing. | Low | L2 |

## Contradictions

| # | Point of Conflict | Variant 1 Position | Variant 2 Position | Impact | Level |
|---|-------------------|--------------------|--------------------|--------|-------|
| X-001 | Does a second textual statement of a pass number block execution? | No: its own repetition finding (F6) "does not block", because the plan's general rule (PLAN:22) already forbids it. | Yes: the repetition inside section 6 is "Blocking (Decision)", because the acceptance check cannot catch it. | Medium | L3 (guard condition of an acceptance check) |
| X-002 | Apart from the result-file layout, are the layouts that SUB:23 asks for complete in the plan? | No: the fixed reader case file (PLAN:132) lacks the claim moment T, which label questions 2 to 4 depend on (F2, blocking). | Yes by implication: "The remaining acceptance areas have corresponding tasks"; no finding on the reader case file. | High | L2 |

## Unique Contributions

| # | Variant | Contribution | Value Assessment |
|---|---------|--------------|------------------|
| U-001 | 1 | F2: the reader case file has no claim moment T and no rule for it, while the made-up practice histories are given T (PLAN:132, PLAN:151, REQ:117, REQ:161-166). | High |
| U-002 | 1 | F3: section 4 copied word for word will say plan.md holds "the owner's answers to section 9" (PLAN:76, REQ:181), though four answers are Decide's and one is the coordinator's. | Medium |
| U-003 | 1 | F4: Task 3 adds a cutoff instant and a collector filter rule (PLAN:78) found in neither REQ nor DESIGN, without declaring the addition. | Medium |
| U-004 | 1 | F5: part 8.6 copied word for word refers to parts "4.1" and "4.2" (DESIGN:155), which are 8.1 and 8.2 in plan.md; the check at PLAN:138 allows no correction. | Medium |
| U-005 | 1 | F7: "point 4 is open" (PLAN:35) stays in the fingerprinted file because Task 8 changes only the answer line (PLAN:184). | Medium |
| U-006 | 1 | F8, F9, F10: the Task 7 title says ten case sets and the body lists fifteen; "that criterion" has nothing to point back to; the early stop number occurs twice in REQ:292 while the edit is worded for one. | Low |
| U-007 | 2 | F2: "one quarter" repeated inside section 6 with the Task 4 search excluding section 6 (PLAN:94-104, SUB:26). | Medium |
| U-008 | 2 | F3: the review's coverage table lacks rows for "from the rules in ... and the layouts in ..." and for "rules on record before any past claim is looked at" (SRC:1). The variant says this corrects the review record and needs no product change. | Low |
| U-009 | 1 | The ledger evidence for the hash-location departure (`~/.claude/skills/sc-implement-protocol/refs/ledger.md:127`) and the note that `progress.md` will hold only a pointer. | Medium |

## Shared Assumptions

Agreement points: both variants give FAIL; both make the missing result-file layout (design part 4.6) their first blocking finding with the same three citations (PLAN:129-141, SUB:23, DESIGN:123-125); both found the arithmetic of the made-up examples right; neither objects to the hard limit on Task 8.

| # | Agreement Source | Assumption | Classification | Promoted |
|---|------------------|------------|----------------|----------|
| A-001 | Both first findings (missing part 4.6) | "Design section 4" in SUB:23 means every part 4.1 to 4.6, so the layout of `result.json` and `result.md` must be frozen in plan.md before the first fingerprint, although REQ:181 lists the content of plan.md without naming a result layout and the result files are written by a later deliverable. | UNSTATED | Yes |
| A-002 | Both blocking sets | An acceptance check that can pass without X is a guard gap, and the executor will then leave X out: the task body and its acceptance criteria are the only guard on what plan.md holds, and nobody reads the source sections beyond them. | UNSTATED | Yes |
| (not promoted) | Both variants cite PLAN and source lines | The line numbers of the review brief equal the files on disk. | STATED (the brief carries line-numbered hunks; the run keeps an input hash) | No |

Promoted shared assumptions:

| A-NNN | Assumption | Source Agreement | Impact | Status | Level |
|-------|------------|------------------|--------|--------|-------|
| A-001 | The result-file layout belongs in plan.md before the first fingerprint | First blocking finding of both variants | High: decides whether the one finding both variants share is blocking | UNSTATED | L2 |
| A-002 | A check that can pass without X is a guard gap that the executor will fall into | Both blocking sets | Medium: decides how much weight "the check would pass" carries in grading | UNSTATED | L3 (guard condition) |

## Summary
- Total structural differences: 2
- Total content differences: 4
- Total contradictions: 2
- Total unique contributions: 9
- Total shared assumptions surfaced: 3 (UNSTATED: 2, STATED: 1, CONTRADICTED: 0)
- Diff points that count for convergence (S, C, X, A): 10
- Taxonomy: L1 = S-001; L2 = S-002, C-002, C-003, C-004, X-002, A-001; L3 = C-001, X-001, A-002
- Highest-severity items: X-002 (High), U-001 (High), A-001 (High impact)
- Similarity check: the variants share 1 of 12 distinct findings, far above the 10% difference threshold, so the debate runs.
