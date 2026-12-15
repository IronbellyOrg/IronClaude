"""The ask relay and its safety net (issue 980): ledger, relay, precheck, installer.

Every test uses a fake sweep, a fake sender and a fake Orca runner, so no process starts and no
real Orca is touched.
"""

from __future__ import annotations

import json
from datetime import datetime, timedelta, timezone
from pathlib import Path

import pytest
from click.testing import CliRunner

from superclaude.cli.asks import commands, net, relay, store
from superclaude.cli.sweep import ledger as run_ledger

NOW = datetime(2026, 11, 8, 12, 0, tzinfo=timezone.utc)
RUN = "run_0123456789ab"


def an_ask(
    ask_id: str = "ask1:S1:rec:u-1#0", question: str = "Merge PR 12?", **kw
) -> dict:
    base = {
        "ask_id": ask_id,
        "kind": "marker",
        "row_id": "transcript:S1",
        "question": question,
        "options": [],
        "project_key": OWN_KEY,
    }
    base.update(kw)
    return base


ROOT = "/home/w/worktrees/IronClaude/issue-980"
OWN_KEY = "-home-w-worktrees-IronClaude-issue-980"
SIBLING_KEY = "-home-w-worktrees-IronClaude-issue-981"
FOREIGN_KEY = "-home-w-worktrees-OtherProject-issue-5"


def payload_of(
    tmp_path: Path, asks: list[dict], *, unknown: bool = False, sources=()
) -> dict:
    report = tmp_path / "report.md"
    report.write_text(
        "## Asks\n" + ("Ask coverage unknown: x\n" if unknown else "ok\n")
    )
    return {
        "asks": asks,
        "scope": {"runs": [RUN], "root": ROOT},
        "sources": list(sources),
        "report_path": str(report),
    }


def test_only_the_destination_projects_asks_are_kept(tmp_path):
    base = tmp_path / "worktrees"
    root = base / "IronClaude" / "issue-980"
    sibling = base / "IronClaude" / "issue-981"
    lookalike = (
        base / "IronClaude-tools" / "issue-5"
    )  # same prefix once `/` becomes `-`
    for folder in (root, sibling, lookalike):
        folder.mkdir(parents=True)
    key = relay._project_key
    asks = [
        an_ask(
            "ask1:A:rec:u#0", project_key=key(str(root))
        ),  # the checkout's own project
        an_ask("ask1:B:rec:u#0", project_key=key(str(sibling))),  # a sibling worktree
        an_ask("ask1:C:rec:u#0", project_key=FOREIGN_KEY),  # another project
        an_ask("ask1:F:rec:u#0", project_key=key(str(lookalike))),  # prefix look-alike
        an_ask("ask1:D:tu:t", project_key=None, row_id="orca:term_1"),  # Run worker
        an_ask("ask1:E:tu:t", project_key=None, row_id="transcript:E"),  # unknown owner
    ]
    payload = payload_of(tmp_path, asks)
    payload["scope"]["root"] = str(root)
    kept = relay.own_project_asks(payload)
    assert [a["ask_id"] for a in kept] == [
        "ask1:A:rec:u#0",
        "ask1:B:rec:u#0",
        "ask1:D:tu:t",
    ]
    no_root = payload_of(tmp_path, asks)
    no_root["scope"] = {"runs": [RUN]}
    assert [a["ask_id"] for a in relay.own_project_asks(no_root)] == ["ask1:D:tu:t"]


def test_a_foreign_ask_is_never_recorded_or_sent(tmp_path, files):
    ledger_file, run_ledger_file = files
    payload = payload_of(tmp_path, [an_ask("ask1:C:rec:u#0", project_key=FOREIGN_KEY)])
    sent = []
    summary = relay.send(
        NOW,
        ledger_file,
        run_ledger_file,
        lambda: (payload, ""),
        lambda *a: sent.append(a) or (True, "m"),
    )
    assert sent == [] and summary["relayed"] == []
    assert store.read_store(ledger_file)["asks"] == {}


@pytest.mark.parametrize(
    "name", ["claude project -home-x", "transcript /home/x/s.jsonl"]
)
def test_an_unreadable_transcript_source_makes_coverage_unknown(tmp_path, name):
    bad = {"name": name, "coverage": "unscanned", "unscanned": "not readable"}
    assert relay.coverage_unknown(payload_of(tmp_path, [], sources=[bad]))
    fine = {"name": name, "coverage": "3 files", "unscanned": None}
    other = {"name": "orca worktree ps", "coverage": "x", "unscanned": "down"}
    assert not relay.coverage_unknown(payload_of(tmp_path, [], sources=[fine, other]))
    broken = payload_of(tmp_path, [])
    del broken["sources"]
    assert relay.coverage_unknown(broken)  # no sources list: fail open


