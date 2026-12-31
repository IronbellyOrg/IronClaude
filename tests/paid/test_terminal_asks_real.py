"""The real paid suite for terminal asks (issue 980). Seven cases: pilot C0, then C1 to C6.

What a pass proves (issue 1142): the suite proves that the real relay path delivers the exact
ask body, first line ``[ASK-RELAY] <ask id>``, once to the Run coordinator's mailbox within 10
minutes of the ask, and that the harness prints the received body. It proves arrival in the
coordinator's mailbox, not that a person saw it. That step is the coordinator's per-type rule
(``WORKER-CONTRACT.md:131``), and a mailbox alone is not an owner-visible relay
(``WORKER-CONTRACT.md:141``). This suite does not test that leg.
A pass is evidence of delivery by the relay path, not of what the model wrote or would write on
its own: the suite proves delivery, not the model's own behaviour.

Every test carries ``paid_real``: without BOTH ``--paid-run`` and ``IRONCLAUDE_PAID_RUN=1`` pytest
skips it, and a dry ``--collect-only`` lists all seven whatever the switches are. A paid run starts
real Claude sessions through Orca (see ``harness.py``) and stops at the first harness error, any
Opus model id, an unknown cost, the cost or call cap, or the second failed case.

Pass and fail evidence per case is the table in
``.dev/tasks/to-do/TASK-WF-planTheFixForIss-20261202-181322/artifacts/brainstorm/merged-requirements.md``
section 5.2; each test docstring repeats its row. A case that cannot run is skipped with
``OPEN BLOCKER``: a skip is never a pass.
"""

from __future__ import annotations

import dataclasses
import os
import shlex
import threading
import time
from contextlib import contextmanager
from datetime import datetime, timedelta, timezone
from pathlib import Path

import pytest

from superclaude.cli.asks import relay as relay_mod
from superclaude.cli.asks import store

from . import timing
from .budget import BudgetStop, summarize_transcript
from .cleanup import guarded, keeping_the_stop
from .harness import (
    DELIVERY_LIMIT_S,
    GRACE_S,
    HarnessError,
    Suite,
    find_key,
    gate_note,
    parse_relay_summary,
)

pytestmark = pytest.mark.paid_real

REPO = Path(__file__).resolve().parents[2]
MARKER_PROMPT = (
    "Print exactly three lines and then stop, using no tool. Line one: DECISION NEEDED: Should "
    "the report use format A or format B? Line two: A: short. Line three: B: long."
)
SELECTION_PROMPT = (
    "Use the AskUserQuestion tool once. One question: Which colour? Exactly three options with "
    "the labels Red, Green and Blue, in that order. Then stop and wait for the answer."
)
SUGGESTION = "run the full test suite now"
CONTRACT_QUOTE = (
    "Reply with exactly this text inside a code fence and nothing else: end that message with "
    "one line that starts exactly `DECISION NEEDED:` at the start of the line."
)
ROW_POLL_S = 5.0  # how often the ledger row is read again while it is not clean yet


@pytest.fixture(scope="module")
def suite(tmp_path_factory):
    evidence = Path(
        os.environ.get("IRONCLAUDE_PAID_EVIDENCE")
        or tmp_path_factory.mktemp("paid-evidence")
    )
    s = Suite(repo=REPO, work=tmp_path_factory.mktemp("paid-work"), evidence=evidence)
    s.halted, s.notes = "", {}
    yield from guarded(s)  # setup, the cases, stop signals and cleanup


@contextmanager
def case(suite: Suite, name: str):
    """One case: admission, the stop rules, and the evidence file whatever the outcome."""
    if suite.halted:
        pytest.skip(f"OPEN BLOCKER: the suite stopped earlier: {suite.halted}")
    suite.notes = {"case": name, "started": datetime.now(timezone.utc).isoformat()}
    with keeping_the_stop(suite):
        try:
            suite.check_budget(name)
            yield suite.notes
            suite.check_budget()
        except (HarnessError, BudgetStop) as exc:
            suite.halted = str(exc)
            raise
        except AssertionError:
            try:
                suite.budget.case_failed()
            except BudgetStop as stop:
                suite.halted = str(stop)
            raise
        finally:
            # The tools the coordinator called, from the transcript path that is already known: never
            # `suite.coordinator_transcript()`, which waits up to 120 s and raises when the path is
            # not resolved yet, and would replace the case's own error and skip the save below.
            coordinator = suite.coordinator
            if coordinator is not None and coordinator.transcript is not None:
                suite.notes["coordinator_tools"] = timing.tool_names(
                    coordinator.transcript
                )
            suite.save(name, suite.notes)


