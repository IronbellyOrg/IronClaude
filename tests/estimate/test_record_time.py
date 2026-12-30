"""The working-time record of issue 1631: synthetic sessions and GitHub answers only.

The idle limits used here (300, 900 and 1,800 seconds) are test inputs; the product ships none.
"""

from __future__ import annotations

import functools
import json
import multiprocessing
import os
import shutil
import subprocess
import tempfile
import time
from pathlib import Path
from types import SimpleNamespace

import pytest
from click.testing import CliRunner

from superclaude.cli.engine import state
from superclaude.cli.estimate import (
    acquire,
    active_time,
    record_time,
    survey,
    transcripts,
)
from superclaude.cli.estimate.cli import estimate_group
from tests.estimate.conftest import GhHarness

LIMITS = [300, 900, 1800]
REPO = "IronbellyOrg/widgets"
ISSUE = "ironbellyorg/widgets#5"
BASE = 1_770_000_000  # any fixed second; test times are offsets from it


def at(second):
    return active_time.iso(BASE + second)


def write_session(tmp_path, name, events, *, helper=None):
    """A synthetic session file; ``events`` is ``[(second, issue number, "user"|"assistant")]``."""
    folder = tmp_path / "projects" / "-w-widgets"
    path = folder / f"{name}.jsonl"
    if helper:
        path = folder / name / "subagents" / f"{helper}.jsonl"
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(
        "".join(
            json.dumps(
                {
                    "timestamp": at(second),
                    "sessionId": name,
                    "cwd": f"/w/widgets/issue-{number}",
                    "type": kind,
                }
            )
            + "\n"
            for second, number, kind in events
        )
    )
    return path


def work(tmp_path, name, number, *seconds, helper=None):
    """A session that works on one issue at the given seconds, user and assistant in turn."""
    events = [(s, number, ("user", "assistant")[i % 2]) for i, s in enumerate(seconds)]
    return write_session(tmp_path, name, events, helper=helper)


def scanned(tmp_path):
    return transcripts.scan(tmp_path / "projects", [REPO])[0]


def one_window(end, *, start=0, left_out=False):
    low = BASE + start if start else None  # a later window counts from its start
    window = record_time.Window(BASE + start, BASE + end, "merge", low)
    return record_time.Anchors((window,), BASE + end, left_out)


def built(tmp_path, anchors, *, issue=ISSUE, now=BASE + 100_000):
    return record_time.build(issue, anchors, scanned(tmp_path), now=now)


def lengths(window):
    return [g[0] for g in window["gaps"]]


@pytest.fixture(autouse=True)
def isolated(tmp_path, monkeypatch):
    """Every read, write and scan stays under ``tmp_path``; GitHub is never reached."""
    for name in ("state", "home", "projects", "tmp", "bin"):
        (tmp_path / name).mkdir()
    monkeypatch.setenv("XDG_STATE_HOME", str(tmp_path / "state"))
    monkeypatch.setenv("HOME", str(tmp_path / "home"))
    monkeypatch.setattr(transcripts, "PROJECTS", tmp_path / "projects")
    monkeypatch.setattr(tempfile, "tempdir", str(tmp_path / "tmp"))

    def inside(path):
        assert Path(os.path.realpath(path)).is_relative_to(tmp_path), path

    real_files, real_scan = transcripts.transcript_files, transcripts.scan
    real_write = state.write_atomic

    def files(projects):
        inside(projects)
        for path, kind, folder in real_files(projects):
            inside(path)
            yield path, kind, folder

    def scan(projects, repos):
        inside(projects)
        return real_scan(projects, repos)

    def write(path, data):
        inside(path)
        real_write(path, data)

    def no_github(args):
        raise AssertionError(f"a call outside the harness: {args}")

    monkeypatch.setattr(transcripts, "transcript_files", files)
    monkeypatch.setattr(transcripts, "scan", scan)
    monkeypatch.setattr(state, "write_atomic", write)
    monkeypatch.setattr(survey, "_run_gh", no_github)
    trap = tmp_path / "bin" / "gh"
    trap.write_text(f'#!/bin/sh\necho "$@" >> {tmp_path}/gh.log\nexit 1\n')
    trap.chmod(0o755)
    monkeypatch.setenv("PATH", f"{tmp_path / 'bin'}{os.pathsep}{os.environ['PATH']}")
    return tmp_path


def pull(merged, first, *, shared=False, commits=None, merge_commit=None):
    return {
        "merged_at": merged,
        "first_commit": first,
        "shared": shared,
        "commits": [f"c{merged}"] if commits is None else commits,
        "merge_commit": merge_commit or f"m{merged}",
    }


def closed(*times):
    """``closed, reopened, closed, ...`` at the given seconds."""
    return [("closed" if i % 2 == 0 else "reopened", t) for i, t in enumerate(times)]


def spans(anchors):
    return [(w.start, w.end, w.end_kind, w.low) for w in anchors.windows]


def test_an_issue_with_no_merged_pull_request_is_still_recorded(tmp_path):
    anchors = record_time.windows(closed(10_000), 100, [])
    assert spans(anchors) == [(100, 10_000, "close", None)]
    assert anchors.closed_at == 10_000 and not anchors.follow_up_left_out
    assert record_time.windows([], 100, []) is None
    assert record_time.windows(closed(10, 20), 0, []) is None  # reopened and still open
    work(tmp_path, "s1", 5, 100, 300, 800)
    status, _, record = recorded(github())
    assert status == "saved" and record["windows"][0]["end_kind"] == "close"
    view = record_time.read_record(ISSUE, limits=LIMITS, closed_at=record["closed_at"])
    assert view["usable"] and view["limits"][1]["active_s"] == 700


