# Diff Analysis: reviewer card Comparison

## Metadata
- Generated: 2026-12-25T14:52:00Z
- Variants compared: 2 (Variant 1 = `variant-1-original.md`, the analyzer card; Variant 2 = `variant-2-original.md`, the qa card)
- Total differences found: 13
- Categories: structural (2), content (5), contradictions (1), unique (4), shared assumptions (1)
- Focus areas: correctness, coverage, deviation-classification
- Subject of both cards: the plan `.dev/tasks/to-do/TASK-WF-remediationSourc-20261225-141708/TASK-WF-remediationSourc-20261225-141708.md` ("the plan") and its requirements `.dev/tasks/to-do/TASK-WF-remediationSourc-20261225-141708/source.md` ("the spec")

## Structural Differences

| # | Area | Variant 1 | Variant 2 | Severity |
|---|------|-----------|-----------|----------|
| S-001 | Card layout | One verdict line, four findings as bullet groups (F1 to F4), a "Checked and sound" list, then the findings block | A status table, the two input paths, two numbered findings, a "Checked and found sound" paragraph, a "nothing was run" line, then the findings block | Low |
| S-002 | Severity labels in the findings block | Blocking findings labelled CRITICAL; non-blocking ones labelled MAJOR and called "Medium" in the prose | Both blocking findings labelled MAJOR and named "Blocking (Decision)" and "Blocking (Missing)" in the prose and in the claim text | Low |

## Content Differences

| # | Topic | Variant 1 Approach | Variant 2 Approach | Severity |
|---|-------|-------------------|-------------------|----------|
| C-001 | The fail-first check of Task 1 for the timing rows (plan lines 44, 50, 72) | F1, blocking: the swapped timing rows start with a push that is already refused, so they cannot "fail today". Repair: take the timing list out of "must fail today" | F1, blocking: same defect, cites the test file lines 90-106. Repair: separate rows that newly fail from rows that already pass | Medium |
| C-002 | Whether the new timing row measures the new code (plan line 68, spec line 77) | F2, blocking: the guard stops checking above 65,536 bytes; the new row is 80,019 bytes, three of the four swapped rows are over too, so a slow new branch would pass unseen. Repair: a count under the limit (3,000 repeats, 48,019 bytes) | Not raised. The card names "timing coverage" only as a requirement behind its F1 | High |
| C-003 | Path-form coverage of the worktree guard tests (plan lines 82-87, 93-96; spec line 104) | Not raised. The card says the worktree guard change "loses no refusal I could trace" (a statement about the script, not about the tests) | F2, blocking: Task 2 swaps existing rows and adds one path example, but does not require every blocked row in both the bare and the path form, which spec line 104 asks for | High |
| C-004 | Dependency of Task 6 (plan lines 162-170) | F3, Medium: Task 6 depends only on Task 4 but its test run includes worktree guard tests that pass only after Task 5 | Not raised | Medium |
| C-005 | Rows of the technical reference left stale by Task 7 (plan line 184, spec line 45) | F4, Medium: lines 84, 1494 and 1698 of that document will still say the gap is open; fix them or record a follow-up | Not raised; the card says the plan "retains ... the stated exclusions" | Medium |

## Contradictions

| # | Point of Conflict | Variant 1 Position | Variant 2 Position | Impact |
|---|-------------------|-------------------|-------------------|--------|
| X-001 | Which defects block the plan | "FAIL, 2 blocking and 2 medium findings. Both blockers are in Task 1's timing rows." | "Verdict: FAIL, with two blocking findings": the fail-first check (Task 1) and the missing path-form coverage (Task 2). It lists the rest, timing included, under "found sound" or does not mention it | Medium |

## Unique Contributions

| # | Variant | Contribution | Value Assessment |
|---|---------|-------------|-----------------|
| U-001 | Variant 1 | The 65,536-byte cutoff makes the new and most swapped timing rows skip the word scan, with byte counts and a concrete replacement count (F2) | High |
| U-002 | Variant 2 | Spec line 104 asks for bare and path forms of every refused call; Task 2 asks for one path example only (F2) | High |
| U-003 | Variant 1 | Task 6 lacks the dependency on Task 5 that its own test run needs (F3) | Medium |
| U-004 | Variant 1 | Three more lines of the technical reference contradict the fix after Task 7 (F4) | Medium |

## Shared Assumptions

Agreement points examined: both cards agree the plan fails review; both agree on the defect of C-001; both agree nothing was run.

| # | Agreement Source | Assumption | Classification | Promoted |
|---|------------------|------------|----------------|----------|
| (stated) | C-001 | The swapped timing rows are refused today because of the leading push, whatever program word follows | STATED (Variant 1 F1, Variant 2 F1) | No |
| (stated) | C-001 | Plan line 50 ("the swapped rows of the lists named above") includes the timing list named in line 44 | STATED (both cite lines 44 and 50) | No |
| (stated) | verdict | No command or test was run; behaviour "today" is taken from reading | STATED (both cards) | No |
| A-001 | C-001 | After the repair of C-001 the swapped timing rows still do a job: both repairs keep them as rows that pass before and after, and neither card checks that such rows, with the push still in front and (for three of four) over the size cutoff, test anything about the second program name | UNSTATED | Yes |

Promoted shared assumptions:

| # | Assumption | Impact | Status |
|---|------------|--------|--------|
| A-001 [SHARED-ASSUMPTION] | Keeping the swapped timing rows as "already refused" rows is a sufficient repair of the fail-first defect; the guard state that refuses them (the push, or the size cutoff) is not the state the plan wants to test | High: decides whether repairing C-001 alone leaves a timing test that proves nothing, and so whether C-001 and C-002 must be repaired together | UNSTATED, for debate |

## Summary
- Total structural differences: 2
- Total content differences: 5
- Total contradictions: 1
- Total unique contributions: 4
- Total shared assumptions surfaced: 4 (UNSTATED: 1, STATED: 3, CONTRADICTED: 0)
- Highest-severity items: C-002, C-003, A-001
- Similarity check: 13 differences over 2 short cards with 6 findings; far above the 10% threshold, so the debate runs
- Taxonomy tags: S-001 L1, S-002 L1, C-001 L3, C-002 L3, C-003 L2, C-004 L2, C-005 L2, X-001 L2, A-001 L3
