09e50d65707f5c369e420f886ea8bb37c91ee397 tree=f2a487d9baf8e0c836279969674696efae3b7a5f
Two findings can block; the other ten or so checks on the task hold. I did not run any tests or code, so both failure paths come from reading the source.

**Earlier blocking findings:** none (first review).

**Acceptance criteria**

| AC | Mark | Citation |
|---|---|---|
| T1.AC1 | unmet (F1.1) | `.dev/eval-workspaces/exp-find-then-disprove/ftd/pilot.py:99` |
| T1.AC2 | met | `.dev/eval-workspaces/exp-find-then-disprove/ftd/pilot.py:85`, `:125-126` |
| T1.AC3 | met | `.dev/eval-workspaces/exp-find-then-disprove/ftd/pilot.py:49`, `:105-106`; `ftd/run.py:45-46` |
| T1.AC4 | met | `.dev/eval-workspaces/exp-find-then-disprove/ftd/pilot.py:52-53`, `:123` |
| T1.AC5 | met | `.dev/eval-workspaces/exp-find-then-disprove/ftd/run.py:59-60`; `ftd/pilot.py:104` |
| T1.AC6 | met | `.dev/eval-workspaces/exp-find-then-disprove/ftd/pilot.py:92-94`, `:133`; `tests/test_pilot.py:138-142` |
| T1.AC7 | met | `.dev/eval-workspaces/exp-find-then-disprove/ftd/pilot.py:137-139` |
| T1.AC8 | met | `.dev/eval-workspaces/exp-find-then-disprove/tests/test_pilot.py:154-160` |
| T1.AC9 | met | `.dev/eval-workspaces/exp-find-then-disprove/ftd/run.py:63-79`; `ftd/pilot.py:107`, `:142-144` |
| T1.AC10 | met | `.dev/eval-workspaces/exp-find-then-disprove/ftd/pilot.py:124`, `:159-171` |
| T1.AC11 | met | `.dev/tasks/to-do/TASK-WF-part10C3Pilot-20261227-221332/artifacts/t1-green.md:8` |
| T1.AC12 | met | `.dev/tasks/to-do/TASK-WF-part10C3Pilot-20261227-221332/artifacts/t1-red.md:18`; `artifacts/t1-green.md:8` |

**Findings**

F1.1 sev=blocking trigger=B1 ac=T1.AC1 at=.dev/eval-workspaces/exp-find-then-disprove/ftd/pilot.py:99 anchor="makes 8 calls when the disprove step ran" chk=y,n,n,n family=spare-case-trigger fix=Decide from whether a disprove call was actually made (for example, its `disprove-1` run folder exists, or the step is returned by the row function), not from the row's listed calls. Add a test where the disprove call fails for an outside fault and the spare case does not run. covers="makes 8 calls when the disprove step ran and at most 11 when it did not" first=A1 origin=new: `disproved()` only looks at `row["calls"]`, the calls a row lists. When the disprove call fails for a fault outside the review itself (connection error, rate limit, repeated reply identifier), `rows.split_calls` (`ftd/rows.py:83-85`) removes that call from the list. The pilot then thinks no disprove step ran and runs the spare case, making up to 3 extra calls.

F1.2 sev=blocking trigger=B4 ac=scope at=.dev/eval-workspaces/exp-find-then-disprove/ftd/pilot.py:137 anchor="A row or call that fails for another reason is kept; the report is written with `usable first=A1 origin=new: false` and names the reason" chk=n,n,n,y family=first-call-failure-stops fix=Apply the two-identifier stop only when the first review also got a reply, as is already done for the second one (check `first["status"]` too). Add a test where call 1 fails with a connection error. covers=plan decision P6: If the first review of the clean case fails for another reason (connection error, rate limit, time limit with no identifier), its identifier reads as missing. A successful repeat then triggers "the identical prompt did not get two reply identifiers". The pilot stops with no report, and running the same study name again reads the same saved failure and stops again. The same failure on the second review is deliberately left to the report (`pilot.py:136-137`).

F1.3 sev=minor trigger=none ac=scope at=.dev/eval-workspaces/exp-find-then-disprove/tests/test_pilot.py:109 anchor="The one model name the code and its tests may hold is `glm54`" chk=n,n,n,n family=model-spelling-in-test fix=None required. The coordinator may want to confirm that split-up spellings are acceptable first=A1 origin=new: Medium: the test builds two other spellings of the same refused model from string pieces, which keeps them out of the existing model-name text scan. I did not count this as breaking the constraint, because it names no second model and the spellings are what test the "any spelling" refusal.

Files are under `/home/coder/workspaces/worktrees/IronClaude/issue-1671/`.

I did not rerun the tests or open the raw test logs behind the two run records. The pilot report is Task 2, so I did not review it.
