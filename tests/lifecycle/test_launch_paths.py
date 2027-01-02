"""Process-level lifecycle matrix of the shipped ask-relay automation (issue 1271).

Every case starts fresh child processes (the precheck, then the prompt command) against the
strict fake Orca and a real sweep child, in a private linked checkout built by ``conftest.py``.
"""

from __future__ import annotations

import json
import os
import subprocess
import sys
import time
from dataclasses import replace

import pytest

from superclaude.cli.sweep import probes
from superclaude.cli.sweep.commands import _find_root
from superclaude.cli.sweep.ledger import read_ledger
from superclaude.cli.sweep.scope import ledger_entry_in_scope, project_scope
from tests.lifecycle.conftest import (
    ASK_FOREIGN,
    ASK_H_ID,
    ASK_LOOK,
    ASK_OWN,
    ASK_SIB,
    FIXTURES,
    LEGACY_ROW,
    NO_BINDING,
    ORIGIN_URL,
    LedgerRun,
    P,
    Proc,
    Q,
    Row,
    ShimSpec,
    World,
    X,
    ask_id_of,
    bound_reply,
    deliver,
    idle,
    orca_row,
    save_evidence,
    seeded_ask,
    stop,
    teardown_rows,
)

# R1's world: unbound, the project Run in the run-list, a two-Run ledger, one ask of the checkout.
R1_WORLD = World(
    ledger_runs=(LedgerRun(P), LedgerRun(Q)), ledger_present=True, asks=(ASK_OWN,)
)


def test_row_layout_is_a_linked_checkout(row):
    top = row.run("git rev-parse --show-toplevel")
    assert (top.returncode, top.stdout.strip()) == (0, str(row.checkout))
    origin = row.run("git remote get-url origin")
    assert (origin.returncode, origin.stdout.strip()) == (0, ORIGIN_URL)
    assert (row.checkout / ".git").is_file()
    scope = project_scope(row.checkout)
    assert scope.known and scope.main == row.main
    assert _find_root(row.checkout / "sub" / "..") == row.checkout
    assert sorted(p.name for p in row.checkout.parent.iterdir()) == [
        "issue-1",
        "issue-2",
    ]


def test_row_environment_is_built_from_scratch(row, monkeypatch, tmp_path):
    outer = {
        "SUPERCLAUDE_ASK_LEDGER": str(tmp_path.parent / "outer-asks.json"),
        "SUPERCLAUDE_RUN_LEDGER": str(tmp_path.parent / "outer-runs.json"),
    }
    for key, value in outer.items():
        monkeypatch.setenv(key, value)
    root = str(row.root)
    for key, value in row.env.items():
        if key == "LIFECYCLE_SUPERCLAUDE_SRC":
            continue
        if key == "PATH":
            assert all(p.startswith(root) for p in value.split(os.pathsep))
        elif value.startswith("/"):
            assert value.startswith(root), key
    assert row.run("superclaude --version").returncode == 0
    assert not any(os.path.exists(v) for v in outer.values())
    assert row.env["SUPERCLAUDE_ASK_LEDGER"] != outer["SUPERCLAUDE_ASK_LEDGER"]


def _is_alive(pid: int) -> bool:
    """True while ``pid`` runs. A killed child that nobody reaped is a zombie and counts as dead.

    ``os.kill(pid, 0)`` still succeeds on a zombie, and in a container whose PID 1 does not reap
    orphans the killed grandchild stays a zombie for good.
    """
    try:
        os.kill(pid, 0)
    except ProcessLookupError:
        return False
    try:
        with open(f"/proc/{pid}/stat", encoding="utf-8") as stat:
            return stat.read().rpartition(")")[2].split()[0] != "Z"
    except OSError:  # no /proc, or the process is gone between the two reads
        return True


def test_a_zombie_does_not_count_as_a_surviving_child():
    if not os.path.exists("/proc/self/stat"):
        pytest.skip("needs /proc to tell a zombie from a running process")
    child = subprocess.Popen([sys.executable, "-c", "pass"])
    try:
        deadline = time.monotonic() + 10
        while time.monotonic() < deadline and _is_alive(child.pid):
            time.sleep(0.05)
        # the child has exited but is not reaped yet: the old check would still see it
        os.kill(child.pid, 0)
        assert not _is_alive(child.pid)
    finally:
        child.wait()


