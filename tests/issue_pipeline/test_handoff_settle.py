"""The settle rules of the handoff record (issue 985): the eight rows, first match wins."""

from __future__ import annotations

import json
from pathlib import Path
from typing import Any

import pytest
from click.testing import CliRunner

from superclaude.cli.issue_pipeline import approval_record as ar
from superclaude.cli.issue_pipeline import handoff as ho
from superclaude.cli.issue_pipeline import start_mark as sm
from superclaude.cli.issue_pipeline.cli import issue_pipeline_group
from tests.issue_pipeline.test_handoff import T, make_record, put

REPO, ISSUE = "Owner/repo", 9
BACKSTOP = {"error_code": "person-settled"}
BY_HAND = {"status": "failed", "hand_command": "orca agent launch ..."}
CLEAN = {"claim": "pending", "reason": None, "by": None, "at": None}


def stored(folder: Path, **over: Any) -> tuple[str, Path]:
    doc = make_record(**over)
    path = put(folder, doc)
    ar.init_dir(path.parent)  # the folder lock that ``mark`` takes
    return doc["handoff_id"], path


def hand(hid: str, state: str) -> None:
    assert sm.create(sm.hand_mark(REPO, ISSUE, hid, "/tmp/wt/issue-9", T))
    if state == "launched":
        assert sm.set_launched(REPO, ISSUE, hid)


def coordinator(approvals: Path) -> None:
    assert sm.create(sm.coordinator_mark(REPO, ISSUE, str(approvals), T))


def broken_mark() -> None:
    path = sm.mark_path(REPO, ISSUE)
    path.parent.mkdir(parents=True)
    path.write_text("{")


def refused(folder: Path, hid: str, path: Path, sets: dict, revision: int = 1) -> str:
    """The refusal word of a settle; the record must be left as it was."""
    before = path.read_bytes()
    # HandoffError is an ApprovalError; a held approvals lock is raised as the base class
    with pytest.raises(ar.ApprovalError) as exc:
        ho.mark(folder, hid, revision, "settled", sets)
    assert path.read_bytes() == before
    return exc.value.reason


def settled(folder: Path, hid: str, sets: dict, revision: int = 1) -> None:
    res = ho.mark(folder, hid, revision, "settled", sets)
    assert (res["status"], res["state"]) == ("written", "settled")


def saved(folder: Path, value: object) -> None:
    text = value if isinstance(value, str) else json.dumps(value)
    (folder / "launch-result.json").write_text(text)


# every move to ``settled``: the three kinds of record that can make one
MOVES = {
    "ready-cleaned-up": {"state": "cleaned-up"},
    "blocked": {"outcome": "blocked", "reason": "manual-claim"},
    "failed": {"outcome": "failed", "reason": "w-worktree-create-failed"},
    "ready-handed-off": {},
}


@pytest.mark.parametrize("move", MOVES)
def test_row_1_an_invalid_mark_refuses_every_settle(tmp_path: Path, move: str) -> None:
    hid, path = stored(tmp_path, **MOVES[move])
    broken_mark()
    saved(tmp_path, "{")  # row 4 would match too; row 1 wins
    assert refused(tmp_path, hid, path, BACKSTOP) == "start-mark-invalid"


@pytest.mark.parametrize("move", MOVES)
def test_row_2_a_sending_hand_mark_refuses_every_settle(
    tmp_path: Path, move: str
) -> None:
    hid, path = stored(tmp_path, **MOVES[move])  # the worktree does not exist
    hand(hid, "sending")
    assert refused(tmp_path, hid, path, {}) == "start-in-flight"  # before row 3
    assert refused(tmp_path, hid, path, BACKSTOP) == "start-in-flight"


def test_row_2_is_only_for_this_records_id(tmp_path: Path) -> None:
    hid, _path = stored(tmp_path, **MOVES["blocked"])
    hand("0" * 32, "sending")
    settled(tmp_path, hid, {})


def test_row_3_a_ready_record_needs_the_person_settled_code(tmp_path: Path) -> None:
    hid, path = stored(tmp_path, approval_event_id="ev-1")
    saved(tmp_path, "{")
    for sets in ({}, {"error_code": "uncertain-launch"}):
        assert refused(tmp_path, hid, path, sets) == "settle-not-allowed"


