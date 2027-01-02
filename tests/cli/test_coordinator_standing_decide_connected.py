"""Task 4 of issue 1399: the answer when a coordinator terminal is connected."""

from __future__ import annotations

import json
import os
from datetime import datetime, timezone
from pathlib import Path

import pytest

from superclaude.cli.coord_standing import decide, store

REPO = "IronClaude"
COORD = "/home/coder/workspaces/worktrees/IronClaude/Coordinator"
WID = f"repo1::{COORD}"
FOLDER = "-home-coder-workspaces-worktrees-IronClaude-Coordinator"
NOW = datetime(2026, 12, 15, 12, 0, 0, tzinfo=timezone.utc)


class Lab:
    """Files for one ``gather`` call: terminal list, tab records, saved conversations, state folder."""

    def __init__(self, root: Path):
        self.root = root
        self.tabs = root / "tabs"
        self.projects = root / "projects"
        self.state = root / "state"
        self.terminals_file = root / "terminals.json"
        for p in (self.tabs, self.projects / FOLDER, self.state):
            p.mkdir(parents=True)
        self.rows: list[dict] = []
        self.write_terminals()

    def terminal(self, handle, title="COORD-IronClaude", **kw):
        row = {
            "handle": handle,
            "title": title,
            "connected": True,
            "agentIdentity": "claude",
            "worktreeId": WID,
            "worktreePath": COORD,
        }
        row.update(kw)
        self.rows.append({k: v for k, v in row.items() if v is not ...})
        self.write_terminals()
        return handle

    def write_terminals(self):
        self.terminals_file.write_text(
            json.dumps({"ok": True, "result": {"terminals": self.rows}})
        )

    def tab(self, session, handle, folder=COORD):
        (self.tabs / f"pane-{session}").write_text(f"{session}\n{folder}\n{handle}\n")

    def conversation(self, session, mtime=1_700_000_000):
        f = self.projects / FOLDER / f"{session}.jsonl"
        f.write_text("{}\n")
        os.utime(f, (mtime, mtime))

    def record(self, session):
        return store.write_record(REPO, session, "person", self.state, NOW)

    def snapshot(self):
        return sorted(
            (str(p.relative_to(self.root)), p.read_bytes() if p.is_file() else b"")
            for p in self.root.rglob("*")
        )

    def run(self, **kw):
        got = decide.gather(
            REPO,
            worktree_path=COORD,
            worktree_id=WID,
            terminals_json=self.terminals_file,
            state_dir=self.state,
            tab_records_dir=self.tabs,
            projects_dir=self.projects,
            **kw,
        )
        if isinstance(got, decide.Answer):
            return got
        assert got.connected, "these tests are for the connected case"
        return decide.answer_connected(got, NOW)


@pytest.fixture
def lab(tmp_path):
    return Lab(tmp_path)


def standing(lab, session="sess-standing", handle="term_s"):
    lab.terminal(handle)
    lab.tab(session, handle)
    lab.record(session)
    return session, handle


def test_a_matched_terminal_with_the_records_session_is_keep(lab):
    session, _ = standing(lab)
    got = lab.run()
    assert (got.answer, got.reason, got.session, got.extras) == (
        "keep",
        "standing-connected",
        session,
        (),
    )


def test_the_standing_session_plus_two_other_terminals_lists_them_as_extras(lab):
    standing(lab)
    lab.terminal("term_x", title="claim issue-9")
    lab.tab("sess-x", "term_x")
    lab.terminal(
        "term_y", title="COORD-IronClaude-2"
    )  # no tab record: still listed, never closed
    got = lab.run()
    assert got.answer == "keep" and got.reason == "standing-connected"
    assert got.extras == ("term_x", "term_y")