def test_a_reopened_or_corrected_issue_counts_its_work_once(tmp_path, monkeypatch):
    # reopening, a follow-up in the gap, a release merge after everything
    a = pull(10_800, 500)
    b = pull(93_600, 87_000)
    c = pull(50_000, 40_000)
    d = pull(200_000, -5_000, commits=["c10800"])
    anchors = record_time.windows(closed(10_805, 86_400, 93_603), 0, [a, b, c, d])
    assert spans(anchors) == [
        (0, 10_800, "merge", None),
        (40_000, 50_000, "merge", 10_800),
        (86_400, 93_600, "merge", 86_400),
    ]
    assert anchors.closed_at == 93_603 and not anchors.follow_up_left_out
    # a later release merge never moves the first start, with a commit or only the merge commit
    first = pull(1_000, 100)
    for release in (
        pull(5_000, 1, commits=["c1000"]),
        pull(5_000, 1, commits=["m1000"]),
    ):
        anchors = record_time.windows(closed(1_100), 50, [first, release])
        assert spans(anchors) == [(50, 1_000, "merge", None)]
        assert not anchors.follow_up_left_out
    # a follow-up begun before the earlier merge that holds none of it adds one window from that merge
    anchors = record_time.windows(closed(1_100), 50, [first, pull(5_000, 900)])
    assert spans(anchors)[1] == (1_000, 5_000, "merge", 1_000)
    # shared, or too many commits to tell: no window, and the record says so
    for late in (
        pull(5_000, 2_000, shared=True),
        pull(5_000, 2_000, commits=[f"x{i}" for i in range(250)]),
    ):
        anchors = record_time.windows(closed(1_100), 50, [first, late])
        assert len(anchors.windows) == 1 and anchors.follow_up_left_out
    # no claim: a first commit is the public start
    anchors = record_time.windows(closed(7_300), None, [pull(7_200, 6_600)])
    assert spans(anchors) == [(6_600, 7_200, "merge", None)]
    # a follow-up window counts work from the end of the window before, not from its first commit
    work(tmp_path, "s1", 5, 200, 900, 1_100, 2_000, 2_500, 4_000)
    anchors = record_time.windows(
        closed(BASE + 1_100),
        BASE + 100,
        [pull(BASE + 1_000, BASE + 150), pull(BASE + 5_000, BASE + 3_000)],
    )
    window = built(tmp_path, anchors)["windows"][1]
    assert lengths(window) == [500, 900, 1_500] and window["head_s"] == -1_900
    assert window["tail_s"] == 1_000
    assert window["head_s"] + sum(lengths(window)) + window["tail_s"] == 2_000
    check_corrections(tmp_path)
    check_later_events(tmp_path)
    check_recorded_reruns(tmp_path, monkeypatch)


def fresh(tmp_path):
    """No session file and no stored record."""
    shutil.rmtree(tmp_path / "projects", ignore_errors=True)
    shutil.rmtree(tmp_path / "state" / "superclaude", ignore_errors=True)


def check_later_events(tmp_path):
    """What is written after the window's end, or lost, never loosens a stored record."""
    end = one_window(1_000)

    def unchanged(saved, verdict="already_saved"):
        rerun = built(tmp_path, end)
        assert record_time.decide([saved], rerun) == (verdict, [saved])

    # a session that moves on inside the window and goes on after closeout
    fresh(tmp_path)
    away = [(0, 5, "user"), (60, 5, "assistant"), (120, 6, "user"), (600, 6, "user")]
    write_session(tmp_path, "x", away)
    work(tmp_path, "y", 5, 900, 960)
    saved = built(tmp_path, end)
    write_session(tmp_path, "x", [*away, (1_500, 6, "user"), (1_700, 5, "assistant")])
    unchanged(saved)
    # source 7.2, example 1: the 840 s gap stays cut
    fresh(tmp_path)
    write_session(
        tmp_path,
        "x",
        [(0, 5, "user"), (60, 5, "assistant"), (120, 6, "user"), (140, 6, "user")],
    )
    work(tmp_path, "s", 5, 20, 50)
    work(tmp_path, "y", 5, 900, 960)
    saved = built(tmp_path, end)
    assert saved["windows"][0]["cut"] == [840]
    for later in ((1_500,), (1_500, 1_600)):
        work(tmp_path, "s", 5, 20, 50, *later)
        unchanged(saved)
    # example 2: the helper's events on issue 6 are outside, so the 6,860 s gap stays credited
    fresh(tmp_path)
    end = one_window(7_000)
    work(tmp_path, "s", 5, 0, 60, 6_920, 6_980)
    work(tmp_path, "s", 6, -100, helper="agent-1")
    saved = built(tmp_path, end)
    assert 6_860 in lengths(saved["windows"][0])
    work(tmp_path, "s", 6, -100, 7_100, helper="agent-1")
    unchanged(saved)
    # a helper file that repeated lines of its session is deleted
    fresh(tmp_path)
    end = one_window(1_000)
    work(tmp_path, "s", 5, 0, 100, 500)
    helper = write_session(
        tmp_path, "s", [(0, 5, "user"), (500, 5, "user")], helper="agent-1"
    )
    saved = built(tmp_path, end)
    helper.unlink()
    unchanged(saved, "kept")


def check_recorded_reruns(tmp_path, monkeypatch):
    """Linked work and reopenings through ``record()``, the real scan and the store."""
    reopened = (1_000, 2_000, 3_000)
    # a link known only from the timeline stays with the close it came before
    fresh(tmp_path)
    work(tmp_path, "s1", 5, 100, 300, 2_100, 2_200)
    timeline = github(closes=reopened, pulls=[(7, 100, 970, 80, "")], referenced=(7,))
    windows = recorded(timeline)[2]["windows"]
    assert [(w["end"], w["end_kind"]) for w in windows] == [
        (at(970), "merge"),
        (at(3_000), "close"),
    ]
    # a follow-up merged after the last close adds one window and leaves the first
    fresh(tmp_path)
    work(tmp_path, "s1", 5, 100, 300, 800, 4_000, 4_900, 5_100, 5_500)
    a = (7, 100, 900, 80, "Fixes #5")
    b = (8, 3_000, 5_000, 3_500, "Fixes #5")
    first = recorded(github(pulls=[a]))[2]
    status, _, grown = recorded(github(pulls=[a, b]))
    assert status == "replaced" and len(grown["windows"]) == 2
    assert grown["windows"][0] == first["windows"][0]
    assert recorded(github(pulls=[a, b]))[0] == "already_saved"
    # a second follow-up begun while the first was open; no gap lands in two windows
    c = (10, 3_100, 6_000, 4_000, "Fixes #5")
    status, _, three = recorded(github(pulls=[a, b, c]))
    assert status == "replaced"
    assert [w["end"] for w in three["windows"]] == [at(900), at(5_000), at(6_000)]
    assert [lengths(w) for w in three["windows"]] == [[200, 500], [900], [400]]
    # a release merge, holding an earlier commit or only the merge commit, adds nothing
    for sha in ("c7", "m7"):
        release = github(pulls=[a, b, c, (9, 6_500, 7_000, 80, "Fixes #5")])
        held = [{"sha": sha, "commit": {"author": {"date": at(80)}}}]
        release.routes.insert(0, ("/pulls/9/commits", 0, held))
        assert recorded(release)[0] == "already_saved", sha
    # a reopening whose save fails leaves a record the reader knows is out of date
    fresh(tmp_path)
    work(tmp_path, "s1", 5, 100, 300, 800)
    first = recorded(github())[2]
    with monkeypatch.context() as patch:
        patch.setattr(os, "replace", raise_os_error)
        assert recorded(github(closes=reopened))[1] == "store_unwritable"
    view = record_time.read_record(ISSUE, limits=LIMITS, closed_at=at(3_000))
    assert view["reasons"] == ["issue_changed"] and not view["usable"]
    # and a reopening after the first window's files are gone keeps that window
    shutil.rmtree(tmp_path / "projects")
    work(tmp_path, "s2", 5, 2_100, 2_800)
    status, _, grown = recorded(github(closes=reopened))
    assert status == "replaced" and grown["windows"][0] == first["windows"][0]


