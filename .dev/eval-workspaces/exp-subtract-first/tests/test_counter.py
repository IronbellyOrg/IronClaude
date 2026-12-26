"""Tests of counter.py and of the `counts` command. Every review file and repository is a throwaway under tmp_path."""

import hashlib
import json
import shutil
import subprocess
from pathlib import Path

import counter
import pytest
import run

A, B = ("a.py", "fam"), ("b.py", "fam")
UNKNOWN = "unknown"


def find(fid, at="a.py:10", family="fam", sev="blocking"):
    fam = f" family={family}" if family else ""
    return f'{fid} sev={sev} trigger=B1 ac=T1.AC1 at={at} anchor="x" chk=y,n,n,n{fam} fix=do it: the text'


def review(folder, name, *lines):
    path = folder / name
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text("\n".join(["start-sha tree-sha", *lines]) + "\n")
    return path


def state(root):
    """sha256 of every file under `root`: equal before and after a call means the call wrote nothing."""
    return {str(p): hashlib.sha256(p.read_bytes()).hexdigest() for p in sorted(root.rglob("*")) if p.is_file()}


@pytest.fixture
def three(tmp_path):
    return [review(tmp_path, f"r{i}.md", find(f"F{i}.1")) for i in (1, 2, 3)]


def test_the_third_fix_is_due_after_two_and_not_after_one_or_three(three):
    for files, count, is_due in ((three[:1], 1, []), (three[:2], 2, [A]), (three, 3, [])):
        counts = counter.same_place(files, ["t"])
        assert counts == {A: count} and counter.due(counts) == is_due


def test_three_different_places_are_never_due(tmp_path):
    files = [review(tmp_path, "1.md", find("F1.1")), review(tmp_path, "2.md", find("F2.1", family="other")),
             review(tmp_path, "3.md", find("F3.1", at="b.py:1"))]
    counts = counter.same_place(files, [])
    assert counts == {A: 1, ("a.py", "other"): 1, B: 1} and counter.due(counts) == []


def test_one_file_is_one_fix_and_only_blocking_lines_count(tmp_path):
    one = review(tmp_path, "1.md", find("F1.1"), find("F1.2", at="a.py:77"), find("F1.3", at="b.py:1", sev="minor"),
                 "A1 r1-1 F1.4 note a.py:3 ac=scope n,n,n,n a note", "F1.1 open", "F1.1 resolved")
    assert counter.same_place([one], []) == {A: 1}


def test_unknown_is_a_word_and_never_due(three, tmp_path):
    bare = review(tmp_path, "bare.md", find("F4.1", family=None), find("F4.2", family="other"), find("F4.3", at="b.py:1"))
    blurred = counter.same_place([*three[:2], bare, review(tmp_path, "b.md", find("F5.1", at="b.py:9"))], [])
    assert blurred == {A: UNKNOWN, ("a.py", ""): UNKNOWN, ("a.py", "other"): UNKNOWN, B: 2}  # another file keeps its number
    assert counter.due(blurred) == [B]
    whole = {A: UNKNOWN, ("", ""): UNKNOWN}
    assert counter.same_place([*three[:2], tmp_path / "absent.md"], []) == whole  # a path that does not exist
    assert counter.same_place(three[:2], ["t", None]) == whole  # a missing snapshot
    assert counter.same_place([], []) == {("", ""): UNKNOWN}
    assert counter.due(whole) == [] and counter.due({("", ""): UNKNOWN}) == []


