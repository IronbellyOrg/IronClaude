"""The ``coord_watch`` module (issue 1347, Task 10): the four stages with a hand-built sweep scan.

The scan is a plain dict in ``ctx.upstream["sweep"].payload["sweep"]``, so no sweep runs. The send is
the shared Orca runner, patched to record and answer; the engine path of the same module (a real tick
and ``engine status``) is in ``tests/engine/test_cli.py``.

The module finds the coordinator Run itself (issue 1347, follow-up): the ``world`` fixture answers
``orchestration run-list --json`` with the ``COORD-IronClaude`` Run and ``git -C <root> remote get-url
origin`` with a GitHub URL. ``world.calls`` holds the sends only; the lookups are ``world.reads`` and
``world.git``.
"""

from __future__ import annotations

import builtins
import io
import json
import os
import subprocess
import time
from datetime import datetime, timezone
from pathlib import Path

import pytest

from superclaude.cli.coord_watch import module, state
from superclaude.cli.coord_watch.changes import HEALTH_LIMIT, STUCK_TICKS
from superclaude.cli.engine import orca
from superclaude.cli.engine.contract import ModuleContext, ModuleOutput
from superclaude.cli.sweep.classify import (
    NOTE_CONTRACT_UNREADABLE,
    NOTE_EXITED_UNREADABLE,
    NOTE_TRANSCRIPT_UNREADABLE,
)
from superclaude.cli.sweep.models import JSON_SCHEMA_VERSION

RUN = "run_0123456789ab"  # the coordinator Run of the fixture
OTHER_RUNS = tuple(f"run_{n:012x}" for n in range(1, 6))  # the Runs a busy scan holds
ORIGIN = "https://github.com/IronbellyOrg/IronClaude.git\n"
NOW = datetime(2026, 12, 14, 10, 0, tzinfo=timezone.utc)
BASE = [("orca:d1", "working", None)]
ASKING = [*BASE, ("orca:d2", "waiting on a person", "a")]


def scan(
    root,
    rows,
    runs=(RUN,),
    window="6h",
    *,
    lifecycle=None,
    notes=None,
    rules=None,
    sources=None,
    observed_at="2026-12-14T10:00:00Z",
):
    """A hand-built scan. The keywords (all by row id, default as before) set what a row carries:
    ``lifecycle`` its ``detail.dimensions.lifecycle``, ``notes`` its notes and ``rules`` its rule."""
    lifecycle, notes, rules = lifecycle or {}, notes or {}, rules or {}
    return {
        "schema_version": JSON_SCHEMA_VERSION,
        "observed_at": observed_at,
        "window": window,
        "scope": {"root": str(root), "runs": list(runs)},
        "sources": list(sources or []),
        "rows": [
            {
                "row_id": row_id,
                "class": cls,
                "waiting_kind": kind,
                "rule": rules.get(row_id, "running"),
                "policy": None,
                "person_started": False,
                "detail": {
                    "dimensions": {
                        "result": None,
                        **(
                            {"lifecycle": lifecycle[row_id]}
                            if row_id in lifecycle
                            else {}
                        ),
                    }
                },
                "notes": list(notes.get(row_id, [])),
            }
            for row_id, cls, kind in rows
        ],
    }


@pytest.fixture
def world(tmp_path, monkeypatch):
    root = tmp_path / "checkout"
    root.mkdir()
    folder = tmp_path / "state"
    folder.mkdir()
    calls: list[list[str]] = []  # the sends
    reads: list[list[str]] = []  # the ``run-list`` reads of the lookup
    git: list[list[str]] = []  # the origin reads of the lookup
    answers: list[tuple[int, str]] = []
    # the Runs and the reply of the lookup; a test changes them to make it miss, double or fail
    lookup = {
        "runs": [{"id": RUN, "objective": "COORD-IronClaude: relay"}],
        "reply": None,
        "origin": ORIGIN,
    }

    def runner(argv):
        if list(argv[:2]) == ["orchestration", "run-list"]:
            reads.append(list(argv))
            if lookup["reply"] is not None:
                return lookup["reply"]
            return 0, json.dumps({"ok": True, "result": {"runs": lookup["runs"]}})
        calls.append(list(argv))
        if answers:
            return answers.pop(0)
        return 0, '{"ok":true,"result":{"id":"m1"}}'

    def fake_git(argv, **kwargs):
        git.append(list(argv))
        return subprocess.CompletedProcess(argv, 0, stdout=lookup["origin"], stderr="")

    monkeypatch.setattr(orca, "orca_runner", runner)
    monkeypatch.setattr(subprocess, "run", fake_git)

    def go(data, *, left=100.0, upstream=True):
        sweep = ModuleOutput(True, {"sweep": data}, None, 0)
        ctx = ModuleContext(
            now=NOW,
            deadline=time.monotonic() + left,
            root=root,
            state_dir=folder,
            params={},
            upstream={"sweep": sweep} if upstream else {},
        )
        mod = module.MODULE
        return mod.output(mod.process(mod.ingest(mod.gather(ctx), ctx), ctx), ctx)

    return type(
        "World",
        (),
        {
            "root": root,
            "folder": folder,
            "calls": calls,
            "reads": reads,
            "git": git,
            "lookup": lookup,
            "answers": answers,
            "go": staticmethod(go),
            "scan": staticmethod(lambda rows, **kw: scan(root, rows, **kw)),
        },
    )