def total(record, limit=900):
    return sum(min(g, limit) for w in record["windows"] for g in lengths(w))


def check_corrections(tmp_path):
    """Only proof replaces a stored record; nothing is chosen by its duration."""
    shutil.rmtree(tmp_path / "projects")
    end = one_window(1_000)
    work(tmp_path, "x", 5, 0, 60)
    work(tmp_path, "y", 5, 900, 960)
    narrow = built(tmp_path, end)
    helper = work(tmp_path, "x", 6, 120, 600, helper="agent-1")  # shows a switch
    wide = built(tmp_path, end)
    assert total(wide) < total(narrow)
    assert record_time.decide([], narrow) == ("saved", [narrow])
    status, (kept,) = record_time.decide([narrow], wide)
    assert status == "replaced" and kept["windows"][0]["cut"] == [840]
    # a rerun after the helper file is gone proves less: the stored record stays
    helper.unlink()
    assert record_time.decide([kept], built(tmp_path, end)) == ("kept", [kept])
    later = built(tmp_path, end, now=BASE + 200_000)
    assert record_time.decide([narrow], later) == ("already_saved", [narrow])
    # linked work newly left out changes the record although no window moved
    marked = built(tmp_path, one_window(1_000, left_out=True))
    status, (flagged,) = record_time.decide([narrow], marked)
    assert status == "replaced" and flagged["coverage"] == "partial"
    # two runs that each miss a session the other saw stay side by side
    shutil.rmtree(tmp_path / "projects")
    work(tmp_path, "y", 5, 900, 960)
    files = {}
    runs = {}
    for name, start in (("p", 0), ("q", 200), ("r", 400)):
        files[name] = work(tmp_path, name, 5, start, start + 100)
        runs[name] = built(tmp_path, end)
        files[name].unlink()
    status, both = record_time.decide([runs["p"]], runs["q"])
    assert status == "conflict" and len(both) == 2
    assert record_time.decide([runs["q"]], runs["p"]) == ("conflict", both)
    assert record_time.decide(both, runs["q"]) == ("conflict", both)
    assert record_time.decide(both, runs["p"]) == ("conflict", both)
    status, three = record_time.decide(both, runs["r"])
    assert status == "conflict" and len(three) == 3
    for name, start in (("p", 0), ("q", 200), ("r", 400)):
        work(tmp_path, name, 5, start, start + 100)
    complete = built(tmp_path, end)
    status, (one,) = record_time.decide(three, complete)
    assert status == "replaced" and one["content_key"] == complete["content_key"]
    # the reader: a closing time is checked, within a minute of the stored one
    for closed_at, reasons in (
        (None, ["currency_not_checked"]),
        (at(1_002), []),
        (at(1_060), []),
        (at(1_061), ["issue_changed"]),
    ):
        view = viewed(tmp_path, complete, closed_at=closed_at)
        assert [r for r in view["reasons"] if r != "edge_not_seen"] == reasons
        assert view["usable"] is (view["reasons"] == []), closed_at
    assert viewed(tmp_path, complete, closed_at=at(1_002))["usable"]
    viewed(tmp_path, runs["p"], "both")
    view = viewed(tmp_path, runs["q"], "both")
    assert view["reasons"] == ["conflict"] and len(view["records"]) == 2
    assert view["limits"] == [] and not view["usable"]
    # a follow-up found later never counts time a wider saved window already holds
    shutil.rmtree(tmp_path / "projects")
    work(tmp_path, "s1", 5, 0, 600, 1_200, 1_800)
    later, earlier = pull(BASE + 1_800, BASE + 1_200), pull(BASE + 1_200, BASE + 600)
    wide, split = (
        built(tmp_path, record_time.windows(closed(BASE + 600), BASE, pulls))
        for pulls in ([later], [later, earlier])
    )
    for name, run in (("wide", wide), ("split", split)):
        assert viewed(tmp_path, run, name)["limits"][1]["active_s"] == 1_800
    for _ in range(2):
        view = viewed(tmp_path, split, "wide")
        assert view["reasons"] == ["conflict"] and len(view["records"]) == 2
        assert view["limits"] == [] and not view["usable"]


def test_parallel_sessions_are_counted_once_not_summed(tmp_path):
    work(tmp_path, "s1", 5, 0, 600, 1_200)
    work(tmp_path, "s2", 5, 30, 630, 1_230)
    work(tmp_path, "s1", 5, 100, 700, helper="agent-1")
    record = built(tmp_path, one_window(1_600))
    (window,) = record["windows"]
    assert record["coverage"] == "observed" and window["cut"] == []
    own = [i for i in scanned(tmp_path) if i["issue_key"] == ISSUE]
    for limit in LIMITS:
        measured, _ = active_time.measure(own, BASE, BASE + 1_600, [limit], 3_600)
        total = sum(min(g, limit) for g in lengths(window))
        assert total == active_time.to_seconds(measured["active"][0]["union_hours"])
        assert total < active_time.to_seconds(measured["active"][0]["summed_hours"])


def test_a_switch_between_issues_is_not_counted_for_either_issue(tmp_path):
    # a session leaves for issue 6 and another one comes back to issue 5
    write_session(
        tmp_path,
        "x",
        [(0, 5, "user"), (60, 5, "assistant"), (120, 6, "user"), (600, 6, "assistant")],
    )
    work(tmp_path, "y", 5, 900, 960)
    five = built(tmp_path, one_window(1_000))["windows"][0]
    six = built(tmp_path, one_window(1_000), issue="ironbellyorg/widgets#6")
    assert lengths(five) == [60, 60] and five["cut"] == [840]
    assert lengths(six["windows"][0]) == [480]
    # a second session stays on issue 5 throughout, so the time is its own
    write_session(
        tmp_path,
        "x",
        [(0, 5, "user"), (60, 5, "assistant"), (70, 6, "user"), (600, 6, "assistant")],
    )
    work(tmp_path, "y", 5, 50, 300)
    five = built(tmp_path, one_window(1_000))["windows"][0]
    six = built(tmp_path, one_window(1_000), issue="ironbellyorg/widgets#6")
    assert lengths(five) == [10, 50, 240] and five["cut"] == []
    assert lengths(six["windows"][0]) == [530]