def test_the_line_number_is_not_part_of_the_place(tmp_path):
    files = [review(tmp_path, f"{i}.md", find("F1.1", at=at))
             for i, at in enumerate(("a.py:10", "a.py:99", "a.py:128-134", "a.py:157,162"))]
    assert counter.same_place(files, []) == {A: 4}
    absolute = review(tmp_path, "abs.md", find("F9.1", at="/home/x/a.py:1"))
    assert counter.same_place([files[0], absolute], []) == {A: UNKNOWN, ("", ""): UNKNOWN}
    assert counter.next_fix(absolute, []) == UNKNOWN
    dotted = [review(tmp_path, f"d{i}.md", find("F1.1", at=at)) for i, at in enumerate(("./a.py:1", "a.py:2"))]
    assert counter.same_place(dotted, []) == {A: 2}  # one file written two ways is one place
    for drive in ("C:/work/a.py:12", "C:\\work\\a.py:12"):  # a path with a drive letter is absolute too
        assert counter.next_fix(review(tmp_path, "drive.md", find("F9.2", at=drive)), []) == UNKNOWN


def test_fields_inside_quoted_text_or_the_fix_text_are_not_read(tmp_path):
    quoted = ('F1.1 sev=blocking ac=scope anchor="see at=b.py:9 and family=wrong there" chk=n,n,n,y family=fam'
              " fix=use at=c.py:1 family=other: text")
    assert counter.same_place([review(tmp_path, "1.md", quoted)], []) == {("", ""): UNKNOWN}  # no at= field of its own
    real = quoted.replace("ac=scope", "ac=scope at=a.py:5")
    assert counter.same_place([review(tmp_path, "2.md", real)], []) == {A: 1}
    assert counter.next_fix(review(tmp_path, "3.md", real), []) == {A}
    minor = 'F1.2 sev=minor at=b.py:1 anchor="was sev=blocking before" family=fam fix=say sev=blocking again: text'
    assert counter.same_place([review(tmp_path, "4.md", minor, find("F1.3"))], []) == {A: 1}


def test_the_file_only_count_ignores_the_family(tmp_path):
    files = [review(tmp_path, "1.md", find("F1.1")), review(tmp_path, "2.md", find("F2.1", family="other")),
             review(tmp_path, "3.md", find("F3.1", at="b.py:1", family=None))]
    assert counter.same_place(files, [], family=False) == {("a.py", ""): 2, ("b.py", ""): 1}
    assert counter.next_fix(files[2], [], family=False) == {("b.py", "")}


def test_next_fix_reads_findings_and_status_lines(tmp_path):
    first = review(tmp_path, "review-1.md", find("F5.1", at="b.py:1"), find("F6.1", at="c.py:1"))
    repair = review(tmp_path, "repair-2-1.md", find("F3.1"), find("F2.1", at="d.py:1"))

    def next_fix(*lines):
        return counter.next_fix(review(tmp_path, "review-2.md", *lines), [first, repair])

    assert next_fix("F3.1 open") == {A}  # a failed repair
    assert next_fix("F2.1 resolved") == set()  # a repair that passed
    assert next_fix(find("F4.1"), "F4.1 resolved") == {A}  # a status appended after the replayed moment
    assert next_fix("F5.1 regressed (see notes)") == {B}  # a status line only: looked up in the first review
    assert next_fix("F6.1 open", "F6.1 resolved") == {("c.py", "fam")}
    assert next_fix("F5.1: open") == {B} and next_fix("F2.1: resolved") == set()  # a colon after the id
    assert next_fix(find("F4.1").replace("F4.1 ", "F4.1: ")) == {A}
    assert next_fix("F7.1 open") == UNKNOWN  # an id found in no file
    assert next_fix(find("F8.1"), find("F8.2", at="b.py:2")) == {A, B}  # two open findings, two places
    assert next_fix(find("F8.1", family=None)) == UNKNOWN
    assert counter.next_fix(tmp_path / "absent.md", [first]) == UNKNOWN


def test_the_counter_is_pure(three, tmp_path):
    source = Path(counter.__file__).read_text()
    assert not any(word in source for word in ("import subprocess", "import os", "open(", "write_text"))
    before = state(tmp_path)
    counter.due(counter.same_place([*three, tmp_path / "absent.md"], [None]))
    counter.next_fix(three[0], three[1:])
    assert state(tmp_path) == before