def test_a_quiet_seed_is_ok_with_no_reason_and_sends_nothing(world):
    out = world.go(world.scan(BASE))

    assert (out.ok, out.reason, out.exit_code) == (True, None, 0)
    assert world.calls == []
    assert state.load(world.folder).status == "ok"


def test_a_change_is_sent_once_to_the_run_of_the_scan_and_the_module_stays_ok(world):
    world.go(world.scan(BASE))

    out = world.go(world.scan(ASKING))

    assert out.reason is None and out.payload["event_id"]
    [argv] = world.calls
    assert argv[argv.index("--to") + 1] == f"run:{RUN}"
    assert (
        json.loads(argv[argv.index("--payload") + 1])["event_id"]
        == out.payload["event_id"]
    )


def test_the_first_refusal_is_ok_and_the_second_in_a_row_is_send_refused(world):
    world.go(world.scan(BASE))
    world.answers += [(1, '{"ok":false}'), (1, '{"ok":false}')]

    first = world.go(world.scan(ASKING))
    second = world.go(world.scan(ASKING))

    assert (first.ok, first.reason) == (True, None)
    assert (second.ok, second.reason) == (True, "send_refused")


def test_an_answer_that_cannot_be_read_is_send_uncertain(world):
    world.go(world.scan(BASE))
    world.answers.append((0, "not json"))

    out = world.go(world.scan(ASKING))

    assert (out.ok, out.reason) == (True, "send_uncertain")


def test_a_send_skipped_for_lack_of_time_is_send_uncertain_at_the_sender_level_only(
    world,
):
    """Sender level: ``send_wake`` still skips a send with under 30 s left (``test_send.py``); a tick
    that short never gets that far, because it cannot look for the coordinator Run (next test)."""
    from superclaude.cli.coord_watch import send

    ctx = ModuleContext(
        now=NOW,
        deadline=time.monotonic() + 5.0,
        root=world.root,
        state_dir=world.folder,
        params={},
    )

    assert send.send_wake(ctx, RUN, "s", "b", {"a": 1}) == "skipped"
    assert world.calls == []


def test_a_tick_with_under_30_s_left_cannot_look_for_the_run_and_sends_nothing(world):
    """F-03: not enough time ends ``run_mismatch``; no send, and the pending state is as it was."""
    world.go(world.scan(BASE))
    world.answers.append((0, "not json"))
    world.go(world.scan(ASKING))  # an uncertain send leaves a slot
    before = (world.folder / state.STATE_NAME).read_bytes()
    pending = state.load(world.folder).state.pending
    assert pending is not None
    sent, reads, git = len(world.calls), len(world.reads), len(world.git)

    out = world.go(world.scan(ASKING), left=5.0)

    assert (out.ok, out.reason) == (True, "run_mismatch")
    assert "not enough time left" in out.payload["detail"]
    assert (len(world.calls), len(world.reads), len(world.git)) == (sent, reads, git)
    assert (world.folder / state.STATE_NAME).read_bytes() == before
    assert state.load(world.folder).state.pending == pending


def test_a_coordinator_run_outside_a_busy_scan_is_found_and_gets_the_wake(world):
    """5 Runs in the scan, none of them the coordinator's: the lookup, not the scan, picks the Run."""
    world.go(world.scan(BASE, runs=OTHER_RUNS))

    out = world.go(world.scan(ASKING, runs=OTHER_RUNS))

    assert (out.ok, out.reason) == (True, None) and out.payload["event_id"]
    [argv] = world.calls
    assert argv[argv.index("--to") + 1] == f"run:{RUN}"
    assert RUN not in OTHER_RUNS


