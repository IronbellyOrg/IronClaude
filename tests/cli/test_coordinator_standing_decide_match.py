"""Task 3 of issue 1399: the matching rule and the identity check."""

from __future__ import annotations

from pathlib import Path

import pytest

from superclaude.cli.coord_standing import decide
from superclaude.cli.coord_standing.evidence import TabRecord, Terminal

COORD = "/home/coder/workspaces/worktrees/IronClaude/Coordinator"
OTHER_FOLDER = "/home/coder/workspaces/worktrees/IronClaude/issue-12"
WID = f"repo1::{COORD}"


def term(handle="term_a", title="COORD-IronClaude", **kw) -> Terminal:
    base = dict(
        handle=handle,
        title=title,
        connected=True,
        agent_identity="claude",
        worktree_id=WID,
        worktree_path=COORD,
    )
    base.update(kw)
    return Terminal(**base)


def rec(session, handle, folder=COORD) -> TabRecord:
    return TabRecord(Path("x"), session, folder, handle)


@pytest.mark.parametrize(
    "title",
    [
        "COORD-IronClaude",
        "COORD-Ironclaude-2",
        "COORD-IRONCLAUDE",
        "COORD-IronClaude-17",
    ],
)
def test_titles_that_match(title):
    assert decide.identity_ok(title, "IronClaude") is True


@pytest.mark.parametrize(
    "title",
    [
        "COORD-IronClaude-tools",
        "COORD-IronClaudeX",
        "COORD-IronClaude-",
        "COORD-IronClaude-2x",
        "xCOORD-IronClaude",
        "coord-IronClaude",
        "COORD-IronClaude 2",
        "claim issue-1399",
        "ironclaude-ask-net automation",
        "",
        None,
    ],
)
def test_titles_that_do_not_match(title):
    assert decide.identity_ok(title, "IronClaude") is False


def test_the_repo_name_is_escaped():
    assert decide.identity_ok("COORD-a.b", "a.b") is True
    assert decide.identity_ok("COORD-axb", "a.b") is False


def test_a_matched_terminal_takes_its_session_from_the_tab_record():
    records = [rec("sess-1", "term_a"), rec("sess-2", "term_b")]
    assert decide.match_terminal(term("term_a"), records, COORD) == ("sess-1", False)
    assert decide.match_terminal(term("term_b"), records, COORD) == ("sess-2", False)


def test_a_handle_in_a_record_for_another_folder_is_unmatched():
    records = [rec("sess-1", "term_a", folder=OTHER_FOLDER)]
    assert decide.match_terminal(term("term_a"), records, COORD) == (None, False)


def test_a_terminal_with_no_record_is_unmatched():
    assert decide.match_terminal(term("term_z"), [rec("s", "term_a")], COORD) == (
        None,
        False,
    )


def test_a_record_with_no_handle_line_matches_nothing():
    assert decide.match_terminal(term("term_a"), [rec("s", None)], COORD) == (
        None,
        False,
    )


def test_a_terminal_with_no_handle_is_unmatched_and_flagged():
    got = decide.match_terminal(term(handle=None), [rec("s", None)], COORD)
    assert got == (None, True)


def test_two_records_naming_different_sessions_for_one_handle_are_unmatched():
    records = [rec("s1", "term_a"), rec("s2", "term_a")]
    assert decide.match_terminal(term("term_a"), records, COORD) == (None, False)
    same = [rec("s1", "term_a"), rec("s1", "term_a")]
    assert decide.match_terminal(term("term_a"), same, COORD) == ("s1", False)


def test_the_row_worktree_path_is_used_when_no_path_is_given():
    records = [rec("s1", "term_a")]
    assert decide.match_terminal(term("term_a"), records, None) == ("s1", False)
    assert decide.match_terminal(term("term_a", worktree_path=None), records, None) == (
        None,
        False,
    )


def test_connected_claude_terminals_of_the_worktree_only():
    rows = [
        term("a"),
        term("b", connected=False),
        term("c", agent_identity=None),
        term("d", agent_identity="codex"),
        term("e", worktree_id="repo1::/other"),
        term("f"),
    ]
    assert [t.handle for t in decide.connected_claude_terminals(rows, WID)] == [
        "a",
        "f",
    ]
    assert decide.connected_claude_terminals(rows, None) == []


def test_full_list_with_every_title_gives_the_expected_row_results():
    rows = [
        term("t1", "COORD-IronClaude"),
        term("t2", "COORD-Ironclaude-2"),
        term("t3", "COORD-IronClaude-tools"),
        term("t4", "COORD-IronClaudeX"),
        term("t5", "claim issue-1399"),
        term("t6", "ironclaude-ask-net automation"),
        term(
            "t7",
            "COORD-IronClaude",
        ),
        term(None, "COORD-IronClaude"),
    ]
    records = [rec(f"sess-{i}", f"t{i}") for i in range(1, 7)]  # t7 has no record
    got = decide.classify(rows, records, "IronClaude", COORD)
    assert [
        (c.terminal.handle, c.session_id, c.matched, c.no_handle, c.identity)
        for c in got
    ] == [
        ("t1", "sess-1", True, False, True),
        ("t2", "sess-2", True, False, True),
        ("t3", "sess-3", True, False, False),
        ("t4", "sess-4", True, False, False),
        ("t5", "sess-5", True, False, False),
        ("t6", "sess-6", True, False, False),
        ("t7", None, False, False, True),
        (None, None, False, True, True),
    ]


def test_an_unmatched_terminal_is_never_the_standing_session():
    got = decide.classify([term("t9")], [rec("s", "t1")], "IronClaude", COORD)
    assert [c.matched for c in got] == [False]
    assert all(c.session_id is None for c in got if not c.matched)


def test_the_functions_write_nothing(tmp_path, monkeypatch):
    monkeypatch.chdir(tmp_path)
    decide.classify([term("t1")], [rec("s", "t1")], "IronClaude", COORD)
    decide.identity_ok("COORD-IronClaude", "IronClaude")
    assert list(tmp_path.iterdir()) == []
