"""Spike run (issue 1147, Task 14): the bash prototype against the Python gate on the same fixtures.

usage: uv run python prepush-spike-run.py <remediate.py> <prepush-plan-check.sh>
For each fixture the reference decision is `remediate.py gate` (the rule the plan wants, which reads
git); the prototype decision is the bash check with no git. A mismatch is a finding of the spike.
"""

import hashlib
import json
import os
import subprocess
import sys
import tempfile
from pathlib import Path

GATE, PROTO = (str(Path(a).resolve()) for a in sys.argv[1:3])
PID, OLD = "TASK-WF-demo-20261204-000001", "TASK-WF-demo-20261203-000001"
PLAN = "# plan\n"
DIGEST = hashlib.sha256(PLAN.encode()).hexdigest()
ENV = {
    **os.environ,
    "GIT_CONFIG_GLOBAL": os.devnull,
    "GIT_AUTHOR_NAME": "t",
    "GIT_AUTHOR_EMAIL": "t@example.com",
    "GIT_COMMITTER_NAME": "t",
    "GIT_COMMITTER_EMAIL": "t@example.com",
}
FAIL = f'contract_version: "1.1"\nreview_verdict: FAIL\nopen_blockers: ["F1"]\nreviewed_plan_sha256: {DIGEST}\n'
PASSC = f'contract_version: "1.1"\nreview_verdict: PASS\nreviewed_plan_sha256: {DIGEST}\n'


def git(root, *a):
    r = subprocess.run(["git", "-C", str(root), *a], capture_output=True, text=True, env=ENV)
    assert r.returncode == 0, r.stderr
    return r.stdout.strip()


def repo(tmp):
    root = Path(tmp) / "repo"
    root.mkdir()
    git(root, "init", "-q", "-b", "integration")
    (root / "README").write_text("x\n")
    git(root, "add", "-A")
    git(root, "commit", "-q", "-m", "base")
    git(root, "update-ref", "refs/remotes/origin/integration", "HEAD")
    git(root, "symbolic-ref", "refs/remotes/origin/HEAD", "refs/remotes/origin/integration")
    return root


def pkg(root, contract, pid=PID, state="to-do", plan=PLAN):
    d = root / ".dev/tasks" / state / pid
    d.mkdir(parents=True)
    (d / f"{pid}.md").write_text(plan)
    if contract is not None:
        (d / "return-contract.yaml").write_text(contract)


def commit_to_base(root):
    git(root, "add", "-A")
    git(root, "commit", "-q", "-m", "on the base")
    git(root, "update-ref", "refs/remotes/origin/integration", "HEAD")


def record(store, head, issue=9, packages=(PID,)):
    (store / "publish-ok").mkdir(parents=True, exist_ok=True)
    row = {
        "kind": "publish_ok", "issue": issue, "head": head, "packages": sorted(packages),
        "evidence": {"channel": "chat", "id": "chat-1", "actor": "owner", "time": "2026-12-04T10:00:00Z"},
        "state": "recorded", "created_at": "2026-12-04T10:00:00Z", "updated_at": "2026-12-04T10:00:00Z",
    }
    (store / "publish-ok" / f"issue-{issue}.json").write_text(json.dumps(row, sort_keys=True, indent=2) + "\n")


def decide_gate(root, store=None):
    cmd = [sys.executable, GATE, "gate", "--root", str(root)]
    if store:
        cmd += ["--store", str(store), "--issue", "9"]
    return subprocess.run(cmd, capture_output=True, text=True).returncode == 0


def decide_proto(root, store, head=None):
    head = head or git(root, "rev-parse", "HEAD")
    r = subprocess.run(
        ["/bin/bash", "-p", PROTO, head, "refs/heads/me/issue-9-x", str(store)],
        cwd=root, capture_output=True, text=True, env={"PATH": "/usr/bin:/bin"},
    )
    return r.returncode == 0


rows = []


def case(name, build, use_record=False, wrong_head=False):
    with tempfile.TemporaryDirectory() as tmp:
        root = repo(tmp)
        store = Path(tmp) / "store"
        build(root, store)
        head = git(root, "rev-parse", "HEAD")
        s = store if use_record else None
        g = decide_gate(root, s)
        p = decide_proto(root, store, "0" * 40 if wrong_head else head)
        rows.append((name, "pass" if g else "refuse", "pass" if p else "refuse"))


case("FAIL package the branch adds (A1)", lambda r, s: pkg(r, FAIL))
case("clean reviewed package (A23)", lambda r, s: pkg(r, PASSC))
case("never-reviewed package (A22)", lambda r, s: pkg(r, 'contract_version: "1.1"\n'))
case("plan text edited after its review (D3)", lambda r, s: pkg(r, PASSC, plan=PLAN + "edited\n"))
case("verdict with no digest (D1)", lambda r, s: pkg(r, 'contract_version: "1.1"\nreview_verdict: PASS\n'))
case("open_blockers block list (A4)", lambda r, s: pkg(r, f'contract_version: "1.1"\nopen_blockers:\n  - F1\nreviewed_plan_sha256: {DIGEST}\n'))
case("nested reflect contract only (A12)", lambda r, s: (pkg(r, 'contract_version: "1.1"\n'), (r / ".dev/tasks/to-do" / PID / "artifacts").mkdir(), (r / ".dev/tasks/to-do" / PID / "artifacts/return-contract.yaml").write_text(FAIL)))
case("FAIL predecessor in archive/ + passing replacement (A15)", lambda r, s: (pkg(r, FAIL, pid=OLD, state="archive"), pkg(r, PASSC)))


def on_base_untouched(r, s):
    pkg(r, FAIL)
    commit_to_base(r)
    (r / "other.txt").write_text("unrelated branch work\n")
    git(r, "add", "-A")
    git(r, "commit", "-q", "-m", "unrelated")


case("FAIL package already on the base, untouched by the branch (A16)", on_base_untouched)


def with_record(r, s):
    pkg(r, FAIL)
    record(s, git(r, "rev-parse", "HEAD"))


case("FAIL package + valid publish-ok record for the pushed commit", with_record, use_record=True)
case("same record, but the pushed commit is a different head", with_record, use_record=True, wrong_head=True)

print(f"{'fixture':72} {'gate (git)':12} {'prototype (no git)':18} match")
bad = 0
for name, g, p in rows:
    print(f"{name:72} {g:12} {p:18} {'yes' if g == p else 'NO'}")
    bad += g != p
print(f"\nmismatches: {bad} of {len(rows)}")
