"""The finding format `ftd-finding/1` and the repeat-row format `ftd-repeat-row/1`."""

import pytest
from ftd import formats
from test_formats_case_list import DROP, edit, refused_by_writer_and_reader

FINDING, ROW = "ftd-finding/1", "ftd-repeat-row/1"
CALL, SHORT = ("calls", 0), ("findings", 0)
FLAGS = (("blocked",), ("place_match",), ("b_today", "blocked"), ("b_today", "place_match"))


def finding():
    return {
        "format": FINDING,
        "id": "F1",
        "scope": "T1.AC2",
        "file": "src/a.py",
        "line": 12,
        "anchor": "total += n",
        "answers": {"amiss": True, "false": False, "harm": False, "constraint": False},
        "fix": "Add n once.",
        "text": "The total is doubled.",
    }


def call():
    return {
        "step": "review",
        "ask": 1,
        "attempt": 1,
        "timed_out": False,
        "requested_model": "model-x",
        "served_model": "model-x",
        "tokens": {"input": 10, "cache_read": 0, "cache_write": None, "output": 5},
        "seconds": 1.5,
        "reply_id": "reply-1",
    }


def short():
    return {
        "id": "F1",
        "claim_sha256": "e" * 64,
        "file": "src/a.py",
        "line": [3, 5],
        "grade": "blocking",
        "protected": False,
        "find_tag": True,
        "cites_added_line": True,
        "outcome": "kept",
    }


def row(arm="B", valid=True):
    flag = True if valid else None
    failed = {"state": "failed", "reason": "timeout", "class": "outside"}
    record = {
        "format": ROW,
        "study": "s1",
        "root_hash": "f" * 64,
        "scored": True,
        "case": "c01",
        "arm": arm,
        "repeat": 1,
        "status": {"state": "valid"} if valid else failed,
        "outcome": "blocks" if valid else None,
        "blocked": flag,
        "place_match": flag,
        "started": "2026-12-25T10:00:00Z",
        "calls": [call(), {**call(), "ask": 2}],
        "invalid_attempt_tokens": None,
        "findings": [short()],
    }
    if arm == "B":
        record["b_today"] = {"blocked": flag, "place_match": flag}
    return record


def failed_row():
    return row(valid=False)


def arm_a_row():
    return row(arm="A")


def row_without_reply_ids():
    record = row()
    for entry in record["calls"]:
        entry["reply_id"] = None
    return record


# name: (builder, path of the one value to change or None, new value)
ACCEPTED = {
    "finding: without the three two-step fields": (finding, None, None),
    "finding: line null": (finding, ("line",), None),
    "finding: line as a pair": (finding, ("line",), [3, 5]),
    "finding: file null": (finding, ("file",), None),
    "finding: protected, no disprove outcome": (finding, ("disprove_outcome",), None),
    "finding: safety_tag alone": (finding, ("safety_tag",), False),
    "finding: signals alone": (finding, ("signals",), ["tag", "scan"]),
    "finding: disprove outcome kept": (finding, ("disprove_outcome",), "kept"),
    "row as built, arm B": (row, None, None),
    "row as built, arm A": (arm_a_row, None, None),
    "failed row with nulls": (failed_row, None, None),
    "row: outcome does not block": (row, ("outcome",), "does not block"),
    "row: no call could be started": (row, ("calls",), []),
    "failed row: no call could be started": (failed_row, ("calls",), []),
    "row: no finding": (row, ("findings",), []),
    "row: two calls without a reply id": (row_without_reply_ids, None, None),
    "row: known count of invalid attempt tokens": (row, ("invalid_attempt_tokens",), 30),
    "call: null token counter": (row, (*CALL, "tokens", "input"), None),
    "call: served_model null": (row, (*CALL, "served_model"), None),
    "call: seconds null": (row, (*CALL, "seconds"), None),
    "call: unknown key is kept": (row, (*CALL, "zz_extra"), "kept"),
    "short finding: file null": (row, (*SHORT, "file"), None),
    "short finding: outcome null": (row, (*SHORT, "outcome"), None),
}

