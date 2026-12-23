"""An ask that comes back after a reply was seen is relayed once more (issue 1623, Task 3).

Only a row closed as ``reply_observed`` is reopened; a ``coverage_excluded`` row keeps its delivery.
A new row also stores the scan ask's ``multi_select`` flag as a bool.
"""

from __future__ import annotations

from datetime import datetime, timedelta, timezone

import pytest

from superclaude.cli.asks import relay, store
from superclaude.cli.engine.allowlist import check
from tests.engine.test_allowlist_asks import SEND, send_args

NOW = datetime(2026, 12, 22, 12, 0, tzinfo=timezone.utc)
RUN = "run_0123456789ab"
ASK = "ask1:S1:rec:u-1#0"
SESSION_ROW = "transcript:S1"


def an_ask(**kw) -> dict:
    base = {
        "ask_id": ASK,
        "kind": "marker",
        "row_id": SESSION_ROW,
        "question": "Merge PR 12?",
        "options": [],
        "project_key": "-home-w-worktrees-IronClaude-issue-1623",
    }
    base.update(kw)
    return base


@pytest.fixture
def ledger(tmp_path):
    return tmp_path / "asks.json"


def row_of(ledger) -> dict:
    return store.read_store(ledger)["asks"][ASK]


def deliver(ledger, when, ok=True):
    assert store.begin_relay(ledger, ASK, when)
    store.finish_relay(ledger, ASK, when, ok, "msg_1" if ok else None)


def close_as_reply(ledger, when):
    out = store.observe(ledger, [], when, True, run_id=RUN)
    assert out["resolved"] == [ASK]


def test_a_delivered_ask_that_comes_back_after_a_reply_is_marked_and_relayed_again(
    ledger,
):
    store.observe(ledger, [an_ask()], NOW, True, run_id=RUN)
    deliver(ledger, NOW)
    assert "re_relay" not in row_of(ledger)
    close_as_reply(ledger, NOW + timedelta(minutes=1))
    assert row_of(ledger)["resolution"] == "reply_observed"
    assert store.pending_relays(ledger, NOW, RUN) == []

    again = NOW + timedelta(minutes=2)
    store.observe(ledger, [an_ask()], again, True, run_id=RUN)
    row = row_of(ledger)
    assert (row["resolution"], row["delivery"], row["re_relay"]) == (
        "pending",
        "open",
        True,
    )
    assert "conflict" not in row
    assert [r["ask_id"] for r in store.pending_relays(ledger, again, RUN)] == [ASK]
    assert "Asked again: this ask left the sweep and came back" in relay.format_body(
        row
    )

    deliver(ledger, again)  # a successful send clears the mark
    row = row_of(ledger)
    assert "re_relay" not in row and row["delivery"] == "delivered"
    assert store.pending_relays(ledger, again, RUN) == []
    assert "Asked again" not in relay.format_body(row)


def test_a_failed_re_send_keeps_the_mark_so_the_next_pass_still_says_asked_again(
    ledger,
):
    store.observe(ledger, [an_ask()], NOW, True, run_id=RUN)
    deliver(ledger, NOW)
    close_as_reply(ledger, NOW + timedelta(minutes=1))
    again = NOW + timedelta(minutes=2)
    store.observe(ledger, [an_ask()], again, True, run_id=RUN)
    deliver(ledger, again, ok=False)
    row = row_of(ledger)
    assert row["delivery"] == "uncertain" and row["re_relay"] is True


def test_a_row_that_was_never_closed_is_not_marked(ledger):
    store.observe(ledger, [an_ask()], NOW, True, run_id=RUN)
    deliver(ledger, NOW)
    store.observe(ledger, [an_ask()], NOW + timedelta(minutes=1), True, run_id=RUN)
    row = row_of(ledger)
    assert "re_relay" not in row and row["delivery"] == "delivered"


def test_a_coverage_excluded_row_keeps_its_delivery_and_is_not_relayed_again(ledger):
    store.observe(ledger, [an_ask()], NOW, True, run_id=RUN)
    deliver(ledger, NOW)
    out = store.observe(
        ledger,
        [],
        NOW + timedelta(minutes=1),
        True,
        run_id=RUN,
        excluded=frozenset({SESSION_ROW}),
    )
    assert out["excluded"] == [ASK] and out["resolved"] == []
    assert row_of(ledger)["resolution"] == "coverage_excluded"

    again = NOW + timedelta(minutes=2)
    store.observe(ledger, [an_ask()], again, True, run_id=RUN)
    row = row_of(ledger)
    assert (row["resolution"], row["delivery"]) == ("pending", "delivered")
    assert "re_relay" not in row
    assert store.pending_relays(ledger, again, RUN) == []


@pytest.mark.parametrize(
    "flag, expected", [(False, False), (True, True), (1, True), (None, False)]
)
def test_a_new_row_stores_the_scan_asks_multi_select_as_a_bool(ledger, flag, expected):
    store.observe(ledger, [an_ask(multi_select=flag)], NOW, True, run_id=RUN)
    assert row_of(ledger)["multi_select"] is expected


def test_a_hand_made_ask_without_the_flag_keeps_the_old_key_set(ledger):
    store.observe(ledger, [an_ask()], NOW, True, run_id=RUN)
    assert "multi_select" not in row_of(ledger)


def test_a_changed_multi_select_flag_never_sets_the_conflict_flag(ledger):
    store.observe(ledger, [an_ask()], NOW, True, run_id=RUN)
    store.observe(
        ledger,
        [an_ask(multi_select=True)],
        NOW + timedelta(minutes=1),
        True,
        run_id=RUN,
    )
    assert "conflict" not in row_of(ledger)
    assert store.payload_hash(an_ask()) == store.payload_hash(an_ask(multi_select=True))


def test_a_row_without_re_relay_gives_the_body_it_always_gave(ledger):
    store.observe(ledger, [an_ask()], NOW, True, run_id=RUN)
    row = row_of(ledger)
    expected = "\n".join(
        [
            f"[ASK-RELAY] {ASK}",
            f"Kind: marker  Handle: {SESSION_ROW}  First seen: {row['first_seen']}",
            "",
            "Merge PR 12?",
        ]
    )
    assert relay.format_body(row) == expected
    again = relay.format_body({**row, "re_relay": True})
    assert again == expected + "\nAsked again: this ask left the sweep and came back"


def test_the_send_policy_accepts_the_body_of_a_re_relayed_ask(ledger):
    store.observe(ledger, [an_ask()], NOW, True, run_id=RUN)
    body = relay.format_body({**row_of(ledger), "re_relay": True})
    assert "Asked again" in body
    check(SEND, send_args("Ask relay: a question", body))  # the policy needs no change