@pytest.mark.parametrize(
    ("coverage", "unknown"),
    [
        ({"complete": True, "unknown_rows": [], "unscanned_sources": []}, False),
        ({"complete": False, "unknown_rows": ["transcript:S9"]}, True),
        ({"complete": "true"}, True),  # not a real boolean
        ({"complete": 1}, True),
        ({}, True),
        ("complete", True),
        (None, True),
    ],
)
@pytest.mark.parametrize("report_says_unknown", [False, True])
def test_the_sweeps_ask_coverage_key_decides_when_it_is_present(
    tmp_path, coverage, unknown, report_says_unknown
):
    payload = payload_of(tmp_path, [], unknown=report_says_unknown)
    payload["ask_coverage"] = coverage
    assert relay.coverage_unknown(payload) is unknown  # the report text is not read


def test_an_older_sweep_without_the_key_is_read_from_the_report_text(tmp_path):
    assert not relay.coverage_unknown(payload_of(tmp_path, []))
    assert relay.coverage_unknown(payload_of(tmp_path, [], unknown=True))


@pytest.fixture
def files(tmp_path):
    ledger_file = tmp_path / "state" / "asks.json"
    run_file = tmp_path / "state" / "run-ledger.json"
    run_file.parent.mkdir(parents=True)
    run_file.write_text(
        json.dumps({"version": 1, "generated_at": "2026-11-08T11:00:00Z", "runs": []})
    )
    return ledger_file, run_file


# --- the ledger ------------------------------------------------------------------------


def test_a_new_ask_is_open_and_pending_and_seen_twice_is_one_row(files):
    ledger_file, _ = files
    first = store.observe(ledger_file, [an_ask()], NOW, True)
    again = store.observe(ledger_file, [an_ask()], NOW + timedelta(minutes=5), True)
    rows = store.read_store(ledger_file)["asks"]
    assert first["new"] == ["ask1:S1:rec:u-1#0"] and again["new"] == []
    row = rows["ask1:S1:rec:u-1#0"]
    assert (row["delivery"], row["resolution"]) == ("open", "pending")
    assert row["first_seen"] == "2026-11-08T12:00:00Z"
    assert row["last_seen"] == "2026-11-08T12:05:00Z"


def test_a_missing_ask_is_resolved_only_by_a_complete_scan(files):
    ledger_file, _ = files
    store.observe(ledger_file, [an_ask()], NOW, True)
    store.observe(ledger_file, [], NOW, False)  # unknown coverage clears nothing
    assert (
        store.read_store(ledger_file)["asks"]["ask1:S1:rec:u-1#0"]["resolution"]
        == "pending"
    )
    done = store.observe(ledger_file, [], NOW, True)
    row = store.read_store(ledger_file)["asks"]["ask1:S1:rec:u-1#0"]
    assert (
        done["resolved"] == ["ask1:S1:rec:u-1#0"]
        and row["resolution"] == "reply_observed"
    )
    assert store.pending_relays(ledger_file, NOW) == []


S9_ASK = "ask1:S9:rec:u-9#0"


def test_an_excluded_sessions_unseen_ask_closes_as_coverage_excluded_not_as_an_answer(
    files,
):
    ledger_file, _ = files
    s9 = an_ask(S9_ASK, row_id="transcript:S9")
    store.observe(ledger_file, [s9, an_ask()], NOW, True)
    done = store.observe(ledger_file, [], NOW, True, excluded={"transcript:S9"})
    rows = store.read_store(ledger_file)["asks"]
    assert done["excluded"] == [S9_ASK]  # closed by the exclusion, not as an answer
    assert done["resolved"] == ["ask1:S1:rec:u-1#0"]  # another session: a real closing
    assert rows[S9_ASK]["resolution"] == "coverage_excluded"
    assert rows[S9_ASK]["resolved_at"] == "2026-11-08T12:00:00Z"
    assert rows["ask1:S1:rec:u-1#0"]["resolution"] == "reply_observed"
    assert store.pending_relays(ledger_file, NOW) == []


def test_an_ask_stored_under_an_orca_row_is_excluded_through_its_session(files):
    ledger_file, _ = files
    orca_ask = an_ask(S9_ASK, row_id="orca:D1")  # first seen on the worker's Orca row
    store.observe(ledger_file, [orca_ask], NOW, True)
    done = store.observe(ledger_file, [], NOW, True, excluded={"transcript:S9"})
    assert done["excluded"] == [S9_ASK] and done["resolved"] == []
    row = store.read_store(ledger_file)["asks"][S9_ASK]
    assert row["resolution"] == "coverage_excluded"


def test_an_exclusion_closes_nothing_on_an_incomplete_scan(files):
    ledger_file, _ = files
    store.observe(ledger_file, [an_ask(S9_ASK, row_id="transcript:S9")], NOW, True)
    done = store.observe(ledger_file, [], NOW, False, excluded={"transcript:S9"})
    assert done["excluded"] == [] and done["resolved"] == []
    assert store.read_store(ledger_file)["asks"][S9_ASK]["resolution"] == "pending"


def test_a_coverage_excluded_ask_seen_again_is_pending_again(files):
    ledger_file, _ = files
    s9 = an_ask(S9_ASK, row_id="transcript:S9")
    store.observe(ledger_file, [s9], NOW, True)
    store.observe(ledger_file, [], NOW, True, excluded={"transcript:S9"})
    store.observe(ledger_file, [s9], NOW + timedelta(minutes=5), True)
    row = store.read_store(ledger_file)["asks"][S9_ASK]
    assert row["resolution"] == "pending" and "resolved_at" not in row


