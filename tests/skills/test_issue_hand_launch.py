"""The hand launch against the handoff record and the start mark (issue 985).

The fake Orca records every start call; the tests count them. "Real" scenes run the
real ``handoff-show`` and ``start-mark`` verbs through the ``superclaude`` stub, with
start marks under the test's temporary account home.
"""

from __future__ import annotations

import json
import signal
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

import pytest

from superclaude.cli.issue_pipeline import approval_record, handoff, start_mark
from tests.skills import test_issue_orca_worktree as t

# Fixtures of the launch tests, shared rather than copied.
home = t.home
fake_orca = t.fake_orca
git_repo = t.git_repo
issue_dir = t.issue_dir

REPO, NUMBER = t.REPO, t.NUMBER
AT = "2026-12-01T00:00:00Z"
LAUNCH = {"stdout": t.LAUNCH_OK}


def pendings(fake: t.FakeOrca) -> list[Path]:
    folder = t.pending_dir(fake)
    return sorted(folder.iterdir()) if folder.exists() else []


def states(folder: Path) -> list[str]:
    return [r["state"] for r in handoff.read_all(folder)]


def nothing_sent(fake: t.FakeOrca, data: dict, word: str) -> None:
    assert data["status"] == "failed" and data["warning"] == "W-LAUNCH-FAILED", data
    assert data["detail"].startswith(f"{word}:"), data["detail"]
    assert data["hand_command"] is None
    assert t.launch_calls(fake) == []
    assert pendings(fake) == []


def mark_hand(hid: str, wt: Path, launched: bool) -> None:
    assert start_mark.create(start_mark.hand_mark(REPO, NUMBER, hid, str(wt), AT))
    if launched:
        assert start_mark.set_launched(REPO, NUMBER, hid)


def test_a_hand_launch_starts_once_and_closes_the_handoff(
    fake_orca: t.FakeOrca, git_repo: Path, issue_dir: Path
) -> None:
    wt, real = t.real_scene(fake_orca, git_repo, issue_dir)
    data = t.run_launch(fake_orca, git_repo, issue_dir, **real)
    assert data["status"] == "launched", data
    assert len(t.launch_calls(fake_orca)) == 1
    assert states(issue_dir) == ["settled"]
    mark = start_mark.read(REPO, NUMBER)
    assert (mark["owner"], mark["state"]) == ("hand", "launched")
    assert "launch" in t.read_record(issue_dir)
    assert [
        c[1] if c[0] == "start-mark" else c[0] for c in fake_orca.pipeline_calls()
    ] == [
        "handoff-show",
        "show",
        "reserve",
        "confirm",
    ]
    # the issue number travels as one argument
    assert all(
        f"--issue={NUMBER}" in c
        for c in fake_orca.pipeline_calls()
        if "show" not in c[:2]
    )


def test_a_full_submit_claim_is_hand_launched_at_full(
    fake_orca: t.FakeOrca, git_repo: Path, issue_dir: Path
) -> None:
    _wt, real = t.real_scene(fake_orca, git_repo, issue_dir, level="full-submit")
    data = t.run_launch(fake_orca, git_repo, issue_dir, "full", **real)
    assert data["status"] == "launched", data
    (pending,) = pendings(fake_orca)
    assert pending.read_text() == "full"  # never the push permission


# --- every refusal sends nothing ------------------------------------------------


def _gate_scene(
    fake: t.FakeOrca, git_repo: Path, issue_dir: Path, **record: object
) -> tuple[Path, dict[str, str]]:
    """A real scene whose stored record is replaced by one with ``record`` changes."""
    wt, real = t.real_scene(fake, git_repo, issue_dir)
    for path in (issue_dir / "handoff").glob("*.json"):
        path.unlink()
    record.setdefault("level", "full")
    level = record.pop("level")
    path_of = record.pop("path", wt)
    t.manual_claim(issue_dir, path_of, level, **record)
    return wt, real


@pytest.mark.parametrize(
    ("record", "word"),
    [
        ({"outcome": "ready", "reason": None}, "record-not-manual-claim"),
        ({"reason": "next-steps-invalid"}, "record-not-manual-claim"),
        ({"level": "worktree"}, "level-mismatch"),
        ({"path": Path("/somewhere/else")}, "path-mismatch"),
    ],
)
def test_the_handoff_gate_refuses(
    fake_orca: t.FakeOrca,
    git_repo: Path,
    issue_dir: Path,
    record: dict,
    word: str,
) -> None:
    _wt, real = _gate_scene(fake_orca, git_repo, issue_dir, **record)
    data = t.run_launch(fake_orca, git_repo, issue_dir, **real)
    nothing_sent(fake_orca, data, word)
    assert start_mark.read(REPO, NUMBER) is None
    assert states(issue_dir) == ["handed-off"]


