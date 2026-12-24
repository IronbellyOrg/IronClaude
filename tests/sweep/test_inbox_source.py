"""The coordinator inbox source of the sweep (issue 1347, stage 2, Task 12).

No test starts a real Orca. The unit tests replace ``subprocess.run`` with a recording fake that also
models a mailbox (a consuming ``check`` marks the mail handled, an ``inbox`` listing does not); the two
``integration`` tests at the end run a fake ``orca`` shell script named by ``ORCA_CLI_COMMAND`` and a
real ``git`` in a temporary folder.
"""

from __future__ import annotations

import dataclasses
import json
import stat
import subprocess
import time
from datetime import datetime, timedelta, timezone
from pathlib import Path
from types import SimpleNamespace

import pytest

from superclaude.cli.asks import policy as ask_policy
from superclaude.cli.coord_watch import observation
from superclaude.cli.coord_watch import policy as watch_policy
from superclaude.cli.coord_watch.changes import DetectorState, detect
from superclaude.cli.engine.allowlist import ArgvRejected
from superclaude.cli.engine.contract import ModuleContext
from superclaude.cli.sweep import inbox_source, probes, report
from superclaude.cli.sweep import module as sweep_module
from superclaude.cli.sweep.models import (
    INBOX_ROW_CLASS,
    InboxMessage,
    SourceCoverage,
    SweepInput,
)

FORK = "https://github.com/IronbellyOrg/IronClaude"
T0 = datetime(2026, 12, 22, 10, 0, 0, tzinfo=timezone.utc)
RUN = "run_0123456789ab"
OTHER = "run_ffffffffffff"
OBJECTIVE = "COORD-IronClaude: coordinator"


def stamp(seconds: int) -> str:
    return (T0 + timedelta(seconds=seconds)).strftime("%Y-%m-%dT%H:%M:%SZ")


def run_list(*runs: tuple[str, str]) -> str:
    rows = [{"id": i, "objective": o} for i, o in runs]
    return json.dumps({"ok": True, "result": {"runs": rows}})


def message(
    ident,
    sender="term_1",
    subject="a subject",
    body="a body",
    kind="status",
    handled=False,
):
    """One row of the listing: exactly the fields ``inbox --json`` returns on the host."""
    return {
        "body": body,
        "from": sender,
        "handled": handled,
        "id": ident,
        "subject": subject,
        "to": f"run:{RUN}",
        "type": kind,
    }


def reply(messages) -> str:
    return json.dumps({"id": "x", "ok": True, "result": {"messages": messages}})


class FakeProcs:
    """A recording stand-in for ``subprocess.run``: git, the Orca CLI, and a mailbox (oldest first,
    listed newest first) whose mail a consuming ``check`` marks handled (``consumed``) and an ``inbox``
    listing leaves alone. The ``read_*`` fields fault either read."""

    def __init__(self, orca: str) -> None:
        self.orca = orca
        self.calls: list[list[str]] = []
        self.origin = FORK
        self.runs = run_list((RUN, OBJECTIVE))
        self.mail: list[dict] = []
        self.consumed = False
        self.read_code = 0
        self.read_stderr = ""
        self.read_stdout: str | None = None  # a raw reply, instead of the mailbox
        self.read_sleep = (
            0.0  # how long the fake read "takes"; longer than the timeout raises
        )
        self.read_error: Exception | None = None
        # called when the run-list runs: a test advances its Budget clock here, as the real
        # 30 s Orca call would
        self.run_list_hook = None

    @property
    def reads(self) -> list[list[str]]:
        """Every call that reads the mailbox, the consuming one included."""
        return [
            c
            for c in self.calls
            if c[1:3] in (["orchestration", "check"], ["orchestration", "inbox"])
        ]

    def __call__(self, argv, **kw):
        argv = list(argv)
        self.calls.append(argv)
        code, out, err = 0, "", ""
        if argv[0] == "git":
            out = self.origin + "\n"
        elif argv[0] == "gh":
            out = "[]"
        elif argv[0] == self.orca and argv[1:] == [
            "orchestration",
            "run-list",
            "--json",
            "--limit",
            "100",
        ]:
            if self.run_list_hook is not None:
                self.run_list_hook()
            out = self.runs
        elif argv[0] == self.orca and argv[1:3] in (
            ["orchestration", "check"],
            ["orchestration", "inbox"],
        ):
            if self.read_error is not None:
                raise self.read_error
            if self.read_sleep > kw["timeout"]:
                raise subprocess.TimeoutExpired(argv, kw["timeout"])
            code, err = self.read_code, self.read_stderr
            out = (
                self.read_stdout
                if self.read_stdout is not None
                else reply(list(reversed(self.mail)))
            )
            if argv[2] == "check" and "--peek" not in argv:
                self.consumed = True
                self.mail = [{**m, "handled": True} for m in self.mail]
        else:
            raise AssertionError(f"an unexpected process: {argv}")
        text = bool(kw.get("text"))
        return subprocess.CompletedProcess(
            argv, code, out if text else out.encode(), err if text else err.encode()
        )


