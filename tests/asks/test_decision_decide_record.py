"""The optional ``decided`` fields and the answer-as-text record helper (issue 1623, Task 7)."""

from __future__ import annotations

import json
from datetime import datetime, timezone

import pytest
from click.testing import CliRunner

from superclaude.cli.asks import decision_commands as dc
from superclaude.cli.asks import decision_record as dr
from superclaude.cli.asks import decision_store
from superclaude.cli.asks.commands import asks_group
from superclaude.cli.asks.decision_record import Problem, validate_line
from tests.asks.test_decision_consumers import decided_lines, item, quick, view, world  # noqa: F401
from tests.asks.test_decision_matching import ask_id, real_ask

NEW_FIELDS = {
    "route": "escalate",
    "reason": "shadow_phase",
    "would_route": "answer",
    "confidence": "high",
    "pick": "disk",
}
NOW = datetime(2026, 12, 22, 12, 0, tzinfo=timezone.utc)


def decided_event(**over) -> dict:
    base = {
        "event": "decided",
        "event_id": f"decided:{ask_id(1)}:standard:v0:run-1",
        "ask_id": ask_id(1),
        "at": "2026-12-22T12:00:00Z",
        "v": dr.RECORD_VERSION,
        "by": "decide:v0",
        "pipeline": "standard",
        "config": "v0",
        "attempt": "run-1",
        "answer": "disk\n\nIt is kept.",
        "tokens": None,
        "seconds": None,
        "result_ref": None,
        "status": "succeeded",
    }
    base.update(over)
    return base


def check(event: dict):
    return validate_line(json.dumps(event).encode())


def test_a_decided_line_with_the_five_new_fields_validates_and_without_them_too():
    assert not isinstance(check(decided_event(**NEW_FIELDS)), Problem)
    assert not isinstance(check(decided_event()), Problem)
    for none in ({k: None for k in NEW_FIELDS},):
        assert not isinstance(check(decided_event(**none)), Problem)


@pytest.mark.parametrize(
    ("field", "value", "reason"),
    [
        ("route", "maybe", "bad_field:route"),
        ("would_route", "maybe", "bad_field:would_route"),
        ("reason", 3, "bad_field:reason"),
        ("confidence", ["high"], "bad_field:confidence"),
        ("pick", 1, "bad_field:pick"),
    ],
)
def test_a_bad_new_field_is_refused_by_name(field, value, reason):
    problem = check(decided_event(**{field: value}))
    assert isinstance(problem, Problem) and problem.reason == reason


def test_the_pipeline_list_and_the_required_fields_are_unchanged():
    assert dr.PIPELINES == ("quick", "standard", "deep")
    required, optional = dr._FIELDS["decided"]
    assert set(required) == {
        "pipeline",
        "config",
        "attempt",
        "answer",
        "tokens",
        "seconds",
        "result_ref",
    }
    assert set(optional) == {"status", *NEW_FIELDS}


def fields_of(**over) -> dict:
    base = {
        "pipeline": "standard",
        "config": "v0",
        "attempt": "run-1",
        "status": "succeeded",
        "tokens": None,
        "seconds": None,
        "result_ref": None,
        **NEW_FIELDS,
    }
    base.update(over)
    return base


def record(fields: dict, text: str | None):
    return dc._decided(
        ask_id(1),
        fields,
        None,
        decision_store.default_git_runner,
        NOW,
        answer_text=text,
    )


def test_the_helper_takes_the_answer_as_text_and_the_same_call_twice_adds_one_line(
    world,  # noqa: F811
):
    world.write_asks(real_ask(1))
    first = record(fields_of(), "disk\n\nIt is kept.")
    assert first["status"] == "applied"
    held = world.coord_source.read_bytes()
    again = record(fields_of(), "disk\n\nIt is kept.")
    assert again["status"] == "duplicate" and again["event_id"] == first["event_id"]
    assert world.coord_source.read_bytes() == held
    (line,) = decided_lines(world)
    assert line["answer"] == "disk\n\nIt is kept."
    assert line["event_id"] == f"decided:{ask_id(1)}:standard:v0:run-1"
    assert line["by"] == "decide:v0"
    for key, value in NEW_FIELDS.items():
        assert line[key] == value


def test_a_changed_answer_under_one_attempt_is_an_event_conflict(world):  # noqa: F811
    world.write_asks(real_ask(1))
    record(fields_of(), "disk")
    held = world.coord_source.read_bytes()
    with pytest.raises(dc._Stop) as stop:
        record(fields_of(), "memory")
    assert (stop.value.code, stop.value.reason) == (2, "event_conflict")
    with pytest.raises(dc._Stop) as stop:
        record(
            fields_of(route="answer"), "disk"
        )  # a changed route is a changed body too
    assert stop.value.reason == "event_conflict"
    # the first line stands; the ledger writer records each refused body once, as a flag
    assert world.coord_source.read_bytes().startswith(held)
    (kept,) = decided_lines(world)
    assert kept["answer"] == "disk" and kept["route"] == "escalate"
    flags = [
        e
        for e in world.lines()
        if e["event"] == "flagged" and e["reason"] == "event_conflict"
    ]
    assert len(flags) == 2


def test_the_answer_text_wins_over_a_file_and_an_unknown_ask_is_unmatched(world):  # noqa: F811
    world.write_asks(real_ask(1))
    with pytest.raises(dc._Stop) as stop:
        dc._decided(
            ask_id(2),
            fields_of(),
            None,
            decision_store.default_git_runner,
            NOW,
            answer_text="x",
        )
    assert stop.value.reason == "unmatched"


def test_asks_decided_still_works_from_a_file_and_outstanding_shows_the_record(world):  # noqa: F811
    world.write_asks(real_ask(1))
    assert quick(world)[0] == 0  # the existing command, with an answer file
    record(fields_of(), "disk")
    both = item(world, ask_id(1), "--with-decide")["decided"]
    assert [d["pipeline"] for d in both] == ["quick", "standard"]
    assert both[1]["answer"] == "disk" and both[1]["config"] == "v0"
    for (
        key
    ) in NEW_FIELDS:  # the view lists the old keys only; the new fields are ignored
        assert key not in both[1]
    assert view(world, "--with-decide")["items"][0]["status"] == "open"
    assert CliRunner().invoke(asks_group, ["outstanding"]).exit_code == 0
