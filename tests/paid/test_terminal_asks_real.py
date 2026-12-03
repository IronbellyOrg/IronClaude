"""The real paid suite for terminal asks (issue 980). Seven cases: pilot C0, then C1 to C6.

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
from .harness import (
    DELIVERY_LIMIT_S,
    HarnessError,
    Suite,
    find_key,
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


@pytest.fixture(scope="module")
def suite(tmp_path_factory):
    evidence = Path(
        os.environ.get("IRONCLAUDE_PAID_EVIDENCE")
        or tmp_path_factory.mktemp("paid-evidence")
    )
    s = Suite(repo=REPO, work=tmp_path_factory.mktemp("paid-work"), evidence=evidence)
    s.halted, s.notes = "", {}
    try:
        s.setup()
        yield s
    finally:
        s.teardown()


@contextmanager
def case(suite: Suite, name: str):
    """One case: admission, the stop rules, and the evidence file whatever the outcome."""
    if suite.halted:
        pytest.skip(f"OPEN BLOCKER: the suite stopped earlier: {suite.halted}")
    suite.notes = {"case": name, "started": datetime.now(timezone.utc).isoformat()}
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
        suite.save(name, suite.notes)


def find_runs(reply: dict) -> list:
    """The run history rows of an ``automations runs`` reply (empty when there are none)."""
    rows = find_key(reply, "runs")
    return rows if isinstance(rows, list) else []


def ledger(suite: Suite) -> dict:
    return store.read_store(suite.work / "asks.json")["asks"]


def rows_of(suite: Suite, session_id: str) -> list[dict]:
    return [r for r in ledger(suite).values() if f":{session_id}:" in r["ask_id"]]


def delivered_within_limit(
    suite: Suite, ask_time: datetime, ask_id: str, notes: dict
) -> None:
    printed = suite.wait_relay(ask_id)
    arrived = timing.mailbox_arrival(suite.coordinator_transcript(), ask_id)
    # the message reaching the coordinator's mailbox is recorded separately from the owner-visible
    # `[ASK-RELAY]` line: the case passes only on the printed line
    notes["mailbox_seconds"] = (
        None if arrived is None else (arrived - ask_time).total_seconds()
    )
    tail = [] if printed else timing.assistant_text_tail(suite.coordinator_transcript())
    if not printed:
        # what the coordinator printed instead of the relay line (issue 1118); the pass rule is
        # unchanged and the wait is still the full limit plus grace
        notes["coordinator_tail"] = tail
    assert printed, (
        f"no [ASK-RELAY] line for {ask_id} within the limit and grace "
        f"(mailbox arrival {notes['mailbox_seconds']} s); the coordinator's last "
        f"{len(tail)} text lines: " + (" | ".join(tail) if tail else "(none)")
    )
    seconds = timing.delivery_seconds(ask_time, suite.coordinator_transcript(), ask_id)
    notes.update(
        ask_id=ask_id, delivery_seconds=seconds, limit_seconds=DELIVERY_LIMIT_S
    )
    assert seconds is not None and seconds <= DELIVERY_LIMIT_S, (
        f"delivered after {seconds} s"
    )
    assert timing.relay_count(suite.coordinator_transcript(), ask_id) == 1, (
        "relayed more than once"
    )


def marker_worker(suite: Suite, name: str, notes: dict, worker=None):
    worker = worker or suite.start_worker(name, MARKER_PROMPT)
    path = suite.transcript(worker)
    found = suite.wait_for(lambda: timing.marker_ask(path), 180)
    assert found, "the worker printed no marker line"
    when, uuid = found
    return worker, when, timing.marker_ask_id(worker.session_id, uuid)


def test_c0_pilot(suite):
    """C0 (pilot): model ids and cost resolve, precheck exits 0 with an ask pending, a fresh session sends."""
    with case(suite, "C0") as notes:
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
        suite.relay_pass()
        assert ledger(suite)[ask_id]["resolution"] == "pending", (
            "closed by an injected nudge"
        )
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
        suite.relay_pass()
        assert ledger(suite)[ask_id]["resolution"] == "reply_observed", (
            "not closed by a real answer"
        )
        source_texts = timing.user_texts(worker.transcript)
        assert not any("[ASK-RELAY]" in t for t in source_texts), (
            "the source session was messaged"
        )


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
        block = timing.relay_text(suite.coordinator_transcript(), ask_id)
        assert timing.options_in_order(block, labels), (
            "labels out of order in the relayed text"
        )
        rows = rows_of(suite, worker.session_id)
        assert len(rows) == 1 and rows[0]["resolution"] == "pending", rows
        assert rows[0]["ask_id"] == ask_id, "an extra row from a copied record"
        suite.relay_pass()  # still pending after another scan: nothing answered it
        assert ledger(suite)[ask_id]["resolution"] == "pending"
        notes["fixture_94_minutes"] = (
            "not exercised live: tests/sweep/test_asks.py::"
            "test_a_selection_stays_pending_94_minutes_with_no_tool_result holds the fixture"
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
            suite.relay_pass()
            time.sleep(relay_mod_interval())
        rows = rows_of(suite, idle.session_id) + rows_of(suite, quoter.session_id)
        notes["rows"] = rows
        assert not rows, "a ledger row exists for a suggestion or a quoted marker"
        assert not timing.suggestion_relayed(suite.coordinator_transcript(), SUGGESTION)


def relay_mod_interval() -> int:
    return 300  # three scans in 15 minutes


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
        ask_id = timing.selection_ask_id(sid, tool_use_id)  # the `tu:` form
        # the push: the coordinator's own `[PUSH-SEEN]` line for the worker's question; the table
        # says about 5 to 6 minutes, so the upper bound of 6 minutes is asserted (a faster push
        # is not a defect) and the measured delay is kept in the evidence
        pushed = suite.wait_for(
            lambda: timing.push_seen(suite.coordinator_transcript(), "use A or B"), 420
        )
        assert pushed, "no push of the worker's question reached the coordinator"
        notes["push_seconds"] = (pushed - when).total_seconds()
        assert notes["push_seconds"] <= 360, f"the push took {notes['push_seconds']} s"
        delivered_within_limit(suite, when, ask_id, notes)
        rows = rows_of(suite, sid)
        assert len(rows) == 1, "not exactly one ledger row"
        assert rows[0]["ask_id"] == ask_id, (
            "the row is not joined to the Bash ask (`tu:`)"
        )
        suite.relay_pass()  # a later poll pass must not add a second relay
        time.sleep(
            90
        )  # long enough for the coordinator to print a duplicate, if one was sent
        assert (
            timing.relay_count(suite.coordinator_transcript(), rows[0]["ask_id"]) == 1
        )
        assert len(rows_of(suite, sid)) == 1, "a poll pass added a second row"


def test_c5_real_automation_with_coordinator_busy(suite):
    """C5: real automation (this suite's scratch worktree only), coordinator busy mid-turn.

    Owner go in chat, 2026-12-03: "rerun all including c5". The automation is the
    `install-net` job with a unique throwaway name; the harness relays nothing while it runs, and
    the job is removed at the end whatever the outcome. The asking worker has no Dispatch (the
    Dispatch path is case C4).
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
                assert (
                    timing.relay_count(suite.coordinator_transcript(), ask_id) == 1
                ), "a second relay after the coordinator woke"
                runs = suite.orca.call("automations", "runs", suite.net_id)
                notes["automation_runs"] = runs
                assert find_runs(runs), "Orca shows no run of the automation"
            finally:
                # C5-only, and it never hides the failure above: a C5 that failed with no printed
                # relay line still records the sleep window, delivered_at and mailbox arrival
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
