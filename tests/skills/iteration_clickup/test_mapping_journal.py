"""The journal, the mapping, the recovery line and the marker of ``lib/journal.py`` (design sections 5.4 and 7).

Every test works in ``tmp_path``; the real home folder and the real state folders are never read. Each negative sits
beside the case it breaks. The reconcile and the unmapped-match search are in ``test_reconcile_read_side.py``.
"""

import ast
import json
import os
import sys

import pytest

from .journal_kit import (
    EARLIER,
    FEATURE,
    HEX,
    KEY,
    PROBE,
    RUN,
    SECOND,
    TASK,
    ev,
    full,
    install_clock,
    intent,
    iteration_dir,
    journal,
    line_for,
    make_root,
    state,
    write_journal,
)
from .loader import DATA, SCRIPTS

VOCAB = json.loads((DATA / "vocabulary.json").read_text(encoding="utf-8"))
CODES = {
    c["code"]: c
    for c in json.loads((DATA / "error-codes.json").read_text(encoding="utf-8"))[
        "codes"
    ]
}
IMPORT = "import:abcdefabcdef"
FRAGMENT = b'{"v": 1, "ev": "verif'


@pytest.fixture
def root(tmp_path):
    return make_root(tmp_path)


@pytest.fixture
def it(root):
    return iteration_dir(root)


@pytest.fixture(autouse=True)
def clock(monkeypatch):
    install_clock(monkeypatch)


def raw(folder):
    return (folder / "journal.jsonl").read_bytes()


def refused(call, *args, folder=None):
    with pytest.raises(state.StateError) as caught:
        call(*args)
    assert caught.value.code == "E-CLK-STATE-INVALID"
    assert caught.value.exit_code == 4
    if folder is not None:
        assert caught.value.iteration == folder.name
    return caught.value


def hand_written(folder, lines):
    """A journal of exactly these lines: an object is written as JSON, a string as it is."""
    folder.mkdir(exist_ok=True)
    text = "".join((x if isinstance(x, str) else json.dumps(x)) + "\n" for x in lines)
    (folder / "journal.jsonl").write_bytes(text.encode("utf-8"))


def plain(**extra):
    """One complete ``created`` line, as it stands in a file, with ``extra`` overriding any key."""
    return full(ev("created", clickup_id="task0001")) | extra


GOOD = [
    intent(TASK),
    ev("created", clickup_id="task0002", url="https://app.clickup.com/t/task0002"),
]


# ---------------------------------------------------------------- append
class Spy:
    """Stands in for the ``os`` name of the module under test and records its writes and syncs, in order."""

    def __init__(self, log):
        self.log = log

    def __getattr__(self, name):
        return getattr(os, name)

    def write(self, fd, data):
        self.log.append(("write", data))
        return os.write(fd, data)

    def fsync(self, fd):
        self.log.append(("fsync", None))
        return os.fsync(fd)


def test_append_is_one_whole_line_in_one_write_synced_before_it_returns(
    it, monkeypatch
):
    log = []
    monkeypatch.setattr(journal, "os", Spy(log))
    journal.append(it, ev("created", clickup_id="task0001"))
    # a new file: the line is written and synced, then the folder entry is synced
    assert [name for name, _ in log] == ["write", "fsync", "fsync"]
    del log[:]
    written = journal.append(it, intent(TASK))
    assert [name for name, _ in log] == [
        "write",
        "fsync",
    ]  # one write call, then the sync
    line = log[0][1]
    assert line.endswith(b"\n") and line.count(b"\n") == 1
    assert raw(it).endswith(line) and len(raw(it).splitlines()) == 2
    on_disk = json.loads(line)
    assert on_disk == written
    assert list(on_disk)[:5] == ["v", "ev", "run", "action", "item_key"]
    assert on_disk["v"] == 1 and on_disk["at"] == "2027-01-04T09:30:14Z"
    assert (it / "journal.jsonl").stat().st_mode & 0o777 == 0o600
    assert not (
        it / "mapping.json"
    ).exists()  # append writes the journal and nothing else


