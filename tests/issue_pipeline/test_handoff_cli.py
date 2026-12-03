"""Task 5: the handoff-create, handoff-show and handoff-mark verbs."""

from __future__ import annotations

import fcntl
import hashlib
import json
from pathlib import Path

import pytest
from click.testing import CliRunner

from superclaude.cli.issue_pipeline.cli import issue_pipeline_group

ISSUE = 949
REPO = "IronbellyOrg/IronClaude"


@pytest.fixture
def folder(tmp_path: Path) -> Path:
    path = tmp_path / str(ISSUE)
    path.mkdir()
    return path


@pytest.fixture
def inputs(tmp_path: Path) -> dict[str, Path]:
    files = {}
    for name in ("launch-prompt.md", "next-steps.md", "issue-summary.md"):
        path = tmp_path / name
        path.write_text(f"text of {name}\n")
        files[name] = path
    return files


def _run(*args: str):
    return CliRunner().invoke(issue_pipeline_group, list(args))


def _create_args(folder: Path, inputs: dict[str, Path], **over: object) -> list[str]:
    opts: dict[str, object] = {
        "--repo": REPO,
        "--level": "worktree",
        "--outcome": "ready",
        "--path": "/wt/issue-949",
        "--branch": "me/issue-949",
        "--match-key": "path:/wt/issue-949",
        "--claim-started-at": "2026-12-01T00:00:00Z",
        "--launch-prompt": inputs["launch-prompt.md"],
        "--next-steps": inputs["next-steps.md"],
        "--issue-summary": inputs["issue-summary.md"],
    }
    opts.update(over)
    args = ["handoff-create", str(folder), "--issue", str(ISSUE)]
    for key, value in opts.items():
        if value is not None:
            args += [key, str(value)]
    return args


def _show(folder: Path) -> list[dict]:
    res = _run("handoff-show", str(folder), "--issue", str(ISSUE))
    assert res.exit_code == 0, res.output
    return json.loads(res.output)["handoffs"]


def test_the_three_verbs_are_in_help() -> None:
    out = _run("--help").output
    for verb in ("handoff-create", "handoff-show", "handoff-mark"):
        assert verb in out


def test_create_then_show_carries_the_input_hashes(folder, inputs) -> None:
    res = _run(*_create_args(folder, inputs))
    assert res.exit_code == 0, res.output
    assert json.loads(res.output)["status"] == "written"
    (rec,) = _show(folder)
    assert rec["state"] == "handed-off"
    assert rec["outcome"] == "ready"
    assert rec["level"] == "worktree"
    for name, path in inputs.items():
        entry = rec["inputs"][name]
        assert entry["path"] == str(path)
        assert entry["sha256"] == hashlib.sha256(path.read_bytes()).hexdigest()


def test_blocked_and_already(folder, inputs) -> None:
    _run(*_create_args(folder, inputs))
    same = _run(*_create_args(folder, inputs))
    assert same.exit_code == 0
    assert json.loads(same.output)["status"] == "already"
    other = _run(
        *_create_args(folder, inputs, **{"--claim-started-at": "2026-12-01T00:00:01Z"})
    )
    assert other.exit_code == 0
    result = json.loads(other.output)
    assert result["status"] == "blocked"
    assert result["reason"] == "handoff-open"
    assert len(_show(folder)) == 1


def test_failed_outcome_needs_no_worktree_fields(folder) -> None:
    res = _run(
        "handoff-create", str(folder), "--issue", str(ISSUE), "--repo", REPO,
        "--level", "full", "--outcome", "failed", "--reason", "worktree-failed",
    )  # fmt: skip
    assert res.exit_code == 0, res.output
    assert json.loads(res.output)["status"] == "written"
    (rec,) = _show(folder)
    assert rec["outcome"] == "failed"
    assert rec["worktree_path"] is None and rec["branch"] is None


def test_ready_without_path_is_refused(folder, inputs) -> None:
    res = _run(*_create_args(folder, inputs, **{"--path": None}))
    assert res.exit_code == 1
    assert res.output.startswith("refused:")
    assert _show(folder) == []


def test_ready_without_match_key_stores_null_key(folder, inputs) -> None:
    res = _run(*_create_args(folder, inputs, **{"--match-key": None}))
    assert res.exit_code == 0, res.output
    (rec,) = _show(folder)
    assert rec["worktree_key"] is None


def test_first_tab_status_and_warning_round_trip(folder, inputs) -> None:
    args = _create_args(
        folder,
        inputs,
        **{"--first-tab": "left", "--worktree-status": "created"},
    ) + ["--warning", "W-FIRST-TAB-LEFT"]
    res = _run(*args)
    assert res.exit_code == 0, res.output
    (rec,) = _show(folder)
    assert rec["worktree"] == {
        "status": "created",
        "first_tab": "left",
        "warnings": ["W-FIRST-TAB-LEFT"],
    }


def test_submit_flag_makes_level_full_submit(folder, inputs) -> None:
    res = _run(*_create_args(folder, inputs, **{"--level": "full"}), "--submit")
    assert res.exit_code == 0, res.output
    assert _show(folder)[0]["level"] == "full-submit"


