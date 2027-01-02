"""Plan Task 1: the handoff record model and its read side."""

from __future__ import annotations

import copy
import json
import os
import re
import subprocess
import sys
from pathlib import Path
from typing import Any

import pytest

from superclaude.cli.issue_pipeline import approval_record as ar
from superclaude.cli.issue_pipeline import handoff as ho

T = "2026-12-01T10:00:00Z"
H = "ab" * 32


def make_record(**over: Any) -> dict[str, Any]:
    """A valid ready record; ``over`` replaces top-level keys, then ids and hash are recomputed."""
    doc: dict[str, Any] = {
        "schema": ho.SCHEMA,
        "handoff_id": "",
        "repo": "Owner/repo",
        "issue": 9,
        "stage": "implement",
        "level": "full",
        "worktree_path": "/tmp/wt/issue-9",
        "worktree_key": "wt-key-9",
        "branch": "me/issue-9",
        "claim": {
            "operation_id": None,
            "session_id": "sess_1",
            "terminal": "term_1",
            "started_at": T,
        },
        "inputs": {
            name: {"path": f".dev/issues/9/{name}", "sha256": H}
            for name in ho.INPUT_NAMES
        },
        "worktree": {"status": "reused", "first_tab": "closed", "warnings": []},
        "outcome": "ready",
        "reason": None,
        "created_at": T,
        "state": "handed-off",
        "revision": 1,
        "approval_event_id": None,
        "cleanup": {"claim": "pending", "reason": None, "by": None, "at": None},
        "execution": {
            "start_intent_id": None,
            "nonce": None,
            "dispatch_id": None,
            "run_id": None,
            "terminal": None,
        },
        "coordinator_id": None,
        "updated_at": T,
        "error_code": None,
    }
    doc.update(over)
    doc["handoff_id"] = ho.handoff_id(
        doc["repo"],
        doc["issue"],
        doc["stage"],
        doc["worktree_key"],
        doc["claim"]["started_at"],
    )
    doc["handoff_sha256"] = ho.setup_hash(doc)
    return doc


def put(issue_dir: Path, doc: dict[str, Any], mode: int = 0o600) -> Path:
    folder = issue_dir / "handoff"
    folder.mkdir(mode=0o700, exist_ok=True)
    path = folder / f"{doc['handoff_id']}.json"
    path.write_text(json.dumps(doc, sort_keys=True))
    os.chmod(path, mode)
    return path


def refusal(doc: object) -> str:
    with pytest.raises(ho.HandoffError) as info:
        ho.validate_record(doc)
    return info.value.reason


def test_handoff_error_is_an_approval_error() -> None:
    assert issubclass(ho.HandoffError, ar.ApprovalError)


def test_handoff_id_is_32_hex_and_depends_on_each_input() -> None:
    base = ("Owner/repo", 9, "implement", "k", T)
    one = ho.handoff_id(*base)
    assert re.fullmatch(r"[0-9a-f]{32}", one)
    assert one == ho.handoff_id(*base)
    variants = [
        ("Other/repo", 9, "implement", "k", T),
        ("Owner/repo", 10, "implement", "k", T),
        ("Owner/repo", 9, "plan", "k", T),
        ("Owner/repo", 9, "implement", "k2", T),
        ("Owner/repo", 9, "implement", "k", "2026-12-01T10:00:01Z"),
    ]
    assert len({one, *(ho.handoff_id(*v) for v in variants)}) == 6


def test_a_valid_record_passes() -> None:
    doc = make_record()
    assert ho.validate_record(doc) is doc


@pytest.mark.parametrize(
    "over",
    [
        {"schema": "sc-handoff/v2"},
        {"issue": "9"},
        {"issue": True},
        {"issue": 0},
        {"level": "none"},
        {"inputs": {n: {"path": "p", "sha256": "XY" * 32} for n in ho.INPUT_NAMES}},
    ],
)
def test_bad_setup_values_are_refused_with_a_closed_reason(over: dict) -> None:
    reason = refusal(make_record(**over))
    assert re.fullmatch(r"[a-z-]+", reason)
    assert "SECRET" not in reason


def test_reason_text_never_holds_record_content() -> None:
    doc = make_record()
    doc["repo"] = "SECRET text/with spaces"
    assert "SECRET" not in refusal(doc)


def test_extra_and_missing_keys_are_refused() -> None:
    doc = make_record()
    doc["extra"] = 1
    assert refusal(doc) == "bad-record"
    doc = make_record()
    del doc["revision"]
    assert refusal(doc) == "bad-record"
    assert refusal([]) == "bad-record"


def test_failed_record_may_have_null_worktree_fields_but_ready_may_not() -> None:
    nulls = {"worktree_path": None, "worktree_key": None, "branch": None}
    failed = make_record(
        outcome="failed",
        reason="wave7-failed",
        worktree={"status": "none", "first_tab": "unknown", "warnings": []},
        **nulls,
    )
    ho.validate_record(failed)
    assert refusal(make_record(**nulls)) in {"bad-worktree-path", "bad-branch"}
    assert refusal(make_record(worktree_path=None)) == "bad-worktree-path"
    assert refusal(make_record(branch=None)) == "bad-branch"
    assert refusal(make_record(outcome="failed")) == "bad-reason"