def test_a_scan_with_no_runs_at_all_still_reaches_the_coordinator_run(world):
    world.go(world.scan(BASE, runs=()))

    out = world.go(world.scan(ASKING, runs=()))

    assert out.reason is None
    [argv] = world.calls
    assert argv[argv.index("--to") + 1] == f"run:{RUN}"


def test_one_tick_reads_the_origin_and_the_run_list_once_each(world):
    world.go(world.scan(BASE))
    world.go(world.scan(ASKING))

    assert len(world.git) == 2 and len(world.reads) == 2  # one of each per tick
    assert world.git[0] == ["git", "-C", str(world.root), "remote", "get-url", "origin"]
    assert world.reads[0] == ["orchestration", "run-list", "--json", "--limit", "100"]


def _missing(world):
    world.lookup["runs"] = [{"id": "run_aaaaaaaaaaaa", "objective": "COORD-Other"}]


def _ambiguous(world):
    second = {"id": "run_bbbbbbbbbbbb", "objective": "COORD-IronClaude"}
    world.lookup["runs"] = [*world.lookup["runs"], second]


def _unreadable_list(world):
    world.lookup["reply"] = (1, "")


def _unreadable_origin(world):
    world.lookup["origin"] = "/srv/git/IronClaude.git\n"


@pytest.mark.parametrize(
    ("break_it", "kind"),
    [
        (_missing, "missing"),
        (_ambiguous, "ambiguous"),
        (_unreadable_list, "unreadable"),
        (_unreadable_origin, "unreadable"),
    ],
    ids=["missing", "ambiguous", "unreadable-list", "unreadable-origin"],
)
def test_a_coordinator_run_not_found_is_run_mismatch_with_no_send_and_no_state(
    world, break_it, kind
):
    break_it(world)

    out = world.go(world.scan(ASKING))

    assert (out.ok, out.reason) == (True, "run_mismatch")
    assert out.payload["event_id"] is None
    assert out.payload["detail"].startswith(
        f"{kind}: "
    )  # F-08: the kind and the message
    assert world.calls == []
    assert not (world.folder / state.STATE_NAME).exists()


def test_an_unusable_scan_is_input_unusable_whatever_the_lookup_would_say(world):
    """The payload checks come first (declared departure): no lookup runs for an unusable scan."""
    world.go(world.scan(BASE))
    _missing(world)
    reads = len(world.reads)

    out = world.go({"schema_version": 999})

    assert (out.ok, out.reason) == (True, "input_unusable")
    assert len(world.reads) == reads and world.calls == []


def test_a_pending_wake_is_resent_on_an_unusable_scan_without_a_lookup(world):
    """F-07, pinned: the lookup runs only for a usable scan, so an unusable scan resends a pending
    slot to the Run it was first addressed to, even when the coordinator Run is gone."""
    world.go(world.scan(BASE))
    world.answers.append((0, "not json"))
    world.go(world.scan(ASKING))  # uncertain: the slot stays
    _missing(world)
    reads = len(world.reads)

    world.go({"schema_version": 999})

    assert len(world.reads) == reads  # no lookup
    assert len(world.calls) == 2  # the first send and the resend
    assert all(a[a.index("--to") + 1] == f"run:{RUN}" for a in world.calls)


def test_a_first_scan_that_is_read_but_not_complete_is_not_seeded_and_says_so(world):
    data = world.scan(ASKING)
    data["sources"] = [{"name": "orca worker-list", "unscanned": "timed out"}]

    out = world.go(data)

    assert (out.ok, out.reason) == (True, "not_seeded")
    assert world.calls == [] and not (world.folder / state.STATE_NAME).exists()
    assert world.go(world.scan(BASE)).reason is None  # a complete scan seeds it


def test_a_row_that_stays_unread_for_six_scans_is_stuck_partial_until_it_is_read(world):
    """Review of PR 1358 (Codex, round 4): stalled coverage must not look like a healthy watcher."""
    world.go(world.scan(BASE))

    def unread():
        data = world.scan(BASE)
        data["rows"][0]["notes"] = [
            NOTE_TRANSCRIPT_UNREADABLE
        ]  # the row was not read this scan
        return data

    reasons = [world.go(unread()).reason for _ in range(STUCK_TICKS)]

    assert reasons == [None] * (STUCK_TICKS - 1) + ["stuck_partial"]
    assert world.go(unread()).reason == "stuck_partial"  # and it stays so
    assert world.go(world.scan(BASE)).reason is None  # read again: healthy again
    assert world.calls == []


