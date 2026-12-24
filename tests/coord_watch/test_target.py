"""The coordinator-Run lookup of the watcher (issue 1347, follow-up).

``find_coordinator_run`` reads the origin remote with ``git -C <root> remote get-url origin`` and the
Runs with ``orchestration run-list``, a page at a time. Both are patched here, so no process starts and no
real Orca is touched.
"""

from __future__ import annotations

import json
import subprocess
import time
from types import SimpleNamespace

import pytest

from superclaude.cli.coord_watch import target
from superclaude.cli.engine import contract, orca
from superclaude.cli.engine.contract import ModuleContext

COORD = "run_aaaaaaaaaaaa"
ORIGIN = "https://github.com/IronbellyOrg/IronClaude.git\n"
MATCH = {"id": COORD, "objective": "COORD-IronClaude: relay"}
FIVE = [
    {"id": f"run_{n:012x}", "objective": f"worker {n}"} for n in range(1, 6)
]  # the 5 Runs of a scan


class Host:
    """Patches the two process starters of the lookup and records each argv."""

    def __init__(
        self,
        monkeypatch,
        tmp_path,
        *,
        runs=(MATCH,),
        origin=ORIGIN,
        git_code=0,
        git_error=None,
        list_reply=None,
        list_error=None,
    ):
        self.root = tmp_path / "checkout"
        self.root.mkdir()
        self.runs, self.origin = list(runs), origin
        self.git_code, self.git_error = git_code, git_error
        self.list_reply, self.list_error = list_reply, list_error
        self.git: list[list[str]] = []
        self.orca: list[list[str]] = []
        self.on_git = None  # a hook that runs when git is called (to move the clock)
        monkeypatch.setattr(subprocess, "run", self.run_git)
        monkeypatch.setattr(orca, "orca_runner", self.run_orca)

    def run_git(self, argv, **kwargs):
        self.git.append(list(argv))
        if self.on_git:
            self.on_git()
        if self.git_error is not None:
            raise self.git_error
        return SimpleNamespace(returncode=self.git_code, stdout=self.origin, stderr="")

    def run_orca(self, argv):
        self.orca.append(list(argv))
        if self.list_error is not None:
            raise self.list_error
        if self.list_reply is not None:
            return self.list_reply
        return 0, json.dumps({"ok": True, "result": {"runs": self.runs}})

    def ctx(self, left=100.0) -> ModuleContext:
        return ModuleContext(
            now=None,  # unused by the lookup
            deadline=time.monotonic() + left,
            root=self.root,
            state_dir=self.root,
            params={},
        )


def found(host, left=100.0):
    return target.find_coordinator_run(host.ctx(left))


def test_the_one_coordinator_run_is_found_among_five_other_runs(monkeypatch, tmp_path):
    host = Host(monkeypatch, tmp_path, runs=[*FIVE, MATCH])

    result = found(host)

    assert (result.kind, result.run_id) == ("found", COORD)


def test_the_coordinator_run_is_found_whatever_a_scan_holds(monkeypatch, tmp_path):
    """The lookup reads the Run list itself: it needs no scan, and so no Run in ``scope.runs``."""
    host = Host(monkeypatch, tmp_path, runs=[MATCH])

    assert found(host).run_id == COORD


def test_no_coordinator_run_is_missing(monkeypatch, tmp_path):
    result = found(Host(monkeypatch, tmp_path, runs=FIVE))

    assert result.kind == "missing" and "COORD-IronClaude" in result.message


def test_two_coordinator_runs_are_ambiguous(monkeypatch, tmp_path):
    second = {"id": "run_bbbbbbbbbbbb", "objective": "COORD-IronClaude"}

    result = found(Host(monkeypatch, tmp_path, runs=[MATCH, second]))

    assert result.kind == "ambiguous" and COORD in result.message


def test_a_longer_project_name_and_another_projects_run_are_not_the_coordinator(
    monkeypatch, tmp_path
):
    tools = {"id": "run_cccccccccccc", "objective": "COORD-IronClaude-tools: x"}
    orca_run = {"id": "run_dddddddddddd", "objective": "COORD-IronOrca: relay"}

    assert found(Host(monkeypatch, tmp_path, runs=[tools, orca_run])).kind == "missing"


def test_a_malformed_run_row_is_unreadable(monkeypatch, tmp_path):
    host = Host(monkeypatch, tmp_path, runs=["not a row"])

    assert found(host).kind == "unreadable"


@pytest.mark.parametrize(
    "kwargs",
    [
        {"list_reply": (3, "")},  # a nonzero exit
        {"list_reply": (0, "not json")},
        {"list_reply": (0, json.dumps({"ok": False}))},
        {"list_error": subprocess.TimeoutExpired("orca", 30)},
        {"list_error": FileNotFoundError("orca")},
        {"list_error": OSError("boom")},
    ],
    ids=["exit", "not-json", "not-ok", "timeout", "no-orca", "oserror"],
)
def test_an_unreadable_run_list_is_unreadable_and_sends_nothing(
    monkeypatch, tmp_path, kwargs
):
    host = Host(monkeypatch, tmp_path, **kwargs)

    result = found(host)

    assert result.kind == "unreadable" and result.run_id is None
    assert all(argv[:2] != ["orchestration", "send"] for argv in host.orca)


