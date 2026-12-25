"""The watcher's observation layer (issue 1347, Task 6).

The payloads are built by hand, in the shape of ``report.to_json``; ``tests/sweep/test_watch_contract.py``
pins that shape against the real sweep.
"""

from __future__ import annotations

import copy
import json

import pytest

from superclaude.cli.coord_watch import observation
from superclaude.cli.coord_watch.observation import (
    INPUT_UNUSABLE,
    RUN_MISMATCH,
    Observation,
    Row,
    Unusable,
    diff_fields,
    fold,
    observe,
)
from superclaude.cli.sweep import probes
from superclaude.cli.sweep.classify import (
    NOTE_CONTRACT_UNREADABLE,
    NOTE_EXITED_CONTRADICTED,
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

from .dry_seed import dry_seed

RUN = "run_aaaaaaaaaaaa"
T0 = "2026-12-14T10:00:00Z"


def row(
    row_id,
    *,
    rule="running",
    cls="working",
    kind=None,
    notes=(),
    result=None,
    lifecycle=None,
    progress=None,
    **kw,
):
    dims = {"result": result}
    if lifecycle is not None:  # None leaves the key out: a payload with no lifecycle
        dims["lifecycle"] = lifecycle
    if progress is not None:  # None leaves the key out: a payload with no progress
        dims["progress"] = progress
    if "retry" in kw:  # absent leaves the key out: a payload written before issue 1264
        dims["retry"] = kw["retry"]
    return {
        "row_id": row_id,
        "class": cls,
        "waiting_kind": kind,
        "rule": rule,
        "policy": kw.get("policy"),
        "person_started": kw.get("person_started", False),
        "notes": list(notes),
        "detail": {"dimensions": dims},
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


# --- settled rows whose worktree was removed (issue 1443) -------------------------------------------------
#
# The sweep puts the exit note on every exited row (it never fills in ``fenced_evidence``) and keeps the
# contract gap of a removed worktree for ever, so neither can ever be read again. For a row whose lifecycle
# is exactly "settled" they must not keep the first scan from seeding; everything else keeps the rule of
# section 6.3.

GONE = "worktree removed: contract gone"


def gone(dispatch):
    return source(f"contract {dispatch}", GONE)


def settled(row_id, *, notes=(), **kw):
    return row(row_id, notes=notes, lifecycle="settled", **kw)


def unread_ids(obs):
    return sorted(r.row_id for r in obs.rows.values() if r.unread)


def test_a_settled_row_with_the_contract_note_and_the_gone_source_is_read(tmp_path):
    rows = [settled("orca:d1", notes=[NOTE_CONTRACT_UNREADABLE]), row("orca:d2")]

    obs = observe(payload(tmp_path, rows=rows, sources=[gone("d1")]), tmp_path)

    assert unread_ids(obs) == []
    assert obs.complete is True


def test_a_settled_row_with_only_the_exit_note_is_read(tmp_path):
    rows = [settled("orca:d1", notes=[NOTE_EXITED_UNREADABLE])]

    obs = observe(payload(tmp_path, rows=rows), tmp_path)

    assert unread_ids(obs) == []
    assert obs.complete is True


def test_a_settled_row_with_both_notes_and_the_gone_source_is_read(tmp_path):
    rows = [
        settled("orca:d1", notes=[NOTE_EXITED_UNREADABLE, NOTE_CONTRACT_UNREADABLE])
    ]

    obs = observe(payload(tmp_path, rows=rows, sources=[gone("d1")]), tmp_path)

    assert unread_ids(obs) == []
    assert obs.complete is True


def test_a_settled_terminal_ask_row_with_the_exit_note_is_read_and_is_not_a_decision(
    tmp_path,
):
    rows = [
        settled(
            "orca:d1",
            rule="terminal_ask",
            cls="waiting on a person",
            kind="a",
            notes=[NOTE_EXITED_UNREADABLE],
        )
    ]

    obs = observe(payload(tmp_path, rows=rows), tmp_path)

    assert unread_ids(obs) == []
    assert obs.complete is True
    assert [r.row_id for r in obs.rows.values() if r.decision] == []


def test_the_contradicted_exit_note_is_not_an_unread_note(tmp_path):
    # issue 1620: a display note must neither create a trigger nor block the first seeding (issue 1443).
    # It fails if the note were changed to start with an ``UNREAD_NOTES`` string.
    assert not NOTE_EXITED_CONTRADICTED.startswith(observation.UNREAD_NOTES)
    rows = [
        row("orca:d1", notes=[NOTE_EXITED_CONTRADICTED]),
        settled("orca:d2", notes=[NOTE_EXITED_UNREADABLE, NOTE_EXITED_CONTRADICTED]),
    ]

    obs = observe(payload(tmp_path, rows=rows), tmp_path)

    assert unread_ids(obs) == []
    assert obs.complete is True


def test_gaining_the_contradicted_exit_note_alone_is_not_a_change(tmp_path):
    # the note is not in the fingerprint: the detector sees the same row before and after
    before = observe(
        payload(tmp_path, rows=[settled("orca:d1", notes=[NOTE_EXITED_UNREADABLE])]),
        tmp_path,
    ).rows["orca:d1"]
    after = observe(
        payload(
            tmp_path,
            rows=[
                settled(
                    "orca:d1", notes=[NOTE_EXITED_UNREADABLE, NOTE_EXITED_CONTRADICTED]
                )
            ],
        ),
        tmp_path,
    ).rows["orca:d1"]

    record = fold(None, before, T0)

    assert NOTE_EXITED_CONTRADICTED in after.notes
    assert diff_fields(record, after) == []


def live_shaped(tmp_path):
    """The shape of the live sweep of 2026-12-17: 13 settled rows nobody can read, 3 large worktrees."""
    rows = [settled(f"orca:g{n}", notes=[NOTE_CONTRACT_UNREADABLE]) for n in range(11)]
    rows += [
        settled("orca:x1", notes=[NOTE_EXITED_UNREADABLE]),
        settled(
            "orca:x2",
            rule="terminal_ask",
            cls="waiting on a person",
            kind="a",
            notes=[NOTE_EXITED_UNREADABLE],
        ),
        row("orca:w1", lifecycle="running"),
    ]
    sources = [gone(f"g{n}") for n in range(11)]
    sources += [gone("g1"), gone("g2"), gone("g3")]  # three dispatches name it twice
    sources += [
        source(f"git status /wt/large{n}", "worktree not readable") for n in range(3)
    ]
    return payload(tmp_path, rows=rows, sources=sources)


def test_a_live_shaped_payload_is_complete_with_no_unread_row(tmp_path):
    obs = observe(live_shaped(tmp_path), tmp_path)

    assert unread_ids(obs) == []
    assert obs.complete is True


# the read inputs of this section, each as (notes, row keywords, whether the gone source is present)
READ_INPUTS = {
    "exit note": ([NOTE_EXITED_UNREADABLE], {}, False),
    "gone contract": ([NOTE_CONTRACT_UNREADABLE], {}, True),
    "both notes": ([NOTE_EXITED_UNREADABLE, NOTE_CONTRACT_UNREADABLE], {}, True),
    "terminal ask": (
        [NOTE_EXITED_UNREADABLE],
        {"rule": "terminal_ask", "cls": "waiting on a person", "kind": "a"},
        False,
    ),
}


@pytest.mark.parametrize("lifecycle", ["running", "unknown", None, 5, "Settled"])
@pytest.mark.parametrize("case", list(READ_INPUTS))
def test_a_row_whose_lifecycle_is_not_exactly_settled_stays_unread(
    tmp_path, lifecycle, case
):
    notes, kw, has_gone = READ_INPUTS[case]
    rows = [row("orca:d1", notes=notes, lifecycle=lifecycle, **kw)]
    sources = [gone("d1")] if has_gone else []

    obs = observe(payload(tmp_path, rows=rows, sources=sources), tmp_path)

    assert unread_ids(obs) == ["orca:d1"]
    assert obs.complete is False


@pytest.mark.parametrize("lifecycle", ["running", "unknown", "Settled"])
def test_a_live_shaped_payload_without_a_settled_lifecycle_is_not_complete(
    tmp_path, lifecycle
):
    data = live_shaped(tmp_path)
    for each in data["rows"]:
        each["detail"]["dimensions"]["lifecycle"] = lifecycle

    obs = observe(data, tmp_path)

    # the 11 rows with the contract note and the 2 with the exit note: nothing is exempt
    assert len(unread_ids(obs)) == 13
    assert obs.complete is False


@pytest.mark.parametrize(
    "reason",
    [
        "outside root",
        "kept copy refused: hash mismatch",
        "contract not readable",
    ],
)
def test_a_second_reason_for_the_same_dispatch_keeps_the_row_unread(tmp_path, reason):
    rows = [settled("orca:d1", notes=[NOTE_CONTRACT_UNREADABLE])]
    sources = [gone("d1"), source("contract d1", reason)]

    obs = observe(payload(tmp_path, rows=rows, sources=sources), tmp_path)

    assert unread_ids(obs) == ["orca:d1"]
    assert obs.complete is False


@pytest.mark.parametrize(
    "reason",
    [
        "outside root",
        "kept copy refused: hash mismatch",
        "contract not readable",
        GONE + ".",
        GONE + "\u200b",
        GONE.replace("o", "\u043e", 1),
    ],
)
def test_a_reason_other_than_the_exact_gone_text_keeps_the_row_unread(tmp_path, reason):
    rows = [settled("orca:d1", notes=[NOTE_CONTRACT_UNREADABLE])]

    obs = observe(
        payload(tmp_path, rows=rows, sources=[source("contract d1", reason)]), tmp_path
    )

    assert unread_ids(obs) == ["orca:d1"]
    assert obs.complete is False


def test_the_outside_root_row_is_the_negative_witness_of_the_live_shaped_payload(
    tmp_path,
):
    data = live_shaped(tmp_path)
    for src in data["sources"]:
        if src["name"] == "contract g0":
            src["unscanned"] = "outside root"

    obs = observe(data, tmp_path)

    assert "orca:g0" in unread_ids(
        obs
    )  # also true before the fix, which keeps every row unread
    assert obs.complete is False


def test_a_settled_row_with_the_contract_note_and_no_source_stays_unread(tmp_path):
    rows = [settled("orca:d1", notes=[NOTE_CONTRACT_UNREADABLE])]

    obs = observe(payload(tmp_path, rows=rows), tmp_path)

    assert unread_ids(obs) == ["orca:d1"]
    assert obs.complete is False


@pytest.mark.parametrize(
    "name",
    ["contract d10", "contract  d1", "Contract d1", "contract d1 x", "contract"],
)
def test_a_source_name_that_only_looks_like_the_dispatchs_does_not_clear_the_row(
    tmp_path, name
):
    rows = [settled("orca:d1", notes=[NOTE_CONTRACT_UNREADABLE])]

    obs = observe(payload(tmp_path, rows=rows, sources=[source(name, GONE)]), tmp_path)

    assert unread_ids(obs) == ["orca:d1"]
    assert obs.complete is False


@pytest.mark.parametrize(
    "other",
    [
        NOTE_INCONSISTENT,
        NOTE_ORCA_NOT_OBSERVED,
        NOTE_ORIGIN_UNAVAILABLE,
        NOTE_TRANSCRIPT_UNREADABLE,
    ],
)
def test_the_exit_note_exemption_never_clears_another_unread_note(tmp_path, other):
    rows = [settled("orca:d1", notes=[NOTE_EXITED_UNREADABLE, other])]

    obs = observe(payload(tmp_path, rows=rows), tmp_path)

    assert unread_ids(obs) == ["orca:d1"]
    assert obs.complete is False


def test_a_note_that_only_starts_with_the_exit_note_is_not_the_exit_note(tmp_path):
    rows = [settled("orca:d1", notes=[NOTE_EXITED_UNREADABLE + ": extra"])]

    obs = observe(payload(tmp_path, rows=rows), tmp_path)

    assert unread_ids(obs) == ["orca:d1"]
    assert obs.complete is False


def test_a_cut_worker_show_keeps_a_settled_gone_row_unread(tmp_path):
    rows = [settled("orca:d1", notes=[NOTE_CONTRACT_UNREADABLE])]
    sources = [gone("d1"), source("orca worker-show d1", f"{SHOW_CAP_REASON} (3 of 9)")]

    obs = observe(payload(tmp_path, rows=rows, sources=sources), tmp_path)

    assert unread_ids(obs) == ["orca:d1"]
    assert obs.complete is False


@pytest.mark.parametrize(
    "name",
    [
        "transcript /x/y.jsonl",
        "claude project x f.jsonl",
        "orca worker-list run_aaaaaaaaaaaa",
    ],
)
def test_an_unscanned_transcript_or_worker_list_source_still_makes_the_scan_incomplete(
    tmp_path, name
):
    rows = [settled("orca:d1", notes=[NOTE_EXITED_UNREADABLE])]

    obs = observe(
        payload(tmp_path, rows=rows, sources=[source(name, "scan cap")]), tmp_path
    )

    assert obs.complete is False


def test_an_unscanned_git_status_source_alone_leaves_the_scan_complete(tmp_path):
    sources = [source("git status /p", "worktree not readable")]

    obs = observe(payload(tmp_path, sources=sources), tmp_path)

    assert not any(r.unread for r in obs.rows.values())
    assert obs.complete is True


@pytest.mark.parametrize(
    "reason", [probes.HELPER_RUN_UNREAD, probes.HELPER_RUN_UNLISTED]
)
def test_skipped_helper_logs_leave_a_marked_row_read_and_the_scan_complete(
    tmp_path, reason
):
    """The row for skipped helper logs names no session: a mark rests only on logs that were read."""
    rows = [row("orca:d1", retry="helper_hung")]
    sources = [source(probes.HELPER_RUN_SOURCE, reason)]

    obs = observe(payload(tmp_path, rows=rows, sources=sources), tmp_path)

    assert not obs.rows["orca:d1"].unread
    assert obs.rows["orca:d1"].retry == "helper_hung"
    assert obs.complete is True
    assert obs.gaps == (probes.HELPER_RUN_SOURCE,)


def test_the_local_gone_reason_equals_the_sweeps_constant():
    """``observation`` does not import ``probes``; this pin keeps its copy of the text equal."""
    assert observation.WORKTREE_GONE_REASON == probes.WORKTREE_GONE_REASON == GONE


# --- settled rows that the payload proves ended (issue 1347, stage 2, Task 3) -----------------------------
#
# A settled row in a fully read Run worker list is an ended worker: its contract note and any contract
# gap are waived, except the reasons that always block. The row is ``waived``, never ``cleaned``.


def list_read():
    """The Run worker-list source, read without a gap."""
    return source(f"orca worker-list {RUN}")


def waived_payload(tmp_path, *, cls="finished", result=None, readable=False, extra=()):
    """One settled row in a fully read worker list; its contract is unreadable unless ``readable``."""
    notes = [] if readable else [NOTE_CONTRACT_UNREADABLE]
    gap = [] if readable else [source("contract d1", "contract not readable")]
    rows = [settled("orca:d1", cls=cls, result=result, notes=notes)]
    return payload(tmp_path, rows=rows, sources=[list_read(), *gap, *extra])


def test_a_waived_row_is_read_waived_and_not_cleaned(tmp_path):
    obs = observe(waived_payload(tmp_path), tmp_path)

    built = obs.rows["orca:d1"]
    assert (built.unread, built.waived, built.cleaned) == (False, True, False)
    assert obs.complete is True
    assert "waived" not in built.fields()
    assert "waived" not in observation.FINGERPRINT_FIELDS


def test_a_waived_row_compares_normally(tmp_path):
    record = fold(None, observe(waived_payload(tmp_path), tmp_path).rows["orca:d1"], T0)

    # the class moves: a cleaned row (class, rule and result ignored) would report nothing here
    moved = observe(waived_payload(tmp_path, cls="working"), tmp_path).rows["orca:d1"]
    assert moved.waived is True and diff_fields(record, moved) == ["class"]
    # the contract becomes readable later: the result is a real change, not hidden
    readable = observe(
        waived_payload(tmp_path, result="succeeded", readable=True), tmp_path
    ).rows["orca:d1"]
    assert diff_fields(record, readable) == ["result"]


def test_without_a_read_worker_list_nothing_is_proved_ended(tmp_path):
    for sources in (
        [
            source("contract d1", "contract not readable")
        ],  # no worker-list source at all
        [
            source(f"orca worker-list {RUN} page 2", "list cut"),  # a gap in the list
            source("contract d1", "contract not readable"),
        ],
    ):
        rows = [settled("orca:d1", notes=[NOTE_CONTRACT_UNREADABLE])]

        obs = observe(payload(tmp_path, rows=rows, sources=sources), tmp_path)

        assert unread_ids(obs) == ["orca:d1"] and obs.complete is False


@pytest.mark.parametrize(
    "blocker",
    [
        source("contract d1", "outside root"),
        source("contract d1", "kept copy refused: hash mismatch"),
        source("contract d1", "time budget reached (90 s)"),
        source("orca worker-show d1", f"{SHOW_CAP_REASON} (3 of 9)"),
    ],
)
def test_a_blocking_reason_keeps_an_ended_row_unread(tmp_path, blocker):
    obs = observe(waived_payload(tmp_path, extra=[blocker]), tmp_path)

    assert unread_ids(obs) == ["orca:d1"] and obs.complete is False
    assert obs.rows["orca:d1"].waived is False


def test_a_transcript_gap_keeps_an_ended_transcript_row_unread(tmp_path):
    rows = [settled("orca:d1"), row("transcript:s1")]
    sources = [list_read(), source("transcript /x/y.jsonl", "not readable")]

    obs = observe(payload(tmp_path, rows=rows, sources=sources), tmp_path)

    assert unread_ids(obs) == ["transcript:s1"] and obs.complete is False


def test_the_local_blocker_texts_equal_the_sweeps_constants():
    assert observation.KEPT_REFUSED_PREFIX == probes.KEPT_REFUSED


def host_shaped_latest(tmp_path, *, list_gap=False):
    """The 2026-12-15 shape: 14 old finished workers, 9 with an unreadable contract, 5 with the exit note."""
    rows = [
        settled(f"orca:c{n}", cls="finished", notes=[NOTE_CONTRACT_UNREADABLE])
        for n in range(9)
    ]
    rows += [
        settled(f"orca:e{n}", cls="finished", notes=[NOTE_EXITED_UNREADABLE])
        for n in range(5)
    ]
    sources = (
        [list_read()] if not list_gap else [source(f"orca worker-list {RUN}", "cut")]
    )
    sources += [source(f"contract c{n}", "contract not readable") for n in range(9)]
    sources += [source("git status /wt/large", "worktree not readable")]
    scratch = tmp_path / "scratch"
    scratch.mkdir(exist_ok=True)
    latest = scratch / "cron-latest.json"
    latest.write_text(json.dumps(payload(tmp_path, rows=rows, sources=sources)))
    return latest


def test_the_dry_seed_of_a_host_shaped_latest_json_ends_seeded(tmp_path):
    latest = host_shaped_latest(tmp_path)
    before = latest.read_bytes()
    work = tmp_path / "dry"
    work.mkdir()

    done = dry_seed(latest, work)

    assert (done.seeded, done.reason, done.unread, done.rows) == (True, "", (), 14)
    assert latest.read_bytes() == before  # the original is never touched
    assert sorted(p.name for p in work.iterdir()) == [
        "latest.json"
    ]  # nor is anything else written


def test_the_dry_seed_of_the_same_shape_with_a_worker_list_gap_is_not_seeded(tmp_path):
    work = tmp_path / "dry"
    work.mkdir()

    done = dry_seed(host_shaped_latest(tmp_path, list_gap=True), work)

    assert done.seeded is False and len(done.unread) == 9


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


# --- the cleaned flag (issue 1443) ---------------------------------------------------------------------
#
# A worker the watcher tracked as "finished" turns, once its worktree is removed, into "could not determine"
# (its contract can never be read again). That is the worktree going away, not the worker changing, so
# ``diff_fields`` reports nothing for such a row; ``changes.detect`` then drops a pending candidate instead
# of freezing it, as it does for an unread row. A worker that was "working" and is then cleaned up did change.


def built(**kw):
    """A row built by hand, with the keywords of ``Row``."""
    base = {
        "row_id": "orca:d1",
        "class_name": "finished",
        "waiting_kind": None,
        "rule": "finished",
        "policy": None,
        "person_started": False,
        "result": "succeeded",
        "notes": (),
        "unread": False,
    }
    base.update(kw)
    return Row(**base)


AFTER_CLEANUP = {
    "class_name": "could not determine",
    "rule": "fallback",
    "result": "unknown",
}


def test_a_cleaned_row_against_a_finished_baseline_reports_no_change():
    record = fold(None, built(), T0)

    assert diff_fields(record, built(**AFTER_CLEANUP, cleaned=True)) == []


def test_the_same_row_that_is_not_cleaned_still_reports_its_change():
    record = fold(None, built(), T0)

    assert diff_fields(record, built(**AFTER_CLEANUP, cleaned=False)) == [
        "class",
        "rule",
        "result",
    ]


def test_a_cleaned_row_against_a_working_baseline_still_reports_its_change():
    record = fold(None, built(class_name="working", rule="working", result=None), T0)

    assert diff_fields(record, built(**AFTER_CLEANUP, cleaned=True)) == [
        "class",
        "rule",
        "result",
    ]


@pytest.mark.parametrize(
    ("change", "reported"),
    [
        ({"waiting_kind": "a"}, ["waiting_kind"]),
        ({"policy": "ask coordinator"}, ["policy"]),
        ({"person_started": True}, ["person_started"]),
        (
            {"waiting_kind": "a", "policy": "ask coordinator", "person_started": True},
            ["waiting_kind", "policy", "person_started"],
        ),
    ],
)
def test_a_cleaned_row_still_reports_a_change_outside_the_cleanup_fields(
    change, reported
):
    # Only class, rule and result move when the worktree goes; any other difference is a real change.
    record = fold(None, built(), T0)

    assert (
        diff_fields(record, built(**AFTER_CLEANUP, **change, cleaned=True)) == reported
    )


def test_cleaned_is_not_a_fingerprint_field_and_a_row_without_it_is_valid():
    assert observation.FINGERPRINT_FIELDS == (
        "class",
        "waiting_kind",
        "rule",
        "policy",
        "person_started",
        "result",
        "progress",
        "retry",
    )
    assert set(built(cleaned=True).fields()) == set(observation.FINGERPRINT_FIELDS)
    assert built().cleaned is False  # a Row built without it, as the other tests do


# --- progress (issue 1599): only an exact "quiet" differs from the old behaviour -------------------


@pytest.mark.parametrize(
    ("given", "read"),
    [
        ("quiet", "quiet"),
        ("advancing", "advancing"),
        ("unknown", "advancing"),
        (None, "advancing"),  # the key is left out of the payload
        (7, "advancing"),
        ("", "advancing"),
        ("QUIET", "advancing"),
    ],
)
def test_only_an_exact_quiet_progress_is_read_as_quiet(tmp_path, given, read):
    obs = observe(payload(tmp_path, rows=[row("orca:d1", progress=given)]), tmp_path)

    assert isinstance(
        obs, Observation
    )  # an odd or missing value never makes the payload unusable
    assert obs.rows["orca:d1"].progress == read


def test_diff_fields_reads_a_record_without_progress_as_advancing():
    record = fold(None, built(), T0)
    del record["progress"]  # a baseline file written before issue 1599

    assert diff_fields(record, built()) == []
    assert diff_fields(record, built(progress="quiet")) == ["progress"]


def test_a_progress_only_difference_is_the_one_changed_field():
    record = fold(None, built(progress="quiet"), T0)

    assert diff_fields(record, built(progress="advancing")) == ["progress"]
    assert diff_fields(record, built(progress="quiet")) == []


@pytest.mark.parametrize(
    ("case", "cleaned"),
    [
        ("gone contract", True),
        ("exit note only", False),
        ("running lifecycle", False),
        ("outside root", False),
        ("cut worker-show", False),
    ],
)
def test_only_the_removed_worktree_exemption_marks_a_row_cleaned(
    tmp_path, case, cleaned
):
    notes = (
        [NOTE_EXITED_UNREADABLE]
        if case == "exit note only"
        else [NOTE_CONTRACT_UNREADABLE]
    )
    sources = {
        "gone contract": [gone("d1")],
        "exit note only": [],
        "running lifecycle": [gone("d1")],
        "outside root": [source("contract d1", "outside root")],
        "cut worker-show": [
            gone("d1"),
            source("orca worker-show d1", f"{SHOW_CAP_REASON} (3 of 9)"),
        ],
    }[case]
    lifecycle = "running" if case == "running lifecycle" else "settled"
    rows = [row("orca:d1", notes=notes, lifecycle=lifecycle)]

    obs = observe(payload(tmp_path, rows=rows, sources=sources), tmp_path)

    assert obs.rows["orca:d1"].cleaned is cleaned


# A dispatch can name two contract paths: one in a removed worktree and one that the sweep reads. Its
# result comes from the readable contract, so the row is not "the worktree going away" (Codex review
# of PR 1445): it is neither cleaned nor read, and a real result change on it is never suppressed.


@pytest.mark.parametrize("notes", [[NOTE_CONTRACT_UNREADABLE], []])
def test_a_dispatch_with_a_readable_contract_beside_the_removed_one_is_not_cleaned(
    tmp_path, notes
):
    rows = [settled("orca:d1", notes=notes, result="succeeded")]
    sources = [source("contract d1"), gone("d1")]

    obs = observe(payload(tmp_path, rows=rows, sources=sources), tmp_path)

    assert obs.rows["orca:d1"].cleaned is False
    assert unread_ids(obs) == [
        "orca:d1"
    ]  # the gone source still counts as a gap, as before 1443
    assert obs.complete is False


def test_the_order_of_the_readable_and_the_removed_contract_does_not_matter(tmp_path):
    rows = [settled("orca:d1", notes=[NOTE_CONTRACT_UNREADABLE])]

    obs = observe(
        payload(tmp_path, rows=rows, sources=[gone("d1"), source("contract d1")]),
        tmp_path,
    )

    assert obs.rows["orca:d1"].cleaned is False
    assert unread_ids(obs) == ["orca:d1"]


def test_a_readable_contract_of_another_dispatch_does_not_block_the_exemption(tmp_path):
    rows = [
        settled("orca:d1", notes=[NOTE_CONTRACT_UNREADABLE]),
        settled("orca:d2"),
    ]
    sources = [gone("d1"), source("contract d2")]

    obs = observe(payload(tmp_path, rows=rows, sources=sources), tmp_path)

    assert obs.rows["orca:d1"].cleaned is True
    assert obs.rows["orca:d2"].cleaned is False
    assert unread_ids(obs) == []
    assert obs.complete is True


def test_a_settled_row_with_a_readable_contract_and_the_exit_note_is_read_not_cleaned(
    tmp_path,
):
    rows = [settled("orca:d1", notes=[NOTE_EXITED_UNREADABLE], result="partial")]

    obs = observe(
        payload(tmp_path, rows=rows, sources=[source("contract d1")]), tmp_path
    )

    assert obs.rows["orca:d1"].cleaned is False
    assert unread_ids(obs) == []
    assert obs.complete is True


# --- the sources scanned complete (issue 1347, stage 2, Task 4) -------------------------------------


def test_observe_names_the_sources_scanned_complete(tmp_path):
    rows = [row("orca:d1")]

    plain = observe(payload(tmp_path, rows=rows), tmp_path)
    both = observe(
        payload(
            tmp_path, rows=rows, sources=[source("gh pr list"), source("orca inbox")]
        ),
        tmp_path,
    )
    pr_failed = observe(
        payload(
            tmp_path,
            rows=rows,
            sources=[source("gh pr list", "gh failed"), source("orca inbox")],
        ),
        tmp_path,
    )

    assert plain.scanned_sources == {
        "workers"
    }  # no pr or inbox source: nothing scanned
    assert both.scanned_sources == {"workers", "pr", "inbox"}
    assert pr_failed.scanned_sources == {"workers", "inbox"}
    assert pr_failed.complete is True  # a failing pr source never blocks the first seed


def test_an_incomplete_workers_scan_leaves_workers_out_of_the_scanned_sources(
    tmp_path,
):
    obs = observe(
        payload(
            tmp_path,
            rows=[row("orca:d1", notes=[NOTE_ORCA_NOT_OBSERVED])],
            sources=[source("gh pr list")],
        ),
        tmp_path,
    )

    assert obs.complete is False
    assert obs.scanned_sources == {"pr"}


# --- a large worktree that the sweep reads, beside removed-worker rows (issue 1443, stage 2) --------------
#
# The real producer (``probes.read_worktree``) runs against a stand-in for ``probes._git`` whose tracked-path
# list is longer than 8 MiB. The sweep reports a worktree it read as no source at all and one it could not
# read as an unscanned ``git status`` source; the watcher must seed over the first and, as before, over the
# second, while a contract that is truly unreadable keeps its row unread. The stand-in has no size bound, so
# these cases do not pin batching (``tests/sweep/test_probes_allowlist.py`` and
# ``tests/sweep/test_git_config_hole.py`` do).


def _large_git_stand_in(*, fail_attr=False):
    paths = [b"d%07d/" % n + b"x" * 87 + b".txt" for n in range(90_000)]
    listing = b"".join(p + b"\0" for p in paths)
    assert len(listing) > probes.OUTPUT_LIMIT

    def stand_in(cwd, *args, timeout, stdin=None, binary=False, limit=None):
        probes.check_git_args(args)
        if args[0] == "status":
            return "## main\0"
        if args[0] == "config":
            return b"file:/x\0filter.lfs.clean\ncat\0"
        if args[0] == "ls-files":
            return listing
        if fail_attr:
            raise probes.GitCallFailed("git exited 128")
        parts: list[bytes] = []
        for item in stdin.split(b"\0")[:-1]:
            parts += [item, b"filter", b"unspecified"]
        return b"\0".join(parts) + b"\0"

    return stand_in


def _worktree_sources(path):
    """The sources the sweep reports for the worktree ``path``: none when it was read."""
    state, git_row = probes.read_worktree(path, probes.Budget())
    sources = (
        [] if git_row.unscanned is None else [source(git_row.name, git_row.unscanned)]
    )
    return state, git_row, sources


def _removed_worker_rows():
    return [
        settled("orca:d1", cls="finished", notes=[NOTE_CONTRACT_UNREADABLE]),
        settled("orca:d2", cls="finished", notes=[NOTE_CONTRACT_UNREADABLE]),
    ]


def test_a_large_worktree_that_was_read_leaves_the_scan_complete(tmp_path, monkeypatch):
    monkeypatch.setattr(probes, "_git", _large_git_stand_in())
    state, git_row, sources = _worktree_sources(tmp_path)
    sources += [gone("d1"), gone("d2")]

    obs = observe(
        payload(tmp_path, rows=_removed_worker_rows(), sources=sources), tmp_path
    )

    assert (git_row.coverage, state.status_read) == ("read", True)
    assert not any(s["name"].startswith("git status") for s in sources)
    assert unread_ids(obs) == []
    assert obs.complete is True


def test_a_large_worktree_that_failed_is_an_unscanned_source_and_still_never_blocks(
    tmp_path, monkeypatch
):
    monkeypatch.setattr(probes, "_git", _large_git_stand_in(fail_attr=True))
    state, git_row, sources = _worktree_sources(tmp_path)
    sources += [gone("d1"), gone("d2")]

    obs = observe(
        payload(tmp_path, rows=_removed_worker_rows(), sources=sources), tmp_path
    )

    assert (git_row.coverage, state.status_read) == ("unscanned", False)
    assert [(s["name"], s["unscanned"]) for s in sources[:1]] == [
        (f"git status {tmp_path}", "worktree not readable")
    ]  # a failed Git read is shown as unscanned, never as read
    assert unread_ids(obs) == []
    assert obs.complete is True  # a git status source alone never blocks seeding


def test_a_truly_unreadable_contract_beside_a_large_worktree_keeps_its_row_unread(
    tmp_path, monkeypatch
):
    monkeypatch.setattr(probes, "_git", _large_git_stand_in())
    _state, _git_row, sources = _worktree_sources(tmp_path)
    rows = [
        *_removed_worker_rows(),
        settled("orca:d3", cls="finished", notes=[NOTE_CONTRACT_UNREADABLE]),
    ]
    sources += [gone("d1"), gone("d2"), source("contract d3", "worktree not readable")]

    obs = observe(payload(tmp_path, rows=rows, sources=sources), tmp_path)

    assert unread_ids(obs) == ["orca:d3"]
    assert obs.complete is False


# --- the request-loop mark of the sweep (issue 1264) --------------------------------------------


@pytest.mark.parametrize(
    ("published", "read"),
    [
        ("hung", "hung"),
        ("helper_hung", "helper_hung"),
        ("none", "none"),
        ("something else", "none"),
        (None, "none"),
    ],
)
def test_retry_is_read_from_the_sweep_payload_and_is_one_of_the_compared_fields(
    tmp_path, published, read
):
    rows = [row("orca:d1", retry=published)]
    got = observe(payload(tmp_path, rows=rows), tmp_path).rows["orca:d1"]

    assert got.retry == read
    assert got.fields()["retry"] == read
    assert "retry" in observation.FINGERPRINT_FIELDS


def test_a_payload_without_the_retry_key_reads_as_none(tmp_path):
    got = observe(payload(tmp_path, rows=[row("orca:d1")]), tmp_path).rows["orca:d1"]

    assert got.retry == "none"


def test_a_record_stored_before_retry_existed_differs_from_no_unmarked_row(tmp_path):
    unmarked = observe(
        payload(tmp_path, rows=[row("orca:d1", retry="none")]), tmp_path
    ).rows["orca:d1"]
    record = fold(None, unmarked, T0)
    old = {k: v for k, v in record.items() if k != "retry"}
    assert "retry" in record and "retry" not in old

    assert diff_fields(old, unmarked) == []
    marked = observe(
        payload(tmp_path, rows=[row("orca:d1", retry="hung")]), tmp_path
    ).rows["orca:d1"]
    assert diff_fields(old, marked) == ["retry"]
