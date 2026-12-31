"""Issue 788: a lost ``worker-start`` reply starts nothing twice.

The scenario walks duties H6 to H9 of the coordinator's Handoff duty
(``src/superclaude/core/WORKER-CONTRACT.md``) through the helpers only: the
lost reply of ``worker-start`` and the ``worker-list`` read-back are simulated
by calling the helpers in the order the coordinator would, with a literal
Dispatch id. What this file shows is that every helper the coordinator
consults refuses a second start. It does not call Orca, the CLI verbs or the
coordinator itself. The adoption key is fixed at (issue 788, stage
``implement``) on every call, so the test cannot show where the coordinator
takes its stage string from. The recovery lookup through ``by-dispatch/`` is
test-side code: no shipped routine reads that folder.
"""

from __future__ import annotations

import json
from pathlib import Path
from typing import Any

import pytest
from click.testing import CliRunner

from superclaude.cli.issue_pipeline import approval_record as ar
from superclaude.cli.issue_pipeline import handoff as ho
from superclaude.cli.issue_pipeline.cli import issue_pipeline_group

ISSUE = 788
STAGE = "implement"
T = "2026-12-01T10:00:00Z"
H = "ab" * 32
NONCE = "0123456789abcdef" * 2
# One constant for both reservation marks, so the second mark is the same
# call as the first and its refusal cannot come from a different set.
RESERVE = {
    "cleanup.claim": "retired",
    "cleanup.by": "coord_1",
    "cleanup.at": T,
    "execution.nonce": NONCE,
    "execution.start_intent_id": "intent_1",
}


def _fields() -> dict[str, Any]:
    return {
        "repo": "Owner/repo",
        "issue": ISSUE,
        "stage": STAGE,
        "level": "full",
        "worktree_path": "/tmp/wt/issue-788",
        "worktree_key": "wt-key-788",
        "branch": "me/issue-788",
        "claim": {
            "operation_id": None,
            "session_id": "sess_1",
            "terminal": "term_1",
            "started_at": T,
        },
        "inputs": {
            name: {"path": f".dev/issues/788/{name}", "sha256": H}
            for name in ho.INPUT_NAMES
        },
        "worktree": {"status": "reused", "first_tab": "closed", "warnings": []},
        "outcome": "ready",
        "reason": None,
    }


def _reach_lost_reply(tmp_path: Path) -> tuple[Path, Path, str]:
    """Walk H6 and H7, then lose the ``worker-start`` reply (H8).

    Returns the issue folder, the approvals folder and the handoff id. It stops
    at the lost reply: nothing here is a second wake.
    """
    issue_dir = tmp_path / "788"
    approvals = tmp_path / "approvals"
    ar.init_dir(approvals)

    created = ho.create(issue_dir, _fields())
    assert created["status"] == "written"
    hid = created["handoff_id"]

    # H6: the adoption row is the one reservation; only `created` may start.
    assert (
        ar.adopt_create(approvals, ISSUE, STAGE, T, repo="IronbellyOrg/IronClaude")[
            "result"
        ]
        == "created"
    )

    # H7: the start intent and the move to start-reserved are one mark.
    reserved = ho.mark(issue_dir, hid, 1, "start-reserved", RESERVE)
    assert (reserved["status"], reserved["revision"]) == ("written", 2)

    # H8: `worker-start` did not report ready.
    marked = ar.adopt_mark(approvals, ISSUE, STAGE, "uncertain", None, T)
    assert marked["row"]["state"] == "uncertain"
    return issue_dir, approvals, hid


def _intents(issue_dir: Path) -> list[Path]:
    return sorted((issue_dir / "handoff").glob("*.start-intent"))


