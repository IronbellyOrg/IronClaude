"""The ask relay as an engine tick module (issue 1399).

``AsksRelayModule`` runs the work of ``asks relay --send`` on the sweep scan the tick hands it. Every
test keeps the ledgers under ``tmp_path``, fakes the Orca runner and the coordinator Run lookup, and
starts no process.
"""

from __future__ import annotations

import json
import time
from pathlib import Path

import pytest

from superclaude.cli.asks import decision_ingest, relay, store
from superclaude.cli.asks import module as ask_module
from superclaude.cli.asks.decision_fold import fold
from superclaude.cli.asks.decision_store import LOCK_NAME, read_source
from superclaude.cli.coord_watch import target as watch_target
from superclaude.cli.engine import orca as engine_orca
from superclaude.cli.engine import registry, worker
from superclaude.cli.engine.contract import ModuleContext, ModuleOutput
from superclaude.cli.engine.state import (
    LockTimeout,
    locked,
    read_module_state,
    root_key,
)
from superclaude.cli.sweep import ledger as run_ledger

from . import test_decision_matching as tm
from .test_asks import NOW, RUN, an_ask, payload_of
from .test_decision_append import lines_of
from .test_decision_rollup import FakeGit, porcelain

OTHER = "run_ffffffffffff"
# the real lookup, kept before ``env`` replaces it
REAL_FIND = watch_target.find_coordinator_run
MODULE = ask_module.MODULE
ASK_ID = "ask1:S1:rec:u-1#0"


@pytest.fixture
def env(tmp_path, monkeypatch):
    """Ledgers under tmp_path, a recording Orca runner and a settable coordinator-Run lookup.

    The decision ledger (issue 989) is healthy here: a fake git answer lists the checkout of the
    engine root (``e.main``), one worktree (``e.work``) and the Coordinator checkout (``e.coordinator``),
    all under ``tmp_path``, and the home folder holds no transcript. The old reason assertions below
    therefore see no ledger token.
    """
    asks_file = tmp_path / "state" / "asks.json"
    run_file = tmp_path / "state" / "run-ledger.json"
    run_file.parent.mkdir(parents=True)
    run_file.write_text(
        json.dumps({"version": 1, "generated_at": "2026-11-08T11:00:00Z", "runs": []})
    )
    monkeypatch.setenv("SUPERCLAUDE_ASK_LEDGER", str(asks_file))
    monkeypatch.setenv("SUPERCLAUDE_RUN_LEDGER", str(run_file))
    sent: list[list[str]] = []
    answers = {"orca": (0, json.dumps({"ok": True, "result": {"id": "msg_1"}}))}

    def runner(argv):
        sent.append(argv)
        return answers["orca"]

    monkeypatch.setattr(relay, "orca_runner", runner)
    found = {"v": relay.Discovery("found", run_id=RUN)}
    monkeypatch.setattr(watch_target, "find_coordinator_run", lambda ctx: found["v"])

    class Env:
        pass

    e = Env()
    e.asks_file, e.run_file, e.sent, e.answers, e.found = (
        asks_file,
        run_file,
        sent,
        answers,
        found,
    )
    e.tmp = tmp_path
    base = tmp_path.resolve()
    e.main, e.work, e.coordinator = (
        base,  # the engine root of ``ctx_of``
        base / "worktrees" / "issue-989",
        base / "worktrees" / "Coordinator",
    )
    for folder in (e.work, e.coordinator):
        folder.mkdir(parents=True)
    e.git = FakeGit(
        porcelain(
            (e.main, "master"),
            (e.work, "ironbelly/issue-989"),
            (e.coordinator, "Coordinator"),
        )
    )
    monkeypatch.setattr(ask_module, "git_runner", e.git)
    monkeypatch.setenv("HOME", str(base / "home"))
    for folder in (e.main, e.work, e.coordinator, Path.home()):
        assert base in (folder, *folder.parents)  # every writable root is temporary
    e.work_file = e.work / ".dev" / "decisions" / "issue-989.jsonl"
    e.coordinator_file = e.coordinator / ".dev" / "decisions" / "Coordinator.jsonl"
    return e


def ctx_of(env, scan, *, seconds_left=100.0, now=NOW, upstream=True, **params):
    hand_off = (
        {"sweep": ModuleOutput(True, {"sweep": scan}, None, 0)} if upstream else {}
    )
    return ModuleContext(
        now=now,
        deadline=time.monotonic() + seconds_left,
        root=env.tmp,
        state_dir=env.tmp / "state",
        params={
            "ledger_file": env.asks_file,
            "run_ledger_file": env.run_file,
            **params,
        },
        upstream=hand_off,
    )