def test_append_keeps_a_given_time_and_adds_one_line_each_call(it):
    journal.append(it, ev("created", clickup_id="task0001", at="2027-02-01T00:00:00Z"))
    journal.append(it, ev("verified"))
    lines = raw(it).splitlines()
    assert len(lines) == 2 and json.loads(lines[0])["at"] == "2027-02-01T00:00:00Z"
    assert [e["ev"] for e in journal.events(it)] == ["created", "verified"]


def test_append_makes_the_iteration_folder_but_not_the_state_root(tmp_path):
    root = make_root(tmp_path)
    journal.append(root / "newkey", ev("created", clickup_id="task0001"))
    assert (root / "newkey" / "journal.jsonl").is_file()
    refused(journal.append, tmp_path / "missing-root" / "key", ev("created"))


BAD_EVENTS = [
    ("not a dict", ["ev"]),
    ("no ev", {"run": RUN, "action": "1:p-01", "item_key": TASK}),
    ("unknown ev word", ev("created") | {"ev": "sent"}),
    ("the torn word is the journal's own", ev("created") | {"ev": "torn"}),
    ("no run", {"ev": "created", "action": "1:p-01", "item_key": TASK}),
    ("empty action", ev("created") | {"action": ""}),
    ("item key not a list", ev("created") | {"item_key": "task"}),
    ("empty item key", ev("created") | {"item_key": []}),
    ("item key part not text", ev("created") | {"item_key": ["task", None]}),
    ("another version", ev("created") | {"v": 2}),
    ("duplicate without its other task", ev("duplicate")),
    ("intent without an op", ev("intent")),
    ("intent with an unknown op", ev("intent", op="delete-all")),
    ("create intent without a recovery line", ev("intent", op="create")),
    (
        "create intent with a bad recovery line",
        ev("intent", op="create", recovery_line="Sync reference: []"),
    ),
]


@pytest.mark.parametrize("why,event", BAD_EVENTS, ids=[w for w, _ in BAD_EVENTS])
def test_a_bad_event_is_refused_before_anything_is_written(it, why, event):
    with pytest.raises(ValueError):
        journal.append(it, event)
    assert not (it / "journal.jsonl").exists()


def test_a_non_create_intent_needs_no_recovery_line(it):
    journal.append(it, ev("intent", op="comment", text="Sync record: x close task0001"))
    assert journal.events(it)[0]["op"] == "comment"


# ---------------------------------------------------------------- the torn last line
def test_a_torn_last_line_is_skipped_and_the_file_is_not_changed(it):
    path = write_journal(it, GOOD, tail=FRAGMENT)
    before = path.read_bytes()
    assert [e["ev"] for e in journal.events(it)] == ["intent", "created"]
    assert path.read_bytes() == before


def test_a_last_line_that_parses_but_has_no_newline_is_still_torn(it):
    whole = json.dumps(full(ev("verified")))
    write_journal(it, GOOD, tail=whole.encode())
    assert [e["ev"] for e in journal.events(it)] == ["intent", "created"]


def test_the_next_append_writes_a_newline_and_a_torn_event_and_the_fragment_stays(it):
    path = write_journal(it, GOOD, tail=FRAGMENT)
    before = path.read_bytes()
    good_length = len(before) - len(FRAGMENT)
    journal.append(it, ev("verified"))
    after = path.read_bytes()
    assert after.startswith(before + b"\n")  # nothing deleted, nothing rewritten
    assert FRAGMENT in after
    lines = after.split(b"\n")
    note = json.loads(lines[-3])
    assert note["ev"] == "torn"
    assert (note["offset"], note["length"]) == (good_length, len(FRAGMENT))
    assert after[note["offset"] : note["offset"] + note["length"]] == FRAGMENT
    assert after.endswith(b"\n")
    # the reader skips exactly that line; the torn event is bookkeeping and is not returned
    assert [e["ev"] for e in journal.events(it)] == ["intent", "created", "verified"]
    journal.append(it, ev("already-correct"))
    assert (
        raw(it).count(b'"ev": "torn"') == 1
    )  # no second note without a second fragment


