start=18324323f378a9f01b40fbf05d944ca6952d3068 tree=1be55ab18ac2b2d852938b1c2a8c533e691b9d25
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
F1.1 sev=blocking trigger=B1 ac=T2.AC8 at=.dev/eval-workspaces/exp-find-then-disprove/tests/test_arm_a_prompt.py:147 anchor="one with `Constraints:` after the criteria label" chk=y,n,n,n family=order-check-untested fix=build the third case from a text whose only constraints label stands after the criteria label, for example TASK.replace("Constraints:\n", "") + "Constraints:\n- y\n" covers="one with `Constraints:` after the criteria label" first=A1 origin=new: The third case adds a second constraints label to a text that already has one before the criteria label, so the "at most one label" rule refuses it, not the order rule. With the order check removed in memory, this case still raises task-form, while a text with a single late label is accepted. The code at .dev/eval-workspaces/exp-find-then-disprove/ftd/arm_a_prompt.py:51 is correct.
F1.2 sev=minor trigger=none ac=T2.AC3 at=.dev/eval-workspaces/exp-find-then-disprove/ftd/arm_a_prompt.py:36 anchor=.dev/eval-workspaces/exp-find-then-disprove/ftd/arm_a_prompt.py:36 chk=n,n,n,n family=line-number-final-newline fix=none required first=A1 origin=new: A copy that lacks only its final newline is reported as differing at line 31, although it has 30 lines. It is still refused, and the same counting gives line 31 for an added byte, which the test expects.