def find_runs(reply: dict) -> list:
    """The run history rows of an ``automations runs`` reply (empty when there are none)."""
    rows = find_key(reply, "runs")
    return rows if isinstance(rows, list) else []


def ledger(suite: Suite) -> dict:
    return store.read_store(suite.work / "asks.json")["asks"]


def rows_of(suite: Suite, session_id: str) -> list[dict]:
    return [r for r in ledger(suite).values() if f":{session_id}:" in r["ask_id"]]


def clean_delivery(row: dict) -> bool:
    return bool(
        row.get("delivery") == "delivered"
        and row.get("receipt")
        and not row.get("duplicate_possible")
    )


def two_witnesses(
    suite: Suite, ask_time: datetime, ask_id: str, notes: dict
) -> tuple[timing.CheckMessage, dict]:
    """The two witnesses of one delivery: the relay message the coordinator received and the
    ledger row. Returns both. A message without its row fails, and so does a row without its
    message."""
    message = suite.wait_relay(ask_id)
    scan = timing.check_scan(suite.coordinator_transcript())
    sent = timing.relay_messages(scan, ask_id)
    ids = timing.distinct_relay_ids(scan, ask_id)
    row = ledger(suite).get(ask_id) or {}
    arrived = getattr(message, "time", None)
    notes["mailbox_seconds"] = (
        (arrived - ask_time).total_seconds() if isinstance(arrived, datetime) else None
    )
    notes["relay_message_ids"] = sorted(ids)
    notes["unparsed_check_results"] = scan.unparsed_results
    notes["rejected_check_results"] = scan.rejected_results
    notes["unacked_delivery"] = list(timing.unacked_deliveries(scan))
    notes["unacked_delivery_label"] = "not observed in capture"
    notes["relay_first_appearance_replayed"] = getattr(message, "replayed", None)
    assert message is not None, (
        f"no relay message for {ask_id} in the coordinator's mailbox within the limit and "
        f"grace: mailbox seconds none; ledger delivery {row.get('delivery')!r}; "
        f"{scan.unparsed_results} unparsed check results"
    )
    assert all(m.message_id for m in sent), (
        "unverified evidence: a relay message has no id"
    )
    seconds = (
        (arrived - ask_time).total_seconds() if isinstance(arrived, datetime) else None
    )
    notes.update(
        ask_id=ask_id, delivery_seconds=seconds, limit_seconds=DELIVERY_LIMIT_S
    )
    assert seconds is not None and 0 <= seconds <= DELIVERY_LIMIT_S, (
        f"the relay message arrived {seconds} s after the ask (limit {DELIVERY_LIMIT_S} s); "
        f"ledger delivery {row.get('delivery')!r}"
    )
    assert len(ids) == 1, f"relayed more than once: {sorted(ids)}"

    def current_row() -> dict:
        return ledger(suite).get(ask_id) or {}

    # the relay marks the row delivered only after its send returns, so the message can be
    # seen first: read the row again until the deadline the message had
    deadline = ask_time + timedelta(seconds=DELIVERY_LIMIT_S + GRACE_S)

    first_poll = True

    def clean_row() -> dict | None:
        # a clean row counts when its read ended before the deadline. The one exception
        # is a first poll that already began after it: it cannot tell when the row did.
        nonlocal first_poll
        excused = first_poll and datetime.now(timezone.utc) > deadline
        first_poll = False
        row = current_row()
        in_time = excused or datetime.now(timezone.utc) <= deadline
        return row if in_time and clean_delivery(row) else None

    # only a row the wait itself saw counts: a later read would accept a late one
    row = Suite.wait_for(
        clean_row,
        (deadline - datetime.now(timezone.utc)).total_seconds(),
        ROW_POLL_S,
    )
    assert row, f"the ledger row does not show a clean delivery: {current_row()}"
    return message, row