@pytest.fixture
def procs(monkeypatch, tmp_path) -> FakeProcs:
    exe = tmp_path / "bin" / "fake-orca"
    exe.parent.mkdir()
    exe.write_text("#!/bin/sh\nexit 1\n", encoding="utf-8")
    exe.chmod(exe.stat().st_mode | stat.S_IXUSR)
    monkeypatch.setenv("ORCA_CLI_COMMAND", str(exe))
    fake = FakeProcs(str(exe))
    monkeypatch.setattr(subprocess, "run", fake)
    return fake


@pytest.fixture
def root(tmp_path) -> Path:
    folder = tmp_path / "checkout"
    folder.mkdir()
    return folder


def context(folder: Path, left: float = 100.0) -> ModuleContext:
    return ModuleContext(
        now=T0,
        deadline=time.monotonic() + left,
        root=folder,
        state_dir=folder / "state",
        params={},
    )


def read(folder: Path, budget: probes.Budget | None = None, left: float = 100.0):
    return inbox_source.read(context(folder, left), budget or probes.Budget())


# --- the command and its guard -----------------------------------------------------------------


@pytest.mark.parametrize(
    "argv",
    [
        ["orchestration", "check", "--run", RUN, "--json"],  # consuming: no --peek
        ["orchestration", "check", "--peek", "--run", RUN, "--json", "--ack", "dlv_1"],
        ["orchestration", "check", "--ack", "dlv_1", "--run", RUN],
        ["orchestration", "check", "--peek", "--run", RUN, "--json", "--wait"],
        ["orchestration", "check", "--peek", "--run", "x; rm", "--json"],
        [
            "orchestration",
            "check",
            "--peek",
            "--run",
            RUN,
            "--json",
        ],  # needs a terminal
        ["orchestration", "inbox", "--limit", "200", "--json"],  # every mailbox
        ["orchestration", "inbox", "--run", RUN, "--limit", "200", "--json"],
        ["orchestration", "send", "--to", f"run:{RUN}"],
    ],
)
def test_a_consuming_or_other_command_starts_no_process(procs, argv):
    with pytest.raises(ArgvRejected):
        probes.inbox_peek(argv, 5.0)

    assert procs.calls == []


def test_a_command_outside_the_template_starts_no_process_through_the_source(
    procs, root, monkeypatch
):
    consuming = ["orchestration", "check", "--run", RUN, "--json"]
    monkeypatch.setattr(inbox_source, "inbox_peek_argv", lambda run: consuming)
    procs.mail = [message("msg_1")]

    messages, source = read(root)

    assert messages == () and procs.reads == []
    assert source.unscanned is not None and "not allowed" in source.unscanned
    assert procs.consumed is False and len(procs.mail) == 1


def test_the_one_allowed_command_is_a_peek_of_the_coordinator_run_with_a_deadline(
    procs, root
):
    procs.mail = [message("msg_1")]

    read(root)

    [listing] = procs.reads
    assert listing == [
        procs.orca,
        *("orchestration", "inbox", "--terminal", f"run:{RUN}"),
        *("--limit", "200", "--json"),
    ]
    assert [c[0] for c in procs.calls] == ["git", procs.orca, procs.orca]
    assert procs.calls[1][1:] == [
        "orchestration",
        "run-list",
        "--json",
        "--limit",
        "100",
    ]


# --- what the source reports --------------------------------------------------------------------