def run_module(ctx):
    rows = MODULE.ingest(MODULE.gather(ctx), ctx)
    return MODULE.output(MODULE.process(rows, ctx), ctx)


def sends(env):
    return [a for a in env.sent if a[:2] == ["orchestration", "send"]]


def ask_row(env):
    return store.read_store(env.asks_file)["asks"][ASK_ID]


def test_a_pending_ask_is_sent_once_to_the_coordinator_run_and_not_again(env, tmp_path):
    scan = payload_of(tmp_path, [an_ask()])

    first = run_module(ctx_of(env, scan))
    second = run_module(ctx_of(env, scan))

    assert (first.ok, first.reason) == (True, None)
    assert first.payload["relayed"] == 1
    [call] = sends(env)
    assert call[call.index("--to") + 1] == f"run:{RUN}"
    assert call[call.index("--from") + 1] == "ask-relay"
    assert second.payload["relayed"] == 0 and len(sends(env)) == 1


def test_a_complete_scan_records_last_scan_at_in_the_run_ledger(env, tmp_path):
    assert run_ledger.last_scan(env.run_file) is None

    run_module(ctx_of(env, payload_of(tmp_path, [])))

    assert run_ledger.last_scan(env.run_file) is not None


def test_a_lookup_that_finds_no_run_falls_back_to_the_one_run_of_the_scan(
    env, tmp_path
):
    env.found["v"] = relay.Discovery("missing", message="no coordinator Run")
    scan = payload_of(tmp_path, [an_ask()])  # scope.runs holds exactly RUN

    out = run_module(ctx_of(env, scan))

    assert (out.ok, out.reason) == (True, None)
    [call] = sends(env)
    assert call[call.index("--to") + 1] == f"run:{RUN}"


def test_the_coordinator_run_found_by_the_lookup_wins_over_the_run_of_the_scan(
    env, tmp_path
):
    env.found["v"] = relay.Discovery("found", run_id=OTHER)
    scan = payload_of(tmp_path, [an_ask()])  # the scan names RUN alone

    out = run_module(ctx_of(env, scan))

    assert (out.ok, out.reason) == (True, None)
    [call] = sends(env)
    assert call[call.index("--to") + 1] == f"run:{OTHER}"
    assert ask_row(env)["run_id"] == OTHER


def test_no_run_at_all_sends_nothing_and_ends_degraded_run_mismatch(env, tmp_path):
    env.found["v"] = relay.Discovery("missing", message="no coordinator Run")
    scan = payload_of(tmp_path, [an_ask()])
    scan["scope"]["runs"] = [RUN, OTHER]  # two Runs: the scan names none

    out = run_module(ctx_of(env, scan))

    assert (out.ok, out.reason) == (True, ask_module.REASON_RUN)
    assert sends(env) == []


def test_a_refused_send_ends_degraded_send_failed_and_is_sent_on_a_later_tick(
    env, tmp_path
):
    scan = payload_of(tmp_path, [an_ask()])
    env.answers["orca"] = (1, "")

    refused = run_module(ctx_of(env, scan))

    assert (refused.ok, refused.reason) == (True, ask_module.REASON_SEND)
    assert refused.payload["failed"] == 1 and ask_row(env)["delivery"] == "uncertain"

    env.answers["orca"] = (0, json.dumps({"ok": True, "result": {"id": "msg_2"}}))
    later = run_module(ctx_of(env, scan))

    assert (later.reason, later.payload["relayed"]) == (None, 1)
    assert ask_row(env)["delivery"] == "delivered"


def test_an_incomplete_scan_ends_degraded_coverage_unknown(env, tmp_path):
    scan = payload_of(tmp_path, [an_ask()], unknown=True)

    out = run_module(ctx_of(env, scan))

    assert (out.ok, out.reason) == (True, ask_module.REASON_COVERAGE)
    assert out.payload["scan"] == "coverage-unknown"


def test_a_missing_sweep_hand_off_ends_failed_scan_failed(env):
    out = run_module(ctx_of(env, {}, upstream=False))

    assert (out.ok, out.reason) == (False, ask_module.REASON_SCAN)
    assert sends(env) == []