def test_the_same_id_with_another_payload_is_quarantined(files):
    ledger_file, _ = files
    store.observe(ledger_file, [an_ask()], NOW, True)
    store.observe(ledger_file, [an_ask(question="a different question")], NOW, True)
    row = store.read_store(ledger_file)["asks"]["ask1:S1:rec:u-1#0"]
    assert row["conflict"] is True and row["question"] == "Merge PR 12?"
    assert store.pending_relays(ledger_file, NOW) == []


def test_one_pass_takes_the_send_and_a_failed_send_is_retried_as_duplicate_possible(
    files,
):
    ledger_file, _ = files
    ask_id = "ask1:S1:rec:u-1#0"
    store.observe(ledger_file, [an_ask()], NOW, True)
    assert store.begin_relay(ledger_file, ask_id, NOW) is True
    assert (
        store.begin_relay(ledger_file, ask_id, NOW) is False
    )  # a second pass sends nothing
    store.finish_relay(ledger_file, ask_id, NOW, False, None)
    assert store.pending_relays(ledger_file, NOW)[0]["delivery"] == "uncertain"
    assert store.begin_relay(ledger_file, ask_id, NOW) is True
    store.finish_relay(ledger_file, ask_id, NOW, True, "msg_1")
    row = store.read_store(ledger_file)["asks"][ask_id]
    assert (row["delivery"], row["receipt"], row["duplicate_possible"]) == (
        "delivered",
        "msg_1",
        True,
    )
    assert store.pending_relays(ledger_file, NOW) == []


def test_an_expired_relaying_pass_is_taken_over_and_never_counts_as_answered(files):
    ledger_file, _ = files
    ask_id = "ask1:S1:rec:u-1#0"
    store.observe(ledger_file, [an_ask()], NOW, True)
    store.begin_relay(ledger_file, ask_id, NOW)
    later = NOW + timedelta(seconds=store.RELAYING_TTL_S + 1)
    assert store.pending_relays(ledger_file, later)  # the dead pass no longer blocks
    assert store.begin_relay(ledger_file, ask_id, later) is True
    row = store.read_store(ledger_file)["asks"][ask_id]
    assert row["duplicate_possible"] is True and row["resolution"] == "pending"


# --- the precheck and the relay -----------------------------------------------------------


def sweep_of(payload):
    return lambda: (payload, "")


def test_check_exits_1_only_for_a_complete_scan_with_nothing_to_relay(tmp_path, files):
    ledger_file, run_file = files
    empty = payload_of(tmp_path, [])
    assert relay.check(NOW, ledger_file, run_file, sweep_of(empty)) == 1
    assert (
        relay.check(
            NOW, ledger_file, run_file, sweep_of(payload_of(tmp_path, [an_ask()]))
        )
        == 0
    )


def test_check_fails_open_on_a_failed_scan_unknown_coverage_or_an_error(
    tmp_path, files
):
    ledger_file, run_file = files
    assert (
        relay.check(NOW, ledger_file, run_file, lambda: (None, "sweep exited 1")) == 0
    )
    unknown = payload_of(tmp_path, [], unknown=True)
    assert relay.check(NOW, ledger_file, run_file, sweep_of(unknown)) == 0
    broken = {"asks": [{"no_id": 1}], "scope": {"runs": [RUN]}, "report_path": "x"}
    assert relay.check(NOW, ledger_file, run_file, sweep_of(broken)) == 0
    missing_report = {
        "asks": [],
        "scope": {"runs": [RUN]},
        "report_path": str(tmp_path / "gone.md"),
    }
    assert relay.check(NOW, ledger_file, run_file, sweep_of(missing_report)) == 0


def test_a_complete_scan_records_the_time_and_an_incomplete_one_does_not(
    tmp_path, files
):
    ledger_file, run_file = files
    relay.check(
        NOW, ledger_file, run_file, sweep_of(payload_of(tmp_path, [], unknown=True))
    )
    assert run_ledger.last_scan(run_file) is None
    relay.check(NOW, ledger_file, run_file, sweep_of(payload_of(tmp_path, [])))
    assert run_ledger.last_scan(run_file) == NOW


def excluded_payload(tmp_path, excluded):
    """A complete sweep (no unknown row) that left ``excluded`` session rows out (issue 1285)."""
    payload = payload_of(tmp_path, [])
    payload["ask_coverage"] = {
        "complete": True,
        "unknown_rows": [],
        "excluded_rows": excluded,
        "unscanned_sources": [],
    }
    return payload


@pytest.mark.parametrize("stored_run", [None, RUN], ids=["no-run-row", "run-row"])
def test_check_exits_1_when_only_an_excluded_session_held_an_ask_and_closes_it(
    tmp_path, files, stored_run
):
    ledger_file, run_file = files
    s9 = an_ask(S9_ASK, row_id="transcript:S9")
    store.observe(ledger_file, [s9], NOW, True, run_id=stored_run)
    payload = excluded_payload(tmp_path, ["transcript:S9"])
    assert relay.check(NOW, ledger_file, run_file, sweep_of(payload)) == 1
    row = store.read_store(ledger_file)["asks"][S9_ASK]
    assert row["resolution"] == "coverage_excluded"


