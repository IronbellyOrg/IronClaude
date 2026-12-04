"""Positive witness (issue 1147, Task 16, HC1): throwaway checkout, one FAIL package whose digest matches
its own plan file, so only the failed-review refusals fire and an owner record can lift them.

usage: uv run python witness.py <repo-root-of-issue-1147> <out-dir>
"""

import hashlib
import os
import subprocess
import sys
import tempfile
from pathlib import Path

SRC, OUT = Path(sys.argv[1]).resolve(), Path(sys.argv[2]).resolve()
sys.path.insert(0, str(SRC / "src"))
from superclaude.cli.issue_pipeline.approval_record import publish_ok_record  # noqa: E402

GATE = SRC / "src/superclaude/skills/sc-workflow-protocol/scripts/remediate.py"
PID = "TASK-WF-witness-20261204-190000"
ENV = {
    **os.environ,
    "GIT_CONFIG_GLOBAL": os.devnull,
    "GIT_AUTHOR_NAME": "w",
    "GIT_AUTHOR_EMAIL": "w@example.com",
    "GIT_COMMITTER_NAME": "w",
    "GIT_COMMITTER_EMAIL": "w@example.com",
}


def git(root, *a):
    r = subprocess.run(["git", "-C", str(root), *a], capture_output=True, text=True, env=ENV)
    assert r.returncode == 0, r.stderr
    return r.stdout.strip()


def gate(root, *extra):
    cmd = [sys.executable, str(GATE), "gate", "--root", ".", *extra]
    r = subprocess.run(cmd, cwd=root, capture_output=True, text=True)
    return " ".join(cmd[1:]), r.returncode, r.stdout.strip(), r.stderr.strip()


def show(path, label, cmd, rc, out, err):
    path.write_text(f"{label}\n$ (cwd = throwaway checkout) uv run python {cmd}\nexit={rc}\n--- stderr\n{err}\n--- stdout\n{out}\n")


with tempfile.TemporaryDirectory() as tmp:
    root = Path(tmp) / "repo"
    store = Path(tmp) / "store"
    root.mkdir()
    git(root, "init", "-q", "-b", "integration")
    (root / "README").write_text("x\n")
    git(root, "add", "-A")
    git(root, "commit", "-q", "-m", "base")
    git(root, "update-ref", "refs/remotes/origin/integration", "HEAD")
    git(root, "symbolic-ref", "refs/remotes/origin/HEAD", "refs/remotes/origin/integration")
    git(root, "checkout", "-q", "-b", "me/issue-9-witness")
    d = root / ".dev/tasks/to-do" / PID
    d.mkdir(parents=True)
    plan = d / f"{PID}.md"
    plan.write_text("# plan\n")
    dig = hashlib.sha256(plan.read_bytes()).hexdigest()
    (d / "return-contract.yaml").write_text(
        f'contract_version: "1.1"\nreview_verdict: FAIL\nopen_blockers: ["F1", "F2"]\nreviewed_plan_sha256: {dig}\n'
    )
    git(root, "add", "-A")
    git(root, "commit", "-q", "-m", "worker commit with a FAIL plan")
    head = git(root, "rev-parse", "HEAD")

    # 1. the exact command the rendered --submit prompt names (step 5): gate --root . --issue <N>
    c, rc, out, err = gate(root, "--issue", "9", "--store", str(store))
    show(OUT / "witness-launch-prompt.txt", "Launch-prompt submit block, step 5 (template command with --issue 9; --store points at an empty throwaway store)", c, rc, out, err)
    # 2. the pr-submit Wave 0 command: gate --root . --base origin/<base> --issue <N>
    c, rc, out, err = gate(root, "--base", "origin/integration", "--issue", "9", "--store", str(store))
    show(OUT / "witness-wave0.txt", "/sc:pr-submit Wave 0 (command with --base origin/integration --issue 9)", c, rc, out, err)
    # 3. the same two with the owner's record for this head and package
    publish_ok_record(store, 9, head, [PID], "chat-witness-1", "owner")
    parts = []
    for label, extra in (
        ("launch-prompt command", ["--issue", "9", "--store", str(store)]),
        ("wave 0 command", ["--base", "origin/integration", "--issue", "9", "--store", str(store)]),
    ):
        c, rc, out, err = gate(root, *extra)
        parts.append(f"{label}: exit={rc}\n$ uv run python {c}\n--- stderr\n{err}\n--- stdout\n{out}\n")
    (OUT / "witness-record-pass.txt").write_text(f"Valid publish-ok record for head {head} and package {PID}\n\n" + "\n".join(parts))
    print("head", head)
