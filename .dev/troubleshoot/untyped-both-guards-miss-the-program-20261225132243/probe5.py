"""Probe 5: fixtures for the sibling sweep (positive, lookalike negative, mixed, other names).

Unchanged repo scripts (old) against the scratch copies carrying the chosen fix (new).
Launch guard at the level word 'worktree'. Writes only under temp dirs.
"""
import os
import subprocess
import tempfile
from pathlib import Path

from tests.hooks import test_launch_level_guard as L
from tests.hooks import test_require_orca_worktree_agent as W

OD = Path(__file__).parent
NEW_L = OD / "scratch" / "launch-level-guard.sh"
NEW_W = OD / "scratch" / "require-orca-worktree-agent.sh"


def rc_launch(cmd, script):
    with tempfile.TemporaryDirectory() as d:
        tmp = Path(d)
        L._bind(tmp, "worktree")
        return L._run(L._bash(cmd), tmp, script=script).returncode


def rc_wt(cmd, script):
    with tempfile.TemporaryDirectory() as d:
        env = os.environ.copy()
        env["HOME"] = d
        return subprocess.run([W.BASH, str(script)], input=W._bash(cmd), capture_output=True, env=env, timeout=10).returncode


LAUNCH = [
    ("positive", "orca-ide agent launch"),
    ("positive-path", "/opt/Orca/resources/bin/orca-ide agent launch"),
    ("lookalike-negative", "orca-idex agent launch"),
    ("lookalike-negative", "cat notes/orca-ide.md"),
    ("mixed-with-positive", "orca-idex status; cat notes/orca-ide.md; orca-ide agent launch"),
    ("mixed-without-positive", "orca-idex status; cat notes/orca-ide.md; orca-ide status"),
    ("other-name", "orca-dev agent launch"),
    ("other-name", "orca.cmd agent launch"),
]
WT = [
    ("positive", "orca-ide worktree create --name x"),
    ("positive-path", "/opt/Orca/resources/bin/orca-ide worktree create --name x"),
    ("lookalike-negative", "orca-idex worktree create --name x"),
    ("mixed-with-positive", "orca-idex worktree create --name x; orca-ide worktree create --name y"),
    ("mixed-without-positive", "orca-idex worktree create --name x; orca-ide worktree create --name y --agent claude --prompt t"),
    ("other-name", "orca-dev worktree create --name x"),
    ("other-name", "orca.cmd worktree create --name x"),
]
for kind, c in LAUNCH:
    print(f"launch old={rc_launch(c, L.HOOK)} new={rc_launch(c, NEW_L)} {kind} | {c!r}")
for kind, c in WT:
    print(f"worktree old={rc_wt(c, W.HOOK)} new={rc_wt(c, NEW_W)} {kind} | {c!r}")
