"""The shared read model, the fingerprint, the last-shown state and the renderers of the outstanding-
decision ledger (issue 989, Task 18; requirements 8.1 to 8.4, 10.2).

Every fold is built with the real fold over real events written by the real ``append`` into files
under ``tmp_path``; the ``root`` and ``state_home`` fixtures assert that every writable root is
temporary (M-7). No test here builds a tool result, so none carries ``stand_in``.
"""

from __future__ import annotations

import builtins
import hashlib
import json
import os
import shutil
import signal
import stat
import subprocess
import sys
import time
from datetime import datetime, timezone
from pathlib import Path

import pytest
from click.testing import CliRunner

from superclaude.cli.asks import decision_commands as dc
from superclaude.cli.asks import decision_store as ds
from superclaude.cli.asks import decision_view as dv
from superclaude.cli.asks.commands import asks_group
from superclaude.cli.asks.decision_fold import fold
from superclaude.cli.asks.decision_record import build_event_id
from superclaude.cli.asks.decision_store import Source, read_source
from superclaude.cli.engine import state as engine_state
from superclaude.cli.engine.state import LockTimeout, root_key
from superclaude.cli.sweep.report import sanitize
from tests.asks.test_decision_rollup import ORIGIN, FakeGit, porcelain
from tests.asks.test_decision_store import (
    ASK,
    COORD,
    T2,
    TRANSCRIPT,
    W,
    ask_event,
    close_event,
    envelope,
    write_source,
)

NOW = datetime(2026, 12, 18, 10, 0, 0, tzinfo=timezone.utc)
OPTIONS = [
    {"label": "integration", "description": "the testing branch"},
    {"label": "master", "description": ""},
]


@pytest.fixture
def root(tmp_path: Path) -> Path:
    path = tmp_path / "worktrees"
    path.mkdir()
    assert (
        tmp_path.resolve() in path.resolve().parents
    )  # every writable root is temporary
    return path


@pytest.fixture
def state_home(tmp_path: Path) -> Path:
    path = tmp_path / "state"
    assert (
        tmp_path.resolve() in path.parents
    )  # the last-shown state is written only here
    return path


def aid(n: int) -> str:
    return ASK if n == 1 else f"ask1:6f1c2d40:rec:{n:08d}#0"


def hash_of(n: int) -> str:
    return f"{n:064x}"


# ------------------------------------------------------------------ annotation builders


def flagged(n: int, reason: str, words: str | None, ref: str, **over) -> dict:
    line = envelope(
        "flagged",
        aid(n),
        reason=reason,
        candidates=[aid(n)],
        words=words,
        evidence=None,
    )
    line["event_id"] = build_event_id("flagged", reason=reason, ask_id=aid(n), ref=ref)
    line.update(over)
    return line


def classified(n: int, category: str = "scope", complexity: str = "small") -> dict:
    line = envelope(
        "classified",
        aid(n),
        category=category,
        complexity=complexity,
        taxonomy_version="1",
    )
    line["event_id"] = build_event_id("classified", ask_id=aid(n), taxonomy_version="1")
    return line


def decided(n: int, pipeline: str, answer: str = "integration", attempt="a1") -> dict:
    line = envelope(
        "decided",
        aid(n),
        pipeline=pipeline,
        config="cfg",
        attempt=attempt,
        answer=answer,
        tokens=120,
        seconds=4.5,
        result_ref=None,
        status="succeeded",
    )
    line["event_id"] = build_event_id(
        "decided", ask_id=aid(n), pipeline=pipeline, config="cfg", attempt=attempt
    )
    line["by"] = "decide:test"
    return line


def retired(n: int, source: str = W) -> dict:
    line = envelope(
        "source_retired", aid(n), source=source, retired_at="2026-12-18T09:00:00Z"
    )
    line["event_id"] = build_event_id("source_retired", ask_id=aid(n), source=source)
    line["by"] = "retire"
    return line


# ------------------------------------------------------------------------------- helpers


def read_all(root: Path, files: dict[str, list[dict]]):
    """Write each event with the real writer and read every file back with the real reader."""
    return [
        (name, read_source(write_source(root, name, events)))
        for name, events in files.items()
    ]


def view_of(pairs, now: datetime = NOW, registered=(), **kw) -> dict:
    return dv.build_view(
        fold(pairs, registered=registered),
        now,
        annotations=dv.annotations_of(pairs),
        **kw,
    )


def open_ids(view: dict) -> list[str]:
    return [i["ask_id"] for i in view["items"] if i["status"] == "open"]


def damage(path: Path) -> None:
    with open(path, "ab") as handle:  # an LF-terminated line that is not JSON
        handle.write(b"{this is not json\n")


def newer(path: Path) -> None:
    with open(path, "ab") as handle:
        handle.write(
            b'{"v":2,"event":"asked","event_id":"x","ask_id":"y",'
            b'"at":"2026-12-17T19:00:00Z","by":"engine:asks"}\n'
        )


def expected_fingerprint(entries: list) -> str:
    text = json.dumps(entries, sort_keys=True, separators=(",", ":"))
    return hashlib.sha256(text.encode()).hexdigest()


# ===================================================================== the view keys (Task 18)


def test_the_view_has_the_fields_of_requirements_10_2(root):
    pairs = read_all(root, {W: [ask_event(1), ask_event(2)], COORD: []})
    view = view_of(
        pairs,
        scan_at="2026-12-18T09:55:00Z",
        labels=["cursor_behind"],
        locations={W: (str(root / W), "mirror")},
    )

    assert list(view) == [
        "schema",
        "generated_at",
        "scan_at",
        "coverage",
        "sources",
        "problems",
        "skipped_newer",
        "complete",
        "items",
    ]
    assert view["schema"] == "decisions-view/1"
    assert view["generated_at"] == "2026-12-18T10:00:00Z"
    assert view["scan_at"] == "2026-12-18T09:55:00Z"
    assert view["coverage"] == ["cursor_behind"]
    assert view["sources"] == [
        {"name": COORD, "path": None, "read_from": "source", "status": "ok"},
        {"name": W, "path": str(root / W), "read_from": "mirror", "status": "ok"},
    ]
    assert (view["problems"], view["skipped_newer"]) == ([], 0)
    assert view["complete"] is False  # a coverage label is set (requirements 10.2)
    assert view_of(pairs)["complete"] is True
    json.dumps(view)  # plain data: ``--json`` prints it


def test_each_item_carries_what_the_dashboard_and_decide_need(root):
    note = ask_event(1, options=OPTIONS, dispatch="msg_42", run="run_7")
    pairs = read_all(
        root,
        {
            W: [
                note,
                classified(1),
                flagged(1, "unverified_source", "yes, approve it", "r1"),
            ],
            COORD: [],
        },
    )
    [item] = view_of(pairs)["items"]

    assert list(item) == [
        "code",
        "ask_id",
        "worktree",
        "session",
        "run",
        "dispatch",
        "kind",
        "question",
        "options",
        "payload_hash",
        "source",
        "asked_at",
        "age_s",
        "status",
        "flags",
        "flag_words",
        "possible_duplicates",
        "source_retired",
        "category",
        "complexity",
        "answer",
        "decided",
    ]
    assert item["code"] == "q-000001" and item["ask_id"] == ASK
    assert (item["worktree"], item["session"]) == ("issue-989", "6f1c2d40")
    assert (item["dispatch"], item["run"], item["kind"]) == (
        "msg_42",
        "run_7",
        "marker",
    )
    assert item["question"] == "Question 1?" and item["options"] == OPTIONS  # verbatim
    assert item["payload_hash"] == hash_of(1) and item["source"] == W
    assert item["asked_at"] == "2026-12-17T19:00:00Z"
    assert item["age_s"] == 15 * 3600  # 2026-12-17T19:00:00Z to 2026-12-18T10:00:00Z
    assert item["status"] == "open" and item["answer"] is None
    assert item["flags"] == ["unverified_source"]
    assert item["flag_words"] == ["yes, approve it"]
    assert (item["category"], item["complexity"]) == ("scope", "small")


