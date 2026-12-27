argv: uv run ruff check --no-cache .dev/eval-workspaces/exp-subtract-first
exit code: 1
result: fail
complete: yes
summary: kind=lint kept=28 of=28 truncated=no
raw: .dev/evidence/TASK-WF-buildPart04OfThe-20261226-120737/t2-lint-1-20261226T222521Z-edef5985.log sha256=edef598571ff17ef907c1b3f7c54bb3fec443fdd207d10de52323997d357b5c3 bytes=846 lines=28 redactions=0
@@ raw 1-28 sha256=edef598571ff17ef907c1b3f7c54bb3fec443fdd207d10de52323997d357b5c3
I001 [*] Import block is un-sorted or un-formatted
  --> .dev/eval-workspaces/exp-subtract-first/tests/test_sides.py:3:1
   |
 1 |   """Tests of sides.py and of the commands run and trial. No test starts a model: every call is a stand-in."""
 2 |
 3 | / import copy
 4 | | import json
 5 | | import re
 6 | |
 7 | | import cases as past
 8 | | import pytest
 9 | | import run
10 | | import score
11 | | import sides
12 | | from superclaude.cli.review.decide.eval.runner_env import InputGuard
   | |____________________________________________________________________^
13 |
14 |   NAMES = ("helper", "adviser_a", "adviser_b", "executor", "fixer", "reviewer", "judge")
   |
help: Organize imports
   |
11 | import sides
12 +
13 | from superclaude.cli.review.decide.eval.runner_env import InputGuard
   |

Found 1 error.
[*] 1 fixable with `--fix`.
