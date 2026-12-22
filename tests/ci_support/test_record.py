"""The recorder (``tests/ci_support/record.py``) driven through pytester on a tiny tree (issue 1420, Task 4).

The inner tree's conftest creates a ``Recorder`` and calls its hooks; the real hooks of the repository
conftest are registered in Task 5. ``--rec-worker`` plays another xdist process (``gw1``), and the
tests never depend on the environment variable ``PYTEST_XDIST_WORKER`` of the process that runs them.
"""

from __future__ import annotations

import json
import os
import subprocess
import sys
from pathlib import Path

import pytest

from tests.ci_support import record

pytest_plugins = ["pytester"]

REPO_ROOT = Path(__file__).resolve().parents[2]

INNER_CONFTEST = """
from tests.ci_support.record import Recorder

RECORDER = None


def pytest_addoption(parser):
    parser.addoption("--rec", default=None)
    parser.addoption("--rec-worker", default=None)


def pytest_configure(config):
    global RECORDER
    folder = config.getoption("--rec")
    if folder:
        RECORDER = Recorder(folder, config, worker_id=config.getoption("--rec-worker"))


def pytest_deselected(items):
    if RECORDER:
        RECORDER.pytest_deselected(items)


def pytest_collectreport(report):
    if RECORDER:
        RECORDER.pytest_collectreport(report)


def pytest_collection_finish(session):
    if RECORDER:
        RECORDER.pytest_collection_finish(session)


def pytest_runtest_logreport(report):
    if RECORDER:
        RECORDER.pytest_runtest_logreport(report)


def pytest_sessionfinish(session):
    if RECORDER:
        RECORDER.pytest_sessionfinish(session)
"""

TREE = {
    "test_a": """
        import pytest

        @pytest.mark.alpha
        def test_a1():
            pass

        @pytest.mark.beta
        def test_a2():
            pass

        def test_a3():
            pass
    """,
    "test_b": """
        def test_b1():
            pass

        def test_b2():
            pass
    """,
    "test_skipmod": """
        import pytest

        pytest.skip("whole module skipped", allow_module_level=True)

        def test_never():
            pass
    """,
}

ALL_IDS = [
    "test_a.py::test_a1",
    "test_a.py::test_a2",
    "test_a.py::test_a3",
    "test_b.py::test_b1",
    "test_b.py::test_b2",
]


@pytest.fixture
def tree(pytester):
    pytester.makeini("[pytest]\nmarkers =\n    alpha\n    beta\n")
    pytester.makeconftest(INNER_CONFTEST)
    pytester.makepyfile(**TREE)
    return pytester


def _run(pytester, folder, *args):
    # `--rec=<folder>`: with a separate value an existing folder would be read as a path argument
    # before the inner conftest has registered the option.
    return pytester.runpytest(f"--rec={folder}", "-p", "no:cacheprovider", *args)


def test_collected_ids_are_sorted_complete_and_timed(tree, tmp_path):
    folder = tmp_path / "rec"
    result = _run(tree, folder)
    assert result.ret == 0
    body = record.load_record(folder)
    assert body["schema"] == record.SCHEMA
    assert body["collected"] == sorted(ALL_IDS)
    assert body["deselected"] == []
    assert body["skipped_files"] == ["test_skipmod.py"]
    assert body["counts"] == {"collected": 5, "deselected": 0}
    assert "outcome" not in json.dumps(body["counts"])
    timing = json.loads((folder / "timing-main.json").read_text(encoding="utf-8"))
    assert sorted(timing["items"]) == sorted(ALL_IDS)
    for entry in timing["items"].values():
        assert set(entry) == {"setup", "call", "teardown", "outcome"}
        assert all(isinstance(entry[k], float) for k in ("setup", "call", "teardown"))
        assert entry["outcome"] == "passed"
    assert set(record.merged_outcomes(folder).values()) == {"passed"}