def test_an_answer_carries_its_channel_the_exact_words_and_the_time_to_answer(root):
    pairs = read_all(
        root,
        {
            W: [ask_event(1)],
            COORD: [close_event("answered", ASK, "rec1", answer="Ünï 'q'\n done")],
        },
    )
    [item] = view_of(pairs, history=True)["items"]

    assert item["status"] == "answered" and item["age_s"] is None
    assert item["answer"] == {
        "channel": "chat",
        "answer": "Ünï 'q'\n done",  # exact bytes, never normalised
        "evidence_at": T2,
        "match": "bound_code",
        "evidence": {"record_uuid": "rec1", "transcript": TRANSCRIPT},
        "time_to_answer_s": 20 * 60 + 41,
        "time_to_answer_reason": None,
        "by": "coordinator:COORD",
        "via": "answered",
        "event_id": f"answered:{ASK}:rec1",
    }


def test_problems_skipped_newer_and_source_status_come_from_the_fold(root):
    pairs = read_all(
        root, {W: [ask_event(1)], "bad.jsonl": [ask_event(2)], "new.jsonl": []}
    )
    damage(root / "bad.jsonl")
    newer(root / "new.jsonl")
    pairs = [(n, read_source(root / n)) for n, _ in pairs]
    ghost = Source("ghost", root / "ghost")

    view = view_of(pairs, registered=[ghost])

    status = {s["name"]: s["status"] for s in view["sources"]}
    assert status == {
        "bad.jsonl": "damaged",
        "ghost.jsonl": "missing",
        "issue-989.jsonl": "ok",
        "new.jsonl": "newer_version",
    }
    assert view["skipped_newer"] == 1 and view["complete"] is False
    reasons = {(p["source"].rsplit("/", 1)[-1], p["reason"]) for p in view["problems"]}
    assert ("ghost.jsonl", "missing_source") in reasons
    assert any(r == "not_json" for _, r in reasons)


def test_a_retired_source_is_labelled_retired(root):
    pairs = read_all(root, {W: [ask_event(1)], COORD: [retired(1)]})
    status = {s["name"]: s["status"] for s in view_of(pairs)["sources"]}
    assert status == {COORD: "ok", W: "retired"}


# ------------------------------------------------------- resolved history and Decide results


def test_resolved_history_only_when_asked(root):
    pairs = read_all(
        root,
        {
            W: [ask_event(1), ask_event(2), ask_event(3)],
            COORD: [
                close_event("answered", aid(1), "rec1"),
                close_event("withdrawn", aid(2), "rec2"),
            ],
        },
    )

    plain = view_of(pairs)
    assert open_ids(plain) == [aid(3)]
    assert [i["ask_id"] for i in plain["items"]] == [aid(3)]  # never an answered entry
    assert all(i["answer"] is None for i in plain["items"])

    full = view_of(pairs, history=True)
    by_status = {i["ask_id"]: i["status"] for i in full["items"]}
    assert by_status == {aid(1): "answered", aid(2): "withdrawn", aid(3): "open"}
    withdrawn = next(i for i in full["items"] if i["ask_id"] == aid(2))
    assert (
        withdrawn["answer"]["via"] == "withdrawn"
    )  # recorded, never counted as an answer
    assert withdrawn["answer"]["time_to_answer_s"] is None
    assert open_ids(full) == [aid(3)]


def test_decided_results_only_for_closed_entries_or_when_requested(root):
    pairs = read_all(
        root,
        {
            W: [
                ask_event(1),
                ask_event(2),
                decided(1, "deep"),
                decided(1, "quick"),
                decided(2, "standard"),
                decided(2, "quick", attempt="a2"),
                decided(2, "quick", attempt="a1"),
            ],
            COORD: [close_event("answered", aid(1), "rec1")],
        },
    )

    default = view_of(pairs, history=True)
    closed = next(i for i in default["items"] if i["ask_id"] == aid(1))
    still_open = next(i for i in default["items"] if i["ask_id"] == aid(2))
    assert [d["pipeline"] for d in closed["decided"]] == ["quick", "deep"]
    assert still_open["decided"] == []  # hidden while the ask is open

    asked_for = view_of(pairs, decided=True)
    [item] = asked_for["items"]
    assert [(d["pipeline"], d["attempt"]) for d in item["decided"]] == [
        ("quick", "a1"),
        ("quick", "a2"),
        ("standard", "a1"),
    ]
    assert set(item["decided"][0]) == {
        "pipeline",
        "config",
        "attempt",
        "status",
        "answer",
        "tokens",
        "seconds",
        "result_ref",
        "at",
        "by",
        "event_id",
    }


def test_a_mirror_repeating_a_source_line_does_not_double_a_flag_word_or_a_result(root):
    events = [
        ask_event(1),
        flagged(1, "unverified_source", "yes", "r1"),
        decided(1, "quick"),
    ]
    pairs = read_all(root, {W: events, "issue-989.0a1b2c3d.jsonl": events[1:]})
    [item] = view_of(pairs, decided=True)["items"]
    assert item["flag_words"] == ["yes"] and len(item["decided"]) == 1


def test_build_view_is_pure_and_opens_no_file(root, monkeypatch):
    pairs = read_all(
        root, {W: [ask_event(1), flagged(1, "unverified_source", "x", "r")]}
    )
    the_fold = fold(pairs)
    before = the_fold.to_json()
    notes = dv.annotations_of(pairs)

    def refuse(*a, **k):
        raise AssertionError("build_view opened a file")

    with monkeypatch.context() as patch:
        patch.setattr(builtins, "open", refuse)
        patch.setattr(Path, "open", refuse)
        patch.setattr(Path, "read_text", refuse)
        first = dv.build_view(the_fold, NOW, annotations=notes)
        again = dv.build_view(the_fold, NOW, annotations=notes)
        assert dv.fingerprint(first) == dv.fingerprint(again)
        assert dv.render_outstanding(first)
    assert first == again and the_fold.to_json() == before


# ===================================================================== the fingerprint


def test_the_fingerprint_is_the_hash_of_the_canonical_open_entries(root):
    pairs = read_all(root, {W: [ask_event(1), ask_event(2)], COORD: []})
    expected = expected_fingerprint(
        [[aid(2), hash_of(2), "open", []], [ASK, hash_of(1), "open", []]]
    )
    assert dv.fingerprint(view_of(pairs)) == expected
    assert (
        dv.fingerprint(view_of(pairs, history=True)) == expected
    )  # history is not in it
    assert dv.fingerprint(view_of([(W, read_source(root / W))])) == expected


def test_a_new_ask_changes_the_fingerprint(root):
    first = dv.fingerprint(view_of(read_all(root, {W: [ask_event(1)]})))
    second = dv.fingerprint(view_of(read_all(root, {W: [ask_event(2)]})))
    assert first != second
    assert second == expected_fingerprint(
        [[aid(2), hash_of(2), "open", []], [ASK, hash_of(1), "open", []]]
    )


