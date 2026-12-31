"""`start-mark reserve` and `confirm`: the two steps of the hand start (issue 985)."""

from __future__ import annotations

import json
import multiprocessing as mp
import os
import signal
from pathlib import Path
from typing import Any

import pytest
from click.testing import CliRunner

from superclaude.cli.issue_pipeline import approval_record as ar
from superclaude.cli.issue_pipeline import handoff as ho
from superclaude.cli.issue_pipeline import start_mark as sm
from superclaude.cli.issue_pipeline.cli import issue_pipeline_group

REPO, ISSUE = "Owner/repo", 9
T = "2026-12-01T10:00:00Z"
WT = "/tmp/wt/issue-9"


def fields(**over: Any) -> dict[str, Any]:
    base: dict[str, Any] = {
        "repo": REPO,
        "issue": ISSUE,
        "stage": "implement",
        "level": "full",
        "worktree_path": WT,
        "worktree_key": "wt-key-9",
        "branch": "me/issue-9",
        "claim": {
            "operation_id": None,
            "session_id": "sess_1",
            "terminal": "term_1",
            "started_at": T,
        },
        "inputs": {
            name: {"path": f".dev/issues/9/{name}", "sha256": "ab" * 32}
            for name in ho.INPUT_NAMES
        },
        "worktree": {"status": "reused", "first_tab": "closed", "warnings": []},
        "outcome": "blocked",
        "reason": ho.MANUAL_CLAIM,
    }
    base.update(over)
    return base


def claim(root: Path, **over: Any) -> tuple[Path, str]:
    """A claim folder ``<root>/9`` holding one written record."""
    folder = root / str(ISSUE)
    folder.mkdir(parents=True, exist_ok=True)
    res = ho.create(folder, fields(**over))
    assert res["status"] == "written"
    return folder, res["handoff_id"]


@pytest.fixture
def registered(tmp_path: Path) -> Path:
    approvals = tmp_path / "approvals"
    ar.init_dir(approvals)
    ar.register_start_marks(approvals, REPO)
    return approvals


def reserve(folder: Path, hid: str, level: str = "full", path: str = WT) -> dict:
    return ho.reserve_hand_start(folder, ISSUE, hid, level, path)


def reason(call) -> str:
    with pytest.raises(ar.ApprovalError) as exc:
        call()
    return exc.value.reason


def refused(folder: Path, hid: str, **kwargs: str) -> str:
    """The word of a refused reserve, which must write no mark."""
    before = sm.read(REPO, ISSUE)
    word = reason(lambda: reserve(folder, hid, **kwargs))
    assert sm.read(REPO, ISSUE) == before
    return word


def record_of(folder: Path) -> dict:
    (record,) = ho.read_all(folder)
    return record


@pytest.mark.parametrize(
    "over",
    [
        {"outcome": "ready", "reason": None},
        {"reason": "next-steps-invalid"},
        {"outcome": "failed", "reason": ho.MANUAL_CLAIM},
    ],
)
def test_only_an_open_blocked_manual_claim_is_reserved(
    tmp_path: Path, registered, over: dict
) -> None:
    folder, hid = claim(tmp_path, **over)
    assert refused(folder, hid) == "record-not-manual-claim"


def test_no_open_record_and_a_different_id_are_refused(
    tmp_path: Path, registered
) -> None:
    folder, hid = claim(tmp_path)
    assert refused(folder, "0" * 32) == "record-not-manual-claim"
    ho.mark(folder, hid, 1, "settled", {})
    assert refused(folder, hid) == "record-not-manual-claim"


@pytest.mark.parametrize(
    ("stored", "asked", "allowed"),
    [
        ("worktree", "worktree", True),
        ("full", "full", True),
        ("full-submit", "full", True),
        ("full-submit", "worktree", False),
        ("worktree", "full", False),
        ("full", "worktree", False),
    ],
)
def test_the_level_must_match(
    tmp_path: Path, registered, stored: str, asked: str, allowed: bool
) -> None:
    folder, hid = claim(tmp_path, level=stored)
    if allowed:
        assert reserve(folder, hid, level=asked) == {"status": "reserved"}
    else:
        assert refused(folder, hid, level=asked) == "level-mismatch"