def test_a_fragment_that_is_the_whole_file_has_offset_zero(it):
    (it / "journal.jsonl").write_bytes(FRAGMENT)
    assert journal.events(it) == []
    journal.append(it, intent(TASK))
    note = json.loads(raw(it).split(b"\n")[1])
    assert (note["offset"], note["length"]) == (0, len(FRAGMENT))
    assert [e["ev"] for e in journal.events(it)] == ["intent"]


def test_a_complete_line_that_a_torn_event_records_stays_skipped_after_its_newline(it):
    whole = json.dumps(full(ev("verified"))).encode()
    write_journal(it, GOOD, tail=whole)
    journal.append(it, ev("already-correct"))
    assert [e["ev"] for e in journal.events(it)] == [
        "intent",
        "created",
        "already-correct",
    ]


def test_a_torn_fragment_never_reaches_the_mapping(it):
    write_journal(it, GOOD, tail=FRAGMENT)
    journal.append(it, ev("verified"))
    mapping = journal.rebuild(it)
    assert [i["state"] for i in mapping["items"]] == ["verified"]


# ---------------------------------------------------------------- what makes a journal unusable
BROKEN = {
    "a line that does not parse": [plain(), "{not json", plain()],
    "a line of JSON that is not an object": [plain(), "[1, 2]"],
    "a blank line": [plain(), "", plain()],
    "a line with a bad version": [plain(v=2)],
    "a line with an unknown event word": [plain(ev="sent")],
    "a line without its item key": [
        {k: v for k, v in plain().items() if k != "item_key"}
    ],
    "a line without its time": [{k: v for k, v in plain().items() if k != "at"}],
    "a torn record that names another place": [
        plain(),
        "{not json",
        {
            "v": 1,
            "ev": "torn",
            "run": RUN,
            "at": "2027-01-04T09:30:12Z",
            "offset": 3,
            "length": 9,
        },
    ],
    "two intents of one action and attempt that differ": [
        full(intent(TASK, "1:p-03", name="One name")),
        full(intent(TASK, "1:p-03", name="Another name")),
    ],
    "two created events of one action that name two ids": [
        plain(action="1:p-03"),
        plain(action="1:p-03", clickup_id="task0002"),
    ],
    "an item that names two ClickUp ids": [
        plain(),
        plain(action="1:p-04", clickup_id="task0002"),
    ],
    "a verified after nothing": [plain(ev="verified", clickup_id=None)],
    "a verified for an item that another item caused": [
        plain(),
        plain(ev="verified", item_key=SECOND),
    ],
}


@pytest.mark.parametrize("why", sorted(BROKEN))
def test_an_unusable_journal_raises_state_invalid_for_its_iteration_only(it, root, why):
    other = iteration_dir(root, EARLIER)
    write_journal(other, GOOD)
    hand_written(it, BROKEN[why])
    refused(journal.events, it, folder=it)
    assert [e["ev"] for e in journal.events(other)] == ["intent", "created"]


def test_the_codes_this_module_names_are_in_the_data_file():
    assert set(journal.CODES) <= set(CODES)
    invalid, ambiguous = CODES["E-CLK-STATE-INVALID"], CODES["E-CLK-AMBIGUOUS"]
    assert (invalid["kind"], invalid["exit"]) == ("stop", 4)
    assert (ambiguous["kind"], ambiguous["exit"]) == ("wait", 5)


@pytest.mark.parametrize("cause", ["intent", "created", "adopted", "imported"])
def test_a_verified_after_any_one_cause_is_fine(it, cause):
    first = intent(TASK) if cause == "intent" else ev(cause, clickup_id="task0001")
    journal.append(it, first)
    journal.append(it, ev("verified"))
    assert [e["ev"] for e in journal.events(it)] == [cause, "verified"]


def test_two_ids_for_one_item_are_fine_after_released_or_after_a_duplicate(it):
    hand_written(
        it,
        [plain(), full(ev("released")), plain(action="1:p-04", clickup_id="task0002")],
    )
    assert len(journal.events(it)) == 3
    hand_written(
        it,
        [
            plain(),
            full(ev("duplicate", action="ruling:1", duplicate_id="task0001")),
            plain(action="ruling:1", ev="adopted", clickup_id="task0002"),
        ],
    )
    assert len(journal.events(it)) == 3