PKG = "TASK-WF-x-1"
HOME = f".dev/tasks/to-do/{PKG}"
BASE = {"pkg/a.py": "a\n", "tests/test_a.py": "t\n"}
FAILED = {"pkg/a.py": "a\nb\n", "tests/test_a.py": "t\nu\nv\n", "notes.md": "n\n"}  # 4 added: 1 code, 2 tests
RECORDS = {f"{HOME}/progress.md": "l\n", f"{HOME}/artifacts/retries/T1/attempt.md": "r\n",
           f"{HOME}/artifacts/retries/T1_brief-3.md": "b\n", f"{HOME}/artifacts/retries/T1/deep/x.md": "x\n"}
DELIVERED = {".dev/issues/9/note.md": "d\n", f"{HOME}/artifacts/evidence/progress.md": "e\nf\n"}
ACCEPTED = {**BASE, **RECORDS, **DELIVERED}  # only the 3 lines of the two delivered files count
FAILED_REPAIR = {"review-1.md": [find("F1.1")], "repair-2-1.md": [find("F2.1")], "review-2.md": ["F2.1 open"]}


def git(repo, *args):
    return subprocess.run(["git", "-C", str(repo), *args], check=True, capture_output=True, text=True).stdout.strip()


def tree(repo, files):
    """Id of a snapshot in the throwaway repository that holds exactly `files`."""
    for old in [p for p in repo.iterdir() if p.name != ".git"]:
        shutil.rmtree(old) if old.is_dir() else old.unlink()
    for name, body in files.items():
        (repo / name).parent.mkdir(parents=True, exist_ok=True)
        (repo / name).write_text(body)
    git(repo, "add", "-A", "-f")
    return git(repo, "write-tree")


def listing(frozen, *rows):
    head = ["package", "task", "start_tree", "failed_tree", "accepted_tree"]
    (frozen / "snapshot-list.tsv").write_text("".join("\t".join(row) + "\n" for row in (head, *rows)))


@pytest.fixture
def world(tmp_path):
    """A throwaway repository with three snapshots, a frozen folder that lists two cases (the first one drawn)
    and the review folder of the first case: (repo, frozen, review folder, the three snapshot ids)."""
    repo, frozen = tmp_path / "repo", tmp_path / "frozen"
    repo.mkdir()
    frozen.mkdir()
    git(repo, "init", "-q")
    ids = [tree(repo, files) for files in (BASE, FAILED, ACCEPTED)]
    tree(repo, {})
    listing(frozen, [PKG, "1", *ids], [PKG, "2", *ids])
    (frozen / "cases.json").write_text(json.dumps({"cases": {f"{PKG}/T1": {}}}))
    folder = repo / HOME / "artifacts/retries/T1"
    for name, lines in FAILED_REPAIR.items():
        review(folder, name, *lines)
    return repo, frozen, folder, ids


def table(capsys, repo, frozen):
    assert run.counts(repo, frozen) == 0
    return [line.split("\t") for line in capsys.readouterr().out.splitlines()]


def test_counts_prints_one_row_per_listed_case(world, capsys):
    repo, frozen, _, _ = world
    rows = table(capsys, repo, frozen)
    # the run's own records in the accepted snapshot (ledger, retries files, brief) are not in its total of 3
    assert rows[1] == [f"{PKG}/T1", "drawn", "4 (1/2)", "3 (0/0)", "2", "1", "0", "2/1", ""]
    assert rows[2][:4] == [f"{PKG}/T2", "-", "4 (1/2)", "3 (0/0)"] and rows[2][4] == UNKNOWN
    assert len(rows) == 5 and rows[3][0].startswith("2 rows; same place known in 1, due in 1 of them; file only")
    assert rows[4][0].startswith("Limit: ")


def test_repair_shapes_and_files_of_other_names_or_later_rounds(world, capsys):
    repo, frozen, folder, _ = world
    failed_repair = table(capsys, repo, frozen)
    for name in ("prompt-1-1.md", "review-3.md", "repair-3-1.md", "repair-2-x.md"):
        review(folder, name, find("F9.1"))
    assert table(capsys, repo, frozen) == failed_repair
    review(folder, "review-2.md", "F2.1 resolved")  # the repair passed: two earlier fixes, none due
    assert table(capsys, repo, frozen)[1][4:8] == ["2", "0", "0", "2/0"]


