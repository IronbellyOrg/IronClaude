"""Issue 1147, task 7: the publish-ok row and its coordinator-only verb."""

from __future__ import annotations

import json
import stat
from pathlib import Path

import pytest
from click.testing import CliRunner

from superclaude.cli.issue_pipeline import approval_record as ar
from superclaude.cli.issue_pipeline.cli import issue_pipeline_group

HEAD = "0123456789abcdef" * 2 + "01234567"  # 40 lowercase hex
HEAD2 = "fedcba9876543210" * 2 + "fedcba98"
PKG = "TASK-WF-demo-20261204-000001"
PKG2 = "TASK-WF-demo-20261204-000002"
REPO = "acme/demo"
T = "2026-12-04T10:00:00Z"


@pytest.fixture
def store(tmp_path: Path) -> Path:
    s = tmp_path / "launch-level"
    s.mkdir()
    return s


def _cli(store: Path, *args: str):
    return CliRunner().invoke(
        issue_pipeline_group, ["publish-ok", "--store", str(store), *args]
    )


def _order(
    store: Path, issue: int = 9, head: str = HEAD, pkgs=(PKG,), repo: str = REPO
):
    return _cli(
        store,
        "--issue",
        str(issue),
        "--head",
        head,
        *[x for p in pkgs for x in ("--package", p)],
        "--evidence-id",
        "chat-1",
        "--actor",
        "owner",
        "--repo",
        repo,
    )


def test_a_row_is_created_and_read_back(store: Path) -> None:
    result = _order(store)
    assert result.exit_code == 0 and result.output.strip() == "recorded"
    row = ar.publish_ok_read(store, 9)
    assert row is not None
    assert row["kind"] == "publish_ok" and row["issue"] == 9 and row["head"] == HEAD
    assert row["repository"] == REPO
    assert row["packages"] == [PKG] and row["state"] == "recorded"
    assert row["evidence"]["channel"] == "chat" and row["evidence"]["actor"] == "owner"
    path = store / "publish-ok" / "issue-9.json"
    assert json.loads(path.read_text()) == row
    assert stat.S_IMODE(path.stat().st_mode) == 0o600
    assert stat.S_IMODE((store / "publish-ok").stat().st_mode) == 0o700


def test_packages_are_sorted_and_deduplicated(store: Path) -> None:
    _order(store, pkgs=(PKG2, PKG, PKG2))
    assert ar.publish_ok_read(store, 9)["packages"] == [PKG, PKG2]


@pytest.mark.parametrize(
    "args,reason",
    [
        (["--head", "abc", "--package", PKG], "bad-head"),
        (["--head", HEAD.upper(), "--package", PKG], "bad-head"),
        (["--head", HEAD, "--package", "not-a-package"], "bad-package"),
        (["--head", HEAD], "bad-package"),
    ],
)
def test_malformed_head_or_package_is_refused(store: Path, args, reason) -> None:
    result = _cli(
        store, "--issue", "9", *args, "--evidence-id", "chat-1", "--actor", "owner"
    )
    assert result.exit_code == 1 and result.output.strip() == f"refused:{reason}"
    assert ar.publish_ok_read(store, 9) is None


@pytest.mark.parametrize(
    "evidence,actor,reason",
    [
        ("", "owner", "bad-evidence-id"),
        ("chat-1", "", "bad-actor"),
        ("chat 1", "owner", "bad-evidence-id"),
        ("chat-1", "ow ner", "bad-actor"),
    ],
)
def test_malformed_evidence_or_actor_is_refused(
    store: Path, evidence, actor, reason
) -> None:
    result = _cli(
        store,
        "--issue",
        "9",
        "--head",
        HEAD,
        "--package",
        PKG,
        "--evidence-id",
        evidence,
        "--actor",
        actor,
    )
    assert result.exit_code == 1 and result.output.strip() == f"refused:{reason}"


@pytest.mark.parametrize(
    "repo", ["", "acme", "acme/", "/demo", "acme/de mo", "a/b/c", "acme/demo\n"]
)
def test_a_missing_or_malformed_repository_is_refused(store: Path, repo) -> None:
    """Pull request 1214, finding 6: the row always names the repository it is for."""
    result = _order(store, repo=repo)
    assert result.exit_code == 1 and result.output.strip() == "refused:bad-repo"
    assert ar.publish_ok_read(store, 9) is None


def test_a_call_without_the_repo_option_is_refused(store: Path) -> None:
    result = _cli(
        store,
        "--issue",
        "9",
        "--head",
        HEAD,
        "--package",
        PKG,
        "--evidence-id",
        "chat-1",
        "--actor",
        "owner",
    )
    assert result.exit_code == 1 and result.output.strip() == "refused:bad-repo"
    assert ar.publish_ok_read(store, 9) is None