def test_ready_handoff_with_a_new_worktree_may_have_a_null_key() -> None:
    new = make_record(
        worktree_key=None,
        worktree={"status": "created", "first_tab": "closed", "warnings": []},
    )
    ho.validate_record(new)
    # a null key enters the id as an empty string
    assert new["handoff_id"] == ho.handoff_id("Owner/repo", 9, "implement", "", T)
    existing = make_record()
    assert existing["worktree_key"] == "wt-key-9"
    ho.validate_record(existing)


def test_a_relative_worktree_path_and_a_wrong_id_are_refused() -> None:
    assert refusal(make_record(worktree_path="rel/path")) == "bad-worktree-path"
    doc = make_record()
    doc["handoff_id"] = "0" * 32
    assert refusal(doc) == "bad-handoff-id"


def test_progress_part_is_validated() -> None:
    assert refusal(make_record(state="done")) == "bad-state"
    assert refusal(make_record(revision=0)) == "bad-revision"
    assert refusal(make_record(error_code="free text")) == "bad-error-code"
    bad = copy.deepcopy(make_record())
    bad["execution"]["nonce"] = "nothex"
    assert refusal(bad) == "bad-execution"
    bad = make_record()
    bad["cleanup"]["claim"] = "gone"
    assert refusal(bad) == "bad-cleanup"


def test_read_all_returns_every_attempt_and_skips_non_records(tmp_path: Path) -> None:
    first = make_record()
    second = make_record(
        claim={
            "operation_id": None,
            "session_id": None,
            "terminal": None,
            "started_at": "2026-12-01T11:00:00Z",
        }
    )
    put(tmp_path, first)
    put(tmp_path, second)
    folder = tmp_path / "handoff"
    (folder / "lock").write_text("")
    (folder / f"{first['handoff_id']}.start-intent").write_text("x")
    (folder / ".tmp-partial").write_text("{not json")
    (folder / "by-dispatch").mkdir()
    (folder / "by-dispatch" / "ctx_1").write_text(first["handoff_id"])
    got = ho.read_all(tmp_path)
    assert {r["handoff_id"] for r in got} == {first["handoff_id"], second["handoff_id"]}


def test_read_all_without_a_folder_is_empty(tmp_path: Path) -> None:
    assert ho.read_all(tmp_path) == []


def test_read_all_refuses_a_wide_mode_a_symlinked_folder_and_bad_json(
    tmp_path: Path,
) -> None:
    wide = tmp_path / "wide"
    wide.mkdir()
    put(wide, make_record(), mode=0o644)
    with pytest.raises(ho.HandoffError) as info:
        ho.read_all(wide)
    assert info.value.reason == "record-mode"

    real = tmp_path / "real"
    real.mkdir()
    put(real, make_record())
    linked = tmp_path / "linked"
    linked.mkdir()
    (linked / "handoff").symlink_to(real / "handoff")
    with pytest.raises(ho.HandoffError) as info:
        ho.read_all(linked)
    assert info.value.reason == "symlink-parent"

    broken = tmp_path / "broken"
    (broken / "handoff").mkdir(parents=True)
    path = broken / "handoff" / f"{'a' * 32}.json"
    path.write_text("{oops")
    os.chmod(path, 0o600)
    with pytest.raises(ho.HandoffError) as info:
        ho.read_all(broken)
    assert info.value.reason == "record-malformed"


def test_a_symlinked_record_file_is_refused(tmp_path: Path) -> None:
    doc = make_record()
    other = tmp_path / "elsewhere.json"
    other.write_text(json.dumps(doc))
    os.chmod(other, 0o600)
    (tmp_path / "handoff").mkdir()
    (tmp_path / "handoff" / f"{doc['handoff_id']}.json").symlink_to(other)
    with pytest.raises(ho.HandoffError) as info:
        ho.read_all(tmp_path)
    assert info.value.reason == "record-not-regular"


def test_first_tab_left_is_recorded_and_listed(tmp_path: Path) -> None:
    doc = make_record(
        worktree={
            "status": "created",
            "first_tab": "left",
            "warnings": ["W-FIRST-TAB-LEFT"],
        }
    )
    put(tmp_path, doc)
    (rec,) = ho.read_all(tmp_path)
    assert rec["worktree"]["first_tab"] == "left"
    assert rec["worktree"]["warnings"] == ["W-FIRST-TAB-LEFT"]


# ---- Task 2: create with exclusive publication ----

SETUP = (
    "repo issue stage level worktree_path worktree_key branch claim inputs "
    "worktree outcome reason created_at"
).split()