def test_the_path_must_be_the_same_real_worktree(tmp_path: Path, registered) -> None:
    real = tmp_path / "wt"
    real.mkdir()
    link = tmp_path / "link"
    link.symlink_to(real)
    folder, hid = claim(tmp_path, worktree_path=str(real))
    assert refused(folder, hid, path=str(tmp_path / "other")) == "path-mismatch"
    assert reserve(folder, hid, path=str(link)) == {"status": "reserved"}
    assert sm.read(REPO, ISSUE)["worktree_path"] == os.path.realpath(real)


def test_a_record_without_a_path_is_path_mismatch(tmp_path: Path, registered) -> None:
    folder, hid = claim(tmp_path, worktree_path=None, branch=None)
    assert refused(folder, hid) == "path-mismatch"


def test_reserved_leaves_a_sending_hand_mark_and_an_open_record(
    tmp_path: Path, registered
) -> None:
    folder, hid = claim(tmp_path)
    assert reserve(folder, hid) == {"status": "reserved"}
    mark = sm.read(REPO, ISSUE)
    assert (mark["owner"], mark["state"], mark["handoff_id"]) == (
        "hand",
        "sending",
        hid,
    )
    assert record_of(folder)["state"] == "handed-off"
    assert refused(folder, hid) == "start-exists"


def test_a_coordinator_mark_is_start_exists(tmp_path: Path, registered) -> None:
    folder, hid = claim(tmp_path)
    ar.adopt_create(registered, ISSUE, "plan", T, repo=REPO)
    assert refused(folder, hid) == "start-exists"


def test_an_invalid_mark_refuses(tmp_path: Path, registered) -> None:
    folder, hid = claim(tmp_path)
    path = sm.mark_path(REPO, ISSUE)
    path.write_text("{")
    assert reason(lambda: reserve(folder, hid)) == "start-mark-invalid"
    assert path.read_text() == "{"


@pytest.mark.parametrize(
    ("name", "text"),
    [
        ("worktree.json", json.dumps({"launch": {"at": T}})),
        ("worktree.json", "{"),
        ("launch-result.json", json.dumps({"hand_command": "orca agent launch"})),
        ("launch-result.json", "{"),  # a damaged saved result (R2:F5)
        ("launch-result.json", "[]"),
    ],
)
def test_an_earlier_start_in_the_claim_folder_refuses(
    tmp_path: Path, registered, name: str, text: str
) -> None:
    folder, hid = claim(tmp_path)
    (folder / name).write_text(text)
    assert refused(folder, hid) == "earlier-start"


def test_a_worktree_record_without_a_launch_entry_and_a_null_hand_command_pass(
    tmp_path: Path, registered
) -> None:
    folder, hid = claim(tmp_path)
    (folder / "worktree.json").write_text(json.dumps({"path": WT}))
    (folder / "launch-result.json").write_text(json.dumps({"hand_command": None}))
    assert reserve(folder, hid) == {"status": "reserved"}


def test_an_unregistered_repository_refuses(tmp_path: Path) -> None:
    folder, hid = claim(tmp_path)
    assert refused(folder, hid) == "not-registered"


def _reserver(folder: str, hid: str, start, out) -> None:
    start.wait(30)
    for _ in range(2000):
        word = None
        try:
            word = ho.reserve_hand_start(folder, ISSUE, hid, "full", WT)["status"]
        except ar.ApprovalError as exc:
            word = exc.reason
        if word != "lock-held":
            break
    out.put(word)


def _adopter(approvals: str, start, out) -> None:
    start.wait(30)
    try:
        out.put(ar.adopt_create(approvals, ISSUE, "plan", T, repo=REPO)["result"])
    except ar.ApprovalError as exc:
        out.put(exc.reason)