def test_too_little_time_skips_the_send_and_leaves_the_ask_open(env, tmp_path):
    scan = payload_of(tmp_path, [an_ask()])

    out = run_module(
        ctx_of(env, scan, seconds_left=10.0)
    )  # under the 30 s a send needs

    # a deadline deferral is pending delivery, so the tick is degraded, never plain success
    assert (out.ok, out.reason) == (True, ask_module.REASON_DEFERRED)
    assert out.payload["deferred"] == 1 and out.payload["relayed"] == 0
    assert out.payload["skipped"] == 0
    assert sends(env) == []
    assert ask_row(env)["delivery"] == "open"


def test_a_lock_timeout_ends_failed_lock_timeout(env, tmp_path, monkeypatch):
    def locked_out(*args, **kwargs):
        raise LockTimeout("busy")

    monkeypatch.setattr(relay, "send", locked_out)

    out = run_module(ctx_of(env, payload_of(tmp_path, [an_ask()])))

    assert (out.ok, out.reason) == (False, ask_module.REASON_LOCK)


@pytest.mark.parametrize(
    ("refuse", "status", "reason"),
    [(False, "success", None), (True, "degraded", ask_module.REASON_SEND)],
)
def test_the_worker_maps_the_output_to_the_state_record(
    env, tmp_path, refuse, status, reason
):
    if refuse:
        env.answers["orca"] = (1, "")
    scan = payload_of(tmp_path, [an_ask()])
    root = env.tmp
    outputs: dict = {}

    final = worker.run_attempt(
        ask_module.SPEC,
        MODULE,
        key=root_key(root),
        root=root,
        state_home=env.tmp / "engine-state",
        retry=False,
        deadline_cap=time.monotonic() + 100,
        upstream={"sweep": ModuleOutput(True, {"sweep": scan}, None, 0)},
        outputs=outputs,
    )

    assert (final.status, final.reason_code) == (status, reason)
    record, _ = read_module_state(
        worker.module_state_path(root_key(root), "asks", env.tmp / "engine-state")
    )
    assert record is not None and record.status == status


# =====================================================================================
# The decision ledger steps of ``output`` (issue 989, Task 12; checks A and H, NFR-006).
# Every ledger file, transcript and cursor sits under ``tmp_path`` (the ``env`` fixture asserts it).
# The tests that carry no ``stand_in`` mark build no successful tool result.
# =====================================================================================


def work_ask(env, ask_id=ASK_ID, **kw):
    """An ask of the project of ``env.work``, the one registered worktree of the fake answer."""
    return an_ask(ask_id, project_key=relay._project_key(str(env.work)), **kw)


def work_scan(env, tmp_path, asks, **kw):
    scan = payload_of(tmp_path, asks, **kw)
    scan["scope"]["root"] = str(env.work)
    return scan


def asked_ids(path):
    return [e["ask_id"] for e in lines_of(path) if e["event"] == "asked"]


def tape_of(env, session, *records):
    """A transcript of ``session`` in the project folder of ``env.work`` (under the temporary home)."""
    folder = Path.home() / ".claude" / "projects" / relay._project_key(str(env.work))
    folder.mkdir(parents=True, exist_ok=True)
    path = folder / f"{session}.jsonl"
    path.write_text("".join(json.dumps(r) + "\n" for r in records))
    assert env.tmp.resolve() in path.resolve().parents
    return path


def test_a_tick_writes_one_asked_per_ask_before_it_is_sent_and_a_second_tick_writes_nothing(
    env, tmp_path, monkeypatch
):
    other = "ask1:S1:rec:u-2#0"
    scan = work_scan(env, tmp_path, [work_ask(env), work_ask(env, other)])
    unspied = relay.orca_runner
    at_send: list[list[str]] = []

    def spy(argv):
        if argv[:2] == ["orchestration", "send"]:
            at_send.append(
                asked_ids(env.work_file)
            )  # what the ledger holds as the send starts
        return unspied(argv)

    monkeypatch.setattr(relay, "orca_runner", spy)

    first = run_module(ctx_of(env, scan))
    held = env.work_file.read_bytes()
    second = run_module(ctx_of(env, scan))

    assert (first.reason, first.payload["relayed"]) == (None, 2)
    assert at_send == [[ASK_ID, other], [ASK_ID, other]]  # both written before any send
    assert asked_ids(env.work_file) == [ASK_ID, other]
    assert (second.reason, second.payload["relayed"]) == (None, 0)
    assert env.work_file.read_bytes() == held and len(sends(env)) == 2
    assert first.payload["ledger_reasons"] == second.payload["ledger_reasons"] == []