def test_two_intents_of_one_action_may_differ_when_their_attempts_differ(it):
    hand_written(
        it,
        [
            full(intent(TASK, "1:p-03", attempt=1, name="One name")),
            full(intent(TASK, "1:p-03", attempt=2, name="Another name")),
        ],
    )
    assert len(journal.events(it)) == 2


def test_an_import_of_many_items_shares_one_action_without_disagreeing(it):
    imports = [
        full(ev("imported", key, IMPORT, clickup_id=f"task000{n}"))
        for n, key in enumerate([FEATURE, TASK, SECOND], 1)
    ]
    hand_written(it, imports)
    assert len(journal.events(it)) == 3


def test_an_absent_journal_is_an_empty_one(it):
    assert journal.events(it) == []


# ---------------------------------------------------------------- the mapping
INDEX = {
    "v": 1,
    "ev": "new",
    "iteration_id": "iter-a",
    "title": "Iteration 4",
    "start": "2027-01-04",
    "end": "2027-01-15",
    "key": KEY,
    "handoff": None,
    "at": "2027-01-04T09:30:12Z",
    "run": None,
}
URL1 = "https://app.clickup.com/t/task0001"
URL2 = "https://app.clickup.com/t/task0002"


def lifecycle():
    """A feature item and a task item created and verified, then the task closed."""
    seen = {"live_name_sha256": HEX, "live_desc_sha256": HEX, "status": "to do"}
    return [
        intent(FEATURE, "1:p-01", kind="feature", due_ms=1798000000000),
        ev(
            "created",
            FEATURE,
            "1:p-01",
            clickup_id="task0001",
            url=URL1,
            found_by="response",
        ),
        ev("verified", FEATURE, "1:p-01", assignee_ids=[], **seen),
        intent(
            TASK,
            "1:p-03",
            kind="task",
            parent_key=FEATURE,
            person_id="dana",
            issues=["Owner/Repo#939", "Owner/Repo#940"],
            due_ms=1798000000000,
            assignee_ids=[9000001],
        ),
        ev(
            "created",
            TASK,
            "1:p-03",
            clickup_id="task0002",
            url=URL2,
            found_by="response",
        ),
        ev("verified", TASK, "1:p-03", assignee_ids=[9000001], **seen),
        ev("intent", TASK, "2:r-01", op="close", name="x"),
        ev("verified", TASK, "2:r-01", assignee_ids=[9000001], reason="done", **seen),
    ]


def expected_item(key, **over):
    base = {
        "item_key": key,
        "kind": key[0],
        "parent_key": None,
        "state": None,
        "clickup_id": None,
        "url": None,
        "name": None,
        "parent_clickup_id": None,
        "person_id": None,
        "assignee_ids": [],
        "issues": [],
        "due_ms": None,
        "sent_sha256": None,
        "live_name_sha256": None,
        "live_desc_sha256": None,
        "recovery_line": None,
        "duplicates": [],
        "last_action": None,
        "run": RUN,
        "closed": None,
    }
    return base | over


def test_rebuild_from_the_journal_is_byte_equal_to_a_mapping_kept_up_after_each_append(
    root, it
):
    (root / "iterations.jsonl").write_text(json.dumps(INDEX) + "\n", encoding="utf-8")
    kept = []
    for event in lifecycle():
        journal.append(it, event)
        journal.rebuild(it)  # the mapping a step keeps current as it goes
        kept.append((it / "mapping.json").read_bytes())
    assert len(set(kept)) > 1
    (it / "mapping.json").unlink()
    again = journal.rebuild(it)
    assert (it / "mapping.json").read_bytes() == kept[-1]
    assert journal.rebuild(it) == again
    assert (it / "mapping.json").read_bytes() == kept[-1]
    assert sorted(p.name for p in it.iterdir()) == [
        "journal.jsonl",
        "mapping.json",
    ]  # no temporary file


