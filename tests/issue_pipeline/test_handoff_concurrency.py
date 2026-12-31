"""Task 6: concurrent handoff writers and a reader never break the record rules.

Record level only: the real single start is an observation of the live plan.
"""

from __future__ import annotations

import multiprocessing as mp
import time
from pathlib import Path
from typing import Any

import pytest
from click.testing import CliRunner

from superclaude.cli.issue_pipeline import handoff as ho
from superclaude.cli.issue_pipeline.approval_record import ApprovalError
from superclaude.cli.issue_pipeline.cli import issue_pipeline_group
from tests.issue_pipeline.fake_watcher import put_watcher, watcher_entry

T = "2026-12-01T10:00:00Z"
H = "ab" * 32
NWORKERS = 6


def _fields(started: str = T, outcome: str = "ready") -> dict[str, Any]:
    ready = outcome == "ready"
    return {
        "repo": "Owner/repo",
        "issue": 9,
        "stage": "implement",
        "level": "full",
        "worktree_path": "/tmp/wt/issue-9" if ready else None,
        "worktree_key": "wt-key-9" if ready else None,
        "branch": "me/issue-9" if ready else None,
        "claim": {
            "operation_id": None,
            "session_id": "sess_1",
            "terminal": "term_1",
            "started_at": started,
        },
        "inputs": {
            name: {"path": f".dev/issues/9/{name}", "sha256": H}
            for name in ho.INPUT_NAMES
        },
        "worktree": {"status": "reused", "first_tab": "closed", "warnings": []},
        "outcome": outcome,
        "reason": None if ready else "wave-7-failed",
    }


def _retry(fn):
    """Call ``fn`` until it is not lock-held, as the verbs tell a caller to."""
    for _ in range(3000):
        try:
            return fn()
        except ApprovalError as exc:  # HandoffError is a subclass
            if exc.reason != "lock-held":
                return {"status": "refused", "reason": exc.reason}
            time.sleep(0.002)
    raise AssertionError("lock never freed")


def _create_worker(directory: str, started: str, start, out) -> None:
    start.wait()
    out.put(_retry(lambda: ho.create(directory, _fields(started))))


def _mark_worker(directory: str, hid: str, n: int, start, out) -> None:
    start.wait()
    nonce = f"{n:032x}"
    sets = {
        "cleanup.claim": "retired",
        "cleanup.by": "coord_1",
        "cleanup.at": T,
        "execution.nonce": nonce,
        "execution.start_intent_id": f"intent_{n}",
    }
    res = _retry(lambda: ho.mark(directory, hid, 1, "start-reserved", sets))
    out.put((n, nonce, res))


def _run(target, args_for) -> list:
    ctx = mp.get_context("fork")
    start, out = ctx.Event(), ctx.Queue()
    procs = [
        ctx.Process(target=target, args=args_for(n, start, out))
        for n in range(NWORKERS)
    ]
    for p in procs:
        p.start()
    start.set()
    results = [out.get(timeout=60) for _ in procs]
    for p in procs:
        p.join(timeout=60)
        assert p.exitcode == 0
    return results


def test_two_creates_at_once_make_one_record(tmp_path: Path) -> None:
    results = _run(_create_worker, lambda n, s, o: (str(tmp_path), T, s, o))
    assert sorted(r["status"] for r in results) == ["already"] * (NWORKERS - 1) + [
        "written"
    ]
    assert len(list((tmp_path / "handoff").glob("*.json"))) == 1


def test_creates_with_different_claims_make_one_record_and_the_rest_blocked(
    tmp_path: Path,
) -> None:
    results = _run(
        _create_worker,
        lambda n, s, o: (str(tmp_path), f"2026-12-01T10:00:{n:02d}Z", s, o),
    )
    assert sorted(r["status"] for r in results) == ["blocked"] * (NWORKERS - 1) + [
        "written"
    ]
    assert {r["reason"] for r in results if r["status"] == "blocked"} == {
        "handoff-open"
    }
    assert len(list((tmp_path / "handoff").glob("*.json"))) == 1


