"""The label format `ftd-label/1`, the check record `ftd-check/1` and the finished table."""

import pytest
from ftd import formats
from test_formats_case_list import DROP, edit, refused_by_writer_and_reader

LABEL, CHECK = "ftd-label/1", "ftd-check/1"


def label():
    record = {"format": LABEL, "study": "s1", "root_hash": "f" * 64, "case": "c01", "arm": "B"}
    record.update(repeat=2, finding="F1", question="catch", answer="unsure")
    return {**record, "reader": "r1", "date": "2026-12-25"}


def check(passed=True):
    file = None if passed else "cases/case-list.jsonl"
    record = {"format": CHECK, "study": "s1", "root_hash": "f" * 64, "moment": "before-call"}
    return {**record, "passed": passed, "first_differing_file": file}


def failed_check():
    return check(passed=False)


# name: (builder, path of the one value to change, new value)
REFUSED = {
    "label: unknown version string": (label, ("format",), "ftd-label/2"),
    "label: answer outside its values": (label, ("answer",), "maybe"),
    "label: question outside its values": (label, ("question",), "other"),
    "label: arm outside its values": (label, ("arm",), "C"),
    "label: repeat outside its values": (label, ("repeat",), 4),
    "label: true in repeat": (label, ("repeat",), True),
    "label: empty finding text": (label, ("finding",), ""),
    "label: empty study text": (label, ("study",), ""),
    "label: empty root_hash text": (label, ("root_hash",), ""),
    "label: empty case text": (label, ("case",), ""),
    "label: study of spaces only": (label, ("study",), "   "),
    "label: no reader key": (label, ("reader",), DROP),
    "check: unknown version string": (check, ("format",), "ftd-check/2"),
    "check: moment outside its values": (check, ("moment",), "later"),
    "check: failed with no file": (failed_check, ("first_differing_file",), None),
    "check: failed without the file key": (failed_check, ("first_differing_file",), DROP),
    "check: passed with a file named": (check, ("first_differing_file",), "SPEC.md"),
    "check: passed as a string": (check, ("passed",), "true"),
    "check: failed with a file name of spaces only": (failed_check, ("first_differing_file",), "  "),
}


@pytest.mark.parametrize("name", sorted(REFUSED))
def test_record_is_refused_by_writer_and_reader(tmp_path, name):
    builder, path, value = REFUSED[name]
    bad = edit(builder(), path, value)
    refused_by_writer_and_reader(tmp_path, builder()["format"], [bad], line=1)


@pytest.mark.parametrize("records", [[label()], [check(), failed_check()]], ids=["label", "check"])
def test_write_read_write_is_byte_identical(tmp_path, records):
    first, second, fmt = tmp_path / "1.jsonl", tmp_path / "2.jsonl", records[0]["format"]
    formats.write_records(first, fmt, records)
    read_back = formats.read_records(first, fmt)
    assert read_back == records
    formats.write_records(second, fmt, read_back)
    assert first.read_bytes() == second.read_bytes()


def test_the_table_holds_exactly_the_five_formats_and_the_three_working_file_formats():
    five = {"ftd-case-list/1", "ftd-finding/1", "ftd-repeat-row/1", "ftd-label/1", "ftd-check/1"}
    three = {"ftd-candidate/1", "ftd-rejection/1", "ftd-draw/1"}
    assert set(formats.FORMATS) == five | three
