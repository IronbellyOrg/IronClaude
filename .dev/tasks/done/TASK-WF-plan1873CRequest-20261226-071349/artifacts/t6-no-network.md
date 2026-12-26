# Task 6: no network import, one place that starts a process

Searched: the folder's ftd/ directory and its top-level .py files (check_cases.py prepare_cases.py ). An empty block means no hit.

Search 1: `grep -n -E '^[[:space:]]*(import|from)[[:space:]]+(socket|urllib|requests|http)([^A-Za-z0-9_]|$)' .dev/eval-workspaces/exp-find-then-disprove/ftd/*.py .dev/eval-workspaces/exp-find-then-disprove/*.py` (exit code 1 means no line matched)

```
```

Exit code: 1.

Search 2: `grep -n -E '^[[:space:]]*(import|from)[[:space:]]+subprocess([^A-Za-z0-9_]|$)' .dev/eval-workspaces/exp-find-then-disprove/ftd/*.py .dev/eval-workspaces/exp-find-then-disprove/*.py`

```
.dev/eval-workspaces/exp-find-then-disprove/ftd/candidates.py:10:import subprocess
```

Exit code: 0.
