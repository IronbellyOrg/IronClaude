"""The coordinator-side release of a bound worker (Plan B Task 14, design G2 route A).

The release needs a live approval row for (issue, plan stage, plan hash); every
refusal leaves the store and the approval rows as they were.
"""

from __future__ import annotations

import stat
from pathlib import Path

import pytest
from click.testing import CliRunner

from superclaude.cli.issue_pipeline import approval_record as ar
from superclaude.cli.issue_pipeline import release
from superclaude.cli.issue_pipeline.cli import issue_pipeline_group

SID = "sess-abc_123"
ISSUE = 12
HASH = "a" * 64
STAMP = "2026-11-29T12:00:00Z"
_MARKS = {
    "recorded": [],
    "instructed": ["instructed"],
    "acked": ["instructed", "acked"],
    "revoked": ["revoked"],
}


def _store(tmp_path, record: str | None = "worktree"):
    store = tmp_path / "store"
    sessions = store / "sessions"
    sessions.mkdir(parents=True)
    if record is not None:
        (sessions / SID).write_text(record)
    return store


def _approvals(tmp_path, state: str | None = "recorded") -> Path:
    """An approvals directory; ``state`` None leaves it with no row for the key."""
    d = tmp_path / "approvals"
    ar.init_dir(d)
    if state is not None:
        ar.adopt_create(d, ISSUE, "plan", STAMP, repo="IronbellyOrg/IronClaude")
        ar.record_create(d, ISSUE, "plan", HASH, "comment", "c-1", "u_1", STAMP)
        for move in _MARKS[state]:
            ar.record_mark(d, ISSUE, "plan", HASH, move, STAMP)
    return d


def _kw(approvals: Path, **over) -> dict:
    return {"approvals_dir": approvals, "issue": ISSUE, "plan_hash": HASH, **over}


def _files(d: Path) -> dict[str, bytes] | None:
    if not d.is_dir():
        return None
    return {p.name: p.read_bytes() for p in sorted(d.iterdir()) if p.is_file()}


def _assert_refused(store, approvals: Path, reason: str, **over) -> None:
    """The call refuses with ``reason``; the .ok file and the rows are as before."""
    ok = store / "sessions" / f"{SID}.ok"
    existed = ok.exists()
    rows = _files(approvals)
    with pytest.raises(release.ReleaseError) as err:
        release.release(SID, store, **_kw(approvals, **over))
    assert err.value.reason == reason
    assert ok.exists() == existed
    assert _files(approvals) == rows


def test_release_creates_one_empty_private_ok_file(tmp_path):
    store = _store(tmp_path)
    assert release.release(SID, store, **_kw(_approvals(tmp_path))) == "released"
    ok = store / "sessions" / f"{SID}.ok"
    assert ok.read_bytes() == b""
    assert stat.S_IMODE(ok.stat().st_mode) == 0o600


@pytest.mark.parametrize("state", ["recorded", "instructed", "acked"])
def test_a_live_row_releases_and_a_second_release_changes_nothing(tmp_path, state):
    store = _store(tmp_path)
    kw = _kw(_approvals(tmp_path, state))
    assert release.release(SID, store, **kw) == "released"
    assert release.release(SID, store, **kw) == "already-released"


@pytest.mark.parametrize("sid", ["", "../x", "a/b", "-x", "a b", "x" * 129, "ok\n"])
def test_an_id_the_guard_would_not_accept_is_refused(tmp_path, sid):
    with pytest.raises(release.ReleaseError) as err:
        release.release(sid, _store(tmp_path), **_kw(_approvals(tmp_path)))
    assert err.value.reason == "bad-session-id"


def test_an_unbound_session_is_refused(tmp_path):
    with pytest.raises(release.ReleaseError) as err:
        release.release(SID, _store(tmp_path, record=None), **_kw(_approvals(tmp_path)))
    assert err.value.reason == "not-bound"


@pytest.mark.parametrize("record", ["full", "full-submit", "degraded", ""])
def test_only_a_worktree_level_session_has_a_release(tmp_path, record):
    store = _store(tmp_path, record)
    with pytest.raises(release.ReleaseError) as err:
        release.release(SID, store, **_kw(_approvals(tmp_path)))
    assert err.value.reason == "not-worktree-level"
    assert not (store / "sessions" / f"{SID}.ok").exists()