def test_a_second_candidate_of_an_existing_flag_kind_does_not_change_it(root):
    base = [ask_event(1), ask_event(2)]
    before = dv.fingerprint(view_of(read_all(root, {W: base})))

    one = dv.fingerprint(
        view_of(read_all(root, {W: [flagged(1, "unverified_source", "yes", "r1")]}))
    )
    assert one != before  # a new flag kind is a change the owner must see

    two = dv.fingerprint(
        view_of(
            read_all(
                root,
                {W: [flagged(1, "unverified_source", "no, the other one", "r2")]},
            )
        )
    )
    assert two == one  # more words of the same kind are shown on request only

    kind = dv.fingerprint(
        view_of(read_all(root, {W: [flagged(1, "hash_mismatch", "z", "r3")]}))
    )
    assert kind not in (one, before)


def test_an_invalid_close_adds_one_flag_kind_however_many_repeat(root):
    base = [ask_event(1), ask_event(2)]
    plain = dv.fingerprint(view_of(read_all(root, {W: base})))
    first = close_event("answered", ASK, "d1", channel="dashboard", by="dashboard:x")
    second = close_event("answered", ASK, "d2", channel="dashboard", by="dashboard:x")

    once = view_of(read_all(root, {W: [first]}))
    [item] = [i for i in once["items"] if i["ask_id"] == ASK]
    assert item["status"] == "open" and item["flags"] == ["invalid_close"]
    twice = view_of(read_all(root, {W: [second]}))

    assert dv.fingerprint(once) != plain
    assert dv.fingerprint(twice) == dv.fingerprint(once)


def test_answering_removes_an_entry_and_changes_the_fingerprint_once(root):
    pairs = read_all(root, {W: [ask_event(1), ask_event(2)]})
    both = dv.fingerprint(view_of(pairs))

    answered = view_of(
        [*pairs, *read_all(root, {COORD: [close_event("answered", ASK, "rec1")]})]
    )
    only_two = expected_fingerprint([[aid(2), hash_of(2), "open", []]])
    assert dv.fingerprint(answered) == only_two != both
    assert open_ids(answered) == [aid(2)]

    # nothing that is not the owner's answer moves it again: not the history flag, a Decide
    # result, a classification, another reading of the same list
    more = read_all(root, {W: [decided(1, "quick"), classified(2)], COORD: []})
    assert dv.fingerprint(view_of(more, history=True, decided=True)) == only_two


def test_what_the_requirements_exclude_does_not_change_it(root):
    pairs = read_all(root, {W: [ask_event(1), ask_event(2)]})
    base = dv.fingerprint(view_of(pairs))

    later = datetime(2026, 12, 19, 3, 0, 0, tzinfo=timezone.utc)  # age
    assert dv.fingerprint(view_of(pairs, now=later)) == base
    assert (
        dv.fingerprint(view_of(pairs, scan_at="2026-12-18T09:00:00Z")) == base
    )  # scan time
    assert (
        dv.fingerprint(view_of(pairs, labels=["cursor_behind", "x"])) == base
    )  # coverage
    more = read_all(
        root, {W: [classified(1), decided(2, "deep")]}
    )  # classification, Decide
    assert dv.fingerprint(view_of(more, decided=True)) == base


def test_a_damaged_source_never_advances_the_stored_fingerprint(root, state_home):
    last = dv.LastShown(root / "Coordinator-checkout", state_home)
    good = view_of(read_all(root, {W: [ask_event(1)], "other.jsonl": []}))
    last.store(good, NOW)
    stored = last.read(NOW)
    assert stored is not None and stored.fingerprint == dv.fingerprint(good)

    # a second source gains a readable ask and a damaged line: the fingerprint of what is readable
    # would be a different value, but the view is not complete and is never stored
    pairs = read_all(root, {"other.jsonl": [ask_event(2)]})
    damage(root / "other.jsonl")
    pairs = [(n, read_source(root / n)) for n in (W, "other.jsonl")]
    view = view_of(pairs)
    assert view["complete"] is False and dv.failure_reason(view) == "damaged_source"
    assert dv.fingerprint(view) != stored.fingerprint

    with pytest.raises(dv.ViewIncomplete) as excinfo:
        last.store(view, NOW)
    assert excinfo.value.reason == "damaged_source"
    assert last.read(NOW) == stored  # the stored value did not advance


def test_failure_reason_names_each_unreadable_state_and_no_label_is_one(root):
    ok = read_all(root, {W: [ask_event(1)]})
    assert dv.failure_reason(view_of(ok)) is None
    assert dv.failure_reason(view_of(ok, labels=["cursor_behind"])) is None

    damage(root / W)
    assert dv.failure_reason(view_of([(W, read_source(root / W))])) == "damaged_source"

    other = read_all(root, {"n.jsonl": [ask_event(2)]})
    newer(root / "n.jsonl")
    assert (
        dv.failure_reason(view_of([("n.jsonl", read_source(root / "n.jsonl"))]))
        == "newer_version"
    )

    ghost = Source("ghost", root / "ghost")
    assert dv.failure_reason(view_of(other, registered=[ghost])) == "missing_source"


# ===================================================================== the sentinel lines


def test_the_sentinel_lines_have_the_exact_formats():
    digest = "0123456789abcdef" * 4
    assert dv.unchanged_line(digest) == "outstanding: unchanged 01234567"
    assert dv.empty_line(digest) == "outstanding: empty 01234567"
    for token in dv.FAILURE_TOKENS:
        assert dv.failed_line(token) == f"outstanding: failed {token}"
    assert dv.FAILURE_TOKENS == (
        "exception",
        "lock_timeout",
        "damaged_source",
        "newer_version",
        "missing_source",
        "coordinator_checkout_missing",
        "coordinator_checkout_ambiguous",
        "state_write_failed",
    )
    assert (
        dv.damaged_line(3, "/x/y.jsonl")
        == "ledger damaged: 3 unreadable lines in /x/y.jsonl"
    )
    assert dv.NO_OUTSTANDING_LINE == "No outstanding decisions."
    assert dv.retired_line(2) == "2 open questions from retired worktrees"


def test_the_check_states_follow_requirements_8_1(root, state_home):
    """The five states of check D: empty-first, new, unchanged, answered-last, person-requested."""
    last = dv.LastShown(root, state_home)
    printed: list[str] = []

    def check(pairs, now=NOW) -> None:
        view = view_of(pairs)
        with last.lock():
            shown = last.read(now)
            state = dv.change_state(view, shown)
            if state == "unchanged":
                printed.append(dv.unchanged_line(dv.fingerprint(view)))
            else:
                printed.append(
                    dv.render_outstanding(view)
                    if state == "list"
                    else dv.empty_line(dv.fingerprint(view))
                )
                last.store(view, now)

    nothing = read_all(root, {COORD: []})
    check(nothing)  # empty on the first run
    check(read_all(root, {W: [ask_event(1)]}))  # a new ask: the list
    check([(W, read_source(root / W))])  # nothing changed: only the sentinel
    # the answer is the Coordinator's own line: the only source a chat closer is released from
    closed = read_all(root, {COORD: [close_event("answered", ASK, "rec1")]})
    check([(W, read_source(root / W)), *closed])  # the last one closed
    both = [(n, read_source(root / n)) for n in (W, COORD)]
    check(both)  # still empty: only the sentinel
    request = dv.render_outstanding(view_of(both))  # no state touched

    empty = hashlib.sha256(b"[]").hexdigest()[:8]
    one = expected_fingerprint([[ASK, hash_of(1), "open", []]])[:8]
    assert printed[0] == f"outstanding: empty {empty}"
    assert printed[1].startswith("scan: unknown\nq-000001 | issue-989 | ")
    assert printed[2] == f"outstanding: unchanged {one}"
    assert printed[3] == f"outstanding: empty {empty}"  # the last question closed
    assert printed[4] == f"outstanding: unchanged {empty}"  # already shown empty
    assert (
        request == "No outstanding decisions."
    )  # the request path, and it stored nothing
    assert dv.LastShown(root, state_home).read(NOW).fingerprint[:8] == empty


