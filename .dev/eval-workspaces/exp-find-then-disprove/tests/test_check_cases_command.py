"""The command that runs the checker (`check_cases.py`), started as a process."""

import subprocess
import sys
from pathlib import Path

import pytest
import sample

SCRIPT = Path(__file__).resolve().parent.parent / "check_cases.py"


def command(*arguments):
    return subprocess.run([sys.executable, str(SCRIPT), *map(str, arguments)], capture_output=True, text=True, check=False)


def test_small_set_passes_and_prints_the_count_of_its_cases(tmp_path):
    records = sample.build(tmp_path / "cases")
    result = command(tmp_path / "cases")
    assert (result.returncode, result.stdout, result.stderr) == (0, f"{len(records)} cases passed\n", "")


def test_small_set_is_refused_as_a_full_set(tmp_path):
    sample.build(tmp_path / "cases")
    result = command("--full", tmp_path / "cases")
    assert result.returncode == 1
    assert "scored-count" in result.stdout


def test_full_set_passes_as_a_full_set(tmp_path):
    sample.build(tmp_path / "cases", planted=15, clean=15, safety=5)
    assert command("--full", tmp_path / "cases").returncode == 0


def test_changed_byte_gives_one_line_that_starts_with_the_code_and_the_case(tmp_path):
    sample.build(tmp_path / "cases")
    (tmp_path / "cases" / "scored" / "c02" / "task.md").write_text(sample.TASK + "x")
    result = command(tmp_path / "cases")
    assert result.returncode == 1
    assert result.stdout.startswith("changed-byte c02 ")
    assert result.stdout.count("\n") == 1


def no_list(root):
    (root / "case-list.jsonl").unlink()


def broken_line(root):
    with open(root / "case-list.jsonl", "a") as handle:
        handle.write("{broken\n")


def not_utf8(root):
    with open(root / "case-list.jsonl", "ab") as handle:
        handle.write(b"\xff\n")


def list_is_a_folder(root):
    no_list(root)
    (root / "case-list.jsonl").mkdir()


def nested_too_deeply(root):
    with open(root / "case-list.jsonl", "a") as handle:
        handle.write("[" * 100000 + "\n")


# name: (the change of a valid small set, the arguments before the cases folder)
EXIT_2 = {
    "no case-list.jsonl": (no_list, []),
    "a list with a broken line": (broken_line, []),
    "a list that is not valid UTF-8": (not_utf8, []),
    "a case-list.jsonl that is a folder": (list_is_a_folder, []),
    "a list line nested too deeply": (nested_too_deeply, []),
    "an unknown option": (lambda root: None, ["--fast"]),
}


@pytest.mark.parametrize("name", sorted(EXIT_2))
def test_what_cannot_be_checked_exits_2_with_one_error_line(tmp_path, name):
    change, options = EXIT_2[name]
    sample.build(tmp_path / "cases")
    change(tmp_path / "cases")
    result = command(*options, tmp_path / "cases")
    assert (result.returncode, result.stdout) == (2, "")
    assert result.stderr.count("\n") == 1
    assert "Traceback" not in result.stderr
    # words of the script itself: Python's own message for a missing script also exits 2
    assert ("usage: check_cases.py" if options else "the case list cannot be read") in result.stderr


def test_no_part_of_an_invalid_id_is_printed(tmp_path):
    root, value = tmp_path / "cases", sample.secret_value()
    root.mkdir()
    sample.write(root, [{**sample.record("c01", "clean", "scored"), "id": value}])
    result = command(root)
    assert result.returncode == 1
    output = result.stdout + result.stderr
    assert not any(value[start : start + 7] in output for start in range(len(value) - 6))
