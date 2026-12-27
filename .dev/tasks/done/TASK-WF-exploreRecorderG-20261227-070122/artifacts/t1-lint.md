argv: uv run ruff check --line-length 120 .dev/eval-workspaces/exp-cost-recording/expcost/explore.py .dev/eval-workspaces/exp-cost-recording/tests/test_explore.py
exit code: 1
result: fail
complete: yes
summary: kind=lint kept=26 of=26 truncated=no
raw: .dev/evidence/TASK-WF-exploreRecorderG-20261227-070122/t1-lint-20261227T071400Z-d20798ba.log sha256=d20798ba87612bd11c5b24ca9601cc9e7129eaff923147d7ad07f5a268b3187a bytes=635 lines=26 redactions=0
@@ raw 1-26 sha256=d20798ba87612bd11c5b24ca9601cc9e7129eaff923147d7ad07f5a268b3187a
I001 [*] Import block is un-sorted or un-formatted
  --> .dev/eval-workspaces/exp-cost-recording/tests/test_explore.py:3:1
   |
 1 |   """The comparison of a session's reply sums with its running total (issue 1666, part 02)."""
 2 |
 3 | / import json
 4 | | import subprocess
 5 | | import sys
 6 | | from pathlib import Path
 7 | |
 8 | | import builders as b
 9 | |
10 | | from expcost import explore
   | |___________________________^
11 |
12 |   ROOT = Path(__file__).resolve().parents[1]
   |
help: Organize imports
  |
8 | import builders as b
  -
9 | from expcost import explore
  |

Found 1 error.
[*] 1 fixable with `--fix`.
