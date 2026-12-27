argv: uv run ruff check .dev/eval-workspaces/exp-proof-checks --no-force-exclude
exit code: 1
result: fail
complete: yes
summary: kind=command kept=51 of=51 truncated=no
raw: .dev/evidence/TASK-WF-hookReplay-20261227-130634/final-ruff-20261227T131447Z-773ef77b.log sha256=773ef77b86bffb8ce1a15ac2906c8cd4c305fe0e50fa1b944dec2c30522dc7a6 bytes=1980 lines=51 redactions=0
@@ raw 1-51 sha256=773ef77b86bffb8ce1a15ac2906c8cd4c305fe0e50fa1b944dec2c30522dc7a6
I001 [*] Import block is un-sorted or un-formatted
  --> .dev/eval-workspaces/exp-proof-checks/tests/test_hook_replay.py:3:1
   |
 1 |   """Check 4: the hook replay. The check module is imported inside each test (see test_proof)."""
 2 |
 3 | / import ast
 4 | | import json
 5 | | import subprocess
 6 | |
 7 | | import pytest
 8 | |
 9 | | import common
   | |_____________^
10 |
11 |   GUARD = "src/superclaude/hooks/scripts/launch-level-guard.sh"
   |
help: Organize imports
  |
6 |
  - import pytest
  -
7 | import common
8 + import pytest
9 |
  |

E731 Do not assign a `lambda` expression, use a `def`
  --> .dev/eval-workspaces/exp-proof-checks/tests/test_hook_replay.py:86:5
   |
84 |   def test_the_current_hooks_change_nothing_outside_the_box(check, box, tmp_path, monkeypatch):
85 |       monkeypatch.setenv("HOME", str(tmp_path))
86 | /     status = lambda: subprocess.run(["git", "-C", str(common.REPO), "status", "--porcelain"],
87 | |                                     capture_output=True, text=True, env=common.git_env(), check=True).stdout
   | |____________________________________________________________________________________________________________^
88 |       before = status()
89 |       for hook in check.RULE["hooks"]:
   |
help: Rewrite `status` as a `def`
   |
85 |     monkeypatch.setenv("HOME", str(tmp_path))
   -     status = lambda: subprocess.run(["git", "-C", str(common.REPO), "status", "--porcelain"],
   -                                     capture_output=True, text=True, env=common.git_env(), check=True).stdout
86 +     def status():
87 +         return subprocess.run(["git", "-C", str(common.REPO), "status", "--porcelain"],
88 +                                         capture_output=True, text=True, env=common.git_env(), check=True).stdout
89 |     before = status()
   |
note: This is an unsafe fix and may change runtime behavior

Found 2 errors.
[*] 1 fixable with `--fix` (1 unsafe fix available with `--fix --unsafe-fixes`).