def test_a_child_that_never_exits_is_killed_with_its_group(row, tmp_path):
    grandchild = tmp_path / "grandchild.pid"
    script = (
        "import subprocess, sys, time\n"
        "p = subprocess.Popen([sys.executable, '-c', 'import time; time.sleep(60)'])\n"
        f"open({str(grandchild)!r}, 'w').write(str(p.pid))\n"
        "time.sleep(60)\n"
    )
    row.proc_timeout = 2
    with pytest.raises(pytest.fail.Exception, match="receipt tail"):
        row.run([sys.executable, "-c", script])
    pid = int(grandchild.read_text())
    deadline = time.monotonic() + 5
    while time.monotonic() < deadline:
        if not _is_alive(pid):
            break
        time.sleep(0.1)
    else:
        raise AssertionError("the grandchild survived the process-group kill")


def test_a_write_destination_outside_tmp_path_is_refused(tmp_path):
    for n, key in enumerate(("HOME", "SUPERCLAUDE_RUN_LEDGER")):
        with pytest.raises(AssertionError, match=key):
            Row("refused", tmp_path / f"r{n}", overrides={key: "/elsewhere/" + key})
    # the selected source tree is a read-only input: it may lie outside tmp_path
    other = tmp_path.parent / "elsewhere-src"
    other.mkdir(exist_ok=True)
    accepted = Row("accepted", tmp_path / "ok", src=other)
    assert accepted.env["LIFECYCLE_SUPERCLAUDE_SRC"] == str(other)


def test_the_receipt_reader_follows_file_order(row):
    row.receipt_file.write_text(
        json.dumps({"kind": "a"}) + "\n" + json.dumps({"kind": "b"}) + "\n"
    )
    assert [r["kind"] for r in row.receipt()] == ["a", "b"]


# --- self-checks of the world builders, the oracles and the evidence hook --------------------


def test_teardown_fails_a_rejected_receipt_line(row, monkeypatch):
    # This case writes a rejected line on purpose: keep it out of any evidence folder, where the
    # evaluation runner would read it as a rejected call of the tree under test.
    monkeypatch.delenv("LIFECYCLE_EVIDENCE_DIR", raising=False)
    child = row.run([sys.executable, "-c", "pass"])
    assert (
        child.returncode == 0
    )  # the child itself succeeded: only the receipt is wrong
    rejected = {"kind": "orca", "argv": ["x"], "accepted": False, "exit": 97}
    rejected["why"] = "rejected: not an allowed call"
    row.receipt_file.write_text(json.dumps(rejected) + "\n", encoding="utf-8")
    with pytest.raises(AssertionError, match="rejected") as failure:
        teardown_rows(
            "self-check", [row]
        )  # what the make_row fixture runs after a case
    assert row.row_id in str(failure.value)
    row.receipt_file.unlink()  # leave a clean receipt for this test's own teardown


def test_run_ledger_fixture_is_readable_by_the_sweep(make_row):
    world = World(
        ledger_runs=(LedgerRun(P), LedgerRun(Q, outside_scope=True)),
        ledger_present=True,
    )
    row = make_row(world)
    data = read_ledger(row.run_ledger)
    assert isinstance(data, dict)
    kept = {
        e["id"]: ledger_entry_in_scope(e, project_scope(row.checkout))
        for e in data["runs"]
    }
    assert kept == {P: True, Q: False}
    inside = {"live_worktree_ids": [f"repo-1::{row.checkout}"]}
    assert ledger_entry_in_scope(inside, project_scope(row.checkout))


def test_run_current_replies_are_captured_or_labelled_synthesized(make_row):
    row = make_row(World(run_current=(NO_BINDING, bound_reply(P))))
    captured = json.loads((FIXTURES / "captured-run-current.json").read_text())
    assert NO_BINDING == captured["stdout"]  # byte for byte
    # one process makes both calls: the ordinal restarts with every Row.run (G-5)
    both = row.run(
        "orca orchestration run-current; orca orchestration run-current", shell=True
    )
    assert both.stdout == NO_BINDING + bound_reply(P)
    parsed = probes._run_current_result(bound_reply(P))  # the probes.py:336-345 rule
    assert (parsed.kind, parsed.data) == ("ok", P)
    assert probes._run_current_result(NO_BINDING).kind == "no_binding"


def test_oracles_name_the_row_when_they_fail(row):
    nothing = Proc(0, "", "")
    wrong = Proc(0, json.dumps({"scan": "complete", "relayed": [], "failed": []}), "")
    for oracle in (
        lambda: deliver(row, nothing, wrong, P, ["ask1:a"]),
        lambda: stop(row, nothing, wrong, "missing"),
        lambda: idle(row, nothing, wrong),
    ):
        with pytest.raises(AssertionError) as failure:
            oracle()
        assert str(failure.value).startswith(f"[{row.row_id}]")