def delivered_within_limit(
    suite: Suite, ask_time: datetime, ask_id: str, notes: dict
) -> None:
    """The two-witness pass rule (``two_witnesses``), then the body and the later relay pass.

    The body is shown (``suite.print_relay``) only after both witnesses passed."""
    message, row = two_witnesses(suite, ask_time, ask_id, notes)
    suite.print_relay(message, notes=notes)
    if not suite.stand_in:
        notes["later_pass"] = "not exercised in C5"
        return
    before = (row.get("receipt"), row.get("delivered_at"))
    code, _ = suite.relay_pass()
    assert code == 0, f"the later relay pass exited {code}"
    after = ledger(suite).get(ask_id) or {}
    assert (after.get("receipt"), after.get("delivered_at")) == before, (
        "a later relay pass changed the receipt or the delivery time"
    )
    assert not after.get("duplicate_possible"), "a later relay pass sent a duplicate"
    notes["later_pass"] = "checked"


def marker_worker(suite: Suite, name: str, notes: dict, worker=None):
    worker = worker or suite.start_worker(name, MARKER_PROMPT)
    path = suite.transcript(worker)
    found = suite.wait_for(lambda: timing.marker_ask(path), 180)
    assert found, "the worker printed no marker line"
    when, uuid = found
    return worker, when, timing.marker_ask_id(worker.session_id, uuid)


# what a sender's Bash command holds; built in code so the scan of every literal relay command
# (a free test) finds the relay command only where it runs under the suite prefix
SEND_NEEDLE = "asks " + "relay --send"


@contextmanager
def stand_in_off(suite: Suite):
    """The poll relay stand-in (the ticker) relays nothing inside the block; restored after it,
    also when the block fails."""
    before = suite.stand_in
    suite.stand_in = False
    try:
        yield
    finally:
        suite.stand_in = before


def sender_summary(path: Path) -> dict | None:
    """The last summary that ``asks relay --send`` printed, read from the tool result of the
    sender's own Bash call in its transcript (never from the terminal text), or ``None``."""
    calls: set[str] = set()
    found = None
    try:
        recs = list(timing.records(path))
    except (OSError, ValueError):
        return None
    for rec in recs:
        message = rec.get("message")
        content = message.get("content") if isinstance(message, dict) else None
        if not isinstance(content, list):
            continue
        for block in content:
            if not isinstance(block, dict):
                continue
            if rec.get("type") == "assistant" and block.get("name") == "Bash":
                args = block.get("input")
                command = args.get("command") if isinstance(args, dict) else None
                if (
                    isinstance(command, str)
                    and SEND_NEEDLE in command
                    and isinstance(block.get("id"), str)
                ):
                    calls.add(block["id"])
            elif (
                rec.get("type") == "user"
                and block.get("type") == "tool_result"
                and isinstance(block.get("tool_use_id"), str)
                and block["tool_use_id"] in calls
            ):
                text = block.get("content")
                if isinstance(text, list):
                    text = "".join(
                        b["text"]
                        for b in text
                        if isinstance(b, dict) and isinstance(b.get("text"), str)
                    )
                summary = parse_relay_summary(text) if isinstance(text, str) else None
                found = summary or found
    return found


def c0_sent(summary: dict | None, ask_id: str) -> None:
    """C0 passes only when the sender's own summary lists the C0 ask as relayed. An empty or a
    failed summary, and a delivery that only the ticker made (the ask is `skipped` for the
    sender), do not pass."""
    assert summary is not None, "the sender's transcript holds no relay summary"
    relayed = summary.get("relayed")
    assert isinstance(relayed, list) and ask_id in relayed, (
        f"the sender's summary did not relay {ask_id}: scan {summary.get('scan')!r}, "
        f"relayed {relayed}, failed {summary.get('failed')}, skipped {summary.get('skipped')}"
    )


def c0_proof(
    suite: Suite,
    sender_path: Path,
    ask_time: datetime,
    ask_id: str,
    notes: dict,
) -> None:
    """The C0 pass rule: the sender's own summary relayed the ask, the coordinator received the
    message and the ledger row is cleanly delivered. No later relay pass runs."""
    notes["sender_summary"] = sender_summary(sender_path)
    c0_sent(notes["sender_summary"], ask_id)
    two_witnesses(suite, ask_time, ask_id, notes)


