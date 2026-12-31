"""The start mark module (issue 985)."""

from __future__ import annotations

import json
import multiprocessing as mp
import os
import pwd
import stat
from pathlib import Path

import pytest

from superclaude.cli.issue_pipeline import start_mark as sm

# Saved before the autouse fixture of tests/conftest.py replaces it for each test.
REAL_ACCOUNT_HOME = sm._account_home

REPO = "IronbellyOrg/IronClaude"
KEY = "ironbellyorg/ironclaude"
T = "2026-12-30T00:00:00Z"
HID = "a" * 32


def _hand(issue: int = 985, **over: object) -> dict:
    return {**sm.hand_mark(REPO, issue, HID, "/wt/issue-985", T), **over}


def _put(issue: int, text: str, mode: int = 0o600) -> Path:
    path = sm.mark_path(REPO, issue)
    path.parent.mkdir(mode=0o700, parents=True, exist_ok=True)
    path.write_text(text)
    path.chmod(mode)
    return path


def test_the_mark_lands_under_the_patched_account_home(_start_mark_home: Path) -> None:
    assert sm.create(_hand())
    path = (
        _start_mark_home
        / ".local/state/superclaude/issue-start/ironbellyorg/ironclaude/985.json"
    )
    assert path.is_file()
    assert sm.mark_path(REPO, 985) == path


