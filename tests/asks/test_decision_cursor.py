"""Recording observed asks in the decision ledger (issue 989, Task 9) and the forward reader (Task 11).

``record_scan`` appends one ``asked`` event per own-project ask of a scan to the source of the ask's
worktree. Every test writes under ``tmp_path``; the ``world`` fixture asserts it (M-7). Check A
(requirements 14.3) builds its asks with the real detector, so the suppressed marker copy of a
Dispatch ask is the detector's own doing.
"""

from __future__ import annotations

import hashlib
import json
import os
import stat
import subprocess
import sys
from dataclasses import dataclass
from datetime import datetime, timezone
from pathlib import Path

import pytest

from superclaude.cli.asks import decision_ingest as di
from superclaude.cli.asks import relay, store
from superclaude.cli.asks.decision_fold import fold
from superclaude.cli.asks.decision_ingest import (
    BY,
    ForwardReader,
    ForwardResult,
    SourceMap,
    Unwritten,
    cursor_path,
    record_scan,
    source_map,
)
from superclaude.cli.asks.decision_match import short_code
from superclaude.cli.asks.decision_record import build_event_id
from superclaude.cli.asks.decision_store import (
    LOCK_NAME,
    Checkout,
    Failure,
    Source,
    read_source,
)
from superclaude.cli.engine.clock import iso_utc, parse_time
from superclaude.cli.engine.state import engine_dir, locked, root_key
from superclaude.cli.sweep.asks import detect_asks
from superclaude.cli.sweep.report import sanitize
from tests.asks import test_decision_matching as tm
from tests.asks.test_decision_append import lines_of
from tests.asks.test_decision_rollup import FakeGit, porcelain

NOW = datetime(2026, 12, 18, 9, 0, 0, tzinfo=timezone.utc)
LATER = datetime(2026, 12, 18, 9, 5, 0, tzinfo=timezone.utc)
RUN = "run_0123456789ab"
SESSION = "6f1c2d40"


@dataclass
class World:
    """A main checkout, three registered worktrees (one the Coordinator) and one stray folder."""

    main: Path
    w1: Path
    w2: Path
    coordinator: Path
    stray: Path

    @property
    def registered(self) -> list[Source]:
        return [
            Source("IronClaude", self.main, "master"),
            Source("issue-989", self.w1, "ironbelly/issue-989"),
            Source("issue-7", self.w2, "ironbelly/issue-7"),
            Source("Coordinator", self.coordinator, "Coordinator"),
        ]

    @property
    def sources(self) -> SourceMap:
        return SourceMap(self.registered, Checkout(self.coordinator))

    def key(self, folder: Path) -> str:
        return relay._project_key(str(folder))

    def payload(self, *asks: dict) -> dict:
        return {"asks": list(asks), "scope": {"runs": [RUN], "root": str(self.main)}}

    def ask(self, ask_id: str, folder: Path | None = None, **over) -> dict:
        base = {
            "ask_id": ask_id,
            "kind": "marker",
            "row_id": f"transcript:{ask_id.split(':')[1]}",
            "question": f"Question of {ask_id}?",
            "options": [],
            "record_time": "2026-12-18T08:00:00Z",
            "project_key": self.key(folder or self.w1),
        }
        base.update(over)
        return base

    @property
    def w1_file(self) -> Path:
        return self.w1 / ".dev" / "decisions" / "issue-989.jsonl"

    @property
    def w2_file(self) -> Path:
        return self.w2 / ".dev" / "decisions" / "issue-7.jsonl"

    @property
    def coordinator_file(self) -> Path:
        return self.coordinator / ".dev" / "decisions" / "Coordinator.jsonl"


@pytest.fixture
def world(tmp_path: Path) -> World:
    base = tmp_path.resolve()
    made = World(
        main=base / "IronClaude",
        w1=base / "worktrees" / "IronClaude" / "issue-989",
        w2=base / "worktrees" / "IronClaude" / "issue-7",
        coordinator=base / "worktrees" / "IronClaude" / "Coordinator",
        stray=base / "worktrees" / "IronClaude" / "stray",
    )
    (made.main / ".git").mkdir(parents=True)
    for folder in (made.w1, made.w2, made.coordinator, made.stray):
        folder.mkdir(parents=True)
    for folder in (made.main, made.w1, made.w2, made.coordinator, made.stray):
        assert base in folder.parents  # every writable root is temporary
    return made


def asked_events(path: Path) -> list[dict]:
    return [e for e in lines_of(path) if e["event"] == "asked"]


def flags_of(path: Path, reason: str) -> list[dict]:
    return [
        e for e in lines_of(path) if e["event"] == "flagged" and e["reason"] == reason
    ]


# ---------------------------------------------- check A, through the real detector


def record(kind: str, uuid: str, minute: int, content: list[dict]) -> dict:
    return {
        "type": kind,
        "uuid": uuid,
        "timestamp": f"2026-12-18T08:{minute:02d}:00Z",
        "message": {"content": content},
    }


def transcript() -> list[dict]:
    """A marker ask, a selection ask and a Dispatch ask whose marker copy follows it."""
    text = lambda t: {"type": "text", "text": t}  # noqa: E731
    return [
        record(
            "assistant",
            "u1",
            1,
            [text("DECISION NEEDED: Approve the plan?\n1. yes\n2. no")],
        ),
        record(
            "assistant",
            "u2",
            2,
            [
                {
                    "type": "tool_use",
                    "id": "toolu_sel",
                    "name": "AskUserQuestion",
                    "input": {
                        "questions": [
                            {
                                "question": "Which branch should the fix target?",
                                "options": [
                                    {"label": "integration", "description": "testing"},
                                    {"label": "master", "description": "production"},
                                ],
                            }
                        ]
                    },
                }
            ],
        ),
        record(
            "assistant",
            "u3",
            3,
            [
                {
                    "type": "tool_use",
                    "id": "toolu_disp",
                    "name": "Bash",
                    "input": {
                        "command": "orca orchestration ask --to run:x --question 'Use A or B?'"
                    },
                }
            ],
        ),
        record("assistant", "u4", 4, [text("DECISION NEEDED: Use A or B?")]),
    ]


def detector_payload(world: World) -> dict:
    found = detect_asks(transcript(), SESSION, parse_time)
    asks = [
        {
            "ask_id": a.ask_id,
            "kind": a.kind,
            "row_id": "orca:disp_1"
            if a.kind == "dispatch"
            else f"transcript:{SESSION}",
            "question": a.question,
            "options": [{"label": lb, "description": d} for lb, d in a.options],
            "record_time": iso_utc(a.record_ts),
            "moved_on": a.moved_on,
            "multi_select": a.multi_select,
            "alias": a.alias,
            "project_key": world.key(world.w1),
        }
        for a in found
    ]
    return world.payload(
        *asks, world.ask("ask1:FOREIGN:rec:x#0", project_key="-somewhere-else")
    )


def test_check_a_one_marker_seen_twice_one_selection_one_dispatch_give_three_asked(
    world,
):
    payload = detector_payload(world)
    assert sorted(a["kind"] for a in payload["asks"][:-1]) == [
        "dispatch",
        "marker",
        "selection",
    ]  # the detector dropped the marker copy of the Dispatch ask

    first = record_scan(payload, NOW, sources=world.sources)
    after_first = world.w1_file.read_bytes()
    again = record_scan(payload, LATER, sources=world.sources)  # the marker seen twice

    assert (first.asked, first.unchanged, first.unwritten) == (3, 0, [])
    assert (again.asked, again.flagged, again.unchanged) == (0, 0, 3)
    assert world.w1_file.read_bytes() == after_first  # zero lines for a repeat
    events = asked_events(world.w1_file)
    assert len(events) == 3 and len(lines_of(world.w1_file)) == 3
    by_kind = {e["kind"]: e for e in events}
    dispatch = by_kind["dispatch"]
    assert (
        dispatch["ask_id"] == f"ask1:{SESSION}:tu:toolu_disp"
    )  # keeps its tu: identity
    assert dispatch["dispatch"] == "disp_1"
    assert by_kind["selection"]["ask_id"] == f"ask1:{SESSION}:tu:toolu_sel"
    assert by_kind["marker"]["ask_id"] == f"ask1:{SESSION}:rec:u1#0"
    assert not world.coordinator_file.exists()  # the foreign ask went nowhere
    assert not world.w2_file.exists()


