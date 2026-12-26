"""Probe 4: what probe 3 left out.

(a) launch guard at the level 'full' and with no launch record at all;
(b) the worktree guard rows the debate advocates raised (printed old and new).
Unchanged scripts against the scratch copies. Writes only under temp dirs.
"""
import os
import re
import subprocess
import sys
import tempfile
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

from tests.hooks import test_launch_level_guard as L
from tests.hooks import test_require_orca_worktree_agent as W

OD = Path(__file__).parent
NEW_L = OD / "scratch" / "launch-level-guard.sh"
NEW_W = OD / "scratch" / "require-orca-worktree-agent.sh"
WORD = re.compile(r"(?<![A-Za-z0-9_.-])orca(?![A-Za-z0-9_-])")
src = (OD / "probe3.py").read_text()
# reuse probe 3's corpus definitions without running its comparison
ns = {"__file__": str(OD / "probe3.py")}
exec(src.split("\ndef rc_launch")[0], ns)
launch, variants = ns["launch"], ns["variants"]


def rc_launch(cmd, script, word):
    with tempfile.TemporaryDirectory() as d:
        tmp = Path(d)
        if word:
            L._bind(tmp, word)
        return L._run(L._bash(cmd), tmp, script=script).returncode


def rc_wt(cmd, script):
    with tempfile.TemporaryDirectory() as d:
        env = os.environ.copy()
        env["HOME"] = d
        return subprocess.run([W.BASH, str(script)], input=W._bash(cmd), capture_output=True, env=env, timeout=10).returncode


ROWS = [
    "orca-ide worktree create() orca status",                 # N-1
    "orca status() orca-ide worktree create --name x",        # N-2
    "orca status () orca-ide worktree create --name x",       # N-2 with a space
    "orca-ide status() orca-ide worktree create --name x",    # same shape, second name twice
    "orca worktree create() orca-ide status",                 # must stay refused
    "orca-ide worktree create --name x",                      # the gap itself
    "orca-idex worktree create --name x",                     # lookalike stays allowed
    "ORCA-IDE worktree create --name x",                      # other spelling, out of scope
]
flips = changes = total = 0
with ThreadPoolExecutor(8) as ex:
    for word in ("full", ""):
        cmds = variants(launch)
        olds = list(ex.map(lambda c: rc_launch(c, L.HOOK, word), cmds))
        news = list(ex.map(lambda c: rc_launch(c, NEW_L, word), cmds))
        ch = fl = 0
        for c, o, n in zip(cmds, olds, news):
            total += 1
            ch += o != n
            fl += o == 2 and n != 2
        changes += ch
        flips += fl
        print(f"launch[{word or 'no-record'}] compared={len(cmds)} changed={ch} refused-today-now-allowed={fl}")
    for c in ROWS:
        o, n = rc_wt(c, W.HOOK), rc_wt(c, NEW_W)
        total += 1
        changes += o != n
        flips += o == 2 and n != 2
        print(f"worktree old={o} new={n} | {c!r}")
print(f"TOTAL compared={total} changed={changes} refused-today-now-allowed={flips}")
sys.exit(1 if flips else 0)