def test_change_state_without_a_stored_value_never_says_unchanged(root):
    nonempty = view_of(read_all(root, {W: [ask_event(1)]}))
    assert dv.change_state(nonempty, None) == "list"
    empty = view_of(read_all(root, {COORD: []}))
    assert dv.change_state(empty, None) == "empty"
    same = dv.Shown(dv.fingerprint(nonempty), "2026-12-18T09:00:00Z")
    assert dv.change_state(nonempty, same) == "unchanged"
    assert dv.change_state(empty, same) == "empty"  # the last question closed
    assert dv.change_state(empty, dv.Shown(dv.fingerprint(empty), "x")) == "unchanged"


# ===================================================================== the last-shown state


def test_the_state_file_is_one_per_root_and_beside_its_lock(root, state_home):
    first, second = root / "one", root / "two"
    first.mkdir()
    second.mkdir()
    a, b = dv.LastShown(first, state_home), dv.LastShown(second, state_home)

    assert (
        a.path
        == state_home / "superclaude" / "decisions-view" / f"{root_key(first)}.json"
    )
    assert a.path != b.path
    digest = "ab" * 32
    a.write(digest, NOW)
    assert a.read(NOW) == dv.Shown(digest, "2026-12-18T10:00:00Z")
    assert b.read(NOW) is None  # another root has no state
    with a.lock():
        assert (a.path.parent / "decisions-view.lock").exists()


def test_the_default_state_folder_is_the_xdg_state_home(root, tmp_path, monkeypatch):
    monkeypatch.setenv("XDG_STATE_HOME", str(tmp_path / "xdg"))
    last = dv.LastShown(root)
    assert tmp_path.resolve() in last.path.resolve().parents
    assert last.path.parent == tmp_path / "xdg" / "superclaude" / "decisions-view"


def test_the_state_content_and_modes_follow_requirements_8_3(root, state_home):
    old = os.umask(0o022)  # a caller umask must not widen the files
    try:
        last = dv.LastShown(root, state_home)
        last.write("cd" * 32, NOW)
        with last.lock():
            pass
    finally:
        os.umask(old)

    assert json.loads(last.path.read_text()) == {
        "v": 1,
        "root": str(root.resolve()),
        "fingerprint": "cd" * 32,
        "shown_at": "2026-12-18T10:00:00Z",
    }
    assert stat.S_IMODE(last.path.stat().st_mode) == 0o600
    assert stat.S_IMODE(last.path.parent.stat().st_mode) == 0o700
    assert (
        stat.S_IMODE((last.path.parent / "decisions-view.lock").stat().st_mode) == 0o600
    )
    assert not list(last.path.parent.glob("*.tmp.*"))


def test_a_missing_state_is_a_first_run_and_creates_nothing(root, state_home):
    last = dv.LastShown(root, state_home)
    assert last.read(NOW) is None
    assert not state_home.exists()


@pytest.mark.parametrize(
    "content",
    [
        b"\xff\xfe not text at all",
        b"{not json",
        b'["a", "list"]',
        json.dumps(
            {"v": 2, "root": "R", "fingerprint": "ab" * 32, "shown_at": "t"}
        ).encode(),
        json.dumps({"fingerprint": "ab" * 32, "shown_at": "t"}).encode(),
        json.dumps(
            {"v": 1, "root": "R", "fingerprint": "short", "shown_at": "t"}
        ).encode(),
        json.dumps(
            {"v": 1, "root": "/elsewhere", "fingerprint": "ab" * 32, "shown_at": "t"}
        ).encode(),
    ],
    ids=[
        "not_utf8",
        "not_json",
        "not_object",
        "wrong_version",
        "no_version",
        "bad_fingerprint",
        "other_root",
    ],
)
def test_an_unusable_state_file_is_renamed_and_treated_as_a_first_run(
    root, state_home, content
):
    last = dv.LastShown(root, state_home)
    content = content.replace(b'"R"', json.dumps(str(root.resolve())).encode())
    last.path.parent.mkdir(parents=True)
    last.path.write_bytes(content)

    assert last.read(NOW) is None  # a first run, never "unchanged"
    renamed = last.path.with_name(f"{last.path.name}.invalid-20261218T100000Z")
    assert not last.path.exists() and renamed.read_bytes() == content


def test_a_state_file_holding_the_current_fingerprint_but_the_wrong_version_is_not_unchanged(
    root, state_home
):
    view = view_of(read_all(root, {W: [ask_event(1)]}))
    last = dv.LastShown(root, state_home)
    last.path.parent.mkdir(parents=True)
    last.path.write_text(
        json.dumps(
            {
                "v": 2,
                "root": str(root.resolve()),
                "fingerprint": dv.fingerprint(view),
                "shown_at": "2026-12-18T09:00:00Z",
            }
        )
    )
    shown = last.read(NOW)
    assert shown is None and dv.change_state(view, shown) == "list"


def test_an_invalid_file_is_never_overwritten_by_the_next_rename(root, state_home):
    last = dv.LastShown(root, state_home)
    last.path.parent.mkdir(parents=True)
    names = []
    for text in (b"first damage", b"second damage", b"third damage"):
        last.path.write_bytes(text)
        assert last.read(NOW) is None  # the same second, so the name collides
        names.append(text)
    invalid = sorted(p.name for p in last.path.parent.glob("*.invalid-*"))
    stem = f"{last.path.name}.invalid-20261218T100000Z"
    assert invalid == [stem, f"{stem}-1", f"{stem}-2"]
    assert [(last.path.parent / n).read_bytes() for n in invalid] == names
    assert not last.path.exists()


def test_a_valid_state_is_left_alone(root, state_home):
    last = dv.LastShown(root, state_home)
    last.write("ab" * 32, NOW)
    before = last.path.read_bytes()
    assert last.read(NOW) == dv.Shown("ab" * 32, "2026-12-18T10:00:00Z")
    assert last.path.read_bytes() == before
    assert not list(last.path.parent.glob("*.invalid-*"))


def test_the_lock_is_decisions_view_lock_and_times_out(root, state_home):
    last = dv.LastShown(root, state_home)
    with last.lock():
        with pytest.raises(LockTimeout):
            with last.lock(timeout=0.2):
                pass
    with last.lock(timeout=0.2):  # free again
        pass


def test_store_writes_the_fingerprint_of_a_complete_view(root, state_home):
    view = view_of(read_all(root, {W: [ask_event(1)]}), labels=["cursor_behind"])
    last = dv.LastShown(root, state_home)
    last.store(view, NOW)  # a coverage label is printed, not a failure (8.2)
    assert last.read(NOW) == dv.Shown(dv.fingerprint(view), "2026-12-18T10:00:00Z")