def test_an_asked_event_holds_the_ask_verbatim_and_its_own_times(world):
    payload = detector_payload(world)
    record_scan(payload, NOW, sources=world.sources)

    wanted = {a["ask_id"]: a for a in payload["asks"][:-1]}
    for event in asked_events(world.w1_file):
        ask = wanted[event["ask_id"]]
        assert event["event_id"] == build_event_id("asked", ask_id=event["ask_id"])
        assert event["by"] == BY == "engine:asks"
        assert event["at"] == iso_utc(NOW)  # written at the tick
        assert event["asked_at"] == ask["record_time"]  # the ask record's time
        assert event["asked_at"] != event["at"]
        assert event["question"] == ask["question"]
        assert event["options"] == ask["options"]
        assert event["payload_hash"] == store.payload_hash(ask)
        assert event["code"] == short_code(event["ask_id"], set())
        assert (event["worktree"], event["session"], event["run"]) == (
            "issue-989",
            SESSION,
            RUN,
        )
    selection = next(e for e in asked_events(world.w1_file) if e["kind"] == "selection")
    assert selection["options"] == [
        {"label": "integration", "description": "testing"},
        {"label": "master", "description": "production"},
    ]


def test_an_ask_without_a_usable_record_time_gets_a_null_asked_at_not_scan_time(world):
    ask = world.ask("ask1:S1:rec:a#0", record_time="not a time")
    summary = record_scan(world.payload(ask), NOW, sources=world.sources)
    assert summary.asked == 1
    [event] = asked_events(world.w1_file)
    assert event["asked_at"] is None


def test_the_run_id_argument_wins_over_the_run_of_the_scan(world):
    record_scan(
        world.payload(world.ask("ask1:S1:rec:a#0")),
        NOW,
        sources=world.sources,
        run_id="run_ffffffffffff",
    )
    assert asked_events(world.w1_file)[0]["run"] == "run_ffffffffffff"


def test_each_ask_goes_to_the_source_of_its_own_worktree(world):
    payload = world.payload(
        world.ask("ask1:A:rec:a#0", world.w1),
        world.ask("ask1:B:rec:b#0", world.w2),
        world.ask("ask1:C:rec:c#0", world.main),
        world.ask("ask1:D:rec:d#0", world.coordinator),
    )
    summary = record_scan(payload, NOW, sources=world.sources)
    assert summary.asked == 4
    assert [e["ask_id"] for e in asked_events(world.w1_file)] == ["ask1:A:rec:a#0"]
    assert [e["worktree"] for e in asked_events(world.w2_file)] == ["issue-7"]
    main_file = world.main / ".dev" / "decisions" / "IronClaude.jsonl"
    assert [e["worktree"] for e in asked_events(main_file)] == ["IronClaude"]
    # the Coordinator's own asks go to Coordinator.jsonl, whatever its folder is called
    assert [e["ask_id"] for e in asked_events(world.coordinator_file)] == [
        "ask1:D:rec:d#0"
    ]
    assert not (world.coordinator / ".dev" / "decisions" / "Coordinator.jsonl").is_dir()


# ------------------------------------------------------------- restart and leaving


RESTART = """
import json, sys
from pathlib import Path
from superclaude.cli.asks.decision_fold import fold
from superclaude.cli.asks.decision_store import read_source
pairs = [(Path(p).name, read_source(Path(p))) for p in sys.argv[1:]]
print(json.dumps([row.ask_id for row in fold(pairs).outstanding]))
"""


def outstanding_in_a_new_process(*files: Path) -> list[str]:
    done = subprocess.run(
        [sys.executable, "-I", "-c", RESTART, *map(str, files)],
        capture_output=True,
        text=True,
        check=True,
    )
    return json.loads(done.stdout)


def test_a_restart_lists_the_same_open_ask_ids(world):
    payload = detector_payload(world)
    record_scan(payload, NOW, sources=world.sources)
    here = fold([("issue-989", read_source(world.w1_file))])

    there = outstanding_in_a_new_process(world.w1_file)

    assert there == [row.ask_id for row in here.outstanding]
    assert sorted(there) == sorted(a["ask_id"] for a in payload["asks"][:-1])


def test_an_ask_that_leaves_a_scan_or_is_coverage_excluded_stays_open_in_the_fold(
    world, tmp_path
):
    ledger = tmp_path / "state" / "asks.json"
    gone = world.ask(
        "ask1:S1:rec:a#0"
    )  # its session is read again and the ask is not there
    excluded = world.ask("ask1:S2:rec:b#0")  # its session is left out of ask coverage
    first = world.payload(gone, excluded)
    record_scan(first, NOW, sources=world.sources)
    store.observe(ledger, first["asks"], NOW, True, run_id=RUN)

    empty = world.payload()
    store.observe(
        ledger,
        [],
        LATER,
        True,
        run_id=RUN,
        excluded=frozenset({"transcript:S2"}),
    )
    summary = record_scan(empty, LATER, sources=world.sources)

    rows = store.read_store(ledger)["asks"]
    assert rows["ask1:S1:rec:a#0"]["resolution"] == "reply_observed"
    assert rows["ask1:S2:rec:b#0"]["resolution"] == "coverage_excluded"
    assert (summary.asked, summary.unchanged, summary.unwritten) == (0, 0, [])
    assert sorted(outstanding_in_a_new_process(world.w1_file)) == [
        "ask1:S1:rec:a#0",
        "ask1:S2:rec:b#0",
    ]


# ------------------------------------------------------------- lock timeout


def test_a_lock_timeout_names_the_unwritten_asks_and_raises_nothing(world, monkeypatch):
    calls = []
    real = di.append
    monkeypatch.setattr(
        di, "append", lambda dest, *a, **k: calls.append(dest) or real(dest, *a, **k)
    )
    payload = world.payload(
        world.ask("ask1:A:rec:a#0", world.w1),
        world.ask("ask1:B:rec:b#0", world.w1),
        world.ask("ask1:C:rec:c#0", world.w2),
    )
    world.w1_file.parent.mkdir(parents=True)
    with locked(world.w1_file, lock_name=LOCK_NAME):
        summary = record_scan(payload, NOW, sources=world.sources, lock_timeout=0.2)

    assert summary.lock_timeout is True
    assert summary.unwritten == [
        Unwritten("ask1:A:rec:a#0", "lock_timeout"),
        Unwritten("ask1:B:rec:b#0", "lock_timeout"),
    ]
    assert summary.asked == 1  # the other worktree's source was free
    assert not world.w1_file.exists()
    assert calls.count(world.w1_file) == 1  # the busy source is not waited on twice

    retry = record_scan(payload, LATER, sources=world.sources)  # the next tick
    assert (retry.asked, retry.unchanged, retry.unwritten) == (2, 1, [])
    assert len(asked_events(world.w1_file)) == 2


# ------------------------------------------------------ unresolved and conflicts


def test_an_ask_with_no_registered_worktree_goes_to_the_coordinator_with_a_flag(world):
    ask = world.ask(
        "ask1:Z:rec:z#0", world.stray
    )  # an own folder that is not registered
    payload = world.payload(ask)

    summary = record_scan(payload, NOW, sources=world.sources)
    written = world.coordinator_file.read_bytes()
    again = record_scan(payload, LATER, sources=world.sources)

    assert (summary.asked, summary.flagged) == (1, 1)
    [event] = asked_events(world.coordinator_file)
    assert event["worktree"] is None and event["ask_id"] == ask["ask_id"]
    [flag] = flags_of(world.coordinator_file, "unresolved_worktree")
    assert flag["ask_id"] == ask["ask_id"] and flag["candidates"] == [ask["ask_id"]]
    assert flag["by"] == BY
    assert (again.asked, again.flagged, again.unchanged) == (0, 0, 1)
    assert world.coordinator_file.read_bytes() == written