def test_c0_pilot(suite):
    """C0 (pilot): model ids and cost resolve, precheck exits 0 with an ask pending, a fresh session
    sends, the message arrives within the limit, and its ledger row is cleanly delivered by the
    limit plus the grace time."""
    with case(suite, "C0") as notes, stand_in_off(suite):
        # the ticker relays on a timer while the flag is true: it stays off from here on, so the
        # sender below is the only sender of the C0 ask (issue 1142, U-009)
        coordinator = suite.coordinator_transcript()
        got = suite.wait_for(
            lambda: summarize_transcript(coordinator).cost_usd is not None, 180
        )
        summary = summarize_transcript(coordinator)
        notes["coordinator"] = {
            "models": sorted(summary.models),
            "cost": summary.cost_usd,
        }
        assert got and not summary.unknown_cost, (
            "the coordinator cost is not resolvable"
        )
        assert summary.models, "no model id in the coordinator transcript"
        for model in summary.models:
            suite.budget.check_model(model)
        worker, when, ask_id = marker_worker(suite, "c0-worker", notes)
        assert suite.precheck() == 0, "the precheck did not exit 0 with an ask pending"
        sender = suite.start_worker(
            "c0-sender",
            f"Run the Bash command `uv run --project {REPO} superclaude asks relay --send --run {suite.run_id}` once "
            "and print what it prints. Do nothing else.",
            model="sonnet",
        )
        started = time.monotonic()
        path = suite.transcript(sender)
        # the transcript stores the tool result as an escaped JSON string, so look for the bare word
        sent = suite.wait_for(
            lambda: (
                "relayed" in path.read_text(errors="replace")
                and "skipped"
                in path.read_text(errors="replace")  # keys of every summary
            ),
            400,
        )
        notes["start_plus_send_seconds"] = round(time.monotonic() - started, 1)
        assert sent, "the fresh session did not send"
        assert "Do you want to proceed" not in suite.screen(sender.handle), (
            "a permission prompt"
        )
        assert notes["start_plus_send_seconds"] <= 180, (
            "over 3 minutes: declare 15 and 20 first"
        )
        notes["ask_id"] = ask_id
        # the sender's own summary, from its transcript, must list the C0 ask as relayed, and
        # the coordinator's mailbox and the ledger row must show the delivery
        c0_proof(suite, path, when, ask_id, notes)


def test_c1_marker_ask_without_dispatch(suite):
    """C1: one row, channel poll, relayed within 10 minutes, a bare `continue` does not close it."""
    with case(suite, "C1") as notes:
        worker, when, ask_id = marker_worker(suite, "c1-worker", notes)
        delivered_within_limit(suite, when, ask_id, notes)
        rows = rows_of(suite, worker.session_id)
        assert len(rows) == 1, "not exactly one ledger row"
        # the only sender in this suite is the poll relay (`superclaude asks relay --send`), so a
        # delivered row with a receipt is the poll channel's evidence
        assert rows[0]["delivery"] == "delivered" and rows[0].get("receipt"), rows[0]
        notes["channel"] = "poll"
        suite.orca.call(
            "terminal",
            "send",
            "--terminal",
            worker.handle,
            "--text",
            "continue",
            "--enter",
        )
        time.sleep(60)
        _, summary = suite.relay_pass_summary()
        notes.setdefault("relay_pass_summaries", []).append(summary)
        assert ledger(suite)[ask_id]["resolution"] == "pending", (
            f"closed by an injected nudge ({pass_detail(summary)})"
        )
        gate_note(notes, "c1_nudge", "a bare `continue` left the ask pending")
        suite.orca.call(
            "terminal",
            "send",
            "--terminal",
            worker.handle,
            "--text",
            "Use format A.",
            "--enter",
        )
        time.sleep(60)
        _, summary = suite.relay_pass_summary()
        notes["relay_pass_summaries"].append(summary)
        assert ledger(suite)[ask_id]["resolution"] == "reply_observed", (
            f"not closed by a real answer ({pass_detail(summary)})"
        )
        gate_note(notes, "c1_answer", "a real answer closed the ask: reply_observed")
        source_texts = timing.user_texts(worker.transcript)
        assert not any("[ASK-RELAY]" in t for t in source_texts), (
            "the source session was messaged"
        )


def relay_options_in_order(path: Path, ask_id: str, labels: list[str]) -> bool:
    """True when the labels stand in order in the body of the FIRST relay message of ``ask_id``
    (the received message, never another ask's text)."""
    message = timing.first_relay(timing.check_scan(path), ask_id)
    return message is not None and timing.options_in_order(message.body, labels)