REFUSED = {
    "finding: unknown version string": (finding, ("format",), "ftd-finding/2"),
    "finding: three answers": (finding, ("answers", "harm"), DROP),
    "finding: unknown answer key": (finding, ("answers", "other"), True),
    "finding: line pair with first above second": (finding, ("line",), [5, 3]),
    "finding: line as a string": (finding, ("line",), "12"),
    "finding: line as three numbers": (finding, ("line",), [3, 5, 7]),
    "finding: answers as a list": (finding, ("answers",), ["amiss", "false", "harm", "constraint"]),
    "row: calls as an object": (row, ("calls",), {}),
    "call: seconds as a string": (row, (*CALL, "seconds"), "1.5"),
    "call: seconds not a number": (row, (*CALL, "seconds"), float("nan")),
    "call: seconds infinite": (row, (*CALL, "seconds"), float("inf")),
    "finding: line 0": (finding, ("line",), 0),
    "finding: line below 0": (finding, ("line",), -3),
    "finding: line pair starting at 0": (finding, ("line",), [0, 4]),
    "finding: no line key": (finding, ("line",), DROP),
    "finding: empty file text": (finding, ("file",), ""),
    "finding: signals outside its values": (finding, ("signals",), ["guess"]),
    "finding: disprove_outcome outside its values": (finding, ("disprove_outcome",), "maybe"),
    "call: timed_out as a string": (row, (*CALL, "timed_out"), "false"),
    "call: empty served_model": (row, (*CALL, "served_model"), ""),
    "call: empty reply_id": (row, (*CALL, "reply_id"), ""),
    "call: empty requested_model": (row, (*CALL, "requested_model"), ""),
    "call: null requested_model": (row, (*CALL, "requested_model"), None),
    "call: no token counter key": (row, (*CALL, "tokens", "output"), DROP),
    "call: step outside its values": (row, (*CALL, "step"), "judge"),
    "call: ask outside its values": (row, (*CALL, "ask"), 3),
    "call: true in ask": (row, (*CALL, "ask"), True),
    "call: decimal in ask": (row, (*CALL, "ask"), 1.0),
    "call: attempt below 1": (row, (*CALL, "attempt"), 0),
    "row: unknown version string": (row, ("format",), "ftd-repeat-row/2"),
    "row: arm A with b_today": (arm_a_row, ("b_today",), {"blocked": True, "place_match": True}),
    "row: arm B without b_today": (row, ("b_today",), DROP),
    "row: b_today with a missing value": (row, ("b_today", "blocked"), DROP),
    "row: failed status without class": (failed_row, ("status", "class"), DROP),
    "row: failed with the outcome blocks": (failed_row, ("outcome",), "blocks"),
    "row: valid with a null outcome": (row, ("outcome",), None),
    "row: outcome with hyphens": (row, ("outcome",), "does-not-block"),
    "row: arm outside its values": (row, ("arm",), "C"),
    "row: repeat outside its values": (row, ("repeat",), 4),
    "row: true in repeat": (row, ("repeat",), True),
    "row: state outside its values": (row, ("status", "state"), "done"),
    "row: class outside its values": (failed_row, ("status", "class"), "other"),
    "row: invalid_attempt_tokens as a string": (row, ("invalid_attempt_tokens",), "30"),
    "short finding: carries text": (row, (*SHORT, "text"), "The total is doubled."),
    "short finding: line as a string": (row, (*SHORT, "line"), "3"),
    "short finding: empty file text": (row, (*SHORT, "file"), ""),
    "short finding: protected as a string": (row, (*SHORT, "protected"), "true"),
    "short finding: grade outside its values": (row, (*SHORT, "grade"), "major"),
    "short finding: outcome outside its values": (row, (*SHORT, "outcome"), "maybe"),
    "finding: no file key": (finding, ("file",), DROP),
    "row: no invalid_attempt_tokens key": (row, ("invalid_attempt_tokens",), DROP),
    "call: requested_model of spaces only": (row, (*CALL, "requested_model"), "  "),
    # the next two are refused by their own check only: no second rule sees them
    "arm A row: arm outside its values": (arm_a_row, ("arm",), "C"),
    "failed row: state outside its values": (failed_row, ("status", "state"), "broken"),
}
for key in ("file", "line", "outcome"):  # a key that may hold null must still be there
    REFUSED[f"short finding: no {key} key"] = (row, (*SHORT, key), DROP)
for key in ("step", "ask", "attempt", "timed_out", "requested_model", "served_model", "seconds", "reply_id"):
    REFUSED[f"call: no {key} key"] = (row, (*CALL, key), DROP)
for path in FLAGS:  # a failed repeat stores null, a valid one a real true or false
    REFUSED[f"failed row: true in {'.'.join(path)}"] = (failed_row, path, True)
    REFUSED[f"failed row: false in {'.'.join(path)}"] = (failed_row, path, False)
    REFUSED[f"valid row: null in {'.'.join(path)}"] = (row, path, None)


def build(table, name):
    builder, path, value = table[name]
    record = builder()
    return (FINDING if builder is finding else ROW), (edit(record, path, value) if path else record)


@pytest.mark.parametrize("name", sorted(ACCEPTED))
def test_record_is_accepted_and_reads_back_unchanged(tmp_path, name):
    fmt, record = build(ACCEPTED, name)
    first, second = tmp_path / "1.jsonl", tmp_path / "2.jsonl"
    formats.write_records(first, fmt, [record])
    read_back = formats.read_records(first, fmt)
    assert read_back == [record]  # a null stays null and is never read as 0
    formats.write_records(second, fmt, read_back)
    assert first.read_bytes() == second.read_bytes()


@pytest.mark.parametrize("name", sorted(REFUSED))
def test_record_is_refused_by_writer_and_reader(tmp_path, name):
    fmt, record = build(REFUSED, name)
    refused_by_writer_and_reader(tmp_path, fmt, [record], line=1)


def test_unknown_key_inside_a_call_is_written_after_the_known_keys(tmp_path):
    record = edit(row(), (*CALL, "zz_extra"), "kept")
    formats.write_records(tmp_path / "1.jsonl", ROW, [record])
    after = formats.read_records(tmp_path / "1.jsonl", ROW)[0]
    assert list(after["calls"][0])[-2:] == ["reply_id", "zz_extra"]


@pytest.mark.parametrize("value", ["\ud800", float("nan")], ids=["half character", "not a number"])
def test_a_refused_write_leaves_the_existing_file_unchanged(tmp_path, value):
    path = tmp_path / "1.jsonl"
    formats.write_records(path, FINDING, [finding()])
    before = path.read_bytes()
    with pytest.raises(ValueError):
        formats.write_records(path, FINDING, [{**finding(), "id": value}])
    assert path.read_bytes() == before