def test_two_registered_roots_with_one_key_leave_the_ask_unresolved(world):
    twin = Source("twin", world.stray, "twin")  # same folder under a second name
    sources = SourceMap(
        [*world.registered, Source("stray", world.stray), twin],
        Checkout(world.coordinator),
    )
    record_scan(
        world.payload(world.ask("ask1:Z:rec:z#0", world.stray)), NOW, sources=sources
    )
    assert asked_events(world.coordinator_file)[0]["worktree"] is None


def test_without_a_coordinator_checkout_local_recording_continues(world):
    sources = SourceMap(world.registered, Failure("coordinator_checkout_missing"))
    payload = world.payload(
        world.ask("ask1:A:rec:a#0", world.w1),
        world.ask("ask1:Z:rec:z#0", world.stray),
    )

    summary = record_scan(payload, NOW, sources=sources)

    assert summary.asked == 1 and len(asked_events(world.w1_file)) == 1
    assert summary.unwritten == [
        Unwritten("ask1:Z:rec:z#0", "coordinator_checkout_missing")
    ]
    assert not world.coordinator_file.exists()


def test_a_changed_payload_under_one_ask_id_writes_one_conflict_flag_and_no_second_asked(
    world,
):
    ask = world.ask("ask1:S1:rec:a#0", question="Approve the plan?")
    record_scan(world.payload(ask), NOW, sources=world.sources)
    changed = world.payload({**ask, "question": "Approve the revised plan?"})

    first = record_scan(changed, LATER, sources=world.sources)
    written = world.w1_file.read_bytes()
    second = record_scan(changed, LATER, sources=world.sources)

    assert (first.asked, first.flagged) == (0, 1)
    assert (second.asked, second.flagged, second.unchanged) == (0, 0, 0)
    assert world.w1_file.read_bytes() == written
    [original] = asked_events(world.w1_file)
    assert original["question"] == "Approve the plan?"
    [flag] = flags_of(world.w1_file, "payload_conflict")
    assert flag["refused"]["question"] == "Approve the revised plan?"
    assert flag["refused"]["code"] == original["code"]
    assert flag["event_id"].endswith(f":{store.payload_hash(changed['asks'][0])}")


def test_a_code_held_by_another_open_ask_is_lengthened_to_eight_hex(world):
    seen: dict[str, str] = {}
    pair = None
    for i in range(100000):
        ask_id = f"ask1:S1:tu:{i}"
        code = short_code(ask_id, set())
        if code in seen:
            pair = (seen[code], ask_id)
            break
        seen[code] = ask_id
    assert pair is not None
    payload = world.payload(
        *(world.ask(i, kind="selection", row_id="transcript:S1") for i in pair)
    )

    record_scan(payload, NOW, sources=world.sources)
    codes = {e["ask_id"]: e["code"] for e in asked_events(world.w1_file)}

    assert codes[pair[0]] == short_code(pair[0], set())
    assert len(codes[pair[1]]) == len("q-") + 8
    assert codes[pair[1]].startswith(codes[pair[0]])
    record_scan(payload, LATER, sources=world.sources)  # a known ask keeps its code
    assert len(lines_of(world.w1_file)) == 2


# ------------------------------------------------------------- the lookups


def test_source_map_uses_the_two_lookups_of_the_store(world):
    git = FakeGit(
        porcelain(
            (world.main, "master"),
            (world.w1, "ironbelly/issue-989"),
            (world.coordinator, "Coordinator"),
        )
    )

    sources = source_map(git, world.main)
    summary = record_scan(
        world.payload(world.ask("ask1:A:rec:a#0")), NOW, sources=sources
    )

    assert [s.name for s in sources.registered] == [
        "IronClaude",
        "issue-989",
        "Coordinator",
    ]
    assert sources.coordinator == Checkout(world.coordinator)
    assert summary.asked == 1 and len(asked_events(world.w1_file)) == 1
    assert all(
        argv[0] == "-C" for argv in git.seen
    )  # reads only, none made by record_scan


def test_when_git_cannot_list_the_worktrees_nothing_is_written(world):
    sources = source_map(FakeGit(1), world.main)
    payload = world.payload(world.ask("ask1:A:rec:a#0"), world.ask("ask1:B:rec:b#0"))

    summary = record_scan(payload, NOW, sources=sources)

    assert summary.unwritten == [
        Unwritten("ask1:A:rec:a#0", "worktree_list_failed"),
        Unwritten("ask1:B:rec:b#0", "worktree_list_failed"),
    ]
    assert not (world.w1 / ".dev").exists()
    assert not (world.coordinator / ".dev").exists()


def test_a_scan_with_no_own_asks_writes_and_reads_nothing(world):
    summary = record_scan(world.payload(), NOW, sources=world.sources)
    assert summary == di.IngestSummary()
    assert not (world.w1 / ".dev").exists()


# =====================================================================================
# Task 11: the forward transcript reader and its cursor (requirements 6.11, check J)
#
# Every transcript and cursor file is written under ``tmp_path``. The records come from the
# builders of ``test_decision_matching`` (``says``, ``uses``, ``person``, ``returns``). A test
# that builds a SUCCESSFUL tool result through ``returns`` builds a stand-in for a result shape
# nobody has captured (requirements open item O-2) and carries ``@pytest.mark.stand_in``; the
# tests with no mark build no result, or only an error result.
# =====================================================================================

SEL_ID = f"ask1:{SESSION}:tu:toolu_sel"
MARK_A = f"ask1:{SESSION}:rec:aaaa1111#0"
MARK_B = f"ask1:{SESSION}:rec:bbbb2222#0"
PICK_MASTER = tm.pairs((tm.Q_BRANCH, "master"))


def tape_path(world: World, tmp_path: Path, folder: Path | None = None) -> Path:
    """The transcript of ``SESSION`` in the project folder of ``folder`` (default: w1)."""
    base = tmp_path.resolve() / "projects" / world.key(folder or world.w1)
    base.mkdir(parents=True, exist_ok=True)
    assert tmp_path.resolve() in base.parents  # every writable root is temporary
    return base / f"{SESSION}.jsonl"


def put(path: Path, *records: dict, partial: str = "") -> int:
    """Append whole records (and an unfinished last line) to the transcript; returns its size."""
    with open(path, "ab") as handle:
        for item in records:
            handle.write(json.dumps(item).encode() + b"\n")
        handle.write(partial.encode())
    return path.stat().st_size


def pick(minute: int = 1, uuid: str = "s1") -> dict:
    """The tool use of a selection ask with the branch question."""
    return tm.uses(
        uuid,
        "toolu_sel",
        "AskUserQuestion",
        {"questions": [{"question": tm.Q_BRANCH, "options": tm.BRANCHES}]},
        minute,
    )


def reader(world: World, tmp_path: Path, **kw) -> ForwardReader:
    """A new reader (so nothing is kept in memory between two reads) over the shared cursor file."""
    cursor = cursor_path(world.main, tmp_path / "state")
    assert tmp_path.resolve() in cursor.resolve().parents
    return ForwardReader(cursor, sources=world.sources, **kw)


def tick(world: World, tmp_path: Path, tape: Path | list[Path], **kw) -> ForwardResult:
    paths = tape if isinstance(tape, list) else [tape]
    return reader(world, tmp_path, **kw).read(paths, budget_s=60.0, now=NOW)


def cursor_entry(world: World, tmp_path: Path, tape: Path) -> dict:
    data = json.loads(cursor_path(world.main, tmp_path / "state").read_text())
    return data["transcripts"][str(tape)]


def events_named(path: Path, name: str) -> list[dict]:
    return [e for e in lines_of(path) if e["event"] == name]


