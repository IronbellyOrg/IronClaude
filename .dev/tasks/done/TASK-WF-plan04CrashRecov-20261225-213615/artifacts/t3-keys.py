"""Run the scan on one made-up project (scratch home) and print its JSON keys in order.

usage: keys.py <out-file>
"""

import json
import os
import pathlib
import subprocess
import sys
import tempfile

SCAN = "/home/coder/workspaces/worktrees/IronClaude/issue-1779/src/superclaude/skills/sc-crash-recovery/scripts/bootstrap_scan.sh"
with tempfile.TemporaryDirectory(prefix="keys1841.") as tmp:
    tmp = pathlib.Path(tmp)
    home = tmp / "home"
    project = tmp / "project"
    release = project / ".dev/releases/current/r1"
    release.mkdir(parents=True)
    (release / "manifest.json").write_text("{}\n")
    (release / "execution-log.jsonl").write_text('{"event":"done"}\n')
    (release / ".sprint-exitcode").write_text("0\n")
    task = project / ".dev/tasks/to-do/pkg/task.md"
    task.parent.mkdir(parents=True)
    task.write_text("task\n")
    (project / "docs").mkdir()
    (project / "docs/a.md").write_text("a\n")
    env = {
        "PATH": os.environ["PATH"],
        "HOME": str(home),
        "LC_ALL": "C",
        "GIT_CONFIG_NOSYSTEM": "1",
        "GIT_CONFIG_GLOBAL": os.devnull,
        "GIT_CEILING_DIRECTORIES": str(tmp),
    }
    subprocess.run(["git", "init", "-q", str(project)], env=env, check=True)
    subprocess.run(
        ["git", "-C", str(project), "-c", "user.name=Test", "-c", "user.email=test@example.invalid",
         "commit", "--allow-empty", "-qm", "fixture"],
        env=env, check=True,
    )
    name = "".join(c if c.isascii() and c.isalnum() else "-" for c in os.path.realpath(project))
    session_dir = home / ".claude/projects" / name
    session_dir.mkdir(parents=True)
    (session_dir / "s.jsonl").write_text("{}\n")
    result = subprocess.run(
        ["bash", SCAN, str(project)], env=env, cwd=tmp, capture_output=True, text=True, check=True
    )
    payload = json.loads(result.stdout, object_pairs_hook=lambda pairs: pairs)


def shape(pairs):
    out = []
    for key, value in pairs:
        if isinstance(value, list) and value and isinstance(value[0], tuple):
            out.append(f"{key}: object {{{', '.join(k for k, _ in value)}}}")
        elif isinstance(value, list) and value and isinstance(value[0], list):
            out.append(f"{key}: list of objects {{{', '.join(k for k, _ in value[0])}}}")
        elif isinstance(value, list):
            kinds = sorted({type(v).__name__ for v in value}) or ["empty"]
            out.append(f"{key}: list of {'/'.join(kinds)} ({len(value)})")
        else:
            out.append(f"{key}: {type(value).__name__}")
    return out


pathlib.Path(sys.argv[1]).write_text("\n".join(shape(payload)) + "\n")
print(pathlib.Path(sys.argv[1]).read_text())
