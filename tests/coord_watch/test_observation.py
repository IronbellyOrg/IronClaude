"""The watcher's observation layer (issue 1347, Task 6).

The payloads are built by hand, in the shape of ``report.to_json``; ``tests/sweep/test_watch_contract.py``
pins that shape against the real sweep.
"""

from __future__ import annotations

import copy

import pytest

from superclaude.cli.coord_watch import observation
from superclaude.cli.coord_watch.observation import (
    INPUT_UNUSABLE,
    RUN_MISMATCH,
    Observation,
    Unusable,
    diff_fields,
    fold,
    observe,
)
from superclaude.cli.sweep.classify import (
    NOTE_CONTRACT_UNREADABLE,
    NOTE_EXITED_UNREADABLE,
    NOTE_INCONSISTENT,
    NOTE_ORCA_NOT_OBSERVED,
    NOTE_ORIGIN_TRUNCATED,
    NOTE_ORIGIN_UNAVAILABLE,
    NOTE_TRANSCRIPT_UNREADABLE,
)
from superclaude.cli.sweep.models import (
    JSON_SCHEMA_VERSION,
    SHOW_CAP_REASON,
    TIME_BUDGET_REASON,
)

RUN = "run_aaaaaaaaaaaa"
T0 = "2026-12-14T10:00:00Z"


def row(
    row_id, *, rule="running", cls="working", kind=None, notes=(), result=None, **kw
):
    return {
        "row_id": row_id,
        "class": cls,
        "waiting_kind": kind,
        "rule": rule,
        "policy": kw.get("policy"),
        "person_started": kw.get("person_started", False),
        "notes": list(notes),
        "detail": {"dimensions": {"result": result}},
    }


def payload(tmp_path, rows=None, sources=None, runs=(RUN,), window="6h", **extra):
    base = {
        "schema_version": JSON_SCHEMA_VERSION,
        "observed_at": T0,
        "scope": {"runs": list(runs), "root": str(tmp_path)},
        "window": window,
        "sources": [] if sources is None else sources,
        "rows": [row("orca:d1"), row("transcript:s1")] if rows is None else rows,
        "ask_coverage": {"complete": True},
    }
    base.update(extra)
    return base


def source(name, unscanned=None):
    return {
        "name": name,
        "coverage": "read",
        "age_seconds": None,
        "unscanned": unscanned,
    }


def test_a_usable_payload_gives_the_rows_the_run_and_the_window(tmp_path):
    obs = observe(payload(tmp_path), tmp_path)

    assert isinstance(obs, Observation)
    # the Run of the wake is not in the scan: the module looks up the coordinator Run and sets it
    assert (obs.observed_at, obs.run, obs.window, obs.complete) == (T0, "", "6h", True)
    assert sorted(obs.rows) == ["orca:d1", "transcript:s1"]
    assert not any(r.unread for r in obs.rows.values())


def test_a_recorded_window_that_matches_is_accepted(tmp_path):
    assert isinstance(observe(payload(tmp_path), tmp_path, "6h"), Observation)


def mutate(tmp_path, change):
    data = payload(tmp_path)
    change(data)
    return data


UNUSABLE = {
    "not a dict": lambda d: None,
    "unknown schema_version": lambda d: d.update(
        schema_version=JSON_SCHEMA_VERSION + 1
    ),
    "missing schema_version": lambda d: d.pop("schema_version"),
    "empty observed_at": lambda d: d.update(observed_at=""),
    "rows not a list": lambda d: d.update(rows={}),
    "row not a dict": lambda d: d.update(rows=["x"]),
    "row without class": lambda d: d["rows"][0].pop("class"),
    "row notes not a list": lambda d: d["rows"][0].update(notes="x"),
    "row person_started not a bool": lambda d: d["rows"][0].update(
        person_started="yes"
    ),
    "duplicate row_id": lambda d: d["rows"].append(row("orca:d1")),
    "scope root of another checkout": lambda d: d["scope"].update(root="/elsewhere"),
    "missing scope": lambda d: d.pop("scope"),
    "window without a string": lambda d: d.update(window=None),
    "sources not a list": lambda d: d.update(sources={}),
    "runs not a list": lambda d: d["scope"].update(runs="run_aaaaaaaaaaaa"),
}