def test_submit_flag_with_worktree_level_is_refused(folder, inputs) -> None:
    res = _run(*_create_args(folder, inputs), "--submit")
    assert res.exit_code == 1
    assert res.output.strip() == "refused:bad-level"


def test_folder_name_mismatch_is_refused(tmp_path, inputs) -> None:
    wrong = tmp_path / "123"
    wrong.mkdir()
    for args in (
        _create_args(wrong, inputs),
        ["handoff-show", str(wrong), "--issue", str(ISSUE)],
        ["handoff-mark", str(wrong), "--issue", str(ISSUE), "--handoff-id", "0" * 32,
         "--expect-revision", "1"],
    ):  # fmt: skip
        res = _run(*args)
        assert res.exit_code == 1
        assert res.output.strip() == "refused:issue-dir-mismatch"


def test_unknown_level_is_refused(folder, inputs) -> None:
    res = _run(*_create_args(folder, inputs, **{"--level": "everything"}))
    assert res.exit_code == 1
    assert res.output.strip() == "refused:bad-level"


def _mark(folder: Path, hid: str, rev: int, *extra: str):
    return _run(
        "handoff-mark", str(folder), "--issue", str(ISSUE),
        "--handoff-id", hid, "--expect-revision", str(rev), *extra,
    )  # fmt: skip


def test_mark_round_trip_and_refusals(folder, inputs) -> None:
    _run(*_create_args(folder, inputs))
    rec = _show(folder)[0]
    hid = rec["handoff_id"]
    res = _mark(folder, hid, 1, "--set", "coordinator_id=coord-1")
    assert res.exit_code == 0, res.output
    assert json.loads(res.output)["revision"] == 2
    stale = _mark(folder, hid, 1, "--set", "coordinator_id=coord-2")
    assert json.loads(stale.output)["status"] == "conflict"
    unknown = _mark(folder, hid, 2, "--set", "branch=x")
    assert unknown.exit_code == 1
    assert unknown.output.strip() == "refused:bad-set-key"
    malformed = _mark(folder, hid, 2, "--set", "coordinator_id")
    assert malformed.exit_code == 1
    assert malformed.output.strip() == "refused:bad-set"
    go = _mark(
        folder, hid, 2, "--to", "start-reserved",
        "--set", "cleanup.claim=blocked", "--set", "cleanup.reason=claim-handle-unknown",
        "--set", f"execution.nonce={'a' * 32}", "--set", "execution.start_intent_id=i-1",
    )  # fmt: skip
    assert go.exit_code == 0, go.output
    assert json.loads(go.output)["state"] == "start-reserved"
    assert _show(folder)[0]["state"] == "start-reserved"


def test_held_lock_prints_retry_and_exits_75(folder, inputs) -> None:
    _run(*_create_args(folder, inputs))
    hid = _show(folder)[0]["handoff_id"]
    with open(folder / "handoff" / "lock", "rb") as held:
        fcntl.flock(held, fcntl.LOCK_EX | fcntl.LOCK_NB)
        res = _mark(folder, hid, 1, "--set", "coordinator_id=coord-1")
        assert res.exit_code == 75
        assert res.output.strip() == "lock-held, retry"
        create = _run(
            *_create_args(
                folder, inputs, **{"--claim-started-at": "2026-12-01T00:00:09Z"}
            )
        )
        assert create.exit_code == 75


def _reserve_full_submit(folder, inputs) -> dict:
    res = _run(*_create_args(folder, inputs, **{"--level": "full"}), "--submit")
    assert res.exit_code == 0, res.output
    rec = _show(folder)[0]
    assert rec["level"] == "full-submit"
    go = _mark(
        folder, rec["handoff_id"], 1, "--to", "start-reserved",
        "--set", "cleanup.claim=blocked", "--set", "cleanup.reason=claim-handle-unknown",
        "--set", f"execution.nonce={'a' * 32}", "--set", "execution.start_intent_id=i-1",
    )  # fmt: skip
    return json.loads(go.output)


def test_full_submit_is_created_listed_and_its_reservation_goes_through(
    folder, inputs
) -> None:
    out = _reserve_full_submit(folder, inputs)
    assert out["status"] == "written" and out["state"] == "start-reserved"
    assert out["revision"] == 2
    assert list((folder / "handoff").glob("*.start-intent"))
    assert _show(folder)[0]["revision"] == 2


def test_full_submit_reservation_is_refused_when_the_switch_is_patched_false(
    folder, inputs, monkeypatch
) -> None:
    from superclaude.cli.issue_pipeline import handoff

    monkeypatch.setattr(handoff, "SUBMIT_AUTHORIZED", False)
    out = _reserve_full_submit(folder, inputs)
    assert out["status"] == "blocked" and out["reason"] == "submit-not-authorized"
    assert out["revision"] == 1
    assert not list((folder / "handoff").glob("*.start-intent"))
    assert _show(folder)[0]["revision"] == 1