def outstanding_ids(world: World) -> list[str]:
    folded = fold([("issue-989", read_source(world.w1_file))])
    return [r.ask_id for r in folded.outstanding]


def snapshot(world: World) -> bytes:
    return world.w1_file.read_bytes()


def assert_no_duplicate_lines(path: Path) -> None:
    ids = [e["event_id"] for e in lines_of(path)]
    assert len(ids) == len(set(ids))


def padding(count: int) -> list[dict]:
    """Assistant records with no ask in them."""
    return [
        {
            "type": "assistant",
            "uuid": f"pad{n:04d}",
            "timestamp": "2026-12-18T09:00:00Z",
            "message": {
                "content": [
                    {"type": "text", "text": f"working on step {n} " + "x" * 40}
                ]
            },
        }
        for n in range(count)
    ]


# ------------------------------------------------------------- the cursor file


def test_the_cursor_lives_in_the_asks_folder_of_the_engine_state_of_the_root(
    world, tmp_path
):
    path = cursor_path(world.main, tmp_path / "state")
    assert path == (
        engine_dir(root_key(world.main), tmp_path / "state")
        / "asks"
        / "decision-cursor.json"
    )
    tape = tape_path(world, tmp_path)
    put(tape, tm.says("aaaa1111", "Approve the plan?", 1))

    tick(world, tmp_path, tape)

    assert path.is_file()
    assert stat.S_IMODE(path.stat().st_mode) == 0o600
    assert stat.S_IMODE(path.parent.stat().st_mode) == 0o700
    assert not list(
        path.parent.glob("*.tmp.*")
    )  # write_atomic leaves no temporary file
    entry = cursor_entry(world, tmp_path, tape)
    assert entry["inode"] == tape.stat().st_ino
    assert entry["offset"] == tape.stat().st_size  # the byte after the last complete LF
    tail = tape.read_bytes()[-di.ANCHOR_BYTES :]
    assert entry["anchor"] == hashlib.sha256(tail).hexdigest()


def test_the_read_cap_is_the_four_mebibytes_the_sweep_reads_whole():
    assert di.READ_CAP == 4 * 1024 * 1024 == di.TRANSCRIPT_TAIL  # sweep/probes.py:121


# ------------------------------------------------------------------ check J


@pytest.mark.stand_in
def test_check_j_a_selection_ask_and_its_valid_result_between_two_ticks_give_asked_and_answered(
    world, tmp_path
):
    tape = tape_path(world, tmp_path)
    put(tape, pick(minute=1), tm.returns("u1", "toolu_sel", PICK_MASTER, 2))

    out = tick(world, tmp_path, tape)

    assert [e["event"] for e in lines_of(world.w1_file)] == ["asked", "answered"]
    [asked] = asked_events(world.w1_file)
    [answered] = events_named(world.w1_file, "answered")
    assert (asked["ask_id"], asked["kind"], asked["worktree"]) == (
        SEL_ID,
        "selection",
        "issue-989",
    )
    assert asked["asked_at"] == "2026-12-18T08:01:00Z"  # the ask record's time
    assert asked["at"] == answered["at"] == iso_utc(NOW)  # written at the tick
    assert answered["answer"] == "master"  # only the label
    assert (answered["channel"], answered["match"], answered["by"]) == (
        "selection",
        "tool_result",
        BY,
    )
    assert answered["evidence_at"] == "2026-12-18T08:02:00Z"  # the result record's time
    assert answered["evidence"]["tool_use_id"] == "toolu_sel"
    assert answered["payload_hash"] == asked["payload_hash"]
    assert [(a.asked["ask_id"], a.settled_by) for a in out.asks] == [(SEL_ID, "u1")]
    assert [e["event_id"] for e in out.answers] == [answered["event_id"]]
    assert out.behind is False and out.unwritten == []
    assert outstanding_ids(world) == []  # only the owner's choice closed it


@pytest.mark.stand_in
def test_check_j_a_selection_ask_in_one_tick_and_its_result_in_the_next(
    world, tmp_path
):
    tape = tape_path(world, tmp_path)
    put(tape, pick(minute=1))
    first = tick(world, tmp_path, tape)
    assert [e["event"] for e in lines_of(world.w1_file)] == ["asked"]
    assert [a.settled_by for a in first.asks] == [None]  # open
    assert outstanding_ids(world) == [SEL_ID]

    put(tape, tm.returns("u1", "toolu_sel", PICK_MASTER, 2))
    second = tick(world, tmp_path, tape)  # a new reader: the cursor file is all it has

    assert [e["event"] for e in lines_of(world.w1_file)] == ["asked", "answered"]
    [answered] = events_named(world.w1_file, "answered")
    assert answered["evidence_at"] == "2026-12-18T08:02:00Z"
    assert second.asks == [] and len(second.answers) == 1  # the ask was not found again
    assert outstanding_ids(world) == []


def test_check_j_a_marker_ask_and_a_reply_between_ticks_give_asked_and_a_flagged_candidate(
    world, tmp_path
):
    tape = tape_path(world, tmp_path)
    put(
        tape,
        tm.says("aaaa1111", "Approve the plan?", 1),
        tm.person("r1", "yes, approve it", 2),
    )

    out = tick(world, tmp_path, tape)

    assert [e["event"] for e in lines_of(world.w1_file)] == ["asked", "flagged"]
    [flag] = flags_of(world.w1_file, "unverified_source")
    assert (flag["ask_id"], flag["candidates"], flag["words"]) == (
        MARK_A,
        [MARK_A],
        "yes, approve it",
    )
    assert not events_named(
        world.w1_file, "answered"
    )  # a worker-session reply never closes
    assert outstanding_ids(world) == [MARK_A]
    [found] = out.asks
    assert (found.asked["ask_id"], found.settled_by) == (MARK_A, "r1")
    assert [f["reason"] for f in out.flags] == ["unverified_source"]


def test_a_reply_in_a_later_read_still_finds_the_marker_ask_of_an_earlier_one(
    world, tmp_path
):
    tape = tape_path(world, tmp_path)
    put(tape, tm.says("aaaa1111", "Approve the plan?", 1))
    tick(world, tmp_path, tape)
    assert flags_of(world.w1_file, "unverified_source") == []

    put(tape, tm.person("r1", "yes", 2))
    tick(world, tmp_path, tape)

    [flag] = flags_of(world.w1_file, "unverified_source")
    assert (flag["ask_id"], flag["candidates"]) == (MARK_A, [MARK_A])
    assert len(asked_events(world.w1_file)) == 1

    put(
        tape, tm.person("r2", "and again", 3)
    )  # a second reply: the ask is behind the first
    tick(world, tmp_path, tape)
    assert len(flags_of(world.w1_file, "unverified_source")) == 1


@pytest.mark.stand_in
def test_check_j_an_ask_and_its_result_split_across_two_reads_still_bind(
    world, tmp_path
):
    tape = tape_path(world, tmp_path)
    size = put(tape, pick(minute=1), tm.returns("u1", "toolu_sel", PICK_MASTER, 2))
    first_line = tape.read_bytes().index(b"\n") + 1
    assert first_line < size

    one = reader(world, tmp_path, read_cap=first_line + 1).read(
        [tape], budget_s=60.0, now=NOW
    )  # the cap ends inside the second line
    assert one.behind is True  # the result is still unread
    assert [e["event"] for e in lines_of(world.w1_file)] == ["asked"]
    assert cursor_entry(world, tmp_path, tape)["offset"] == first_line
    pending = cursor_entry(world, tmp_path, tape)["pending"]
    assert [v["ask_id"] for v in pending] == [SEL_ID]

    two = reader(world, tmp_path, read_cap=first_line + 1).read(
        [tape], budget_s=60.0, now=NOW
    )  # a new object: only the cursor file carries the question over

    assert two.behind is False
    assert [e["event"] for e in lines_of(world.w1_file)] == ["asked", "answered"]
    assert events_named(world.w1_file, "answered")[0]["answer"] == "master"
    assert cursor_entry(world, tmp_path, tape)["pending"] == []