def test_no_open_record_refuses(
    fake_orca: t.FakeOrca, git_repo: Path, issue_dir: Path
) -> None:
    _wt, real = t.real_scene(fake_orca, git_repo, issue_dir)
    (record,) = handoff.read_all(issue_dir)
    handoff.mark(issue_dir, record["handoff_id"], 1, "settled", {})
    data = t.run_launch(fake_orca, git_repo, issue_dir, **real)
    nothing_sent(fake_orca, data, "no-open-record")


def test_submit_is_not_allowed(
    fake_orca: t.FakeOrca, git_repo: Path, issue_dir: Path
) -> None:
    _wt, real = t.real_scene(fake_orca, git_repo, issue_dir, level="full-submit")
    data = t.run_launch(fake_orca, git_repo, issue_dir, submit=True, **real)
    nothing_sent(fake_orca, data, "submit-not-allowed")


@pytest.mark.parametrize(
    ("answer", "word"),
    [
        (
            {"stdout": t.terminals(t.terminal_row(), t.terminal_row("term_a", agentIdentity="claude"))},
            "agent-present",
        ),
        ({"rc": 1, "stderr": "boom\n"}, "agent-list-unavailable"),
        ({"stdout": "not json"}, "agent-list-unavailable"),
        ({"stdout": {"ok": False, "result": {"terminals": []}}}, "agent-list-unavailable"),
        ({"stdout": {"ok": True, "result": {}}}, "agent-list-unavailable"),
    ],
)  # fmt: skip
def test_the_agent_list_refuses(
    fake_orca: t.FakeOrca,
    git_repo: Path,
    issue_dir: Path,
    answer: dict,
    word: str,
) -> None:
    _wt, real = t.real_scene(fake_orca, git_repo, issue_dir)
    fake_orca.respond("terminal-list", answer)
    data = t.run_launch(fake_orca, git_repo, issue_dir, **real)
    nothing_sent(fake_orca, data, word)
    assert start_mark.read(REPO, NUMBER) is None


def test_an_unregistered_repository_refuses_and_removes_the_pending_record(
    fake_orca: t.FakeOrca, git_repo: Path, issue_dir: Path
) -> None:
    _wt, real = t.real_scene(fake_orca, git_repo, issue_dir)
    (start_mark.mark_path(REPO, 1).parent / start_mark.REGISTERED_NAME).unlink()
    data = t.run_launch(fake_orca, git_repo, issue_dir, **real)
    nothing_sent(fake_orca, data, "not-registered")
    assert "start-mark register" in data["detail"]


def test_a_coordinator_mark_is_start_exists(
    fake_orca: t.FakeOrca, git_repo: Path, issue_dir: Path
) -> None:
    _wt, real = t.real_scene(fake_orca, git_repo, issue_dir)
    approvals = issue_dir.parent / "approvals"
    approval_record.adopt_create(approvals, NUMBER, "plan", AT, repo=REPO)
    data = t.run_launch(fake_orca, git_repo, issue_dir, **real)
    nothing_sent(fake_orca, data, "start-exists")
    assert "A hand start was sent" not in data["detail"]


@pytest.mark.parametrize("launched", [True, False])
def test_start_exists_for_a_hand_mark_says_when_where_and_how_sure(
    fake_orca: t.FakeOrca, git_repo: Path, issue_dir: Path, launched: bool
) -> None:
    wt, real = t.real_scene(fake_orca, git_repo, issue_dir)
    mark_hand("0" * 32, wt, launched)  # an earlier claim's hand start
    data = t.run_launch(fake_orca, git_repo, issue_dir, **real)
    nothing_sent(fake_orca, data, "start-exists")
    assert f"A hand start was sent at {AT} for {wt}." in data["detail"]
    how = "It was confirmed." if launched else "so an agent may be running."
    assert how in data["detail"]


@pytest.mark.parametrize(
    "saved", [json.dumps({"hand_command": "orca agent launch x"}), "{"]
)
def test_an_earlier_unclear_start_is_refused_and_its_file_left_alone(
    fake_orca: t.FakeOrca, git_repo: Path, issue_dir: Path, saved: str
) -> None:
    _wt, real = t.real_scene(fake_orca, git_repo, issue_dir)
    (issue_dir / "launch-result.json").write_text(saved)
    data = t.run_launch(fake_orca, git_repo, issue_dir, **real)
    nothing_sent(fake_orca, data, "earlier-start")
    assert (issue_dir / "launch-result.json").read_text() == saved