def test_check_closes_a_no_run_pending_row_absent_from_a_complete_scan_and_exits_1(
    tmp_path, files
):
    ledger_file, run_file = files
    store.observe(ledger_file, [an_ask()], NOW, True)  # stored with no Run
    assert (
        relay.check(NOW, ledger_file, run_file, sweep_of(payload_of(tmp_path, []))) == 1
    )
    row = store.read_store(ledger_file)["asks"]["ask1:S1:rec:u-1#0"]
    assert row["resolution"] == "reply_observed"


@pytest.mark.parametrize(
    ("coverage", "exit_code"),
    [
        (None, 0),  # not a dict: coverage unknown, so the precheck runs the agent
        ("complete", 0),  # not a dict: coverage unknown
        ({"complete": True}, 1),  # no excluded_rows key
        ({"complete": True, "excluded_rows": None}, 1),
        (
            {"complete": True, "excluded_rows": "transcript:S9"},
            1,
        ),  # a string, not a list
    ],
)
def test_a_malformed_excluded_rows_acts_like_an_empty_set_and_never_raises(
    tmp_path, files, coverage, exit_code
):
    ledger_file, run_file = files
    payload = payload_of(tmp_path, [])
    payload["ask_coverage"] = coverage
    assert relay.excluded_rows(payload) == frozenset()
    assert relay.check(NOW, ledger_file, run_file, sweep_of(payload)) == exit_code


def test_excluded_rows_of_a_payload_without_ask_coverage_is_empty(tmp_path):
    assert relay.excluded_rows(payload_of(tmp_path, [])) == frozenset()


def test_send_relays_each_ask_once_with_the_question_and_options_in_order(
    tmp_path, files
):
    ledger_file, run_file = files
    sent: list[tuple] = []

    def sender(run_id, subject, body):
        sent.append((run_id, subject, body))
        return True, "msg_7"

    ask = an_ask(
        "ask1:S2:tu:toolu_7",
        "Push merge?",
        kind="selection",
        options=[
            {"label": "Yes", "description": "push now"},
            {"label": "No", "description": ""},
        ],
    )
    payload = payload_of(tmp_path, [an_ask(), ask])
    first = relay.send(NOW, ledger_file, run_file, sweep_of(payload), sender)
    second = relay.send(
        NOW + timedelta(minutes=5), ledger_file, run_file, sweep_of(payload), sender
    )
    assert sorted(first["relayed"]) == ["ask1:S1:rec:u-1#0", "ask1:S2:tu:toolu_7"]
    assert (
        second["relayed"] == [] and len(sent) == 2
    )  # a delivered ask is not sent again
    run_id, subject, body = next(s for s in sent if "toolu_7" in s[2])
    assert (run_id, subject) == (RUN, "Ask relay")
    assert body.splitlines()[0] == "[ASK-RELAY] ask1:S2:tu:toolu_7"
    assert (
        body.index("1. Yes - push now") < body.index("2. No") and "Push merge?" in body
    )
    assert first["scan"] == "complete" and first["last_scan_recorded"] is True


def send_summary(files, payload: dict) -> dict:
    ledger_file, run_file = files
    return relay.send(
        NOW, ledger_file, run_file, sweep_of(payload), lambda *a: (True, "m")
    )


def test_send_reports_the_unknown_row_count_of_an_incomplete_scan(tmp_path, files):
    """Issue 1142: a coverage-unknown summary says how many rows made the scan unknown."""
    payload = payload_of(tmp_path, [], unknown=True)
    payload["ask_coverage"] = {
        "complete": False,
        "unknown_rows": ["transcript:a", "transcript:b"],
        "unscanned_sources": [],
    }
    out = send_summary(files, payload)
    assert out["scan"] == "coverage-unknown" and out["unknown_rows"] == 2
    assert {"relayed", "failed", "skipped"} <= set(out)  # the other keys are unchanged


def test_send_has_no_unknown_row_count_for_a_complete_scan(tmp_path, files):
    payload = payload_of(tmp_path, [])
    payload["ask_coverage"] = {
        "complete": True,
        "unknown_rows": [],
        "unscanned_sources": [],
    }
    out = send_summary(files, payload)
    assert out["scan"] == "complete" and "unknown_rows" not in out


def test_send_has_no_unknown_row_count_without_a_usable_ask_coverage(tmp_path, files):
    older = payload_of(
        tmp_path, [], unknown=True
    )  # an older sweep: no ask_coverage key
    out = send_summary(files, older)
    assert out["scan"] == "coverage-unknown" and "unknown_rows" not in out
    malformed = payload_of(tmp_path, [])
    malformed["ask_coverage"] = {"complete": False, "unknown_rows": "none"}
    out = send_summary(files, malformed)
    assert out["scan"] == "coverage-unknown" and "unknown_rows" not in out


