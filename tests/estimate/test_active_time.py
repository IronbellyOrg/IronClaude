import json
import time
from decimal import Decimal
from pathlib import Path

from superclaude.cli.estimate import active_time as at
from superclaude.cli.estimate import adapters

REPO_ROOT = Path(__file__).resolve().parents[2]
POLICY = json.loads((REPO_ROOT / ".dev" / "estimation" / "policy.json").read_text())
KEY = "ironbellyorg/ironclaude#1"
THRESHOLDS = POLICY["idle_thresholds_seconds"]["illustration"]  # 300, 900, 1800
B = POLICY["interruption_bound_seconds"]["illustration"]  # 7200


def t(hms, day="2026-01-01"):
    return f"{day}T{hms}Z"


def iv(start, end, session="s1", prev="user", nxt="assistant"):
    return adapters.make_interval(
        "transcript",
        KEY,
        t(start),
        t(end),
        session,
        "main",
        prev,
        nxt,
        session,
        session,
    )


def rec(
    start="10:00:00", end="10:15:00", kind="claim_comment", claim="10:00:00", flags=()
):
    return {
        "start_at": t(start),
        "start_kind": kind,
        "claim_created_at": t(claim),
        "end_at": t(end) if end else None,
        "quality_flags": list(flags),
        "elapsed_hours": None,
    }


def run(record, intervals):
    return at.apply(record, intervals, POLICY)


def sec(entries, field):
    return {
        e["idle_seconds"]: (None if e[field] is None else at.to_seconds(e[field]))
        for e in entries
    }


def test_two_overlapping_sessions_give_the_union_as_active_time_and_the_sum_as_agent_hours():
    r = run(rec(), [iv("10:00:00", "10:10:00", "A"), iv("10:05:00", "10:15:00", "B")])
    assert r["active_coverage"] == "complete"
    by = {e["idle_seconds"]: e for e in r["active_hours_by_threshold"]}
    assert (
        at.to_seconds(by[900]["union_hours"]) == 900
    )  # events 0, 300, 600, 900: three gaps of 300
    assert (
        at.to_seconds(by[900]["summed_hours"]) == 1200
    )  # 600 + 600, the overlap counted twice
    assert by[900]["union_hours"] == Decimal("0.250000") and by[900][
        "summed_hours"
    ] == Decimal("0.333333")


def test_a_gap_longer_than_t_adds_exactly_t_and_a_gap_equal_to_t_adds_t():
    long = run(rec(end="10:33:20"), [iv("10:00:00", "10:33:20")])  # one gap of 2000 s
    assert sec(long["active_hours_by_threshold"], "union_hours") == {
        300: 300,
        900: 900,
        1800: 1800,
    }
    equal = run(
        rec(end="10:15:00"), [iv("10:00:00", "10:15:00")]
    )  # one gap of exactly 900 s
    assert sec(equal["active_hours_by_threshold"], "union_hours")[900] == 900
    assert sec(equal["active_hours_by_threshold"], "union_hours")[300] == 300


def test_thresholds_in_the_record_equal_the_policy_list():
    for r in (
        run(rec(), [iv("10:00:00", "10:15:00")]),
        run(rec(), []),
        run(rec(end=None), []),
    ):
        for field in (
            "active_hours_by_threshold",
            "human_wait_hours_by_threshold",
            "interruption_hours_by_threshold",
            "downtime_hours_by_threshold",
            "other_idle_hours_by_threshold",
        ):
            assert [e["idle_seconds"] for e in r[field]] == THRESHOLDS


def test_partial_coverage_keeps_every_authoritative_value_null():
    r = run(
        rec(start="09:00:00", end="12:00:00", claim="09:00:00"),
        [iv("10:00:00", "10:05:00")],
    )
    assert r["active_coverage"] == "partial"
    assert all(
        e["union_hours"] is None and e["summed_hours"] is None
        for e in r["active_hours_by_threshold"]
    )
    for field in ("human_wait", "interruption", "downtime", "other_idle"):
        assert all(e["hours"] is None for e in r[f"{field}_hours_by_threshold"])
    assert r["event_span_hours"] is None


def test_coverage_needs_the_events_within_one_threshold_of_both_ends():
    ok = run(
        rec(start="10:00:00", end="10:20:00"), [iv("10:04:00", "10:15:00")]
    )  # 240 s and 300 s from the ends
    assert ok["active_coverage"] == "complete"
    late_start = run(
        rec(start="10:00:00", end="10:20:00"), [iv("10:05:01", "10:15:00")]
    )  # 301 s after the start
    assert late_start["active_coverage"] == "partial"
    early_end = run(
        rec(start="10:00:00", end="10:20:00"), [iv("10:04:00", "10:14:59")]
    )  # 301 s before the end
    assert early_end["active_coverage"] == "partial"