def _settler(folder: str, hid: str, start, out) -> None:
    start.wait(30)
    for _ in range(2000):
        try:
            word = ho.mark(folder, hid, 1, "settled", {})["status"]
        except ar.ApprovalError as exc:
            word = exc.reason
        if word != "lock-held":
            break
    out.put(word)


def together(*jobs: tuple) -> list[str]:
    """Run each ``(target, *args)`` in a forked process, all released at once."""
    ctx = mp.get_context("fork")
    start, outs, procs = ctx.Event(), [], []
    for target, *args in jobs:
        out = ctx.Queue()
        outs.append(out)
        procs.append(ctx.Process(target=target, args=(*args, start, out)))
    for proc in procs:
        proc.start()
    start.set()
    results = [out.get(timeout=30) for out in outs]
    for proc in procs:
        proc.join(30)
    return results


@pytest.mark.parametrize("attempt", range(5))
def test_two_overlapped_reserves_from_two_claim_folders_give_one_start(
    tmp_path: Path, registered, attempt: int
) -> None:
    one, first = claim(tmp_path / "a")
    two, second = claim(tmp_path / "b")
    results = together((_reserver, str(one), first), (_reserver, str(two), second))
    assert sorted(results) == ["reserved", "start-exists"]


def test_reserve_then_adopt_and_adopt_then_reserve_give_one_side_permission(
    tmp_path: Path, registered
) -> None:
    folder, hid = claim(tmp_path)
    reserve(folder, hid)
    call = lambda: ar.adopt_create(registered, ISSUE, "plan", T, repo=REPO)  # noqa: E731
    assert reason(call) == "hand-started"


def test_adopt_first_refuses_the_reserve(tmp_path: Path, registered) -> None:
    folder, hid = claim(tmp_path)
    assert (
        ar.adopt_create(registered, ISSUE, "plan", T, repo=REPO)["result"] == "created"
    )
    assert refused(folder, hid) == "start-exists"


@pytest.mark.parametrize("attempt", range(5))
def test_overlapped_reserve_and_adopt_give_exactly_one_side_permission(
    tmp_path: Path, registered, attempt: int
) -> None:
    folder, hid = claim(tmp_path)
    results = together((_reserver, str(folder), hid), (_adopter, str(registered)))
    assert results in (["reserved", "hand-started"], ["start-exists", "created"])


def test_a_settle_before_the_reserve_wins(tmp_path: Path, registered) -> None:
    folder, hid = claim(tmp_path)
    ho.mark(folder, hid, 1, "settled", {})
    assert refused(folder, hid) == "record-not-manual-claim"


def test_a_reserve_before_the_settle_wins(tmp_path: Path, registered) -> None:
    folder, hid = claim(tmp_path)
    reserve(folder, hid)
    assert reason(lambda: ho.mark(folder, hid, 1, "settled", {})) == "start-in-flight"


@pytest.mark.parametrize("attempt", range(5))
def test_overlapped_reserve_and_settle_give_exactly_one_winner(
    tmp_path: Path, registered, attempt: int
) -> None:
    folder, hid = claim(tmp_path)
    results = together((_reserver, str(folder), hid), (_settler, str(folder), hid))
    assert results in (
        ["reserved", "start-in-flight"],
        ["record-not-manual-claim", "written"],
    )


def test_confirm_marks_launched_and_settles_then_says_already(
    tmp_path: Path, registered
) -> None:
    folder, hid = claim(tmp_path)
    reserve(folder, hid)
    assert ho.confirm_hand_start(folder, ISSUE, hid) == {"status": "settled"}
    assert sm.read(REPO, ISSUE)["state"] == "launched"
    record = record_of(folder)
    assert (record["state"], record["revision"]) == ("settled", 2)
    assert ho.confirm_hand_start(folder, ISSUE, hid) == {"status": "already"}
    again = ho.confirm_hand_start(folder, ISSUE, hid, only_if_launched=True)
    assert again == {"status": "already"}
    assert record_of(folder)["revision"] == 2