def test_a_complete_read_gives_the_messages_sorted_by_id_and_a_read_source(procs, root):
    procs.mail = [message("msg_b"), message("msg_a", subject="first")]

    messages, source = read(root)

    assert [m.id for m in messages] == ["msg_a", "msg_b"]
    assert messages[0] == InboxMessage("msg_a", "term_1", "status", "first")
    assert source == SourceCoverage(inbox_source.SOURCE_NAME, "read", None, None)


def test_an_empty_inbox_is_a_complete_read(procs, root):
    messages, source = read(root)

    assert messages == () and source.coverage == "read" and source.unscanned is None


def test_the_source_name_is_the_one_the_watcher_looks_for():
    assert inbox_source.SOURCE_NAME == observation.INBOX_SOURCE


# --- the wake is itself an inbox message --------------------------------------------------------


def test_the_senders_left_out_are_the_wake_and_the_ask_relay():
    assert inbox_source.EXCLUDED_SENDERS == {
        watch_policy.WATCH_FROM,
        ask_policy.ASK_FROM,
    }


def test_a_message_from_the_watcher_or_the_ask_relay_is_left_out(procs, root):
    procs.mail = [
        message("msg_1", sender="coord-watch", subject="[SWEEP-CHANGE] x"),
        message("msg_2", sender="term_9"),
        message("msg_3", sender="ask-relay", subject="Ask relay"),
        message("msg_4", sender="coord-watch-lookalike"),
    ]

    messages, source = read(root)

    assert [m.id for m in messages] == ["msg_2", "msg_4"]
    assert source.unscanned is None


def test_a_handled_message_is_left_out(procs, root):
    # the listing also returns mail the coordinator has read
    procs.mail = [message("msg_1", handled=True), message("msg_2")]

    messages, source = read(root)

    assert [m.id for m in messages] == ["msg_2"]
    assert source.unscanned is None


@pytest.mark.parametrize(
    "row",
    [
        {k: v for k, v in message("msg_1").items() if k != "handled"},
        {**message("msg_1"), "handled": "false"},
        {**message("msg_1"), "handled": 0},
        {**message("msg_1"), "handled": None},
    ],
    ids=["missing", "a string", "a number", "null"],
)
def test_a_row_without_a_boolean_handled_is_unscanned(procs, root, row):
    procs.read_stdout = reply([message("msg_2"), row])

    messages, source = read(root)

    assert messages == () and source.coverage == "unscanned"
    assert "malformed" in source.unscanned


# --- the one-line body ------------------------------------------------------------------------


@pytest.mark.parametrize(
    "subject, body, expected",
    [
        ("the subject", "line one\nline two", "the subject"),
        ("   ", "\n\n  first real line \nsecond", "first real line"),
        ("", "", ""),
        ("x" * 500, "", "x" * inbox_source.LINE_MAX),
    ],
)
def test_each_message_is_one_line(procs, root, subject, body, expected):
    procs.mail = [message("msg_1", subject=subject, body=body)]

    [one], _ = read(root)

    assert one.line == expected and "\n" not in one.line


def test_a_refused_report_status_from_a_worker_is_kept_as_one_line_with_its_subject(
    procs, root
):
    # issue 1620 (WC-22): a worker whose Dispatch was closed sends one unthreaded `status`; only the
    # coord-watch and ask-relay senders are left out, so it reaches the watcher as an inbox row.
    subject = "[REPORT-REFUSED] report written, worker_done refused"
    body = (
        "[REPORT-REFUSED] report path .dev/reports/run/return-contract.yaml\n"
        "task task_1 dispatch ctx_1 outcome succeeded"
    )
    procs.mail = [message("msg_1", sender="term_7", subject=subject, body=body)]

    messages, source = read(root)

    assert messages == (InboxMessage("msg_1", "term_7", "status", subject),)
    assert "\n" not in messages[0].line
    assert source.unscanned is None


# --- the coordinator Run, and every way a read can fail ----------------------------------------


def test_a_missing_ambiguous_or_unreadable_coordinator_run_is_unscanned_and_peeks_nothing(
    procs, root
):
    cases = [
        (run_list((OTHER, "COORD-Other: x")), "missing"),
        (
            run_list((RUN, OBJECTIVE), (OTHER, "COORD-IronClaude: second")),
            "ambiguous",
        ),
        ("not json", "unreadable"),
    ]
    for runs, kind in cases:
        procs.runs = runs

        messages, source = read(root)

        assert messages == () and source.coverage == "unscanned", kind
        assert f"coordinator Run is {kind}" in source.unscanned, kind
    assert procs.reads == []


