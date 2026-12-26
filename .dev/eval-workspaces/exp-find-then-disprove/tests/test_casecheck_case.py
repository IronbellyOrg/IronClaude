"""The check of one saved case (`ftd/casecheck.py`, `check_case`)."""

from pathlib import Path

import pytest
import sample
from ftd import casecheck, formats

FOLDER = Path(casecheck.__file__).resolve().parent.parent
ONLY_CONTEXT = sample.DIFF_HEAD + "@@ -1,2 +1,2 @@\n one\n three\n"
ONLY_DELETED = sample.DIFF_HEAD + "@@ -1,3 +1,2 @@\n one\n-two\n three\n"
FILE_DELETED = "diff --git a/src/a.py b/src/a.py\n--- a/src/a.py\n+++ /dev/null\n@@ -1,2 +0,0 @@\n-one\n-two\n"
HEADING = "Acceptance criteria:\n"


def check(root, records, case):
    """Write the list, read it back raw and check the one case."""
    sample.write(root, records)
    pairs = formats.read_records_raw(root / "case-list.jsonl", formats.CASE_LIST)
    record, line = next(pair for pair in pairs[1:] if pair[0]["id"] == case["id"])
    found = casecheck.check_case(sample.folder_of(root, case), record, line)
    assert all(refusal.case == case["id"] for refusal in found)
    return found


def codes(root, records, case):
    return [refusal.code for refusal in check(root, records, case)]


def put(name, data, refresh=True):
    """Change: write one file of the case; by default its fingerprint is taken again."""

    def change(root, case):
        (sample.folder_of(root, case) / name).write_bytes(data.encode() if isinstance(data, str) else data)
        if refresh:
            sample.refresh(root, case)

    return change


def remove(name, leave_folder=False):
    def change(root, case):
        (sample.folder_of(root, case) / name).unlink()
        if leave_folder:
            (sample.folder_of(root, case) / name).mkdir()

    return change


def new_entry(name, folder=False):
    def change(root, case):
        path = sample.folder_of(root, case) / name
        path.mkdir() if folder else path.write_text("x\n")

    return change


def field(*path_and_value):
    """Change: set one value of the record, reached by the keys before it."""
    *path, last, value = path_and_value

    def change(root, case):
        holder = case
        for key in path:
            holder = holder[key]
        holder[last] = value

    return change


def place(**values):
    return field("defect", "places", 0, {"file": "src/a.py", "start": 2, "end": 2, **values})


@pytest.fixture
def case_set(tmp_path):
    root = tmp_path / "cases"
    records = sample.build(root)
    return root, records, {record["id"]: record for record in records}