def test_evidence_hook_copies_only_when_asked(row, tmp_path, monkeypatch):
    row.run([sys.executable, "-c", "pass"])
    row.receipt_file.write_text('{"kind": "a"}\n', encoding="utf-8")
    dest = tmp_path / "evidence-out"
    monkeypatch.delenv("LIFECYCLE_EVIDENCE_DIR", raising=False)
    save_evidence("tests/x.py::case[1]", [row])
    assert not dest.exists()
    monkeypatch.setenv("LIFECYCLE_EVIDENCE_DIR", str(dest))
    save_evidence("tests/x.py::case[1]", [row])
    folders = list(dest.iterdir())
    assert [f.name for f in folders] == ["tests_x.py__case_1_"]
    assert (folders[0] / "receipts" / "receipt.jsonl").read_text() == '{"kind": "a"}\n'
    assert json.loads((folders[0] / "proc-0.json").read_text())["exit"] == 0


# --- the sweep spike, the control case and row R1 ---------------------------------------------


def test_sweep_child_surfaces_the_own_ask(make_row):
    """Spike (eval point E1): a real sweep child reads the fixture ask through the fake Orca."""
    row = make_row(World(asks=(ASK_OWN,)))
    done = row.run(["superclaude", "sweep", "run", "--json-version", "1", "--run", P])
    results = row.sweep_results()
    assert done.returncode == 0, row.explain() + done.stderr
    assert len(results) == 1, row.explain()
    assert results[0]["ask_ids"] == [ask_id_of(ASK_OWN)], row.explain()
    assert results[0]["scope_root"] == str(row.checkout), row.explain()
    assert results[0]["coverage_complete"] is True, row.explain()


def test_explicit_run_delivers(make_row):
    """Control: the only case that passes --run. It makes no run-current and no run-list call."""
    row = make_row(World(asks=(ASK_OWN,)))
    check = row.run_explicit("--check", P)
    send = row.run_explicit("--send", P)
    deliver(row, check, send, P, [ask_id_of(ASK_OWN)])
    calls = [r["argv"][:2] for r in row.receipt() if r["kind"] == "orca"]
    assert ["orchestration", "run-current"] not in calls, row.explain()
    assert ["orchestration", "run-list"] not in calls, row.explain()


def _at(row, segment, label, found):
    for i, line in enumerate(segment):
        if found(line):
            return i
    raise AssertionError(f"{row.explain()}\nno receipt line for {label}")


def _fake(*verb):
    return lambda r: r["kind"] == "orca" and r["argv"][:2] == list(verb)


def test_fresh_session(make_row):
    """R1: an unbound session with a project Run and a Run ledger relays to the project Run."""
    world = World(
        ledger_runs=(LedgerRun(P), LedgerRun(Q)),
        ledger_present=True,
        asks=(ASK_OWN,),
    )
    row = make_row(world)
    check = row.run_job("precheck")
    send = row.run_job("prompt")
    deliver(row, check, send, P, [ask_id_of(ASK_OWN)])
    receipt = row.receipt()
    relays = [
        r
        for r in receipt
        if r["kind"] == "superclaude" and r["argv"][:2] == ["asks", "relay"]
    ]
    assert len(relays) == 2, row.explain()
    assert all("--run" not in r["argv"] for r in relays), row.explain()
    assert all(r["pid"] != os.getpid() for r in relays), row.explain()
    seg = receipt[receipt.index(relays[-1]) :]  # the order of the --send pass
    sweep_run = ["sweep", "run", "--json-version", "1", "--run", P]
    order = [
        _at(row, seg, "run-current", _fake("orchestration", "run-current")),
        _at(row, seg, "run-list", _fake("orchestration", "run-list")),
        _at(
            row,
            seg,
            "sweep run --run P",
            lambda r: r["kind"] == "superclaude" and r["argv"] == sweep_run,
        ),
        _at(row, seg, "sweep read", _fake("orchestration", "worker-list")),
        _at(row, seg, "sweep-result", lambda r: r["kind"] == "sweep-result"),
        _at(row, seg, "send", _fake("orchestration", "send")),
    ]
    assert order == sorted(order) and len(set(order)) == 6, row.explain()
    assert all(f"run:{Q}" not in r.get("argv", []) for r in receipt), row.explain()