def test_a_refused_send_is_reported_and_retried_on_the_next_pass(tmp_path, files):
    ledger_file, run_file = files
    payload = payload_of(tmp_path, [an_ask()])
    bad = relay.send(
        NOW, ledger_file, run_file, sweep_of(payload), lambda *a: (False, None)
    )
    assert [f["ask_id"] for f in bad["failed"]] == ["ask1:S1:rec:u-1#0"]
    good = relay.send(
        NOW, ledger_file, run_file, sweep_of(payload), lambda *a: (True, "m")
    )
    assert good["relayed"] == ["ask1:S1:rec:u-1#0"]


def test_send_with_no_single_run_sends_nothing_and_says_so(tmp_path, files):
    ledger_file, run_file = files
    payload = payload_of(tmp_path, [an_ask()])
    payload["scope"]["runs"] = [RUN, "run_ffffffffffff"]
    out = relay.send(
        NOW, ledger_file, run_file, sweep_of(payload), lambda *a: (True, "m")
    )
    assert (
        out["relayed"] == []
        and out["failed"][0]["reason"] == "no single Run to send to"
    )


def test_a_failed_scan_sends_nothing(files):
    ledger_file, run_file = files
    out = relay.send(
        NOW,
        ledger_file,
        run_file,
        lambda: (None, "sweep exited 2"),
        lambda *a: (True, "m"),
    )
    assert (
        out["scan"] == "failed"
        and out["reason"] == "sweep exited 2"
        and out["relayed"] == []
    )


def test_orca_send_builds_the_run_escalation_and_reads_the_receipt(monkeypatch):
    seen = {}

    def runner(args):
        seen["args"] = args
        return 0, json.dumps({"ok": True, "result": {"id": "msg_9"}})

    monkeypatch.setattr(relay, "orca_runner", runner)
    assert relay.orca_send(RUN, "Ask relay", "body") == (True, "msg_9")
    args = seen["args"]
    assert args[:2] == ["orchestration", "send"]
    assert args[args.index("--to") + 1] == f"run:{RUN}"
    # not "escalation": Orca refuses that type from a sender that is no active Dispatch
    assert args[args.index("--type") + 1] == "status"
    monkeypatch.setattr(relay, "orca_runner", lambda a: (1, ""))
    assert relay.orca_send(RUN, "s", "b") == (False, None)


# --- the installer (the safety net) -----------------------------------------------------


class FakeOrca:
    """An Orca whose automation list a test can change between calls."""

    def __init__(self, rows):
        self.rows = rows
        self.calls: list[list[str]] = []

    def __call__(self, args):
        self.calls.append(args)
        if args[:2] == ["automations", "list"]:
            return 0, json.dumps(
                {"ok": True, "result": {"automations": list(self.rows)}}
            )
        if args[:2] == ["automations", "create"]:
            self.rows.append({"name": args[args.index("--name") + 1], "enabled": True})
            return 0, json.dumps({"ok": True, "result": {}})
        return 1, ""

    def creates(self):
        return [c for c in self.calls if c[:2] == ["automations", "create"]]


def test_install_creates_the_job_once_and_is_a_no_op_when_it_exists():
    orca = FakeOrca([])
    assert net.install_net(orca, "path:/x/coordinator") == {"status": "created"}
    assert net.install_net(orca, "path:/x/coordinator") == {
        "status": "exists",
        "enabled": True,
    }
    argv = orca.creates()[0]
    assert len(orca.creates()) == 1
    assert argv[argv.index("--name") + 1] == net.NET_NAME
    assert argv[argv.index("--trigger") + 1] == "*/5 * * * *"
    assert argv[argv.index("--precheck") + 1] == "superclaude asks relay --check"
    assert argv[argv.index("--workspace") + 1] == "path:/x/coordinator"
    assert "--fresh-session" in argv and "--enabled" in argv and argv[-1] == "--json"
    assert "opus" not in " ".join(argv)


def test_a_deleted_job_is_defined_again_for_the_next_run():
    """Simulated lapse: the job disappears from Orca; the installer defines a new one (M2)."""
    orca = FakeOrca([])
    net.install_net(orca, "path:/x")
    orca.rows.clear()  # the job was deleted, or Orca lost it
    assert net.install_net(orca, "path:/x") == {"status": "created"}
    assert len(orca.creates()) == 2
    assert net.find_net(net.list_automations(orca)) is not None


def test_dry_run_creates_nothing_and_a_failed_list_never_creates():
    orca = FakeOrca([])
    out = net.install_net(orca, "path:/x", dry_run=True)
    assert out["status"] == "would-create" and orca.creates() == []
    assert net.install_net(lambda a: (1, "not json"), "path:/x")["status"] == "failed"


def test_a_disabled_job_is_reported_not_switched_on():
    orca = FakeOrca([{"name": net.NET_NAME, "enabled": False}])
    assert net.install_net(orca, "path:/x") == {"status": "exists", "enabled": False}
    assert orca.creates() == []