def test_check_j_an_unresolved_ask_before_the_old_tail_is_found(world, tmp_path):
    tape = tape_path(world, tmp_path)
    records = [
        tm.says("aaaa1111", "Approve the plan?", 1),
        tm.person("r1", "yes", 2),
        tm.says("bbbb2222", "Skip the flaky test?", 3),  # never answered
        *padding(40),
    ]
    put(tape, *records)
    assert tape.stat().st_size > 4000

    # What the relay detector finds in a tail that starts after the old asks: nothing.
    assert detect_asks(records[-10:], SESSION, parse_time) == ()

    asks: list[str] = []
    settled: dict[str, str | None] = {}
    for _ in range(40):  # a small cap: many reads, a new reader each time
        out = tick(world, tmp_path, tape, read_cap=700)
        for found in out.asks:
            asks.append(found.asked["ask_id"])
            settled[found.asked["ask_id"]] = found.settled_by
        if not out.behind:
            break
    else:
        pytest.fail("the reader never caught up")

    assert asks == [MARK_A, MARK_B]
    assert settled == {
        MARK_A: "r1",
        MARK_B: None,
    }  # settled and open asks are both reported
    assert [e["ask_id"] for e in asked_events(world.w1_file)] == [MARK_A, MARK_B]
    assert sorted(outstanding_ids(world)) == [
        MARK_A,
        MARK_B,
    ]  # the owner answered neither


def test_a_settled_ask_is_reported_by_the_reader_though_the_detector_drops_it():
    records = [tm.says("aaaa1111", "Approve the plan?", 1), tm.person("r1", "yes", 2)]
    assert detect_asks(records, SESSION, parse_time) == ()  # settled: not an open ask
    assert [a.ask_id for a in di._all_asks(records, SESSION)] == [MARK_A]


def test_check_j_a_half_written_last_line_waits_for_its_lf(world, tmp_path):
    tape = tape_path(world, tmp_path)
    whole = json.dumps(tm.says("aaaa1111", "Approve the plan?", 1))
    second = json.dumps(tm.says("bbbb2222", "Skip the flaky test?", 3))
    size = put(tape, tm.says("aaaa1111", "Approve the plan?", 1), partial=second[:25])
    assert size == len(whole) + 1 + 25

    out = tick(world, tmp_path, tape)

    assert [a.asked["ask_id"] for a in out.asks] == [MARK_A]
    assert out.behind is False  # a partial line is not backlog
    assert cursor_entry(world, tmp_path, tape)["offset"] == len(whole) + 1

    with open(tape, "ab") as handle:
        handle.write(second[25:].encode() + b"\n")
    again = tick(world, tmp_path, tape)

    assert [a.asked["ask_id"] for a in again.asks] == [MARK_B]
    assert [e["ask_id"] for e in asked_events(world.w1_file)] == [MARK_A, MARK_B]


def test_check_j_a_read_cut_by_the_cap_labels_the_view_cursor_behind(world, tmp_path):
    tape = tape_path(world, tmp_path)
    put(
        tape,
        *(tm.says(f"m{n:03d}aaaa", f"Question number {n}?", n) for n in range(6)),
    )
    line = tape.read_bytes().index(b"\n") + 1

    first = tick(world, tmp_path, tape, read_cap=2 * line + 5)

    assert first.behind is True  # unread backlog: the label of the view
    assert len(first.asks) == 2
    assert cursor_entry(world, tmp_path, tape)["offset"] == 2 * line
    seen = len(first.asks)
    for _ in range(5):
        step = tick(world, tmp_path, tape, read_cap=2 * line + 5)
        seen += len(step.asks)
        if not step.behind:
            break
    assert (seen, step.behind) == (6, False)  # caught up: no label
    assert len(asked_events(world.w1_file)) == 6


def test_a_record_longer_than_the_cap_is_still_read_whole(world, tmp_path):
    tape = tape_path(world, tmp_path)
    put(tape, tm.says("aaaa1111", "A long question " + "x" * 3000 + "?", 1))
    out = tick(world, tmp_path, tape, read_cap=100)
    assert [a.asked["ask_id"] for a in out.asks] == [MARK_A]
    assert len(asked_events(world.w1_file)) == 1


# --------------------------------------------- the same bytes read again add nothing


def test_check_j_truncating_and_rewriting_the_file_adds_no_duplicate_line(
    world, tmp_path
):
    tape = tape_path(world, tmp_path)
    first = [
        tm.says("aaaa1111", "Approve the plan?", 1),
        tm.person("r1", "yes", 2),
        tm.says("bbbb2222", "Skip the flaky test?", 3),
    ]
    put(tape, *first)
    tick(world, tmp_path, tape)
    before, inode = snapshot(world), tape.stat().st_ino

    # the same records written again after a cut to nothing (same inode, same size)
    tape.write_bytes(b"")
    put(tape, *first)
    assert tape.stat().st_ino == inode
    tick(world, tmp_path, tape)
    assert snapshot(world) == before

    # a shorter file than the cursor offset: read again from byte 0
    tape.write_bytes(b"")
    put(tape, first[0])
    tick(world, tmp_path, tape)
    assert snapshot(world) == before

    # a longer rewrite with other first bytes: the bytes before the old offset changed, so the
    # reader starts again from byte 0 and adds only what the ledger lacks
    tape.write_bytes(b"")
    put(tape, tm.says("cccc3333", "Use A or B?", 1), *first)
    tick(world, tmp_path, tape)
    assert tape.stat().st_ino == inode
    assert [e["ask_id"] for e in asked_events(world.w1_file)] == [
        MARK_A,
        MARK_B,
        f"ask1:{SESSION}:rec:cccc3333#0",
    ]
    assert world.w1_file.read_bytes().startswith(before)  # nothing before was touched
    assert_no_duplicate_lines(world.w1_file)


def test_check_j_a_new_file_under_the_same_name_is_read_again_and_adds_nothing(
    world, tmp_path
):
    tape = tape_path(world, tmp_path)
    records = [tm.says("aaaa1111", "Approve the plan?", 1)]
    put(tape, *records)
    tick(world, tmp_path, tape)
    before, inode = snapshot(world), tape.stat().st_ino

    other = tape.with_name("other.tmp")
    put(other, *records)
    os.replace(other, tape)  # the same records in a file with another inode
    assert tape.stat().st_ino != inode
    out = tick(world, tmp_path, tape)

    assert [a.asked["ask_id"] for a in out.asks] == [MARK_A]  # it was read again ...
    assert snapshot(world) == before  # ... and the ledger did not change
    assert cursor_entry(world, tmp_path, tape)["inode"] == tape.stat().st_ino


@pytest.mark.parametrize("damage", ["delete", "garbage", "wrong_version", "bad_entry"])
def test_lost_or_damaged_cursor_state_rereads_from_byte_zero_and_adds_nothing(
    world, tmp_path, damage
):
    tape = tape_path(world, tmp_path)
    put(tape, tm.says("aaaa1111", "Approve the plan?", 1), tm.person("r1", "ok", 2))
    tick(world, tmp_path, tape)
    before = snapshot(world)
    cursor = cursor_path(world.main, tmp_path / "state")
    if damage == "delete":
        cursor.unlink()
    elif damage == "garbage":
        cursor.write_text("{not json")
    elif damage == "wrong_version":
        cursor.write_text(json.dumps({"version": 99, "transcripts": {}}))
    else:
        cursor.write_text(
            json.dumps({"version": 1, "transcripts": {str(tape): {"inode": "x"}}})
        )

    out = tick(world, tmp_path, tape)

    assert [a.asked["ask_id"] for a in out.asks] == [MARK_A]  # read from byte 0
    assert snapshot(world) == before
    assert cursor_entry(world, tmp_path, tape)["offset"] == tape.stat().st_size


