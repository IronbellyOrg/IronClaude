# Merged reviewer verdict (base: reviewer 1, merged with reviewer 2)

Provenance: base variant 1 (analyzer), one finding added from variant 2 (qa). Debate in `adversarial/debate-transcript.md`.

## Findings

### M1 Medium: per-task `git diff` acceptance lines are cumulative (plan lines 40, 55)
claim: Tasks 1 and 2 check `git diff -U0` per task, but nothing is committed between tasks, so after Task 2 the diff against HEAD also shows Task 1's line. Task 2's "and no other line" reads as unmeetable unless taken as the increment; "for this task" (line 40) and "this task shows" (line 55) support the increment reading.
evidence: plan lines 19, 40, 55
consequence: an executor reading it literally cannot pass the line. Nothing named (decision, number, boundary) changes by rewording.
fix: say the diff gains exactly one modified line on top of Task 1's added line.
sources: V1 F1, V2 F1. Residual risk recorded: if a grader reads the line as a hard literal check this is Decision-class.

### M2 Medium: Tasks 4 to 6 name no test functions behind their `-k` selectors (plan lines 100, 111, 124)
claim: a test named without the selector substring selects 0 tests and pytest exits 5.
evidence: plan lines 97, 100, 108, 111, 121, 124
consequence: the acceptance run can fail by naming alone; the substrings are given, so it is fixable by naming.
fix: name the six tests (V1 gave names).
sources: V1 F2.

### M3 Medium: Task 6 says the run "proves the S13 edit left both rules intact" (plan line 121)
claim: `_check_rule` (tests/skills/test_worker_contract.py:856-867) checks phrase presence and same-line placement only, so it cannot prove byte preservation.
evidence: plan lines 20, 121, 126; test lines 856-867
consequence: the statement is false as worded; the real guard is the name-only diff (line 126) and the purely additive edits.
fix: reword to "proves the checked phrases are still present".
sources: V2 F2.

### N1 Note: S13 names `cap_reached`, which no code prints until W8 (plan line 23)
Stated in the plan's Constraints. No fix.

## Checked, no defect
S13 row text equals addendum 3.1; S12 at line 133, S13 insertion point correct; WC-16 sentence insertion point; RULE_PHRASES shape; `-k liveness-cap-row` selects 2 tests; cited S3, S5, S6, S9, S12 and WC-10 exist (invariant probe).

## Counts
blocking 0, medium 3, note 1.