def test_the_mapping_holds_what_the_journal_says(root, it):
    (root / "iterations.jsonl").write_text(json.dumps(INDEX) + "\n", encoding="utf-8")
    for event in lifecycle():
        journal.append(it, event)
    mapping = journal.rebuild(it)
    assert mapping["schema"] == journal.SCHEMA == "iteration-clickup-map/1"
    assert mapping["iteration"] == {
        "key": KEY,
        "id": "iter-a",
        "title": "Iteration 4",
        "start": "2027-01-04",
        "end": "2027-01-15",
    }
    assert mapping["list"] == {"id": "list0001", "workspace_id": None}
    assert (mapping["origin"], mapping["imported_from"]) == ("skill", None)
    feature, task = mapping["items"]
    assert feature == expected_item(
        FEATURE,
        state="verified",
        clickup_id="task0001",
        url=URL1,
        name="Name of coordinators",
        recovery_line=line_for(FEATURE),
        sent_sha256=HEX,
        due_ms=1798000000000,
        live_name_sha256=HEX,
        live_desc_sha256=HEX,
        last_action="1:p-01",
    )
    assert task == expected_item(
        TASK,
        state="closed",
        clickup_id="task0002",
        url=URL2,
        name="Name of coordinators-dana",
        parent_key=FEATURE,
        parent_clickup_id="task0001",
        person_id="dana",
        assignee_ids=[9000001],
        issues=["Owner/Repo#939", "Owner/Repo#940"],
        due_ms=1798000000000,
        recovery_line=line_for(TASK),
        sent_sha256=HEX,
        live_name_sha256=HEX,
        live_desc_sha256=HEX,
        last_action="2:r-01",
        closed={"at": "2027-01-04T09:30:20Z", "reason": "done", "run": RUN},
    )
    assert mapping["issue_index"] == {}  # a closed item holds no story


def run_of(it, events):
    for event in events:
        journal.append(it, event)
    return journal.rebuild(it)["items"]


def created(key=TASK):
    return ev("created", key, clickup_id="task0001")


def probe_create():
    return ev(
        "intent", PROBE, "probe:create", op="create", recovery_line=line_for(PROBE)
    )


STATES = {
    "intent": ([intent(TASK)], "intent"),
    "created": ([intent(TASK), created()], "created"),
    "verified": ([intent(TASK), created(), ev("verified")], "verified"),
    "closed": (
        [
            intent(TASK),
            created(),
            ev("verified"),
            ev("intent", op="close"),
            ev("verified"),
        ],
        "closed",
    ),
    "a verified after a comment intent stays verified": (
        [
            intent(TASK),
            created(),
            ev("verified"),
            ev("intent", op="comment"),
            ev("verified"),
        ],
        "verified",
    ),
    "unknown": ([intent(TASK), ev("unknown", reason="timeout")], "unknown"),
    "missing": (
        [intent(TASK), created(), ev("missing", answer="not_found")],
        "missing",
    ),
    "inaccessible": (
        [intent(TASK), created(), ev("inaccessible", answer="auth")],
        "inaccessible",
    ),
    "released": (
        [
            intent(TASK),
            ev("unknown", reason="timeout"),
            ev("released", quoted="recreate"),
        ],
        "intent",
    ),
    "adopted": ([ev("adopted", clickup_id="task0001", quoted="adopt")], "created"),
    "imported": ([ev("imported", clickup_id="task0001")], "verified"),
    "already-correct": (
        [intent(TASK), created(), ev("already-correct", read="to do")],
        "verified",
    ),
    "drift leaves the state": (
        [
            intent(TASK),
            created(),
            ev("verified"),
            ev("drift", seen="a", read="b", reason="hand-edited"),
        ],
        "verified",
    ),
    "failed leaves the state": (
        [intent(TASK), ev("failed", reason="not-sent")],
        "intent",
    ),
    "deleted-probe": (
        [
            probe_create(),
            ev("created", PROBE, "probe:create", clickup_id="task0001"),
            ev("deleted-probe", PROBE, "probe:delete", clickup_id="task0001"),
        ],
        "deleted-probe",
    ),
}