def test_check_j_a_crash_before_the_cursor_save_adds_no_duplicate(
    world, tmp_path, monkeypatch
):
    tape = tape_path(world, tmp_path)
    put(
        tape,
        tm.says("aaaa1111", "Approve the plan?", 1),
        tm.person("r1", "yes", 2),
        pick(minute=3),
    )
    cursor = cursor_path(world.main, tmp_path / "state")

    def crash(*args, **kwargs):
        raise RuntimeError("the process died before the cursor was saved")

    monkeypatch.setattr(di, "write_atomic", crash)
    with pytest.raises(RuntimeError, match="died"):
        tick(world, tmp_path, tape)
    monkeypatch.undo()

    assert not cursor.exists()  # the events are durable, the cursor is not
    durable = snapshot(world)
    assert [e["event"] for e in lines_of(world.w1_file)] == [
        "asked",
        "asked",
        "flagged",
    ]

    out = tick(world, tmp_path, tape)  # a new process, same files

    assert snapshot(world) == durable  # not one byte added
    assert len(out.asks) == 2  # the reread still reports the asks to the caller
    assert cursor.exists()
    assert_no_duplicate_lines(world.w1_file)


def test_a_cursor_that_cannot_be_written_is_reported_and_adds_nothing_twice(
    world, tmp_path, monkeypatch
):
    tape = tape_path(world, tmp_path)
    put(tape, tm.says("aaaa1111", "Approve the plan?", 1))

    def full(*args, **kwargs):
        raise OSError(28, "no space left on device")

    monkeypatch.setattr(di, "write_atomic", full)
    out = tick(world, tmp_path, tape)
    assert [u.reason for u in out.unwritten] == ["cursor_not_saved"]
    durable = snapshot(world)
    monkeypatch.undo()

    tick(world, tmp_path, tape)
    assert snapshot(world) == durable


# -------------------------------------------------- failures keep the cursor where it was


def test_a_lock_timeout_leaves_the_cursor_and_the_next_tick_writes_the_lines(
    world, tmp_path
):
    tape = tape_path(world, tmp_path)
    put(tape, tm.says("aaaa1111", "Approve the plan?", 1))
    world.w1_file.parent.mkdir(parents=True)

    with locked(world.w1_file, lock_name=LOCK_NAME):
        out = tick(world, tmp_path, tape, lock_timeout=0.2)

    assert out.lock_timeout is True and out.behind is True
    assert [(u.ask_id, u.reason) for u in out.unwritten] == [(MARK_A, "lock_timeout")]
    assert out.asks == [] and not world.w1_file.exists()
    assert not cursor_path(world.main, tmp_path / "state").exists()

    retry = tick(world, tmp_path, tape)
    assert [a.asked["ask_id"] for a in retry.asks] == [MARK_A]
    assert len(asked_events(world.w1_file)) == 1


def test_git_that_cannot_list_the_worktrees_reads_nothing_and_says_so(world, tmp_path):
    tape = tape_path(world, tmp_path)
    put(tape, tm.says("aaaa1111", "Approve the plan?", 1))
    sources = SourceMap(Failure("worktree_list_failed"), Failure("x"))
    cursor = cursor_path(world.main, tmp_path / "state")

    out = ForwardReader(cursor, sources=sources).read([tape], budget_s=60.0, now=NOW)

    assert out.behind is True
    assert [(u.ask_id, u.reason) for u in out.unwritten] == [
        (str(tape), "worktree_list_failed")
    ]
    assert not (world.w1 / ".dev").exists() and not cursor.exists()


def test_an_unreadable_transcript_is_named_and_the_others_are_read(world, tmp_path):
    tape = tape_path(world, tmp_path)
    put(tape, tm.says("aaaa1111", "Approve the plan?", 1))
    gone = tmp_path / "projects" / "gone.jsonl"

    out = tick(world, tmp_path, [gone, tape])

    assert [(u.ask_id, u.reason) for u in out.unwritten] == [
        (str(gone), "transcript_unreadable")
    ]
    assert [a.asked["ask_id"] for a in out.asks] == [MARK_A]


# ------------------------------------------------------------------- the time budget


def test_with_an_exhausted_budget_the_reader_reads_nothing_and_is_behind(
    world, tmp_path
):
    tape = tape_path(world, tmp_path)
    put(tape, tm.says("aaaa1111", "Approve the plan?", 1))

    out = reader(world, tmp_path).read([tape], budget_s=0.0, now=NOW)

    assert out.behind is True and out.asks == [] and out.answers == []
    assert not world.w1_file.exists()
    assert not cursor_path(world.main, tmp_path / "state").exists()


def test_the_budget_is_checked_before_each_transcript_and_the_finished_part_is_returned(
    world, tmp_path
):
    one = tape_path(world, tmp_path)
    put(one, tm.says("aaaa1111", "Approve the plan?", 1))
    two = one.with_name("7a7a7a7a.jsonl")
    put(two, tm.says("bbbb2222", "Skip the flaky test?", 1))
    times = iter(
        [0.0, 0.0, 99.0]
    )  # start, before the first transcript, before the second

    out = reader(world, tmp_path, clock=lambda: next(times)).read(
        [one, two], budget_s=1.0, now=NOW
    )

    assert [a.asked["ask_id"] for a in out.asks] == [MARK_A]
    assert out.behind is True  # the second transcript was not reached
    saved = json.loads(cursor_path(world.main, tmp_path / "state").read_text())
    assert set(saved["transcripts"]) == {str(one)}

    done = tick(world, tmp_path, [one, two])  # the next tick has time for both
    assert done.behind is False
    assert [a.asked["ask_id"] for a in done.asks] == ["ask1:7a7a7a7a:rec:bbbb2222#0"]


# --------------------------------------------------------- selection results that close nothing


def test_an_error_result_for_a_selection_ask_flags_it_and_leaves_it_open(
    world, tmp_path
):
    tape = tape_path(world, tmp_path)
    put(
        tape,
        pick(minute=1),
        tm.returns("u1", "toolu_sel", "rejected", 2, is_error=True),
    )

    out = tick(world, tmp_path, tape)

    [flag] = flags_of(world.w1_file, "selection_not_answered")
    assert (flag["ask_id"], flag["words"]) == (SEL_ID, "rejected")
    assert not events_named(world.w1_file, "answered") and out.answers == []
    assert outstanding_ids(world) == [SEL_ID]


@pytest.mark.stand_in
def test_a_successful_result_naming_no_listed_label_flags_it_and_leaves_it_open(
    world, tmp_path
):
    tape = tape_path(world, tmp_path)
    put(
        tape,
        pick(minute=1),
        tm.returns("u1", "toolu_sel", tm.pairs((tm.Q_BRANCH, "elsewhere")), 2),
    )
    tick(world, tmp_path, tape)
    assert [f["reason"] for f in events_named(world.w1_file, "flagged")] == [
        "selection_not_answered"
    ]
    assert outstanding_ids(world) == [SEL_ID]


@pytest.mark.stand_in
def test_a_dispatch_result_is_reported_as_settled_but_never_answers(world, tmp_path):
    tape = tape_path(world, tmp_path)
    put(
        tape,
        tm.uses(
            "d1",
            "toolu_dsp",
            "Bash",
            {"command": "orca orchestration ask --question 'Use A or B?'"},
            1,
        ),
        tm.returns("u1", "toolu_dsp", "A", 2),
    )

    out = tick(world, tmp_path, tape)

    [found] = out.asks
    dispatch_id = f"ask1:{SESSION}:tu:toolu_dsp"
    assert (found.asked["kind"], found.settled_by) == ("dispatch", "u1")
    assert found.asked["ask_id"] == dispatch_id  # keeps its tu: identity
    assert not events_named(world.w1_file, "answered")
    assert outstanding_ids(world) == [dispatch_id]


