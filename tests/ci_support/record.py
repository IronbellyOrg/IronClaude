"""Opt-in recorder of what a pytest session collected, deselected and ran (issue 1420, schema ``ci-record/1``).

The recorder rides on the hooks of the ordinary run; it never collects a second time and never calls
``--collect-only``. Who writes what, also under pytest-xdist:

* ``record.json`` (the collected and deselected lists, the skipped files, the run identity) is written
  once, by the one process in which ``pytest_collection_finish`` fired and that is either not under
  xdist or the worker ``gw0``. The xdist controller never collects, so it writes nothing.
  The worker identity comes from ``config.workerinput``, not from the environment variable alone.
* ``timing-<worker>.json`` (seconds and outcome of every item that process ran) is written by every
  process that ran items: each worker, or the single process when xdist is not used. The controller
  re-fires the workers' reports, so it records none, which keeps every item counted once.
* ``record.json`` holds no outcomes: its writer sees only its own share of the reports under xdist.
  ``merged_outcomes`` builds the outcomes from the union of all timing files plus the collected list.

A second run into a folder that already holds ``record.json`` fails with ``RecordExistsError`` and
leaves the first file unchanged.
"""

from __future__ import annotations

import hashlib
import json
import os
import platform
import time
from collections.abc import Iterable
from pathlib import Path

SCHEMA = "ci-record/1"
TIMING_SCHEMA = "ci-timing/1"
RECORD_NAME = "record.json"
NOT_RUN = "not-run"


class RecordExistsError(RuntimeError):
    """The target folder already holds a ``record.json``; a second writer must not replace it."""


class DuplicateOutcomeError(ValueError):
    """One test id has a timing entry in two timing files of the same folder."""


def _sha256(path: Path) -> str | None:
    return hashlib.sha256(path.read_bytes()).hexdigest() if path.is_file() else None


def _item_outcome(phases: dict[str, tuple[str, bool]]) -> str:
    """The outcome of one item from its setup, call and teardown reports (outcome, wasxfail)."""
    setup, call, teardown = (
        phases.get("setup"),
        phases.get("call"),
        phases.get("teardown"),
    )
    if setup and setup[0] == "failed":
        return "error"
    if setup and setup[0] == "skipped":
        if teardown and teardown[0] == "failed":
            return "error"  # a finalizer of an earlier fixture failed after a later fixture skipped the item
        return "xfailed" if setup[1] else "skipped"
    if call is None:
        return NOT_RUN
    if call[0] == "failed":
        return "failed"
    if call[0] == "passed":
        result = "xpassed" if call[1] else "passed"
    else:
        result = "xfailed" if call[1] else "skipped"
    if teardown and teardown[0] == "failed":
        return "error"
    return result


