PLAN: fail

- B1: resolved. After a failed check record the command opens no case, row, label or pass-rule file (plan:37), and the check runs with no rows or labels file (plan:96).
- B2: resolved. The "today's rules" re-score (B-today) now differs from the two-step review on an unproven finding, and the find-only score differs from it on a disproved one (plan:68).
- B3: resolved. The second scores use the same counted cases, 2-of-3 rule and failed-run values as the main counts (plan:35), with a test (plan:67).
- B4: resolved. Every failed run is listed with case, method, repeat, fault class and reason (plan:75), with an outside fault tested in each method (plan:78).
- B5: resolved. Both required statements are written (plan:75, plan:42) and each has a test (plan:78).
- M1: resolved. The confirmed dismissed findings are kept for the writer (plan:48).
- M2: resolved. A missing markers or results folder exits 2, with a test (plan:40, plan:95).
- M3: resolved. A zero first total gives "cannot be computed" (plan:39, plan:79).
- M4: resolved. The pass-rule numbers are printed, a difference is flagged, and true or false are refused (plan:41, plan:95).
- M5: resolved as asked (plan:42), but one of the new choices causes N1.
- M6: resolved. The source field is named and the known sum is always shown (plan:38).

## New findings

**N1. Blocking (Missing): runs of a left-out case lose their required numbers.**
- **Affected action:** writing the per-run table in Task 2.
- **Evidence:** plan:42 says "a run of a left-out case is shown as `left out`", and the table in plan:62 follows that rule.
- **What is required:** SPEC.md:202 and `.dev/issues/1671/sub-issues/04-scorer-pass-rule-result.md:26` require blocked, caught, tokens in, tokens out and seconds for every case, method and run.
- **Why it matters:** one outside fault would hide the numbers of up to five other runs of that case, including valid runs that used tokens. The plan's tests would still pass.
- **Fix:** in P13, show each left-out case's recorded values and mark the row `left out`. The run lost to the fault shows `unknown` or `-` where nothing was recorded. Totals and counts still exclude the case. Add a test that a valid run of a left-out case shows its tokens and seconds and that the totals do not change.

**N2. Medium: the token totals cannot be split into "in" and "out" and still equal the pass-rule totals.**
- A timed-out call gets a stand-in, which is one combined number (`ftd/robustness.py:103-120`, `:159-163`).
- plan:34 reports in and out separately, while plan:42 says the totals include stand-ins and equal the two pass-rule token totals (`TA`, `TB`).
- A timed-out call may also have some counters recorded. The pass rule replaces the whole call with the stand-in, so adding its recorded counters would make the totals too high.
- **Fix:** show totals as tokens in, tokens out, stand-ins, and their sum. Leave calls with an unknown counter out of "in" and "out". Test that the sum equals the pass-rule total on a study with a partly recorded timed-out call.

**N3. Medium: the repeat-run test may miss output that changes between processes.**
- plan:94 asks for a second run but not a new process. If the writer loops over an unordered set of texts, two runs inside one test process match, while two real command runs can differ.
- **Fix:** run the command twice as separate processes with different `PYTHONHASHSEED` values and compare the bytes.

**Confidence:** 0.8.

**Not checked:**
- I ran nothing.
- I did not read the existing tests for the verdict, the catch test or the pass rule, or the arm B modules (protection and disproving).
- I did not check the 1,500-line estimate or that `superclaude evidence capture` exists.
- I did not treat skipping the local `make test` as a finding, because `source.md` records the coordinator's instruction.

Plan reviewed: `/home/coder/workspaces/worktrees/IronClaude/issue-1671/.dev/tasks/to-do/TASK-WF-part04Score-20261227-130129/TASK-WF-part04Score-20261227-130129.md`