# ===================================================================== the outstanding list


def test_the_outstanding_list_has_the_format_of_requirements_8_4(root):
    old = "2026-12-18T07:00:00Z"
    pairs = read_all(
        root,
        {
            W: [
                ask_event(2, question="Question 2?"),
                ask_event(1, options=OPTIONS, question="Which branch?", asked_at=old),
                flagged(1, "unverified_source", "yes, approve it", "r1"),
                ask_event(
                    3,
                    question="Dup?",
                    payload_hash="d" * 64,
                    asked_at="2026-12-18T09:50:00Z",
                ),
                ask_event(
                    4,
                    question="Dup?",
                    payload_hash="d" * 64,
                    asked_at="2026-12-18T09:55:00Z",
                ),
                ask_event(5, question="Gone?", asked_at="2026-12-17T01:00:00Z"),
            ],
            COORD: [retired(5)],
        },
    )
    view = view_of(pairs, scan_at="2026-12-18T09:55:00Z", labels=["cursor_behind"])
    text = dv.render_outstanding(view)

    lines = text.split("\n")
    assert lines[0] == "scan: 2026-12-18T09:55:00Z cursor_behind"
    assert lines[1:] == [
        "q-000002 | issue-989 | 15h | Question 2? | -",
        "q-000001 | issue-989 | 3h | Which branch? | unverified_source",
        "1. integration - the testing branch",
        "2. master",
        "  words: yes, approve it",
        "q-000003, q-000004 | issue-989 | 10m | Dup? | possible_duplicate",
        "1 open questions from retired worktrees",
    ]
    for banned in ("DONE", "NEXT", "+--", "---", "answered"):
        assert banned not in text
    assert not any(line.startswith("|") for line in lines)


def test_the_list_never_shows_a_closed_entry_even_from_a_history_view(root):
    pairs = read_all(
        root,
        {
            W: [ask_event(1), ask_event(2)],
            COORD: [close_event("answered", ASK, "rec1")],
        },
    )
    text = dv.render_outstanding(view_of(pairs, history=True))
    assert "q-000001" not in text and "q-000002" in text


def test_an_empty_list_is_the_request_path_line_and_a_missing_scan_is_unknown(root):
    pairs = read_all(
        root, {W: [ask_event(1)], COORD: [close_event("answered", ASK, "rec1")]}
    )
    assert dv.render_outstanding(view_of(pairs)) == "No outstanding decisions."
    open_pairs = read_all(root, {"b.jsonl": [ask_event(2)]})
    assert dv.render_outstanding(view_of(open_pairs)).split("\n")[0] == "scan: unknown"


def test_the_question_is_cut_at_160_characters_and_sanitized_for_display_only(root):
    long = "x" * 200
    tricky = "a|b\n<b>c</b>\x1b[31m red"
    pairs = read_all(
        root,
        {
            W: [
                ask_event(1, question=long),
                ask_event(
                    2,
                    question=tricky,
                    options=[{"label": "p|q", "description": "d\ne"}],
                ),
            ]
        },
    )
    view = view_of(pairs)
    lines = dv.render_outstanding(view).split("\n")
    # both asks have one asked_at, so the lower ask id comes first
    assert lines[1].split(" | ")[3] == "a\\|b &lt;b&gt;c&lt;/b&gt; red"
    assert lines[2] == "1. p\\|q - d e"
    assert lines[3].split(" | ")[3] == "x" * 160
    assert "\x1b" not in "".join(lines)
    # the file and the read model keep the raw text
    assert next(i for i in view["items"] if i["ask_id"] == aid(2))["question"] == tricky
    assert next(i for i in view["items"] if i["ask_id"] == ASK)["question"] == long


# Both writers store question and option text in the sweep's cleaned form (``sanitize``), which is not
# idempotent: the list must show that text cleaned once, not twice (PR 1458 review).


def _cells(root, **ask) -> list[str]:
    pairs = read_all(root, {W: [ask_event(1, **ask)]})
    return dv.render_outstanding(view_of(pairs)).split("\n")


def test_a_stored_sanitized_question_and_option_are_shown_cleaned_once(root):
    stored = sanitize("a|b [x] <y> \\ z")
    label, desc = sanitize("p|q [1]"), sanitize("<d> \\ e")
    assert stored == "a\\|b \\[x\\] &lt;y&gt; \\\\ z"  # the form the writers store
    lines = _cells(
        root, question=stored, options=[{"label": label, "description": desc}]
    )
    assert lines[1].split(" | ")[3] == stored  # not the doubled form
    assert lines[2] == f"1. {label} - {desc}"


@pytest.mark.parametrize(
    "text",
    [
        "\\|",
        "|\\",
        "[\\]",
        "\\\\|",
        "&lt;",
        "&gt;&lt;",
        "<&lt;>",
        "\\&lt;",
        "a\\",
        "\\",
    ],
)
def test_every_mix_of_the_escaped_characters_is_shown_cleaned_once(root, text):
    stored = sanitize(text)
    lines = _cells(
        root, question=stored, options=[{"label": stored, "description": stored}]
    )
    assert lines[1].split(" | ")[3] == stored
    assert lines[2] == f"1. {stored} - {stored}"


@pytest.mark.parametrize(
    "original",
    ["x" * 159 + "|tail", "x" * 159 + "\\tail", "x" * 159 + "<tail"],
)
def test_the_cut_never_splits_an_escape_of_the_stored_question(root, original):
    # the 160th stored character is the first half of an escape: the cut is made before the escapes
    cell = _cells(root, question=sanitize(original))[1].split(" | ")[3]
    assert cell == sanitize(original[:160])


def test_a_raw_stored_question_is_still_shown_cell_safe(root):
    raw = "a|b <b>c</b> [x](http://e.example) \x1b[31m red\nnext"
    lines = _cells(root, question=raw, options=[{"label": "p|q", "description": "<d>"}])
    assert lines[1].split(" | ")[3] == sanitize(raw)
    assert lines[2] == "1. p\\|q - &lt;d&gt;"
    assert "\x1b" not in "".join(lines)


def test_age_text_uses_one_short_unit():
    assert [
        dv.age_text(s) for s in (None, 0, 59, 60, 3599, 3600, 86399, 86400, 400000)
    ] == [
        "-",
        "0s",
        "59s",
        "1m",
        "59m",
        "1h",
        "23h",
        "1d",
        "4d",
    ]


# ============================================== the outstanding command (Task 19, requirements 8)
#
# The real command, the real fold and real files under ``tmp_path``; only the git reads are a canned
# ``FakeGit`` (the lookups of ``decision_store``), and the state home, the Run ledger and the working
# folder are moved under ``tmp_path``. No test here builds a tool result, so none carries ``stand_in``.