def test_an_origin_that_is_not_a_github_address_peeks_nothing(procs, root):
    procs.origin = "/srv/git/ironclaude.git"

    messages, source = read(root)

    assert messages == () and "origin" in source.unscanned and procs.reads == []


@pytest.mark.parametrize(
    "stdout, code, stderr, expected",
    [
        ("", 1, "runtime_unavailable", "orca exited 1: runtime_unavailable"),
        ("", 2, "", "orca exited 2"),
        ("not json", 0, "", "malformed"),
        ("[]", 0, "", "malformed"),
        (json.dumps({"ok": False, "error": {"code": "x"}}), 0, "", "malformed"),
        (json.dumps({"ok": True, "result": []}), 0, "", "malformed"),
        (json.dumps({"ok": True, "result": {"messages": {}}}), 0, "", "malformed"),
        (
            reply([message("msg_1"), message("msg_1")]),
            0,
            "",
            "malformed",
        ),  # a repeated id
        (reply([message("bad id!")]), 0, "", "malformed"),
        (reply([message("")]), 0, "", "malformed"),
        (reply([{**message("msg_1"), "from": None}]), 0, "", "malformed"),
        (reply([{**message("msg_1"), "subject": 7}]), 0, "", "malformed"),
        (reply(["msg_1"]), 0, "", "malformed"),
    ],
)
def test_a_failed_call_or_bad_output_is_an_unscanned_source_with_a_reason(
    procs, root, stdout, code, stderr, expected
):
    procs.read_stdout, procs.read_code, procs.read_stderr = stdout, code, stderr

    messages, source = read(root)

    assert messages == () and source.coverage == "unscanned"
    assert expected in source.unscanned


def test_orca_missing_from_the_machine_is_an_unscanned_source(procs, root):
    procs.read_error = FileNotFoundError("orca")

    messages, source = read(root)

    assert messages == () and "could not start orca" in source.unscanned


# --- the budget ---------------------------------------------------------------------------------


class Clock:
    def __init__(self) -> None:
        self.now = 0.0

    def __call__(self) -> float:
        return self.now


def test_a_slow_peek_ends_at_its_own_deadline_and_the_sweep_budget_survives(
    procs, root
):
    procs.read_sleep = 3600.0
    budget = probes.Budget(total_s=90.0, per_call_s=2.0, clock=Clock())

    messages, source = read(root, budget)

    assert messages == () and source.unscanned == "timeout after 2 s"
    assert not budget.spent()  # the rest of the sweep still has its time


def test_a_timeout_that_the_budget_cut_is_reported_as_the_budget(procs, root):
    procs.read_sleep = 3600.0
    clock = Clock()
    budget = probes.Budget(total_s=45.0, per_call_s=10.0, clock=clock)
    # the lookup runs (45 s left holds its 30 s) and takes about 38 s: 7 s are left for the
    # peek, less than the 10 s per call, so the peek's deadline is cut
    procs.run_list_hook = lambda: setattr(clock, "now", clock.now + 38.0)

    _, source = read(root, budget)

    assert len(procs.reads) == 1  # the peek ran, and the cut-peek branch reported it
    assert "time budget reached" in source.unscanned


def test_a_lookup_that_cannot_finish_inside_the_budget_starts_no_process(procs, root):
    """G2 (issue 1618): the lookup (git 10 s, Orca 30 s) is bounded by the sweep Budget too."""
    clock = Clock()
    budget = probes.Budget(total_s=25.0, per_call_s=10.0, clock=clock)
    procs.run_list_hook = lambda: setattr(clock, "now", clock.now + 30.0)  # a slow Orca

    messages, source = read(root, budget)

    assert messages == () and "time budget reached" in source.unscanned
    assert procs.calls == []  # no process that could outlive the Budget was started
    assert not budget.spent()


@pytest.mark.parametrize(
    ("left", "runs_lookup"), [(35.0, False), (45.0, True)], ids=["35s-left", "45s-left"]
)
def test_the_lookup_starts_only_when_the_budget_holds_its_time_and_the_peek(
    procs, root, left, runs_lookup
):
    """The Budget must hold the lookup's 30 s plus the peek's ``per_call_s`` (10 s here)."""
    clock = Clock()
    budget = probes.Budget(total_s=left, per_call_s=10.0, clock=clock)
    procs.run_list_hook = lambda: setattr(clock, "now", clock.now + 30.0)

    messages, source = read(root, budget)

    if runs_lookup:  # a guard: the lookup and the peek run and the Budget is not spent
        assert len(procs.reads) == 1 and source.unscanned is None
        assert not budget.spent()
    else:
        assert procs.calls == [] and "time budget reached" in source.unscanned