def fields(**over: Any) -> dict[str, Any]:
    rec = make_record(**over)
    return {k: rec[k] for k in SETUP}


def later_claim(started: str = "2026-12-01T11:00:00Z") -> dict[str, Any]:
    return {
        "operation_id": None,
        "session_id": None,
        "terminal": None,
        "started_at": started,
    }


def test_create_writes_a_private_handed_off_record(tmp_path: Path) -> None:
    res = ho.create(tmp_path, fields())
    assert res["status"] == "written"
    assert (res["state"], res["revision"]) == ("handed-off", 1)
    folder = tmp_path / "handoff"
    path = folder / f"{res['handoff_id']}.json"
    assert oct(path.stat().st_mode & 0o777) == "0o600"
    assert oct(folder.stat().st_mode & 0o777) == "0o700"
    (rec,) = ho.read_all(tmp_path)
    assert rec["cleanup"]["claim"] == "pending"
    assert all(v is None for v in rec["execution"].values())
    assert rec["handoff_sha256"] == ho.setup_hash(rec)


def test_an_identical_create_is_already_and_leaves_the_file_alone(
    tmp_path: Path,
) -> None:
    first = ho.create(tmp_path, fields())
    path = tmp_path / "handoff" / f"{first['handoff_id']}.json"
    before = path.read_bytes()
    second = ho.create(tmp_path, fields())
    assert second["status"] == "already"
    assert second["handoff_id"] == first["handoff_id"]
    assert path.read_bytes() == before


def test_a_same_id_create_with_another_level_or_hash_is_a_collision(
    tmp_path: Path,
) -> None:
    first = ho.create(tmp_path, fields())
    path = tmp_path / "handoff" / f"{first['handoff_id']}.json"
    before = path.read_bytes()
    other_level = "full" if fields()["level"] != "full" else "worktree"
    changed = fields(level=other_level)
    res = ho.create(tmp_path, changed)
    assert res["handoff_id"] == first["handoff_id"]
    assert (res["status"], res["reason"]) == ("blocked", "handoff-id-collision")
    inputs = fields()["inputs"]
    name = sorted(inputs)[0]
    inputs[name] = {**inputs[name], "sha256": "f" * 64}
    res = ho.create(tmp_path, fields(inputs=inputs))
    assert (res["status"], res["reason"]) == ("blocked", "handoff-id-collision")
    assert path.read_bytes() == before
    assert ho.create(tmp_path, fields())["status"] == "already"


def test_a_same_id_create_with_another_outcome_or_worktree_is_a_collision(
    tmp_path: Path,
) -> None:
    first = ho.create(tmp_path, fields())
    path = tmp_path / "handoff" / f"{first['handoff_id']}.json"
    before = path.read_bytes()
    for over in (
        {"outcome": "failed", "reason": "worktree-failed"},
        {"worktree_path": fields()["worktree_path"] + "-other"},
    ):
        res = ho.create(tmp_path, {**fields(), **over})
        assert res["handoff_id"] == first["handoff_id"]
        assert (res["status"], res["reason"]) == ("blocked", "handoff-id-collision")
        assert path.read_bytes() == before
    assert ho.create(tmp_path, fields())["status"] == "already"


def test_a_same_id_create_with_another_input_path_or_claim_handle_is_a_collision(
    tmp_path: Path,
) -> None:
    first = ho.create(tmp_path, fields())
    path = tmp_path / "handoff" / f"{first['handoff_id']}.json"
    before = path.read_bytes()
    moved = fields()["inputs"]
    name = sorted(moved)[0]
    moved[name] = {**moved[name], "path": moved[name]["path"] + "-moved"}
    other_claim = {**fields()["claim"], "terminal": "term_other"}
    for over in ({"inputs": moved}, {"claim": other_claim}):
        res = ho.create(tmp_path, fields(**over))
        assert res["handoff_id"] == first["handoff_id"]
        assert (res["status"], res["reason"]) == ("blocked", "handoff-id-collision")
        assert path.read_bytes() == before
    assert ho.create(tmp_path, fields())["status"] == "already"


def test_rule_l_blocks_a_second_attempt_while_one_is_open(tmp_path: Path) -> None:
    ho.create(tmp_path, fields())
    res = ho.create(tmp_path, fields(claim=later_claim()))
    assert (res["status"], res["reason"]) == ("blocked", "handoff-open")
    assert len(list((tmp_path / "handoff").glob("*.json"))) == 1


def test_a_settled_record_lets_a_new_attempt_in(tmp_path: Path) -> None:
    first = ho.create(tmp_path, fields())
    path = tmp_path / "handoff" / f"{first['handoff_id']}.json"
    doc = json.loads(path.read_text())
    doc["state"] = "settled"
    path.write_text(json.dumps(doc, sort_keys=True))
    before = path.read_bytes()
    res = ho.create(tmp_path, fields(claim=later_claim()))
    assert res["status"] == "written"
    assert path.read_bytes() == before
    assert len(ho.read_all(tmp_path)) == 2