class Cmd:
    """A main checkout, a Coordinator checkout and one worktree, and the command's environment."""

    def __init__(self, tmp_path: Path, monkeypatch):
        self.base = tmp_path / "repo"
        self.main = self.base / "main"
        self.coord = self.base / "Coordinator"
        self.wt = self.base / "issue-989"
        self.xdg = tmp_path / "xdg"
        self.run_ledger = tmp_path / "run-ledger.json"
        for folder in (self.main, self.coord, self.wt):
            folder.mkdir(parents=True)
        for writable in (self.main, self.coord, self.wt, self.xdg, self.run_ledger):
            assert tmp_path.resolve() in writable.resolve().parents  # M-7
        self.git = FakeGit(
            porcelain(
                (self.main, "master"),
                (self.coord, "Coordinator"),
                (self.wt, "ironbelly/issue-989"),
            )
        )
        monkeypatch.setenv("XDG_STATE_HOME", str(self.xdg))
        monkeypatch.setenv("SUPERCLAUDE_RUN_LEDGER", str(self.run_ledger))
        monkeypatch.setattr(ds, "default_git_runner", self.git)
        monkeypatch.chdir(self.main)
        self.coordinator()  # Coordinator.jsonl exists and is marked (a deleted one is missing evidence)

    @property
    def folder(self) -> Path:
        return self.wt / ".dev" / "decisions"

    @property
    def coord_folder(self) -> Path:
        return self.coord / ".dev" / "decisions"

    def ledger(self, *events: dict, name: str = "issue-989.jsonl") -> Path:
        return write_source(self.folder, name, list(events))

    def coordinator(self, *events: dict) -> Path:
        self.coord_folder.mkdir(parents=True, exist_ok=True)
        (self.coord_folder / "Coordinator.jsonl").touch()
        path = write_source(self.coord_folder, "Coordinator.jsonl", list(events))
        ds.mark_created(
            path
        )  # what the real writer does the first time it creates the file
        return path

    def never_created(self) -> None:
        """Make the Coordinator ledger a never-created one: no file, no marker, no marker folder."""
        (self.coord_folder / "Coordinator.jsonl").unlink()
        shutil.rmtree(self.xdg / "superclaude" / "decisions-created")

    def run(self, *args: str):
        return CliRunner().invoke(asks_group, ["outstanding", *args])

    @property
    def last(self) -> dv.LastShown:
        return dv.LastShown(self.coord, self.xdg)


@pytest.fixture
def cmd(tmp_path, monkeypatch) -> Cmd:
    return Cmd(tmp_path, monkeypatch)


EMPTY8 = hashlib.sha256(b"[]").hexdigest()[:8]
ONE8 = expected_fingerprint([[ASK, hash_of(1), "open", []]])[:8]


def assert_failed(result, token: str) -> None:
    """Exit 3 and exactly one line, the failure sentinel, and no other sentinel."""
    assert (result.exit_code, result.output) == (3, f"outstanding: failed {token}\n")


def test_check_d_the_five_states_print_in_order(cmd):
    first = cmd.run("--if-changed")  # empty on the first run
    assert (first.exit_code, first.output) == (0, f"outstanding: empty {EMPTY8}\n")

    cmd.ledger(ask_event(1))  # a new ask: the list, once
    second = cmd.run("--if-changed")
    lines = second.output.splitlines()
    assert second.exit_code == 0 and lines[0] == "scan: unknown"
    assert lines[1].startswith("q-000001 | issue-989 | ") and len(lines) == 2
    assert "outstanding:" not in second.output

    third = cmd.run("--if-changed")  # nothing changed: the sentinel only
    assert (third.exit_code, third.output) == (
        0,
        f"outstanding: unchanged {ONE8}\n",
    )

    cmd.coordinator(close_event("answered", ASK, "rec1"))  # the last question closed
    fourth = cmd.run("--if-changed")
    assert (fourth.exit_code, fourth.output) == (0, f"outstanding: empty {EMPTY8}\n")

    cmd.ledger(ask_event(2))  # a person asks: the list, and nothing is stored
    held = cmd.last.path.read_bytes()
    request = cmd.run()
    assert request.exit_code == 0
    assert request.output.startswith("scan: unknown\nq-000002 | issue-989 | ")
    assert cmd.last.path.read_bytes() == held
    assert cmd.last.read(NOW).fingerprint[:8] == EMPTY8  # still the empty value
    assert cmd.run("--if-changed").output.startswith("scan: unknown\nq-000002")


def test_the_second_identical_run_prints_only_the_sentinel_and_no_empty_notice(cmd):
    cmd.ledger(ask_event(1), ask_event(2))
    assert cmd.run("--if-changed").output.startswith("scan: unknown\n")
    for _ in range(2):
        again = cmd.run("--if-changed")
        assert again.exit_code == 0
        assert again.output.count("\n") == 1  # one line: no table, no list
        assert again.output.startswith("outstanding: unchanged ")
        assert "q-0000" not in again.output and "scan:" not in again.output

    cmd.coordinator(
        close_event("answered", ASK, "r1"), close_event("answered", aid(2), "r2")
    )
    assert cmd.run("--if-changed").output == f"outstanding: empty {EMPTY8}\n"
    for _ in range(
        2
    ):  # an empty list is never "No outstanding decisions." outside a request
        assert cmd.run("--if-changed").output == f"outstanding: unchanged {EMPTY8}\n"
    assert cmd.run().output == "No outstanding decisions.\n"  # the request path only


def test_a_forged_coordinator_line_in_a_worktree_file_does_not_remove_the_decision(cmd):
    """PR 1458 review: ``by: coordinator:...`` in a worker's own file closes nothing."""
    cmd.ledger(
        ask_event(1), close_event("answered", ASK, "rec1", by="coordinator:forged")
    )
    forged = cmd.run()
    assert forged.exit_code == 0 and "q-000001" in forged.output
    assert "invalid_close" in forged.output
    cmd.coordinator(close_event("answered", ASK, "rec2"))  # the owner's own answer
    assert cmd.run().output == "No outstanding decisions.\n"


def test_a_fold_that_raises_exits_3_with_the_exception_token(cmd, monkeypatch):
    cmd.ledger(ask_event(1))

    def boom(*args, **kwargs):
        raise RuntimeError("boom")

    monkeypatch.setattr(dc, "fold", boom)
    assert_failed(cmd.run("--if-changed"), "exception")
    assert not cmd.last.path.exists()  # nothing was stored


def test_a_lock_held_past_its_timeout_exits_3_with_lock_timeout(cmd, monkeypatch):
    cmd.ledger(ask_event(1))
    monkeypatch.setattr(dc, "LOCK_TIMEOUT_S", 0.2)
    with cmd.last.lock():
        assert_failed(cmd.run("--if-changed"), "lock_timeout")
    assert cmd.run("--if-changed").exit_code == 0  # free again


def test_a_deleted_coordinator_source_exits_3_with_missing_source(cmd):
    cmd.ledger(ask_event(1))
    (cmd.coord_folder / "Coordinator.jsonl").unlink()
    assert_failed(cmd.run("--if-changed"), "missing_source")
    assert not cmd.last.path.exists()
    assert_failed(cmd.run(), "missing_source")  # the request path fails alike


# ---------------------------------- a never-created Coordinator ledger (issue 1558) vs a deleted one


@pytest.mark.parametrize("args", [(), ("--if-changed",), ("--json",)])
def test_a_never_created_coordinator_ledger_reads_as_empty_and_lists_the_worker_question(
    cmd, args
):
    cmd.ledger(ask_event(1))
    cmd.never_created()
    result = cmd.run(*args)
    assert result.exit_code == 0 and "q-000001" in result.output
    assert "missing_source" not in result.output
    # a read never creates a marker, the ledger or its lock
    ledger = cmd.coord_folder / "Coordinator.jsonl"
    assert not ds.was_created(ledger) and not ledger.exists()
    assert not (cmd.xdg / "superclaude" / "decisions-created").exists()
    assert list(cmd.coord_folder.iterdir()) == []