def test_net_status_reports_a_missing_job_and_a_lapsed_scan():
    status = net.net_status(FakeOrca([]), NOW - timedelta(minutes=20), NOW)
    assert (status["installed"], status["lapsed"]) == (False, True)
    ok = net.net_status(
        FakeOrca([{"name": net.NET_NAME, "enabled": True}]),
        NOW - timedelta(minutes=3),
        NOW,
    )
    assert (ok["installed"], ok["enabled"], ok["lapsed"]) == (True, True, False)
    never = net.net_status(FakeOrca([{"name": net.NET_NAME}]), None, NOW)
    assert never["lapsed"] is None and never["last_scan_at"] is None


# --- the run ledger holds the time of the last complete scan -------------------------------


def test_record_scan_writes_into_the_run_ledger_and_a_rebuild_keeps_it(files):
    _, run_file = files
    assert run_ledger.record_scan(run_file, NOW) is True
    data = run_ledger.read_ledger(run_file)
    assert data["last_scan_at"] == "2026-11-08T12:00:00Z"
    assert (
        data["generated_at"] == "2026-11-08T11:00:00Z"
    )  # the rebuild time is untouched
    rebuilt = {
        "version": 1,
        "generated_at": "2026-11-08T12:30:00Z",
        "runs": [],
        "counts": {},
    }
    merged = run_ledger.merge_hook_entries(rebuilt, data, NOW)
    assert merged["last_scan_at"] == "2026-11-08T12:00:00Z"
    assert "last_scan_at" not in run_ledger.merge_hook_entries(rebuilt, None, NOW)


def test_record_scan_never_creates_a_ledger_and_last_scan_never_raises(tmp_path):
    missing = tmp_path / "none" / "run-ledger.json"
    assert run_ledger.record_scan(missing, NOW) is False
    assert not missing.exists()
    assert run_ledger.last_scan(missing) is None
    bad = tmp_path / "bad.json"
    bad.write_text(
        json.dumps({"version": 1, "generated_at": "x", "runs": [], "last_scan_at": 5})
    )
    assert run_ledger.last_scan(bad) is None


def test_the_ask_ledger_takes_its_own_lock_not_the_run_ledgers(files):
    ledger_file, run_file = files
    store.observe(ledger_file, [an_ask()], NOW, True)
    assert (ledger_file.parent / store.LOCK_NAME).exists()
    assert not (ledger_file.parent / run_ledger.LOCK_NAME).exists()


# --- the command ------------------------------------------------------------------------


def test_the_asks_group_is_registered_and_install_net_dry_run_prints_the_command(
    monkeypatch,
):
    from superclaude.cli.main import main

    assert "asks" in main.commands
    monkeypatch.setattr(commands, "orca_runner", FakeOrca([]))
    result = CliRunner().invoke(
        main, ["asks", "install-net", "--workspace", "path:/x", "--dry-run"]
    )
    assert result.exit_code == 0
    assert json.loads(result.output)["status"] == "would-create"


def test_relay_needs_a_mode():
    from superclaude.cli.main import main

    result = CliRunner().invoke(main, ["asks", "relay"])
    assert result.exit_code == 2 and "--check or --send" in result.output


def test_run_sweep_passes_the_run_id_to_the_sweep(monkeypatch):
    seen = {}

    def fake_run(argv, **kw):
        seen["argv"] = argv
        return type("P", (), {"returncode": 1, "stdout": "", "stderr": "x"})()

    monkeypatch.setattr(relay.subprocess, "run", fake_run)
    relay.run_sweep("run_abcdef123456")
    assert seen["argv"][-2:] == ["--run", "run_abcdef123456"]
    relay.run_sweep()
    assert "--run" not in seen["argv"]


def test_run_sweep_puts_no_window_flag_in_the_command_so_the_default_6h_applies(
    monkeypatch,
):
    # The ask net's sweep uses ``commands.DEFAULT_WINDOW`` (6 h); the contract sentence says so (F11).
    seen = {}

    def fake_run(argv, **kw):
        seen["argv"] = argv
        return type("P", (), {"returncode": 1, "stdout": "", "stderr": "x"})()

    monkeypatch.setattr(relay.subprocess, "run", fake_run)
    relay.run_sweep("run_abcdef123456")
    relay.run_sweep()
    assert not any(a.startswith("--window") for a in seen["argv"])