@pytest.mark.parametrize("result", [BY_HAND, "{", "[]"])
def test_row_4_an_unconfirmed_hand_launch_refuses(
    tmp_path: Path, result: object
) -> None:
    hid, path = stored(tmp_path, approval_event_id="ev-1")
    saved(tmp_path, result)
    hand(hid, "launched")  # row 5 would allow; row 4 wins
    assert refused(tmp_path, hid, path, BACKSTOP) == "launch-uncertain"


@pytest.mark.parametrize(
    ("result", "record"),
    [
        (BY_HAND, {"launch": {"at": T}}),
        ({"status": "failed", "hand_command": None}, None),
        ({"status": "launched", "hand_command": None}, None),
    ],
    ids=["launch-entry", "no-hand-command", "launched"],
)
def test_row_4_does_not_match_a_saved_result_that_proves_no_unclear_start(
    tmp_path: Path, result: dict, record: dict | None
) -> None:
    hid, _path = stored(tmp_path)
    saved(tmp_path, result)
    if record:
        (tmp_path / "worktree.json").write_text(json.dumps(record))
    settled(tmp_path, hid, BACKSTOP)


def test_row_5_a_launched_hand_mark_allows_despite_coordinator_fields(
    tmp_path: Path,
) -> None:
    hid, _path = stored(tmp_path, approval_event_id="ev-1", coordinator_id="c-1")
    hand(hid, "launched")
    settled(tmp_path, hid, BACKSTOP)


@pytest.mark.parametrize(
    "over",
    [
        {"approval_event_id": "ev-1"},
        {"coordinator_id": "c-1"},
        {"cleanup": {**CLEAN, "claim": "retired"}},
        {"cleanup": {**CLEAN, "reason": "claim-not-idle"}},
        {"cleanup": {**CLEAN, "by": "c-1"}},
        {"cleanup": {**CLEAN, "at": T}},
    ],
    ids=["event", "coordinator", "claim", "reason", "by", "at"],
)
def test_row_6_each_sign_of_a_coordinator_alone_refuses(
    tmp_path: Path, over: dict
) -> None:
    hid, path = stored(tmp_path, **over)
    assert refused(tmp_path, hid, path, BACKSTOP) == "coordinator-active"


def test_row_6_the_start_intent_file_alone_refuses(tmp_path: Path) -> None:
    hid, path = stored(tmp_path)
    assert ho.create_start_intent(tmp_path, hid)
    assert refused(tmp_path, hid, path, BACKSTOP) == "coordinator-active"


def test_row_6_counts_a_field_set_by_the_settle_itself(tmp_path: Path) -> None:
    hid, path = stored(tmp_path)
    sets = {**BACKSTOP, "coordinator_id": "c-1"}
    assert refused(tmp_path, hid, path, sets) == "coordinator-active"


def _approvals(tmp_path: Path, state: str) -> Path:
    d = tmp_path / "approvals"
    ar.init_dir(d)
    ar.adopt_create(d, ISSUE, "plan", T, repo=REPO)  # also writes the mark
    if state != "reserved":
        ar.adopt_mark(d, ISSUE, "plan", "started", "ctx_1", T)
    if state == "settled":
        ar.adopt_mark(d, ISSUE, "plan", "settled", "ctx_1", T)
    return d


@pytest.mark.parametrize("state", ["reserved", "started"])
def test_row_7_an_unsettled_adoption_row_refuses(tmp_path: Path, state: str) -> None:
    hid, path = stored(tmp_path)
    _approvals(tmp_path, state)
    assert refused(tmp_path, hid, path, BACKSTOP) == "coordinator-active"


@pytest.mark.parametrize("damage", ["gone", "bad-row"])
def test_row_7_an_unreadable_approvals_folder_refuses(
    tmp_path: Path, damage: str
) -> None:
    hid, path = stored(tmp_path)
    if damage == "gone":
        coordinator(tmp_path / "nowhere")
    else:
        d = _approvals(tmp_path, "settled")
        (d / f"adoption-{ISSUE}-research.json").write_text("{")
    assert refused(tmp_path, hid, path, BACKSTOP) == "coordinator-active"