def test_a_failed_outcome_is_written_and_listed(tmp_path: Path) -> None:
    f = fields(
        outcome="failed",
        reason="wave7-failed",
        worktree_path=None,
        worktree_key=None,
        branch=None,
        worktree={"status": "none", "first_tab": "unknown", "warnings": []},
    )
    assert ho.create(tmp_path, f)["status"] == "written"
    (rec,) = ho.read_all(tmp_path)
    assert (rec["outcome"], rec["reason"]) == ("failed", "wave7-failed")


def test_create_refuses_bad_fields(tmp_path: Path) -> None:
    f = fields()
    f["extra"] = 1
    with pytest.raises(ho.HandoffError):
        ho.create(tmp_path, f)
    g = fields()
    del g["claim"]
    with pytest.raises(ho.HandoffError):
        ho.create(tmp_path, g)


def test_a_kill_before_the_link_leaves_no_visible_record(tmp_path: Path) -> None:
    script = (
        "import os, json\n"
        "from superclaude.cli.issue_pipeline import handoff as ho\n"
        f"f = json.loads({json.dumps(json.dumps(fields()))})\n"
        "def boom(*a, **k):\n"
        "    os._exit(9)\n"
        "os.link = boom\n"
        f"ho.create({str(tmp_path)!r}, f)\n"
    )
    proc = subprocess.run(
        [sys.executable, "-c", script], capture_output=True, timeout=60
    )
    assert proc.returncode == 9, proc.stderr.decode()[-300:]
    assert ho.read_all(tmp_path) == []
    assert not list((tmp_path / "handoff").glob("*.json"))


# ---- Task 3: mark with revision check and state transitions ----

NONCE = "0123456789abcdef" * 2
CLOSE = {"cleanup.claim": "retired", "cleanup.by": "coord_1", "cleanup.at": T}


def made(tmp_path: Path, **over: Any) -> tuple[str, Path]:
    res = ho.create(tmp_path, fields(**over))
    return res["handoff_id"], tmp_path / "handoff" / f"{res['handoff_id']}.json"


def reserve_sets() -> dict[str, Any]:
    return {**CLOSE, "execution.nonce": NONCE, "execution.start_intent_id": "intent_1"}


def refused_mark(tmp_path: Path, hid: str, rev: int, to: str | None, sets: dict) -> str:
    with pytest.raises(ho.HandoffError) as info:
        ho.mark(tmp_path, hid, rev, to, sets)
    return info.value.reason


def test_stale_revision_is_a_conflict_and_a_fresh_one_increments(
    tmp_path: Path,
) -> None:
    hid, path = made(tmp_path)
    before = path.read_bytes()
    res = ho.mark(tmp_path, hid, 5, None, {"coordinator_id": "c1"})
    assert res["status"] == "conflict"
    assert path.read_bytes() == before
    res = ho.mark(tmp_path, hid, 1, None, {"coordinator_id": "c1"})
    assert (res["status"], res["revision"]) == ("written", 2)
    assert oct(path.stat().st_mode & 0o777) == "0o600"


def test_bad_moves_and_keys_are_refused(tmp_path: Path) -> None:
    hid, path = made(tmp_path)
    before = path.read_bytes()
    assert refused_mark(tmp_path, hid, 1, "coordinator-agent-started", {}) == (
        "skipped-state"
    )
    assert refused_mark(tmp_path, hid, 1, "settled", {}) == "settle-not-allowed"
    assert refused_mark(tmp_path, hid, 1, None, {"branch": "x"}) == "bad-set-key"
    assert refused_mark(tmp_path, hid, 1, None, {"bogus": 1}) == "bad-set-key"
    assert refused_mark(tmp_path, hid, 1, None, {"handoff_sha256": H}) == "bad-set-key"
    bad = {**reserve_sets(), "execution.nonce": "nothex"}
    assert refused_mark(tmp_path, hid, 1, "start-reserved", bad) == "bad-execution"
    assert refused_mark(tmp_path, hid, 1, None, {}) == "no-change"
    assert refused_mark(tmp_path, "zz", 1, None, {"coordinator_id": "c"}) == (
        "bad-handoff-id"
    )
    assert path.read_bytes() == before


def test_cleanup_backup_is_an_optional_fifth_key(tmp_path: Path) -> None:
    hid, path = made(tmp_path)
    (old,) = ho.read_all(tmp_path)  # a four-key record is still read and validated
    assert set(old["cleanup"]) == {"claim", "reason", "by", "at"}
    before = path.read_bytes()
    assert refused_mark(tmp_path, hid, 1, None, {"cleanup.bogus": "x"}) == (
        "bad-set-key"
    )
    assert refused_mark(tmp_path, hid, 1, None, {"cleanup.backup": "done"}) == (
        "bad-cleanup"
    )
    assert path.read_bytes() == before
    for rev, state in enumerate(ho.CLEANUP_BACKUPS, start=1):
        ho.mark(tmp_path, hid, rev, None, {"cleanup.backup": state})
        (rec,) = ho.read_all(tmp_path)
        assert rec["cleanup"]["backup"] == state
    # a later write of another key keeps it
    ho.mark(tmp_path, hid, 5, None, CLOSE)
    assert ho.read_all(tmp_path)[0]["cleanup"]["backup"] == "local-only"