def test_the_account_home_comes_from_the_password_database_not_from_home(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    monkeypatch.setenv("HOME", str(tmp_path))
    assert REAL_ACCOUNT_HOME() == Path(pwd.getpwuid(os.geteuid()).pw_dir)


def test_case_of_the_repository_does_not_change_the_path() -> None:
    assert sm.mark_path("Owner/Name", 1) == sm.mark_path("owner/name", 1)


@pytest.mark.parametrize(
    "repo", ["./name", "owner/.", "../name", "owner/..", "owner", "a/b/c", "", None]
)
def test_a_bad_repository_is_refused(repo: object) -> None:
    with pytest.raises(sm.MarkInvalid) as exc:
        sm.mark_path(repo, 1)
    assert exc.value.reason == "bad-repo"


def test_read_returns_none_only_when_the_file_is_absent() -> None:
    assert sm.read(REPO, 985) is None
    assert sm.create(_hand(1))  # the folders now exist
    assert sm.read(REPO, 985) is None


def test_create_and_read_give_back_the_two_formats(tmp_path: Path) -> None:
    hand = _hand(1)
    other = sm.coordinator_mark(REPO, 2, str(tmp_path), T)
    assert sm.create(hand) and sm.create(other)
    assert sm.read(REPO, 1) == hand
    assert sm.read("ironbellyorg/IRONCLAUDE", 2) == other
    assert set(hand) == {
        "schema", "repo", "issue", "owner", "created_at",
        "state", "handoff_id", "worktree_path",
    }  # fmt: skip
    assert set(other) == {
        "schema",
        "repo",
        "issue",
        "owner",
        "created_at",
        "approvals_dir",
    }
    assert hand["repo"] == other["repo"] == KEY


def _invalid(issue: int = 985) -> None:
    with pytest.raises(sm.MarkInvalid) as exc:
        sm.read(REPO, issue)
    assert exc.value.reason == "start-mark-invalid"


def test_a_wrong_mode_is_invalid() -> None:
    _put(985, json.dumps(_hand()), 0o644)
    _invalid()


def test_a_symlink_is_invalid(tmp_path: Path) -> None:
    target = tmp_path / "target.json"
    target.write_text(json.dumps(_hand()))
    target.chmod(0o600)
    path = sm.mark_path(REPO, 985)
    path.parent.mkdir(parents=True)
    path.symlink_to(target)
    _invalid()


def test_a_symlinked_folder_is_invalid_even_when_it_leads_nowhere() -> None:
    folder = sm.mark_path(REPO, 985).parent
    folder.parent.mkdir(parents=True)
    folder.symlink_to(folder.parent / "nowhere")
    _invalid()


@pytest.mark.parametrize("text", ["{", "null", "[]", "1", ""])
def test_bad_json_is_invalid(text: str) -> None:
    """``null`` parses, but the file is there: it is damaged, never absent."""
    _put(985, text)
    _invalid()


@pytest.mark.parametrize(
    "change",
    [
        {"extra": 1},
        {"state": "done"},
        {"owner": "nobody"},
        {"handoff_id": "x"},
        {"worktree_path": "relative"},
        {"created_at": "yesterday"},
        {"schema": "sc-start-mark/v2"},
        {"approvals_dir": "/a"},
    ],
)
def test_wrong_keys_or_values_are_invalid(change: dict) -> None:
    _put(985, json.dumps(_hand(**change)))
    _invalid()


def test_a_missing_key_is_invalid() -> None:
    doc = _hand()
    del doc["state"]
    _put(985, json.dumps(doc))
    _invalid()


@pytest.mark.parametrize("change", [{"issue": 986}, {"repo": "other/repo"}])
def test_a_mark_that_names_another_path_is_invalid(change: dict) -> None:
    _put(985, json.dumps(_hand(**change)))
    _invalid()


@pytest.mark.skipif(os.geteuid() == 0, reason="root reads any file")
def test_a_permission_failure_is_invalid() -> None:
    path = _put(985, json.dumps(_hand()))
    path.chmod(0o000)
    _invalid()


def _creator(n: int, start, out) -> None:
    start.wait(30)
    out.put(sm.create(_hand(handoff_id=f"{n:032x}")))


def test_of_several_processes_exactly_one_creates() -> None:
    ctx = mp.get_context("fork")
    start, out = ctx.Event(), ctx.Queue()
    procs = [ctx.Process(target=_creator, args=(n, start, out)) for n in range(6)]
    for proc in procs:
        proc.start()
    start.set()
    results = [out.get(timeout=30) for _ in procs]
    for proc in procs:
        proc.join(30)
    assert sorted(results) == [False] * 5 + [True]
    assert sm.read(REPO, 985)["owner"] == "hand"
    assert os.listdir(sm.mark_path(REPO, 985).parent) == ["985.json"]


def test_folders_are_0700_and_files_0600(
    _start_mark_home: Path, tmp_path: Path
) -> None:
    old = os.umask(0o022)
    try:
        assert sm.create(_hand())
        sm.register(REPO, str(tmp_path), [])
    finally:
        os.umask(old)
    path = sm.mark_path(REPO, 985)
    assert stat.S_IMODE(path.stat().st_mode) == 0o600
    assert stat.S_IMODE((path.parent / sm.REGISTERED_NAME).stat().st_mode) == 0o600
    folder = path.parent
    while folder != _start_mark_home:
        assert stat.S_IMODE(folder.stat().st_mode) == 0o700, folder
        folder = folder.parent


def test_set_launched_moves_only_the_hand_mark_of_that_handoff(tmp_path: Path) -> None:
    assert not sm.set_launched(REPO, 985, HID)  # no mark
    sm.create(_hand())
    assert not sm.set_launched(REPO, 985, "b" * 32)
    assert sm.read(REPO, 985)["state"] == "sending"
    assert sm.set_launched(REPO, 985, HID)
    assert sm.read(REPO, 985) == _hand(state="launched")
    assert sm.set_launched(REPO, 985, HID)  # already launched
    sm.create(sm.coordinator_mark(REPO, 2, str(tmp_path), T))
    assert not sm.set_launched(REPO, 2, HID)


def test_a_second_create_never_replaces_or_resets_a_mark() -> None:
    sm.create(_hand())
    sm.set_launched(REPO, 985, HID)
    assert sm.create(_hand()) is False
    assert sm.read(REPO, 985)["state"] == "launched"


def test_register_marks_new_issues_keeps_old_marks_and_records_the_folder(
    tmp_path: Path,
) -> None:
    sm.create(_hand(1))
    assert not sm.registered(REPO)
    real = tmp_path / "approvals"
    real.mkdir()
    link = tmp_path / "link"
    link.symlink_to(real)
    assert sm.register(REPO, str(link), [1, 2, 3]) == (2, 1)
    assert sm.registered(REPO)
    assert sm.read(REPO, 1)["owner"] == "hand"
    assert sm.read(REPO, 2)["approvals_dir"] == str(real)
    doc = json.loads((sm.mark_path(REPO, 1).parent / sm.REGISTERED_NAME).read_text())
    assert doc == {
        "schema": "sc-start-registered/v1",
        "repo": KEY,
        "approvals_dirs": [str(real)],
    }
    assert sm.register(REPO, str(real), [1, 2, 3]) == (0, 3)
    other = tmp_path / "other"
    other.mkdir()
    assert sm.register(REPO, str(other), []) == (0, 0)
    doc = json.loads((sm.mark_path(REPO, 1).parent / sm.REGISTERED_NAME).read_text())
    assert doc["approvals_dirs"] == [str(real), str(other)]


@pytest.mark.parametrize(
    "text",
    [
        "{",
        "[]",
        '{"schema": "sc-start-registered/v1", "repo": "ironbellyorg/ironclaude"}',
        '{"schema": "sc-start-registered/v1", "repo": "other/repo", "approvals_dirs": []}',
        '{"schema": "sc-start-registered/v1", "repo": "ironbellyorg/ironclaude",'
        ' "approvals_dirs": ["relative"]}',
    ],
)
def test_a_damaged_registered_file_does_not_count(text: str) -> None:
    folder = sm.mark_path(REPO, 1).parent
    folder.mkdir(parents=True)
    (folder / sm.REGISTERED_NAME).write_text(text)
    (folder / sm.REGISTERED_NAME).chmod(0o600)
    assert not sm.registered(REPO)