def test_run_sweep_reads_the_asks_of_the_real_sweep_json_with_row_detail(monkeypatch):
    # Issue 706: stand-in sweep process whose stdout is the JSON the changed ``to_json`` writes.
    from superclaude.cli.sweep import report
    from superclaude.cli.sweep.models import (
        CLASSES,
        AskEvidence,
        Classification,
        ClassifiedRow,
        OrcaObservation,
        SafeToClose,
        SessionRow,
        SweepContext,
        SweepResult,
        WorktreeState,
    )

    ctx = SweepContext(
        now=NOW, window=timedelta(hours=6), window_start=NOW - timedelta(hours=6),
        root=Path(ROOT), runs=(RUN,),
    )  # fmt: skip
    ask = AskEvidence(
        ask_id="ask1:S1:rec:u-1#0", kind="marker", question="Merge PR 12?"
    )
    row = ClassifiedRow(
        row=SessionRow(
            id="D1",
            person_started=None,
            orca=OrcaObservation(dispatch="D1", run=RUN, worktree_path=ROOT),
            contract=None,
            transcript_path=None,
            transcript_readable=True,
            last_activity=None,
            gate_policy=None,
            row_id="orca:D1",
            asks=(ask,),
        ),  # fmt: skip
        classification=Classification(
            "waiting on a person", "a", "terminal_ask", "an ask"
        ),
        policy=None,
        safe=SafeToClose("could not determine", "could not determine", "not observed"),
    )
    counts = {name: 0 for name in CLASSES}
    counts["waiting on a person"] = 1
    worktree = WorktreeState(
        path=ROOT, status_read=True, uncommitted=False, unpushed=False,
        dev_tasks_unsaved=False, changed_paths=(), packages=(), shared_package_ids=(),
        frozen=None, branch="ironbelly/issue-980", origin_repo="ironbellyorg/ironclaude",
    )  # fmt: skip
    result = SweepResult(
        rows=(row,), worktrees=(worktree,), waiting_a=("orca:D1",), waiting_b=(),
        summary={"counts": counts, "bound_reached": 0, "visible": 1, "historical": 0,
                 "total": 1, "total_is_lower_bound": True},
        context=ctx, sources=(), orca_available=True, orca_binary="orca", orca_version=None,
        truncated=False, collected_start=NOW, collected_end=NOW,
    )  # fmt: skip
    stdout = json.dumps(report.to_json(result, ctx, "/r.md"))

    def fake_run(argv, **kw):
        return type("P", (), {"returncode": 0, "stdout": stdout, "stderr": ""})()

    monkeypatch.setattr(relay.subprocess, "run", fake_run)
    payload, reason = relay.run_sweep(RUN)
    assert reason == ""
    assert [a["ask_id"] for a in payload["asks"]] == ["ask1:S1:rec:u-1#0"]
    detail = payload["rows"][0]["detail"]
    assert detail["links"]["issue"]["number"] == 980
    assert detail["links"]["issue"]["url"].endswith(
        "/ironbellyorg/ironclaude/issues/980"
    )


def test_a_scan_of_one_run_never_closes_another_runs_ask(tmp_path):
    ledger_file = tmp_path / "asks.json"
    other = an_ask("ask1:O:tu:t", row_id="orca:term_9", project_key=None)
    store.observe(
        ledger_file, [other], NOW, coverage_complete=True, run_id="run_aaaaaaaaaaaa"
    )
    # a later complete scan of ANOTHER Run does not list it: it was never in that scan
    got = store.observe(ledger_file, [], NOW, coverage_complete=True, run_id=RUN)
    assert got["resolved"] == []
    assert (
        store.read_store(ledger_file)["asks"]["ask1:O:tu:t"]["resolution"] == "pending"
    )
    # the scan of its own Run that no longer lists it does close it
    got = store.observe(
        ledger_file, [], NOW, coverage_complete=True, run_id="run_aaaaaaaaaaaa"
    )
    assert got["resolved"] == ["ask1:O:tu:t"]


def test_another_runs_backlog_is_neither_sent_nor_a_reason_to_run(tmp_path, files):
    ledger_file, run_ledger_file = files
    other = an_ask("ask1:O:rec:u#0", project_key=OWN_KEY)
    store.observe(
        ledger_file, [other], NOW, coverage_complete=True, run_id="run_aaaaaaaaaaaa"
    )
    assert store.pending_relays(ledger_file, NOW, RUN) == []
    assert [
        r["ask_id"] for r in store.pending_relays(ledger_file, NOW, "run_aaaaaaaaaaaa")
    ] == ["ask1:O:rec:u#0"]
    payload = payload_of(tmp_path, [])  # this Run's scan sees no asks
    sent = []
    summary = relay.send(
        NOW,
        ledger_file,
        run_ledger_file,
        lambda: (payload, ""),
        lambda *a: sent.append(a) or (True, "m"),
    )
    assert sent == [] and summary["relayed"] == []
    assert relay.check(NOW, ledger_file, run_ledger_file, lambda: (payload, "")) == 1


# --- issue 1324 item (c): a payload without a usable scope.root is unknown coverage -------------


@pytest.mark.parametrize(
    "scope",
    [
        {"runs": [RUN]},  # no root
        {"runs": [RUN], "root": ""},  # empty root
        {"runs": [RUN], "root": 5},  # root that is not a string
        ["x"],  # scope that is not a dict
        "x",
    ],
    ids=["no-root", "empty-root", "non-str-root", "list-scope", "str-scope"],
)
def test_a_payload_without_a_usable_scope_root_is_unknown_coverage(
    tmp_path, files, scope
):
    ledger_file, run_file = files
    payload = payload_of(tmp_path, [])
    payload["ask_coverage"] = {
        "complete": True,
        "unknown_rows": [],
        "excluded_rows": [],
        "unscanned_sources": [],
    }
    payload["scope"] = scope
    assert relay.coverage_unknown(payload) is True
    relay.single_run(payload)  # a scope that is not a dict never raises here
    store.observe(ledger_file, [an_ask()], NOW, True, run_id=RUN)
    # check fails open, records no scan time and closes nothing
    assert relay.check(NOW, ledger_file, run_file, sweep_of(payload)) == 0
    assert run_ledger.last_scan(run_file) is None
    row = store.read_store(ledger_file)["asks"]["ask1:S1:rec:u-1#0"]
    assert row["resolution"] == "pending"
    # send on the same payload reports unknown coverage and raises nothing
    summary = relay.send(
        NOW, ledger_file, run_file, sweep_of(payload), lambda *a: (True, "m")
    )
    assert summary["scan"] == "coverage-unknown"
    assert "last_scan_recorded" not in summary
    assert run_ledger.last_scan(run_file) is None