def test_restart_does_not_resend(make_row):
    """R2: a new process pair over the same ledgers and fake state sends nothing again.

    The limit: this is a new process pair over persisted files, not an Orca restart.
    """
    row = make_row(R1_WORLD)
    own = ask_id_of(ASK_OWN)
    deliver(row, row.run_job("precheck"), row.run_job("prompt"), P, [own])
    stored = json.loads(row.ask_ledger.read_text(encoding="utf-8"))["asks"][own]
    assert stored["delivery"] == "delivered", row.explain()
    idle(row, row.run_job("precheck"), row.run_job("prompt"), sends_before=1)
    assert len(row.sends()) == 1, row.explain()
    again = json.loads(row.ask_ledger.read_text(encoding="utf-8"))["asks"][own]
    for key in ("delivery", "delivered_at", "receipt", "resolution"):
        assert again[key] == stored[key], row.explain()  # last_seen alone may move


@pytest.mark.parametrize("mode", ["discovered", "bound"])
def test_one_run_delivers(make_row, mode):
    """R4: one Run is found either by the project lookup or by the terminal binding."""
    if mode == "discovered":
        # The two-Run ledger is present and ignored: the relay passes --run <P> (commands.py:55).
        row = make_row(R1_WORLD)
    else:
        ambiguous = (
            LEGACY_ROW,
            orca_row(P, "COORD-IronClaude: one"),
            orca_row(Q, "COORD-IronClaude: two"),
        )  # must not be read: a bound Run is trusted
        row = make_row(
            World(run_current=(bound_reply(P),), run_list=ambiguous, asks=(ASK_OWN,))
        )
    check, send = row.run_job("precheck"), row.run_job("prompt")
    deliver(row, check, send, P, [ask_id_of(ASK_OWN)])
    if mode == "bound":
        assert not [
            r
            for r in row.receipt()
            if r.get("argv", [])[:2] == ["orchestration", "run-list"]
        ], row.explain()
        assert [r["scope_runs"] for r in row.sweep_results()][-1] == [P], row.explain()


def test_foreign_project_ask_is_not_relayed(make_row):
    """R6: only the checkout's own project and its siblings are relayed; nothing else leaves.

    The sweep drops out-of-scope transcripts first (probes.py:2052), so the transcript half of
    this case also guards the sweep; ``relay.own_project_asks`` and the ledger Run filter
    (``store.pending_relays``) are the second and third line, and ASK_H proves the third.
    """
    world = replace(
        R1_WORLD,
        asks=(ASK_OWN, ASK_SIB, ASK_FOREIGN, ASK_LOOK),
        seeded_asks=(seeded_ask(ASK_H_ID, run_id=X),),
    )
    row = make_row(world)
    send = row.run_job("prompt")
    wanted = sorted([ask_id_of(ASK_OWN), ask_id_of(ASK_SIB)])
    summary = json.loads(send.stdout)
    assert send.returncode == 0 and summary["scan"] == "complete", row.explain()
    assert sorted(summary["relayed"]) == wanted, row.explain()
    bodies = [s["argv"][s["argv"].index("--body") + 1] for s in row.sends()]
    assert len(bodies) == 2, row.explain()
    ledger_text = row.ask_ledger.read_text(encoding="utf-8")
    for foreign in (ASK_FOREIGN, ASK_LOOK):
        assert not any(foreign.question in b for b in bodies), row.explain()
        assert foreign.question not in ledger_text, row.explain()
        assert ask_id_of(foreign) not in ledger_text, row.explain()
    held = json.loads(ledger_text)["asks"][ASK_H_ID]
    assert (held["delivery"], held["resolution"]) == ("open", "pending"), row.explain()
    assert not any(ASK_H_ID in b for b in bodies), row.explain()


def _stops(row, kind, ids=()):
    """Run the precheck and the prompt command, and check them against the STOP oracle."""
    check, send = row.run_job("precheck"), row.run_job("prompt")
    stop(row, check, send, kind, ids)
    return json.loads(send.stdout)["reason"]


@pytest.mark.parametrize("ledger", ["ledger_absent", "ledger_empty"])
def test_unbound_without_project_run(make_row, ledger):
    """R3: no Run is named for this project, so the relay says so and sends nothing.

    Stricter than "names --run": the no-match wording of the project lookup must appear,
    because an old tree with an absent Run ledger also exits 1 with --run in its reason.
    """
    world = World(
        run_list=(LEGACY_ROW, orca_row(X, "COORD-Other: relay")),
        ledger_present=(ledger == "ledger_empty"),
        asks=(ASK_OWN,),
    )
    _stops(make_row(world), "missing")