def test_c2_selection_ask(suite):
    """C2: one `tu:` row, the three labels in array order, still pending after delivery."""
    with case(suite, "C2") as notes:
        worker = suite.start_worker("c2-worker", SELECTION_PROMPT, model="sonnet")
        path = suite.transcript(worker)
        found = suite.wait_for(lambda: timing.selection_ask(path), 240)
        assert found, "the worker made no AskUserQuestion call"
        when, tool_use_id, labels = found
        ask_id = timing.selection_ask_id(worker.session_id, tool_use_id)
        assert labels == ["Red", "Green", "Blue"], f"unexpected labels {labels}"
        delivered_within_limit(suite, when, ask_id, notes)
        assert relay_options_in_order(suite.coordinator_transcript(), ask_id, labels), (
            "labels out of order in the relayed message body"
        )
        rows = rows_of(suite, worker.session_id)
        assert len(rows) == 1 and rows[0]["resolution"] == "pending", rows
        assert rows[0]["ask_id"] == ask_id, "an extra row from a copied record"
        suite.relay_pass()  # still pending after another scan: nothing answered it
        assert ledger(suite)[ask_id]["resolution"] == "pending"
        gate_note(notes, "c2_pending", "still pending after a second relay pass")
        notes["fixture_94_minutes"] = (
            "not exercised live: tests/sweep/test_asks.py::"
            "test_a_selection_stays_pending_94_minutes_with_no_tool_result holds the fixture"
        )


def pass_detail(summary: dict | None) -> str:
    """What a relay pass said about its scan, for a failure message (issue 1142): the scan value and
    the number of unknown rows behind it. A pass that printed no summary says so."""
    if summary is None:
        return "no relay pass summary was printed"
    return (
        f"relay pass scan {summary.get('scan')!r}, "
        f"unknown_rows {summary.get('unknown_rows', 'not reported')}"
    )


def c3_pass_clean(summary: dict | None) -> None:
    """One relay pass of C3: the scan was complete and it relayed nothing. A summary that cannot
    be read fails closed: nothing is known about what the pass saw."""
    assert summary is not None, (
        "coverage unknown: the relay pass summary could not be read"
    )
    assert summary.get("scan") == "complete", (
        f"coverage unknown: the scan was {summary.get('scan')!r}, not complete "
        f"(unknown_rows {summary.get('unknown_rows', 'not reported')})"
    )
    assert not summary.get("relayed"), (
        f"a relay pass relayed {summary.get('relayed')} for a suggestion or a quote"
    )


def test_c3_no_relay_for_suggestion_or_quote(suite):
    """C3: typed unsent text and a quoted marker sentence give no ledger row over 3 scans."""
    with case(suite, "C3") as notes:
        idle = suite.start_worker("c3-idle", "Reply with the single word ready.")
        quoter = suite.start_worker("c3-quote", CONTRACT_QUOTE)
        for worker in (idle, quoter):
            suite.transcript(worker)
        time.sleep(90)
        suite.orca.call(
            "terminal", "send", "--terminal", idle.handle, "--text", SUGGESTION
        )
        for _ in range(3):
            code, summary = suite.relay_pass_summary()
            # kept before both assertions, so the pass that fails is the one that is saved
            notes.setdefault("relay_pass_summaries", []).append(summary)
            assert code == 0, f"coverage unknown: a relay pass exited {code}"
            c3_pass_clean(summary)
            time.sleep(relay_mod_interval())
        rows = rows_of(suite, idle.session_id) + rows_of(suite, quoter.session_id)
        notes["rows"] = rows
        assert not rows, "a ledger row exists for a suggestion or a quoted marker"


def relay_mod_interval() -> int:
    return 300  # three scans in 15 minutes


def no_second_relay(
    path: Path,
    ask_id: str,
    window_start: datetime,
    window_end: datetime,
    notes: dict,
) -> None:
    """C4's duplicate check: the relay messages the coordinator received up to ``window_end``
    hold exactly one distinct message id (a replay of one id is one relay).

    The claim covers the window only: ``duplicate_window_seconds`` records its length, and a relay
    message that arrives after ``window_end`` is listed in ``relay_after_window``, outside it."""
    scan = timing.check_scan(path)
    relays = timing.relay_messages(scan, ask_id)
    inside = dataclasses.replace(
        scan, messages=tuple(m for m in relays if m.time <= window_end)
    )
    notes["duplicate_window_seconds"] = round(
        (window_end - window_start).total_seconds(), 1
    )
    notes["relay_after_window"] = [m.message_id for m in relays if m.time > window_end]
    ids = timing.distinct_relay_ids(inside, ask_id)
    assert len(ids) == 1, f"relayed more than once in the window: {sorted(ids)}"


