"""The command that prepares the cases (`prepare_cases.py`), started as a process."""

import subprocess
import sys
from pathlib import Path

import pytest
import sample
from ftd import formats
from test_candidates import Repo, task, with_secret
from test_draw import key, many, reject
from test_trim import NO_RECORDS, PLAN, TEXT

SCRIPT = Path(__file__).resolve().parent.parent / "prepare_cases.py"


def command(*arguments):
    return subprocess.run([sys.executable, str(SCRIPT), *map(str, arguments)], capture_output=True, text=True, check=False)


def test_candidates_writes_the_list_prints_the_counts_and_gives_the_same_bytes_again(tmp_path):
    repo = Repo(tmp_path / "clone")
    task(repo)
    first, second = tmp_path / "1.jsonl", tmp_path / "2.jsonl"
    result = command("candidates", "--repo", repo.root, "--out", first)
    assert (result.returncode, result.stderr) == (0, "")
    counts = result.stdout.split("\n")
    assert counts[:4] == ["ledgers 1", "task-starts 2", "candidates 1", "packages-with-candidate 1"]
    assert len(counts) == 4 + 14 + 1 and "last-task 1" in counts
    assert [record["task"] for record in formats.read_records(first, "ftd-candidate/1")] == ["T1"]
    assert command("candidates", "--out", second, "--repo", repo.root).returncode == 0
    assert first.read_bytes() == second.read_bytes()


# name: the arguments, given the made-up clone, a folder that is no git repository and the output file
EXIT_2 = {
    "a --repo folder that is no git repository": lambda clone, plain, out: ["candidates", "--repo", plain, "--out", out],
    "a missing --out": lambda clone, plain, out: ["candidates", "--repo", clone],
    "an unknown sub-command": lambda clone, plain, out: ["other", "--repo", clone, "--out", out],
    "an unknown option": lambda clone, plain, out: ["candidates", "--fast", "--repo", clone, "--out", out],
}


@pytest.mark.parametrize("name", sorted(EXIT_2))
def test_what_cannot_be_run_exits_2_with_one_error_line_and_no_output_file(tmp_path, name):
    repo, plain, out = Repo(tmp_path / "clone"), tmp_path / "plain", tmp_path / "out.jsonl"
    task(repo)
    plain.mkdir()
    result = command(*EXIT_2[name](repo.root, plain, out))
    assert (result.returncode, result.stdout) == (2, "")
    assert result.stderr.count("\n") == 1 and result.stderr.startswith("prepare_cases.py: ")
    assert "Traceback" not in result.stderr
    assert not out.exists()


def test_no_part_of_a_refused_secret_is_in_the_output_of_the_command(tmp_path):
    repo, out = Repo(tmp_path / "clone"), tmp_path / "out.jsonl"
    task(repo, after=with_secret)
    result = command("candidates", "--repo", repo.root, "--out", out)
    output, value = result.stdout + result.stderr + out.read_text(encoding="utf-8"), sample.secret_value()
    found = [start for start in range(len(value) - 6) if value[start : start + 7] in output]
    assert (result.returncode, found) == (0, [])
    assert "secret-scan 1\n" in result.stdout


def saved(path, records, name="ftd-candidate/1"):
    formats.write_records(path, name, records)
    return path


def draw_command(tmp_path, out, found, *more):
    return command("draw", "--seed", 11, "--candidates", saved(tmp_path / "candidates.jsonl", found), "--out", out, *more)


def test_draw_writes_the_draw_file_prints_one_line_and_gives_the_same_bytes_again(tmp_path):
    first, second = tmp_path / "1.jsonl", tmp_path / "2.jsonl"
    result = draw_command(tmp_path, first, many(40))
    assert (result.returncode, result.stdout, result.stderr) == (0, "slots 33 packages-with-two-slots 0 spare 7 rejected 0\n", "")
    assert len(formats.read_records(first, "ftd-draw/1")) == 40
    assert draw_command(tmp_path, second, many(40)).returncode == 0
    assert first.read_bytes() == second.read_bytes()
    result = draw_command(tmp_path, first, many(32, doubled=1))
    assert (result.returncode, result.stdout) == (0, "slots 33 packages-with-two-slots 1 spare 0 rejected 0\n")


def test_draw_with_rejections_gives_the_same_bytes_again_and_refills_the_rejected_slot(tmp_path):
    first, second, base = tmp_path / "1.jsonl", tmp_path / "2.jsonl", tmp_path / "base.jsonl"
    assert draw_command(tmp_path, base, many(40)).returncode == 0
    gone = formats.read_records(base, "ftd-draw/1")[7]
    rejections = saved(tmp_path / "rejections.jsonl", [reject(gone)], "ftd-rejection/1")
    results = [draw_command(tmp_path, out, many(40), "--rejections", rejections) for out in (first, second)]
    assert [result.returncode for result in results] == [0, 0] and first.read_bytes() == second.read_bytes()
    assert results[0].stdout == "slots 33 packages-with-two-slots 0 spare 6 rejected 1\n"
    records = formats.read_records(first, "ftd-draw/1")
    assert (records[7]["id"], key(records[7]) != key(gone)) == (gone["id"], True)
    assert (records[-1]["use"], key(records[-1])) == ("rejected", key(gone))


