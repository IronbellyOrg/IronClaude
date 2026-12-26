"""Read-only probe 2: worktree guard, state-reset cases (today's script)."""
import tempfile
from pathlib import Path

from tests.hooks import test_require_orca_worktree_agent as wt

CASES = [
    "orca worktree create() orca-ide status",
    "orca worktree create() orca status",
    "orca worktree create --name x() orca-ide status",
    "orca-ide worktree create() orca status",
    "orca worktree create --name x; orca-ide status",
    "orca-ide status; orca worktree create --name x",
]
for c in CASES:
    with tempfile.TemporaryDirectory() as d:
        r = wt._run(wt._bash(c), Path(d)) if wt._run.__code__.co_argcount > 1 else wt._run(wt._bash(c))
    print(f"rc={r.returncode} {'REFUSE' if r.returncode == 2 else 'ALLOW'} | {c}")