def refused(cause, call, *args, **kwargs):
    with pytest.raises(record_time.RecordError) as caught:
        call(*args, **kwargs)
    assert caught.value.cause == cause


def test_the_aggregate_holds_only_the_allowed_fields(tmp_path, monkeypatch):
    lines = [
        {
            "timestamp": at(second),
            "sessionId": "secretsession",
            "cwd": "/w/widgets/issue-5",
            "gitBranch": "secretname/issue-5",
            "message": {"content": "secrettext"},
            "type": kind,
        }
        for second, kind in (
            (0, "user"),
            (500, "assistant"),
            (600, "user"),
            (900, "assistant"),
        )
    ]
    log = tmp_path / "projects" / "-w-widgets" / "secretsession.jsonl"
    log.parent.mkdir()
    log.write_text("".join(json.dumps(line) + "\n" for line in lines))
    # two switches to issue 6: the longer cut comes first in time
    for name, first in (("x", 1_000), ("z", 1_920)):
        events = [
            (0, 5, "user"),
            (10, 5, "assistant"),
            (20, 6, "user"),
            (80, 6, "user"),
        ]
        write_session(tmp_path, name, [(first + s, n, t) for s, n, t in events])
    work(tmp_path, "y", 5, 1_900, 1_910)
    work(tmp_path, "w", 5, 2_100, 2_110)
    record = built(tmp_path, one_window(3_000))
    path = record_time.store_path(ISSUE)
    assert record_time.save(path, record)[0] == "saved"
    assert path == tmp_path / "state/superclaude/worktime/ironbellyorg/widgets/5.json"
    data = path.read_bytes()
    document = json.loads(data)
    assert set(document) == {"schema_version", "issue", "state", "records"}
    (stored,) = document["records"]
    assert set(stored) == {
        "content_key",
        "host_scope",
        "coverage",
        "closed_at",
        "follow_up_left_out",
        "windows",
    }
    (window,) = stored["windows"]
    assert set(window) == {
        "start",
        "end",
        "end_kind",
        "method",
        "seen_at",
        "coverage",
        "head_s",
        "tail_s",
        "gaps",
        "cut",
        "evidence",
    }
    assert window["gaps"] == sorted(window["gaps"]) and len(window["gaps"]) == 9
    assert [100, "cross"] in window["gaps"] and [100, "reply"] in window["gaps"]
    assert window["cut"] == [170, 890]
    assert {kind for _, kind in window["gaps"]} == {"cross", "reply", "same"}
    assert all(len(digest) == 16 for digest in window["evidence"])
    for private in (b"secret", b"/w/widgets"):
        assert private not in data
    assert path.stat().st_mode & 0o777 == 0o600
    for folder in list(path.parents)[:4]:  # widgets, the owner, worktime, superclaude
        assert folder.stat().st_mode & 0o777 == 0o700
    monkeypatch.chdir(tmp_path / "home")
    assert record_time.store_path(ISSUE) == path
    # a state folder that could be committed is refused, with nothing written
    other = tmp_path / "other"
    subprocess.run(["git", "init", "-q", str(other)], check=True)
    (tmp_path / "link").symlink_to(other)
    checkout = Path(__file__).resolve().parents[2] / "no-such-state"
    for root in (checkout, other / "state", tmp_path / "link" / "state"):
        refused("state_root_in_checkout", record_time.store_path, ISSUE, root)
        assert not root.exists()
    monkeypatch.setenv("XDG_STATE_HOME", "relative")
    refused("state_root_relative", record_time.store_path, ISSUE)
    assert not Path("relative").exists()
    # the same gaps in another order are stored as the same list
    stored_gaps = []
    for events in (
        [(0, 5, "user"), (100, 5, "assistant"), (300, 5, "user")],
        [(0, 5, "assistant"), (200, 5, "user"), (300, 5, "assistant")],
    ):
        shutil.rmtree(tmp_path / "projects")
        write_session(tmp_path, "s1", events)
        stored_gaps.append(built(tmp_path, one_window(300))["windows"][0]["gaps"])
    assert stored_gaps == [[[100, "same"], [200, "reply"]]] * 2