def test_the_tick_sends_the_code_of_the_asked_event_on_line_2_of_the_body(
    env, tmp_path
):
    scan = work_scan(env, tmp_path, [work_ask(env)])
    run_module(ctx_of(env, scan))
    (asked,) = [e for e in lines_of(env.work_file) if e["event"] == "asked"]
    (argv,) = sends(env)
    body = argv[argv.index("--body") + 1].splitlines()
    assert body[0] == f"[ASK-RELAY] {ASK_ID}"
    assert body[1].endswith(f"  Code: {asked['code']}")


def test_a_busy_ledger_still_relays_the_ask_and_the_next_tick_writes_the_missing_line(
    env, tmp_path
):
    scan = work_scan(env, tmp_path, [work_ask(env)])
    env.work_file.parent.mkdir(parents=True)

    with locked(env.work_file, lock_name=LOCK_NAME):
        held = run_module(ctx_of(env, scan, ledger_lock_timeout=0.2))

    assert (held.ok, held.reason) == (True, ask_module.REASON_LEDGER)
    assert held.payload["ledger_reasons"] == ["ledger_unwritten", "lock_timeout"]
    assert held.payload["relayed"] == 1 and len(sends(env)) == 1
    assert not env.work_file.exists()

    later = run_module(ctx_of(env, scan))

    assert (later.ok, later.reason, later.payload["ledger_reasons"]) == (True, None, [])
    assert asked_ids(env.work_file) == [ASK_ID]
    assert later.payload["relayed"] == 0 and len(sends(env)) == 1  # sent once only


def test_a_relay_reason_and_a_ledger_token_report_the_relay_reason_and_list_both(
    env, tmp_path
):
    scan = work_scan(env, tmp_path, [work_ask(env)])
    env.answers["orca"] = (1, "")  # the send is refused
    env.work_file.parent.mkdir(parents=True)

    with locked(env.work_file, lock_name=LOCK_NAME):
        out = run_module(ctx_of(env, scan, ledger_lock_timeout=0.2))

    assert (out.ok, out.reason) == (True, ask_module.REASON_SEND)
    assert out.payload["ledger_reasons"] == ["ledger_unwritten", "lock_timeout"]
    assert out.payload["failed"] == 1


def test_a_missing_coordinator_checkout_is_a_token_and_the_relay_still_goes_out(
    env, tmp_path
):
    env.git.listing = porcelain((env.main, "master"), (env.work, "ironbelly/issue-989"))
    scan = work_scan(env, tmp_path, [work_ask(env)])  # the ask resolves to its worktree

    out = run_module(ctx_of(env, scan))

    assert (out.ok, out.reason) == (True, ask_module.REASON_CHECKOUT_MISSING)
    assert out.payload["ledger_reasons"] == ["coordinator_checkout_missing"]
    assert asked_ids(env.work_file) == [ASK_ID] and len(sends(env)) == 1


def test_an_ambiguous_coordinator_checkout_and_an_unplaced_ask_fail_the_ledger_not_the_relay(
    env, tmp_path
):
    second = env.coordinator.parent / "Coordinator-2"
    second.mkdir()
    env.git.listing = porcelain(
        (env.main, "master"), (env.coordinator, "Coordinator"), (second, "Coordinator")
    )
    scan = payload_of(
        tmp_path, [an_ask()]
    )  # no registered worktree has this ask's project

    out = run_module(ctx_of(env, scan))

    assert (out.ok, out.reason) == (True, ask_module.REASON_LEDGER)
    assert out.payload["ledger_reasons"] == [
        "ledger_unwritten",
        "coordinator_checkout_ambiguous",
    ]
    assert len(sends(env)) == 1 and not env.coordinator_file.exists()


def test_a_listing_that_fails_degrades_the_run_and_still_relays(env, tmp_path):
    env.git.listing = 1  # the worktree listing fails
    scan = work_scan(env, tmp_path, [work_ask(env)])

    out = run_module(ctx_of(env, scan))

    assert (out.ok, out.reason) == (True, ask_module.REASON_LEDGER)
    assert out.payload["ledger_reasons"] == ["ledger_unwritten"]
    assert len(sends(env)) == 1


