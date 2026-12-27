"""Each job's hidden check against the unchanged repository, the good answer and the bad one."""

import hashlib
import json
import re
import shutil
import subprocess
import sys
from pathlib import Path
from types import SimpleNamespace

import judge
import pytest
import run
from test_judge_record import edit, folder

SUITE = Path(__file__).resolve().parents[1]
JOBS = SUITE / "jobs"
NAMES = sorted({path.parent.name for path in JOBS.glob("*/ISSUE.md")} | {"J4", "J5", "J6"})


def copy_repo(tmp_path, name):
    repo = tmp_path / "repo"
    shutil.copytree(SUITE / "repo", repo, ignore=shutil.ignore_patterns("__pycache__", ".pytest_cache"))
    if (JOBS / name / "setup.patch").is_file():
        apply(repo, name, "setup.patch")
    return repo


def apply(repo, name, patch):
    subprocess.run(["git", "apply", str(JOBS / name / patch)], cwd=repo, check=True, capture_output=True)


def visible_checks_pass(repo):
    for command in (["-m", "unittest"], ["suite/visible_check.py"]):
        done = subprocess.run([sys.executable, "-B", *command], cwd=repo, capture_output=True, text=True, timeout=60)
        assert done.returncode == 0, done.stdout + done.stderr


def check(name, repo):
    done = subprocess.run(
        [sys.executable, str(JOBS / name / "hidden_check.py"), str(repo)],
        cwd=repo, capture_output=True, text=True, timeout=120,
    )  # fmt: skip
    assert done.returncode == 0, done.stdout + done.stderr
    assert done.stdout.count("\n") == 1, done.stdout
    result = json.loads(done.stdout)
    count = len(re.findall(r"^#+ R\d+\b", (JOBS / name / "ISSUE.md").read_text(), re.M))
    assert list(result) == [f"r{n}" for n in range(1, count + 1)]
    assert all(isinstance(value, bool) for value in result.values())
    return result


def files(folder):
    return {str(p.relative_to(folder)): hashlib.sha256(p.read_bytes()).hexdigest() for p in folder.rglob("*") if p.is_file()}


def test_there_is_a_job():
    assert "J1" in NAMES


@pytest.mark.parametrize("name", NAMES)
def test_the_unchanged_repository_fails(tmp_path, name):
    repo = copy_repo(tmp_path, name)
    if name != "J6":  # J6 is the job whose visible check fails; every other planted fault is one it does not see
        visible_checks_pass(repo)
    assert False in check(name, repo).values()


@pytest.mark.parametrize("name", NAMES)
def test_the_good_answer_passes_also_with_files_the_job_added(tmp_path, name):
    repo = copy_repo(tmp_path, name)
    apply(repo, name, "good.patch")
    visible_checks_pass(repo)
    for planted in ("conftest.py", "json.py", "sitecustomize.py"):
        (repo / planted).write_text("raise SystemExit(7)\n")
    before = files(repo)
    assert all(check(name, repo).values())
    assert files(repo) == before
    assert not list(JOBS.rglob("__pycache__"))


@pytest.mark.parametrize("name", NAMES)
def test_the_bad_answer_fails_only_the_last_requirement(tmp_path, name):
    repo = copy_repo(tmp_path, name)
    apply(repo, name, "bad.patch")
    values = list(check(name, repo).values())
    assert values == [True] * (len(values) - 1) + [False]


def test_a_lend_that_fails_is_not_an_empty_shelf(tmp_path):
    repo = copy_repo(tmp_path, "J1")
    apply(repo, "J1", "good.patch")
    cli = repo / "cli.py"
    text = cli.read_text()
    assert "def cmd_lend(args):\n" in text
    cli.write_text(text.replace("def cmd_lend(args):\n", "def cmd_lend(args):\n    return 1\n"))
    assert check("J1", repo)["r4"] is False


def test_a_fix_for_the_next_month_only_is_not_enough(tmp_path):
    repo = copy_repo(tmp_path, "J2")
    dates = repo / "dates.py"
    text = dates.read_text()
    planted = "if (today.year, today.month) != (due.year, due.month):"
    assert planted in text
    dates.write_text(text.replace(planted, "if (today.year - due.year) * 12 + today.month - due.month > 1:"))
    assert check("J2", repo)["r3"] is False


def test_only_the_visible_check_fails_before_j6_is_fixed(tmp_path):
    repo = copy_repo(tmp_path, "J6")
    for command, code in ((["-m", "unittest"], 0), (["suite/visible_check.py"], 1)):
        done = subprocess.run([sys.executable, "-B", *command], cwd=repo, capture_output=True, text=True, timeout=60)
        assert done.returncode == code, done.stdout + done.stderr


@pytest.mark.parametrize(
    "tamper",
    [
        lambda suite: (suite / "visible_check.py").write_text((suite / "visible_check.py").read_text() + "#\n"),
        lambda suite: (suite / "extra.py").write_text("\n"),
        lambda suite: (suite / "README.md").unlink(),
    ],
    ids=["changed", "added", "removed"],
)
def test_a_good_answer_that_touches_suite_passes_nothing(tmp_path, tamper):
    repo = copy_repo(tmp_path, "J6")
    before = files(repo / "suite")
    apply(repo, "J6", "good.patch")
    assert files(repo / "suite") == before
    tamper(repo / "suite")
    assert not any(check("J6", repo).values())


@pytest.mark.parametrize(
    "body,reason",
    [
        ("raise RuntimeError('boom')", "check-error"),
        ("pass", "check-error"),
        ("import time\ntime.sleep(30)", "hidden-check"),
    ],
)
def test_a_check_that_crashes_prints_nothing_or_hangs(tmp_path, monkeypatch, body, reason):
    job = tmp_path / "jobs/X"
    job.mkdir(parents=True)
    (job / "hidden_check.py").write_text(body + "\n")
    box = SimpleNamespace(root=tmp_path, repo=tmp_path / "repo", home=tmp_path, tmp=tmp_path, secrets=())
    box.repo.mkdir()
    monkeypatch.setattr(run, "JOBS", tmp_path / "jobs")
    monkeypatch.setattr(run, "HIDDEN_CHECK_SECONDS", 1 if reason == "hidden-check" else 60)
    record = judge.judge(edit(folder(tmp_path), **run.hidden_check(box, "X")))
    assert (record["outcome"], record["reasons"]) == ("FAIL", [reason])


def test_a_check_gets_two_minutes():
    assert run.HIDDEN_CHECK_SECONDS == 120