def test_an_empty_leftover_folder_does_not_hide_the_reviews(world, capsys):
    repo, frozen, _, _ = world
    before = table(capsys, repo, frozen)
    (repo / ".dev/tasks/done" / PKG).mkdir(parents=True)  # the package was moved and an empty folder stayed behind
    assert table(capsys, repo, frozen) == before
    (repo / ".dev/tasks/done" / PKG / "artifacts/retries/T1").mkdir(parents=True)  # or an empty review folder
    assert table(capsys, repo, frozen) == before


def test_a_missing_snapshot_prints_words_and_the_other_rows(world, capsys):
    repo, frozen, _, ids = world
    listing(frozen, [PKG, "1", ids[0], ids[1], "none"], [PKG, "1", ids[0], "0" * 39 + "1", ids[2]], [PKG, "1", *ids])
    rows = table(capsys, repo, frozen)
    assert rows[1][2:8] == ["4 (1/2)", "missing", UNKNOWN, UNKNOWN, UNKNOWN, UNKNOWN]
    assert rows[1][8] == "accepted snapshot none"
    assert rows[2][2:5] == ["missing", "3 (0/0)", UNKNOWN] and rows[2][8] == "failed snapshot missing"
    assert rows[3][4:8] == ["2", "1", "0", "2/1"]


def test_a_missing_review_gives_unknown_and_a_note(world, capsys):
    repo, frozen, folder, _ = world
    (folder / "review-1.md").unlink()
    review(folder.parent / "T2", "review-1.md", find("F1.1"))
    rows = table(capsys, repo, frozen)
    assert rows[1][4] == UNKNOWN and "review-1.md missing" in rows[1][8]
    assert rows[2][4:9] == ["1", UNKNOWN, "0", "1/unknown", "review-2.md missing"]
    review(folder, "review-1.md", find("F1.1", family=None))
    assert table(capsys, repo, frozen)[1][4:9] == [UNKNOWN, UNKNOWN, UNKNOWN, "2/1", "finding without family="]
    (folder / "review-2.md").unlink()  # two causes in one row: each unknown keeps its own reason
    assert table(capsys, repo, frozen)[1][7:9] == ["2/unknown", "review-2.md missing, finding without family="]
    review(folder, "review-2.md", "F7.7 open")  # an id found in no file, and a first review without a snapshot
    listing(frozen, [PKG, "1", *world[3]], [PKG, "1", world[3][0], "none", world[3][2]])
    rows = table(capsys, repo, frozen)
    assert rows[1][8] == "finding without family=, the next fix cannot be read from review-2.md"
    assert rows[2][8] == "failed snapshot none"  # every figure of this row is unknown for that one reason
    listing(frozen, ["TASK-WF-absent-1", "1", "none", "none", "none"])
    assert table(capsys, repo, frozen)[1][8].endswith("no review folder")


def test_an_absent_or_broken_input_file_prints_no_table(world, capsys):
    repo, frozen, _, _ = world
    (frozen / "snapshot-list.tsv").write_text("package\ttask\tstart_tree\tfailed_tree\taccepted_tree\nonly\tfour\tfields\there\n")
    for absent in (None, "snapshot-list.tsv", "cases.json"):
        if absent:
            (frozen / absent).rename(frozen / "kept")
        assert run.counts(repo, frozen) == 2
        said = capsys.readouterr()
        assert said.out == "" and "error:" in said.err and (absent or "five fields") in said.err
        if absent:
            (frozen / "kept").rename(frozen / absent)


def test_counts_writes_nothing(world, tmp_path, capsys):
    repo, frozen, _, _ = world
    before = state(tmp_path)  # the repository and its .git folder are inside tmp_path
    run.counts(repo, frozen)
    assert state(tmp_path) == before