def test_the_reason_slot_has_one_order_and_the_relay_reasons_win():
    assert ask_module.REASON_ORDER == (
        "run_mismatch",
        "send_failed",
        "coverage_unknown",
        "send_deferred",
        "ledger_unwritten",
        "lock_timeout",
        "coordinator_checkout_missing",
        "coordinator_checkout_ambiguous",
        "mirror_diverged",
        "mirror_pending",
        "cursor_behind",
    )
    pick = ask_module.pick_reason
    assert pick(()) is None
    assert pick({"cursor_behind", "mirror_pending", "lock_timeout"}) == "lock_timeout"
    assert pick({"mirror_diverged", "coverage_unknown"}) == "coverage_unknown"
    assert pick({"send_deferred", "run_mismatch", "ledger_unwritten"}) == "run_mismatch"


def test_the_forward_read_after_the_relay_records_an_ask_the_scan_never_showed(
    env, tmp_path
):
    tape = tape_of(env, "S2", tm.says("aaaa1111", "Approve the plan?", 1))
    scan = work_scan(
        env, tmp_path, []
    )  # an empty complete scan: the ask is in the transcript

    first = run_module(ctx_of(env, scan))
    held = env.work_file.read_bytes()
    second = run_module(ctx_of(env, scan))

    assert (first.ok, first.reason) == (True, None)
    assert asked_ids(env.work_file) == ["ask1:S2:rec:aaaa1111#0"]
    cursor = env.tmp / "state" / decision_ingest.CURSOR_NAME
    assert str(tape) in json.loads(cursor.read_text())["transcripts"]
    assert second.reason is None and env.work_file.read_bytes() == held
    assert sends(env) == []  # the forward read only writes the ledger


def test_a_forward_read_with_no_time_left_ends_degraded_cursor_behind(env, tmp_path):
    tape_of(env, "S2", tm.says("aaaa1111", "Approve the plan?", 1))
    scan = work_scan(env, tmp_path, [])

    out = run_module(
        ctx_of(env, scan, seconds_left=4.0)
    )  # under the 5 s the reader leaves

    assert (out.ok, out.reason) == (True, ask_module.REASON_CURSOR_BEHIND)
    assert out.payload["ledger_reasons"] == ["cursor_behind"]
    assert not env.work_file.exists()


def test_the_ledger_work_for_2000_open_entries_finishes_within_five_seconds(
    env, tmp_path
):
    asks = [work_ask(env, f"ask1:S1:rec:u-{i}#0") for i in range(2000)]
    scan = work_scan(env, tmp_path, asks)
    sources = decision_ingest.source_map(env.git, env.main)
    # the 2,000 open entries are built by real appends (about 5 ms each, so the build is not timed)
    built = decision_ingest.record_scan(scan, NOW, sources=sources)
    assert (built.asked, built.unwritten) == (2000, [])
    assert len(fold([("issue-989", read_source(env.work_file))]).outstanding) == 2000
    tape_of(env, "S2", tm.says("aaaa1111", "Approve the plan?", 1))
    ctx = ctx_of(env, scan)

    began = time.monotonic()
    # the ledger steps of one tick over the 2,000 open entries: step 1 and the forward read
    recorded = MODULE._record(scan, RUN, sources, ctx)
    read = MODULE._forward(RUN, sources, ctx)
    ledger_s = time.monotonic() - began

    assert (recorded, read) == (set(), set())
    assert ledger_s < 5.0, f"{ledger_s:.2f} s for 2,000 open entries"
    assert len(asked_ids(env.work_file)) == 2001  # the transcript's ask was written too


def test_no_new_engine_module_timer_or_wake_is_registered():
    assert registry.MODULES == (
        "superclaude.cli.sweep.module:SPEC",
        "superclaude.cli.asks.module:SPEC",
        "superclaude.cli.coord_watch.module:SPEC",
        "superclaude.cli.unstick.module:SPEC",  # issue 1264, not an ask module
    )
    names = [s.name for s in registry.modules()]
    assert names == ["sweep", "asks", "coord_watch", "unstick"]
    assert ask_module.SPEC.needs == ("sweep",)
    assert ask_module.SPEC.trigger == "engine-tick"


# =====================================================================================
# The mirror copy step of ``output`` (issue 989, Task 15; requirements 6.7 steps 1, 2 and 5, check O).
# =====================================================================================


