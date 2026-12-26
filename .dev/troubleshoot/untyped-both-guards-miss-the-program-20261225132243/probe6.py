"""Probe 6: the rows named by the self-review (findings 1 and 2).

Unchanged repo scripts (old) against the scratch copies carrying the chosen fix (new),
plus a deliberately wrong copy (slip: last name wins) to show the new row catches it.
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
GOOD = '[ "$b" = orca ] && LL_PN=orca'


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


SEND = "orchestration send --from term_1 --type heartbeat --subject alive"
LAUNCH = [
    'orca-ide orchestration send --body "orca orchestration send" --subject "orca-ide orchestration send"',
    'orca orchestration send --body "orca-ide orchestration send" --subject "orca orchestration send"',
    f"orca {SEND}; orca-ide {SEND}",
    f"orca-ide {SEND}; orca {SEND}",
    f"orca {SEND} --to dispatch:x; orca-ide {SEND}",
    f"orca-ide {SEND} --to dispatch:x; orca {SEND}",
    "git commit -m x; orca-ide agent launch",
]
WT = [
    "orca worktree create() orca-ide status",
    "orca worktree create() orca-ide status --agent",
    "orca worktree create() orca-ide status --help",
]
text = NEW_L.read_text()
assert text.count(GOOD) == 1
with tempfile.TemporaryDirectory() as sd:
    slip = Path(sd) / "launch-level-guard.sh"
    slip.write_text(text.replace(GOOD, "LL_PN=$b"))
    for c in LAUNCH:
        print(f"launch old={rc_launch(c, L.HOOK)} new={rc_launch(c, NEW_L)} slip={rc_launch(c, slip)} | {c!r}")
for c in WT:
    print(f"worktree old={rc_wt(c, W.HOOK)} new={rc_wt(c, NEW_W)} | {c!r}")
