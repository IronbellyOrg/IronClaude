"""The recorder has exactly one writer of ``record.json`` under pytest-xdist (issue 1420, Task 6).

A real ``pytest -n 2 --ci-record <folder>`` runs on a small generated tree in a subprocess. The tree's own
``conftest.py`` loads the real hooks of ``tests/conftest.py`` (Task 5) with ``pytest_plugins``, and the child
gets the repository root in ``PYTHONPATH``, so the option is known and no stand-in is tested. The test is
skipped when xdist is missing: xdist is not in the ``dev`` extra, so run it locally with
``uv run --with pytest-xdist pytest tests/ci_support/test_record_xdist.py``; the big CI job installs xdist.
"""

from __future__ import annotations

import os
import subprocess
import sys
import textwrap
from pathlib import Path

import pytest

from tests.ci_support import record

REPO_ROOT = Path(__file__).resolve().parents[2]

REAL_CONFTEST = 'pytest_plugins = ["tests.conftest"]\n'

# The negative control: the writer rule "write whenever the environment variable is absent" (the rule
# of the first plan). The controller has no PYTEST_XDIST_WORKER, so it looks like a single process and
# overwrites the collected list of worker gw0 with its own empty one.
CONTROL_CONFTEST = REAL_CONFTEST + textwrap.dedent(
    """
        import os

        import pytest

        import tests.conftest as real
        from tests.ci_support.record import Recorder


        class EnvRuleRecorder(Recorder):
            @property
            def controller(self):
                return False

            @property
            def writes_record(self):
                return os.environ.get("PYTEST_XDIST_WORKER") is None

            def pytest_sessionfinish(self, session):
                self._write_timing()
                if self.writes_record:
                    self.collected = self.collected or []
                    self._write_record(first=False)


        @pytest.hookimpl(trylast=True)
        def pytest_configure(config):
            real._RECORDER = EnvRuleRecorder(config.getoption("--ci-record"), config)
        """
)

TREE = {
    "test_one.py": """
import pytest


def test_pass_one():
    pass


def test_fail_one():
    assert False


@pytest.mark.skip(reason="skipped on purpose")
def test_skip_one():
    pass
""",
    "test_two.py": """
import pytest


def test_pass_two():
    pass


def test_fail_two():
    assert False


@pytest.mark.skip(reason="skipped on purpose")
def test_skip_two():
    pass
""",
}

EXPECTED = {
    "test_one.py::test_fail_one": "failed",
    "test_one.py::test_pass_one": "passed",
    "test_one.py::test_skip_one": "skipped",
    "test_two.py::test_fail_two": "failed",
    "test_two.py::test_pass_two": "passed",
    "test_two.py::test_skip_two": "skipped",
}


def _run_tree(
    tmp_path: Path, name: str, conftest: str
) -> tuple[Path, subprocess.CompletedProcess]:
    tree = tmp_path / name
    tree.mkdir()
    (tree / "conftest.py").write_text(conftest, encoding="utf-8")
    for filename, body in TREE.items():
        (tree / filename).write_text(body, encoding="utf-8")
    folder = tmp_path / f"{name}-record"
    env = {k: v for k, v in os.environ.items() if not k.startswith("PYTEST_XDIST")}
    env["PYTHONPATH"] = str(REPO_ROOT)
    env["PYTHONDONTWRITEBYTECODE"] = "1"
    result = subprocess.run(
        [
            sys.executable,
            "-m",
            "pytest",
            "-n",
            "2",
            "--dist=loadfile",
            f"--ci-record={folder}",
            "-p",
            "no:cacheprovider",
            f"--rootdir={tree}",
            str(tree),
        ],
        cwd=tree,
        env=env,
        capture_output=True,
        text=True,
        timeout=300,
    )
    return folder, result


def _assert_one_writer(folder: Path) -> None:
    """The checks of Task 6: one record.json, the real list, one timing file per worker and no other."""
    assert sorted(p.name for p in folder.glob("record*")) == [record.RECORD_NAME]
    assert record.load_record(folder)["collected"] == sorted(EXPECTED), (
        "the controller overwrote the list"
    )
    assert sorted(p.name for p in record.timing_files(folder)) == [
        "timing-gw0.json",
        "timing-gw1.json",
    ]


def test_exactly_one_record_and_one_timing_file_per_worker_under_two_workers(tmp_path):
    pytest.importorskip("xdist")
    folder, result = _run_tree(tmp_path, "real", REAL_CONFTEST)
    assert result.returncode == 1, (
        result.stdout + result.stderr
    )  # two tests fail on purpose
    _assert_one_writer(folder)
    # the record is written by gw0, whose own option holds no worker count: the real count must be recorded
    assert record.load_record(folder)["workers"] == 2
    # every collected id has exactly one outcome, none is not-run, each executed id its real one
    assert record.merged_outcomes(folder) == EXPECTED
    for worker in ("gw0", "gw1"):
        assert (folder / f"timing-{worker}.json").read_text(encoding="utf-8").count(
            "outcome"
        ) >= 1


def test_the_environment_variable_rule_of_the_first_plan_would_fail_this_check(
    tmp_path,
):
    """Negative control: with "write whenever the variable is absent" the checks above must fail."""
    pytest.importorskip("xdist")
    folder, _result = _run_tree(tmp_path, "control", CONTROL_CONFTEST)
    with pytest.raises(AssertionError):
        _assert_one_writer(folder)
    assert record.load_record(folder)["collected"] == []