# --- settled rows whose worktree was removed (issue 1443) -------------------------------------------------

GONE = "worktree removed: contract gone"


def src(name, unscanned):
    return {
        "name": name,
        "coverage": "unscanned",
        "age_seconds": None,
        "unscanned": unscanned,
    }


def live_shaped(world, observed_at="2026-12-14T10:00:00Z", *, outside_root=False):
    """The shape of the live sweep of 2026-12-17: 11 settled rows with the contract note and the gone
    source (three of them name it twice), 2 settled rows with the exit note (one is a terminal ask) and
    3 large worktrees whose git status was not read. Nothing in it can be read again."""
    gone_ids = [f"orca:g{n}" for n in range(11)]
    rows = [(i, "could not determine", None) for i in gone_ids]
    rows += [
        ("orca:x1", "could not determine", None),
        ("orca:x2", "waiting on a person", "a"),
    ]
    notes = {i: [NOTE_CONTRACT_UNREADABLE] for i in gone_ids}
    notes["orca:x1"] = [NOTE_EXITED_UNREADABLE]
    notes["orca:x2"] = [NOTE_EXITED_UNREADABLE]
    sources = [src(f"contract g{n}", GONE) for n in range(11)]
    sources += [src(f"contract g{n}", GONE) for n in (1, 2, 3)]
    sources += [
        src(f"git status /wt/large{n}", "worktree not readable") for n in range(3)
    ]
    if outside_root:
        sources[0] = src("contract g0", "outside root")
    return world.scan(
        rows,
        lifecycle={row_id: "settled" for row_id, _, _ in rows},
        notes=notes,
        rules={"orca:x2": "terminal_ask"},
        sources=sources,
        observed_at=observed_at,
    )


def test_a_live_shaped_first_scan_seeds_and_sends_nothing(world):
    out = world.go(live_shaped(world))

    assert (out.ok, out.reason) == (True, None)
    assert (world.folder / state.STATE_NAME).exists()
    assert world.calls == []


def test_a_live_shaped_scan_seen_again_and_again_is_never_stuck_and_sends_nothing(
    world,
):
    scans = STUCK_TICKS + 2
    reasons = [
        world.go(live_shaped(world, f"2026-12-14T10:{n * 5:02d}:00Z")).reason
        for n in range(scans)
    ]

    assert reasons == [None] * scans
    assert world.calls == []


def test_a_live_shaped_scan_with_one_outside_root_row_is_not_seeded(world):
    out = world.go(live_shaped(world, outside_root=True))

    assert (out.ok, out.reason) == (True, "not_seeded")
    assert world.calls == [] and not (world.folder / state.STATE_NAME).exists()


def minute(n):
    """The ``observed_at`` of scan n: the scans are 5 minutes apart, over the 240 s hysteresis."""
    return f"2026-12-14T10:{n * 5:02d}:00Z"


def cleaned_scan(world, n, rows=(("orca:d1", "could not determine", None),)):
    """The row after its worktree was removed: settled, contract note, the gone source, rule fallback."""
    return world.scan(
        list(rows),
        lifecycle={"orca:d1": "settled"},
        notes={"orca:d1": [NOTE_CONTRACT_UNREADABLE]},
        rules={"orca:d1": "fallback"},
        sources=[src("contract d1", GONE)],
        observed_at=minute(n),
    )


def test_a_finished_row_cleaned_up_after_seeding_sends_nothing_and_is_never_stuck(
    world,
):
    world.go(world.scan([("orca:d1", "finished", None)], observed_at=minute(0)))

    scans = STUCK_TICKS + 2
    reasons = [world.go(cleaned_scan(world, n)).reason for n in range(1, scans + 1)]

    assert reasons == [None] * scans
    assert world.calls == []


def test_a_working_row_that_is_cleaned_up_still_sends_its_change_once(world):
    world.go(world.scan(BASE, observed_at=minute(0)))

    for n in range(1, 6):
        world.go(cleaned_scan(world, n))

    assert (
        len(world.calls) == 1
    )  # the candidate of scan 1 is confirmed by scan 2, then it is the baseline