def test_row_7_a_held_approvals_lock_says_retry(tmp_path: Path) -> None:
    from superclaude.cli.issue_watch.record import FileStore

    hid, path = stored(tmp_path)
    d = _approvals(tmp_path, "settled")
    with FileStore(d).lock():
        assert refused(tmp_path, hid, path, BACKSTOP) == "lock-held"


def test_row_8_settled_rows_and_no_sign_of_a_coordinator_allow(tmp_path: Path) -> None:
    hid, _path = stored(tmp_path)
    _approvals(tmp_path, "settled")
    settled(tmp_path, hid, BACKSTOP)


def test_row_8_with_no_mark_at_all(tmp_path: Path) -> None:
    hid, _path = stored(tmp_path)
    settled(tmp_path, hid, BACKSTOP)


@pytest.mark.parametrize("move", ["blocked", "failed", "ready-cleaned-up"])
def test_other_records_settle_as_before_whatever_a_coordinator_wrote(
    tmp_path: Path, move: str
) -> None:
    hid, _path = stored(
        tmp_path, approval_event_id="ev-1", coordinator_id="c-1", **MOVES[move]
    )
    saved(tmp_path, "{")
    settled(tmp_path, hid, {})


@pytest.mark.parametrize(
    ("key", "value"),
    [
        ("approval_event_id", "ev-2"),
        ("coordinator_id", "c-2"),
        ("cleanup.claim", "retired"),
        ("cleanup.reason", "claim-not-idle"),
        ("cleanup.by", "c-2"),
        ("cleanup.at", T),
    ],
)
def test_a_settled_record_refuses_the_coordinators_keys(
    tmp_path: Path, key: str, value: str
) -> None:
    hid, path = stored(tmp_path, state="settled")
    for to_state in (None, "settled", "cleaned-up"):
        before = path.read_bytes()
        with pytest.raises(ho.HandoffError) as exc:
            ho.mark(tmp_path, hid, 1, to_state, {key: value})
        assert exc.value.reason == "already-settled"
        assert path.read_bytes() == before


def test_a_settled_record_still_takes_the_backup_state(tmp_path: Path) -> None:
    hid, path = stored(tmp_path, state="settled")
    res = ho.mark(tmp_path, hid, 1, None, {"cleanup.backup": "verified"})
    assert res["status"] == "written"
    assert json.loads(path.read_text())["cleanup"]["backup"] == "verified"


def test_the_coordinator_walk_still_works_under_its_own_mark(tmp_path: Path) -> None:
    """H3, H5, H7, H9 and H10 on an open record, ending in the two settles."""
    hid, _path = stored(tmp_path)
    d = _approvals(tmp_path, "reserved")
    ho.mark(tmp_path, hid, 1, None, {"approval_event_id": "ev-1"})
    ho.mark(tmp_path, hid, 2, None, {"cleanup.claim": "retired"})
    execution = {"execution.nonce": "a" * 32, "execution.start_intent_id": "i-1"}
    ho.mark(tmp_path, hid, 3, "start-reserved", execution)
    ar.adopt_mark(d, ISSUE, "plan", "started", "ctx_1", T)
    started = {"execution.dispatch_id": "ctx_1", "execution.run_id": "run_1"}
    ho.mark(tmp_path, hid, 4, "coordinator-agent-started", started)
    ho.mark(tmp_path, hid, 5, "cleaned-up", {})
    ar.adopt_mark(d, ISSUE, "plan", "settled", "ctx_1", T)
    settled(tmp_path, hid, {}, revision=6)


def test_the_persons_backstop_command(tmp_path: Path) -> None:
    folder = tmp_path / str(ISSUE)
    folder.mkdir()
    hid, path = stored(folder)

    def run(*extra: str):
        return CliRunner().invoke(
            issue_pipeline_group,
            ["handoff-mark", str(folder), "--issue", str(ISSUE), "--handoff-id", hid,
             "--expect-revision", "1", "--to", "settled", *extra],
        )  # fmt: skip

    bare = run()
    assert (bare.exit_code, bare.output.strip()) == (1, "refused:settle-not-allowed")
    done = run("--set", "error_code=person-settled")
    assert done.exit_code == 0, done.output
    record = json.loads(path.read_text())
    assert (record["state"], record["error_code"]) == ("settled", "person-settled")