def test_a_launched_session_is_kept_and_recorded_even_with_saved_evidence(lab):
    lab.terminal("term_n")
    lab.tab("sess-new", "term_n")  # its own tab record
    lab.conversation("sess-new")  # and its own saved conversation
    first = lab.run()
    assert (first.answer, first.reason, first.session) == (
        "keep",
        "first-seen-recorded",
        "sess-new",
    )
    assert store.read_record(REPO, lab.state)["session_id"] == "sess-new"
    second = lab.run()
    assert (second.answer, second.reason, second.session) == (
        "keep",
        "standing-connected",
        "sess-new",
    )


def test_saved_evidence_never_overrides_a_connected_terminal(lab):
    lab.terminal("term_n")
    lab.tab("sess-new", "term_n")
    bare = lab.run()
    for i in range(30):  # the 2026-12-13 pile: many old tab records and conversations
        lab.tab(f"old-{i}", f"term_old{i}")
        lab.conversation(f"old-{i}", 1_600_000_000 + i)
    (lab.state / f"standing-{REPO}.record.json").unlink()
    crowded = lab.run()
    assert (
        (bare.answer, bare.reason)
        == (crowded.answer, crowded.reason)
        == ("keep", "first-seen-recorded")
    )


def test_a_different_session_id_and_no_terminal_with_the_record_id_is_wait(lab):
    lab.terminal("term_a")
    lab.tab("sess-after-clear", "term_a")
    lab.record("sess-recorded")
    got = lab.run()
    assert (got.answer, got.reason) == ("wait", "session-id-changed")


def test_an_extra_matched_tab_on_another_session_stays_keep(lab):
    standing(lab)
    lab.terminal("term_b")
    lab.tab("sess-b", "term_b")
    got = lab.run()
    assert (got.answer, got.reason, got.extras) == (
        "keep",
        "standing-connected",
        ("term_b",),
    )


def test_a_terminal_with_no_tab_record_is_unknown_without_a_record_and_wait_with_one(
    lab,
):
    lab.terminal("term_u")
    assert (lab.run().answer, lab.run().reason) == (
        "unknown",
        "no-match-for-connected-terminal",
    )
    lab.record("sess-recorded")
    got = lab.run()
    assert (got.answer, got.reason) == ("wait", "unmatched-terminals")


@pytest.mark.parametrize(
    "title",
    [
        "claim issue-1399",
        "ironclaude-ask-net automation",
        "COORD-IronClaude-tools",
        "COORD-IronClaudeX",
        "COORD-IronClaude-tools · Claude Code",
        "COORD-IronClaude · Codex",
        "COORD-IronClaude · Claude Code · Claude Code",
        "COORD-IronClaude · Claude Code ",
        "COORD-IronClaude - Claude Code",
    ],
)
def test_a_first_seen_terminal_failing_the_identity_check_is_ambiguous(lab, title):
    lab.terminal("term_a", title=title)
    lab.tab("sess-a", "term_a")
    lab.conversation("sess-a", 1_700_000_100)
    got = lab.run()
    assert (got.answer, got.reason) == ("ambiguous", "identity-check-failed")
    assert got.candidates == (
        {
            "session_id": "sess-a",
            "last_activity": "2023-11-14T22:15:00Z",
            "label": title,
        },
    )
    assert not (lab.state / f"standing-{REPO}.record.json").exists()


@pytest.mark.parametrize(
    "title",
    # The form Orca reports for a Claude terminal: the session name, then " · Claude Code".
    ["COORD-IronClaude · Claude Code", "COORD-Ironclaude-2 · Claude Code"],
)
def test_a_first_seen_terminal_with_orcas_title_ending_is_keep(lab, title):
    lab.terminal("term_a", title=title)
    lab.tab("sess-a", "term_a")
    got = lab.run()
    assert (got.answer, got.reason, got.session) == (
        "keep",
        "first-seen-recorded",
        "sess-a",
    )


