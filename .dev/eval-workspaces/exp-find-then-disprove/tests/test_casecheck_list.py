"""The check of the case list and of the full set (`ftd/casecheck.py`, `check_list`)."""

import shutil

import pytest
import sample
from ftd import casecheck, formats

ASSIGNMENT = "pass" + "word" + ' = "' + "Zx9q" * 3 + '"'


def run(root, records, full=False, header=sample.HEADER):
    sample.write(root, records, header)
    return casecheck.check_list(root, full=full)


def codes(*args, **options):
    return sorted(refusal.code for refusal in run(*args, **options))


@pytest.fixture
def small(tmp_path):
    """Records in list order: p1, p2, p3, c01 (planted), c02 (clean)."""
    root = tmp_path / "cases"
    return root, sample.build(root)


@pytest.fixture
def full_set(tmp_path):
    """p1 to p3, then c01 to c15 planted (c01 to c05 security or data loss), then c16 to c30 clean."""
    root = tmp_path / "full"
    return root, sample.build(root, planted=15, clean=15, safety=5)


def no_check(*args):
    raise AssertionError("no case may be read or checked here")


def add(root, records, case_id, folder=True, **fields):
    case = {**sample.record(case_id, "clean", "scored"), **fields}
    records.append(case)
    if folder:
        sample.add_folder(root, case)


def rename(value):
    """Row: the last record (c02) gets another `id`; its folder is removed."""

    def change(root, records):
        shutil.rmtree(sample.folder_of(root, records[-1]))
        records[-1]["id"] = value

    return change


def pilot_named_c01(root, records):
    shutil.rmtree(sample.folder_of(root, records[0]))
    records[0]["id"] = "c01"


def third_of_one_package(root, records):
    add(root, records, "c03", package="pkg-c02", task="T2", note="the spares ran out")
    add(root, records, "c04", package="pkg-c02", task="T3", note="the spares ran out")


def moved_under_pilot(root, records):
    shutil.move(root / "scored" / "c02", root / "pilot" / "c02")


def no_scored_case_and_a_file_named_scored(root, records):
    del records[3:]
    shutil.rmtree(root / "scored")
    (root / "scored").write_text("x\n")


def linked_case_folder(root, records):
    outside = root.parent / "outside"
    shutil.move(root / "scored" / "c02", outside)
    (root / "scored" / "c02").symlink_to(outside, target_is_directory=True)


def header_only(root, records):
    del records[:]
    shutil.rmtree(root / "pilot")
    shutil.rmtree(root / "scored")


# name: (the change of the small set, every code that comes back)
ROWS = {
    "scored record named planted-01": (rename("planted-01"), ["bad-id"]),
    "scored record named c31": (rename("c31"), ["bad-id"]),
    "scored record named p1": (rename("p1"), ["bad-id"]),
    "pilot record named c01": (pilot_named_c01, ["bad-id"]),
    "id that is a number": (rename(7), ["bad-id"]),
    "id that is a list": (rename(["c02"]), ["bad-id"]),
    "second record with an id already seen": (
        lambda root, records: add(root, records, "c02", folder=False, package="its own"),
        ["repeated-id"],
    ),
    "package and task of an existing case": (
        lambda root, records: add(root, records, "c03", package="pkg-c02"),
        ["same-task"],
    ),
    "second scored record of a package, no note": (
        lambda root, records: add(root, records, "c03", package="pkg-c02", task="T2"),
        ["second-package-no-note"],
    ),
    "second scored record of a package, note of spaces": (
        lambda root, records: add(root, records, "c03", package="pkg-c02", task="T2", note="  "),
        ["second-package-no-note"],
    ),
    "third scored record of a package": (third_of_one_package, ["package-over-limit"]),
    "folder of a record removed": (lambda root, records: shutil.rmtree(root / "scored" / "c02"), ["no-folder"]),
    "scored case folder moved under pilot/": (moved_under_pilot, ["no-folder", "no-record"]),
    "case folder with no record": (
        lambda root, records: sample.add_folder(root, sample.record("c09", "clean", "scored")),
        ["no-record"],
    ),
    "stray file in the cases folder": (lambda root, records: (root / "notes.txt").write_text("x\n"), ["extra-file"]),
    "file under scored/": (lambda root, records: (root / "scored" / "notes.txt").write_text("x\n"), ["extra-file"]),
    "plain file named scored, no scored case": (no_scored_case_and_a_file_named_scored, ["extra-file"]),
    "case folder replaced by a link to a valid one": (linked_case_folder, ["extra-file", "no-folder"]),
    "list that holds only its header": (header_only, ["header-only"]),
}


