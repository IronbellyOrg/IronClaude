"""Input tree-hash for the reflect run (SKILL step 0.4); run with: uv run python -I input_tree.py write|check"""
import fnmatch
import hashlib
import json
import os
import re
import sys

ROOT = "/home/coder/workspaces/worktrees/IronClaude/issue-1452"
PKG = ROOT + "/.dev/tasks/to-do/TASK-WF-remediationSourc-20261218-194539"
OUT = os.path.realpath(PKG + "/artifacts/reflect-pre")
TASKLIST = PKG + "/TASK-WF-remediationSourc-20261218-194539.md"
SPEC = PKG + "/source.md"
EXCLUDES = ["__pycache__", "*.pyc", "*.pyo", "*.pyd", ".pytest_cache", ".coverage", ".coverage.*", "htmlcov",
            ".mypy_cache", ".ruff_cache", ".tsbuildinfo", "target", ".hypothesis", "*.egg-info"]


def excluded(path):
    parts = os.path.relpath(path, ROOT).split(os.sep)
    return any(fnmatch.fnmatch(p, g) for p in parts for g in EXCLUDES)


def under_out(path):
    real = os.path.realpath(path)
    return real == OUT or real.startswith(OUT + os.sep)


def tree():
    files = {TASKLIST, SPEC}
    body = open(TASKLIST, encoding="utf-8").read()
    for m in re.findall(r"(?:src|tests)/[A-Za-z0-9_./-]+\.(?:py|md)", body):
        p = os.path.join(ROOT, m)
        if os.path.isfile(p):
            files.add(p)
    for d, _, names in os.walk(PKG):
        for n in names:
            files.add(os.path.join(d, n))
    files = [f for f in files if not under_out(f) and not excluded(f)]
    rows = []
    for f in sorted(files):
        rows.append((os.path.relpath(f, ROOT), hashlib.sha256(open(f, "rb").read()).hexdigest()))
    return rows


rows = tree()
digest = hashlib.sha256(json.dumps(rows).encode()).hexdigest()
if sys.argv[1] == "write":
    with open(OUT + "/artifacts/input-snapshot.yaml", "w", encoding="utf-8") as fh:
        fh.write("input_tree_sha256: %s\nfile_list:\n" % digest)
        for p, h in rows:
            fh.write("  - path: %s\n    sha256: %s\n" % (p, h))
        fh.write("file_count: %d\n" % len(rows))
    print("written", digest, len(rows))
else:
    old = {}
    cur = None
    for line in open(OUT + "/artifacts/input-snapshot.yaml", encoding="utf-8"):
        line = line.rstrip("\n")
        if line.startswith("input_tree_sha256:"):
            old_digest = line.split(": ")[1]
        elif line.startswith("  - path: "):
            cur = line[len("  - path: "):]
        elif line.startswith("    sha256: "):
            old[cur] = line.split(": ")[1]
    new = dict(rows)
    diff = [(k, "added" if k not in old else "modified") for k in new if old.get(k) != new[k]]
    diff += [(k, "removed") for k in old if k not in new]
    print("old", old_digest, "new", digest, "drift" if diff else "stable", diff)
