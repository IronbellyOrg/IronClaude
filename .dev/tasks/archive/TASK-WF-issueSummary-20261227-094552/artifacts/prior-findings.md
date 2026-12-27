review: 2 of 4

# Pre-execution review of the replacement plan

## In plain words

Background: second review of the observer plan, two reviewers (haiku analyzer, opus qa), both found the same serious fault.
What each answer does: No answer needed.
Risks: stopped workers would show as finished or unknown if the fault stayed.

## Blocking
- B1 Blocking (Decision): Task 7 reads "stopped" from the result value. The result is only the return contract's worker_status (src/superclaude/cli/sweep/classify.py:1217-1222); "stopped" is an Orca outcome only (src/superclaude/cli/sweep/classify.py:163-164). Read stopped and failed from the observer row's own Orca outcome, and test it before at-pr and done.

## Medium
- M1 Medium: Task 6 must say what "next step" shows when the 40 step cap hides it: `unknown` with the number of hidden tasks.
- M2 Medium: Tasks 6 and 7 must take steps and phase through the existing clock check `progress_for_view` (src/superclaude/cli/observe/view.py:618-635) and mark stale data as stale.
- M3 Medium: Task 2 must update tests/sweep/test_cli_contract.py line 977, which pins pull_request as always null.

## Notes
- N1: tests/observe/test_sweep_join.py:271-288 pins the list of sweep lines, not a count.
- N2: the help line literal and its length are pinned at tests/observe/test_linkoff_screen_reference.py:35,66.
