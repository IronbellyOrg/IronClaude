"""Task 3: two processes at once never make a second row."""

from __future__ import annotations

import multiprocessing as mp
import time
from pathlib import Path

from superclaude.cli.issue_pipeline import approval_record as ar
from superclaude.cli.issue_watch.record import FileStore

H = "0123456789abcdef" * 4
T = "2026-11-16T10:00:00Z"


def _retry(fn):
    """Call ``fn`` until it is not lock-held, as the verbs tell a caller to."""
    for _ in range(2000):
        try:
            return fn()
        except ar.ApprovalError as exc:
            if exc.reason != "lock-held":
                return ("refused", exc.reason)
            time.sleep(0.002)
    raise AssertionError("lock never freed")


def _create_worker(directory: str, n: int, start, out) -> None:
    start.wait()
    out.put(
        _retry(
            lambda: ar.record_create(
                directory, 9, "plan", H, "comment", f"c{n}", f"u{n}", T
            )
        )["result"]
    )


def _adopt_worker(directory: str, start, out) -> None:
    start.wait()
    try:
        out.put(
            ar.adopt_create(directory, 9, "plan", T, repo="IronbellyOrg/IronClaude")[
                "result"
            ]
        )
    except ar.ApprovalError as exc:
        out.put(exc.reason)


def _run(target, args_for) -> list:
    ctx = mp.get_context("fork")
    start, out = ctx.Event(), ctx.Queue()
    procs = [ctx.Process(target=target, args=args_for(n, start, out)) for n in range(6)]
    for p in procs:
        p.start()
    start.set()
    results = [out.get(timeout=30) for _ in procs]
    for p in procs:
        p.join(timeout=30)
        assert p.exitcode == 0
    return results


def test_concurrent_record_create_makes_one_row_and_one_winner(tmp_path: Path) -> None:
    d = tmp_path / "a"
    ar.init_dir(d)
    ar.adopt_create(d, 9, "plan", T, repo="IronbellyOrg/IronClaude")
    ar.adopt_mark(d, 9, "plan", "started", "ctx_1", T)
    results = _run(_create_worker, lambda n, s, o: (str(d), n, s, o))
    assert sorted(results) == ["created"] + ["exists"] * 5
    assert len(list(d.glob("approval-*.json"))) == 1
    assert len(ar.record_show(d, 9, "plan", H)["evidence"]) == 6  # every retry appended


def test_concurrent_adopt_create_has_one_reserved_winner(tmp_path: Path) -> None:
    d = tmp_path / "b"
    ar.init_dir(d)
    results = _run(_adopt_worker, lambda n, s, o: (str(d), s, o))
    assert results.count("created") == 1
    assert all(r in ("created", "uncertain-launch", "lock-held") for r in results)
    assert len(list(d.glob("adoption-*.json"))) == 1
    assert ar.adopt_show(d, 9, "plan")["state"] == "reserved"


# --- issue 1626 Task 7: round 2 (green-only: the settle step and the round helpers exist) ----


def _settled_round_1(d: Path) -> None:
    ar.init_dir(d)
    ar.adopt_create(d, 9, "plan", T, repo="IronbellyOrg/IronClaude")
    ar.adopt_mark(d, 9, "plan", "started", "ctx_1", T)
    ar.adopt_mark(d, 9, "plan", "settled", "ctx_1", T)


def _one_creator(directory: str, out) -> None:
    try:
        out.put(
            ar.adopt_create(directory, 9, "plan", T, repo="IronbellyOrg/IronClaude")[
                "result"
            ]
        )
    except ar.ApprovalError as exc:
        out.put(exc.reason)


def test_six_concurrent_default_creators_after_round_1_is_settled_make_one_round_2(
    tmp_path: Path,
) -> None:
    d = tmp_path / "c"
    _settled_round_1(d)
    results = _run(_adopt_worker, lambda n, s, o: (str(d), s, o))
    assert results.count("created") == 1
    # the five losers get a closed refusal; which word depends on who holds the lock
    # when they arrive (uncertain-launch or lock-held), so no one word is asserted
    refusals = [r for r in results if r != "created"]
    assert len(refusals) == 5
    assert all(isinstance(r, str) and r for r in refusals)
    # round 1 and round 2 only: exactly two adoption files after one winner
    assert len(list(d.glob("adoption-*.json"))) == 2
    row = ar.adopt_show(d, 9, "plan")
    assert (row["round"], row["state"]) == (2, "reserved")


def test_a_creator_that_meets_a_held_lock_is_lock_held_and_the_next_one_wins(
    tmp_path: Path,
) -> None:
    d = tmp_path / "d"
    _settled_round_1(d)
    ctx = mp.get_context("fork")
    with FileStore(d).lock():  # held here, so the creator below can only get lock-held
        out = ctx.Queue()
        p = ctx.Process(target=_one_creator, args=(str(d), out))
        p.start()
        assert out.get(timeout=30) == "lock-held"
        p.join(timeout=30)
        assert p.exitcode == 0
    assert len(list(d.glob("adoption-*.json"))) == 1  # no round 2 yet
    out = ctx.Queue()
    p = ctx.Process(target=_one_creator, args=(str(d), out))
    p.start()
    assert out.get(timeout=30) == "created"
    p.join(timeout=30)
    assert p.exitcode == 0
    assert len(list(d.glob("adoption-*.json"))) == 2