@pytest.mark.parametrize("name", list(UNUSABLE))
def test_each_failed_check_gives_input_unusable_and_no_rows(tmp_path, name):
    data = payload(tmp_path)
    if name == "not a dict":
        data = ["rows"]
    else:
        UNUSABLE[name](data)

    result = observe(data, tmp_path)

    assert isinstance(result, Unusable)
    assert result.reason == INPUT_UNUSABLE
    assert not hasattr(result, "rows")


def test_a_window_that_differs_from_the_recorded_one_is_unusable(tmp_path):
    result = observe(payload(tmp_path, window="4h"), tmp_path, "6h")

    assert result == Unusable(INPUT_UNUSABLE, "window")


@pytest.mark.parametrize(
    "runs",
    [(), (RUN,), (RUN, "run_bbbbbbbbbbbb"), tuple(f"run_{n:012x}" for n in range(14))],
)
def test_any_number_of_runs_including_none_is_accepted_by_observe(tmp_path, runs):
    """The scan's Runs say nothing about where the wake goes (issue 1347): the count is not checked."""
    result = observe(payload(tmp_path, runs=runs), tmp_path)

    assert isinstance(result, Observation) and result.run == ""


@pytest.mark.parametrize("runs", ["run_aaaaaaaaaaaa", [1], [RUN, None], {"a": 1}, None])
def test_runs_that_are_not_a_list_of_strings_are_still_input_unusable(tmp_path, runs):
    data = payload(tmp_path)
    data["scope"]["runs"] = runs

    assert observe(data, tmp_path) == Unusable(INPUT_UNUSABLE, "runs")


def test_run_mismatch_is_no_longer_a_result_of_observe():
    assert RUN_MISMATCH == "run_mismatch"  # the module still ends a tick with it


# --- the read flag (section 6.3) ---------------------------------------------------------------------


@pytest.mark.parametrize(
    "note",
    [
        NOTE_CONTRACT_UNREADABLE,
        NOTE_TRANSCRIPT_UNREADABLE,
        NOTE_INCONSISTENT,
        NOTE_EXITED_UNREADABLE,
        NOTE_ORCA_NOT_OBSERVED,
        NOTE_ORIGIN_UNAVAILABLE,
        NOTE_ORIGIN_TRUNCATED,
        NOTE_CONTRACT_UNREADABLE + ": extra words after the constant",
    ],
)
def test_a_row_note_that_is_or_starts_with_an_unread_constant_marks_that_row_unread(
    tmp_path, note
):
    rows = [row("orca:d1", notes=[note]), row("orca:d2")]

    obs = observe(payload(tmp_path, rows=rows), tmp_path)

    assert [r.row_id for r in obs.rows.values() if r.unread] == ["orca:d1"]
    assert obs.complete is False


def test_every_origin_note_of_the_classifier_is_in_the_unread_list():
    from superclaude.cli.sweep import classify

    origin = {v for k, v in vars(classify).items() if k.startswith("NOTE_ORIGIN_")}

    assert origin and origin <= set(observation.UNREAD_NOTES)


def test_a_note_that_is_not_an_unread_note_leaves_the_row_read(tmp_path):
    rows = [row("orca:d1", notes=["pane moved to a later session"])]

    obs = observe(payload(tmp_path, rows=rows), tmp_path)

    assert obs.rows["orca:d1"].unread is False and obs.complete is True


def test_one_unscanned_transcript_source_marks_every_transcript_row_unread(tmp_path):
    rows = [row("transcript:s1"), row("transcript:s2"), row("orca:d1")]
    sources = [source("transcript /x/y.jsonl", "scan cap")]

    obs = observe(payload(tmp_path, rows=rows, sources=sources), tmp_path)

    assert {r.row_id for r in obs.rows.values() if r.unread} == {
        "transcript:s1",
        "transcript:s2",
    }
    assert obs.complete is False


def test_an_unscanned_contract_source_marks_only_that_dispatchs_row(tmp_path):
    rows = [row("orca:d1"), row("orca:d2"), row("transcript:s1")]
    sources = [source("contract d1", "contract not readable")]

    obs = observe(payload(tmp_path, rows=rows, sources=sources), tmp_path)

    assert {r.row_id for r in obs.rows.values() if r.unread} == {"orca:d1"}