@pytest.mark.parametrize("why", sorted(STATES))
def test_the_state_of_an_item_is_its_last_event_by_the_table(it, why):
    events, wanted = STATES[why]
    (item,) = run_of(it, events)
    assert item["state"] == wanted
    assert wanted in VOCAB["item_states"]


def test_a_failed_row_that_was_never_attempted_makes_no_item(it):
    assert run_of(it, [ev("failed", TASK, "1:p-03", reason="requires 1:p-01")]) == []


def test_events_with_a_duplicate_id_are_about_the_other_task_and_never_change_the_state(
    it,
):
    other = {"duplicate_id": "task0002"}
    (item,) = run_of(
        it,
        [
            intent(TASK),
            created(),
            ev("verified"),
            ev("duplicate", action="ruling:1", quoted="adopt x", **other),
            ev("intent", action="3:r-01", op="close", **other),
            ev("verified", action="3:r-01", **other),
        ],
    )
    assert item["state"] == "verified" and item["clickup_id"] == "task0001"
    (dup,) = item["duplicates"]
    assert dup["clickup_id"] == "task0002"
    assert (dup["ruling"], dup["quoted"]) == ("ruling:1", "adopt x")
    assert dup["closed_at"] is not None


def test_an_imported_iteration_says_where_it_came_from(it):
    parent = ev(
        "imported",
        FEATURE,
        IMPORT,
        clickup_id="task0001",
        kind="legacy-parent",
        name="Old parent",
        receipt_path="/tmp/receipt-a.json",
        receipt_sha256=HEX,
        issues=["Owner/Repo#7"],
        list="list0001",
    )
    child = ev(
        "imported",
        ["legacy", "task0002"],
        IMPORT,
        clickup_id="task0002",
        kind="legacy-task",
        parent_clickup_id="task0001",
        receipt_sha256=HEX,
    )
    items = run_of(it, [parent, child])
    mapping = json.loads((it / "mapping.json").read_text(encoding="utf-8"))
    assert (mapping["origin"], mapping["imported_from"]) == (
        "imported",
        {"path": "/tmp/receipt-a.json", "sha256": HEX},
    )
    assert [
        (i["kind"], i["state"], i["recovery_line"], i["sent_sha256"]) for i in items
    ] == [
        ("legacy-parent", "verified", None, None),
        ("legacy-task", "verified", None, None),
    ]
    assert mapping["issue_index"] == {
        "Owner/Repo#7": {"item_key": FEATURE, "earlier": []}
    }


def test_rebuild_refuses_what_it_must_not_replace(it, root):
    journal.append(it, intent(TASK))
    old = '{"schema": "iteration-clickup-map/2", "items": []}'
    (it / "mapping.json").write_text(old, encoding="utf-8")
    refused(journal.rebuild, it, folder=it)
    assert (it / "mapping.json").read_text(encoding="utf-8") == old  # left as it was
    (it / "mapping.json").write_text("[1]", encoding="utf-8")
    refused(journal.rebuild, it, folder=it)
    (it / "mapping.json").write_text("not json", encoding="utf-8")
    refused(
        journal.rebuild, it, folder=it
    )  # a damaged view is refused, never silently replaced
    (it / "mapping.json").unlink()
    assert journal.rebuild(it)["items"][0]["state"] == "intent"
    empty = iteration_dir(root, "teamone-iteration-9")
    refused(journal.rebuild, empty, folder=empty)  # no journal, no mapping made
    assert not (empty / "mapping.json").exists()
    with pytest.raises(ValueError):
        journal.rebuild(root / "_probe")  # the probe's journal has no mapping


def test_a_journal_that_cannot_be_read_stops_the_rebuild_and_leaves_the_mapping(it):
    journal.append(it, intent(TASK))
    journal.rebuild(it)
    before = (it / "mapping.json").read_bytes()
    with (it / "journal.jsonl").open("ab") as fh:
        fh.write(b"{not json\n")
    refused(journal.rebuild, it, folder=it)
    assert (it / "mapping.json").read_bytes() == before