def test_a_lost_worker_start_reply_blocks_a_second_start(tmp_path: Path) -> None:
    issue_dir, approvals, hid = _reach_lost_reply(tmp_path)

    # Second coordinator wake: every helper it consults refuses a second start.
    with pytest.raises(ar.ApprovalError) as adopt:
        ar.adopt_create(approvals, ISSUE, STAGE, T, repo="IronbellyOrg/IronClaude")
    assert adopt.value.reason == "uncertain-launch"

    assert ho.create_start_intent(issue_dir, hid) is False

    # The same-state branch of `_check_move` refuses a mark that carries
    # execution keys; this is not the start-intent guard (which returns
    # `blocked` and never raises), so the intent is checked on its own above.
    with pytest.raises(ho.HandoffError) as mark:
        ho.mark(issue_dir, hid, 2, "start-reserved", RESERVE)
    assert mark.value.reason == "execution-key-misplaced"

    # The handoff did not move and nothing was read back from Orca.
    (record,) = ho.read_all(issue_dir)
    assert (record["state"], record["revision"]) == ("start-reserved", 2)
    assert record["execution"]["dispatch_id"] is None
    assert len(_intents(issue_dir)) == 1
    assert not (issue_dir / "handoff" / "by-dispatch").exists()

    # The adoption row is still the one record, and it is still uncertain.
    row = ar.adopt_show(approvals, ISSUE, STAGE)
    assert (row["state"], row["dispatch_id"]) == ("uncertain", None)
    assert sorted(p.name for p in approvals.iterdir()) == [
        f"adoption-{ISSUE}-{STAGE}.json",
        "lock",
    ]


def test_recovery_after_a_lost_reply_finds_the_dispatch_and_starts_nothing(
    tmp_path: Path,
) -> None:
    issue_dir, approvals, hid = _reach_lost_reply(tmp_path)

    # H9: `worker-list` shows exactly one Dispatch (a literal here); the
    # coordinator settles the row first, then the handoff, which writes the
    # by-dispatch pointer.
    dispatch = "ctx_788"
    settled = ar.adopt_mark(approvals, ISSUE, STAGE, "started", dispatch, T)
    assert settled["row"]["state"] == "started"
    moved = ho.mark(
        issue_dir,
        hid,
        2,
        "coordinator-agent-started",
        {"execution.dispatch_id": dispatch, "execution.run_id": "run_788"},
    )
    assert (moved["status"], moved["state"]) == ("written", "coordinator-agent-started")

    # Recovery lookup, from cold reads: the adoption row names the Dispatch,
    # the pointer file named by that Dispatch holds only the handoff id, and
    # that id finds the handoff record. The lookup is test-side code.
    row = ar.adopt_show(approvals, ISSUE, STAGE)
    assert (row["state"], row["dispatch_id"]) == ("started", dispatch)
    pointer = issue_dir / "handoff" / "by-dispatch" / row["dispatch_id"]
    assert [p.name for p in pointer.parent.iterdir()] == [dispatch]
    pointer_text = pointer.read_text()
    assert pointer_text == f"{hid}\n"
    (found,) = [
        record
        for record in ho.read_all(issue_dir)
        if record["handoff_id"] == pointer_text.strip()
    ]
    assert found["issue"] == ISSUE
    assert found["execution"]["dispatch_id"] == row["dispatch_id"] == dispatch

    # Third wake: nothing can start again.
    with pytest.raises(ar.ApprovalError) as adopt:
        ar.adopt_create(approvals, ISSUE, STAGE, T, repo="IronbellyOrg/IronClaude")
    assert adopt.value.reason == "already-started"
    with pytest.raises(ar.ApprovalError) as again:
        ar.adopt_mark(approvals, ISSUE, STAGE, "started", dispatch, T)
    assert again.value.reason == "bad-move"
    assert ho.create_start_intent(issue_dir, hid) is False
    assert len(_intents(issue_dir)) == 1
    assert sorted(p.name for p in approvals.iterdir()) == [
        f"adoption-{ISSUE}-{STAGE}.json",
        "lock",
    ]


# --- issue 1626 Task 9: a second round after the first is settled (green-only) ------------------