@pytest.mark.parametrize(
    "saved",
    [b'{"hand_comm\xffand": "orca agent launch x"}', b"[" * 100_000],
    ids=["bad-byte", "too-deep"],
)
def test_a_damaged_saved_result_is_never_rewritten_so_no_rerun_starts(
    fake_orca: t.FakeOrca, git_repo: Path, issue_dir: Path, saved: bytes
) -> None:
    _wt, real = t.real_scene(fake_orca, git_repo, issue_dir)
    (issue_dir / "launch-result.json").write_bytes(saved)
    for _run in range(2):
        data = t.run_launch(fake_orca, git_repo, issue_dir, **real)
        nothing_sent(fake_orca, data, "earlier-start")
        assert (issue_dir / "launch-result.json").read_bytes() == saved


@pytest.mark.parametrize("verb", ["handoff-show", "show"])
def test_already_launched_says_when_the_close_could_not_be_checked(
    fake_orca: t.FakeOrca, git_repo: Path, issue_dir: Path, verb: str
) -> None:
    wt = t.launch_scene(fake_orca, git_repo, issue_dir)
    entry = {"level": "full", "submit": False, "at": AT}
    (issue_dir / "worktree.json").write_text(
        json.dumps({"path": str(wt), "status": "created", "launch": entry})
    )
    data = t.run_launch(fake_orca, git_repo, issue_dir, FAKE_BROKEN=f"{verb}:exit")
    assert data["status"] == "already_launched", data
    assert "could not be checked or closed (superclaude-failed)" in data["detail"]
    assert "run launch again to finish the close" in data["detail"]
    assert t.launch_calls(fake_orca) == []
    clean = t.run_launch(fake_orca, git_repo, issue_dir)
    assert "could not be checked" not in clean["detail"]


def test_a_damaged_mark_refuses(
    fake_orca: t.FakeOrca, git_repo: Path, issue_dir: Path
) -> None:
    _wt, real = t.real_scene(fake_orca, git_repo, issue_dir)
    start_mark.mark_path(REPO, NUMBER).write_text("{")
    data = t.run_launch(fake_orca, git_repo, issue_dir, **real)
    nothing_sent(fake_orca, data, "start-mark-invalid")


@pytest.mark.parametrize("verb", ["handoff-show", "show", "reserve"])
@pytest.mark.parametrize("how", ["exit", "garbage", "sleep"])
def test_a_failing_superclaude_call_sends_nothing(
    fake_orca: t.FakeOrca, git_repo: Path, issue_dir: Path, verb: str, how: str
) -> None:
    t.launch_scene(fake_orca, git_repo, issue_dir)
    env = {"FAKE_BROKEN": f"{verb}:{how}"}
    if how == "sleep":
        env["SC_ORCA_TIMEOUT"] = "3"
    data = t.run_launch(fake_orca, git_repo, issue_dir, **env)
    nothing_sent(fake_orca, data, "superclaude-failed")


# --- after the send ---------------------------------------------------------------


def test_a_failed_confirm_says_the_agent_started_and_a_rerun_closes(
    fake_orca: t.FakeOrca, git_repo: Path, issue_dir: Path
) -> None:
    _wt, real = t.real_scene(fake_orca, git_repo, issue_dir)
    data = t.run_launch(
        fake_orca, git_repo, issue_dir, FAKE_BROKEN="confirm:exit", **real
    )
    assert data["status"] == "launched", data
    assert "the agent started" in data["detail"]
    assert "run launch again to finish the close" in data["detail"]
    assert "launch" in t.read_record(issue_dir)  # record_launch still ran
    assert states(issue_dir) == ["handed-off"]
    again = t.run_launch(fake_orca, git_repo, issue_dir, **real)
    assert again["status"] == "already_launched", again
    assert states(issue_dir) == ["settled"]
    assert start_mark.read(REPO, NUMBER)["state"] == "launched"
    assert len(t.launch_calls(fake_orca)) == 1


def test_a_launched_mark_with_an_open_record_is_closed_with_only_if_launched(
    fake_orca: t.FakeOrca, git_repo: Path, issue_dir: Path
) -> None:
    wt, real = t.real_scene(fake_orca, git_repo, issue_dir)
    (record,) = handoff.read_all(issue_dir)
    mark_hand(record["handoff_id"], wt, launched=True)
    data = t.run_launch(fake_orca, git_repo, issue_dir, **real)
    assert data["status"] == "already_launched", data
    assert states(issue_dir) == ["settled"]
    (confirm,) = [c for c in fake_orca.pipeline_calls() if "confirm" in c]
    assert confirm[-1] == "--only-if-launched"
    assert t.launch_calls(fake_orca) == []