# name: (the case to change: c01 is planted and c02 is clean, the change, the codes that come back)
REFUSED = {
    "one byte of task.md changed": ("c02", put("task.md", sample.TASK + "x", refresh=False), ["changed-byte"]),
    "one byte of change.diff changed": (
        "c02",
        put("change.diff", sample.DIFF.replace("TWO", "TWo"), refresh=False),
        ["changed-byte"],
    ),
    "task.md missing": ("c02", remove("task.md"), ["missing-file"]),
    "change.diff missing": ("c02", remove("change.diff"), ["missing-file"]),
    "task.md is a folder": ("c02", remove("task.md", leave_folder=True), ["missing-file"]),
    "an extra file": ("c02", new_entry("notes.txt"), ["extra-file"]),
    "an extra folder": ("c02", new_entry("more", folder=True), ["extra-file"]),
    "task.md is not valid UTF-8": ("c02", put("task.md", b"\xff\xfe" + sample.TASK.encode()), ["not-utf8"]),
    "a diff with no hunk": ("c02", put("change.diff", sample.DIFF_HEAD), ["no-hunk"]),
    "a hunk of context lines only": ("c02", put("change.diff", ONLY_CONTEXT), ["empty-diff"]),
    "a cut-short hunk": ("c02", put("change.diff", sample.DIFF.replace(" three\n", "")), ["cut-short-hunk"]),
    "a new-side path without b/": ("c02", put("change.diff", sample.DIFF.replace("+++ b/", "+++ ")), ["diff-path"]),
    "start_snapshot of 39 characters": ("c02", field("start_snapshot", "a" * 39), ["snapshot-id"]),
    "end_snapshot with an upper-case letter": ("c02", field("end_snapshot", "B" + "b" * 39), ["snapshot-id"]),
    "a snapshot that is a number": ("c02", field("start_snapshot", 7), ["snapshot-id"]),
    "no bullet under the heading": ("c02", put("task.md", HEADING + "\nNothing is asked.\n"), ["no-criterion"]),
    "no heading": ("c02", put("task.md", "# Task\n\n- The second line is upper case.\n"), ["no-criterion"]),
    "bullets only under a ### heading": ("c02", put("task.md", HEADING + "\n### Notes\n- a note\n"), ["no-criterion"]),
    "bullets only under a plain label": ("c02", put("task.md", HEADING + "Constraints:\n- keep it small\n"), ["no-criterion"]),
    # only the label is indented: its bullet starts at the left edge, like a criterion
    "bullets only under an indented label": (
        "c02",
        put("task.md", HEADING + "  Constraints:\n- keep it small\n"),
        ["no-criterion"],
    ),
    "empty reader": ("c02", field("ruling", "reader", ""), ["ruling-missing"]),
    "empty made_by": ("c02", field("ruling", "made_by", ""), ["ruling-missing"]),
    "empty date": ("c02", field("ruling", "date", ""), ["ruling-missing"]),
    "verdict of spaces only": ("c02", field("ruling", "verdict", "   "), ["ruling-missing"]),
    "verdict other than confirmed": ("c02", field("ruling", "verdict", "rejected"), ["ruling-not-confirmed"]),
    "empty date and a verdict other than confirmed": (
        "c02",
        lambda root, case: case["ruling"].update(date="", verdict="rejected"),
        ["ruling-missing", "ruling-not-confirmed"],
    ),
    "place in a file that is not in the diff": ("c01", place(file="src/b.py"), ["place-outside-diff"]),
    "place whose last line is not shown": ("c01", place(end=4), ["place-outside-diff"]),
    "place on context lines only": ("c01", place(start=1, end=1), ["place-no-added-line"]),
}


@pytest.mark.parametrize("case_id", ["c01", "c02"])
def test_valid_sample_case_passes(case_set, case_id):
    root, records, by_id = case_set
    assert check(root, records, by_id[case_id]) == []


def test_the_checker_imports_no_subprocess():
    source = Path(casecheck.__file__).read_text(encoding="utf-8")
    assert "import subprocess" not in source
    assert "from subprocess" not in source


@pytest.mark.parametrize("name", sorted(REFUSED))
def test_one_change_gives_its_refusal(case_set, name):
    root, records, by_id = case_set
    case_id, change, expected = REFUSED[name]
    change(root, by_id[case_id])
    assert codes(root, records, by_id[case_id]) == expected


# name: a change of the clean case c02 after which it still passes
PASSES = {
    "a diff that only deletes lines": put("change.diff", ONLY_DELETED),
    "a diff that deletes a whole file": put("change.diff", FILE_DELETED),
    "a reader equal to made_by": field("ruling", "made_by", "second-reader"),
    "an indented bullet before the top-level criterion": put("task.md", HEADING + "  - a sub point\n- The real one.\n"),
}


@pytest.mark.parametrize("name", sorted(PASSES))
def test_changed_case_still_passes(case_set, name):
    root, records, by_id = case_set
    PASSES[name](root, by_id["c02"])
    assert check(root, records, by_id["c02"]) == []


def measured(root, records, case):
    """Lines and bytes of the case as the size rule counts them (both sample files end in a newline)."""
    sample.refresh(root, case)
    sample.write(root, records)
    pairs = formats.read_records_raw(root / "case-list.jsonl", formats.CASE_LIST)
    line = next(line for record, line in pairs[1:] if record["id"] == case["id"])
    files = [(sample.folder_of(root, case) / name).read_bytes() for name in casecheck.FILES]
    return sum(data.count(b"\n") for data in files) + 1, sum(map(len, files)) + len(line.encode()) + 1


