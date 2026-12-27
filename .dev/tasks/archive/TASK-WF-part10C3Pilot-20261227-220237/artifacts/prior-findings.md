**Verdict: FAIL.** Three findings block (1 to 3). Paths below are under `/home/coder/workspaces/worktrees/IronClaude/issue-1671/.dev/eval-workspaces/exp-find-then-disprove/`. "Plan" means `/home/coder/workspaces/worktrees/IronClaude/issue-1671/.dev/tasks/to-do/TASK-WF-part10C3Pilot-20261227-215936/TASK-WF-part10C3Pilot-20261227-215936.md`.

1. **Blocking (Decision): the pilot's token ratio is not the ratio the study is judged on, and it reads low.**
   - The report decides whether the two-step review costs more than 1.5 times today's review.
   - Plan line 34 divides over "the cases that ran both". That counts both repeats of today's review on the clean case (the second is the identical-prompt repeat, plan line 31) but only one two-step run of that case. With equal cost per case, a true ratio of 2.0 shows as about 1.33 and passes.
   - It also includes failed attempts. `SPEC.md:272` says attempts that failed for an outside fault "are reported apart and not added", and `ftd/robustness.py:181-185` adds only the listed calls.
   - Plan line 35 takes its means over the same repeats, so the clean case also gets extra weight in the forecast.
   - **Fix:** use only the first repeat of each case and method, for both the ratio and the forecast. Sum only the rows' listed calls. Show failed-attempt tokens separately. Change the first acceptance check of Task 2 (plan line 66) to match.

2. **Blocking (Decision): Task 3's acceptance check cannot pass.**
   - Plan line 86 says the other tests in `tests/test_run.py` pass with only the `command` helper changed.
   - That helper must now write a pilot report under `results/<pilot>/`.
   - `tests/test_run.py:442` asserts that `results` does not exist at all, so it will fail.
   - `tests/test_run.py:406-413` also compares the modification times of everything under `results`, so a helper that rewrites the report on each call fails there too.
   - **Fix:** have the helper write the report only when it is missing. Allow line 442 to be narrowed to the scored study's own results folder.

3. **Blocking (Decision): after a fix to the reply reader, the pilot can be "rerun" under the same name with no new calls.**
   - The pilot's input fingerprint (plan line 30) covers prompts, word list and case texts, but no code.
   - `SPEC.md:421` allows "fix the reply reader" and then requires that "the pilot is run once more".
   - With the same name, the fingerprint still matches. Finished calls are reused (`src/superclaude/cli/review/decide/eval/runner_supervisor.py:457-462`), and the new reader rescores the old replies. The 90 percent first-try check can then pass on replies it was tuned on.
   - The plan's claim that changed inputs are refused is false for this change.
   - **Fix:** include `ftd/*.py` and `run_pilot.py` in the fingerprint, and test that a code change under the same name is refused.

4. **Medium: the scored run accepts an out-of-date pilot report.**
   - Plan line 36 checks only that the report exists, is usable, and has the same model and effort.
   - After the disprove prompt is shortened, the old forecast is still accepted and printed.
   - **Fix:** store the fingerprint in the report and have the scored run recompute and compare it.

5. **Medium: a pilot with no disprove call at all gives a falsely cheap forecast.**
   - If neither pilot case nor the spare reaches the disprove step, plan line 35 forecasts it at zero.
   - `SPEC.md:200` says the disprove prompt size "is forecast from the pilot".
   - **Fix:** mark the report not usable, or state plainly that the ratio leaves out the disprove step.

6. **Medium: a half-filled case list gives a low forecast.**
   - Plan line 35 uses 30 only when the list holds no scored case. With 10 saved so far, it forecasts 10.
   - `SPEC.md:113` fixes the number at exactly 30.
   - **Fix:** always forecast 30, or refuse any count other than 0 or 30.

7. **Medium: the plan does not say where the near-empty call is stored.**
   - `calls.run_call` accepts any method, case name and step (`ftd/calls.py:211-232`).
   - The repeat number must be 1 or more, or reading the saved run state fails (`src/superclaude/cli/review/decide/eval/calls.py:256-260`).
   - Reusing a real case's location would clash with that case's review.
   - **Fix:** name it, for example method `A`, case `fixed-cost`, repeat 1, step `review`, ask 1.

8. **Note: the time forecast leaves out failed attempts and retry waits.** Rows keep no seconds for failed attempts (`ftd/rows.py:143-144`). Say so in the report's known limits.

9. **Note: the call count in the first check is loose.** Plan line 46 says "8 calls when the disprove step ran". If it ran on only one of the two cases, the count is 7. "At most 11" also passes if the spare never runs. State exact counts for each made-up scenario.

**Checks you asked for**
- **Row format:** unscored pilot rows with the planned fingerprint as root hash pass validation (`ftd/formats.py:265-285`).
- **Fixed-cost call:** `run_call` accepts it, subject to finding 7.
- **Token counter:** `robustness._tokens` works on a call entry (`ftd/robustness.py:122-127`).
- **Repeating a paid call or spoiling the scored study:** I found no path that pays twice for a finished call in the same checkout.

I ran nothing, and read only the parts of the runner under `src/` that these findings depend on. The test failure in finding 2 comes from reading the assertions.
