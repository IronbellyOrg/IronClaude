83ce48ba58114faf07a9e17b0467d01c69280320 tree=none
T3.AC1 met .dev/eval-workspaces/exp-proof-checks/hook_replay/cases.json:2-37
T3.AC2 unmet (F1.1, F1.2) .dev/eval-workspaces/exp-proof-checks/hook_replay/PLAN.md:29-48
T3.AC3 met .dev/eval-workspaces/exp-proof-checks/results/hook_replay.pilot.jsonl:1-7
T3.AC4 met .dev/eval-workspaces/exp-proof-checks/tests/test_hook_cases.py:62-70
F1.1 sev=blocking trigger=B2 ac=T3.AC2 at=.dev/eval-workspaces/exp-proof-checks/hook_replay/PLAN.md:31 anchor=.dev/tasks/to-do/TASK-WF-hookCommands-20261227-134621/TASK-WF-hookCommands-20261227-134621.md:63 chk=y,y,n,n family=looks-false-inverted fix=flip the column, share 9 of 14 first=A1 origin=unknown: the looks-false column and share are backwards.
F1.2 sev=blocking trigger=B2 ac=T3.AC2 at=.dev/eval-workspaces/exp-proof-checks/hook_replay/PLAN.md:43 anchor=.dev/eval-workspaces/exp-proof-checks/results/hook_replay.pilot.jsonl:3 chk=n,y,n,n family=wrong-flag-reason fix=name the real refusal reason first=A1 origin=unknown: the reason given for the cd-and-head push is wrong.