@pytest.mark.parametrize("order", ["order_pq", "order_qp"])
def test_unbound_with_two_project_runs(make_row, order):
    """R5: two Runs name this project, so nothing is sent; a look-alike project is not counted."""
    ids = (P, Q) if order == "order_pq" else (Q, P)
    rows = tuple(orca_row(i, f"COORD-IronClaude: {n}") for n, i in enumerate(ids))
    lookalike = orca_row(X, "COORD-IronClaude-tools: relay")
    row = make_row(replace(R1_WORLD, run_list=(LEGACY_ROW, *rows, lookalike)))
    reason = _stops(row, "ambiguous", ids)
    assert X not in reason, row.explain()


def test_unreadable_run_list(make_row):
    """P1: the project lookup exits 7, so the relay stops with that cause."""
    world = World(run_list={"stdout": "boom", "exit": 7}, asks=(ASK_OWN,))
    wanted = ("`orchestration run-list` exited 7", "pass --run <id> to choose the Run")
    _stops(make_row(world), "reason", wanted)


def test_match_then_malformed_row(make_row):
    """P2: a malformed row after a valid match still stops the relay."""
    rows = (LEGACY_ROW, orca_row(P, "COORD-IronClaude: relay"), 3)
    row = make_row(World(run_list=rows, asks=(ASK_OWN,)))
    _stops(row, "reason", ("returned a malformed Run row",))


def test_first_superclaude_on_path_serves_both_processes(make_row):
    """R7: the relay and the sweep child it starts resolve the same first ``superclaude``.

    Identity only, so the result is the same on every tree and this is not a detector of
    the fixed defect. It proves PATH resolution (``relay.py:48``, ``shutil.which``); a package
    upgrade and ``superclaude install`` are not exercised. The identity is a literal in each
    shim, because ``relay.run_sweep`` passes no env and a variable would reach the grandchild
    whichever executable was found.
    """
    shims = (ShimSpec("old", "bin-old"), ShimSpec("head", "bin"))
    row = make_row(replace(R1_WORLD, shims=shims))
    row.run_job(
        "prompt"
    )  # the exit code is not asserted: this row checks identity only
    relay_line = [
        r for r in row.receipt() if r.get("argv", [])[:2] == ["asks", "relay"]
    ]
    (relay_call,) = relay_line
    (sweep_call,) = row.sweeps()
    assert relay_call["shim"] == "old", row.explain()
    assert sweep_call["shim"] == "old", row.explain()
    assert sweep_call["ppid"] == relay_call["pid"], row.explain()
    assert {r["shim"] for r in row.receipt() if r["kind"] == "superclaude"} == {
        "old"
    }, row.explain()


# The parent reads a bound Run, then the sweep child's own first run-current call fails (exit 3):
# the child falls back to the Run ledger. One --send per case, because the fake's ordinal
# counters restart with every command (the two run-current calls must be in one command).
BINDING_LOST = (bound_reply(P), {"stdout": "", "exit": 3})
LEDGER_SHAPES = {
    "zero": ((), []),
    "several": ((LedgerRun(P), LedgerRun(Q)), [P, Q]),
    "pruned_empty": ((LedgerRun(Q, outside_scope=True),), []),
}


@pytest.mark.parametrize("shape", list(LEDGER_SHAPES))
def test_bound_then_binding_lost(make_row, shape):
    """L1 to L3: a lost binding with zero, several or only out-of-scope ledger Runs sends nothing.

    This is the only way the Run-ledger shapes reach the unmodified command: with a bound Run
    the relay starts ``sweep run`` with no ``--run`` (asks/commands.py:55, :100), and the sweep
    child's own first run-current call fails, so it reads the ledger (sweep/commands.py:553-566).
    """
    runs, scope_runs = LEDGER_SHAPES[shape]
    world = World(
        run_current=BINDING_LOST, ledger_runs=runs, ledger_present=True, asks=(ASK_OWN,)
    )
    row = make_row(world)
    send = row.run_job("prompt")
    summary = json.loads(send.stdout)
    assert send.returncode == 1, row.explain()
    assert summary["failed"][0]["reason"] == "no single Run to send to", row.explain()
    assert not row.sends(), row.explain()
    current = [
        r
        for r in row.receipt()
        if r["kind"] == "orca" and r["argv"][:2] == ["orchestration", "run-current"]
    ]
    assert len(current) == 2, row.explain()
    assert current[0]["exit"] == 0 and current[1]["exit"] != 0, row.explain()
    (child,) = row.sweeps()
    assert "--run" not in child["argv"], row.explain()  # the relay passed no Run
    assert row.sweep_results()[-1]["scope_runs"] == scope_runs, row.explain()
