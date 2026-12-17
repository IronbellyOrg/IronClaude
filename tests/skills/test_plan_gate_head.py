"""The plan gate validates the committed HEAD as well as the working tree (pull request 1214, finding 2).

The launch prompt runs the gate right before pushing the committed HEAD. A failed plan package that
is committed but then deleted, moved to ``archive/`` or given a passing contract without a commit
must still be refused, because the push publishes the committed tree.
"""

import hashlib
import json
import os
import shutil
import subprocess
import sys
from pathlib import Path

_SCRIPT = (
    Path(__file__).resolve().parents[2]
    / "src/superclaude/skills/sc-workflow-protocol/scripts/remediate.py"
)
PID = "TASK-WF-demo-20261204-000001"
PLAN = b"# plan\n\nbody\n"
DIGEST = hashlib.sha256(PLAN).hexdigest()
FAIL = (
    f'contract_version: "1.1"\nreview_verdict: FAIL\nopen_blockers: ["F1"]\n'
    f"reviewed_plan_sha256: {DIGEST}\n"
)
PASS = (
    f'contract_version: "1.1"\nreview_verdict: PASS\nreviewed_plan_sha256: {DIGEST}\n'
)
_ENV = {
    **os.environ,
    "GIT_CONFIG_GLOBAL": os.devnull,
    "GIT_CONFIG_SYSTEM": os.devnull,
    "GIT_AUTHOR_NAME": "t",
    "GIT_AUTHOR_EMAIL": "t@example.com",
    "GIT_COMMITTER_NAME": "t",
    "GIT_COMMITTER_EMAIL": "t@example.com",
}


def git(root, *args):
    r = subprocess.run(
        ["git", "-C", str(root), *args], capture_output=True, text=True, env=_ENV
    )
    assert r.returncode == 0, (args, r.stderr)
    return r.stdout


def committed_repo(tmp_path, contract, plan=PLAN):
    """A repository whose branch commits one package on top of the base (origin/HEAD = integration)."""
    root = tmp_path / "repo"
    root.mkdir()
    git(root, "init", "-q", "-b", "integration")
    (root / "README").write_text("x\n")
    git(root, "add", "-A")
    git(root, "commit", "-q", "-m", "base")
    git(root, "update-ref", "refs/remotes/origin/integration", "HEAD")
    git(
        root,
        "symbolic-ref",
        "refs/remotes/origin/HEAD",
        "refs/remotes/origin/integration",
    )
    pkg = root / ".dev/tasks/to-do" / PID
    pkg.mkdir(parents=True)
    (pkg / f"{PID}.md").write_bytes(plan)
    (pkg / "return-contract.yaml").write_text(contract)
    git(root, "add", "-A")
    git(root, "commit", "-q", "-m", "worker commit")
    return root, pkg


def gate(root):
    r = subprocess.run(
        [sys.executable, str(_SCRIPT), "gate", "--root", str(root)],
        capture_output=True,
        text=True,
    )
    return r.returncode, json.loads(r.stdout), r.stderr


def refused_for(out, pid=PID):
    return [r for r in out["refusals"] if r["package"] == pid]


def test_control_a_committed_failed_package_is_refused(tmp_path):
    root, _ = committed_repo(tmp_path, FAIL)
    rc, out, _ = gate(root)
    assert rc == 1 and refused_for(out)


def test_a_committed_failed_package_deleted_without_a_commit_is_still_refused(tmp_path):
    root, pkg = committed_repo(tmp_path, FAIL)
    shutil.rmtree(pkg)  # not committed: HEAD still holds the failed package
    rc, out, err = gate(root)
    assert rc == 1 and out["status"] == "refused", out
    rows = refused_for(out)
    assert rows and all("committed HEAD" in r["message"] for r in rows), rows
    assert "E-PLAN-REVIEW-FAIL" in err and PID in err


def test_a_committed_failed_package_moved_to_archive_without_a_commit_is_still_refused(
    tmp_path,
):
    root, pkg = committed_repo(tmp_path, FAIL)
    dest = root / ".dev/tasks/archive" / PID
    dest.parent.mkdir(parents=True)
    shutil.move(str(pkg), str(dest))  # not committed
    rc, out, _ = gate(root)
    assert rc == 1 and refused_for(out), out


def test_a_passing_contract_swapped_in_without_a_commit_does_not_mask_the_committed_failure(
    tmp_path,
):
    root, pkg = committed_repo(tmp_path, FAIL)
    (pkg / "return-contract.yaml").write_text(PASS)  # uncommitted replacement
    rc, out, _ = gate(root)
    assert rc == 1 and out["status"] == "refused", out
    keys = {(r["code"], r["key"]) for r in refused_for(out)}
    assert ("E-PLAN-REVIEW-FAIL", "review_verdict") in keys, keys


def test_a_fix_that_is_committed_passes(tmp_path):
    root, pkg = committed_repo(tmp_path, FAIL)
    (pkg / "return-contract.yaml").write_text(PASS)
    git(root, "add", "-A")
    git(root, "commit", "-q", "-m", "fix")
    rc, out, _ = gate(root)
    assert rc == 0 and out["status"] == "ok" and out["refusals"] == [], out


def test_the_committed_plan_digest_is_checked_on_exact_bytes(tmp_path):
    """CRLF text in the committed plan must hash as committed, not as a newline-translated copy."""
    plan = b"# plan\r\n\r\nbody\r\n"
    contract = PASS.replace(DIGEST, hashlib.sha256(plan).hexdigest())
    root, _ = committed_repo(tmp_path, contract, plan=plan)
    rc, out, _ = gate(root)
    assert rc == 0 and out["refusals"] == [], out


def test_a_failed_package_already_on_the_base_and_untouched_is_still_ignored(tmp_path):
    """The head check does not widen the touched set: a package the branch never touched stays out."""
    root, pkg = committed_repo(tmp_path, FAIL)
    git(
        root, "update-ref", "refs/remotes/origin/integration", "HEAD"
    )  # now on the base
    (root / "other.txt").write_text("unrelated\n")
    git(root, "add", "-A")
    git(root, "commit", "-q", "-m", "unrelated")
    rc, out, _ = gate(root)
    assert rc == 0 and out["refusals"] == [], out