def test_closeout_then_catch_up_saves_one_private_aggregate(tmp_path, monkeypatch):
    work(tmp_path, "s1", 5, 0, 500)
    record = built(tmp_path, one_window(1_000))
    path = record_time.store_path(ISSUE)
    fork = multiprocessing.get_context("fork")
    writers = [
        fork.Process(target=record_time.save, args=(path, record)) for _ in range(2)
    ]
    for writer in writers:
        writer.start()
    for writer in writers:
        writer.join(60)
    assert [writer.exitcode for writer in writers] == [0, 0]
    assert len(json.loads(path.read_bytes())["records"]) == 1
    before = path.read_bytes()
    assert record_time.save(path, record)[0] == "already_saved"
    assert path.read_bytes() == before
    changed = built(tmp_path, one_window(1_000, left_out=True))
    with monkeypatch.context() as patch:
        patch.setattr(state, "locked", functools.partial(state.locked, timeout=0.1))
        with state.locked(path, "5.lock"):
            refused("store_locked", record_time.save, path, changed)
    with monkeypatch.context() as patch:
        patch.setattr(os, "replace", raise_os_error)
        refused("store_unwritable", record_time.save, path, changed)
    assert path.read_bytes() == before and list(path.parent.glob("*.tmp.*")) == []
    for text, cause in (
        ("{", "store_damaged"),
        ('{"schema_version": 1, "records": []}', "store_damaged"),
        (
            before.decode().replace('"closed_at": "2026', '"closed_at": "2025'),
            "store_damaged",
        ),
        (before.decode().replace('"observed"', '"partial"'), "store_damaged"),
        (before.decode().replace('"this_host"', '"elsewhere"'), "store_damaged"),
        (json.dumps({**json.loads(before), "extra": 1}), "store_damaged"),
        ('{"schema_version": 2}', "store_newer_schema"),
    ):
        path.write_text(text)
        refused(cause, record_time.save, path, record)
        assert path.read_text() == text
    # through record(): either order leaves one record, and the second changes nothing
    path.unlink()
    assert recorded(github())[0] == "saved"
    before = path.read_bytes()
    assert recorded(github())[0] == "already_saved" and path.read_bytes() == before
    # a later run that finds no event keeps the window and adds the new one as partial
    shutil.rmtree(tmp_path / "projects")
    status, _, grown = recorded(github(closes=(1_000, 2_000, 3_000)))
    assert status == "replaced" and grown["coverage"] == "partial"
    assert [w["coverage"] for w in grown["windows"]] == ["observed", "unavailable"]
    # no evidence and no file: nothing is created, not even a lock
    shutil.rmtree(path.parent)
    assert recorded(github()) == ("none", "no_evidence", None)
    assert recorded(github(closes=())) == ("none", "issue_open", None)
    assert not path.parent.exists()
    log = tmp_path / "projects" / "-w-widgets" / "bad.jsonl"
    log.parent.mkdir(parents=True)
    log.write_text(
        f'{{"timestamp": "{at(1)}", "type": "user"}}\n'
        '{"timestamp": "never", "type": "user"}\n'
    )
    assert recorded(github())[:2] == ("failed", "unreadable_session_file")
    assert not path.exists() and list((tmp_path / "tmp").iterdir()) == []
    log.unlink()
    # a session folder that cannot be listed is a failure, never a record without its work
    log.parent.chmod(0)
    assert recorded(github())[:2] == ("failed", "unreadable_session_file")
    log.parent.chmod(0o755)
    # nor is a store folder that cannot be entered a traceback
    path.parent.mkdir(parents=True, exist_ok=True)
    path.parent.chmod(0)
    assert recorded(github())[0] == "failed"
    path.parent.chmod(0o700)
    # a capped commit list inside the span is an incomplete read
    huge = github(pulls=[(7, 100, 900, 80, "Fixes #5")])
    huge.routes.insert(0, ("/pulls/7/commits", 0, lambda args: page(args, 250)))
    assert recorded(huge)[:2] == ("failed", "read_failed")
    assert not path.exists()
    # closeout: the promise, the step and the direct-script path name the recorder
    root = Path(__file__).resolve().parents[2] / "src/superclaude"
    skill = root / "skills/sc-closeout-protocol"
    command_text = (root / "commands/closeout.md").read_text()
    outputs = command_text.split("## Outputs")[1].split("## Boundaries")[0]
    for part in ("superclaude estimate record-time", "outside every checkout"):
        assert part in outputs, part
    assert "posts nothing" in outputs
    step = (skill / "SKILL.md").read_text().split("**(f) Working time.**")[1]
    for part in (
        "superclaude estimate record-time <N>",
        "gh pr view <PR> --repo <R> --json headRefName",
        "RECORD none issue=unknown cause=no_issue",
        "RECORD failed issue=unknown cause=read_failed",
        "cause=no_line",
    ):
        assert part in step.split("\n")[0], part
    direct = (skill / "refs/result.md").read_text().split("## How the orchestrator")[1]
    assert "superclaude estimate record-time <N>" in direct
    # a refusal tells the person why, on the error stream; standard output keeps one line
    stored = record_time.store_path(ISSUE)
    stored.parent.mkdir(parents=True, exist_ok=True)
    stored.write_text("{")
    damaged = command(tmp_path, monkeypatch, github(), "5")
    assert damaged.stdout == "RECORD failed issue=5 cause=store_damaged\n"
    assert damaged.exit_code == 1 and str(stored) in damaged.stderr
    monkeypatch.setenv("XDG_STATE_HOME", str(tmp_path / "checkout" / "state"))
    inside = command(tmp_path, monkeypatch, github(), "5")
    assert inside.stdout == "RECORD failed issue=5 cause=state_root_in_checkout\n"
    assert "XDG_STATE_HOME" in inside.stderr


def raise_os_error(*args):
    raise OSError("replace failed")


def test_missing_evidence_stays_a_reported_gap_and_is_never_filled(tmp_path):
    work(tmp_path, "s1", 5, 0, 60, 20_000, 20_060)
    helper = work(tmp_path, "s1", 5, 5_000, 5_100, helper="agent-1")
    full = built(tmp_path, one_window(20_100))["windows"][0]
    helper.unlink()
    record = built(tmp_path, one_window(20_100))
    (window,) = record["windows"]
    assert lengths(window) == [60, 60, 19_940]
    assert set(window["evidence"]) < set(full["evidence"])
    # the long gap is reported as over every limit, never filled
    over = viewed(tmp_path, record, "gap")["limits"]
    assert [n["gaps_over"] for n in over] == [1, 1, 1]
    # no event at all, and linked work that was left out
    empty = built(tmp_path, one_window(90_000, start=80_000))
    assert empty["coverage"] == "unavailable" and empty["windows"][0]["gaps"] == []
    assert built(tmp_path, one_window(20_100, left_out=True))["coverage"] == "partial"
    # the session files are deleted: a later run keeps the stored window
    work(tmp_path, "s1", 5, 0, 60, 20_000, 20_060)
    stored = built(tmp_path, one_window(20_100))
    shutil.rmtree(tmp_path / "projects")
    assert record_time.decide([stored], built(tmp_path, one_window(20_100))) == (
        "kept",
        [stored],
    )
    # a reopening with no evidence adds an empty window and marks the record partial
    first = record_time.Window(BASE, BASE + 20_100, "merge", None)
    again = record_time.Window(BASE + 30_000, BASE + 40_000, "close", BASE + 30_000)
    reopened = record_time.Anchors((first, again), BASE + 40_000)
    status, (grown,) = record_time.decide([stored], built(tmp_path, reopened))
    assert status == "replaced" and grown["coverage"] == "partial"
    assert grown["windows"][0]["gaps"] == stored["windows"][0]["gaps"]
    assert grown["windows"][1]["coverage"] == "unavailable"
    # the empty window adds nothing to any total
    alone, both = viewed(tmp_path, stored, "one"), viewed(tmp_path, grown, "two")
    assert both["limits"] == alone["limits"]


def viewed(tmp_path, record, name="store", **changes):
    """Save ``record`` in its own store and read it back at the test limits."""
    root = tmp_path / name
    record_time.save(record_time.store_path(ISSUE, root), record)
    changes = {"limits": LIMITS, "closed_at": record["closed_at"], **changes}
    return record_time.read_record(ISSUE, root, **changes)


