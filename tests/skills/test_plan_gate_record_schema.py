"""The gate reads a publish-ok row by the same rules as the CLI's reader (pull request 1214, finding 5).

``remediate.py`` is installed on its own and uses the standard library only, so it carries a copy of
the row schema. These tests keep the copy equal to ``approval_record._valid_publish_row`` and show
that a row the CLI reader rejects as malformed can never lift a refusal.
"""

import copy
import importlib.util
import json
import os
import subprocess
import sys
from pathlib import Path

import pytest

from superclaude.cli.issue_pipeline import approval_record as ar

_SCRIPT = (
    Path(__file__).resolve().parents[2]
    / "src/superclaude/skills/sc-workflow-protocol/scripts/remediate.py"
)
_spec = importlib.util.spec_from_file_location("remediate_under_test", _SCRIPT)
rm = importlib.util.module_from_spec(_spec)
sys.modules["remediate_under_test"] = rm
_spec.loader.exec_module(rm)

PID = "TASK-WF-demo-20261204-000001"
HEAD40 = "a" * 40
_ENV = {
    **os.environ,
    "GIT_CONFIG_GLOBAL": os.devnull,
    "GIT_CONFIG_SYSTEM": os.devnull,
    "GIT_AUTHOR_NAME": "t",
    "GIT_AUTHOR_EMAIL": "t@example.com",
    "GIT_COMMITTER_NAME": "t",
    "GIT_COMMITTER_EMAIL": "t@example.com",
}


def good_row(head=HEAD40, packages=(PID,)):
    return {
        "kind": "publish_ok",
        "issue": 9,
        "repository": "acme/demo",
        "head": head,
        "packages": sorted(set(packages)),
        "evidence": {
            "channel": "chat",
            "id": "chat-1",
            "actor": "owner",
            "time": "2026-12-04T10:00:00Z",
        },
        "state": "recorded",
        "created_at": "2026-12-04T10:00:00Z",
        "updated_at": "2026-12-04T10:00:00Z",
    }


def mutations():
    base = good_row()
    out = {"good": base, "revoked": {**base, "state": "revoked"}}

    def edit(name, fn):
        row = copy.deepcopy(base)
        fn(row)
        out[name] = row

    edit("no-repository", lambda r: r.pop("repository"))
    edit("repository-empty", lambda r: r.update(repository=""))
    edit("repository-no-owner", lambda r: r.update(repository="demo"))
    edit("repository-three-parts", lambda r: r.update(repository="a/b/c"))
    edit("repository-not-string", lambda r: r.update(repository=5))
    edit("no-evidence", lambda r: r.pop("evidence"))
    edit("no-created-at", lambda r: r.pop("created_at"))
    edit("no-updated-at", lambda r: r.pop("updated_at"))
    edit("extra-key", lambda r: r.update(extra=1))
    edit("evidence-missing-time", lambda r: r["evidence"].pop("time"))
    edit("evidence-extra-key", lambda r: r["evidence"].update(more="x"))
    edit("evidence-bad-channel", lambda r: r["evidence"].update(channel="label"))
    edit("evidence-bad-id", lambda r: r["evidence"].update(id="has space"))
    edit("evidence-empty-actor", lambda r: r["evidence"].update(actor=""))
    edit("evidence-bad-time", lambda r: r["evidence"].update(time="yesterday"))
    edit("bad-created-at", lambda r: r.update(created_at="2026-12-04"))
    edit("bad-updated-at", lambda r: r.update(updated_at=5))
    edit("bad-package-id", lambda r: r.update(packages=["not-a-package"]))
    edit("package-not-string", lambda r: r.update(packages=[5]))
    edit("packages-empty", lambda r: r.update(packages=[]))
    edit(
        "packages-unsorted",
        lambda r: r.update(packages=[PID.replace("0001", "0002"), PID]),
    )
    edit("packages-duplicate", lambda r: r.update(packages=[PID, PID]))
    edit("head-short", lambda r: r.update(head="abc"))
    edit("head-upper", lambda r: r.update(head="A" * 40))
    edit("bad-kind", lambda r: r.update(kind="approval"))
    edit("issue-bool", lambda r: r.update(issue=True))
    edit("issue-other", lambda r: r.update(issue=10))
    edit("state-unknown", lambda r: r.update(state="acked"))
    return out


@pytest.mark.parametrize("name", sorted(mutations()))
def test_the_gate_copy_of_the_row_schema_agrees_with_the_cli_reader(name):
    row = mutations()[name]
    assert rm._valid_publish_row(row, 9) is ar._valid_publish_row(row, 9), name


