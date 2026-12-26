2a0e252b6376ed97b535ff934e12c0d8b8039409
A1 r1-1 F1.1 minor .dev/eval-workspaces/exp-cost-recording/expcost/record.py:278 ac=scope n,n,n,n Two reviews started by one reply are numbered in the order of their helper ids, not in the order of the calls; the instant rule gives both calls the same instant, so the order among them is arbitrary but stable.
A1 r1-1 F1.2 note .dev/eval-workspaces/exp-cost-recording/expcost/record.py:285 ac=scope n,n,n,n A review row placed inside a task also carries that task's round number; the plan names only task_id and review for this row.
A1 r1-1 F1.3 note .dev/eval-workspaces/exp-cost-recording/expcost/record.py:164 ac=scope n,n,n,n A row with no events gets work_s as the whole number 0 instead of 0.0; the values are equal.
