# Plan review: TASK-WF-ruleCheck-20261227-074400

## In plain words

Background: an independent reviewer read the plan for the new recorder pass rule before anyone ran it.
What each answer does: No answer needed; the plan is repaired and reviewed again.
Risks: run as written, the plan could freeze faulty code, and no test would show the 3% limit applied per token kind and model.

Verdict: FAIL. finding_counts: blocking 2, label_high 0, medium 3, note 4.

## Findings

F1 Blocking (Decision): the only condition for freezing is that the made-up tests pass (Task 4 "Only when Task 1 and Task 2 are complete and a fresh run of the tests passes"); Task 3 accepts any result on the three real sessions, so code that disagrees with the recorder or refuses a real file would still be frozen. Fix: in Task 4, do not freeze if any session unchanged since the exploration is not `pass`, or if on any of the three F differs from R or a file is refused; report to the coordinator instead. Session A changed (it was resumed), so it is judged on the last two conditions.

F2 Blocking (Missing): no test proves the 3% limit is applied to each token kind and each model separately; a sum over all kinds or models before the 3% test would pass every listed test. Fix: add to Task 2 one test where one token kind is more than 3% short while the combined shortfall is under 3%, and one where one model is, and the session fails in both.

F3 Medium: a change to a frozen file after the freeze (for example from the executor's final review) requires no new freeze. Fix: in Task 4, any change to a listed file before the first scored row means writing `freeze.md` again and reporting the new hashes.

F4 Medium: the list of what this freeze does not cover misses the experiment's own plan (issue text and part files) and the scorer copies (`.dev/issues/1666/parts/02-recorder-check.md:16`). Fix: name them in Task 4.

F5 Medium: Task 2 says a model only in T, R or F fails and also that a missing figure is 0, so an all-zero model contradicts itself. Fix: say a model with a non-zero count only in T, R or F fails.

F6 Note: `python -m expcost.recorderrule` names no working folder and no `uv run`.
F7 Note: Task 3 says "in the words of Task 2"; the last-line and synthetic-line rules are only in Task 1.
F8 Note: "holds only for a reply that large" is slightly wrong; a smaller reply also fails a session already near 3%.
F9 Note: Task 3 gives session ids without the folder (exploration.md:14).
