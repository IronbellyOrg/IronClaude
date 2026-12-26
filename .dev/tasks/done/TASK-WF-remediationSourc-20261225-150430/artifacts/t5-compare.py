"""Old against new: does any command refused before the change pass after it?

Run from the repository root: uv run python <this file>
The unchanged copies of both guard scripts come from the merge base with
origin/integration (git show into a temporary folder). Both the old and the new
script are run over every command string of the four test files that holds the
program word, as written and with the word swapped to the second name (bare and
at the end of a path; every word, only the first, every word but the first).
The launch guard is run for a bound worker and for a session with no record;
the worktree guard needs no record. Writes only under temporary folders.
Exit code 1 when a command refused before is allowed now.
"""

import os
import re
import subprocess
import sys
import tempfile
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

ROOT = Path(
    subprocess.run(
        ["git", "rev-parse", "--show-toplevel"],
        capture_output=True,
        text=True,
        check=True,
    ).stdout.strip()
)
sys.path.insert(0, str(ROOT))

from tests.hooks import test_launch_level_guard as lg  # noqa: E402
from tests.hooks import test_launch_level_guard_worker as lw  # noqa: E402
from tests.hooks import test_require_orca_worktree_agent as wt  # noqa: E402
from tests.skills import test_issue_orca_worktree as iw  # noqa: E402

LAUNCH = "src/superclaude/hooks/scripts/launch-level-guard.sh"
WORKTREE = "src/superclaude/hooks/scripts/require-orca-worktree-agent.sh"
WORD = re.compile(r"(?<![\w.-])(/[\w./-]*/)?orca(?![\w.-])")
NAMES = ("orca-ide", "/opt/Orca/resources/bin/orca-ide")


def git(*args: str) -> str:
    return subprocess.run(
        ["git", *args], capture_output=True, text=True, check=True, cwd=ROOT
    ).stdout


def strings(obj, out: set, depth: int = 0) -> None:
    if isinstance(obj, str):
        if "orca" in obj:
            out.add(obj)
    elif isinstance(obj, dict) and depth < 8:
        for key, value in obj.items():
            strings(key, out, depth + 1)
            strings(value, out, depth + 1)
    elif isinstance(obj, (list, tuple, set, frozenset)) and depth < 8:
        for value in obj:
            strings(value, out, depth + 1)


def corpus() -> list[str]:
    out: set = set()
    for module in (lg, lw, wt, iw):
        for name, value in vars(module).items():
            if name.isupper() or name.startswith("_") and name[1:].isupper():
                strings(value, out)
            for mark in getattr(value, "pytestmark", []):
                if mark.name == "parametrize":
                    strings(list(mark.args[1]), out)
    out.discard(wt.BLOCK_MESSAGE)
    send = "orchestration send --from term_1 --type heartbeat --subject alive"
    out |= {  # rows the tests assert inside a function body, and the known gaps
        'orca-ide orchestration send --body "orca orchestration send"',
        "orca-ide orchestration send --body 'orca orchestration ask'",
        'orca-ide orchestration ask --question "orca orchestration ask"',
        f'orca {send} --body "x"; orca-ide {send} --body "y"',
        f'orca-ide {send} --body "x"; orca {send} --body "y"',
        f'orca {send} --body "use orca-ide orchestration send"',
        f"orca {send}",
        f"orca {send} --to dispatch:x",
        "orca agent launch",
        "orca terminal send --text hi",
        "orca orchestration worker-start --spec x",
        "orca status",
        "which orca",
        "orca worktree create() orca-ide status",
        "orca worktree create() orca status",
        "orca-ide worktree create() orca status",
        "orca status() orca-ide worktree create --name x",
        "orca status () orca-ide worktree create --name x",
        "orca-ide status() orca-ide worktree create --name x",
        "orca worktree create() orca-ide status --agent",
        "orca worktree create() orca-ide status --help",
        "orca worktree create --name x; orca-ide status",
        "orca-ide status; orca worktree create --name x",
        "case x in a) orca worktree create --name x ;; esac; orca-ide status",
    }
    return sorted(out)


def variants(commands: list[str]) -> list[str]:
    out = set(commands)
    for command in commands:
        for name in NAMES:

            def swap(m, name=name):
                return name if "/" in name else (m.group(1) or "") + name

            out.add(WORD.sub(swap, command))
            out.add(WORD.sub(swap, command, count=1))
            hits = list(WORD.finditer(command))
            if len(hits) > 1:  # every word but the first
                cut = hits[0].end()
                out.add(command[:cut] + WORD.sub(swap, command[cut:]))
    return sorted(out)


def rc_launch(command: str, script: Path, bound: bool) -> int:
    with tempfile.TemporaryDirectory() as folder:
        tmp = Path(folder)
        if bound:
            lg._bind(tmp, *lg.LEVEL_FILES["W"])
        try:
            return lg._run(lg._bash(command), tmp, script=script).returncode
        except subprocess.TimeoutExpired:
            return -1


def rc_worktree(command: str, script: Path) -> int:
    with tempfile.TemporaryDirectory() as folder:
        env = os.environ.copy()
        env["HOME"] = folder
        try:
            return subprocess.run(
                [wt.BASH, str(script)],
                input=wt._bash(command),
                capture_output=True,
                env=env,
                timeout=10,
            ).returncode
        except subprocess.TimeoutExpired:
            return -1


def main() -> int:
    base = git("merge-base", "HEAD", "origin/integration").strip()
    commands = variants(corpus())
    total = changed = flips = 0
    with tempfile.TemporaryDirectory() as folder:
        old = {}
        for path in (LAUNCH, WORKTREE):
            copy = Path(folder) / Path(path).name
            copy.write_text(git("show", f"{base}:{path}"))
            copy.chmod(0o755)
            old[path] = copy
        runs = [
            ("launch[bound-worker]", LAUNCH, lambda c, s: rc_launch(c, s, True)),
            ("launch[no-record]", LAUNCH, lambda c, s: rc_launch(c, s, False)),
            ("worktree", WORKTREE, rc_worktree),
        ]
        print(f"base={base} commands={len(commands)}")
        with ThreadPoolExecutor(16) as pool:
            for label, path, call in runs:
                before = list(pool.map(lambda c: call(c, old[path]), commands))
                after = list(pool.map(lambda c: call(c, ROOT / path), commands))
                part_changed = part_flips = 0
                for command, o, n in zip(commands, before, after):
                    total += 1
                    if o != n:
                        part_changed += 1
                        bad = o == 2 and n != 2
                        part_flips += bad
                        kind = "FLIP" if bad else "new-refusal" if n == 2 else "other"
                        shown = repr(command)
                        if len(shown) > 200:
                            shown = shown[:200] + f"... ({len(command)} bytes)"
                        print(f"{label} {kind} old={o} new={n} | {shown}")
                changed += part_changed
                flips += part_flips
                print(
                    f"{label} compared={len(commands)} changed={part_changed} "
                    f"refused-today-now-allowed={part_flips}"
                )
    print(f"compared={total} changed={changed} refused-today-now-allowed={flips}")
    return 1 if flips else 0


if __name__ == "__main__":
    sys.exit(main())