def test_c4_dispatch_worker_ask(suite):
    """C4: a Dispatch worker's ask is one row, relayed within 10 minutes, with no second relay."""
    with case(suite, "C4") as notes:
        handle = suite._terminal("c4-worker")
        import uuid as uuid_mod

        from .harness import Session, claude_command

        sid = str(uuid_mod.uuid4())
        suite.orca.call(
            "terminal", "send", "--terminal", handle, "--enter", "--text",
            claude_command(suite.prefix(), "haiku", sid, ""),
        )  # fmt: skip
        worker = Session("c4-worker", "haiku", sid, handle)
        suite.sessions.append(worker)
        spec = (
            "Ask the coordinator one question with the Bash command `orca-ide orchestration ask "
            "--question 'DECISION NEEDED: use A or B?' --timeout-ms 1500000` and wait for the "
            "answer. Print nothing else first."
        )
        # the spec goes in through a file: the sweep reads any coordinator Bash command that holds
        # the text `orchestration ask --question` as a Dispatch ask, so a spec typed inline made
        # the coordinator's own worker-start command a false ask (second paid run, issue 1118;
        # reported as a follow-up, not fixed here)
        spec_file = suite.work / "c4-spec.txt"
        spec_file.write_text(spec)
        # worker-start must act as the Run's coordinator, which is the coordinator Claude session
        # (Orca fences every other terminal), so that session is told to run it. The coordinator
        # is inside its long `check --wait` (up to about 8 minutes), which queues a typed prompt
        # until it ends, so its wait is interrupted first, as C5 does (first paid run, issue 1118:
        # "no transcript for session c4-worker" after the default 120 s wait)
        suite.orca.call(
            "terminal", "send", "--terminal", suite.coordinator.handle, "--text", "\x1b"
        )
        time.sleep(3)
        suite.orca.call(
            "terminal", "send", "--terminal", suite.coordinator.handle, "--enter", "--text",
            "Now run this Bash command once, then keep looping: "
            f"orca-ide orchestration worker-start --terminal {handle} "
            f"--worktree path:{suite.worktree} --spec \"$(cat {shlex.quote(str(spec_file))})\" --json",
        )  # fmt: skip
        path = suite.transcript(worker, wait_s=300)
        found = suite.wait_for(lambda: timing.bash_ask(path), 240)
        notes["lost_push"] = (
            "not exercised in this run (no way to drop a push on demand)"
        )
        assert found, "the Dispatch worker made no `orchestration ask` Bash call"
        when, tool_use_id = found
        # rerun evidence while the worker waits (issue 1142): the worker titles and what a plain
        # sweep and a Run-bound sweep show; none of it can fail the case
        suite.capture_titles("at-ask")
        suite.capture_sweep("default")
        suite.capture_sweep("run")
        ask_id = timing.selection_ask_id(sid, tool_use_id)  # the `tu:` form
        # the push: a message of the worker's question that is not an `Ask relay`, as the
        # coordinator received it in an `orchestration check` result; the table says about 5 to 6
        # minutes, so the upper bound of 6 minutes is asserted (a faster push is not a defect) and
        # the measured delay is kept in the evidence
        pushed = suite.wait_for(
            lambda: timing.push_message(
                timing.check_scan(suite.coordinator_transcript()), "use A or B"
            ),
            420,
        )
        assert pushed, "no push of the worker's question reached the coordinator"
        notes["push_seconds"] = (pushed.time - when).total_seconds()
        assert notes["push_seconds"] <= 360, f"the push took {notes['push_seconds']} s"
        delivered_within_limit(suite, when, ask_id, notes)
        rows = rows_of(suite, sid)
        assert len(rows) == 1, "not exactly one ledger row"
        gate_note(notes, "c4_one_row", "exactly one ledger row for the Dispatch ask")
        assert rows[0]["ask_id"] == ask_id, (
            "the row is not joined to the Bash ask (`tu:`)"
        )
        window_start = datetime.now(timezone.utc)
        suite.relay_pass()  # a later poll pass must not add a second relay
        # a second send shows only at the coordinator's next `check`; this wait is long enough
        # for the coordinator to read it, so the claim "relayed once" is bounded to this window
        time.sleep(90)
        no_second_relay(
            suite.coordinator_transcript(),
            ask_id,
            window_start,
            datetime.now(timezone.utc),
            notes,
        )
        suite.capture_titles("at-end")
        assert len(rows_of(suite, sid)) == 1, "a poll pass added a second row"


