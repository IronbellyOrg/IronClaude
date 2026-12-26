"""The versioned record base and the case-list format `ftd-case-list/1`."""

import json
from pathlib import Path

import pytest
from ftd import formats

FMT = "ftd-case-list/1"
HEADER = {"format": FMT, "record": "header", "seed": 7}
DROP = object()  # marker: delete the key instead of setting it


def clean():
    return {
        "format": FMT,
        "id": "c01",
        "kind": "clean",
        "use": "scored",
        "package": "pkg-a",
        "task": "T2",
        "start_snapshot": "a" * 40,
        "end_snapshot": "b" * 40,
        "changed_lines": 40,
        "criteria_removed": 0,
        "constraints_removed": 1,
        "task_sha256": "c" * 64,
        "diff_sha256": "d" * 64,
        "ruling": {"reader": "r1", "made_by": "m1", "date": "2026-12-25", "verdict": "ok"},
    }


def planted():
    defect = {
        "kind": "wrong-branch",
        "safety": False,
        "original_lines": "total += n",
        "wrong_result": "Returns the wrong total.",
        "places": [{"file": "src/a.py", "start": 3, "end": 5}],
    }
    return {**clean(), "id": "p01", "kind": "planted", "defect": defect}


def edit(record, path, value):
    """Set, or with DROP delete, the nested key that `path` names."""
    *parents, last = path
    holder = record
    for key in parents:
        holder = holder[key]
    if value is DROP:
        del holder[last]
    else:
        holder[last] = value
    return record


def write_by_hand(path, records):
    text = "".join(json.dumps(r, ensure_ascii=False) + "\n" for r in records)
    path.write_text(text, encoding="utf-8")


def refused_by_writer_and_reader(tmp_path, fmt, records, line):
    with pytest.raises(formats.FormatError):
        formats.write_records(tmp_path / "w.jsonl", fmt, records)
    write_by_hand(tmp_path / "r.jsonl", records)
    with pytest.raises(formats.FormatError, match=f"line {line}:"):
        formats.read_records(tmp_path / "r.jsonl", fmt)


REFUSED_CASES = {
    "unknown version string": (clean, ("format",), "ftd-case-list/2"),
    "no format": (clean, ("format",), DROP),
    "missing required field": (clean, ("task",), DROP),
    "missing field that may hold any value": (clean, ("ruling", "date"), DROP),
    "planted without defect": (planted, ("defect",), DROP),
    "clean with defect": (clean, ("defect",), planted()["defect"]),
    "empty places": (planted, ("defect", "places"), []),
    "empty wrong_result": (planted, ("defect", "wrong_result"), ""),
    "place start above end": (planted, ("defect", "places", 0, "start"), 9),
    "place start at line 0": (planted, ("defect", "places", 0, "start"), 0),
    "place start below 0": (planted, ("defect", "places", 0, "start"), -2),
    "safety as a string": (planted, ("defect", "safety"), "false"),
    "kind outside its values": (clean, ("kind",), "other"),
    "use outside its values": (clean, ("use",), "training"),
    "integer field holding true": (clean, ("changed_lines",), True),
    "text in changed_lines": (clean, ("changed_lines",), "40"),
    "text in criteria_removed": (clean, ("criteria_removed",), "0"),
    "text in constraints_removed": (clean, ("constraints_removed",), "1"),
    "wrong_result of spaces only": (planted, ("defect", "wrong_result"), " \t "),
}


@pytest.mark.parametrize("name", sorted(REFUSED_CASES))
def test_bad_case_is_refused_by_writer_and_reader(tmp_path, name):
    build, path, value = REFUSED_CASES[name]
    bad = edit(build(), path, value)
    refused_by_writer_and_reader(tmp_path, FMT, [HEADER, bad], line=2)


def test_header_seed_must_be_an_integer(tmp_path):
    bad = {**HEADER, "seed": True}
    refused_by_writer_and_reader(tmp_path, FMT, [bad, clean()], line=1)


def test_header_that_carries_a_case_field_is_refused(tmp_path):
    # a case written into line 1 would be skipped by every case rule
    refused_by_writer_and_reader(tmp_path, FMT, [{**HEADER, "id": "c01"}, clean()], line=1)


def test_header_keeps_an_unknown_key_that_is_no_case_field(tmp_path):
    path = tmp_path / "1.jsonl"
    formats.write_records(path, FMT, [{**HEADER, "zz_made": "by hand"}, clean()])
    assert formats.read_records(path, FMT)[0]["zz_made"] == "by hand"