def test_two_matched_terminals_and_no_record_are_ambiguous_newest_first(lab):
    for sid, handle, when in (
        ("old", "term_1", 1_700_000_000),
        ("new", "term_2", 1_700_009_999),
    ):
        lab.terminal(handle)
        lab.tab(sid, handle)
        lab.conversation(sid, when)
    lab.terminal("term_3")
    lab.tab("nodate", "term_3")  # no saved conversation: time unknown, listed last
    got = lab.run()
    assert (got.answer, got.reason) == ("ambiguous", "several-connected-terminals")
    assert [c["session_id"] for c in got.candidates] == ["new", "old", "nodate"]
    assert got.candidates[2]["last_activity"] is None


@pytest.mark.parametrize(
    "setup, expected",
    [
        # (matched passing, unmatched) -> unknown before anything else
        (
            lambda lab: (lab.terminal("t1"), lab.tab("s1", "t1"), lab.terminal("t2")),
            ("unknown", "no-match-for-connected-terminal"),
        ),
        # (matched failing identity, unmatched) -> still unknown
        (
            lambda lab: (
                lab.terminal("t1", title="claim"),
                lab.tab("s1", "t1"),
                lab.terminal("t2"),
            ),
            ("unknown", "no-match-for-connected-terminal"),
        ),
        # two matched, one unmatched -> unknown, not ambiguous
        (
            lambda lab: (
                lab.terminal("t1"),
                lab.tab("s1", "t1"),
                lab.terminal("t2"),
                lab.tab("s2", "t2"),
                lab.terminal("t3"),
            ),
            ("unknown", "no-match-for-connected-terminal"),
        ),
        # two matched -> ambiguous
        (
            lambda lab: (
                lab.terminal("t1"),
                lab.tab("s1", "t1"),
                lab.terminal("t2"),
                lab.tab("s2", "t2"),
            ),
            ("ambiguous", "several-connected-terminals"),
        ),
        # one matched failing identity -> ambiguous
        (
            lambda lab: (lab.terminal("t1", title="claim"), lab.tab("s1", "t1")),
            ("ambiguous", "identity-check-failed"),
        ),
        # one matched passing -> keep
        (
            lambda lab: (lab.terminal("t1"), lab.tab("s1", "t1")),
            ("keep", "first-seen-recorded"),
        ),
    ],
)
def test_the_no_record_order_is_unknown_then_several_then_identity_then_keep(
    lab, setup, expected
):
    setup(lab)
    got = lab.run()
    assert (got.answer, got.reason) == expected


def test_a_terminal_whose_tab_record_is_for_another_folder_is_unmatched(lab):
    lab.terminal("term_a")
    lab.tab(
        "sess-a", "term_a", folder="/home/coder/workspaces/worktrees/IronClaude/issue-5"
    )
    assert lab.run().answer == "unknown"


def test_a_terminal_row_with_no_handle_is_unknown(lab):
    lab.rows.append(
        {
            "title": "COORD-IronClaude",
            "connected": True,
            "agentIdentity": "claude",
            "worktreeId": WID,
        }
    )
    lab.write_terminals()
    got = lab.run()
    assert (got.answer, got.reason) == ("unknown", "unreadable-input")


def _break_terminal_list(lab):
    lab.terminals_file.write_text("{not json")


def _break_record(lab):
    (lab.state / f"standing-{REPO}.record.json").write_text("corrupt")


def _break_tab_folder(lab):
    for p in lab.tabs.iterdir():
        p.unlink()
    lab.tabs.rmdir()
    lab.tabs.write_text("a file, not a folder")  # the tab folder cannot be listed


@pytest.mark.parametrize(
    "breaker", [_break_terminal_list, _break_record, _break_tab_folder]
)
def test_unreadable_inputs_are_unknown_and_nothing_is_written(lab, breaker):
    standing(lab)
    lab.conversation("sess-standing")
    breaker(lab)
    before = lab.snapshot()
    got = lab.run()
    assert (got.answer, got.reason) == ("unknown", "unreadable-input")
    assert lab.snapshot() == before