@pytest.mark.parametrize("name", sorted(ROWS))
def test_one_change_of_the_set_gives_its_codes(small, name):
    root, records = small
    change, expected = ROWS[name]
    change(root, records)
    assert codes(root, records) == expected


def test_valid_sets_pass(small, full_set):
    assert run(*small) == []
    assert run(*full_set, full=True) == []


def test_pilot_cases_alone_pass_without_a_scored_folder(tmp_path):
    root = tmp_path / "cases"
    records = sample.build(root, planted=0, clean=0)
    assert not (root / "scored").exists()
    assert run(root, records) == []


def test_second_case_of_a_package_passes_with_a_note_and_pilots_are_not_counted(small):
    root, records = small
    add(root, records, "c03", package="pkg-c02", task="T2", note="the spares ran out")
    records[0].update(package="pkg-c02", task="T7")
    assert run(root, records) == []


def set_in(*path_and_value):
    """Secret row: put the built value at the keys given, into c01 when the keys start with defect, else into c02."""
    *path, last, text = path_and_value

    def change(root, records):
        holder = records[3] if path[:1] == ["defect"] else records[-1]  # c01 is the planted case
        for key in path:
            holder = holder[key]
        holder[last] = text.replace("VALUE", sample.secret_value())

    return change


def secret_key_name(root, records):
    records[-1][sample.secret_value()] = 1


def secret_note_and_bad_id(root, records):
    rename("c31")(root, records)
    records[-1]["note"] = sample.secret_value()


def secret_note_and_no_folder(root, records):
    shutil.rmtree(root / "scored" / "c02")
    records[-1]["note"] = sample.secret_value()


# name: (the change, the header, every code that comes back)
SECRETS = {
    "value in the header's stored line": (None, {**sample.HEADER, "origin": sample.secret_value()}, ["secret"]),
    "plain value in a note": (set_in("note", "VALUE"), sample.HEADER, ["secret"]),
    "double-quoted assignment in wrong_result": (set_in("defect", "wrong_result", ASSIGNMENT), sample.HEADER, ["secret"]),
    # after a line break the key is found only in the decoded text: the stored line has a letter n before it
    "key on the second line of original_lines": (set_in("defect", "original_lines", "one\nVALUE"), sample.HEADER, ["secret"]),
    "value as the name of an unknown key": (secret_key_name, sample.HEADER, ["secret"]),
    "value in the note of a record with a bad id": (secret_note_and_bad_id, sample.HEADER, ["bad-id", "secret"]),
    "value in the note of a record without its folder": (secret_note_and_no_folder, sample.HEADER, ["no-folder", "secret"]),
}


@pytest.mark.parametrize("name", sorted(SECRETS))
def test_secret_in_the_case_list_is_refused(small, name):
    root, records = small
    change, header, expected = SECRETS[name]
    if change:
        change(root, records)
    assert codes(root, records, header=header) == expected


def test_secret_sentence_names_the_list_and_the_line(small):
    root, records = small
    records[1]["note"] = sample.secret_value()  # the second record is on line 3 of the list
    (found,) = run(root, records)
    assert (found.code, found.case) == ("secret", "p2")
    assert found.sentence.startswith("case-list.jsonl line 3 ")


def shape_in_task(root, records, line):
    (root / "scored" / "c02" / "task.md").write_text(sample.TASK + line + "\n")
    return "task.md line 7 "


def shape_in_diff(root, records, line):
    (root / "scored" / "c02" / "change.diff").write_text(sample.DIFF.replace("+TWO", "+" + line))
    return "change.diff line 7 "


def shape_in_note(root, records, line):
    records[-1]["note"] = line
    return "case-list.jsonl line 6 "


PLACES = {"task.md": shape_in_task, "an added line of change.diff": shape_in_diff, "the note of its record": shape_in_note}
SHAPE_ROWS = [pytest.param(shape, place, id=f"{name} in {place}") for name, shape in sample.SHAPES.items() for place in PLACES]