def _repo_with_committed_failed_package(tmp_path):
    root = tmp_path / "repo"
    root.mkdir()

    def git(*args):
        r = subprocess.run(
            ["git", "-C", str(root), *args], capture_output=True, text=True, env=_ENV
        )
        assert r.returncode == 0, (args, r.stderr)
        return r.stdout.strip()

    git("init", "-q", "-b", "integration")
    (root / "README").write_text("x\n")
    git("add", "-A")
    git("commit", "-q", "-m", "base")
    git("update-ref", "refs/remotes/origin/integration", "HEAD")
    git("symbolic-ref", "refs/remotes/origin/HEAD", "refs/remotes/origin/integration")
    git("remote", "add", "origin", "https://github.com/acme/demo.git")
    plan = b"# plan\n"
    import hashlib

    pkg = root / ".dev/tasks/to-do" / PID
    pkg.mkdir(parents=True)
    (pkg / f"{PID}.md").write_bytes(plan)
    (pkg / "return-contract.yaml").write_text(
        'contract_version: "1.1"\nreview_verdict: FAIL\nopen_blockers: ["F1"]\n'
        f"reviewed_plan_sha256: {hashlib.sha256(plan).hexdigest()}\n"
    )
    git("add", "-A")
    git("commit", "-q", "-m", "worker commit")
    return root, git("rev-parse", "HEAD")


def _gate(root, store):
    r = subprocess.run(
        [
            sys.executable,
            str(_SCRIPT),
            "gate",
            "--root",
            str(root),
            "--issue",
            "9",
            "--store",
            str(store),
        ],
        capture_output=True,
        text=True,
    )
    return r.returncode, json.loads(r.stdout), r.stderr


def _write_row(store, row):
    d = store / "publish-ok"
    d.mkdir(parents=True)
    (d / "issue-9.json").write_text(json.dumps(row))


def test_a_complete_row_for_the_head_lifts_the_refusal(tmp_path):
    root, head = _repo_with_committed_failed_package(tmp_path)
    _write_row(tmp_path / "store", good_row(head=head))
    rc, out, _ = _gate(root, tmp_path / "store")
    assert rc == 0 and out["approved_by_record"] is True


@pytest.mark.parametrize(
    "name",
    [
        "no-repository",
        "repository-empty",
        "repository-no-owner",
        "no-evidence",
        "no-created-at",
        "evidence-missing-time",
        "evidence-bad-channel",
        "bad-package-id",
        "package-not-string",
        "packages-unsorted",
        "extra-key",
    ],
)
def test_a_row_the_cli_reader_rejects_never_lifts_the_refusal(tmp_path, name):
    root, head = _repo_with_committed_failed_package(tmp_path)
    row = mutations()[name]
    row["head"] = head
    _write_row(tmp_path / "store", row)
    assert ar._valid_publish_row(row, 9) is False
    rc, out, err = _gate(root, tmp_path / "store")
    assert rc == 1 and out["status"] == "refused", out
    assert out["record"] == {
        "honoured": False,
        "reason": "the publish-ok record is malformed",
    }
    assert "E-PLAN-RECORD" in err


# --------------------------------------------------------------------------
# Issue 1215: the identity of origin is read from every push address.
# --------------------------------------------------------------------------
def test_the_origin_identity_asks_git_for_every_push_address(monkeypatch):
    calls = []

    def fake_git(root, *args):
        calls.append(args)
        return "https://github.com/acme/demo.git\n"

    monkeypatch.setattr(rm, "_git", fake_git)
    assert rm._origin_repository("unused") == "acme/demo"
    assert calls == [("remote", "get-url", "--push", "--all", "origin")]


@pytest.mark.parametrize(
    "output, expected",
    [
        # Controls: the same result before and after the change.
        ("", None),
        ("\n\n", None),
        ("https://github.com/acme/demo.git\nhttps://github.com/evil/other.git\n", None),
        ("https://github.com/acme/demo.git\nnot-a-github-url\n", None),
        ("\nssh://git@github.com:22/acme/demo\n\n", "acme/demo"),
        # Fails before the change: only a per-line reduction gives one identity for two lines.
        (
            "https://github.com/acme/demo.git\ngit@github.com:acme/demo.git\n",
            "acme/demo",
        ),
    ],
)
def test_the_origin_identity_is_one_repository_or_none(monkeypatch, output, expected):
    """Control for the first five cases (empty output, blank lines, two different repositories,
    one unreadable line, one address): the same result before and after the change. Only the
    last case (two forms of one repository) fails before it."""
    monkeypatch.setattr(rm, "_git", lambda root, *args: output)
    assert rm._origin_repository("unused") == expected


def test_the_origin_identity_is_none_when_git_cannot_run(monkeypatch):
    """Control: None before and after the change."""

    def failing_git(root, *args):
        raise rm.RemediateError("E-PLAN-CONTRACT", "git remote failed")

    monkeypatch.setattr(rm, "_git", failing_git)
    assert rm._origin_repository("unused") is None
