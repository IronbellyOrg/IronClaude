```yaml
contract_version: 1.9.0
status: partial
mode: pre
tier_reached: 2
citation_budget_policy: full_reread
coverage_degraded: parsed-sparse
```

## In plain words

Background: this is the second review, before any code is written, of the plan for part 05 of the issue 1670 experiment (an in-run reviewer and at most one repair). The plan was written again after the first review failed with 9 blocking faults.
What each answer does: No answer needed. The verdict is FAIL with 5 blocking findings (Q1 to Q5) and 6 medium ones (R1 to R6). The plan is repaired on a copy and reviewed again.
Risks: built as written, the experiment could report removed code as put back when it was not, and some checks could not fail. Nothing was run; every finding rests on reading files.

## Blocking findings

### Q1 (Decision): the "came back" count is wrong after an executor limit
- **What is wrong:** The untouched copy of the starting files (`base`) is made only after the executor (the model that does the work) returns. When the executor hits its turn or time limit, the copy never exists, and the plan says a missing file counts as no occurrence.
- **Consequence:** Removed blocks whose lines still stand in the starting files are counted as "came back" although nothing put them there.
- **Fix:** The count exports the start archive into a new folder of its own after the last model call. Never trust a folder the executor could write, and never let a failure here stop the cleanup. The count is 0 when the executor never ran. Add an executor-limit test.
- **Sources:** reviewer-1:F1, INV-001.
- **Citations:** plan lines 105-106; `.dev/eval-workspaces/exp-subtract-first/sides.py` lines 640-642; `sides.py:688-689`; `cases.py:166-167`.