class Recorder:
    """State and hook bodies of the recorder; ``tests/conftest.py`` holds the thin hook wrappers.

    ``worker_id`` and ``controller`` override the detection from ``config`` (used by the tests of
    this package to play another process); with ``config=None`` the recorder behaves as a single
    process that is not under xdist.
    """

    def __init__(
        self,
        folder,
        config=None,
        worker_id: str | None = None,
        controller: bool | None = None,
    ):
        self.folder = Path(folder)
        self.config = config
        self._forced_worker = worker_id
        self._forced_controller = controller
        self.collected: list[str] | None = None
        self.deselected: list[dict] = []
        self.skipped_files: list[str] = []
        self.items: dict[str, dict[str, tuple[str, bool, float]]] = {}
        self._started = time.time()
        self._first_result: float | None = None
        self._wrote_record = False

    # ----- who am I -----
    @property
    def worker(self) -> str | None:
        if self._forced_worker is not None:
            return self._forced_worker
        workerinput = getattr(self.config, "workerinput", None)
        return workerinput.get("workerid") if workerinput else None

    @property
    def controller(self) -> bool:
        if self._forced_controller is not None:
            return self._forced_controller
        if self.config is None:
            return False
        return (
            bool(self.config.pluginmanager.has_plugin("dsession"))
            and getattr(self.config, "workerinput", None) is None
        )

    @property
    def writes_record(self) -> bool:
        return not self.controller and self.worker in (None, "gw0")

    # ----- hook bodies -----
    def pytest_deselected(self, items) -> None:
        if self.controller:
            return
        for item in items:
            self.deselected.append(
                {
                    "id": item.nodeid,
                    "markers": sorted({m.name for m in item.iter_markers()}),
                }
            )

    def pytest_collectreport(self, report) -> None:
        """Keep a file whose collection was skipped as a whole (a module-level skip collects no id)."""
        if self.controller or not getattr(report, "skipped", False):
            return
        if report.nodeid.endswith(".py") and report.nodeid not in self.skipped_files:
            self.skipped_files.append(report.nodeid)

    def pytest_collection_finish(self, session) -> None:
        if self.controller:
            return
        self.collected = sorted(item.nodeid for item in session.items)
        if self.writes_record:
            self._write_record(first=True)

    def pytest_runtest_logreport(self, report) -> None:
        if self.controller:
            return
        if self._first_result is None:
            self._first_result = time.time()
        entry = self.items.setdefault(report.nodeid, {})
        entry[report.when] = (
            report.outcome,
            hasattr(report, "wasxfail"),
            float(report.duration),
        )

    def pytest_sessionfinish(self, session) -> None:
        if self.controller:
            return
        self._write_timing()
        if self._wrote_record:
            self._write_record(first=False)

    # ----- files -----
    def _args(self) -> dict:
        config = self.config
        if config is None:
            return {}
        return {
            "args": [str(a) for a in config.args],
            "markexpr": config.getoption("markexpr", default="") or "",
            "keyword": config.getoption("keyword", default="") or "",
            "deselect": [
                str(d) for d in (config.getoption("deselect", default=None) or [])
            ],
            "ignore": [
                str(p) for p in (config.getoption("ignore", default=None) or [])
            ],
            "ignore_glob": [
                str(p) for p in (config.getoption("ignore_glob", default=None) or [])
            ],
        }

    def _versions(self) -> dict:
        import pytest

        try:
            from importlib.metadata import version

            xdist = version("pytest-xdist")
        except Exception:
            xdist = None
        return {
            "python": platform.python_version(),
            "pytest": pytest.__version__,
            "xdist": xdist,
        }

    def _worker_count(self) -> int:
        """The number of xdist workers of this run, 1 without xdist.

        The record is written by worker gw0, whose own ``option.numprocesses`` is None; the count the
        controller started is in ``workerinput["workercount"]``.
        """
        workerinput = getattr(self.config, "workerinput", None) or {}
        count = workerinput.get("workercount") or getattr(
            getattr(self.config, "option", None), "numprocesses", None
        )
        return count if isinstance(count, int) and count > 0 else 1

    def _record_body(self) -> dict:
        from tests.ci_support import lanes

        env = os.environ
        support = Path(__file__).resolve().parent
        shard = env.get("CI_SHARD")
        return {
            "schema": SCHEMA,
            "commit": env.get("GITHUB_SHA"),
            "run_id": env.get("GITHUB_RUN_ID"),
            "run_attempt": env.get("GITHUB_RUN_ATTEMPT"),
            "job": env.get("GITHUB_JOB"),
            "lane": env.get("CI_LANE"),
            "shard": shard or None,
            "args": self._args(),
            "versions": self._versions(),
            "workers": self._worker_count(),
            "fingerprints": {
                "lanes": lanes.fingerprint(),
                "timings": _sha256(support / "timings.json"),
                "ledger": _sha256(support / "ledger.yaml"),
            },
            "collected": self.collected or [],
            "deselected": sorted(self.deselected, key=lambda d: d["id"]),
            "skipped_files": sorted(self.skipped_files),
            "counts": {
                "collected": len(self.collected or []),
                "deselected": len(self.deselected),
            },
            "elapsed_seconds": {
                "collection_to_first_result": (
                    round(self._first_result - self._started, 3)
                    if self._first_result
                    else None
                ),
                "session": round(time.time() - self._started, 3),
            },
        }

    def _write_record(self, first: bool) -> None:
        self.folder.mkdir(parents=True, exist_ok=True)
        path = self.folder / RECORD_NAME
        text = json.dumps(self._record_body(), indent=1, sort_keys=True) + "\n"
        if first:
            try:
                with open(path, "x", encoding="utf-8") as handle:
                    handle.write(text)
            except FileExistsError:
                raise RecordExistsError(
                    f"{path} already exists: a second run must not replace the record of the first; "
                    "use a new folder for every pytest run"
                ) from None
            self._wrote_record = True
        else:
            tmp = path.with_suffix(".json.tmp")
            tmp.write_text(text, encoding="utf-8")
            os.replace(tmp, path)

    def _write_timing(self) -> None:
        self.folder.mkdir(parents=True, exist_ok=True)
        name = f"timing-{self.worker or 'main'}.json"
        items = {}
        for nodeid, phases in sorted(self.items.items()):
            reports = {
                when: (outcome, xfail) for when, (outcome, xfail, _d) in phases.items()
            }
            items[nodeid] = {
                "setup": round(phases.get("setup", ("", False, 0.0))[2], 6),
                "call": round(phases.get("call", ("", False, 0.0))[2], 6),
                "teardown": round(phases.get("teardown", ("", False, 0.0))[2], 6),
                "outcome": _item_outcome(reports),
            }
        body = {
            "schema": TIMING_SCHEMA,
            "worker": self.worker or "main",
            "items": items,
        }
        # Never replace the timing file of an earlier run in a reused folder: the refused second run
        # (RecordExistsError) holds no items, and an empty file would turn the first run's tests into not-run.
        try:
            with open(self.folder / name, "x", encoding="utf-8") as handle:
                handle.write(json.dumps(body, indent=1, sort_keys=True) + "\n")
        except FileExistsError:
            pass


# ----- readers -----
def load_record(folder) -> dict:
    return json.loads((Path(folder) / RECORD_NAME).read_text(encoding="utf-8"))


def timing_files(folder) -> list[Path]:
    return sorted(Path(folder).glob("timing-*.json"))


def merged_outcomes(folder) -> dict[str, str]:
    """Outcome of every collected id: the union of all timing files, ``not-run`` for an id in none.

    An id with a timing entry in two files raises ``DuplicateOutcomeError`` (one item ran twice or a
    process that must not record did).
    """
    record = load_record(folder)
    seen: dict[str, str] = {}
    origin: dict[str, str] = {}
    for path in timing_files(folder):
        body = json.loads(path.read_text(encoding="utf-8"))
        for nodeid, entry in body.get("items", {}).items():
            if nodeid in seen:
                raise DuplicateOutcomeError(
                    f"{nodeid} has an outcome in both {origin[nodeid]} and {path.name}"
                )
            seen[nodeid] = entry["outcome"]
            origin[nodeid] = path.name
    return {nodeid: seen.get(nodeid, NOT_RUN) for nodeid in record["collected"]}


def duplicate_ids(records: Iterable[dict]) -> list[str]:
    """Ids collected by more than one of the given records, sorted."""
    counts: dict[str, int] = {}
    for record in records:
        for nodeid in set(record["collected"]):
            counts[nodeid] = counts.get(nodeid, 0) + 1
    return sorted(nodeid for nodeid, n in counts.items() if n > 1)