def test_a_record_with_no_sessions_is_unavailable_and_no_value_is_substituted():
    r = run(rec(), [])
    assert r["active_coverage"] == "unavailable" and r["event_span_hours"] is None
    assert all(e["union_hours"] is None for e in r["active_hours_by_threshold"])
    assert r["elapsed_hours"] == Decimal(
        "0.250000"
    )  # elapsed time is its own field, not an active figure


def test_an_unknown_end_is_unavailable_and_elapsed_is_null():
    r = run(rec(end=None), [iv("10:00:00", "10:15:00")])
    assert r["active_coverage"] == "unavailable" and r["elapsed_hours"] is None


def test_a_first_transcript_event_before_the_claim_becomes_the_start():
    r = run(
        rec(start="10:00:00", claim="10:00:00", end="12:00:00"),
        [iv("09:00:00", "09:05:00"), iv("11:55:00", "12:00:00")],
    )
    assert (
        r["start_at"] == t("09:00:00")
        and r["start_kind"] == "first_attributed_transcript_event"
    )
    assert r["elapsed_hours"] == Decimal("3.000000")
    assert {"pre-claim", "start=transcript"} <= set(r["quality_flags"])


def test_a_transcript_event_after_the_provisional_start_does_not_move_it_and_a_tie_keeps_the_listed_first():
    r = run(
        rec(), [iv("10:00:00", "10:15:00")]
    )  # the transcript starts exactly at the claim
    assert r["start_kind"] == "claim_comment" and "pre-claim" not in r["quality_flags"]
    later = run(rec(), [iv("10:02:00", "10:15:00")])
    assert later["start_at"] == t("10:00:00") and later["start_kind"] == "claim_comment"


def test_no_transcript_and_a_first_commit_before_the_claim_gives_start_first_commit():
    r = run(
        rec(
            start="09:00:00",
            kind="first_commit_of_linked_pull_request",
            claim="10:00:00",
            end="11:00:00",
        ),
        [],
    )
    assert r["start_kind"] == "first_commit_of_linked_pull_request"
    assert {"pre-claim", "start=first-commit"} <= set(r["quality_flags"])
    assert r["active_coverage"] == "unavailable"


def test_stale_start_flags_are_recomputed():
    r = run(
        rec(flags=["pre-claim", "start=first-commit", "close-only"]),
        [iv("10:00:00", "10:15:00")],
    )
    assert r["quality_flags"] == ["close-only"]


# ---- overhead buckets ----


def buckets(record):
    return {b: sec(record[f"{b}_hours_by_threshold"], "hours") for b in at.BUCKETS}


def test_a_gap_in_another_session_goes_to_downtime():
    r = run(
        rec(end="12:01:00"),
        [iv("10:00:00", "10:01:00", "s1"), iv("12:00:00", "12:01:00", "s2")],
    )
    assert r["active_coverage"] == "complete"
    b = buckets(r)
    assert (
        b["downtime"][300] == 7140 - 300
        and b["human_wait"][300] == b["interruption"][300] == 0
    )


def test_a_gap_longer_than_the_bound_goes_to_interruption():
    r = run(
        rec(end="13:01:00"),
        [iv("10:00:00", "10:01:00", nxt="assistant"), iv("13:00:00", "13:01:00")],
    )
    gap = 3 * 3600 - 60
    assert (
        gap > B
        and buckets(r)["interruption"][900] == gap - 900
        and buckets(r)["human_wait"][900] == 0
    )


def test_an_assistant_event_followed_by_a_user_event_within_the_bound_is_human_wait():
    r = run(
        rec(end="10:21:00"),
        [
            iv("10:00:00", "10:01:00", prev="user", nxt="assistant"),
            iv("10:01:00", "10:21:00", prev="assistant", nxt="user"),
        ],
    )
    b = buckets(r)
    assert b["human_wait"] == {300: 1200 - 300, 900: 1200 - 900, 1800: 0}
    assert b["other_idle"][300] == 0 and b["downtime"][300] == 0


def test_any_other_excess_goes_to_other_idle():
    r = run(
        rec(end="10:21:00"),
        [
            iv("10:00:00", "10:01:00", prev="assistant", nxt="user"),
            iv("10:01:00", "10:21:00", prev="user", nxt="assistant"),
        ],
    )
    assert (
        buckets(r)["other_idle"][300] == 1200 - 300
        and buckets(r)["human_wait"][300] == 0
    )


def test_a_gap_of_at_most_t_adds_nothing_to_any_bucket():
    r = run(
        rec(end="10:15:00"), [iv("10:00:00", "10:15:00", prev="assistant", nxt="user")]
    )
    assert all(
        buckets(r)[b][900] == 0 for b in at.BUCKETS
    )  # the gap is exactly 900 s at T = 900
    assert buckets(r)["human_wait"][300] == 600