def test_draw_that_fails_exits_1_with_one_line_and_leaves_the_output_file_as_it_was(tmp_path):
    out = tmp_path / "out.jsonl"
    out.write_text("kept\n")
    result = draw_command(tmp_path, out, many(16, per=2))
    assert (result.returncode, result.stdout, out.read_text()) == (1, "", "kept\n")
    assert result.stderr.count("\n") == 1 and result.stderr.startswith("prepare_cases.py: ")


def brackets(path):
    """Row: the file keeps its first line; its second line becomes 100,000 opening square brackets, too deep for the JSON reader."""
    first = path.read_text(encoding="utf-8").split("\n", 1)[0]
    path.write_text(first + "\n" + "[" * 100_000 + "\n", encoding="utf-8")


# name: the arguments, given the candidate file, the rejections file and the output file
DRAW_EXIT_2 = {
    "a seed that is not an integer": lambda c, r, out: ["--seed", "seven", "--candidates", c, "--out", out],
    "a missing candidate file": lambda c, r, out: ["--seed", 7, "--candidates", f"{c}.none", "--out", out],
    "a candidate file with a broken line": lambda c, r, out: [c.write_text("{broken\n"), "--seed", 7, "--candidates", c, "--out", out][1:],
    "an empty --rejections value": lambda c, r, out: ["--seed", 7, "--candidates", c, "--rejections", "", "--out", out],
}
TOO_DEEP = {
    "the candidate file": lambda c, r, out: [brackets(c), "--seed", 7, "--candidates", c, "--out", out][1:],
    "the rejections file": lambda c, r, out: [brackets(r), "--seed", 7, "--candidates", c, "--rejections", r, "--out", out][1:],
}


def refused_draw(tmp_path, arguments):
    found, out = saved(tmp_path / "candidates.jsonl", many(40)), tmp_path / "out.jsonl"
    rejections = saved(tmp_path / "rejections.jsonl", [reject(many(40)[0])], "ftd-rejection/1")
    result = command("draw", *arguments(found, rejections, out))
    assert (result.returncode, result.stdout) == (2, "")
    assert result.stderr.count("\n") == 1 and result.stderr.startswith("prepare_cases.py: ")
    assert "Traceback" not in result.stderr
    assert not out.exists()


@pytest.mark.parametrize("name", sorted(DRAW_EXIT_2))
def test_draw_input_that_cannot_be_read_exits_2_with_one_error_line_and_no_output_file(tmp_path, name):
    refused_draw(tmp_path, DRAW_EXIT_2[name])


@pytest.mark.parametrize("name", sorted(TOO_DEEP))
def test_draw_input_with_a_line_of_100000_brackets_exits_2_with_one_error_line(tmp_path, name):
    refused_draw(tmp_path, TOO_DEEP[name])


def trim_command(tmp_path, plan, *more):
    path = tmp_path / "plan.md"
    path.write_bytes(plan.encode())
    return command("trim", "--plan", path, *more)


def test_trim_writes_the_task_text_and_prints_the_removals_and_the_counts(tmp_path):
    out = tmp_path / "task.md"
    result = trim_command(tmp_path, PLAN, "--task", "T2", "--out", out)
    assert (result.returncode, result.stderr) == (0, "")
    assert result.stdout == "a2 artifacts\nk2 artifacts\ncriteria_removed 1 constraints_removed 1\n"
    assert out.read_bytes() == TEXT.encode()
    result = trim_command(tmp_path, NO_RECORDS, "--task", "T2", "--drop", "a2", "--drop", "k1", "--out", out)
    assert (result.returncode, result.stdout) == (0, "a2 person\nk1 person\ncriteria_removed 1 constraints_removed 1\n")
    text = out.read_text(encoding="utf-8")
    assert "green.md" not in text and "Only `src/a.py`" not in text and "- The second line of `src/a.py`" in text


def test_trim_with_no_criterion_left_exits_1_with_its_code_and_writes_no_file(tmp_path):
    out = tmp_path / "task.md"
    result = trim_command(tmp_path, PLAN, "--task", "T3", "--out", out)
    assert (result.returncode, result.stdout) == (1, "")
    assert result.stderr.count("\n") == 1 and result.stderr.startswith("prepare_cases.py: no-criterion: ")
    assert not out.exists()


# name: the arguments, given the plan file and the output file
TRIM_EXIT_2 = {
    "a missing plan file": lambda plan, out: ["--plan", f"{plan}.none", "--task", "T2", "--out", out],
    "a plan file that is not UTF-8": lambda plan, out: [plan.write_bytes(b"\xff\xfe"), "--plan", plan, "--task", "T2", "--out", out][1:],
    "a missing --task": lambda plan, out: ["--plan", plan, "--out", out],
}


@pytest.mark.parametrize("name", sorted(TRIM_EXIT_2))
def test_trim_that_cannot_start_exits_2_with_one_error_line_and_no_output_file(tmp_path, name):
    plan, out = tmp_path / "plan.md", tmp_path / "task.md"
    plan.write_bytes(PLAN.encode())
    result = command("trim", *TRIM_EXIT_2[name](plan, out))
    assert (result.returncode, result.stdout) == (2, "")
    assert result.stderr.count("\n") == 1 and result.stderr.startswith("prepare_cases.py: ")
    assert "Traceback" not in result.stderr
    assert not out.exists()