def test_revoke_takes_no_repo_option(store: Path) -> None:
    _order(store)
    result = _cli(store, "--issue", "9", "--revoke", "--repo", REPO)
    assert result.exit_code == 1 and result.output.strip() == "refused:bad-args"


def test_a_second_call_replaces_the_row(store: Path) -> None:
    _order(store, head=HEAD, pkgs=(PKG,))
    _order(store, head=HEAD2, pkgs=(PKG, PKG2))
    row = ar.publish_ok_read(store, 9)
    assert row["head"] == HEAD2 and row["packages"] == [PKG, PKG2]
    assert sorted(p.name for p in (store / "publish-ok").iterdir()) == [
        "issue-9.json",
        "lock",
    ]


def test_revoke_ends_the_row_and_a_new_order_reopens_it(store: Path) -> None:
    _order(store)
    result = _cli(store, "--issue", "9", "--revoke")
    assert result.exit_code == 0 and result.output.strip() == "revoked"
    assert ar.publish_ok_read(store, 9)["state"] == "revoked"
    again = _cli(store, "--issue", "9", "--revoke")
    assert again.exit_code == 1 and again.output.strip() == "refused:bad-move"
    _order(store)
    assert ar.publish_ok_read(store, 9)["state"] == "recorded"


def test_revoke_without_a_row_or_with_other_options_is_refused(store: Path) -> None:
    none = _cli(store, "--issue", "9", "--revoke")
    assert none.exit_code == 1 and none.output.strip() == "refused:not-initialized"
    _order(store)
    mixed = _cli(store, "--issue", "9", "--revoke", "--head", HEAD)
    assert mixed.exit_code == 1 and mixed.output.strip() == "refused:bad-args"
    other = _cli(store, "--issue", "8", "--revoke")
    assert other.exit_code == 1 and other.output.strip() == "refused:no-row"


def test_a_read_for_another_issue_returns_nothing(store: Path) -> None:
    _order(store, issue=9)
    assert ar.publish_ok_read(store, 10) is None
    assert ar.publish_ok_read(store, 9) is not None


def test_a_row_that_is_not_exactly_the_shape_is_row_invalid(store: Path) -> None:
    _order(store)
    path = store / "publish-ok" / "issue-9.json"
    row = json.loads(path.read_text())
    row["extra"] = 1
    path.write_text(json.dumps(row))
    with pytest.raises(ar.ApprovalError) as e:
        ar.publish_ok_read(store, 9)
    assert e.value.reason == "row-invalid"
    path.write_text("not json")
    with pytest.raises(ar.ApprovalError):
        ar.publish_ok_read(store, 9)
    # a row filed under another issue's name is invalid for that issue
    good = ar.publish_ok_record(store, 9, HEAD, [PKG], "chat-1", "owner", REPO, T)[
        "row"
    ]
    path.write_text(json.dumps(good))
    (store / "publish-ok" / "issue-11.json").write_text(json.dumps(good))
    with pytest.raises(ar.ApprovalError):
        ar.publish_ok_read(store, 11)


def test_a_symlinked_store_is_refused(tmp_path: Path) -> None:
    real = tmp_path / "real"
    real.mkdir()
    link = tmp_path / "link"
    link.symlink_to(real)
    result = _order(link)
    assert result.exit_code == 1 and result.output.strip() == "refused:bad-dir"


def test_the_repo_help_names_the_push_destination() -> None:
    """Issue 1215: the gate binds the row to where a push goes, so the writer help says so."""
    result = CliRunner().invoke(issue_pipeline_group, ["publish-ok", "--help"])
    assert result.exit_code == 0
    help_text = " ".join(result.output.split())
    assert "the checkout pushes to" in help_text, help_text


def test_the_verb_prints_one_closed_word_and_no_issue_text(store: Path) -> None:
    result = _order(store)
    assert result.output == "recorded\n"
    assert HEAD not in result.output and PKG not in result.output


def test_existing_verbs_are_untouched(tmp_path: Path) -> None:
    d = tmp_path / "approvals"
    ar.init_dir(d)
    ar.adopt_create(d, 9, "plan", T, repo="IronbellyOrg/IronClaude")
    ar.adopt_mark(d, 9, "plan", "started", "ctx_abc123", T)
    out = ar.record_create(
        d, 9, "plan", "0123456789abcdef" * 4, "label", "e1", "u_1", T
    )
    assert out["result"] == "created"
