The task 2 review is done: nine of the ten acceptance criteria are met and the eighth (T2.AC8) is not. The test meant to show that a "Constraints:" label placed after the criteria label is refused would still pass if that order check were deleted. The code itself is correct.

Paths are relative to `/home/coder/workspaces/worktrees/IronClaude/issue-1671`. There are no earlier blocking findings, so there are no status lines.

```
T2.AC1 met .dev/eval-workspaces/exp-find-then-disprove/tests/test_arm_a_prompt.py:18-22 .dev/tasks/to-do/TASK-WF-part02Request-20261227-013734/artifacts/t2-copy.md:13-18
T2.AC2 met .dev/eval-workspaces/exp-find-then-disprove/tests/test_arm_a_prompt.py:25-27
T2.AC3 met .dev/eval-workspaces/exp-find-then-disprove/tests/test_arm_a_prompt.py:36-49
T2.AC4 met .dev/eval-workspaces/exp-find-then-disprove/tests/test_arm_a_prompt.py:52-56
T2.AC5 met .dev/eval-workspaces/exp-find-then-disprove/tests/test_arm_a_prompt.py:59-67
T2.AC6 met .dev/eval-workspaces/exp-find-then-disprove/tests/test_arm_a_prompt.py:70-79
T2.AC7 met .dev/eval-workspaces/exp-find-then-disprove/tests/test_arm_a_prompt.py:132-139
T2.AC8 unmet .dev/eval-workspaces/exp-find-then-disprove/tests/test_arm_a_prompt.py:147 F1.1
T2.AC9 met .dev/eval-workspaces/exp-find-then-disprove/tests/test_arm_a_prompt.py:82-90
T2.AC10 met .dev/tasks/to-do/TASK-WF-part02Request-20261227-013734/artifacts/t2-red.md:2-3 .dev/tasks/to-do/TASK-WF-part02Request-20261227-013734/artifacts/t2-green.md:2-8

F1.1 ac=T2.AC8 at=.dev/eval-workspaces/exp-find-then-disprove/tests/test_arm_a_prompt.py:147 anchor="one with `Constraints:` after the criteria label" chk=y,n,n,n family=order-check-untested fix=build the third case from a text whose only constraints label stands after the criteria label, for example TASK.replace("Constraints:\n", "") + "Constraints:\n- y\n" covers="one with `Constraints:` after the criteria label": The third case adds a second constraints label to a text that already has one before the criteria label, so the "at most one label" rule refuses it, not the order rule. With the order check removed in memory, this case still raises task-form, while a text with a single late label is accepted. The code at .dev/eval-workspaces/exp-find-then-disprove/ftd/arm_a_prompt.py:51 is correct.
F1.2 ac=T2.AC3 at=.dev/eval-workspaces/exp-find-then-disprove/ftd/arm_a_prompt.py:36 anchor=.dev/eval-workspaces/exp-find-then-disprove/ftd/arm_a_prompt.py:36 chk=n,n,n,n family=line-number-final-newline fix=none required: A copy that lacks only its final newline is reported as differing at line 31, although it has 30 lines. It is still refused, and the same counting gives line 31 for an added byte, which the test expects.
```

**What I checked by running:**
- The saved prompt copy and lines 322 to 351 of the live reviewer file both have the planned checksum.
- All 438 tests in the experiment folder pass.

**Two calls were refused by the session's launch-level guard (a hook that limits what this session may do):**
- A read-only `git status` call that named the `.claude` folder, among other commands. I reran the checks without that part, so I did not run a separate check for changes outside the three reviewed files.
- Sending this review to `team-lead` as a message. This reply is therefore the only copy.

| Status | Result |
|---|---|
| DONE | Reviewed task 2 against all ten acceptance criteria. |
| NEXT | The orchestrator takes these lines from this reply; the third test case needs the one-line fix in F1.1. |
