argv: uv run ruff check .dev/eval-workspaces/exp-cost-recording/
exit code: 1
result: fail
complete: yes
summary: kind=lint kept=28 of=28 truncated=no
raw: .dev/evidence/TASK-WF-plan01SessionRea-20261226-145800/t5-lint-1-20261226T154547Z-34898cfc.log sha256=34898cfc846b56276d08d39d116bd83a4ce3c234917a065511358ce340dc7381 bytes=699 lines=28 redactions=0
@@ raw 1-28 sha256=34898cfc846b56276d08d39d116bd83a4ce3c234917a065511358ce340dc7381
I001 [*] Import block is un-sorted or un-formatted
  --> .dev/eval-workspaces/exp-cost-recording/tests/test_helpers.py:3:1
   |
 1 |   """Helper files at any depth, helper links and one row per helper call (Task 5)."""
 2 |
 3 | / import importlib.util
 4 | | from pathlib import Path
 5 | |
 6 | | import pytest
 7 | |
 8 | | import builders as b
 9 | | from expcost import sessions
   | |____________________________^
10 |
11 |   SCHEMA = Path(__file__).resolve().parents[2] / "exp-finding-followups" / "schema.py"
   |
help: Organize imports
  |
5 |
  - import pytest
  -
6 | import builders as b
7 + import pytest
8 | from expcost import sessions
  |

Found 1 error.
[*] 1 fixable with `--fix`.