def test_a_spent_budget_starts_no_process(procs, root):
    clock = Clock()
    budget = probes.Budget(total_s=10.0, clock=clock)
    clock.now = 9.5

    messages, source = read(root, budget)

    assert messages == () and "time budget reached" in source.unscanned
    assert procs.calls == []


def test_a_tick_with_too_little_time_left_looks_up_nothing(procs, root):
    messages, source = read(root, left=5.0)  # the Orca call of the lookup needs 30 s

    assert messages == () and "not enough time" in source.unscanned
    assert procs.calls == []


def test_budget_left_reports_the_remaining_seconds_and_changes_nothing():
    """G2 (issue 1618): ``left()`` is the public read of the seconds the sweep still has."""
    clock = Clock()
    budget = probes.Budget(total_s=50.0, per_call_s=1.0, clock=clock)
    clock.now = 20.0

    assert budget.left() == 30.0
    assert budget.left() == 30.0  # a second call changes nothing
    assert clock.now == 20.0 and not budget.spent()


# --- the read never marks a message read ---------------------------------------------------------


def test_the_read_never_marks_a_message_read(procs, root):
    procs.mail = [message("msg_1"), message("msg_2")]

    for _ in range(3):
        messages, _ = read(root)
        assert [m.id for m in messages] == ["msg_1", "msg_2"]

    assert procs.consumed is False
    assert [m["handled"] for m in procs.mail] == [False, False]
    assert len(procs.reads) == 3
    assert all(c[2] == "inbox" and "--ack" not in c for c in procs.reads)


def test_the_fake_mailbox_would_notice_a_consuming_read(procs):
    # the control of the test above: the fake marks the mail handled when ``check`` has no ``--peek``
    procs.mail = [message("msg_1")]

    procs([procs.orca, "orchestration", "check", "--run", RUN, "--json"], timeout=1.0)

    assert procs.consumed is True and procs.mail[0]["handled"] is True


# --- rows in the JSON and the watcher ------------------------------------------------------------


def test_an_inbox_row_keeps_the_fixed_class_and_never_carries_a_decision():
    row = report.inbox_row(InboxMessage("msg_1", "term|1", "status", "A | line\nnext"))

    assert row["row_id"] == "inbox:msg_1" and row["class"] == INBOX_ROW_CLASS
    assert row["waiting_kind"] is None and row["policy"] is None
    assert row["person_started"] is None and row["notes"] == []
    assert "\\|" in row["evidence"] and "\n" not in row["evidence"]  # untrusted text


def payload(folder: Path, seconds: int, messages, source: SourceCoverage) -> dict:
    return {
        "schema_version": 1,
        "observed_at": stamp(seconds),
        "window": "6h",
        "scope": {"root": str(folder), "runs": []},
        "rows": [report.inbox_row(m) for m in messages],
        "sources": [
            {
                "name": source.name,
                "coverage": source.coverage,
                "age_seconds": None,
                "unscanned": source.unscanned,
            }
        ],
    }


def tick(state: DetectorState, folder: Path, seconds: int, messages, source):
    seen = observation.observe(payload(folder, seconds, messages, source), folder)
    assert isinstance(seen, observation.Observation)
    return detect(seen, state, stamp(seconds))


def kinds(result):
    return [(c["kind"], c["row_id"]) for c in result.changes]


def test_acknowledging_a_message_between_two_reads_is_not_a_change(procs, root):
    procs.mail = [message("msg_1"), message("msg_2")]
    result = tick(DetectorState(), root, 0, *read(root))
    assert result.seeded is True

    # the coordinator read msg_1 meanwhile: it is still listed, now handled
    procs.mail = [message("msg_1", handled=True), message("msg_2")]
    for seconds in (300, 600, 900):
        result = tick(result.state(), root, seconds, *read(root))
        assert result.changes == () and result.candidates == {}, seconds
    assert "inbox:msg_1" not in result.baseline and "inbox:msg_2" in result.baseline