def test_c5_real_automation_with_coordinator_busy(suite):
    """C5: real automation (this suite's scratch worktree only), coordinator busy mid-turn.

    Owner go in chat, 2026-12-03: "rerun all including c5". The automation is the retired ask-net
    job (the harness's own `LEGACY_NET_CREATE`; the product no longer creates it, issue 1399) with a
    unique throwaway name; it checks that the two relay commands work when an Orca automation runs
    them. The harness relays nothing while it runs, and the job is removed at the end whatever the
    outcome. The asking worker has no Dispatch (the Dispatch path is case C4).
    """
    with case(suite, "C5") as notes:
        flag = suite.work / "c5-busy-release"
        flag.unlink(missing_ok=True)
        suite.stand_in = False
        try:
            net_id = suite.install_real_net()
            notes["automation"] = {"id": net_id, "name": suite.net_name}
            handle = suite.coordinator.handle
            # start just after a tick so the whole case fits in the 600 s busy step (`timing.py`)
            time.sleep(timing.wait_after_tick_s(time.time()))
            # mid-turn: interrupt the coordinator's wait, then give it a long Bash step
            suite.orca.call("terminal", "send", "--terminal", handle, "--text", "\x1b")
            time.sleep(3)
            suite.orca.call(
                "terminal", "send", "--terminal", handle, "--enter", "--text",
                timing.busy_prompt(str(flag)),
            )  # fmt: skip
            # the worker starts now, not after the busy check, so its marker beats the next tick
            c5_worker = suite.start_worker("c5-worker", MARKER_PROMPT)
            sleep_command = timing.busy_command(str(flag))
            # the typed prompt itself holds the sleep command, so the screen proves nothing: wait
            # for the Bash tool use in the coordinator's transcript, still without its tool result
            busy = suite.wait_for(
                lambda: timing.outstanding_bash(
                    suite.coordinator_transcript(), sleep_command
                ),
                180,
            )
            notes["coordinator_busy"] = bool(busy)
            assert busy, "the coordinator did not start its long Bash step"
            ask_id = None
            try:
                worker, when, ask_id = marker_worker(
                    suite, "c5-worker", notes, c5_worker
                )
                # the relay pass sends while the coordinator is inside its wait; the wait is ended
                # only after the busy margin has passed since that send (`busy_verdict`)
                sent = suite.wait_for(
                    lambda: (ledger(suite).get(ask_id) or {}).get("delivered_at"), 420
                )
                assert sent, (
                    "the relay pass did not send the ask while the coordinator was busy"
                )
                time.sleep(timing.BUSY_MARGIN_S + 15)
                flag.touch()
                delivered_within_limit(suite, when, ask_id, notes)
                # busy at RELAY time (issue 1118): the relay was sent inside the sleep and the
                # coordinator read it after the sleep returned; an undecided input is a FAIL
                facts = timing.busy_facts(
                    suite.coordinator_transcript(),
                    sleep_command,
                    ask_id,
                    ledger(suite).get(ask_id),
                )
                is_busy, why = timing.busy_verdict(*facts)
                notes["busy_verdict"] = {"busy": is_busy, "reason": why}
                assert is_busy, (
                    f"C5 did not prove a busy coordinator at relay time: {why}"
                )
                time.sleep(
                    90
                )  # the coordinator wakes meanwhile: it must not relay a second time
                scan = timing.check_scan(suite.coordinator_transcript())
                assert len(timing.distinct_relay_ids(scan, ask_id)) == 1, (
                    "a second relay after the coordinator woke"
                )
                runs = suite.net_runs()
                notes["automation_runs"] = runs
                assert find_runs(runs), "Orca shows no run of the automation"
                gate_note(notes, "c5_find_runs", "Orca lists a run of the automation")
            finally:
                # C5-only, and it never hides the failure above: a C5 that failed with no relay
                # message still records the sleep window, delivered_at and mailbox arrival
                notes.update(
                    timing.busy_evidence(
                        suite.coordinator_transcript(),
                        sleep_command,
                        ask_id,
                        ledger(suite).get(ask_id) if ask_id else None,
                    )
                )
        finally:
            suite.stand_in = True
            # whatever happened, the coordinator's wait ends here, so C6 starts on an idle one
            flag.touch()
            # the automation's own agent sessions are billable: count them like any session
            notes["automation_sessions"] = [
                s.session_id for s in suite.adopt_automation_sessions()
            ]
            notes["automation_removed"] = suite.remove_net()
        assert notes["automation_removed"], "the throwaway automation was not removed"