def test_deselected_ids_land_with_their_marker_names(tree, tmp_path):
    by_marker = tmp_path / "m"
    _run(tree, by_marker, "-m", "alpha")
    body = record.load_record(by_marker)
    assert body["collected"] == ["test_a.py::test_a1"]
    ids = {d["id"]: d["markers"] for d in body["deselected"]}
    assert ids["test_a.py::test_a2"] == ["beta"]
    assert ids["test_a.py::test_a3"] == []
    assert body["args"]["markexpr"] == "alpha"

    by_keyword = tmp_path / "k"
    _run(tree, by_keyword, "-k", "not b2")
    body = record.load_record(by_keyword)
    assert [d["id"] for d in body["deselected"]] == ["test_b.py::test_b2"]
    assert body["args"]["keyword"] == "not b2"

    by_option = tmp_path / "d"
    _run(tree, by_option, "--deselect", "test_a.py::test_a3")
    body = record.load_record(by_option)
    assert [d["id"] for d in body["deselected"]] == ["test_a.py::test_a3"]
    assert body["args"]["deselect"] == ["test_a.py::test_a3"]
    assert "test_a.py::test_a3" not in body["collected"]

    combined = tmp_path / "all"
    _run(tree, combined, "-m", "not beta", "--deselect", "test_b.py::test_b1")
    body = record.load_record(combined)
    assert {d["id"] for d in body["deselected"]} == {
        "test_a.py::test_a2",
        "test_b.py::test_b1",
    }


def test_a_duplicated_id_across_two_runs_is_visible_when_records_are_combined(
    tree, tmp_path
):
    first, second = tmp_path / "one", tmp_path / "two"
    _run(tree, first, "-m", "alpha")
    _run(tree, second, "-k", "a1 or b1")
    records = [record.load_record(first), record.load_record(second)]
    assert record.duplicate_ids(records) == ["test_a.py::test_a1"]


def test_outcomes_and_seconds_are_recorded_per_item(pytester, tmp_path):
    pytester.makeconftest(INNER_CONFTEST)
    pytester.makepyfile(
        test_mix="""
        import pytest

        def test_ok():
            pass

        def test_bad():
            assert False

        @pytest.mark.skip(reason="no")
        def test_skipped():
            pass

        @pytest.mark.xfail(reason="known")
        def test_expected_failure():
            assert False
    """
    )
    folder = tmp_path / "mix"
    _run(pytester, folder)
    outcomes = record.merged_outcomes(folder)
    assert outcomes == {
        "test_mix.py::test_bad": "failed",
        "test_mix.py::test_expected_failure": "xfailed",
        "test_mix.py::test_ok": "passed",
        "test_mix.py::test_skipped": "skipped",
    }


def test_a_run_stopped_by_maxfail_gives_not_run_to_the_ids_that_never_ran(
    pytester, tmp_path
):
    pytester.makeconftest(INNER_CONFTEST)
    pytester.makepyfile(
        test_stop="""
        def test_1_fails():
            assert False

        def test_2_never_runs():
            pass

        def test_3_never_runs():
            pass
    """
    )
    folder = tmp_path / "stop"
    _run(pytester, folder, "--maxfail=1")
    assert record.merged_outcomes(folder) == {
        "test_stop.py::test_1_fails": "failed",
        "test_stop.py::test_2_never_runs": "not-run",
        "test_stop.py::test_3_never_runs": "not-run",
    }


def test_a_worker_other_than_gw0_writes_a_timing_file_and_no_collected_list(
    tree, tmp_path
):
    folder = tmp_path / "gw1"
    _run(tree, folder, "--rec-worker", "gw1")
    assert not (folder / record.RECORD_NAME).exists()
    assert (folder / "timing-gw1.json").is_file()


def test_gw0_writes_the_collected_list_and_its_own_timing_file(tree, tmp_path):
    folder = tmp_path / "gw0"
    _run(tree, folder, "--rec-worker", "gw0")
    assert record.load_record(folder)["collected"] == sorted(ALL_IDS)
    assert (folder / "timing-gw0.json").is_file()


def test_a_second_run_into_the_same_folder_fails_and_keeps_the_first_record(
    tree, tmp_path
):
    folder = tmp_path / "twice"
    _run(tree, folder)
    first = (folder / record.RECORD_NAME).read_bytes()
    first_timing = (folder / "timing-main.json").read_bytes()
    first_outcomes = record.merged_outcomes(folder)
    result = _run(tree, folder, "-k", "a1")
    assert result.ret != 0
    assert "RecordExistsError" in result.stdout.str() + result.stderr.str()
    assert (folder / record.RECORD_NAME).read_bytes() == first
    # the refused run holds no items: it must not replace the timing file the first run saved
    assert (folder / "timing-main.json").read_bytes() == first_timing
    assert record.merged_outcomes(folder) == first_outcomes


def test_a_worker_other_than_gw0_keeps_the_timing_file_of_an_earlier_run(
    tree, tmp_path
):
    folder = tmp_path / "gw1-twice"
    _run(tree, folder, "--rec-worker", "gw1")
    first_timing = (folder / "timing-gw1.json").read_bytes()
    _run(tree, folder, "-k", "a1", "--rec-worker", "gw1")
    assert (folder / "timing-gw1.json").read_bytes() == first_timing