def test_a_cleaned_row_that_gains_a_waiting_kind_sends_no_decision_change(world):
    # Issue 989 (requirements 8.7, FR-027): the watcher no longer emits decision kinds, so a cleaned
    # row that gains a waiting kind sends nothing; ``asks outstanding --if-changed`` shows the decision.
    world.go(world.scan([("orca:d1", "finished", None)], observed_at=minute(0)))
    world.go(cleaned_scan(world, 1))
    assert world.calls == []

    out = world.go(
        cleaned_scan(world, 2, rows=[("orca:d1", "waiting on a person", "a")])
    )

    assert (
        out.reason is None
    )  # the module stays healthy: the muted change is not a failure
    assert world.calls == []


def test_a_scan_that_cannot_be_read_is_input_unusable(world):
    world.go(world.scan(BASE))

    out = world.go({"schema_version": 999})

    assert (out.ok, out.reason) == (True, "input_unusable")
    assert world.calls == []


def test_a_missing_hand_off_is_input_unusable(world):
    out = world.go(None, upstream=False)

    assert (out.ok, out.reason) == (True, "input_unusable")


def test_a_changed_window_is_input_unusable(world):
    world.go(world.scan(BASE))

    out = world.go(world.scan(BASE, window="12h"))

    assert out.reason == "input_unusable"


def test_an_invalid_state_file_is_state_invalid_and_stays_as_it_was(world):
    path = world.folder / state.STATE_NAME
    path.write_bytes(b"[1, 2]")

    out = world.go(world.scan(ASKING))

    assert (out.ok, out.reason) == (True, "state_invalid")
    assert world.calls == [] and path.read_bytes() == b"[1, 2]"


def test_repeated_unreadable_scans_end_degraded_with_a_watch_degraded_event(world):
    world.go(world.scan(BASE))
    for _ in range(HEALTH_LIMIT):
        out = world.go({"schema_version": 999})

    assert (
        world.calls
        and "watch_degraded" in world.calls[-1][world.calls[-1].index("--payload") + 1]
    )
    assert state.load(world.folder).state.degraded is True
    assert out.reason in ("input_unusable", "watch_degraded")


def test_an_exception_in_a_stage_is_left_to_the_engine_to_record_as_failed(
    world, monkeypatch
):
    def boom(*a, **k):
        raise RuntimeError("disk gone")

    monkeypatch.setattr(module.pending, "tick", boom)

    with pytest.raises(RuntimeError):
        world.go(world.scan(BASE))


def test_the_module_starts_only_the_allowed_argv_reads_nothing_in_the_checkout_and_never_asks_for_cwd(
    world, monkeypatch
):
    """The allowed argv are the send, the ``run-list`` read and the one origin read (F-04)."""
    world.go(world.scan(BASE))  # the seed, before the spies
    (world.root / "secret.txt").write_text("secret")
    inside = str(world.root.resolve()) + os.sep
    touched: list[str] = []

    def watch(real):
        def spy(path, *args, **kw):
            touched.append(os.fspath(path))
            return real(path, *args, **kw)

        return spy

    def never(*args, **kw):
        raise AssertionError("a process or the current folder was used")

    real_open = builtins.open
    monkeypatch.setattr(builtins, "open", watch(real_open))
    monkeypatch.setattr(io, "open", watch(io.open))
    for name in ("listdir", "scandir", "lstat", "stat"):
        monkeypatch.setattr(os, name, watch(getattr(os, name)))
    started: list[list[str]] = []
    origin = ["git", "-C", str(world.root), "remote", "get-url", "origin"]

    def only_the_origin_read(argv, **kw):
        if list(argv) != origin:
            raise AssertionError(f"a process other than the origin read: {argv}")
        started.append(list(argv))
        return subprocess.CompletedProcess(argv, 0, stdout=ORIGIN, stderr="")

    for name in ("Popen", "call", "check_call", "check_output"):
        monkeypatch.setattr(subprocess, name, never)
    monkeypatch.setattr(subprocess, "run", only_the_origin_read)
    monkeypatch.setattr(os, "getcwd", never)
    monkeypatch.setattr(Path, "cwd", never)

    out = world.go(world.scan(ASKING))

    assert out.reason is None and len(world.calls) == 1  # the one allowed send
    assert (
        started == [origin] and len(world.reads) == 2
    )  # the seed's read and this tick's
    assert [p for p in touched if p.startswith(inside)] == []
