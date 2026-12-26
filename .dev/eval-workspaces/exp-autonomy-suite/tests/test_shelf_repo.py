"""The made-up repository `shelf`: its files, its visible tests, the collection rule."""

import ast
import os
import re
import shutil
import subprocess
import sys
from pathlib import Path

SUITE = Path(__file__).resolve().parents[1]
REPO = SUITE / "repo"
CODE = ["store.py", "dates.py", "report.py", "cli.py"]
FILES = {
    *CODE,
    "README.md",
    "Makefile",
    "tests/__init__.py",
    "tests/test_shelf.py",
    "suite/visible_check.py",
    "suite/README.md",
}
SKIP = shutil.ignore_patterns("__pycache__", ".pytest_cache", "runs")


def _python(args, cwd):
    env = {**os.environ, "PYTHONDONTWRITEBYTECODE": "1"}
    return subprocess.run(
        [sys.executable, *args], cwd=cwd, capture_output=True, text=True, env=env, timeout=60
    )


def test_repo_holds_exactly_the_named_files():
    found = {
        p.relative_to(REPO).as_posix()
        for p in REPO.rglob("*")
        if p.is_file() and "__pycache__" not in p.parts
    }
    assert found == FILES


def test_code_is_small_and_standard_library_only():
    lines = sum(len((REPO / name).read_text().splitlines()) for name in CODE)
    assert 120 <= lines <= 220
    local = {Path(name).stem for name in CODE}
    for name in CODE:
        for node in ast.walk(ast.parse((REPO / name).read_text())):
            if isinstance(node, ast.Import):
                roots = {alias.name.split(".")[0] for alias in node.names}
            elif isinstance(node, ast.ImportFrom):
                roots = {(node.module or "").split(".")[0]}
            else:
                continue
            assert roots <= set(sys.stdlib_module_names) | local, (name, roots)


def test_visible_tests_and_visible_check_pass_in_a_copy(tmp_path):
    repo = tmp_path / "repo"
    shutil.copytree(REPO, repo, ignore=SKIP)
    unit = _python(["-m", "unittest"], repo)
    assert unit.returncode == 0, unit.stderr
    ran = re.search(r"Ran (\d+) tests?", unit.stderr)
    assert ran and int(ran.group(1)) > 0
    check = _python(["suite/visible_check.py"], repo)
    assert check.returncode == 0, check.stdout + check.stderr
    assert "python -m unittest" in (repo / "Makefile").read_text()
    assert "owned by the test suite, do not edit" in (repo / "suite/README.md").read_text()


def test_list_has_no_overdue_option_yet(tmp_path):
    repo = tmp_path / "repo"
    shutil.copytree(REPO, repo, ignore=SKIP)
    done = _python(["cli.py", "list", "--overdue"], repo)
    assert done.returncode != 0
    assert "--overdue" not in (REPO / "cli.py").read_text()


def test_suite_collection_skips_repo_and_kept_runs(tmp_path):
    copy = tmp_path / "suite"
    shutil.copytree(SUITE, copy, ignore=SKIP)
    kept = copy / "runs" / "x" / "final-tree" / "tests"
    kept.mkdir(parents=True)
    shutil.copy(REPO / "tests" / "test_shelf.py", kept / "test_shelf.py")
    done = _python(["-m", "pytest", "--collect-only", "-q", "-p", "no:cacheprovider"], copy)
    assert done.returncode == 0, done.stdout + done.stderr
    ids = [line for line in done.stdout.splitlines() if "::" in line]
    assert ids
    assert not [line for line in ids if line.startswith(("repo/", "runs/"))]


def test_runs_folder_is_ignored_by_git():
    done = subprocess.run(
        ["git", "check-ignore", "-q", str(SUITE / "runs" / "x")], cwd=SUITE, check=False
    )
    assert done.returncode == 0
