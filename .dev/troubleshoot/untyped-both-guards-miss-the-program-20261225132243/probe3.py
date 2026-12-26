"""Probe 3: unchanged scripts against scratch copies carrying the candidate fix.

Writes only under temp dirs. Reports every command whose exit code differs,
and fails loudly on any refused-today command that the scratch copy allows.
"""
import re
import sys
import tempfile
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

from tests.hooks import test_launch_level_guard as L
from tests.hooks import test_require_orca_worktree_agent as W

OD = Path(__file__).parent
NEW_L = OD / "scratch" / "launch-level-guard.sh"
NEW_W = OD / "scratch" / "require-orca-worktree-agent.sh"
OLD_W = W.HOOK
WORD = re.compile(r"(?<![A-Za-z0-9_.-])orca(?![A-Za-z0-9_-])")


def strings(obj, out):
    if isinstance(obj, str):
        if "orca" in obj:
            out.add(obj)
    elif isinstance(obj, dict):
        for k, v in obj.items():
            strings(k, out)
            strings(v, out)
    elif isinstance(obj, (list, tuple, set)):
        for v in obj:
            strings(v, out)


def variants(cmds):
    out = set(cmds)
    for c in cmds:
        out.add(WORD.sub("orca-ide", c))
        out.add(WORD.sub("orca-ide", c, count=1))
        parts = WORD.split(c)
        if len(parts) > 2:  # swap every occurrence but the first
            out.add(parts[0] + "orca" + "orca-ide".join(parts[1:]))
    return sorted(out)


HB = "orchestration send --from term_1 --type heartbeat --subject alive"
launch = set()
for name in dir(L):
    if name.isupper():
        strings(getattr(L, name), launch)
launch |= {
    'orca-ide orchestration send --body "orca orchestration send"',
    "orca-ide orchestration send --body 'orca orchestration ask'",
    'orca-ide orchestration ask --question "orca orchestration ask"',
    f"orca-ide {HB}", f"orca {HB}", f"orca-ide {HB} --to dispatch:x",
    f'orca {HB} --body "use orca-ide orchestration send"',
    f'orca-ide {HB} --body "use orca-ide orchestration send"',
    f'orca {HB} --body "x"; orca-ide {HB} --body "y"',
    "orca-ide agent launch", "/usr/local/bin/orca-ide agent launch",
    "orca-ide terminal send --text hi", "orca-ide orchestration worker-start --spec x",
    "orca-ide status", "which orca-ide", "ls /opt/orca-ide",
}
wt = set()
for name in dir(W):
    if name.isupper():
        strings(getattr(W, name), wt)
wt.discard(W.BLOCK_MESSAGE)
wt |= {
    "orca worktree create() orca-ide status", "orca worktree create() orca status",
    "orca worktree create --name x () orca-ide status",
    "orca worktree create --name x () orca-ide --agent",
    "orca worktree create --name x () orca-ide --help",
    "orca-ide worktree create() orca status", "orca-ide worktree create () orca-ide status",
    "orca worktree create --name x; orca-ide status", "orca-ide status; orca worktree create --name x",
    "orca-ide worktree create --name x", "/usr/local/bin/orca-ide worktree create --name x",
    "orca-ide worktree create --name x --agent claude --prompt t",
    "case x in a) orca worktree create --name x ;; esac; orca-ide status",
}


def rc_launch(cmd, script, word):
    with tempfile.TemporaryDirectory() as d:
        tmp = Path(d)
        L._bind(tmp, word)
        return L._run(L._bash(cmd), tmp, script=script).returncode


def rc_wt(cmd, script):
    import json, os, subprocess
    with tempfile.TemporaryDirectory() as d:
        env = os.environ.copy()
        env["HOME"] = d
        return subprocess.run([W.BASH, str(script)], input=W._bash(cmd), capture_output=True, env=env, timeout=10).returncode


flips = changes = total = 0
with ThreadPoolExecutor(8) as ex:
    for word in ("worktree", "full-submit"):
        cmds = variants(launch)
        olds = list(ex.map(lambda c: rc_launch(c, L.HOOK, word), cmds))
        news = list(ex.map(lambda c: rc_launch(c, NEW_L, word), cmds))
        for c, o, n in zip(cmds, olds, news):
            total += 1
            if o != n:
                changes += 1
                bad = o == 2 and n != 2
                flips += bad
                print(f"launch[{word}] {'FLIP ' if bad else 'new-refusal '}old={o} new={n} | {c!r}")
    cmds = variants(wt)
    olds = list(ex.map(lambda c: rc_wt(c, OLD_W), cmds))
    news = list(ex.map(lambda c: rc_wt(c, NEW_W), cmds))
    for c, o, n in zip(cmds, olds, news):
        total += 1
        if o != n:
            changes += 1
            bad = o == 2 and n != 2
            flips += bad
            print(f"worktree {'FLIP ' if bad else 'new-refusal '}old={o} new={n} | {c!r}")
print(f"TOTAL compared={total} changed={changes} refused-today-now-allowed={flips}")
sys.exit(1 if flips else 0)