def test_blank_line_between_two_records_is_refused_with_its_line_number(tmp_path):
    path = tmp_path / "r.jsonl"
    path.write_text(json.dumps(HEADER) + "\n\n" + json.dumps(clean()) + "\n", encoding="utf-8")
    with pytest.raises(formats.FormatError, match="line 2:"):
        formats.read_records(path, FMT)


DOUBLED_KEYS = {
    "top level": lambda line: line[:-1] + ', "task": "T9"}',
    "inside ruling": lambda line: line.replace('"ruling": {', '"ruling": {"date": "x", '),
    "a key that is no field": lambda line: line[:-1] + ', "zz_odd": 1, "zz_odd": 2}',
}


@pytest.mark.parametrize("name", sorted(DOUBLED_KEYS))
def test_key_written_twice_in_one_line_is_refused_with_its_line_number(tmp_path, name):
    line = DOUBLED_KEYS[name](json.dumps(clean()))
    assert line != json.dumps(clean())
    path = tmp_path / "r.jsonl"
    path.write_text(json.dumps(HEADER) + "\n" + line + "\n", encoding="utf-8")
    with pytest.raises(formats.FormatError, match="line 2:") as caught:
        formats.read_records(path, FMT)
    assert "zz_odd" not in str(caught.value)  # the message never names the key


def test_first_record_must_be_the_header(tmp_path):
    refused_by_writer_and_reader(tmp_path, FMT, [clean(), HEADER], line=1)


def test_case_list_without_any_record_is_refused(tmp_path):
    refused_by_writer_and_reader(tmp_path, FMT, [], line=1)


def test_format_argument_must_be_in_the_table(tmp_path):
    with pytest.raises(formats.FormatError):
        formats.write_records(tmp_path / "w.jsonl", "ftd-nothing/1", [])
    write_by_hand(tmp_path / "r.jsonl", [])
    with pytest.raises(formats.FormatError):
        formats.read_records(tmp_path / "r.jsonl", "ftd-nothing/1")


def test_write_read_write_is_byte_identical(tmp_path):
    first, second = tmp_path / "1.jsonl", tmp_path / "2.jsonl"
    records = [HEADER, clean(), planted()]
    formats.write_records(first, FMT, records)
    read_back = formats.read_records(first, FMT)
    assert read_back == records
    formats.write_records(second, FMT, read_back)
    assert first.read_bytes() == second.read_bytes()
    formats.write_records(second, FMT, [dict(reversed(r.items())) for r in records])
    assert first.read_bytes() == second.read_bytes()  # the key order handed over does not matter


def test_unknown_fields_are_kept_in_record_and_raw_line(tmp_path):
    case = planted()
    case["zz_extra"] = {"b": 1, "a": 2}
    case["zz_1"] = 0
    case["defect"]["zz_inner"] = "kept"
    source, first, second = (tmp_path / n for n in ("s.jsonl", "1.jsonl", "2.jsonl"))
    write_by_hand(source, [HEADER, case])
    raw = formats.read_records_raw(source, FMT)
    assert [line for _, line in raw] == source.read_text(encoding="utf-8").split("\n")[:2]
    assert '"zz_extra": {"b": 1, "a": 2}' in raw[1][1]
    assert formats.read_records(source, FMT) == [record for record, _ in raw]
    formats.write_records(first, FMT, formats.read_records(source, FMT))
    after = formats.read_records(first, FMT)
    assert after[1]["zz_extra"] == {"b": 1, "a": 2}
    assert after[1]["defect"]["zz_inner"] == "kept"
    formats.write_records(second, FMT, after)
    assert first.read_bytes() == second.read_bytes()
    # known keys keep their fixed order; unknown keys follow, sorted
    assert list(after[1])[-3:] == ["defect", "zz_1", "zz_extra"]
    assert list(after[1]["defect"])[-2:] == ["places", "zz_inner"]


def test_text_holding_a_line_separator_character_stays_in_its_record(tmp_path):
    note = "first part\u2028second part"
    path = tmp_path / "s.jsonl"
    write_by_hand(path, [HEADER, {**clean(), "note": note}, planted()])
    assert "\u2028" in path.read_text(encoding="utf-8")  # raw, not escaped
    records = formats.read_records(path, FMT)
    assert len(records) == 3
    assert records[1]["note"] == note


def test_files_are_opened_only_by_the_raw_reader_and_the_writer():
    source = Path(formats.__file__).read_text(encoding="utf-8")
    assert source.count("open(") == 2