def test_a_grown_source_reaches_its_mirror_in_the_same_tick_and_after_the_relay(
    env, tmp_path
):
    scan = work_scan(env, tmp_path, [work_ask(env)])
    mirror = env.coordinator / ".dev" / "decisions" / "issue-989.jsonl"

    first = run_module(ctx_of(env, scan))

    assert (first.ok, first.reason) == (True, None)
    assert mirror.read_bytes() == env.work_file.read_bytes() != b""
    assert first.payload["mirror_folder_warning"] is False
    assert len(sends(env)) == 1 and not env.coordinator_file.exists()
    held = mirror.stat().st_mtime_ns
    second = run_module(ctx_of(env, scan))  # nothing grew: nothing is written
    assert (second.reason, mirror.stat().st_mtime_ns) == (None, held)


def test_a_diverged_mirror_ends_degraded_and_the_relay_still_goes_out(env, tmp_path):
    scan = work_scan(env, tmp_path, [work_ask(env)])
    run_module(ctx_of(env, scan))
    mirror = env.coordinator / ".dev" / "decisions" / "issue-989.jsonl"
    first_line = env.work_file.read_bytes().split(b"\n", 1)[0] + b"\n"
    mirror.write_bytes(first_line + b"edited by hand\n")
    env.work_file.write_bytes(env.work_file.read_bytes() * 1)  # unchanged source

    out = run_module(ctx_of(env, scan))

    assert (out.ok, out.reason) == (True, ask_module.REASON_MIRROR_DIVERGED)
    assert out.payload["ledger_reasons"] == ["mirror_diverged"]
    assert mirror.read_bytes() == first_line + b"edited by hand\n"


def test_a_missing_coordinator_checkout_copies_nothing_and_keeps_its_token(
    env, tmp_path
):
    env.git.listing = porcelain((env.main, "master"), (env.work, "ironbelly/issue-989"))
    scan = work_scan(env, tmp_path, [work_ask(env)])

    out = run_module(ctx_of(env, scan))

    assert out.payload["ledger_reasons"] == ["coordinator_checkout_missing"]
    assert not (env.coordinator / ".dev").exists()


def test_a_module_budget_under_the_reserve_leaves_the_mirror_pending_and_the_next_tick_copies(
    env, tmp_path
):
    scan = work_scan(env, tmp_path, [work_ask(env)])
    mirror = env.coordinator / ".dev" / "decisions" / "issue-989.jsonl"

    # 4 s left: the source line is written by step 1, the send waits (the relay reason wins the
    # single slot), and the copy is skipped under its 5 s reserve and listed as pending
    short = run_module(ctx_of(env, scan, seconds_left=4.0))

    assert (short.ok, short.reason) == (True, ask_module.REASON_DEFERRED)
    assert short.payload["ledger_reasons"] == ["mirror_pending"]
    assert env.work_file.exists() and not mirror.exists()

    later = run_module(ctx_of(env, scan))

    assert later.reason is None and mirror.read_bytes() == env.work_file.read_bytes()


def test_a_coordinator_run_on_the_second_page_gets_the_ask(env, monkeypatch):
    """Issue 1735: the real lookup reads every page, so the missed question is passed on."""
    monkeypatch.setattr(watch_target, "find_coordinator_run", REAL_FIND)
    monkeypatch.setattr(watch_target, "_origin_name", lambda ctx: ("IronClaude", ""))

    def run_list(argv):
        # not the Run the scan names: a lookup that finds nothing falls back to that one
        row = {"id": OTHER, "objective": "COORD-IronClaude: relay"}
        later = "--cursor" in argv
        result = {"runs": [row]} if later else {"runs": [], "nextCursor": "c1"}
        return 0, json.dumps({"ok": True, "result": result})

    monkeypatch.setattr(engine_orca, "orca_runner", run_list)

    run_module(ctx_of(env, payload_of(env.tmp, [an_ask()])))

    [send] = sends(env)
    assert send[send.index("--to") + 1] == f"run:{OTHER}"


def test_two_relayed_asks_of_one_worktree_read_its_ledger_once(
    env, tmp_path, monkeypatch
):
    other = "ask1:S1:rec:u-2#0"
    scan = work_scan(env, tmp_path, [work_ask(env), work_ask(env, other)])
    real_code = decision_ingest.asked_code
    real_read = decision_ingest.read_source
    reads: list = []

    def counted(ask, sources, cache=None):
        with monkeypatch.context() as patch:
            patch.setattr(
                decision_ingest,
                "read_source",
                lambda path: reads.append(path) or real_read(path),
            )
            return real_code(ask, sources, cache)

    monkeypatch.setattr(decision_ingest, "asked_code", counted)
    run_module(ctx_of(env, scan))

    assert len(sends(env)) == 2 and reads == [env.work_file]