def test_a_never_created_coordinator_ledger_with_no_question_prints_the_empty_forms(
    cmd,
):
    cmd.never_created()
    assert cmd.run().output == "No outstanding decisions.\n"
    first = cmd.run("--if-changed")
    assert (first.exit_code, first.output) == (0, f"outstanding: empty {EMPTY8}\n")
    again = cmd.run("--if-changed")
    assert again.output == f"outstanding: unchanged {EMPTY8}\n"
    assert not (cmd.xdg / "superclaude" / "decisions-created").exists()


def test_a_marked_coordinator_ledger_whose_folder_was_deleted_exits_3_with_missing_source(
    cmd,
):
    cmd.ledger(ask_event(1))
    shutil.rmtree(
        cmd.coord_folder
    )  # the file and its folder; the marker lives elsewhere
    assert ds.was_created(cmd.coord_folder / "Coordinator.jsonl")
    assert_failed(cmd.run("--if-changed"), "missing_source")
    assert not cmd.last.path.exists()
    assert_failed(cmd.run(), "missing_source")


def test_an_existing_coordinator_ledger_without_a_marker_reads_normally(cmd):
    cmd.ledger(ask_event(1))
    ledger = cmd.coord_folder / "Coordinator.jsonl"
    ds.created_marker(ledger).unlink()
    assert not ds.was_created(ledger)
    result = cmd.run("--if-changed")
    assert result.exit_code == 0 and "q-000001" in result.output
    assert not ds.was_created(ledger)  # a read never writes the marker


def test_zero_or_two_coordinator_checkouts_exit_3(cmd):
    cmd.ledger(ask_event(1))
    cmd.git.listing = porcelain((cmd.main, "master"), (cmd.wt, "ironbelly/issue-989"))
    assert_failed(cmd.run("--if-changed"), "coordinator_checkout_missing")

    second = cmd.base / "Coordinator-2"
    second.mkdir()
    cmd.git.listing = porcelain(
        (cmd.main, "master"), (cmd.coord, "Coordinator"), (second, "Coordinator")
    )
    assert_failed(cmd.run("--if-changed"), "coordinator_checkout_ambiguous")
    assert not cmd.last.path.exists()


def test_an_unreadable_worktree_list_exits_3_with_the_exception_token(cmd):
    cmd.git.listing = 1  # ``git worktree list`` fails
    assert_failed(cmd.run("--if-changed"), "exception")


def test_a_damaged_source_exits_3_and_never_advances_the_stored_fingerprint(cmd):
    cmd.ledger(ask_event(1))
    assert cmd.run("--if-changed").output.startswith("scan:")
    stored = cmd.last.path.read_bytes()

    cmd.ledger(ask_event(2))
    damage(cmd.folder / "issue-989.jsonl")
    assert_failed(cmd.run("--if-changed"), "damaged_source")
    assert cmd.last.path.read_bytes() == stored


def test_a_source_of_a_newer_format_exits_3_with_newer_version(cmd):
    cmd.ledger(ask_event(1))
    newer(cmd.folder / "issue-989.jsonl")
    assert_failed(cmd.run("--if-changed"), "newer_version")
    assert not cmd.last.path.exists()


def test_a_source_that_is_gone_while_its_mirror_exists_exits_3_with_missing_source(cmd):
    path = cmd.ledger(ask_event(1))
    cmd.coord_folder.mkdir(parents=True, exist_ok=True)
    (cmd.coord_folder / "issue-989.jsonl").write_bytes(path.read_bytes())
    path.unlink()
    assert_failed(cmd.run("--if-changed"), "missing_source")


def test_a_failed_state_write_after_the_list_was_printed_exits_3(cmd, monkeypatch):
    cmd.ledger(ask_event(1))

    def refuse(self, fingerprint_hex, now):
        raise OSError("disk full")

    monkeypatch.setattr(dv.LastShown, "write", refuse)
    result = cmd.run("--if-changed")
    lines = result.output.splitlines()
    assert result.exit_code == 3
    assert (
        lines[0] == "scan: unknown"
        and lines[-1] == "outstanding: failed state_write_failed"
    )
    assert not cmd.last.path.exists()  # so the next check shows the list again


def test_a_failed_rename_of_an_invalid_state_file_exits_3_with_state_write_failed(
    cmd, monkeypatch
):
    cmd.ledger(ask_event(1))
    cmd.last.path.parent.mkdir(parents=True)
    cmd.last.path.write_text("not json")

    def refuse(self, target):
        raise OSError("read only")

    monkeypatch.setattr(Path, "rename", refuse)
    assert_failed(cmd.run("--if-changed"), "state_write_failed")


def test_an_invalid_state_file_is_a_first_run_never_unchanged(cmd):
    cmd.ledger(ask_event(1))
    cmd.last.path.parent.mkdir(parents=True)
    cmd.last.path.write_text(
        json.dumps({"v": 9, "root": str(cmd.coord), "fingerprint": "ab" * 32})
    )
    result = cmd.run("--if-changed")
    assert result.exit_code == 0 and result.output.startswith("scan: unknown\nq-000001")
    assert len(list(cmd.last.path.parent.glob("*.invalid-*"))) == 1


# ------------------------------------------------------------------------- the request path


def test_the_request_path_prints_the_list_or_the_empty_line_and_touches_no_state(
    cmd, monkeypatch
):
    def never(*args, **kwargs):
        raise AssertionError("the request path touched the last-shown state")

    for name in ("read", "write", "store", "lock"):
        monkeypatch.setattr(dv.LastShown, name, never)

    empty = cmd.run()
    assert (empty.exit_code, empty.output) == (0, "No outstanding decisions.\n")
    cmd.ledger(ask_event(1, options=OPTIONS, question="Which branch?"))
    listed = cmd.run()
    assert listed.exit_code == 0
    assert listed.output.splitlines()[2:] == [
        "1. integration - the testing branch",
        "2. master",
    ]
    # the request path made no last-shown state folder (the marked fixture ledger makes ``cmd.xdg``)
    assert not (cmd.xdg / "superclaude" / "decisions-view").exists()


def test_a_damaged_source_on_the_request_path_prints_the_damage_line_then_the_list(cmd):
    path = cmd.ledger(ask_event(1))
    damage(path)
    result = cmd.run()
    lines = result.output.splitlines()
    assert result.exit_code == 3
    assert lines[0] == f"ledger damaged: 1 unreadable lines in {path}"
    assert lines[1] == "scan: unknown" and lines[2].startswith("q-000001 | ")
    assert not any(line.startswith("outstanding:") for line in lines)


def test_any_other_failure_on_the_request_path_prints_the_failed_line(cmd):
    cmd.ledger(ask_event(1))
    newer(cmd.folder / "issue-989.jsonl")
    assert_failed(cmd.run(), "newer_version")


def test_json_prints_the_read_model_and_all_and_with_decide_widen_it(cmd):
    cmd.ledger(ask_event(1), ask_event(2), decided(2, "quick"))
    cmd.coordinator(close_event("answered", ASK, "rec1"))
    plain = json.loads(cmd.run("--json").output)
    assert plain["schema"] == "decisions-view/1" and plain["complete"] is True
    [open_item] = plain["items"]
    assert open_item["ask_id"] == aid(2) and open_item["decided"] == []

    full = json.loads(cmd.run("--json", "--all", "--with-decide").output)
    by_id = {i["ask_id"]: i for i in full["items"]}
    assert {a: i["status"] for a, i in by_id.items()} == {
        ASK: "answered",
        aid(2): "open",
    }
    assert [d["pipeline"] for d in by_id[aid(2)]["decided"]] == ["quick"]
    sources = {s["name"]: s for s in full["sources"]}
    assert sources["issue-989.jsonl"]["read_from"] == "source"
    assert sources["issue-989.jsonl"]["path"] == str(cmd.folder / "issue-989.jsonl")
    assert not cmd.last.path.exists()