def test_the_only_file_the_function_writes_is_the_first_seen_record(lab):
    lab.terminal("term_n")
    lab.tab("sess-new", "term_n")
    lab.conversation("sess-new")
    before = dict(lab.snapshot())
    got = lab.run()
    after = dict(lab.snapshot())
    assert got.answer == "keep"
    changed = {p for p in after if before.get(p) != after[p]}
    assert changed == {f"state/standing-{REPO}.record.json"}


def test_a_connected_standing_session_is_not_made_unknown_by_unreadable_saved_evidence(
    lab,
):
    standing(lab)
    (lab.root / "projects").rename(lab.root / "projects-gone")
    (lab.root / "projects").write_text("not a folder")
    assert lab.run().answer == "keep"


def test_a_state_path_that_is_a_file_reads_as_unknown(lab):
    lab.terminal("term_n")
    lab.tab("sess-new", "term_n")
    lab.state.rmdir()
    lab.state.write_text("a file where the state folder should be")
    assert lab.run().answer == "unknown"


def test_write_failure_is_a_write_error_not_an_answer(lab, tmp_path):
    lab.terminal("term_n")
    lab.tab("sess-new", "term_n")
    ev = decide.gather(
        REPO,
        worktree_path=COORD,
        worktree_id=WID,
        terminals_json=lab.terminals_file,
        state_dir=lab.state,
        tab_records_dir=lab.tabs,
        projects_dir=lab.projects,
    )
    blocker = tmp_path / "blocker"
    blocker.write_text("x")
    broken = decide.Evidence(**{**ev.__dict__, "state_dir": blocker / "sub"})
    with pytest.raises(store.StandingWriteError):
        decide.answer_connected(broken, NOW)


def _forked(lab, session, parent, mtime=1_700_000_100, line=None):
    lab.conversation(session)
    f = lab.projects / FOLDER / f"{session}.jsonl"
    f.write_text(line or json.dumps({"forkedFrom": {"sessionId": parent}}) + "\n")
    os.utime(f, (mtime, mtime))


def _fork_lab(lab, title="COORD-IronClaude \u00b7 Claude Code", **kw):
    lab.record("old")
    lab.conversation("old")
    lab.terminal("term_new", title=title)
    lab.tab("new", "term_new")
    _forked(lab, "new", "old", **kw)


def test_record_moves_to_a_fork_of_the_recorded_session(lab):
    _fork_lab(lab)
    got = lab.run()
    assert (got.answer, got.reason, got.session) == (
        "keep",
        "standing-connected",
        "new",
    )
    record = store.read_record(REPO, lab.state)
    assert (record["session_id"], record["started_by"]) == ("new", "fork")


@pytest.mark.parametrize(
    "kw",
    [
        {"title": "COORD-IronClaude (fork)"},
        {"mtime": 1_600_000_000},
        {"line": json.dumps({"text": '"forkedFrom":{"sessionId":"old"}'}) + "\n"},
        {"line": json.dumps({"forkedFrom": {"sessionId": "other"}}) + "\n"},
    ],
    ids=["fork-title", "older-fork", "quoted-in-text", "other-parent"],
)
def test_record_stays_when_the_fork_does_not_qualify(lab, kw):
    _fork_lab(lab, **kw)
    got = lab.run()
    assert (got.answer, got.reason) == ("wait", "session-id-changed")
    assert store.read_record(REPO, lab.state)["session_id"] == "old"


@pytest.mark.parametrize("second", ["another-fork", "unmatched"])
def test_record_stays_with_a_second_candidate_or_unknown_tab(lab, second):
    _fork_lab(lab)
    lab.terminal("term_two")
    if second == "another-fork":
        lab.tab("two", "term_two")
        _forked(lab, "two", "old")
    assert lab.run().answer == "wait"
    assert store.read_record(REPO, lab.state)["session_id"] == "old"