@pytest.mark.parametrize(
    "kwargs",
    [
        {"git_code": 128},
        {"origin": "/srv/git/IronClaude.git\n"},  # not a GitHub URL
        {"git_error": subprocess.TimeoutExpired("git", 10)},
        {"git_error": FileNotFoundError("git")},
    ],
    ids=["git-failed", "not-github", "git-timeout", "no-git"],
)
def test_an_unreadable_origin_is_unreadable_and_asks_orca_nothing(
    monkeypatch, tmp_path, kwargs
):
    host = Host(monkeypatch, tmp_path, **kwargs)

    result = found(host)

    assert result.kind == "unreadable" and result.run_id is None
    assert host.orca == []  # no name, so no Run list is read


def test_with_less_than_the_orca_timeout_left_no_process_starts(monkeypatch, tmp_path):
    host = Host(monkeypatch, tmp_path)

    result = found(host, left=5.0)

    assert (result.kind, result.message) == ("unreadable", "not enough time left")
    assert host.git == [] and host.orca == []


def test_time_that_passes_during_the_git_read_stops_the_orca_read(
    monkeypatch, tmp_path
):
    """F-06: the clock is read again before the 30 s Orca call, not only at the start."""
    host = Host(monkeypatch, tmp_path)
    clock = {"now": 1000.0}
    monkeypatch.setattr(contract.time, "monotonic", lambda: clock["now"])
    ctx = ModuleContext(
        now=None, deadline=1000.0 + 35.0, root=host.root, state_dir=host.root, params={}
    )
    host.on_git = lambda: clock.update(
        now=1010.0
    )  # the git read "took" 10 s: 25 s left

    result = target.find_coordinator_run(ctx)

    assert (result.kind, result.message) == ("unreadable", "not enough time left")
    assert len(host.git) == 1 and host.orca == []


def test_the_two_argv_it_runs_are_exactly_these(monkeypatch, tmp_path):
    host = Host(monkeypatch, tmp_path)

    found(host)

    assert host.git == [["git", "-C", str(host.root), "remote", "get-url", "origin"]]
    assert host.orca == [["orchestration", "run-list", "--json", "--limit", "100"]]


def test_a_relative_root_is_made_absolute_for_the_git_read(monkeypatch, tmp_path):
    host = Host(monkeypatch, tmp_path)
    monkeypatch.chdir(tmp_path)
    ctx = ModuleContext(
        now=None,
        deadline=time.monotonic() + 100,
        root=host.root.relative_to(tmp_path),
        state_dir=host.root,
        params={},
    )

    assert target.find_coordinator_run(ctx).run_id == COORD
    assert host.git[0][2] == str(host.root)


# --- the Run list comes in pages (issue 1735) -------------------------------------------------


class Pages(Host):
    """``Host`` whose Run list has two pages: ``FIVE`` and a cursor, then ``second``."""

    def __init__(self, monkeypatch, tmp_path, second, first=FIVE):
        super().__init__(monkeypatch, tmp_path)
        self.first, self.second = list(first), second

    def run_orca(self, argv):
        self.orca.append(list(argv))
        if "--cursor" in argv:
            return self.second
        body = {"ok": True, "result": {"runs": self.first, "nextCursor": "c1"}}
        return 0, json.dumps(body)


def page_two(*runs):
    return 0, json.dumps({"ok": True, "result": {"runs": list(runs)}})


def test_a_coordinator_run_on_the_second_page_is_found(monkeypatch, tmp_path):
    host = Pages(monkeypatch, tmp_path, page_two(MATCH))

    assert found(host).run_id == COORD
    assert host.orca[1][-2:] == ["--cursor", "c1"]


@pytest.mark.parametrize("second", [(3, ""), (0, "not json")])
def test_a_second_page_that_cannot_be_read_is_unreadable_never_missing(
    monkeypatch, tmp_path, second
):
    assert found(Pages(monkeypatch, tmp_path, second)).kind == "unreadable"


def test_two_coordinator_runs_on_different_pages_are_ambiguous(monkeypatch, tmp_path):
    second = {"id": "run_bbbbbbbbbbbb", "objective": "COORD-IronClaude"}
    host = Pages(monkeypatch, tmp_path, page_two(second), first=[MATCH])

    assert found(host).kind == "ambiguous"


def test_time_that_runs_out_before_the_second_page_is_unreadable(monkeypatch, tmp_path):
    host = Pages(monkeypatch, tmp_path, page_two(MATCH))
    clock = {"now": 1000.0}
    monkeypatch.setattr(contract.time, "monotonic", lambda: clock["now"])
    first = host.run_orca

    def slow(argv):
        clock["now"] = 1020.0  # the first page "took" 20 s: 25 s of 45 are left
        return first(argv)

    monkeypatch.setattr(orca, "orca_runner", slow)
    ctx = ModuleContext(
        now=None, deadline=1045.0, root=host.root, state_dir=host.root, params={}
    )

    result = target.find_coordinator_run(ctx)

    assert (result.kind, result.message) == ("unreadable", target.NO_TIME)
    assert len(host.orca) == 1