def test_coverage_marks_complete_partial_and_unavailable_records(tmp_path, monkeypatch):
    missing = record_time.read_record(
        ISSUE, tmp_path / "none", limits=LIMITS, closed_at=at(1_000)
    )
    assert (missing["coverage"], missing["reasons"]) == ("unavailable", ["no_record"])
    assert missing["limits"] == [] and missing["usable"] is False
    # the reader judges the edges as the existing coverage rule does
    for index, seconds in enumerate(
        ((100, 200, 800), (400, 800), (100, 600), (-600, -550, 900), (300, 700))
    ):
        shutil.rmtree(tmp_path / "projects", ignore_errors=True)
        work(tmp_path, "s1", 5, *seconds)
        view = viewed(tmp_path, built(tmp_path, one_window(1_000)), f"edge{index}")
        events = active_time.event_stream(scanned(tmp_path), 0, BASE + 1_000)
        start = min(BASE, events[0][0])
        expected = active_time.coverage_of(events, start, BASE + 1_000, LIMITS[0])
        assert view["coverage"] == expected
        assert view["usable"] is (expected == "complete")
        assert view["reasons"] == ([] if view["usable"] else ["edge_not_seen"])
    # two hours of work, the public start at minute 110, the early part in an earlier session
    shutil.rmtree(tmp_path / "projects")
    work(tmp_path, "early", 5, *range(0, 3_601, 600))
    work(tmp_path, "late", 5, *range(3_600, 7_201, 600))
    long = record_time.Window(BASE + 6_600, BASE + 7_200, "merge", None)
    view = viewed(
        tmp_path,
        built(tmp_path, record_time.Anchors((long,), BASE + 7_200)),
        "long",
    )
    assert view["records"][0]["windows"][0]["head_s"] == -6_600
    assert view["usable"] and view["limits"][1]["active_s"] == 7_200
    # every other shortfall is partial or unavailable, never complete
    nameless = record_time.Window(None, BASE + 7_200, "close", None)
    floor = BASE + record_time.FLOOR_S
    for name, record, coverage, reasons in (
        (
            "nameless",
            built(tmp_path, record_time.Anchors((nameless,), BASE + 7_200)),
            "partial",
            ["no_start"],
        ),
        (
            "late-read",
            built(tmp_path, one_window(7_200), now=floor),
            "partial",
            ["evidence_may_be_deleted"],
        ),
        (
            "left-out",
            built(tmp_path, one_window(7_200, left_out=True)),
            "partial",
            ["follow_up_left_out"],
        ),
        (
            "empty",
            built(tmp_path, one_window(90_000, start=80_000)),
            "unavailable",
            [],
        ),
    ):
        view = viewed(tmp_path, record, name)
        assert (view["coverage"], view["reasons"]) == (coverage, reasons), name
        assert view["usable"] is False
        saved_file = record_time.store_path(ISSUE, tmp_path / name).read_bytes()
        assert json.loads(saved_file)["records"][0]["coverage"] == coverage, name
    # the command prints the word the file holds, and unavailable without evidence
    shutil.rmtree(tmp_path / "projects")
    none = command(tmp_path, monkeypatch, github(), "5")
    assert (none.exit_code, none.output) == (
        0,
        "RECORD none issue=5 cause=no_evidence coverage=unavailable\n",
    )
    work(tmp_path, "s1", 5, 100, 300, 800)
    saved = command(tmp_path, monkeypatch, github(), "5")
    assert saved.output == "RECORD saved issue=5 windows=1 coverage=observed\n"
    stored = json.loads(record_time.store_path(ISSUE).read_bytes())
    assert stored["records"][0]["coverage"] == "observed"
    # a reopening with no new work: line and file say partial, the empty window unavailable
    reopened = command(tmp_path, monkeypatch, github(closes=(1_000, 2_000, 3_000)), "5")
    assert reopened.output == "RECORD replaced issue=5 windows=2 coverage=partial\n"
    (stored,) = json.loads(record_time.store_path(ISSUE).read_bytes())["records"]
    assert stored["coverage"] == "partial"
    assert [w["coverage"] for w in stored["windows"]] == ["observed", "unavailable"]


def test_the_total_is_reported_at_each_idle_threshold(tmp_path, monkeypatch):
    work(tmp_path, "s1", 5, 0, 200, 800, 2_300, 4_800)
    record = built(tmp_path, one_window(5_000))
    view = viewed(tmp_path, record)
    assert [(n["limit_s"], n["active_s"], n["gaps_over"]) for n in view["limits"]] == [
        (300, 200 + 300 + 300 + 300, 3),
        (900, 200 + 600 + 900 + 900, 2),
        (1_800, 200 + 600 + 1_500 + 1_800, 1),
    ]
    for bad in ([], [0], [-1], [1.5], [True]):
        with pytest.raises(ValueError):
            viewed(tmp_path, record, limits=bad)
    with pytest.raises(TypeError):
        record_time.read_record(ISSUE, tmp_path / "store", closed_at=None)
    stored = record_time.store_path(ISSUE, tmp_path / "store").read_text()
    assert "limit" not in stored and "active" not in stored
    harness = github(closes=(5_000,))
    plain = command(tmp_path, monkeypatch, harness, "5")
    assert plain.output == "RECORD saved issue=5 windows=1 coverage=observed\n"
    totals = command(tmp_path, monkeypatch, harness, "5", "--limits", "300,900")
    assert totals.output.splitlines()[1:] == [
        "LIMIT 300 active=1100 waiting=3700 gaps=3 coverage=complete usable=yes",
        "LIMIT 900 active=2600 waiting=2200 gaps=2 coverage=complete usable=yes",
    ]
    reads = len(harness.calls)
    for bad in ("0", "x", "300,", ""):
        assert (
            command(tmp_path, monkeypatch, harness, "5", "--limits", bad).exit_code == 2
        )
    assert len(harness.calls) == reads
    # a run that conflicts with the stored record prints no total
    shutil.rmtree(tmp_path / "projects")
    work(tmp_path, "s2", 5, 100, 400)
    other = command(tmp_path, monkeypatch, harness, "5", "--limits", "300")
    assert other.output == "RECORD conflict issue=5 windows=1 coverage=observed\n"