def _settle_first_round(issue_dir: Path, approvals: Path, hid: str) -> None:
    """Walk the first record H7 to H10: start-reserved, started, cleaned-up, settled."""
    dispatch = "ctx_788"
    ho.mark(issue_dir, hid, 1, "start-reserved", RESERVE)
    ar.adopt_mark(approvals, ISSUE, STAGE, "started", dispatch, T)
    ho.mark(
        issue_dir,
        hid,
        2,
        "coordinator-agent-started",
        {"execution.dispatch_id": dispatch, "execution.run_id": "run_788"},
    )
    ho.mark(issue_dir, hid, 3, "cleaned-up")
    # H10: the adoption row first, then the handoff
    done = ar.adopt_mark(approvals, ISSUE, STAGE, "settled", dispatch, T)
    assert (done["result"], done["round"]) == ("marked", 1)
    final = ho.mark(issue_dir, hid, 4, "settled")
    assert (final["status"], final["state"]) == ("written", "settled")


def test_a_second_handoff_after_a_settled_first_one_reserves_round_2(
    tmp_path: Path,
) -> None:
    issue_dir = tmp_path / "788"
    approvals = tmp_path / "approvals"
    ar.init_dir(approvals)
    first = ho.create(issue_dir, _fields())
    assert first["status"] == "written"
    hid = first["handoff_id"]
    assert (
        ar.adopt_create(approvals, ISSUE, STAGE, T, repo="IronbellyOrg/IronClaude")[
            "round"
        ]
        == 1
    )
    _settle_first_round(issue_dir, approvals, hid)

    # a later claim of the same issue and stage: a different claim.started_at gives a
    # different handoff id (the id hashes it), and a record is only created once the
    # earlier one is settled
    later = _fields()
    later["claim"]["started_at"] = "2026-12-02T10:00:00Z"
    second = ho.create(issue_dir, later)
    assert second["status"] == "written" and second["handoff_id"] != hid

    made = ar.adopt_create(approvals, ISSUE, STAGE, T, repo="IronbellyOrg/IronClaude")
    assert (made["result"], made["round"], made["row"]["round"]) == ("created", 2, 2)
    assert sorted(p.name for p in approvals.iterdir()) == [
        f"adoption-{ISSUE}-{STAGE}.json",
        f"adoption-{ISSUE}-{STAGE}.r2.json",
        "lock",
    ]
    assert ar.adopt_show(approvals, ISSUE, STAGE)["state"] == "reserved"


def test_the_adopt_create_verb_opens_round_2_and_still_refuses_the_same_round(
    tmp_path: Path,
) -> None:
    approvals = tmp_path / "approvals"
    ar.init_dir(approvals)
    runner = CliRunner()
    base = [str(approvals), "--issue", str(ISSUE), "--stage", STAGE]

    def run(*args: str):
        if args[0] == "adopt-create":
            args = (*args, "--repo", "IronbellyOrg/IronClaude")
        return runner.invoke(issue_pipeline_group, list(args))

    assert json.loads(run("adopt-create", *base).output)["round"] == 1
    assert (
        run(
            "adopt-mark", *base, "--state", "started", "--dispatch-id", "ctx_1"
        ).exit_code
        == 0
    )
    assert (
        run(
            "adopt-mark", *base, "--state", "settled", "--dispatch-id", "ctx_1"
        ).exit_code
        == 0
    )

    second = run("adopt-create", *base)
    assert second.exit_code == 0
    assert (
        json.loads(second.output)["result"],
        json.loads(second.output)["round"],
    ) == (
        "created",
        2,
    )
    again = run("adopt-create", *base)  # round 2 is only reserved
    assert (again.exit_code, again.output.strip()) == (1, "refused:uncertain-launch")
    assert (
        run(
            "adopt-mark", *base, "--state", "started", "--dispatch-id", "ctx_2"
        ).exit_code
        == 0
    )
    later = run("adopt-create", *base)  # round 2 is now started
    assert (later.exit_code, later.output.strip()) == (1, "refused:already-started")
    assert sorted(p.name for p in approvals.iterdir()) == [
        f"adoption-{ISSUE}-{STAGE}.json",
        f"adoption-{ISSUE}-{STAGE}.r2.json",
        "lock",
    ]