@pytest.mark.stand_in
def test_a_dispatch_ask_answered_by_a_later_check_is_settled_by_that_reply(
    world, tmp_path
):
    tape = tape_path(world, tmp_path)
    put(
        tape,
        tm.uses(
            "d1",
            "toolu_dsp",
            "Bash",
            {"command": "orca orchestration ask --question 'Use A or B?'"},
            1,
        ),
        tm.returns("u1", "toolu_dsp", "Question msg_1 sent.", 2),
        tm.uses("d2", "toolu_chk", "Bash", {"command": "orca orchestration check"}, 3),
        tm.returns(
            "u2", "toolu_chk", "msg_2 status from run:r\n  Re: Question\n  Use A.", 4
        ),
    )

    out = tick(world, tmp_path, tape)

    [found] = out.asks
    assert found.settled_by == "u2"


@pytest.mark.stand_in
def test_a_background_check_reply_settles_the_ask_that_was_out_when_it_started(
    world, tmp_path
):
    # issue 1758: the newer ask goes out between the check's start and its background result
    ask = "orca orchestration ask --question "
    finished = '{"_keepalive":true}\nmsg_9 status from run:r\n  Re: Question\n  Use A.\n[exited with code 0]'
    numbered = "".join(
        f"{n}\t{line}\n" for n, line in enumerate(finished.split("\n"), 1)
    )
    tape = tape_path(world, tmp_path)
    put(
        tape,
        tm.uses("d1", "toolu_old", "Bash", {"command": ask + "'Use A or B?'"}, 1),
        tm.returns("u1", "toolu_old", "Question msg_1 sent.", 2),
        tm.uses(
            "d2", "toolu_chk", "Bash", {"command": "orca orchestration check --wait"}, 3
        ),
        tm.uses("d3", "toolu_new", "Bash", {"command": ask + "'Use C or D?'"}, 4),
        tm.returns("u3", "toolu_new", "Question msg_2 sent.", 5),
        tm.returns(
            "u2",
            "toolu_chk",
            "Command running in background with ID: b1. "
            "Output is being written to: /tmp/x.output.",
            6,
        ),
        tm.uses("d4", "toolu_read", "Read", {"file_path": "/tmp/x.output"}, 7),
        tm.returns("u4", "toolu_read", numbered + "6\t", 8),
    )

    out = tick(world, tmp_path, tape)

    settled = {found.asked["ask_id"]: found.settled_by for found in out.asks}
    assert settled == {
        f"ask1:{SESSION}:tu:toolu_old": "u4",
        f"ask1:{SESSION}:tu:toolu_new": None,
    }


# ------------------------------------------------ where asks go, and the relay's own scan


def test_a_transcript_of_an_unregistered_folder_goes_to_the_coordinator_with_a_flag(
    world, tmp_path
):
    tape = tape_path(world, tmp_path, world.stray)
    put(tape, tm.says("aaaa1111", "Approve the plan?", 1))

    out = tick(world, tmp_path, tape)

    [event] = asked_events(world.coordinator_file)
    assert (event["ask_id"], event["worktree"]) == (MARK_A, None)
    [flag] = flags_of(world.coordinator_file, "unresolved_worktree")
    assert flag["ask_id"] == MARK_A
    assert not world.w1_file.exists()
    assert [f["reason"] for f in out.flags] == ["unresolved_worktree"]

    written = world.coordinator_file.read_bytes()
    cursor_path(world.main, tmp_path / "state").unlink()  # read it all again
    tick(world, tmp_path, tape)
    assert world.coordinator_file.read_bytes() == written


def sweep_like_payload(world: World) -> dict:
    """The asks of the check A transcript as the sweep writes them (``sweep/report.py:1037-1062``)."""
    found = detect_asks(transcript(), SESSION, parse_time)
    return world.payload(
        *(
            {
                "ask_id": sanitize(a.ask_id),
                "kind": a.kind,
                "row_id": "orca:disp_1"
                if a.kind == "dispatch"
                else f"transcript:{SESSION}",
                "question": sanitize(a.question),
                "options": [
                    {"label": sanitize(lb), "description": sanitize(d)}
                    for lb, d in a.options
                ],
                "record_time": iso_utc(a.record_ts),
                "project_key": world.key(world.w1),
            }
            for a in found
        )
    )


def test_an_ask_that_record_scan_wrote_is_found_again_without_a_line_or_a_conflict(
    world, tmp_path
):
    tape = tape_path(world, tmp_path)
    put(tape, *transcript())
    record_scan(sweep_like_payload(world), NOW, sources=world.sources)
    written = snapshot(world)
    assert len(asked_events(world.w1_file)) == 3

    out = tick(world, tmp_path, tape)

    assert len(out.asks) == 3 and out.unwritten == []
    assert snapshot(world) == written  # same ids, same payload hashes: zero lines
    assert not flags_of(world.w1_file, "payload_conflict")
    [dispatch] = [a for a in asked_events(world.w1_file) if a["kind"] == "dispatch"]
    assert dispatch["dispatch"] == "disp_1"  # the first writer's fields are kept


def test_an_ask_the_reader_wrote_first_is_not_written_again_by_record_scan(
    world, tmp_path
):
    tape = tape_path(world, tmp_path)
    put(tape, *transcript())
    tick(world, tmp_path, tape)
    written = snapshot(world)
    codes = {e["ask_id"]: e["code"] for e in asked_events(world.w1_file)}

    summary = record_scan(sweep_like_payload(world), LATER, sources=world.sources)

    assert (summary.asked, summary.flagged, summary.unchanged) == (0, 0, 3)
    assert snapshot(world) == written
    assert codes == {e["ask_id"]: e["code"] for e in asked_events(world.w1_file)}
    assert sorted(a["kind"] for a in asked_events(world.w1_file)) == [
        "dispatch",
        "marker",
        "selection",
    ]


def test_a_second_pass_over_the_check_a_transcript_writes_nothing(world, tmp_path):
    tape = tape_path(world, tmp_path)
    put(tape, *transcript())
    first = tick(world, tmp_path, tape)
    written = snapshot(world)
    kinds = sorted(a.asked["kind"] for a in first.asks)
    assert kinds == [
        "dispatch",
        "marker",
        "selection",
    ]  # the marker copy is no fourth ask
    again = tick(world, tmp_path, tape)
    assert again.asks == [] and snapshot(world) == written


# ----------------------------- a repeated marker question across reads (issue 1452, owner ruling D1)

REPEATED = "Which rollout order should the release train use?"


def wake(uuid: str, minute: int) -> dict:
    """An injected wake record: a user record with ``isMeta``, never a person's reply."""
    return {
        "type": "user",
        "uuid": uuid,
        "timestamp": f"2026-12-18T08:{minute:02d}:00Z",
        "isMeta": True,
        "message": {"role": "user", "content": "wake up"},
    }


def pending_ids(world: World, tmp_path: Path, tape: Path) -> list[str]:
    return [v["ask_id"] for v in cursor_entry(world, tmp_path, tape)["pending"]]


def test_three_ticks_of_one_repeated_marker_question_write_one_asked_event(
    world, tmp_path
):
    tape = tape_path(world, tmp_path)
    for k in range(3):  # each tick reads one equal copy, with a wake record before it
        put(tape, wake(f"w{k}", 3 * k), tm.says(f"c{k}", REPEATED, 3 * k + 1))
        tick(world, tmp_path, tape)
    [event] = asked_events(world.w1_file)
    assert event["ask_id"] == f"ask1:{SESSION}:rec:c0#0"  # the earliest copy
    assert outstanding_ids(world) == [event["ask_id"]]  # one open row, not three
    assert pending_ids(world, tmp_path, tape) == [event["ask_id"]]


def test_a_persons_reply_between_two_copies_gives_two_asked_events(world, tmp_path):
    tape = tape_path(world, tmp_path)
    put(tape, tm.says("c0", REPEATED, 1))
    tick(world, tmp_path, tape)
    put(tape, tm.person("p1", "Take the first order.", 2), tm.says("c1", REPEATED, 3))
    tick(world, tmp_path, tape)
    ids = [e["ask_id"] for e in asked_events(world.w1_file)]
    assert ids == [f"ask1:{SESSION}:rec:c0#0", f"ask1:{SESSION}:rec:c1#0"]


