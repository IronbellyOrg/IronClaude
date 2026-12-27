argv: uv run python /tmp/r1442/impl/t6_secret_items.py
exit code: 0
result: pass
complete: yes
summary: kind=command kept=54 of=54 truncated=no
raw: .dev/evidence/TASK-WF-part01Regen-20261226-235026/t6-secret-hit-items-20261227T024712Z-a713a004.log sha256=a713a00455048bea1045da834ef93d060d4815594e9fe64a7b1b159efae92ce2 bytes=2368 lines=54 redactions=0
@@ raw 1-54 sha256=a713a00455048bea1045da834ef93d060d4815594e9fe64a7b1b159efae92ce2
# Task 6: the five items left out because a file has a secret hit

A file has a secret hit when the secret redactor would change its bytes. The kind is the name of
the redactor pattern that matches in the file. No matched text is given anywhere in this file.
Nothing was packed, moved, edited or cleaned in these items.

## `.dev/tasks/done/TASK-WF-designSpec-20261211-122459`

Tracked files: 69. Files with a hit: 2.

| File | Bytes | Kind of pattern, with the count of matches |
|---|---|---|
| `.dev/tasks/done/TASK-WF-designSpec-20261211-122459/artifacts/baseline-cfb2db6/baseline-collected.txt` | 3442924 | aws-access-key x1, github-token x2, private-key x1 |
| `.dev/tasks/done/TASK-WF-designSpec-20261211-122459/artifacts/baseline-collected.txt` | 3458238 | aws-access-key x1, github-token x2, private-key x1 |

## `.dev/tasks/done/TASK-WF-designSpec-20261211-130756`

Tracked files: 91. Files with a hit: 1.

| File | Bytes | Kind of pattern, with the count of matches |
|---|---|---|
| `.dev/tasks/done/TASK-WF-designSpec-20261211-130756/artifacts/regression-gate.md` | 7884615 | aws-access-key x2, github-token x4, private-key x2 |

## `.dev/tasks/done/TASK-WF-designSpecRev1-20261217-230307`

Tracked files: 304. Files with a hit: 1.

| File | Bytes | Kind of pattern, with the count of matches |
|---|---|---|
| `.dev/tasks/done/TASK-WF-designSpecRev1-20261217-230307/artifacts/t4-gate.log` | 4782455 | aws-access-key x1, github-token x4, private-key x1 |

## `.dev/tasks/done/TASK-WF-issueSummary-20261212-015732`

Tracked files: 30. Files with a hit: 2.

| File | Bytes | Kind of pattern, with the count of matches |
|---|---|---|
| `.dev/tasks/done/TASK-WF-issueSummary-20261212-015732/artifacts/t1-baseline.log` | 4012618 | aws-access-key x1, github-token x2, private-key x1 |
| `.dev/tasks/done/TASK-WF-issueSummary-20261212-015732/artifacts/t5-regression.log` | 4012870 | aws-access-key x1, github-token x2, private-key x1 |

## `.dev/archive/worktree-reports-20261126`

Tracked files: 2835. Files with a hit: 1.

| File | Bytes | Kind of pattern, with the count of matches |
|---|---|---|
| `.dev/archive/worktree-reports-20261126/launch-gate-flip/.dev/launch-level-observations/flip-review.md` | 22536 | sk-key x1 |

## Totals over the five items

- aws-access-key: 7 matches
- github-token: 16 matches
- private-key: 7 matches
- sk-key: 1 matches