def test_json_of_a_damaged_ledger_is_still_the_model_and_exits_3(cmd):
    damage(cmd.ledger(ask_event(1)))
    result = cmd.run("--json")
    assert result.exit_code == 3
    view = json.loads(result.output)
    assert view["complete"] is False and view["problems"]


def test_if_changed_takes_no_other_option(cmd):
    for other in ("--json", "--all", "--with-decide"):
        result = cmd.run("--if-changed", other)
        assert result.exit_code == 2 and "outstanding:" not in result.output


# ---------------------------------------------------- what is read: mirrors, retired, scan time


def test_a_mirror_of_a_registered_source_is_not_read_twice(cmd):
    path = cmd.ledger(ask_event(1, question="Once?"))
    cmd.coord_folder.mkdir(parents=True, exist_ok=True)
    (cmd.coord_folder / "issue-989.jsonl").write_bytes(path.read_bytes())

    view = json.loads(cmd.run("--json").output)
    assert [s["name"] for s in view["sources"]] == [  # no second entry for the mirror
        "Coordinator.jsonl",
        "issue-989.jsonl",
        "main.jsonl",
    ]
    assert [i["question"] for i in view["items"]] == ["Once?"]


def test_a_source_that_cannot_be_opened_is_read_from_its_mirror(cmd):
    path = cmd.ledger(ask_event(1, question="From the mirror?"))
    cmd.coord_folder.mkdir(parents=True, exist_ok=True)
    mirror = cmd.coord_folder / "issue-989.jsonl"
    mirror.write_bytes(path.read_bytes())
    path.unlink()
    path.mkdir()  # a folder where the file was: not readable, not absent

    result = cmd.run("--json")
    view = json.loads(result.output)
    assert result.exit_code == 0 and view["complete"] is True
    [source] = [s for s in view["sources"] if s["name"] == "issue-989.jsonl"]
    assert (source["read_from"], source["path"], source["status"]) == (
        "mirror",
        str(mirror),
        "ok",
    )
    assert [i["question"] for i in view["items"]] == ["From the mirror?"]


def test_a_mirror_without_a_registered_source_is_a_retired_source_read_as_history(cmd):
    cmd.coord_folder.mkdir(parents=True, exist_ok=True)
    retired_file = write_source(
        cmd.coord_folder,
        "issue-7.jsonl",
        [ask_event(2, question="Left open?"), ask_event(3, question="Also open?")],
    )
    cmd.coordinator(retired(2, source="issue-7.jsonl"))

    result = cmd.run()
    lines = result.output.splitlines()
    assert result.exit_code == 0
    assert lines[1].startswith("q-000003 | ") and "Also open?" in lines[1]
    assert lines[-1] == "1 open questions from retired worktrees"
    assert "Left open?" not in result.output  # one counted line, not a row
    view = json.loads(cmd.run("--json").output)
    [source] = [s for s in view["sources"] if s["name"] == "issue-7.jsonl"]
    assert (source["read_from"], source["path"]) == ("mirror", str(retired_file))
    # a retire is not an answer: both asks stay open and in the fingerprint
    assert len([i for i in view["items"] if i["status"] == "open"]) == 2


def test_a_diverged_copy_of_a_mirror_is_not_read(cmd):
    cmd.coord_folder.mkdir(parents=True, exist_ok=True)
    stale = write_source(
        cmd.coord_folder, "issue-7.diverged-20261218T090000Z.jsonl", []
    )
    stale.write_bytes(
        b"{this is not json\n"
    )  # the pre-repair bytes: damage kept as evidence
    assert cmd.run("--if-changed").output == f"outstanding: empty {EMPTY8}\n"


def test_the_scan_line_carries_the_last_complete_scan_and_the_cursor_behind_label(cmd):
    cmd.run_ledger.write_text(
        json.dumps(
            {
                "version": 1,
                "generated_at": "2026-12-18T09:00:00Z",
                "runs": [],
                "last_scan_at": "2026-12-18T09:55:00Z",
            }
        )
    )
    cmd.ledger(ask_event(1))
    assert cmd.run().output.splitlines()[0] == "scan: 2026-12-18T09:55:00Z"

    key = root_key(cmd.coord)
    record = engine_state.ModuleState(
        module_id="asks",
        root_key=key,
        attempt_id="a1",
        started_at="2026-12-18T09:50:00Z",
        cycle_started_at="2026-12-18T09:50:00Z",
        status="degraded",
        finished_at="2026-12-18T09:51:00Z",
        failure_count=1,
        reason_code="cursor_behind",
    )
    engine_state.write_module_state(
        engine_state.module_state_path(key, "asks", cmd.xdg), record
    )
    behind = cmd.run("--if-changed")
    assert behind.output.splitlines()[0] == "scan: 2026-12-18T09:55:00Z cursor_behind"
    # a label is printed and never fingerprinted
    assert cmd.run("--if-changed").output == f"outstanding: unchanged {ONE8}\n"
    assert json.loads(cmd.run("--json").output)["complete"] is False


# ----------------------------------------------------------------- a signal prints no sentinel

HOLD = r"""
import sys, time
from pathlib import Path
from superclaude.cli.asks import decision_store, decision_view
from superclaude.cli.main import main

ready, listing, origin = sys.argv[1:4]


def git(argv):
    if argv[2:] == ["worktree", "list", "--porcelain"]:
        return 0, listing
    return 0, origin


def hold(self, now):  # inside the last-shown lock, before anything is printed
    Path(ready).write_text("ready")
    time.sleep(60)


decision_store.default_git_runner = git
decision_view.LastShown.read = hold
main(args=["asks", "outstanding", "--if-changed"])
"""


def test_a_process_killed_by_a_signal_prints_no_sentinel(cmd, tmp_path):
    cmd.ledger(ask_event(1))
    ready = tmp_path / "ready"
    env = {
        **os.environ,
        "XDG_STATE_HOME": str(cmd.xdg),
        "SUPERCLAUDE_RUN_LEDGER": str(cmd.run_ledger),
    }
    proc = subprocess.Popen(
        [sys.executable, "-I", "-c", HOLD, str(ready), cmd.git.listing, ORIGIN],
        cwd=cmd.main,
        env=env,
        stdout=subprocess.PIPE,
        stderr=subprocess.PIPE,
        text=True,
    )
    try:
        deadline = time.monotonic() + 60
        while not ready.exists():  # the process now holds the last-shown lock
            assert proc.poll() is None, proc.communicate()
            assert time.monotonic() < deadline, "the command never reached the lock"
            time.sleep(0.05)
        proc.send_signal(signal.SIGTERM)
        out, err = proc.communicate(timeout=30)
    finally:
        if proc.poll() is None:
            proc.kill()
            proc.communicate()
    assert proc.returncode == -signal.SIGTERM  # killed by the signal, not by an exit
    assert "outstanding:" not in out + err and out == ""
    assert not cmd.last.path.exists()  # nothing was stored
    with cmd.last.lock(timeout=1):  # the dead process released the lock
        pass