def test_a_missing_store_or_a_linked_record_or_directory_is_refused(tmp_path):
    kw = _kw(_approvals(tmp_path))
    with pytest.raises(release.ReleaseError) as err:
        release.release(SID, tmp_path / "none", **kw)
    assert err.value.reason == "no-store"
    store = _store(tmp_path, record=None)
    real = tmp_path / "real"
    real.write_text("worktree")
    (store / "sessions" / SID).symlink_to(real)
    with pytest.raises(release.ReleaseError) as err:
        release.release(SID, store, **kw)
    assert err.value.reason == "not-bound"
    linked = tmp_path / "linked"
    linked.mkdir()
    (linked / "sessions").symlink_to(store / "sessions")
    with pytest.raises(release.ReleaseError) as err:
        release.release(SID, linked, **kw)
    assert err.value.reason == "no-store"


def test_no_row_for_the_key_is_refused(tmp_path):
    _assert_refused(_store(tmp_path), _approvals(tmp_path, None), "no-approval")


def test_a_row_for_another_plan_hash_is_refused(tmp_path):
    _assert_refused(
        _store(tmp_path), _approvals(tmp_path), "no-approval", plan_hash="b" * 64
    )


def test_a_revoked_row_is_refused(tmp_path):
    _assert_refused(
        _store(tmp_path), _approvals(tmp_path, "revoked"), "approval-revoked"
    )


def test_a_revoked_row_is_refused_when_the_ok_file_exists_and_the_file_is_kept(
    tmp_path,
):
    store = _store(tmp_path)
    d = _approvals(tmp_path)
    assert release.release(SID, store, **_kw(d)) == "released"
    ar.record_mark(d, ISSUE, "plan", HASH, "revoked", STAMP)
    _assert_refused(store, d, "approval-revoked")
    assert (store / "sessions" / f"{SID}.ok").exists()


def test_a_corrupt_row_is_refused(tmp_path):
    d = _approvals(tmp_path)
    (d / f"approval-{ISSUE}-plan-{HASH}.json").write_text("{}")
    _assert_refused(_store(tmp_path), d, "approval-invalid")


def test_a_missing_or_linked_or_non_directory_approvals_path_is_refused(tmp_path):
    store = _store(tmp_path)
    real = _approvals(tmp_path)
    link = tmp_path / "link"
    link.symlink_to(real)
    plain = tmp_path / "plain"
    plain.write_text("x")
    for bad in (tmp_path / "none", link, plain):
        _assert_refused(store, bad, "approval-invalid")


@pytest.mark.parametrize(
    "over", [{"plan_hash": "XYZ"}, {"plan_hash": "A" * 64}, {"issue": 0}, {"issue": -1}]
)
def test_a_malformed_issue_or_plan_hash_is_refused(tmp_path, over):
    _assert_refused(_store(tmp_path), _approvals(tmp_path), "bad-approval-key", **over)


def _cli(*args: str):
    return CliRunner().invoke(issue_pipeline_group, ["release-worker", *args])


def test_the_cli_verb_prints_closed_words_only(tmp_path):
    store = _store(tmp_path)
    args = [
        str(_approvals(tmp_path)),
        "--issue",
        str(ISSUE),
        "--plan-hash",
        HASH,
        "--store",
        str(store),
    ]
    run = _cli(SID, *args)
    assert (run.exit_code, run.output) == (0, "released\n")
    run = _cli("../x", *args)
    assert (run.exit_code, run.output) == (1, "refused:bad-session-id\n")


def test_the_cli_verb_refuses_without_a_row_with_a_closed_word(tmp_path):
    store = _store(tmp_path)
    run = _cli(
        SID,
        str(_approvals(tmp_path, None)),
        "--issue",
        str(ISSUE),
        "--plan-hash",
        HASH,
        "--store",
        str(store),
    )
    assert (run.exit_code, run.output) == (1, "refused:no-approval\n")
    assert not (store / "sessions" / f"{SID}.ok").exists()


def test_the_cli_verb_needs_the_approval_arguments_and_is_a_usage_error_without(
    tmp_path,
):
    store = _store(tmp_path)
    d = str(_approvals(tmp_path))
    for args in (
        [SID, "--store", str(store)],  # the old one-argument form
        [SID, d, "--plan-hash", HASH, "--store", str(store)],  # no --issue
        [SID, d, "--issue", str(ISSUE), "--store", str(store)],  # no --plan-hash
    ):
        run = _cli(*args)
        assert run.exit_code == 2
        assert not (store / "sessions" / f"{SID}.ok").exists()