def test_the_xdist_controller_writes_no_file_at_all(tmp_path):
    """The controller re-fires every worker report and never collects: it must record nothing (N-18)."""
    controller = record.Recorder(tmp_path / "ctl", controller=True)

    class _Report:
        nodeid = "t.py::a"
        when = "call"
        outcome = "passed"
        duration = 1.0
        skipped = False

    controller.pytest_runtest_logreport(_Report())
    controller.pytest_collection_finish(session=None)
    controller.pytest_sessionfinish(session=None)
    assert not (tmp_path / "ctl").exists()


def test_an_id_in_two_timing_files_is_refused(tmp_path):
    (tmp_path / record.RECORD_NAME).write_text(
        json.dumps({"collected": ["t.py::a"]}), encoding="utf-8"
    )
    entry = {
        "items": {
            "t.py::a": {"setup": 0.0, "call": 0.0, "teardown": 0.0, "outcome": "passed"}
        }
    }
    (tmp_path / "timing-gw0.json").write_text(json.dumps(entry), encoding="utf-8")
    (tmp_path / "timing-main.json").write_text(json.dumps(entry), encoding="utf-8")
    with pytest.raises(record.DuplicateOutcomeError):
        record.merged_outcomes(tmp_path)


def _repository_run(extra: list[str]) -> subprocess.CompletedProcess:
    """One pytest run of a small repository test file through the real ``tests/conftest.py`` hooks."""
    # The inner run is a single process: it must not inherit a worker flag or options such as ``-n`` from
    # the outer run's PYTEST_ADDOPTS.
    env = {
        k: v
        for k, v in os.environ.items()
        if k not in ("PYTEST_XDIST_WORKER", "PYTEST_ADDOPTS")
    }
    env["PYTHONDONTWRITEBYTECODE"] = "1"
    return subprocess.run(
        [
            sys.executable,
            "-m",
            "pytest",
            "tests/ci_support/test_lanes.py",
            "-p",
            "no:cacheprovider",
            *extra,
        ],
        cwd=REPO_ROOT,
        env=env,
        capture_output=True,
        text=True,
        timeout=300,
    )


@pytest.mark.parametrize(
    ("phases", "expected"),
    [
        ({"setup": ("skipped", False)}, "skipped"),
        ({"setup": ("skipped", True)}, "xfailed"),
        # a later fixture skipped the item, then the finalizer of an earlier fixture failed
        ({"setup": ("skipped", False), "teardown": ("failed", False)}, "error"),
        ({"setup": ("skipped", True), "teardown": ("failed", False)}, "error"),
        ({"setup": ("skipped", False), "teardown": ("passed", False)}, "skipped"),
        (
            {
                "setup": ("passed", False),
                "call": ("passed", False),
                "teardown": ("failed", False),
            },
            "error",
        ),
    ],
)
def test_a_failed_teardown_after_a_skipped_setup_is_an_error(phases, expected):
    assert record._item_outcome(phases) == expected


def test_the_worker_count_comes_from_the_worker_input_and_defaults_to_one(tmp_path):
    from types import SimpleNamespace

    def counted(workerinput, numprocesses):
        config = SimpleNamespace(
            workerinput=workerinput, option=SimpleNamespace(numprocesses=numprocesses)
        )
        return record.Recorder(tmp_path / "unused", config)._worker_count()

    assert (
        counted({"workerid": "gw0", "workercount": 4}, None) == 4
    )  # a worker: its own option holds none
    assert counted(None, 3) == 3  # the controller or a plain run with -n 3
    assert counted(None, "auto") == 1  # never a string in the record
    assert counted(None, None) == 1


def test_the_repository_conftest_records_only_when_the_option_is_set(tmp_path):
    folder = tmp_path / "real"
    plain = _repository_run([])
    assert plain.returncode == 0, plain.stdout + plain.stderr
    assert not folder.exists()

    recorded = _repository_run([f"--ci-record={folder}"])
    assert recorded.returncode == 0, recorded.stdout + recorded.stderr
    body = record.load_record(folder)
    assert (
        "tests/ci_support/test_lanes.py::test_fingerprint_is_stable_and_follows_the_bytes"
        in body["collected"]
    )
    assert [p.name for p in record.timing_files(folder)] == ["timing-main.json"]
    assert set(record.merged_outcomes(folder).values()) == {"passed"}