def test_waiting_is_reported_apart_from_active_time(tmp_path):
    write_session(
        tmp_path,
        "s1",
        [
            (0, 5, "user"),
            (400, 5, "assistant"),
            (1_000, 5, "user"),
            (3_000, 5, "assistant"),
        ],
    )
    work(tmp_path, "s2", 5, 4_000, 4_100)
    record = built(tmp_path, one_window(4_200))
    view = viewed(tmp_path, record)
    for totals in view["limits"]:
        assert totals["active_s"] + totals["waiting_s"] == 4_100
    bound = 1_000
    view = viewed(tmp_path, record, interruption_bound=bound)
    measured, _ = active_time.measure(
        scanned(tmp_path), BASE, BASE + 4_200, LIMITS, bound
    )
    for index, totals in enumerate(view["limits"]):
        assert "waiting_s" not in totals and totals["other_issue_s"] == 0
        for bucket in active_time.BUCKETS:
            hours = measured[bucket][index]["hours"]
            assert totals[f"{bucket}_s"] == active_time.to_seconds(hours), bucket
    assert view["limits"][0]["downtime_s"] == 700
    assert view["limits"][0]["interruption_s"] == 1_700
    assert view["limits"][0]["human_wait_s"] == 300
    assert view["limits"][0]["other_idle_s"] == 100
    # time spent on another issue waits; it is never active
    shutil.rmtree(tmp_path / "projects")
    write_session(
        tmp_path,
        "x",
        [(0, 5, "user"), (60, 5, "assistant"), (120, 6, "user"), (600, 6, "assistant")],
    )
    work(tmp_path, "y", 5, 900, 960)
    record = built(tmp_path, one_window(1_000))
    totals = viewed(tmp_path, record, "cut")["limits"][0]
    assert (totals["active_s"], totals["waiting_s"], totals["gaps_over"]) == (
        120,
        840,
        1,
    )
    totals = viewed(tmp_path, record, "cut", interruption_bound=bound)["limits"][0]
    assert totals["other_issue_s"] == 840
    assert [totals[f"{b}_s"] for b in active_time.BUCKETS] == [0, 0, 0, 0]


def test_the_rating_join_is_optional(tmp_path):
    work(tmp_path, "s1", 5, 0, 500)
    view = viewed(tmp_path, built(tmp_path, one_window(600)))
    path = record_time.store_path(ISSUE, tmp_path / "store")
    before = path.read_bytes()
    assert record_time.join(view, None) == view
    rating = {"definition_version": "v1", "value": 3, "note": "dropped"}
    joined = record_time.join(view, rating)
    assert joined == {**view, "rating": {"definition_version": "v1", "value": 3}}
    assert "rating" not in view and path.read_bytes() == before
    for bad in ({"value": 3}, {"definition_version": "", "value": 3}):
        with pytest.raises(ValueError):
            record_time.join(view, bad)


def test_sessions_from_two_hosts_are_merged_without_double_counting(tmp_path):
    work(tmp_path, "a", 5, 100, 300, 800)
    mine = built(tmp_path, one_window(1_000))
    alone = viewed(tmp_path, mine)

    def compared(record, name):
        """The view of ``mine`` beside a second store that holds ``record``."""
        if record:
            record_time.save(record_time.store_path(ISSUE, tmp_path / name), record)
        return viewed(tmp_path, mine, other_stores=[tmp_path / name])

    same = compared(mine, "copy")
    assert same["usable"] and same["host_scope"] == "compared_stores"
    assert same["limits"] == alone["limits"]
    none = compared(None, "nothing-there")
    assert none["usable"] and none["reasons"] == ["other_store_has_no_record"]
    flagged = compared(built(tmp_path, one_window(1_000, left_out=True)), "flagged")
    assert flagged["reasons"] == ["follow_up_left_out"] and not flagged["usable"]
    damaged = record_time.store_path(ISSUE, tmp_path / "broken")
    damaged.parent.mkdir(parents=True)
    damaged.write_text("{")
    broken = compared(None, "broken")
    assert broken["reasons"] == ["hosts_not_reconciled"] and broken["limits"] == []
    # one side holds everything the other does: its window is used, once
    work(tmp_path, "b", 5, 500, 600)
    more = compared(built(tmp_path, one_window(1_000)), "more")
    assert more["usable"] and alone["limits"][1]["active_s"] == 700
    assert more["limits"][1]["active_s"] == 700
    # at the smallest limit the totals differ, so the richer window is the one used
    assert alone["limits"][0]["active_s"] == 500
    assert more["limits"][0]["active_s"] == 700
    assert len(more["records"][1]["windows"][0]["evidence"]) > len(
        more["records"][0]["windows"][0]["evidence"]
    )
    assert len(more["limits"]) == len(LIMITS) and more["limits"][0]["gaps_over"] == 0
    # neither side holds the other's evidence: both records, no sum
    shutil.rmtree(tmp_path / "projects")
    work(tmp_path, "c", 5, 200, 700)
    apart = compared(built(tmp_path, one_window(1_000)), "apart")
    assert apart["reasons"] == ["hosts_not_reconciled"] and len(apart["records"]) == 2
    assert apart["limits"] == [] and not apart["usable"]
    # a second computer that recorded before the reopening does not block
    shutil.rmtree(tmp_path / "projects")
    work(tmp_path, "a", 5, 100, 300, 800)
    work(tmp_path, "d", 5, 2_100, 2_300, 2_800)
    first = record_time.Window(BASE, BASE + 1_000, "merge", None)
    second = record_time.Window(BASE + 2_000, BASE + 3_000, "close", BASE + 2_000)
    both = built(tmp_path, record_time.Anchors((first, second), BASE + 3_000))
    older = built(tmp_path, one_window(1_000))
    record_time.save(record_time.store_path(ISSUE, tmp_path / "older"), older)
    view = viewed(tmp_path, both, "two", other_stores=[tmp_path / "older"])
    assert view["reasons"] == ["other_store_is_older"] and view["usable"]
    # the other computer closed after my only window yet lacks it
    later = built(tmp_path, one_window(3_000, start=2_000))
    record_time.save(record_time.store_path(ISSUE, tmp_path / "later"), later)
    view = viewed(tmp_path, older, "one", other_stores=[tmp_path / "later"])
    assert "hosts_not_reconciled" in view["reasons"] and not view["usable"]
    # two computers that split the follow-up time differently are never added up
    split = []
    for windows in (
        ((2_000, 5_000, 1_000),),
        ((1_500, 3_000, 1_000), (3_000, 5_000, 3_000)),
    ):
        spans_ = [
            record_time.Window(BASE + s, BASE + e, "merge", BASE + low)
            for s, e, low in windows
        ]
        split.append(
            built(tmp_path, record_time.Anchors((first, *spans_), BASE + 1_100))
        )
    record_time.save(record_time.store_path(ISSUE, tmp_path / "split"), split[1])
    view = viewed(tmp_path, split[0], "whole", other_stores=[tmp_path / "split"])
    assert "hosts_not_reconciled" in view["reasons"] and view["limits"] == []


def stamp(second):
    return None if second is None else at(second)