@pytest.mark.parametrize("reason", [SHOW_CAP_REASON, TIME_BUDGET_REASON])
def test_a_cut_worker_show_marks_only_that_row(tmp_path, reason):
    rows = [row("orca:d1"), row("orca:d2")]
    sources = [source("orca worker-show d2", f"{reason} (12 of 40)")]

    obs = observe(payload(tmp_path, rows=rows, sources=sources), tmp_path)

    assert {r.row_id for r in obs.rows.values() if r.unread} == {"orca:d2"}


def test_a_worker_show_that_was_not_cut_leaves_the_row_read(tmp_path):
    sources = [source("orca worker-show d1", "some other reason")]

    obs = observe(payload(tmp_path, sources=sources), tmp_path)

    assert not any(r.unread for r in obs.rows.values())


def test_an_unscanned_worker_list_makes_the_observation_incomplete_without_marking_rows(
    tmp_path,
):
    sources = [source(f"orca worker-list {RUN} page 2", "list cut")]

    obs = observe(payload(tmp_path, sources=sources), tmp_path)

    assert not any(r.unread for r in obs.rows.values())
    assert obs.complete is False


def test_a_transcript_source_left_unscanned_makes_a_scan_incomplete_even_with_no_transcript_row(
    tmp_path,
):
    sources = [source("claude project abc file.jsonl", "scan cap")]

    obs = observe(payload(tmp_path, rows=[row("orca:d1")], sources=sources), tmp_path)

    assert obs.complete is False


def test_the_decision_set_leaves_out_terminal_asks(tmp_path):
    rows = [
        row("orca:d1", kind="a", cls="waiting"),
        row("transcript:s1", kind="a", rule="terminal_ask", cls="waiting"),
        row("orca:d2"),
    ]

    obs = observe(payload(tmp_path, rows=rows), tmp_path)

    assert [r.row_id for r in obs.rows.values() if r.decision] == ["orca:d1"]


# --- terminal-ask rows (section 6.4) --------------------------------------------------------------------


def as_row(tmp_path, **kw):
    obs = observe(payload(tmp_path, rows=[row("transcript:s1", **kw)]), tmp_path)
    return obs.rows["transcript:s1"]


def test_running_then_ask_then_running_gives_no_change(tmp_path):
    running = as_row(tmp_path)
    asking = as_row(tmp_path, rule="terminal_ask", cls="waiting", kind="a")

    record = fold(None, running, T0)
    during = fold(record, asking, T0)
    assert (
        diff_fields(during, asking) != []
    )  # the ask itself differs from the frozen fields...
    assert during["frozen"] is True
    assert {k: during[k] for k in observation.FINGERPRINT_FIELDS} == {
        k: record[k] for k in observation.FINGERPRINT_FIELDS
    }  # ...but the frozen fields stay those of the last non-ask observation

    assert diff_fields(during, running) == []  # leaving the ask: nothing changed
    after = fold(during, running, T0)
    assert after["frozen"] is False
    assert after["first_seen_at"] == record["first_seen_at"]


def test_a_row_first_seen_in_a_terminal_ask_is_stored_frozen(tmp_path):
    asking = as_row(tmp_path, rule="terminal_ask", cls="waiting", kind="a")

    record = fold(None, asking, T0)

    assert record["frozen"] is True
    assert record["entered_in_ask"] is True
    assert record["first_seen_at"] == T0
    assert record["rule"] == "terminal_ask"


def test_a_row_that_changes_outside_an_ask_follows_the_row(tmp_path):
    before = fold(None, as_row(tmp_path), T0)
    waiting = as_row(tmp_path, cls="waiting", kind="a")

    assert diff_fields(before, waiting) == ["class", "waiting_kind"]
    assert fold(before, waiting, "2026-12-14T10:05:00Z")["class"] == "waiting"


def test_the_fold_never_changes_its_inputs(tmp_path):
    record = fold(None, as_row(tmp_path), T0)
    frozen = copy.deepcopy(record)

    fold(record, as_row(tmp_path, rule="terminal_ask"), T0)

    assert record == frozen


def test_the_future_note_is_not_an_unread_note_so_the_quiet_fingerprint_may_drop_it():
    """The quiet fingerprint ignores ``NOTE_FUTURE`` (issue 1347); that hides nothing the watcher acts on."""
    from superclaude.cli.sweep.classify import NOTE_FUTURE

    assert not any(NOTE_FUTURE.startswith(note) for note in observation.UNREAD_NOTES)
    assert not any(note.startswith(NOTE_FUTURE) for note in observation.UNREAD_NOTES)
