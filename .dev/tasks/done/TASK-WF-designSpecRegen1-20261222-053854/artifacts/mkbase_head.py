"""Build /tmp/sc-1041-base from the content of HEAD itself (git ls-tree + git cat-file --batch), never from the working tree."""

import os
import shutil
import subprocess
import sys
from pathlib import Path

REPO = "/home/coder/workspaces/worktrees/IronClaude/issue-1041"
COPY = Path("/tmp/sc-1041-base")

if COPY.exists():
    shutil.rmtree(COPY)
COPY.mkdir()

tree = subprocess.run(
    ["git", "ls-tree", "-r", "-z", "HEAD"], cwd=REPO, check=True, capture_output=True
).stdout
entries = []
for rec in tree.split(b"\0"):
    if not rec:
        continue
    meta, path = rec.split(b"\t", 1)
    mode, kind, sha = meta.split()
    if kind != b"blob":
        continue  # submodule commits are skipped
    entries.append((mode.decode(), sha.decode(), path.decode()))

proc = subprocess.Popen(
    ["git", "cat-file", "--batch"],
    cwd=REPO,
    stdin=subprocess.PIPE,
    stdout=subprocess.PIPE,
)
n = 0
for mode, sha, path in entries:
    proc.stdin.write((sha + "\n").encode())
    proc.stdin.flush()
    header = proc.stdout.readline().split()
    size = int(header[2])
    data = proc.stdout.read(size)
    proc.stdout.read(1)  # the newline after each object
    target = COPY / path
    target.parent.mkdir(parents=True, exist_ok=True)
    if mode == "120000":
        os.symlink(data.decode(), target)
    else:
        target.write_bytes(data)
        if mode == "100755":
            target.chmod(0o755)
    n += 1
proc.stdin.close()
proc.wait()
head = subprocess.run(
    ["git", "rev-parse", "HEAD"], cwd=REPO, check=True, capture_output=True, text=True
).stdout.strip()
(COPY / ".copy-of-head").write_text(head + "\n")
print(f"files={n} head={head}")
sys.exit(0)