def test_two_creates_through_the_cli_at_once_make_one_record(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    repo = "IronbellyOrg/IronClaude"
    home = tmp_path / "home"
    monkeypatch.setenv("HOME", str(home))  # the forked workers inherit it
    put_watcher(home, repo, watcher_entry(9))
    folder = tmp_path / "9"
    folder.mkdir()
    # the route floor check of handoff-create reads the summary and the steps (issue 1083):
    # a bug of simple complexity with one valid step is not judged against the floor
    texts = {
        "launch-prompt.md": "launch-prompt.md",
        "next-steps.md": "1. `/sc:troubleshoot the symptom`\n",
        "issue-summary.md": "- Type: bug\n- Complexity: simple (rubric: `refs/claim.md`)\n",
    }
    files = []
    for name in ho.INPUT_NAMES:
        path = tmp_path / name
        path.write_text(texts[name])
        files.append(path)

    def worker(n: int, start, out) -> None:
        start.wait()
        args = [
            "handoff-create", str(folder), "--issue", "9", "--repo", repo,
            "--stage", "implement", "--level", "full", "--outcome", "ready",
            "--path", "/tmp/wt/issue-9", "--branch", "me/issue-9",
            "--match-key", "k", "--claim-started-at", T,
            "--launch-prompt", str(files[0]), "--next-steps", str(files[1]),
            "--issue-summary", str(files[2]),
        ]  # fmt: skip
        for _ in range(3000):
            res = CliRunner().invoke(issue_pipeline_group, args)
            if res.exit_code != 75:
                out.put((res.exit_code, res.output))
                return
            time.sleep(0.002)
        out.put((75, "never freed"))

    ctx = mp.get_context("fork")
    start, out = ctx.Event(), ctx.Queue()
    procs = [ctx.Process(target=worker, args=(n, start, out)) for n in range(2)]
    for p in procs:
        p.start()
    start.set()
    results = [out.get(timeout=60) for _ in procs]
    for p in procs:
        p.join(timeout=60)
    assert all(code == 0 for code, _ in results), results
    statuses = sorted(
        '"written"' if '"written"' in text else '"already"' for _, text in results
    )
    assert statuses == ['"already"', '"written"']
    assert len(list((folder / "handoff").glob("*.json"))) == 1


def test_concurrent_start_reserved_marks_have_one_winner(tmp_path: Path) -> None:
    hid = ho.create(tmp_path, _fields())["handoff_id"]
    results = _run(_mark_worker, lambda n, s, o: (str(tmp_path), hid, n, s, o))
    winners = [(n, nonce) for n, nonce, res in results if res["status"] == "written"]
    others = [res for _, _, res in results if res["status"] != "written"]
    assert len(winners) == 1
    assert len(others) == NWORKERS - 1
    assert all(r["status"] in ("conflict", "blocked") for r in others)
    assert len(list((tmp_path / "handoff").glob("*.start-intent"))) == 1
    (rec,) = ho.read_all(tmp_path)
    assert rec["state"] == "start-reserved"
    assert rec["revision"] == 2
    assert rec["execution"]["nonce"] == winners[0][1]


def _writer(directory: str, cycles: int, done) -> None:
    try:
        _write_cycles(directory, cycles)
    finally:
        done.set()  # a failing writer must not leave the reader spinning


def _write_cycles(directory: str, cycles: int) -> None:
    for i in range(cycles):
        started = f"2026-12-01T{i // 3600 % 24:02d}:{i // 60 % 60:02d}:{i % 60:02d}Z"
        res = _retry(lambda s=started: ho.create(directory, _fields(s, "failed")))
        assert res["status"] == "written", res
        hid = res["handoff_id"]
        res = _retry(
            lambda h=hid: ho.mark(directory, h, 1, None, {"coordinator_id": "c1"})
        )
        assert res["status"] == "written", res
        res = _retry(lambda h=hid: ho.mark(directory, h, 2, "settled", {}))
        assert res["status"] == "written", res


def _reader(directory: str, done, out) -> None:
    reads = bad = 0
    while not done.is_set():
        try:
            ho.read_all(directory)
        except ApprovalError:
            bad += 1
        reads += 1
    out.put((reads, bad))


def test_a_reader_never_sees_a_partial_record_during_200_cycles(
    tmp_path: Path,
) -> None:
    ctx = mp.get_context("fork")
    done, out = ctx.Event(), ctx.Queue()
    reader = ctx.Process(target=_reader, args=(str(tmp_path), done, out))
    writer = ctx.Process(target=_writer, args=(str(tmp_path), 200, done))
    reader.start()
    writer.start()
    writer.join(timeout=300)
    assert writer.exitcode == 0
    reads, bad = out.get(timeout=60)
    reader.join(timeout=60)
    assert reads > 0
    assert bad == 0
    records = ho.read_all(tmp_path)
    assert len(records) == 200
    assert {r["state"] for r in records} == {"settled"}