def test_a_message_announced_once_gives_no_further_change_while_unread_or_after(
    procs, root
):
    empty = tick(DetectorState(), root, 0, *read(root)).state()
    procs.mail = [message("msg_1")]
    loud = tick(empty, root, 300, *read(root))
    assert kinds(loud) == [("inbox_new", "inbox:msg_1")]

    # what the watcher keeps once the wake is delivered: the event's snapshot as the baseline
    # (``state()`` alone holds only the silent bookkeeping)
    result, state = loud, dataclasses.replace(loud.state(), baseline=loud.snapshot)
    for seconds in (600, 900):  # still unread
        result = tick(state, root, seconds, *read(root))
        assert result.changes == () and result.candidates == {}, seconds
        state = result.state()
    assert "inbox:msg_1" in result.baseline

    procs.mail = [message("msg_1", handled=True)]  # the coordinator read it
    for seconds in (1200, 1500):
        result = tick(state, root, seconds, *read(root))
        assert result.changes == () and result.candidates == {}, seconds
        state = result.state()
    assert "inbox:msg_1" not in result.baseline


def test_the_own_wake_never_comes_back_as_a_new_inbox_message(procs, root):
    procs.mail = [message("msg_1")]
    state = tick(DetectorState(), root, 0, *read(root)).state()

    procs.mail = [
        message("msg_1"),
        message("msg_9", sender="coord-watch", subject="[SWEEP-CHANGE] 1 change"),
        message("msg_10", sender="ask-relay", subject="Ask relay"),
    ]
    quiet = tick(state, root, 300, *read(root))
    assert quiet.changes == ()

    procs.mail.append(message("msg_11", sender="term_5", subject="needs a decision"))
    loud = tick(quiet.state(), root, 600, *read(root))
    assert kinds(loud) == [("inbox_new", "inbox:msg_11")]


def test_a_failed_inbox_source_never_blocks_the_first_seed_or_makes_a_message_gone(
    procs, root
):
    procs.read_code, procs.read_stderr = 1, "runtime_unavailable"
    failed = read(root)
    assert failed[1].coverage == "unscanned"

    first = tick(DetectorState(), root, 0, *failed)

    assert first.seeded is True and first.sources == {"workers": stamp(0)}
    # it reads complete later: the waiting message joins silently, a later one is announced
    procs.read_code, procs.read_stderr = 0, ""
    procs.mail = [message("msg_1")]
    joined = tick(first.state(), root, 300, *read(root))
    assert joined.changes == () and joined.sources["inbox"] == stamp(300)
    # and a failure after that removes nothing
    procs.read_code = 1
    for seconds in (600, 900, 1200):
        step = tick(joined.state(), root, seconds, *read(root))
        assert step.changes == () and "inbox:msg_1" in step.baseline


# --- the module ---------------------------------------------------------------------------------


def collected(now: datetime) -> SweepInput:
    return SweepInput(
        orca_rows=(),
        contracts=(),
        transcripts=(),
        tab_map=(),
        worktrees=(),
        sources=(SourceCoverage("ccsession orca-tabs", "read", None, None),),
        orca_available=True,
        orca_binary="orca-ide",
        orca_version=None,
        truncated=False,
        collected_start=now,
        collected_end=now,
    )


@pytest.fixture
def module_world(procs, sweep_root, patch_git, monkeypatch, fixed_now):
    config = f"file:.git/config\0remote.origin.url\n{FORK}\0".encode()
    patch_git.respond_inspect(sweep_root.root, "config", config)
    monkeypatch.setattr(
        probes, "collect", lambda ctx, runs, folder, budget: collected(ctx.now)
    )
    ctx = ModuleContext(
        now=fixed_now,
        deadline=time.monotonic() + 100.0,
        root=sweep_root.root.resolve(),
        state_dir=sweep_root.root / ".dev" / "state-unused",
        params={"runs": (RUN,)},
    )
    return SimpleNamespace(mod=sweep_module.SweepModule(), ctx=ctx)


def run_module(world):
    gathered = world.mod.gather(world.ctx)
    return gathered, world.mod.output(
        world.mod.process(world.mod.ingest(gathered, world.ctx), world.ctx),
        world.ctx,
    )