# ---------------------------------------------------------------- the recovery line and the marker
def test_the_recovery_line_is_a_json_array_after_its_words():
    line = journal.recovery_line("teamone", KEY, "task", "coordinators", "dana")
    assert (
        line
        == 'Sync reference: ["teamone", "teamone-iteration-4", "task", "coordinators", "dana"]'
    )
    feature = journal.recovery_line("teamone", KEY, "feature", "coordinators", None)
    assert feature.endswith(', "coordinators", null]')


ROUND_TRIPS = [
    ("teamone", KEY, "task", "coordinators", "dana"),
    ("teamone", KEY, "feature", "coordinators", None),
    ("teamone", "_probe", "probe", "icu-probe-run-a", None),
    ("team é", KEY, "feature", 'a "quoted" id', None),
]


@pytest.mark.parametrize("args", ROUND_TRIPS)
def test_the_recovery_line_round_trips_including_a_features_null_person(args):
    line = journal.recovery_line(*args)
    assert line.isascii()
    assert journal.parse_recovery_line(line) == list(args)
    text = "Why it matters.\n\n" + line + "\nTime logged on this task stays here."
    assert journal.parse_recovery_line(text) == list(args)


NOT_A_LINE = [
    "",
    None,
    42,
    "no line here",
    "Sync reference: not json",
    'Sync reference: ["a", "b", "task", "c"]',
    'Sync reference: ["a", "b", "task", "c", "d", "e"]',
    'Sync reference: ["a", "b", "task", "c", null]',
    'Sync reference: ["a", "b", "feature", "c", "d"]',
    'Sync reference: ["a", "b", "epic", "c", null]',
    'Sync reference: ["a", "b", "feature", 7, null]',
    'Sync reference: ["", "b", "feature", "c", null]',
    'Sync reference: {"a": 1}',
    'text before Sync reference: ["a", "b", "feature", "c", null]',
    'sync reference: ["a", "b", "feature", "c", null]',
]


@pytest.mark.parametrize("text", NOT_A_LINE)
def test_text_without_a_valid_line_gives_none(text):
    assert journal.parse_recovery_line(text) is None


def test_the_first_valid_line_wins_and_a_bad_one_before_it_is_passed_over():
    one = journal.recovery_line("teamone", KEY, "feature", "one", None)
    two = journal.recovery_line("teamone", KEY, "feature", "two", None)
    text = "Sync reference: oops\n  " + one + "  \n" + two
    assert journal.parse_recovery_line(text) == ["teamone", KEY, "feature", "one", None]


BAD_LINE_PARTS = [
    ("", KEY, "feature", "x", None),
    ("teamone", "", "feature", "x", None),
    ("teamone", KEY, "feature", "", None),
    ("teamone", KEY, "epic", "x", None),
    ("teamone", KEY, "feature", "x", "dana"),
    ("teamone", KEY, "task", "x", None),
    ("teamone", KEY, "probe", "x", "dana"),
    ("teamone", KEY, "task", "x", ""),
    ("teamone", KEY, "legacy-task", "x", None),
    ("two\nlines", KEY, "feature", "x", None),
    (None, KEY, "feature", "x", None),
]


@pytest.mark.parametrize("args", BAD_LINE_PARTS)
def test_a_recovery_line_is_refused_for_a_bad_part(args):
    with pytest.raises(ValueError):
        journal.recovery_line(*args)


def test_the_marker_is_the_sync_record_line():
    assert (
        journal.marker(KEY, "close", "task0001")
        == "Sync record: teamone-iteration-4 close task0001"
    )
    assert journal.marker(KEY, "comment", "task0001").endswith(" comment task0001")


@pytest.mark.parametrize(
    "args",
    [
        (KEY, "delete", "task0001"),
        ("", "close", "task0001"),
        (KEY, "close", ""),
        ("a b", "close", "task0001"),
        (KEY, "close", "task 1"),
        (KEY, "close", None),
    ],
)
def test_a_marker_is_refused_for_a_bad_part(args):
    with pytest.raises(ValueError):
        journal.marker(*args)