def test_a_backward_move_is_refused(tmp_path: Path) -> None:
    hid, _ = made(tmp_path)
    ho.mark(tmp_path, hid, 1, "start-reserved", reserve_sets())
    assert refused_mark(tmp_path, hid, 2, "handed-off", {}) == "backward-move"
    assert refused_mark(tmp_path, hid, 2, "cleaned-up", {}) == "skipped-state"


def test_handed_off_to_settled_only_for_failed_or_blocked(tmp_path: Path) -> None:
    hid, _ = made(tmp_path, outcome="blocked", reason="wave7-failed")
    res = ho.mark(tmp_path, hid, 1, "settled", {})
    assert (res["status"], res["state"]) == ("written", "settled")


def test_settling_refuses_execution_keys(tmp_path: Path) -> None:
    hid, path = made(tmp_path, outcome="failed", reason="wave7-failed")
    before = path.read_bytes()
    nonce = {"execution.nonce": "a" * 32}
    assert refused_mark(tmp_path, hid, 1, "settled", nonce) == "execution-key-misplaced"
    assert path.read_bytes() == before


def test_one_mark_carries_the_closure_and_the_reservation(tmp_path: Path) -> None:
    hid, _ = made(tmp_path)
    sets = {
        "cleanup.claim": "blocked",
        "cleanup.reason": "claim-handle-unknown",
        "approval_event_id": "ev_1",
        "execution.nonce": NONCE,
        "execution.start_intent_id": "intent_1",
    }
    no_close = {k: v for k, v in sets.items() if not k.startswith("cleanup.")}
    assert refused_mark(tmp_path, hid, 1, "start-reserved", no_close) == (
        "cleanup-missing"
    )
    res = ho.mark(tmp_path, hid, 1, "start-reserved", sets)
    assert (res["status"], res["state"], res["revision"]) == (
        "written",
        "start-reserved",
        2,
    )
    (rec,) = ho.read_all(tmp_path)
    assert rec["cleanup"]["claim"] == "blocked"
    assert rec["execution"]["nonce"] == NONCE


def test_start_reserved_needs_the_nonce_and_the_start_intent_id(
    tmp_path: Path,
) -> None:
    hid, path = made(tmp_path)
    before = path.read_bytes()
    for drop in ("execution.nonce", "execution.start_intent_id"):
        sets = {k: v for k, v in reserve_sets().items() if k != drop}
        assert refused_mark(tmp_path, hid, 1, "start-reserved", sets) == (
            "execution-missing"
        )
    assert not intent_path(tmp_path, hid).exists()
    assert path.read_bytes() == before
    assert ho.mark(tmp_path, hid, 1, "start-reserved", reserve_sets())["revision"] == 2


def test_start_reserved_needs_a_ready_outcome(tmp_path: Path) -> None:
    hid, path = made(tmp_path, outcome="failed", reason="wave7-failed")
    before = path.read_bytes()
    assert refused_mark(tmp_path, hid, 1, "start-reserved", reserve_sets()) == (
        "outcome-not-ready"
    )
    assert path.read_bytes() == before


def test_same_state_writes_each_bump_the_revision(tmp_path: Path) -> None:
    hid, _ = made(tmp_path)
    steps = [
        {"approval_event_id": "ev_1"},
        {
            "cleanup.claim": "blocked",
            "cleanup.reason": "claim-not-idle",
            "cleanup.by": "c1",
            "cleanup.at": T,
        },
        {"coordinator_id": "c1"},
    ]
    for rev, sets in enumerate(steps, start=1):
        res = ho.mark(tmp_path, hid, rev, "handed-off", sets)
        assert (res["status"], res["revision"]) == ("written", rev + 1)
    assert refused_mark(tmp_path, hid, 4, None, {"execution.nonce": NONCE}) == (
        "execution-key-misplaced"
    )


@pytest.mark.parametrize(
    "sets",
    [
        {"cleanup.claim": "blocked", "cleanup.reason": "claim-handle-unknown"},
        {"cleanup.claim": "blocked", "cleanup.reason": "claim-not-idle"},
        {"cleanup.claim": "retired", "cleanup.by": "c1", "cleanup.at": T},
    ],
)
def test_the_three_claim_closure_outcomes_are_stored_without_a_task(
    tmp_path: Path, sets: dict[str, Any]
) -> None:
    hid, _ = made(tmp_path)
    ho.mark(tmp_path, hid, 1, None, sets)
    (rec,) = ho.read_all(tmp_path)
    assert rec["cleanup"]["claim"] == sets["cleanup.claim"]
    assert rec["execution"]["dispatch_id"] is None