def github(*, closes=(1_000,), claim=50, pulls=(), referenced=(), fail=""):
    """GitHub answers for issue 5: ``pulls`` are ``(number, created, merged, first commit, body)``."""
    base = f"repos/{REPO}"
    events = [
        {"event": ("closed", "reopened")[i % 2], "created_at": at(t)}
        for i, t in enumerate(closes)
    ]
    events += [
        {
            "event": "cross-referenced",
            "source": {
                "issue": {
                    "number": n,
                    "pull_request": {},
                    "repository": {"full_name": REPO},
                }
            },
        }
        for n in referenced
    ]
    harness = GhHarness()
    if fail:
        harness.add(fail, rc=1, payload="boom")
    harness.add(f"{base}/issues/5/timeline", payload=events)
    comments = [{"created_at": at(claim), "body": f"<!-- {acquire.MARKER} -->"}]
    harness.add(f"{base}/issues/5/comments", payload=comments if claim else [])
    for n, _, _, first, _ in pulls:
        commit = {"sha": f"c{n}", "commit": {"author": {"date": stamp(first)}}}
        harness.add(f"{base}/pulls/{n}/commits", payload=[commit])
    listed = [
        {
            "number": n,
            "created_at": at(created),
            "merged_at": stamp(merged),
            "body": body,
            "head": {"ref": "topic"},
            "merge_commit_sha": f"m{n}",
        }
        for n, created, merged, _, body in pulls
    ]
    harness.add(f"{base}/pulls --method GET -f state=closed", payload=listed)
    return harness


def page(args, total):
    """One page of a commit list of ``total`` commits."""
    number = int(args[-1].partition("=")[2])
    commit = {"sha": "c", "commit": {"author": {"date": at(80)}}}
    return [commit] * min(100, max(0, total - 100 * (number - 1)))


def recorded(harness, **changes):
    gh = survey.Gh(harness, lambda _: None, 1)
    return record_time.record(5, repo=REPO, gh=gh, now=BASE + 100_000, **changes)


def command(tmp_path, monkeypatch, harness, *args):
    """Run the verb in a synthetic checkout of the repository."""
    checkout = tmp_path / "checkout"
    if not checkout.exists():
        subprocess.run(["git", "init", "-q", str(checkout)], check=True)
        url = f"https://github.com/{REPO}.git"
        remote = ["git", "-C", str(checkout), "remote", "add", "origin", url]
        subprocess.run(remote, check=True)
    monkeypatch.chdir(checkout)
    monkeypatch.setattr(survey, "_run_gh", harness)
    clock = SimpleNamespace(time=lambda: BASE + 100_000, sleep=time.sleep)
    monkeypatch.setattr(record_time, "time", clock)
    return CliRunner().invoke(estimate_group, ["record-time", *args])


def test_catch_up_takes_one_issue_and_saves_nothing_without_evidence(
    tmp_path, monkeypatch
):
    harness = github()
    for args in (["5,6"], ["5-7"], ["all"], ["0"], []):
        assert command(tmp_path, monkeypatch, harness, *args).exit_code == 2, args
    assert harness.calls == []
    for closes, cause in (((1_000,), "no_evidence"), ((), "issue_open")):
        result = command(tmp_path, monkeypatch, github(closes=closes), "5")
        assert result.exit_code == 0
        assert result.output.startswith(f"RECORD none issue=5 cause={cause}")
    assert not (tmp_path / "state" / "superclaude").exists()
    failed = command(tmp_path, monkeypatch, github(fail="timeline"), "5")
    assert (failed.exit_code, failed.output) == (
        1,
        "RECORD failed issue=5 cause=read_failed\n",
    )
    monkeypatch.chdir(tmp_path / "home")
    nowhere = CliRunner().invoke(estimate_group, ["record-time", "5"])
    assert nowhere.output == "RECORD failed issue=5 cause=no_origin\n"
    # files last written before the newest earlier pull request are not scanned
    for name, seconds, written in (
        ("old", (100, 200), 0),
        ("new", (300, 700), 200_000),
    ):
        path = work(tmp_path, name, 5, *seconds)
        os.utime(path, (BASE + written, BASE + written))
    everything = recorded(github())[2]
    assert lengths(everything["windows"][0]) == [100, 100, 400]
    shutil.rmtree(tmp_path / "state" / "superclaude")
    bounded = recorded(github(pulls=[(3, 200_000, None, None, "")]))[2]
    assert lengths(bounded["windows"][0]) == [400]


def test_no_test_reaches_an_external_service(tmp_path):
    work(tmp_path, "s1", 5, 100, 300, 800)
    harness = github(pulls=[(7, 100, 900, 80, "Fixes #5")])
    status, cause, record = recorded(harness)
    assert (status, cause) == ("saved", None)
    assert record["windows"][0]["end_kind"] == "merge"
    assert len(harness.calls) == 4
    for call in harness.calls:
        assert call[2].startswith(f"repos/{REPO}/") and "GET" in call
    for part in ("timeline", "comments", "state=closed", "commits"):
        failing = github(pulls=[(7, 100, 900, 80, "Fixes #5")], fail=part)
        assert recorded(failing)[:2] == ("failed", "read_failed"), part
    assert not (tmp_path / "gh.log").exists()
    with pytest.raises(AssertionError, match="outside the harness"):
        record_time.record(5, repo=REPO)
    assert list((tmp_path / "tmp").iterdir()) == []


def test_a_reply_then_a_wait_inside_one_second_is_a_reply_under_m2(
    tmp_path, monkeypatch
):
    """C-0417: the order is part of the measuring rule, so its name changed."""
    path = tmp_path / "projects" / "-w-widgets" / "s1.jsonl"
    path.parent.mkdir(parents=True, exist_ok=True)
    rows = [
        (at(100)[:-1] + ".200Z", "user"),
        (at(100)[:-1] + ".800Z", "assistant"),
        (at(700), "user"),
    ]
    path.write_text(
        "".join(
            json.dumps(
                {
                    "timestamp": stamp,
                    "sessionId": "s1",
                    "cwd": "/w/widgets/issue-5",
                    "type": kind,
                }
            )
            + "\n"
            for stamp, kind in rows
        )
    )
    stored = built(tmp_path, one_window(1_000))
    window = stored["windows"][0]
    assert window["gaps"] == [[600, "reply"]] and window["method"] == "m2"
    monkeypatch.setattr(record_time, "METHOD", "m1")
    old_record = built(tmp_path, one_window(1_000))
    monkeypatch.undo()
    view = viewed(tmp_path, old_record, "old")
    assert "method_changed" in view["reasons"]