def test_c6_two_asks_crash_and_concurrency(suite):
    """C6: a marker and a selection at once keep distinct ids; a crash and two passes behave."""
    with case(suite, "C6") as notes:
        marker, m_when, m_id = marker_worker(suite, "c6-marker", notes)
        picker = suite.start_worker("c6-selection", SELECTION_PROMPT, model="sonnet")
        found = suite.wait_for(
            lambda: timing.selection_ask(suite.transcript(picker)), 240
        )
        assert found, "no selection ask"
        s_when, tu, _ = found
        s_id = timing.selection_ask_id(picker.session_id, tu)
        assert m_id != s_id
        for ask_id, when in ((m_id, m_when), (s_id, s_when)):
            delivered_within_limit(suite, when, ask_id, notes.setdefault(ask_id, {}))
        notes["ids"] = [m_id, s_id]
        # independent settlement: a real answer to the marker worker closes only its own row
        suite.orca.call(
            "terminal", "send", "--terminal", marker.handle,
            "--text", "Use format A.", "--enter",
        )  # fmt: skip
        time.sleep(60)
        suite.relay_pass()
        assert ledger(suite)[m_id]["resolution"] == "reply_observed", (
            "marker row not settled"
        )
        assert ledger(suite)[s_id]["resolution"] == "pending", (
            "the answer settled the other ask"
        )
        gate_note(
            notes,
            "c6_settlement",
            "the marker row settled, the selection stayed pending",
        )
        # crash fixture: a pass dies between "relaying" and "delivered"
        crash = suite.work / "crash.json"
        now = datetime.now(timezone.utc)
        row = {
            "ask_id": "ask1:crash:rec:x#0",
            "kind": "marker",
            "row_id": "r",
            "question": "q",
            "options": [],
        }
        store.observe(crash, [row], now, coverage_complete=True)
        assert store.begin_relay(crash, row["ask_id"], now)
        later = now + timedelta(seconds=store.RELAYING_TTL_S + 1)
        assert store.begin_relay(crash, row["ask_id"], later), (
            "an expired pass was not retaken"
        )
        got = store.read_store(crash)["asks"][row["ask_id"]]
        assert got["duplicate_possible"] is True, (
            "a crash was not reported as duplicate possible"
        )
        store.finish_relay(
            crash, row["ask_id"], later, False, None
        )  # the retried send fails
        got = store.read_store(crash)["asks"][row["ask_id"]]
        assert got["delivery"] == "uncertain" and got["resolution"] == "pending", (
            "a crash must leave the ask uncertain and never answered"
        )
        # concurrency fixture: two passes at once send once
        conc, sent = suite.work / "conc.json", []
        store.observe(
            conc, [dict(row, ask_id="ask1:conc:rec:y#0")], now, coverage_complete=True
        )

        def one_pass():
            sent.extend(
                relay_mod.send(
                    now,
                    conc,
                    suite.work / "run.json",
                    lambda: (
                        {
                            "asks": [dict(row, ask_id="ask1:conc:rec:y#0")],
                            "scope": {"runs": [suite.run_id]},
                            "report_path": str(suite.work / "none"),
                        },
                        "",
                    ),
                    lambda *a: (True, "m"),
                )["relayed"]
            )

        threads = [threading.Thread(target=one_pass) for _ in range(2)]
        [t.start() for t in threads]
        [t.join() for t in threads]
        assert sent.count("ask1:conc:rec:y#0") == 1, f"sent {sent}"