### Q2 (Missing): the review prompt defines neither "blocking" nor fault "family"
- **What is wrong:** `review.md` (the in-run reviewer's prompt) does not say what makes a finding blocking or what a fault family (faults of the same defect form) is.
- **Consequence:** Whether the one repair runs rests on the reviewer's guess.
- **Fix:** Write short definitions in `review.md` itself (same defect form, same family). Do not quote `qa.md` (today's review rules) whole, because it forbids `sev=`, which the plan requires. The probe rated this fault HIGH and unresolved by the first proposed fix (quoting `qa.md`), so this changed fix is a condition on closing it.
- **Sources:** reviewer-1:F2, INV-002.
- **Citations:** plan lines 51-55; `.dev/brainstorms/20261225-141602-exp-subtract-first/merged-requirements.md` lines 367-368; `.dev/brainstorms/20261225-141602-exp-subtract-first/design-spec.md` line 124; `src/superclaude/skills/sc-implement-protocol/refs/qa.md` line 140 ("reused for findings of the same defect form") and lines 37-52; `qa.md:56,141,346`.

### Q3 (Decision): the token-total test cannot be seen to fail first
- **What is wrong:** The test sits in Task 4, but the run record already sums every call once Tasks 2 and 3 exist.
- **Consequence:** The plan's requirement that each test is seen to fail first cannot be met for this test.
- **Fix:** Write it at the start of Task 3, before the repair step exists.
- **Sources:** reviewer-1:F3, INV-003.
- **Citations:** plan lines 111-115; `.dev/eval-workspaces/exp-subtract-first/sides.py` lines 690-696; plan line 27; plan line 70.

### Q4 (Decision): the seat check reads model ids from the settings, not from the call
- **What is wrong:** The check that the right model reviews (the reviewer "seat") reads both model ids from the settings, not from the calls actually made.
- **Consequence:** A review step that asks the wrong model would still pass.
- **Fix:** Assert the model and limits of both reviewer calls and of the fixer (repair) call. Give the fixer limits of its own in the test settings, because today it shares model and limits with the executor.
- **Sources:** reviewer-1:F4, INV-004.
- **Citations:** plan line 67; `.dev/eval-workspaces/exp-subtract-first/tests/test_sides.py` lines 42-46; plan line 38; `tests/test_sides.py:21-23`; plan line 92.

### Q5 (Decision): nothing checks that `accepted` stays unset after a failed review
- **What is wrong:** The plan says the in-run reviewer never sets `accepted`, but its check after a failed second review only requires no further calls and a `valid` state.
- **Consequence:** A build that records "valid, not accepted" because the review failed would pass, although only the later hidden checks and judge may decide acceptance.
- **Fix:** On both sides, after a failed review outside the repair limit and after a failed second review, require no `accepted` field and an empty reason. Also assert that the failing review was called and saved, so the test fails first.
- **Sources:** reviewer-2:F1, INV-005.
- **Citations:** plan lines 26, 63-69, 85-91; `.dev/issues/1670/sub-issues/05-in-run-review-and-repair.md` line 23; `.dev/brainstorms/20261225-141602-exp-subtract-first/merged-requirements.md` lines 151-152; `sides.py:682-687`; `sides.py:679-681`.

## Medium findings

### R1: the repair prompt lacks the executor's file rules
- **What is wrong:** `fixer.md` (the repair prompt) is not told to carry the rules of `executor.md`.
- **Consequence:** A fixer write to `/tmp` counts as outside its allowed folders and breaks the side (this outcome comes from reading the code).
- **Fix:** `fixer.md` carries those rules: scratch files in TMPDIR, never `/tmp`, and leave `.replay` alone.
- **Sources:** reviewer-1:F6.
- **Citations:** plan line 83; `.dev/eval-workspaces/exp-subtract-first/prompts/executor.md` lines 3-6; `.dev/eval-workspaces/exp-subtract-first/sides.py` lines 254-256.

### R2: the reviewer gets no diff
- **What is wrong:** The reviewer gets file names and read and search tools only: no before-and-after changes, no old text, nothing of a deleted file.
- **Consequence:** Unlike today's reviewer, it cannot tell new faults from old ones or judge a deletion.
- **Fix:** Record it as a limit of the runner.
- **Sources:** reviewer-1:F5.
- **Citations:** plan line 51; `src/superclaude/skills/sc-implement-protocol/refs/qa.md` line 9.

### R3: two identical removed blocks both count when one copy returns
- **What is wrong:** Two removed blocks with the same lines in one file both count when only one copy is added back.
- **Consequence:** The "came back" count can be too high (one copy in the executor's folder, none in the starting files: the count says 2).
- **Fix:** Cap the count per identical text at the number of extra copies.
- **Sources:** reviewer-1:F7.
- **Citations:** plan line 105.

### R4: the plan does not say when the repair prompt is saved
- **What is wrong:** Task 3 does not say `fixer.md` is saved before the fixer call.
- **Consequence:** If saved after it, a fixer limit leaves the record saying a repair ran with no saved prompt for Task 4's fingerprint (sha256).
- **Fix:** Say that `fixer.md` is saved before the fixer call.
- **Sources:** reviewer-1:F8.
- **Citations:** plan lines 83 and 107.

### R5: one repair bar in today's rules is not in the plan
- **What is wrong:** `retry.md` (today's retry rules) also bars a repair when a required outcome is missing. The plan, like the specification, checks only the family and file counts.
- **Consequence:** The experiment may repair a case that today's process would not, without saying so.
- **Fix:** Record the difference in `PLAN.md`.
- **Sources:** debate (reviewer-1's rebuttal).
- **Citations:** `retry.md:159`.

### R6: after a repair limit the count and the saved files disagree
- **What is wrong:** A fixer limit stops the run before the second save, so the count reads the fixer's half-edited folder while `final/` holds the executor's files.
- **Consequence:** The "came back" count does not describe the saved final files.
- **Fix:** State the rule.
- **Sources:** INV-007.
- **Citations:** plan line 83; `sides.py:454-456`.

## What was not checked
- Nothing was run: no tests and no commands that execute the plan or the code. All findings come from reading.
- Task 1, Task 5, the line budget and the full list of old test assertions were outside reviewer-1's part. The fix probe did not recheck the line budget. Reviewer-2 reported the line-budget arithmetic as covered.
- It is not confirmed that all nine blocking faults of the first review are closed.
- The effects of R1 (a `/tmp` write breaking a side), INV-005 and INV-006 (a rule in the old tests on quoted passage files) rest on reading only.

## Recommendations

### Recommendation R-001: Repair the five blocking faults
Each finding names its fix. Q2 must use short rules written for this prompt, not a quoted passage.

### Recommendation R-002: Settle the six medium points in the one Medium pass

## How this review was made

Two reviewers (sonnet seat served claude-sonnet-5-6; haiku seat served gpt-6.1-sol), blind grading of each card, two debate rounds, a fault probe and a merge. No separate first-pass card was written this time: the thin-labels rule already forced the panel. The debate agreed on 7 of 9 points (0.78, below 0.80). Files are under `/home/coder/workspaces/worktrees/IronClaude/issue-1670/.dev/reflect/pre-part05Source-20261227042215/`.

## Findings block

```findings-v2
{"id": "Q1", "severity": "CRITICAL", "blocking": true, "claim": "the \"came back\" count is wrong after an executor limit"}
{"id": "Q2", "severity": "MAJOR", "blocking": true, "claim": "the review prompt defines neither \"blocking\" nor fault \"family\""}
{"id": "Q3", "severity": "MAJOR", "blocking": true, "claim": "the token-total test cannot be seen to fail first"}
{"id": "Q4", "severity": "MAJOR", "blocking": true, "claim": "the seat check reads model ids from the settings, not from the call"}
{"id": "Q5", "severity": "MAJOR", "blocking": true, "claim": "nothing checks that `accepted` stays unset after a failed review"}
{"id": "R1", "severity": "MAJOR", "blocking": false, "claim": "the repair prompt lacks the executor's file rules"}
{"id": "R2", "severity": "MAJOR", "blocking": false, "claim": "the reviewer gets no diff"}
{"id": "R3", "severity": "MAJOR", "blocking": false, "claim": "two identical removed blocks both count when one copy returns"}
{"id": "R4", "severity": "MAJOR", "blocking": false, "claim": "the plan does not say when the repair prompt is saved"}
{"id": "R5", "severity": "MAJOR", "blocking": false, "claim": "one repair bar in today's rules is not in the plan"}
{"id": "R6", "severity": "MAJOR", "blocking": false, "claim": "after a repair limit the count and the saved files disagree"}
```
