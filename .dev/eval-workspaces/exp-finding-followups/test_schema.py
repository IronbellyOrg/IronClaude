"""Tests for the six row shapes of the finding follow-ups experiment."""

import pytest
import schema

EXPECTED = {
    "finding": (
        "id", "package", "task", "line", "grade", "text", "path_raw", "path",
        "path_rule", "lines", "landing_commit", "owner",
    ),
    "issue": ("number", "title", "state", "body", "url"),
    "answer": (
        "finding_id", "stage", "answer", "reason", "fix_kind", "commit",
        "quote_path", "quote", "how", "problem", "consequence", "same_as",
        "issue_number", "issue_quote", "serious_list", "serious_model", "proof",
        "final_answer", "group_id",
    ),
    "draft": (
        "draft_id", "stage", "package", "source_ids", "title", "problem",
        "consequence", "path", "line", "quote", "owner", "due", "scan",
    ),
    "rating": (
        "item_id", "stage", "reader", "kind", "real", "real_path", "real_quote",
        "worth_filing", "serious", "concern", "trigger", "serious_quote",
        "repeats_issue", "repeats_quote", "secret_text", "minutes",
        "check_answer", "check_quote", "check_reason",
    ),
    "usage": (
        "call_id", "stage", "role", "packet", "requested_model", "served_model",
        "input_tokens", "cache_read_tokens", "cache_write_tokens",
        "output_tokens", "first_ts", "last_ts", "status",
    ),
}

# One renamed field per row type: the right-hand name is not a field.
RENAMED = {
    "finding": "landing",
    "issue": "html_url",
    "answer": "final",
    "draft": "id",
    "rating": "item",
    "usage": "model",
}


def test_field_tuples_are_pinned():
    assert schema.FIELDS == EXPECTED
    assert schema.FINDING_FIELDS == EXPECTED["finding"]
    assert schema.ISSUE_FIELDS == EXPECTED["issue"]
    assert schema.ANSWER_FIELDS == EXPECTED["answer"]
    assert schema.DRAFT_FIELDS == EXPECTED["draft"]
    assert schema.RATING_FIELDS == EXPECTED["rating"]
    assert schema.USAGE_FIELDS == EXPECTED["usage"]


def test_finding_row_has_all_fields_in_order():
    row = schema.make_row("finding", id="p/T1:2", grade="note")
    assert type(row) is dict
    assert tuple(row) == EXPECTED["finding"]
    assert len(row) == 12
    assert row["id"] == "p/T1:2"
    assert row["grade"] == "note"
    assert all(row[k] == "" for k in EXPECTED["finding"] if k not in ("id", "grade"))


def test_rating_row_takes_a_field_called_kind():
    row = schema.make_row("rating", kind="check", item_id="x")
    assert tuple(row) == EXPECTED["rating"]
    assert row["kind"] == "check"
    assert row["item_id"] == "x"
    assert schema.make_row("rating", kind="rating", item_id="x")["kind"] == "rating"


@pytest.mark.parametrize("kind", sorted(EXPECTED))
def test_every_row_type_builds_an_empty_row(kind):
    assert schema.make_row(kind) == dict.fromkeys(EXPECTED[kind], "")


@pytest.mark.parametrize("kind", sorted(EXPECTED))
def test_renamed_field_is_refused(kind):
    wrong = RENAMED[kind]
    assert wrong not in EXPECTED[kind]
    with pytest.raises(ValueError, match=wrong):
        schema.make_row(kind, **{wrong: "x"})


def test_unknown_row_type_is_refused():
    with pytest.raises(ValueError, match="findings"):
        schema.make_row("findings", id="x")