@pytest.mark.parametrize("shape, place", SHAPE_ROWS)
def test_each_secret_shape_is_refused_in_each_place(small, shape, place):
    root, records = small
    value = sample.long_value()  # built here: never a parameter, so a failing run prints no value
    start = PLACES[place](root, records, shape.replace("VALUE", value))
    sample.refresh(root, records[-1])
    found = run(root, records)
    leak = any(value[at : at + 7] in refusal.sentence for refusal in found for at in range(len(value) - 6))
    result = [refusal.code for refusal in found], [refusal.sentence.startswith(start) for refusal in found], leak
    assert result == (["secret"], [True], False)


def test_no_part_of_an_unchecked_id_is_returned(small):
    root, records = small
    value = sample.secret_value()
    rename(value)(root, records)
    found = run(root, records)
    assert sorted(refusal.code for refusal in found) == ["bad-id", "secret"]
    texts = [text for refusal in found for text in (refusal.case, refusal.sentence)]
    assert not any(value[start : start + 7] in text for text in texts for start in range(len(value) - 6))


def test_bad_id_is_never_used_as_a_path(small, monkeypatch):
    root, records = small
    rename("../x")(root, records)
    (root / "x").mkdir()  # scored/../x: a folder the identifier would reach if it were used as a path
    del records[:4]  # only the record with the bad id is left, so no case at all may be read
    shutil.rmtree(root / "pilot")
    shutil.rmtree(root / "scored" / "c01")
    monkeypatch.setattr(casecheck, "check_case", no_check)
    monkeypatch.setattr(casecheck, "load_case", no_check)
    assert codes(root, records) == ["bad-id", "extra-file"]  # extra-file: the stray folder x


def test_fault_inside_a_case_comes_after_the_list_refusals(small):
    root, records = small
    (root / "notes.txt").write_text("x\n")
    (root / "scored" / "c02" / "task.md").write_text(sample.TASK + "x")
    assert [(refusal.code, refusal.case) for refusal in run(root, records)] == [("extra-file", "-"), ("changed-byte", "c02")]


def drop(index):
    def change(root, records):
        shutil.rmtree(sample.folder_of(root, records[index]))
        del records[index]

    return change


def make_planted(root, records):
    records[18]["defect"] = dict(sample.record("c16", "planted", "scored")["defect"])
    records[18]["kind"] = "planted"


def make_clean(root, records):
    del records[1]["defect"]
    records[1]["kind"] = "clean"


def safety(index, value):
    return lambda root, records: records[index]["defect"].update(safety=value)


# name: (the change of the full set, the code with full=True, whether the set passes without full)
FULL = {
    "29 scored cases": (drop(-1), "scored-count", True),
    "16 planted and 14 clean": (make_planted, "scored-count", True),
    "no spare pilot": (drop(2), "pilot-mix", True),
    "two clean pilots": (make_clean, "pilot-mix", True),
    "four security or data-loss defects": (safety(3, False), "safety-count", True),
    "six security or data-loss defects": (safety(8, True), "safety-count", True),
}


@pytest.mark.parametrize("name", sorted(FULL))
def test_full_set_rules(full_set, name):
    root, records = full_set
    change, code, passes_when_partial = FULL[name]
    change(root, records)
    assert codes(root, records, full=True) == [code]
    assert (run(root, records) == []) is passes_when_partial


@pytest.mark.parametrize("tail, error", [(b"{broken\n", formats.FormatError), (b"\xff\n", UnicodeDecodeError)])
def test_list_that_cannot_be_read_raises_and_gives_no_refusal(small, tail, error):
    root, records = small
    sample.write(root, records)
    with open(root / "case-list.jsonl", "ab") as handle:
        handle.write(tail)
    with pytest.raises(error):
        casecheck.check_list(root)


@pytest.mark.parametrize("linked", ["the list", "the cases folder", "the cases folder, typed with a trailing slash"])
def test_linked_list_or_cases_folder_raises_and_checks_no_case(small, monkeypatch, linked):
    root, records = small
    sample.write(root, records)
    target = root
    if linked == "the list":
        shutil.move(root / "case-list.jsonl", root.parent / "list.jsonl")
        (root / "case-list.jsonl").symlink_to(root.parent / "list.jsonl")
    else:
        target = root.parent / "link"
        target.symlink_to(root, target_is_directory=True)
    monkeypatch.setattr(casecheck, "check_case", no_check)
    with pytest.raises(OSError):
        casecheck.check_list(f"{target}/" if linked.endswith("slash") else target)