def test_confirm_only_if_launched_refuses_a_sending_mark(
    tmp_path: Path, registered
) -> None:
    folder, hid = claim(tmp_path)
    reserve(folder, hid)
    call = lambda: ho.confirm_hand_start(folder, ISSUE, hid, True)  # noqa: E731
    assert reason(call) == "start-unconfirmed"
    assert sm.read(REPO, ISSUE)["state"] == "sending"
    assert record_of(folder)["state"] == "handed-off"


def test_confirm_refuses_no_mark_another_mark_and_a_damaged_one(
    tmp_path: Path, registered
) -> None:
    folder, hid = claim(tmp_path)
    call = lambda: ho.confirm_hand_start(folder, ISSUE, hid)  # noqa: E731
    assert reason(call) == "no-mark"
    sm.create(sm.hand_mark(REPO, ISSUE, "0" * 32, WT, T))
    assert reason(call) == "no-mark"
    sm.mark_path(REPO, ISSUE).write_text("{")
    assert reason(call) == "start-mark-invalid"
    assert record_of(folder)["state"] == "handed-off"


@pytest.mark.parametrize("target", ["set_launched", "_rewrite"])
def test_confirm_reports_a_failed_write(
    tmp_path: Path, registered, monkeypatch: pytest.MonkeyPatch, target: str
) -> None:
    folder, hid = claim(tmp_path)
    reserve(folder, hid)

    def fail(*_args: object) -> None:
        raise OSError("disk full")

    monkeypatch.setattr(sm if target == "set_launched" else ho, target, fail)
    assert reason(lambda: ho.confirm_hand_start(folder, ISSUE, hid)) == "write-failed"
    assert record_of(folder)["state"] == "handed-off"


def _confirm_then_die(folder: str, hid: str) -> None:
    def die(*_args: object) -> None:
        os.kill(os.getpid(), signal.SIGKILL)

    ho._rewrite = die  # the mark is already ``launched``; die before the settle
    ho.confirm_hand_start(folder, ISSUE, hid)


def test_a_crash_between_the_two_writes_is_finished_by_only_if_launched(
    tmp_path: Path, registered
) -> None:
    folder, hid = claim(tmp_path)
    reserve(folder, hid)
    proc = mp.get_context("fork").Process(
        target=_confirm_then_die, args=(str(folder), hid)
    )
    proc.start()
    proc.join(30)
    assert proc.exitcode == -signal.SIGKILL
    assert sm.read(REPO, ISSUE)["state"] == "launched"
    assert record_of(folder)["state"] == "handed-off"
    done = ho.confirm_hand_start(folder, ISSUE, hid, only_if_launched=True)
    assert done == {"status": "settled"}
    assert record_of(folder)["state"] == "settled"


def test_the_verbs_print_closed_results(tmp_path: Path, registered) -> None:
    folder, hid = claim(tmp_path)

    def run(*args: str):
        return CliRunner().invoke(issue_pipeline_group, ["start-mark", *args])

    named = [str(folder), "--issue", str(ISSUE), "--handoff-id", hid]
    low = run("reserve", *named, "--level", "worktree", "--path", WT)
    assert (low.exit_code, low.output.strip()) == (1, "refused:level-mismatch")
    early = run("confirm", *named)
    assert (early.exit_code, early.output.strip()) == (1, "refused:no-mark")
    made = run("reserve", *named, "--level", "full", "--path", WT)
    assert json.loads(made.output) == {"status": "reserved"}
    unsure = run("confirm", *named, "--only-if-launched")
    assert unsure.output.strip() == "refused:start-unconfirmed"
    done = run("confirm", *named)
    assert json.loads(done.output) == {"status": "settled"}
    assert json.loads(run("confirm", *named).output) == {"status": "already"}
    elsewhere = run(
        "confirm", str(tmp_path), "--issue", str(ISSUE), "--handoff-id", hid
    )
    assert elsewhere.output.strip() == "refused:issue-dir-mismatch"