def test_started_needs_a_dispatch_id_and_the_chain_completes(tmp_path: Path) -> None:
    hid, _ = made(tmp_path)
    ho.mark(tmp_path, hid, 1, "start-reserved", reserve_sets())
    assert refused_mark(tmp_path, hid, 2, "coordinator-agent-started", {}) == (
        "dispatch-missing"
    )
    started = {"execution.dispatch_id": "ctx_1", "execution.run_id": "run_1"}
    assert (
        ho.mark(tmp_path, hid, 2, "coordinator-agent-started", started)["revision"] == 3
    )
    assert ho.mark(tmp_path, hid, 3, "cleaned-up", {})["state"] == "cleaned-up"
    assert ho.mark(tmp_path, hid, 4, "settled", {})["state"] == "settled"


def test_a_tampered_setup_field_fails_the_partition_check(tmp_path: Path) -> None:
    hid, path = made(tmp_path)
    doc = json.loads(path.read_text())
    doc["branch"] = "someone/else"
    path.write_text(json.dumps(doc, sort_keys=True))
    os.chmod(path, 0o600)
    assert refused_mark(tmp_path, hid, 1, None, {"coordinator_id": "c1"}) == (
        "partition-mismatch"
    )


# ---- Task 4: start intent and by-dispatch pointer ----


def intent_path(tmp_path: Path, hid: str) -> Path:
    return tmp_path / "handoff" / f"{hid}.start-intent"


def test_first_reservation_creates_the_intent_and_a_second_never_does(
    tmp_path: Path,
) -> None:
    hid, _ = made(tmp_path)
    assert ho.mark(tmp_path, hid, 1, "start-reserved", reserve_sets())["revision"] == 2
    intent = intent_path(tmp_path, hid)
    assert intent.is_file() and oct(intent.stat().st_mode & 0o777) == "0o600"
    before = intent.read_bytes()
    assert ho.mark(tmp_path, hid, 1, "start-reserved", reserve_sets())["status"] == (
        "conflict"
    )
    assert refused_mark(tmp_path, hid, 2, "start-reserved", reserve_sets()) == (
        "execution-key-misplaced"
    )
    assert intent.read_bytes() == before
    assert len(list((tmp_path / "handoff").glob("*.start-intent"))) == 1


def test_a_same_state_write_at_start_reserved_leaves_the_intent_alone(
    tmp_path: Path,
) -> None:
    hid, _ = made(tmp_path)
    ho.mark(tmp_path, hid, 1, "start-reserved", reserve_sets())
    before = intent_path(tmp_path, hid).read_bytes()
    res = ho.mark(tmp_path, hid, 2, "start-reserved", {"coordinator_id": "c1"})
    assert res["status"] == "written"
    assert intent_path(tmp_path, hid).read_bytes() == before