def test_the_sweep_module_adds_the_source_and_the_rows_to_its_payload(
    module_world, procs
):
    procs.mail = [
        message("msg_4", sender="term_2"),
        message("msg_1"),
        message("msg_2", sender="coord-watch"),
    ]

    gathered, out = run_module(module_world)

    assert [m.id for m in gathered.collected.inbox] == ["msg_1", "msg_4"]
    sweep = out.payload["sweep"]
    names = {s["name"]: s["unscanned"] for s in sweep["sources"]}
    assert names[inbox_source.SOURCE_NAME] is None
    assert [r["row_id"] for r in sweep["rows"]] == ["inbox:msg_1", "inbox:msg_4"]
    assert sweep["summary"]["total"] == 0  # a message is not a session
    assert procs.consumed is False


def test_the_sweep_module_publishes_an_unscanned_source_when_the_read_fails(
    module_world, procs
):
    procs.read_code, procs.read_stderr = 1, "runtime_unavailable"

    _, out = run_module(module_world)

    sweep = out.payload["sweep"]
    names = {s["name"]: s["unscanned"] for s in sweep["sources"]}
    assert "orca exited 1" in names[inbox_source.SOURCE_NAME]
    assert sweep["rows"] == [] and out.ok is True


# --- real processes: a fake orca script and a real git ------------------------------------------


def write_fake_orca(folder: Path, body: str) -> Path:
    folder.mkdir()
    script = folder / "fake-orca"
    script.write_text("#!/bin/sh\n" + body, encoding="utf-8")
    script.chmod(script.stat().st_mode | stat.S_IXUSR)
    return script


def git_checkout(folder: Path, url: str) -> Path:
    folder.mkdir()
    for argv in (
        ["git", "init", "-q", str(folder)],
        ["git", "-C", str(folder), "config", "remote.origin.url", url],
    ):
        subprocess.run(argv, check=True, capture_output=True)
    return folder


@pytest.mark.integration
def test_a_fake_orca_executable_is_peeked_and_the_mailbox_is_left_alone(
    tmp_path, monkeypatch
):
    log, consumed = tmp_path / "calls.log", tmp_path / "consumed"
    runs, mailbox = tmp_path / "runs.json", tmp_path / "mailbox.json"
    runs.write_text(run_list((RUN, OBJECTIVE)), encoding="utf-8")
    rows = [
        message("msg_3", handled=True),
        message("msg_2", sender="coord-watch"),
        message("msg_1"),
    ]
    mailbox.write_text(reply(rows), encoding="utf-8")
    script = write_fake_orca(
        tmp_path / "bin",
        f'echo "$@" >> "{log}"\n'
        'case "$*" in\n'
        f'  "orchestration run-list --json --limit 100") cat "{runs}" ;;\n'
        f'  "orchestration inbox "*) cat "{mailbox}" ;;\n'
        f'  *) : > "{consumed}"; cat "{mailbox}" ;;\n'
        "esac\n",
    )
    monkeypatch.setenv("ORCA_CLI_COMMAND", str(script))
    checkout = git_checkout(tmp_path / "checkout", FORK)

    messages, source = read(checkout)

    assert [m.id for m in messages] == ["msg_1"] and source.unscanned is None
    assert log.read_text(encoding="utf-8").splitlines() == [
        "orchestration run-list --json --limit 100",
        f"orchestration inbox --terminal run:{RUN} --limit 200 --json",
    ]
    assert not consumed.exists()  # no consuming read was started


@pytest.mark.integration
def test_a_hung_peek_is_stopped_inside_the_budget(tmp_path, monkeypatch):
    runs = tmp_path / "runs.json"
    runs.write_text(run_list((RUN, OBJECTIVE)), encoding="utf-8")
    script = write_fake_orca(
        tmp_path / "bin",
        'case "$*" in\n'
        f'  "orchestration run-list --json --limit 100") cat "{runs}" ;;\n'
        "  *) exec sleep 30 ;;\n"
        "esac\n",
    )
    monkeypatch.setenv("ORCA_CLI_COMMAND", str(script))
    checkout = git_checkout(tmp_path / "checkout", FORK)
    budget = probes.Budget(total_s=50.0, per_call_s=1.0)  # the lookup needs 30 s of it

    started = time.monotonic()
    messages, source = read(checkout, budget)

    assert time.monotonic() - started < 10.0
    assert messages == () and source.unscanned == "timeout after 1 s"
    assert not budget.spent()
