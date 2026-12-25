"""Read-only probe: run both real guard scripts on the commands issue 1853 names.

Run from the repo root: uv run python <this file>. It writes only under a temp dir.
"""

import tempfile
from pathlib import Path

from tests.hooks import test_launch_level_guard as L
from tests.hooks import test_require_orca_worktree_agent as W

HB = "orchestration send --from term_1 --type heartbeat --subject alive"
LAUNCH_CASES = [
    'orca-ide orchestration send --body "orca orchestration send"',
    'orca orchestration send --body "orca orchestration send"',
    "orca-ide orchestration send --body 'orca orchestration ask'",
    'orca-ide orchestration ask --question "orca orchestration ask"',
    f"orca-ide {HB}",
    f"orca {HB}",
    f"orca-ide {HB} --to dispatch:x",
    f"orca {HB} --to dispatch:x",
    f'orca {HB} --body "use orca-ide orchestration send"',
    f'orca-ide {HB} --body "use orca-ide orchestration send"',
    "orca-ide agent launch",
    "orca agent launch",
    "/usr/local/bin/orca-ide agent launch",
    "orca-ide terminal send --text hi",
    "orca-ide orchestration worker-start --spec x",
    "orca-ide status",
    "orca status",
]
WORKTREE_CASES = [
    "orca worktree create --name x",
    "orca-ide worktree create --name x",
    "/usr/local/bin/orca-ide worktree create --name x",
    "orca-ide worktree create --name x --agent claude --prompt t",
]

print("launch guard (session bound at level worktree)")
for command in LAUNCH_CASES:
    with tempfile.TemporaryDirectory() as d:
        tmp = Path(d)
        L._bind(tmp, "worktree")
        r = L._run(L._bash(command), tmp)
        first = r.stderr.decode().splitlines()[:1]
        print(f"rc={r.returncode} {'ALLOW ' if r.returncode == 0 else 'REFUSE'} | {command} | {first}")

print("worktree guard")
for command in WORKTREE_CASES:
    with tempfile.TemporaryDirectory() as d:
        r = W._run(W._bash(command), Path(d))
        print(f"rc={r.returncode} {'ALLOW ' if r.returncode == 0 else 'REFUSE'} | {command}")