# --- issue 1324 item (a): a scan closes only the rows it could have seen ------------------------

KEY_A, KEY_B, KEY_C = "-key-a", "-key-b", "-key-c"
ASK_A = "ask1:A:rec:u#0"


def row_of(ledger_file, ask_id=ASK_A) -> dict:
    return store.read_store(ledger_file)["asks"][ask_id]


def test_a_scan_closes_only_rows_whose_project_key_it_could_see(tmp_path):
    ledger_file = tmp_path / "asks.json"
    ask = an_ask(ASK_A, project_key=KEY_A)
    store.observe(
        ledger_file, [ask], NOW, True, run_id=RUN, scanned_keys=frozenset({KEY_A})
    )
    assert row_of(ledger_file)["project_key"] == KEY_A
    # a complete scan of another checkout (keys without KEY_A) that does not list the ask
    got = store.observe(
        ledger_file, [], NOW, True, run_id=RUN, scanned_keys=frozenset({KEY_B})
    )
    assert got["resolved"] == [] and row_of(ledger_file)["resolution"] == "pending"
    # a complete scan that could see KEY_A and does not list the ask closes it
    got = store.observe(
        ledger_file, [], NOW, True, run_id=RUN, scanned_keys=frozenset({KEY_A, KEY_C})
    )
    assert got["resolved"] == [ASK_A]


def test_rows_without_a_project_key_keep_closing_and_gain_a_key_when_seen_again(
    tmp_path,
):
    ledger_file = tmp_path / "asks.json"
    worker = an_ask("ask1:W:tu:t", row_id="orca:term_1", project_key=None)
    legacy = an_ask("ask1:L:rec:u#0", project_key=KEY_A)
    store.observe(ledger_file, [worker, legacy], NOW, True, run_id=RUN)
    data = store.read_store(ledger_file)
    data["asks"]["ask1:L:rec:u#0"].pop("project_key")  # a row stored before item (a)
    ledger_file.write_text(json.dumps(data))
    # neither row names a key, so a scan of any checkout closes them as before
    got = store.observe(
        ledger_file, [], NOW, True, run_id=RUN, scanned_keys=frozenset({KEY_B})
    )
    assert sorted(got["resolved"]) == ["ask1:L:rec:u#0", "ask1:W:tu:t"]
    # a legacy row seen again gains its key
    store.observe(ledger_file, [legacy], NOW, True, run_id=RUN)
    assert row_of(ledger_file, "ask1:L:rec:u#0")["project_key"] == KEY_A


def test_a_relay_from_another_checkout_cannot_close_this_roots_transcript_ask(
    tmp_path, files
):
    ledger_file, run_file = files
    root_a = tmp_path / "worktrees" / "IronClaude" / "issue-1"
    root_b = tmp_path / "main" / "IronClaude"
    root_a.mkdir(parents=True)
    root_b.mkdir(parents=True)
    ask = an_ask(ASK_A, project_key=relay._project_key(str(root_a)))

    def payload_for(root, asks):
        payload = payload_of(tmp_path, asks)
        payload["scope"]["root"] = str(root)
        return payload

    assert (
        relay.check(NOW, ledger_file, run_file, sweep_of(payload_for(root_a, [ask])))
        == 0
    )
    # checkout B resolves to the same Run, and its complete scan does not list the ask
    assert (
        relay.check(NOW, ledger_file, run_file, sweep_of(payload_for(root_b, []))) == 0
    )
    assert row_of(ledger_file)["resolution"] == "pending"
    # checkout A's own complete scan that no longer lists the ask closes it
    assert (
        relay.check(NOW, ledger_file, run_file, sweep_of(payload_for(root_a, []))) == 1
    )
    assert row_of(ledger_file)["resolution"] == "reply_observed"


# --- issue 1324 item (d): check stamps last_scan_at only when no send follows --------------------


def test_check_with_a_pending_ask_records_no_scan_time_and_send_then_records_it(
    tmp_path, files
):
    ledger_file, run_file = files
    payload = payload_of(tmp_path, [an_ask()])
    # a complete scan with one unrelayed ask: check exits 0 and must not claim a healthy net
    assert relay.check(NOW, ledger_file, run_file, sweep_of(payload)) == 0
    assert run_ledger.last_scan(run_file) is None
    # the send pass that follows records the time after its own complete scan
    summary = relay.send(
        NOW, ledger_file, run_file, sweep_of(payload), lambda *a: (True, "m")
    )
    assert summary["last_scan_recorded"] is True
    assert run_ledger.last_scan(run_file) == NOW
