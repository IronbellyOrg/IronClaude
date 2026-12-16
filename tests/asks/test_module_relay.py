"""The ask relay as an engine tick module (issue 1399).

``AsksRelayModule`` runs the work of ``asks relay --send`` on the sweep scan the tick hands it. Every
test keeps the ledgers under ``tmp_path``, fakes the Orca runner and the coordinator Run lookup, and
starts no process.
"""

from __future__ import annotations

import json
import time

import pytest

from superclaude.cli.asks import module as ask_module
from superclaude.cli.asks import relay, store
from superclaude.cli.coord_watch import target as watch_target
from superclaude.cli.engine import worker
from superclaude.cli.engine.contract import ModuleContext, ModuleOutput
from superclaude.cli.engine.state import LockTimeout, read_module_state, root_key
from superclaude.cli.sweep import ledger as run_ledger

from .test_asks import NOW, RUN, an_ask, payload_of

OTHER = "run_ffffffffffff"
MODULE = ask_module.MODULE
ASK_ID = "ask1:S1:rec:u-1#0"


@pytest.fixture
def env(tmp_path, monkeypatch):
    """Ledgers under tmp_path, a recording Orca runner and a settable coordinator-Run lookup."""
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
    return e


def ctx_of(env, scan, *, seconds_left=100.0, now=NOW, upstream=True):
    hand_off = (
        {"sweep": ModuleOutput(True, {"sweep": scan}, None, 0)} if upstream else {}
    )
    return ModuleContext(
        now=now,
        deadline=time.monotonic() + seconds_left,
        root=env.tmp,
        state_dir=env.tmp / "state",
        params={"ledger_file": env.asks_file, "run_ledger_file": env.run_file},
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