def test_a_sending_mark_without_a_launch_entry_is_never_confirmed(
    fake_orca: t.FakeOrca, git_repo: Path, issue_dir: Path
) -> None:
    wt, real = t.real_scene(fake_orca, git_repo, issue_dir)
    (record,) = handoff.read_all(issue_dir)
    mark_hand(record["handoff_id"], wt, launched=False)
    data = t.run_launch(fake_orca, git_repo, issue_dir, **real)
    nothing_sent(fake_orca, data, "start-exists")
    assert not [c for c in fake_orca.pipeline_calls() if "confirm" in c]
    assert states(issue_dir) == ["handed-off"]


@pytest.mark.parametrize(
    ("crash", "sent_by_first"),
    [
        ("before:reserve", 0),  # after the pending record
        ("after:reserve", 0),  # after the mark
        ("before:confirm", 1),  # after the send
        ("after:confirm", 1),  # after the close, before the launch entry
    ],
)
def test_a_crash_after_each_write_then_a_rerun_starts_at_most_once(
    fake_orca: t.FakeOrca,
    git_repo: Path,
    issue_dir: Path,
    crash: str,
    sent_by_first: int,
) -> None:
    _wt, real = t.real_scene(fake_orca, git_repo, issue_dir)
    args = ["launch", "--number", str(NUMBER), "--source", str(issue_dir)]
    env = fake_orca.env(SC_ORCA_SHIM_INTERVAL="0", FAKE_CRASH=crash, **real)
    proc = t.run_script(*args, "--level", "full", env=env, cwd=git_repo)
    assert proc.returncode == -signal.SIGKILL, proc.stderr
    assert len(t.launch_calls(fake_orca)) == sent_by_first
    again = t.run_launch(fake_orca, git_repo, issue_dir, **real)
    assert again["status"] in ("launched", "already_launched", "failed"), again
    assert len(t.launch_calls(fake_orca)) <= 1
    # a crash before the mark leaves nothing behind: the rerun is the one start
    assert len(t.launch_calls(fake_orca)) == (1 if crash != "after:reserve" else 0)


def test_two_overlapped_launches_from_two_claim_folders_start_once(
    fake_orca: t.FakeOrca, git_repo: Path, issue_dir: Path, tmp_path: Path
) -> None:
    wt, real = t.real_scene(fake_orca, git_repo, issue_dir)
    other = tmp_path / "second-claim" / str(NUMBER)
    other.mkdir(parents=True)
    for name in ("worktree.json", "launch-prompt.md"):
        (other / name).write_bytes((issue_dir / name).read_bytes())
    t.manual_claim(other, wt, claim={**_claim(), "started_at": "2026-12-02T00:00:00Z"})
    fake_orca.respond("agent-launch", {**LAUNCH, "sleep": 2})
    with ThreadPoolExecutor(2) as pool:
        results = list(
            pool.map(
                lambda source: t.run_launch(fake_orca, git_repo, source, **real),
                [issue_dir, other],
            )
        )
    assert len(t.launch_calls(fake_orca)) == 1, results
    assert sorted(r["status"] for r in results) in (
        ["failed", "launched"],
        ["already_launched", "launched"],
    )


def _claim() -> dict:
    return {
        "operation_id": None,
        "session_id": "sess_2",
        "terminal": "term_2",
        "started_at": AT,
    }


def test_enforce_refuses_an_earlier_launch_entry_and_writes_nothing(
    fake_orca: t.FakeOrca, git_repo: Path, issue_dir: Path
) -> None:
    wt = t.launch_scene(fake_orca, git_repo, issue_dir)
    entry = {"level": "full", "submit": False, "at": AT}
    (issue_dir / "worktree.json").write_text(
        json.dumps({"path": str(wt), "status": "created", "launch": entry})
    )
    before = t.tree_listing(issue_dir)
    data = t.run_enforce(fake_orca, git_repo, issue_dir, "full")
    assert data["status"] == "failed" and data["warning"] == "W-LAUNCH-FAILED"
    assert data["detail"].startswith("already-launched:")
    assert t.tree_listing(issue_dir) == before
    assert fake_orca.calls() == [] and pendings(fake_orca) == []


def test_the_texts_never_offer_a_command_or_a_way_to_launch_again() -> None:
    script = t.SCRIPT.read_text()
    assert "remove the launch entry" not in script
    assert "launch entry from" not in script
    assert "hand_command=" not in script
    assert "shlex.join" not in script