# ---------------------------------------------------------------- the probe's scratch task
RUN_A = "icu-probe-run-a"


def probe_events(run=RUN_A, ids=("task0001",)):
    key = ["probe", run]
    out = [
        ev(
            "intent",
            key,
            "probe:create",
            op="create",
            list="list0002",
            recovery_line=line_for(key),
        )
    ]
    out += [
        ev(
            "created",
            key,
            "probe:create",
            clickup_id=i,
            url=f"https://app.clickup.com/t/{i}",
        )
        for i in ids
    ]
    return out


def test_probe_task_reads_the_one_scratch_task_of_a_run(root):
    folder = root / "_probe"
    write_journal(folder, probe_events())
    found = journal.probe_task(folder / "journal.jsonl", RUN_A)
    assert found == {
        "clickup_id": "task0001",
        "list": "list0002",
        "url": URL1,
        "state": "created",
    }
    assert (
        journal.probe_task(folder, RUN_A) == found
    )  # the folder works as well as the file


def test_probe_task_says_where_the_cleanup_stands(root):
    folder = root / "_probe"
    gone = ev("deleted-probe", ["probe", RUN_A], "probe:delete", clickup_id="task0001")
    write_journal(folder, probe_events() + [gone])
    assert journal.probe_task(folder, RUN_A)["state"] == "deleted-probe"


def test_probe_task_is_none_for_no_journal_no_create_or_more_than_one(root):
    folder = root / "_probe"
    assert journal.probe_task(folder / "journal.jsonl", RUN_A) is None  # no journal
    write_journal(folder, probe_events()[:1])
    assert journal.probe_task(folder, RUN_A) is None  # an intent and no create
    key = ["probe", RUN_A]
    twice = probe_events() + [
        ev("released", key, "probe:create-2", quoted="again"),
        ev("created", key, "probe:create-2", clickup_id="task0002"),
    ]
    write_journal(folder, twice)
    assert journal.probe_task(folder, RUN_A) is None  # two scratch tasks
    write_journal(folder, probe_events(run="icu-probe-run-b"))
    assert (
        journal.probe_task(folder, RUN_A) is None
    )  # another run's task is not this run's
    assert journal.probe_task(folder, "icu-probe-run-b")["clickup_id"] == "task0001"


def test_probe_task_refuses_an_unusable_probe_journal(root):
    folder = root / "_probe"
    hand_written(folder, ["{not json", plain()])
    refused(journal.probe_task, folder, RUN_A, folder=folder)


# ---------------------------------------------------------------- what the module may import
def imported_names(tree):
    names = set()
    for node in ast.walk(tree):
        if isinstance(node, ast.Import):
            names |= {a.name for a in node.names}
        elif isinstance(node, ast.ImportFrom):
            assert node.level == 0
            if node.module == "lib":
                names |= {f"lib.{a.name}" for a in node.names}
            else:
                names.add(node.module)
    return names


def test_the_module_imports_only_the_standard_library_and_lib_state_and_calls_no_client():
    path = SCRIPTS / "lib" / "journal.py"
    text = path.read_text(encoding="utf-8")
    tree = ast.parse(text)
    names = imported_names(tree)
    assert "lib.state" in names
    for name in names:
        assert name == "lib.state" or name.split(".")[0] in sys.stdlib_module_names, (
            name
        )
    network = {"urllib", "http", "socket", "ssl", "subprocess", "ftplib", "smtplib"}
    assert not {n.split(".")[0] for n in names} & network
    for func in ast.walk(tree):
        if isinstance(func, (ast.FunctionDef, ast.AsyncFunctionDef)):
            # every import sits at the top of the module, none inside a function
            assert not [
                n for n in ast.walk(func) if isinstance(n, (ast.Import, ast.ImportFrom))
            ]
            params = [a.arg for a in func.args.args + func.args.kwonlyargs]
            assert not [
                p for p in params if "client" in p.lower() or "api" in p.lower()
            ], func.name
    assert "clickup_api" not in text
    assert "CLICKUP" + "_API_TOKEN" not in text