def test_a_different_question_after_a_pending_one_is_still_recorded(world, tmp_path):
    tape = tape_path(world, tmp_path)
    put(tape, tm.says("c0", REPEATED, 1))
    tick(world, tmp_path, tape)
    put(tape, wake("w1", 2), tm.says("c1", "Which branch should I use?", 3))
    tick(world, tmp_path, tape)
    ids = [e["ask_id"] for e in asked_events(world.w1_file)]
    assert ids == [f"ask1:{SESSION}:rec:c0#0", f"ask1:{SESSION}:rec:c1#0"]


def test_a_later_reply_in_a_later_tick_settles_the_old_pending_view_after_a_skipped_copy(
    world, tmp_path
):
    tape = tape_path(world, tmp_path)
    old = f"ask1:{SESSION}:rec:c0#0"
    put(tape, tm.says("c0", REPEATED, 1))
    tick(world, tmp_path, tape)
    put(tape, wake("w1", 2), tm.says("c1", REPEATED, 3))  # an equal copy: skipped
    tick(world, tmp_path, tape)
    assert pending_ids(world, tmp_path, tape) == [old]  # the old view stays waiting
    put(tape, tm.person("p1", "Take the first order.", 4))  # the reply, one read later
    tick(world, tmp_path, tape)
    assert [e["ask_id"] for e in flags_of(world.w1_file, "unverified_source")] == [old]
    assert pending_ids(world, tmp_path, tape) == []  # the reply settled it
    assert [e["ask_id"] for e in asked_events(world.w1_file)] == [old]


# ------------------------------------- one question around a background job notice (issue 1700)

NOTICE = "<task-notification>\n<status>completed</status>\n</task-notification>"


def bash_ask(question: str, quote: str = "'") -> list[dict]:
    command = f"orca orchestration ask --question {quote}{question}{quote}"
    return [
        tm.uses("d1", "toolu_dsp", "Bash", {"command": command}, 1),
        tm.returns("u1", "toolu_dsp", "Question msg_1 sent.", 2),
    ]


def recorded(world, tmp_path, *reads: list[dict]) -> list[str]:
    """The kinds of the ``asked`` events after one tick for each read."""
    tape = tape_path(world, tmp_path)
    for records in reads:
        put(tape, *records)
        tick(world, tmp_path, tape)
    return [e["kind"] for e in asked_events(world.w1_file)]


@pytest.mark.stand_in
@pytest.mark.parametrize("split", [False, True], ids=["one-read", "two-reads"])
def test_a_notice_between_an_ask_and_its_printed_copy_records_one_question(
    world, tmp_path, split
):
    after = [tm.person("n1", NOTICE, 3), tm.says("a1", "Use A or B?", 4)]
    ask = bash_ask("Use A or B?")
    reads = [ask, after] if split else [[*ask, *after]]
    assert recorded(world, tmp_path, *reads) == ["dispatch"]


@pytest.mark.stand_in
@pytest.mark.parametrize("split", [False, True], ids=["one-read", "two-reads"])
@pytest.mark.parametrize(
    ("asked", "quote", "between", "printed"),
    [
        ("Use A or B?", "'", "Ask me again.", "Use A or B?"),
        ("Use A or B?", "'", "Why?", "Use A or B?"),
        ("Use A or B?", "'", NOTICE, "Use C or D?"),
        ("Use A or B? $HOME", '"', NOTICE, "Use A or B? $HOME"),
    ],
    ids=["persons-reply", "persons-question", "other-words", "unparsed-ask"],
)
def test_two_real_questions_stay_two(
    world, tmp_path, split, asked, quote, between, printed
):
    after = [tm.person("n1", between, 3), tm.says("a1", printed, 4)]
    ask = bash_ask(asked, quote)
    reads = [ask, after] if split else [[*ask, *after]]
    assert recorded(world, tmp_path, *reads) == ["dispatch", "marker"]


def test_a_printed_question_before_a_notice_is_still_recorded_once(world, tmp_path):
    said = tm.says("a1", "Use A or B?", 1)
    assert recorded(world, tmp_path, [said, tm.person("n1", NOTICE, 2)]) == ["marker"]


@pytest.mark.stand_in
@pytest.mark.parametrize("reply", ["Why?", "Ask me again."])
def test_a_reply_read_before_the_printed_copy_keeps_two_questions(
    world, tmp_path, reply
):
    ask = bash_ask("Use A or B?")
    reads = [[*ask, tm.person("n1", reply, 3)], [tm.says("a1", "Use A or B?", 4)]]
    assert recorded(world, tmp_path, *reads) == ["dispatch", "marker"]


@pytest.mark.stand_in
def test_a_notice_read_with_the_ask_still_lets_the_later_copy_match(world, tmp_path):
    ask = bash_ask("Use A or B?")
    reads = [[*ask, tm.person("n1", NOTICE, 3)], [tm.says("a1", "Use A or B?", 4)]]
    assert recorded(world, tmp_path, *reads) == ["dispatch"]


@pytest.mark.stand_in
def test_the_saved_shell_question_holds_one_more_field(world, tmp_path):
    tape = tape_path(world, tmp_path)

    def extra() -> dict:
        views = cursor_entry(world, tmp_path, tape)["pending"]
        held = {v["kind"]: v for v in views}
        added = held["dispatch"].keys() - held["marker"].keys()
        return {name: held["dispatch"][name] for name in added}

    put(tape, tm.says("a1", "Approve the plan?", 0), *bash_ask("Use A or B?"))
    tick(world, tmp_path, tape)
    assert extra() == {"hides_copy": True}
    put(tape, tm.person("n1", "Why?", 3))
    tick(world, tmp_path, tape)
    assert extra() == {"hides_copy": False}


@pytest.mark.stand_in
def test_a_failed_write_does_not_save_the_reply_it_did_not_record(world, tmp_path):
    tape = tape_path(world, tmp_path)
    other = tape_path(world, tmp_path, world.w2)
    put(tape, *bash_ask("Use A or B?"))
    tick(world, tmp_path, tape)
    put(tape, tm.says("a1", "Use A or B?", 3), tm.person("n1", "Ask me again.", 4))
    put(other, tm.says("a2", "Skip the test?", 5))
    with locked(world.w1_file, lock_name=LOCK_NAME):
        tick(world, tmp_path, [tape, other], lock_timeout=0.2)
    tick(world, tmp_path, tape)
    assert [e["kind"] for e in asked_events(world.w1_file)] == ["dispatch"]


@pytest.mark.stand_in
def test_an_ask_answered_in_a_read_output_file_is_settled_by_that_read(world, tmp_path):
    ask = "orca orchestration ask --question 'Use A or B?'"
    moved = "Command running in background with ID: b1. Output is being written to: /tmp/b1.output."
    output = "1\tUse A.\n2\t[exited with code 0]\n3\t"
    tape = tape_path(world, tmp_path)
    put(
        tape,
        tm.uses("d1", "toolu_dsp", "Bash", {"command": ask}, 1),
        tm.returns("u1", "toolu_dsp", moved, 2),
        tm.uses("d2", "toolu_read", "Read", {"file_path": "/tmp/b1.output"}, 3),
        tm.returns("u2", "toolu_read", output, 4),
    )
    out = tick(world, tmp_path, tape)
    assert [(a.asked["kind"], a.settled_by) for a in out.asks] == [("dispatch", "u2")]


def test_the_cursor_entry_of_a_deleted_transcript_is_dropped(world, tmp_path):
    gone = tape_path(world, tmp_path)
    put(gone, *padding(1))
    tick(world, tmp_path, gone)
    other = gone.with_name("other.jsonl")
    put(other, *padding(1))
    gone.unlink()

    tick(world, tmp_path, other)

    data = json.loads(cursor_path(world.main, tmp_path / "state").read_text())
    assert list(data["transcripts"]) == [str(other)]
