"""The three working-file formats of the draw: candidate, rejection and draw record."""

from pathlib import Path

import pytest
from ftd import formats
from test_formats_case_list import edit, refused_by_writer_and_reader

CANDIDATE, REJECTION, DRAW = "ftd-candidate/1", "ftd-rejection/1", "ftd-draw/1"


def candidate():
    record = {"format": CANDIDATE, "package": "pkg-a", "task": "T2", "start_snapshot": "a" * 40}
    return {**record, "end_snapshot": "b" * 40, "changed_lines": 40, "files": ["src/a.py", "src/b c.py"]}


def rejection():
    return {"format": REJECTION, "package": "pkg-a", "task": "T2", "reason": "the snapshot is gone"}


def draw(use="scored"):
    slot = {"scored": ("c01", "planted", 1), "pilot": ("p1", "clean", None), "spare-pilot": ("p3", "planted", None)}
    case_id, kind, batch = slot.get(use, (None, None, None))
    record = {"format": DRAW, "seed": 7, "id": case_id, "use": use, "kind": kind, "batch": batch, "safety": False}
    return {**record, **{k: v for k, v in candidate().items() if k != "format"}, "note": None}


def spare():
    return draw("spare")


def pilot():
    return draw("pilot")


# name: (builder, path of the one value to change, new value)
REFUSED = {
    "candidate: empty files list": (candidate, ("files",), []),
    "candidate: a number in files": (candidate, ("files", 0), 3),
    "candidate: text in changed_lines": (candidate, ("changed_lines",), "40"),
    "candidate: empty package": (candidate, ("package",), ""),
    "candidate: unknown version string": (candidate, ("format",), "ftd-candidate/2"),
    "rejection: reason of spaces only": (rejection, ("reason",), "   "),
    "rejection: read as a candidate version 2": (rejection, ("format",), "ftd-candidate/2"),
    "draw: use outside its values": (draw, ("use",), "training"),
    "draw: spare with an id": (spare, ("id",), "c01"),
    "draw: scored with a null id": (draw, ("id",), None),
    "draw: scored with a null batch": (draw, ("batch",), None),
    "draw: pilot with a batch": (pilot, ("batch",), 1),
    "draw: text in safety": (draw, ("safety",), "false"),
    "draw: read as a candidate version 2": (draw, ("format",), "ftd-candidate/2"),
}


@pytest.mark.parametrize("name", sorted(REFUSED))
def test_bad_working_record_is_refused_by_writer_and_reader(tmp_path, name):
    builder, path, value = REFUSED[name]
    bad = edit(builder(), path, value)
    refused_by_writer_and_reader(tmp_path, builder()["format"], [bad], line=1)
    if value == "ftd-candidate/2":  # the unknown version string is refused as the format asked for, too
        with pytest.raises(formats.FormatError):
            formats.read_records(tmp_path / "r.jsonl", value)


def test_the_saved_candidate_list_is_sorted_and_holds_no_key_twice():
    saved = Path(formats.__file__).resolve().parent.parent / "draw" / "candidates.jsonl"
    keys = [(record["package"], record["task"]) for record in formats.read_records(saved, CANDIDATE)]
    assert keys and keys == sorted(set(keys))


VALID = {
    "candidate": [candidate()],
    "rejection": [rejection()],
    "draw": [draw(), pilot(), draw("spare-pilot"), spare(), {**draw("rejected"), "note": "the snapshot is gone"}],
}


@pytest.mark.parametrize("name", sorted(VALID))
def test_write_read_write_is_byte_identical(tmp_path, name):
    records = VALID[name]
    first, second, fmt = tmp_path / "1.jsonl", tmp_path / "2.jsonl", records[0]["format"]
    formats.write_records(first, fmt, records)
    read_back = formats.read_records(first, fmt)
    assert read_back == records
    formats.write_records(second, fmt, records)
    assert first.read_bytes() == second.read_bytes()