def test_a_failed_progress_write_keeps_the_intent_and_blocks_a_repeat(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    hid, path = made(tmp_path)
    before = path.read_bytes()

    def boom(*a: Any, **k: Any) -> None:
        raise RuntimeError("injected")

    monkeypatch.setattr(ho, "_rewrite", boom)
    with pytest.raises(RuntimeError):
        ho.mark(tmp_path, hid, 1, "start-reserved", reserve_sets())
    monkeypatch.undo()
    assert intent_path(tmp_path, hid).exists()
    assert path.read_bytes() == before
    res = ho.mark(tmp_path, hid, 1, "start-reserved", reserve_sets())
    assert (res["status"], res["reason"]) == ("blocked", "intent-exists")
    assert intent_path(tmp_path, hid).exists()
    assert path.read_bytes() == before


def _io_error(*a: Any, **k: Any) -> None:
    raise OSError("injected")


def test_a_rewrite_io_error_frees_the_one_start(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    hid, _ = made(tmp_path)
    monkeypatch.setattr(ho, "_rewrite", _io_error)
    res = ho.mark(tmp_path, hid, 1, "start-reserved", reserve_sets())
    assert (res["status"], res["reason"]) == ("failed", "write-failed")
    monkeypatch.undo()
    assert not intent_path(tmp_path, hid).exists()
    assert ho.mark(tmp_path, hid, 1, "start-reserved", reserve_sets())["status"] == (
        "written"
    )


def test_a_cleanup_error_after_the_intent_is_linked_frees_the_one_start(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    hid, _ = made(tmp_path)
    real = ho._publish

    def linked_then_failed(folder: Path, name: str, data: bytes) -> bool:
        real(folder, name, data)
        raise OSError("injected")

    monkeypatch.setattr(ho, "_publish", linked_then_failed)
    res = ho.mark(tmp_path, hid, 1, "start-reserved", reserve_sets())
    assert res["status"] == "failed"
    monkeypatch.undo()
    assert not intent_path(tmp_path, hid).exists()
    assert ho.mark(tmp_path, hid, 1, "start-reserved", reserve_sets())["status"] == (
        "written"
    )


def test_a_failed_create_never_removes_an_older_intent(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    hid, _ = made(tmp_path)
    assert ho.create_start_intent(tmp_path, hid) is True
    monkeypatch.setattr(ho, "_publish", _io_error)
    assert ho.mark(tmp_path, hid, 1, "start-reserved", reserve_sets())["status"] == (
        "failed"
    )
    assert intent_path(tmp_path, hid).exists()


def test_an_error_after_the_record_is_in_place_keeps_the_intent(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    hid, _ = made(tmp_path)
    real = ho._rewrite

    def replaced_then_failed(folder: Path, name: str, doc: dict) -> None:
        real(folder, name, doc)
        raise OSError("injected")

    monkeypatch.setattr(ho, "_rewrite", replaced_then_failed)
    assert ho.mark(tmp_path, hid, 1, "start-reserved", reserve_sets())["status"] == (
        "failed"
    )
    monkeypatch.undo()
    assert intent_path(tmp_path, hid).exists()
    again = ho.mark(tmp_path, hid, 1, "start-reserved", reserve_sets())
    assert again["status"] == "conflict"


def test_a_refused_mark_leaves_no_intent(tmp_path: Path) -> None:
    hid, path = made(tmp_path)
    before = path.read_bytes()
    no_close = {k: v for k, v in reserve_sets().items() if not k.startswith("cleanup.")}
    refused = [
        refused_mark(tmp_path, hid, 1, "start-reserved", {**reserve_sets(), "x": 1}),
        refused_mark(
            tmp_path,
            hid,
            1,
            "start-reserved",
            {**reserve_sets(), "execution.nonce": "z"},
        ),
        refused_mark(tmp_path, hid, 1, "start-reserved", no_close),
        refused_mark(tmp_path, hid, 1, "cleaned-up", reserve_sets()),
    ]
    assert refused == [
        "bad-set-key",
        "bad-execution",
        "cleanup-missing",
        "skipped-state",
    ]
    assert ho.mark(tmp_path, hid, 9, "start-reserved", reserve_sets())["status"] == (
        "conflict"
    )
    assert not intent_path(tmp_path, hid).exists()
    assert path.read_bytes() == before


def test_a_failed_outcome_never_creates_an_intent(tmp_path: Path) -> None:
    hid, _ = made(tmp_path, outcome="failed", reason="wave7-failed")
    assert refused_mark(tmp_path, hid, 1, "start-reserved", reserve_sets()) == (
        "outcome-not-ready"
    )
    assert not intent_path(tmp_path, hid).exists()


def test_create_start_intent_is_exclusive(tmp_path: Path) -> None:
    hid, _ = made(tmp_path)
    assert ho.create_start_intent(tmp_path, hid) is True
    assert ho.create_start_intent(tmp_path, hid) is False


def test_the_pointer_holds_only_the_handoff_id_and_is_idempotent(
    tmp_path: Path,
) -> None:
    hid, _ = made(tmp_path)
    assert ho.write_dispatch_pointer(tmp_path, "ctx_1", hid) == "written"
    ptr = tmp_path / "handoff" / "by-dispatch" / "ctx_1"
    assert ptr.read_text() == f"{hid}\n"
    assert not ptr.is_symlink() and oct(ptr.stat().st_mode & 0o777) == "0o600"
    assert oct(ptr.parent.stat().st_mode & 0o777) == "0o700"
    assert ho.write_dispatch_pointer(tmp_path, "ctx_1", hid) == "already"


def test_a_pointer_for_another_handoff_is_refused(tmp_path: Path) -> None:
    hid, _ = made(tmp_path)
    ho.write_dispatch_pointer(tmp_path, "ctx_1", hid)
    other = "f" * 32
    with pytest.raises(ho.HandoffError) as info:
        ho.write_dispatch_pointer(tmp_path, "ctx_1", other)
    assert info.value.reason == "pointer-conflict"
    assert (tmp_path / "handoff" / "by-dispatch" / "ctx_1").read_text() == f"{hid}\n"


@pytest.mark.parametrize("bad", ["..", ".", "a/b", "", "x" * 81])
def test_a_bad_dispatch_id_is_refused(tmp_path: Path, bad: str) -> None:
    hid, _ = made(tmp_path)
    with pytest.raises(ho.HandoffError):
        ho.write_dispatch_pointer(tmp_path, bad, hid)


def test_a_symlinked_pointer_folder_or_file_is_refused(tmp_path: Path) -> None:
    hid, _ = made(tmp_path)
    elsewhere = tmp_path / "elsewhere"
    elsewhere.mkdir()
    sub = tmp_path / "handoff" / "by-dispatch"
    sub.symlink_to(elsewhere)
    with pytest.raises(ho.HandoffError):
        ho.write_dispatch_pointer(tmp_path, "ctx_1", hid)
    sub.unlink()
    sub.mkdir(mode=0o700)
    (sub / "ctx_2").symlink_to(elsewhere / "target")
    with pytest.raises(ho.HandoffError):
        ho.write_dispatch_pointer(tmp_path, "ctx_2", hid)
    assert not (elsewhere / "target").exists()


def test_started_writes_the_pointer_named_by_the_dispatch_id(tmp_path: Path) -> None:
    hid, _ = made(tmp_path)
    ho.mark(tmp_path, hid, 1, "start-reserved", reserve_sets())
    started = {"execution.dispatch_id": "ctx_9", "execution.run_id": "run_1"}
    ho.mark(tmp_path, hid, 2, "coordinator-agent-started", started)
    pointers = list((tmp_path / "handoff" / "by-dispatch").iterdir())
    assert [p.name for p in pointers] == ["ctx_9"]
    assert pointers[0].read_text() == f"{hid}\n"
    assert ho.read_all(tmp_path)[0]["execution"]["dispatch_id"] == "ctx_9"


def test_started_refuses_a_pointer_that_names_another_handoff(tmp_path: Path) -> None:
    hid, path = made(tmp_path)
    ho.mark(tmp_path, hid, 1, "start-reserved", reserve_sets())
    ho.write_dispatch_pointer(tmp_path, "ctx_9", "e" * 32)
    before = path.read_bytes()
    started = {"execution.dispatch_id": "ctx_9"}
    assert refused_mark(tmp_path, hid, 2, "coordinator-agent-started", started) == (
        "pointer-conflict"
    )
    assert path.read_bytes() == before


def test_attempts_never_overwrite_after_the_full_chain(tmp_path: Path) -> None:
    hid, path = made(tmp_path)
    ho.mark(tmp_path, hid, 1, "start-reserved", reserve_sets())
    started = {"execution.dispatch_id": "ctx_1", "execution.run_id": "run_1"}
    ho.mark(tmp_path, hid, 2, "coordinator-agent-started", started)
    ho.mark(tmp_path, hid, 3, "cleaned-up", {})
    ho.mark(tmp_path, hid, 4, "settled", {})
    before = path.read_bytes()
    res = ho.create(tmp_path, fields(claim=later_claim()))
    assert res["status"] == "written"
    assert path.read_bytes() == before
    assert len(ho.read_all(tmp_path)) == 2


# ---- full-submit refusal switch (plan Task 19) ----


def test_full_submit_record_is_created_and_listed(tmp_path: Path) -> None:
    hid, _ = made(tmp_path, level="full-submit")
    assert [r["level"] for r in ho.read_all(tmp_path)] == ["full-submit"]
    assert ho.SUBMIT_AUTHORIZED is True
    assert hid


def test_full_submit_reservation_is_refused_when_the_switch_is_patched_false(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    hid, path = made(tmp_path, level="full-submit")
    monkeypatch.setattr(ho, "SUBMIT_AUTHORIZED", False)
    before = path.read_bytes()
    res = ho.mark(tmp_path, hid, 1, "start-reserved", reserve_sets())
    assert res["status"] == "blocked"
    assert res["reason"] == "submit-not-authorized"
    assert res["revision"] == 1 and res["state"] == "handed-off"
    assert not intent_path(tmp_path, hid).exists()
    assert path.read_bytes() == before


def test_full_submit_reservation_succeeds_with_the_default_switch(
    tmp_path: Path,
) -> None:
    hid, _ = made(tmp_path, level="full-submit")
    res = ho.mark(tmp_path, hid, 1, "start-reserved", reserve_sets())
    assert res["status"] == "written" and res["revision"] == 2
    assert intent_path(tmp_path, hid).is_file()


@pytest.mark.parametrize("level", ["worktree", "full"])
def test_other_levels_are_unaffected_by_the_switch(tmp_path: Path, level: str) -> None:
    hid, _ = made(tmp_path, level=level)
    res = ho.mark(tmp_path, hid, 1, "start-reserved", reserve_sets())
    assert res["status"] == "written"
    assert intent_path(tmp_path, hid).is_file()


def test_brief_build_still_accepts_full_submit() -> None:
    from superclaude.cli.issue_pipeline import brief

    assert brief.build(452, "implement", None, "a" * 32, "full-submit")


@pytest.mark.parametrize("repo", ["../..", "./x", "x/..", "x/."])
def test_a_dot_segment_is_no_repository(repo):
    """C-0674: the handoff and approval records share the strict rule."""
    from superclaude.cli.issue_pipeline import approval_record

    assert ho._REPO.fullmatch(repo) is None
    assert approval_record._REPOSITORY.fullmatch(repo) is None


@pytest.mark.parametrize("repo", ["IronbellyOrg/IronClaude", "o/.github", "o/..x"])
def test_real_repository_names_still_pass(repo):
    from superclaude.cli.issue_pipeline import approval_record

    assert ho._REPO.fullmatch(repo) and approval_record._REPOSITORY.fullmatch(repo)