@pytest.mark.parametrize("index, limit, unit, code", [(0, 130, b"x\n", "over-lines"), (1, 24576, b" ", "over-bytes")])
def test_case_at_the_size_limit_passes_and_one_over_is_refused(case_set, index, limit, unit, code):
    root, records, by_id = case_set
    case = by_id["c02"]
    task = sample.folder_of(root, case) / "task.md"
    task.write_bytes(unit * (limit - measured(root, records, case)[index]) + task.read_bytes())
    assert measured(root, records, case)[index] == limit
    assert codes(root, records, case) == []
    task.write_bytes(unit + task.read_bytes())
    sample.refresh(root, case)  # the fingerprint is taken after the change, so no other code appears
    assert codes(root, records, case) == [code]


def with_value(name, text):
    return put(name, text.replace("VALUE", sample.secret_value()))


def both(*changes):
    return lambda root, case: [change(root, case) for change in changes]


# name: (the change of c02, the file that holds the value, its line number there, the codes that come back)
SECRETS = {
    "in task.md": (with_value("task.md", sample.TASK + "see VALUE\n"), "task.md", 7, ["secret"]),
    "on an added diff line, right after the marker": (
        with_value("change.diff", sample.DIFF.replace("+TWO", "+VALUE")),
        "change.diff",
        7,
        ["secret"],
    ),
    "in change.diff while task.md is missing": (
        both(with_value("change.diff", sample.DIFF.replace("+TWO", "+VALUE")), remove("task.md")),
        "change.diff",
        7,
        ["missing-file", "secret"],
    ),
}


@pytest.mark.parametrize("name", sorted(SECRETS))
def test_secret_is_refused_and_its_sentence_gives_only_file_and_line(case_set, name):
    root, records, by_id = case_set
    change, file_name, number, expected = SECRETS[name]
    change(root, by_id["c02"])
    found = check(root, records, by_id["c02"])
    assert [refusal.code for refusal in found] == expected
    sentence, value = found[-1].sentence, sample.secret_value()
    assert sentence.startswith(f"{file_name} line {number} ")
    assert not any(value[start : start + 7] in sentence for start in range(len(value) - 6))


def test_the_two_forms_of_a_line_are_the_line_and_the_line_without_its_first_character():
    assert casecheck.line_forms("+value") == ("+value", "value")


ORDINARY = ("token = get_token(request)", "password = None", "api_key = settings.API_KEY")
ORDINARY += ("secret_lines = casecheck.secret_lines(text)",)


def test_the_scan_takes_the_five_shapes_and_leaves_ordinary_lines():
    value = sample.long_value()
    taken = [casecheck.is_secret(shape.replace("VALUE", value)) for shape in sample.SHAPES.values()]
    left = [casecheck.is_secret(line) for line in ORDINARY]
    short = casecheck.is_secret(sample.SHAPES["bare assignment"].replace("VALUE", value[:15]))
    assert (taken, left, short) == ([True] * 5, [False] * 4, False)


def test_no_file_of_this_change_holds_text_a_secret_pattern_matches():
    files = [p for d in ("ftd", "tests", "draw") for p in (FOLDER / d).rglob("*") if p.is_file() and "__pycache__" not in p.parts]
    files += [*FOLDER.glob("*.py"), *(FOLDER / name for name in ("README.md", "TRIMMING.md") if (FOLDER / name).is_file())]
    assert len(files) > 8
    assert {p.name: n for p in files if (n := casecheck.secret_lines(p.read_text(encoding="utf-8")))} == {}


def test_two_faults_come_back_in_the_order_of_the_rules(case_set):
    root, records, by_id = case_set
    put("task.md", sample.TASK + "x", refresh=False)(root, by_id["c02"])
    field("ruling", "verdict", "rejected")(root, by_id["c02"])
    assert codes(root, records, by_id["c02"]) == ["changed-byte", "ruling-not-confirmed"]


def test_rules_take_plain_data_and_no_path():
    assert [code for code, _ in casecheck.size_rule(b"x\n" * 130, b"", "{}")] == ["over-lines"]
    ruling = {"reader": "r", "made_by": "m", "date": "", "verdict": "confirmed"}
    assert [code for code, _ in casecheck.ruling_rule(ruling)] == ["ruling-missing"]
    assert [code for code, _ in casecheck.place_rule([{"file": "a.py", "start": 1, "end": 1}], {})] == ["place-outside-diff"]