def fixture_with_everything():
    return rec(start="10:00:00", end="16:30:00", claim="10:00:00"), [
        iv("10:00:00", "10:01:00", "s1", "user", "assistant"),
        iv("10:01:00", "10:25:41", "s1", "assistant", "user"),  # a human wait
        iv("10:25:41", "10:26:00", "s1", "user", "assistant"),
        iv(
            "11:00:07", "11:03:33", "s2", "user", "assistant"
        ),  # another session: downtime in between
        iv(
            "14:00:00", "14:00:29", "s2", "user", "assistant"
        ),  # a long gap: an interruption
        iv("16:29:31", "16:30:00", "s2", "user", "assistant"),
    ]


def test_event_span_equals_active_plus_the_four_buckets_in_whole_seconds_at_each_threshold():
    record, intervals = fixture_with_everything()
    r = run(record, intervals)
    assert r["active_coverage"] == "complete"
    span = at.to_seconds(r["event_span_hours"])
    assert span == 6 * 3600 + 30 * 60
    for i, cap in enumerate(THRESHOLDS):
        total = at.to_seconds(r["active_hours_by_threshold"][i]["union_hours"]) + sum(
            at.to_seconds(r[f"{b}_hours_by_threshold"][i]["hours"]) for b in at.BUCKETS
        )
        assert total == span, cap


def test_the_identity_is_not_checked_in_rounded_hours_because_that_can_fail_on_correct_data():
    # three fields of 1000 s each print as 0.277778 h; their hour sum 0.833334 differs from 3000 s = 0.833333 h
    parts = [at.hours(1000)] * 3
    assert sum(parts) != at.hours(3000)
    assert sum(at.to_seconds(p) for p in parts) == at.to_seconds(at.hours(3000)) == 3000


def test_partial_and_unavailable_records_have_null_event_span_and_buckets():
    for r in (
        run(
            rec(start="09:00:00", end="12:00:00", claim="09:00:00"),
            [iv("10:00:00", "10:05:00")],
        ),
        run(rec(), []),
    ):
        assert r["event_span_hours"] is None
        for b in at.BUCKETS:
            assert all(e["hours"] is None for e in r[f"{b}_hours_by_threshold"])


def test_an_interval_straddling_the_window_edge_is_not_counted_in_summed_hours():
    r = run(
        rec(start="10:00:00", end="10:20:00"),
        [iv("10:00:00", "10:10:00"), iv("10:19:00", "10:25:00")],
    )
    by = {e["idle_seconds"]: e for e in r["active_hours_by_threshold"]}
    assert r["active_coverage"] == "complete"
    assert (
        at.to_seconds(by[1800]["summed_hours"]) == 600
    )  # only the first interval lies inside the window
    assert (
        at.to_seconds(by[1800]["union_hours"]) == 600 + 540
    )  # events at 10:00, 10:10 and 10:19


def test_load_intervals_groups_the_file_by_issue(tmp_path):
    path = tmp_path / "i.jsonl"
    other = dict(iv("10:00:00", "10:01:00"), issue_key="x/y#2")
    path.write_text(
        "\n".join(json.dumps(i) for i in (iv("10:00:00", "10:01:00"), other)) + "\n"
    )
    grouped = at.load_intervals(path)
    assert sorted(grouped) == [KEY, "x/y#2"] and len(grouped[KEY]) == 1


def test_two_events_of_one_second_keep_their_real_order():
    """C-0417: a tool result and the closing reply of one second, then a long wait."""
    intervals = [
        iv("10:00:00.200", "10:00:00.800", prev="user", nxt="assistant"),
        iv("10:00:00.800", "10:10:00", prev="assistant", nxt="user"),
    ]
    b = buckets(run(rec(end="10:10:00"), intervals))
    assert b["human_wait"][300] == 300 and b["other_idle"][300] == 0


def test_identical_times_order_the_same_way_with_a_missing_field():
    rows = [iv("10:00:00", "10:00:00", None, None, "user"), iv("10:00:00", "10:00:00")]
    assert at.event_stream(rows, 0, 2**40) == at.event_stream(rows[::-1], 0, 2**40)


def test_a_timestamp_without_a_zone_is_utc_on_every_machine(monkeypatch):
    seen = set()
    for zone in ("UTC", "Asia/Tokyo"):
        monkeypatch.setenv("TZ", zone)
        time.tzset()
        seen.add(adapters.seconds("2026-01-01T10:00:00"))
    monkeypatch.undo()
    time.tzset()
    assert seen == {adapters.seconds("2026-01-01T10:00:00Z")}
