Task 4 spec review: 12 of the 13 acceptance criteria are met, T4.AC10 (the test with a 100,000-bracket line) is unmet, and there are 4 findings. This was the first review, so there are no earlier findings to mark. A launch-level guard hook blocked my `SendMessage` to `team-lead`, so the result is only here.

**Acceptance criteria**

T4.AC1 met /home/coder/workspaces/worktrees/IronClaude/issue-1671/.dev/eval-workspaces/exp-find-then-disprove/tests/test_draw.py:44-59
T4.AC2 met /home/coder/workspaces/worktrees/IronClaude/issue-1671/.dev/eval-workspaces/exp-find-then-disprove/tests/test_draw.py:62-69
T4.AC3 met /home/coder/workspaces/worktrees/IronClaude/issue-1671/.dev/eval-workspaces/exp-find-then-disprove/tests/test_draw.py:72-81
T4.AC4 met /home/coder/workspaces/worktrees/IronClaude/issue-1671/.dev/eval-workspaces/exp-find-then-disprove/tests/test_draw.py:84-91
T4.AC5 met /home/coder/workspaces/worktrees/IronClaude/issue-1671/.dev/eval-workspaces/exp-find-then-disprove/tests/test_draw.py:94-97
T4.AC6 met /home/coder/workspaces/worktrees/IronClaude/issue-1671/.dev/eval-workspaces/exp-find-then-disprove/tests/test_draw.py:100-130
T4.AC7 met /home/coder/workspaces/worktrees/IronClaude/issue-1671/.dev/eval-workspaces/exp-find-then-disprove/tests/test_draw.py:133-151
T4.AC8 met /home/coder/workspaces/worktrees/IronClaude/issue-1671/.dev/eval-workspaces/exp-find-then-disprove/tests/test_prepare_cases_command.py:74-82, :98-103, :113-136
T4.AC9 met /home/coder/workspaces/worktrees/IronClaude/issue-1671/.dev/eval-workspaces/exp-find-then-disprove/tests/test_prepare_cases_command.py:85-95
T4.AC10 unmet /home/coder/workspaces/worktrees/IronClaude/issue-1671/.dev/eval-workspaces/exp-find-then-disprove/tests/test_prepare_cases_command.py:106-141 (F4.1, F4.2)
T4.AC11 met /home/coder/workspaces/worktrees/IronClaude/issue-1671/.dev/eval-workspaces/exp-find-then-disprove/tests/test_draw.py:154-157
T4.AC12 met /home/coder/workspaces/worktrees/IronClaude/issue-1671/.dev/eval-workspaces/exp-find-then-disprove/prepare_cases.py:37-46
T4.AC13 met /home/coder/workspaces/worktrees/IronClaude/issue-1671/.dev/tasks/to-do/TASK-WF-plan1873CRequest-20261226-071349/artifacts/t4-red.md:2, /home/coder/workspaces/worktrees/IronClaude/issue-1671/.dev/tasks/to-do/TASK-WF-plan1873CRequest-20261226-071349/artifacts/t4-green.md:2

**Findings**

F4.1 ac=T4.AC10 at=/home/coder/workspaces/worktrees/IronClaude/issue-1671/.dev/eval-workspaces/exp-find-then-disprove/tests/test_prepare_cases_command.py:119 anchor="a candidate file and a rejections file whose second line is 100,000 opening square brackets" chk=y,n,n,n family=bracket-line fix=make brackets() insert the bracket line as line 2 (split the text on newline, lines.insert(1, "[" * 100_000), write it back) covers="a candidate file and a rejections file whose second line is 100,000 opening square brackets": the candidate-file row appends the bracket line after 40 records, so it is line 41, not line 2. Only the rejections-file row has it on line 2.

F4.2 ac=T4.AC10 at=/home/coder/workspaces/worktrees/IronClaude/issue-1671/.dev/eval-workspaces/exp-find-then-disprove/tests/test_prepare_cases_command.py:107 anchor=/home/coder/workspaces/worktrees/IronClaude/issue-1671/.dev/eval-workspaces/exp-find-then-disprove/tests/test_prepare_cases_command.py:125 chk=n,y,n,n family=bracket-line fix=the F4.1 fix makes the sentence true: the helper's description says "a second line of 100,000 opening square brackets", but line 125 saves 40 candidate records first.

F4.3 ac=scope at=/home/coder/workspaces/worktrees/IronClaude/issue-1671/.dev/eval-workspaces/exp-find-then-disprove/prepare_cases.py:39 anchor="2: wrong usage, a seed that is not an integer, or an input that cannot be read" chk=n,n,n,y family=empty-path fix=use "if options.rejections is not None else []" and add one exit-2 test row with --rejections "" covers="2: wrong usage, a seed that is not an integer, or an input that cannot be read": an empty --rejections value (for example from an unset shell variable) is treated as no rejections. I ran it: exit 0, "slots 33 packages-with-two-slots 0 spare 36 rejected 0", output file written. In a later real draw this would silently put rejected candidates back.

F4.4 ac=scope at=/home/coder/workspaces/worktrees/IronClaude/issue-1671/.dev/eval-workspaces/exp-find-then-disprove/ftd/draw.py:77 anchor=/home/coder/workspaces/worktrees/IronClaude/issue-1671/.dev/eval-workspaces/exp-find-then-disprove/ftd/draw.py:77 chk=n,n,n,n family=key-override fix=return {**fields, **draw, "note": note} (the file writer fixes the key order anyway): the candidate format keeps unknown keys, so a candidate record with an extra key named seed, id, use, kind, batch or safety would overwrite the drawn value. The candidate file is written by the program, so this is unlikely.

**What I checked**

- The 4 current files hash the same as the reviewed snapshot (d0ae108a3).
- I ran the folder's tests myself: 385 passed.
- The empty `--rejections` run used the saved candidate list with test seed 11 (not a real draw seed) and wrote to a temporary folder, which I deleted.
- Not checked: the raw test logs behind the two saved summaries, and whether the tests were written before the code beyond what the saved failing run shows.

| Status | Result |
|---|---|
| DONE | Reviewed Task 4 against all 13 criteria and reported 4 findings. |
| NEXT | The orchestrator computes the verdict from the four yes/no answers per finding. |
