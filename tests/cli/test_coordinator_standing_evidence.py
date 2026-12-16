"""Task 2 of issue 1399: the read-only evidence readers."""

from __future__ import annotations

import json
import os
from datetime import datetime, timezone
from pathlib import Path

import pytest

from superclaude.cli.coord_standing import evidence
from superclaude.cli.coord_standing.store import StandingStateError

COORD = "/home/coder/workspaces/worktrees/IronClaude/Coordinator"
OTHER = "/home/coder/workspaces/worktrees/IronClaude/issue-12"
TOOLS_COORD = "/home/coder/workspaces/worktrees/IronClaudeTools/Coordinator"
COORD_FOLDER = "-home-coder-workspaces-worktrees-IronClaude-Coordinator"
needs_user = pytest.mark.skipif(os.geteuid() == 0, reason="root ignores file modes")


def tree_state(root: Path):
    return sorted(
        (
            str(p.relative_to(root)),
            p.stat().st_mtime_ns,
            p.read_bytes() if p.is_file() else b"",
        )
        for p in root.rglob("*")
    )


@pytest.fixture
def tabs(tmp_path):
    folder = tmp_path / "orca-tabs"
    folder.mkdir()
    for i in range(
        30
    ):  # the real 2026-12-13 shape: 30 records for the Coordinator folder
        (folder / f"pane{i}+tab{i}").write_text(
            f"sess-{i:02d}\n{COORD}\nterm_c{i:02d}\n"
        )
    (folder / "other+tab").write_text(f"sess-other\n{OTHER}\nterm_other\n")
    (folder / "tools+tab").write_text(f"sess-tools\n{TOOLS_COORD}\nterm_tools\n")
    (folder / ".pruned").write_text("")
    return folder


@pytest.fixture
def projects(tmp_path):
    base = tmp_path / "projects"
    for name, files in {
        COORD_FOLDER: {"old": 1_000_000, "new": 2_000_000},
        "-home-coder-workspaces-worktrees-IronClaudeTools-Coordinator": {
            "tools": 1_500_000
        },
        "-home-coder-workspaces-worktrees-IronClaude-one-coordinator-per-project": {
            "x": 1_700_000
        },
        "-home-coder-workspaces-worktrees-IronClaude-issue-12": {"y": 1_800_000},
    }.items():
        (base / name).mkdir(parents=True)
        for sid, mtime in files.items():
            f = base / name / f"{sid}.jsonl"
            f.write_text("{}\n")
            os.utime(f, (mtime, mtime))
        (base / name / "notes.txt").write_text("not a conversation")
    return base


def write_reply(path: Path, payload) -> Path:
    path.write_text(json.dumps(payload))
    return path


def term(handle="term_a", **kw):
    row = {
        "handle": handle,
        "title": "COORD-IronClaude",
        "connected": True,
        "agentIdentity": "claude",
        "worktreeId": f"repo1::{COORD}",
        "worktreePath": COORD,
    }
    row.update(kw)
    return {k: v for k, v in row.items() if v is not ...}


# --- tab records -------------------------------------------------------------------------------


def test_tab_records_read_all_three_lines_and_skip_dot_files(tabs):
    records = evidence.read_tab_records(tabs)
    assert len(records) == 32
    first = next(r for r in records if r.session_id == "sess-00")
    assert (first.folder, first.handle) == (COORD, "term_c00")


def test_tab_records_for_the_folder_by_path_and_by_repo_name(tabs):
    records = evidence.read_tab_records(tabs)
    by_path = evidence.tab_records_for_folder(records, "IronClaude", COORD)
    by_name = evidence.tab_records_for_folder(records, "IronClaude", None)
    assert len(by_path) == len(by_name) == 30
    assert {r.session_id for r in by_name} == {f"sess-{i:02d}" for i in range(30)}


def test_planting_under_a_longer_repo_name_does_not_match(tabs):
    records = evidence.read_tab_records(tabs)
    names = evidence.tab_records_for_folder(records, "IronClaude", None)
    assert all("Tools" not in r.folder for r in names)
    tools = evidence.tab_records_for_folder(records, "IronClaudeTools", None)
    assert [r.session_id for r in tools] == ["sess-tools"]


def test_a_missing_tab_folder_is_empty_and_a_short_record_is_skipped(tmp_path):
    assert evidence.read_tab_records(tmp_path / "nope") == []
    folder = tmp_path / "t"
    folder.mkdir()
    (folder / "a").write_text("only-one-line\n")
    (folder / "b").write_text(f"s2\n{COORD}\n")
    got = evidence.read_tab_records(folder)
    assert [(r.session_id, r.handle) for r in got] == [("s2", None)]


@needs_user
def test_an_unreadable_tab_folder_or_file_raises(tabs):
    victim = next(p for p in tabs.iterdir() if p.name == "other+tab")
    victim.chmod(0)
    try:
        with pytest.raises(StandingStateError):
            evidence.read_tab_records(tabs)
    finally:
        victim.chmod(0o600)
    tabs.chmod(0)
    try:
        with pytest.raises(StandingStateError):
            evidence.read_tab_records(tabs)
    finally:
        tabs.chmod(0o700)


def test_a_binary_tab_record_raises(tmp_path):
    (tmp_path / "x").write_bytes(b"\xff\xfe\x00")
    with pytest.raises(StandingStateError):
        evidence.read_tab_records(tmp_path)


# --- saved conversations -----------------------------------------------------------------------


def test_conversations_by_path_newest_first(projects):
    found = evidence.read_conversations(projects, "IronClaude", COORD)
    assert [c.session_id for c in found] == ["new", "old"]
    assert found[0].last_activity == datetime.fromtimestamp(2_000_000, tz=timezone.utc)
    assert {c.project_folder for c in found} == {COORD_FOLDER}


def test_conversations_by_repo_name_do_not_match_other_folders(projects):
    found = evidence.read_conversations(projects, "IronClaude", None)
    assert [c.session_id for c in found] == [
        "new",
        "old",
    ]  # not tools, not one-coordinator-per-project
    tools = evidence.read_conversations(projects, "IronClaudeTools", None)
    assert [c.session_id for c in tools] == ["tools"]


def test_a_dotted_worktree_path_matches_the_folder_claude_makes(tmp_path):
    base = tmp_path / "p"
    (base / "-home-x--dev-Repo-Coordinator").mkdir(parents=True)
    (base / "-home-x--dev-Repo-Coordinator" / "s.jsonl").write_text("{}")
    found = evidence.read_conversations(base, "Repo", "/home/x/.dev/Repo/Coordinator")
    assert [c.session_id for c in found] == ["s"]


def test_missing_projects_folder_is_empty_and_unreadable_one_raises(tmp_path):
    assert evidence.read_conversations(tmp_path / "nope", "IronClaude") == []
    if os.geteuid() != 0:
        base = tmp_path / "p"
        base.mkdir()
        base.chmod(0)
        try:
            with pytest.raises(StandingStateError):
                evidence.read_conversations(base, "IronClaude")
        finally:
            base.chmod(0o700)


# --- Orca reply files --------------------------------------------------------------------------


def test_terminal_list_with_connected_disconnected_and_non_claude(tmp_path):
    reply = write_reply(
        tmp_path / "t.json",
        {
            "ok": True,
            "result": {
                "terminals": [
                    term("term_a"),
                    term("term_b", connected=False),
                    term("term_c", agentIdentity=None, title="zsh"),
                ]
            },
        },
    )
    got = evidence.read_terminals(reply)
    assert [t.handle for t in got.terminals] == ["term_a", "term_b", "term_c"]
    assert [t.connected for t in got.terminals] == [True, False, True]
    assert [t.agent_identity for t in got.terminals] == ["claude", "claude", None]
    assert got.terminals[0].worktree_id == f"repo1::{COORD}"
    assert got.terminals[0].title == "COORD-IronClaude"
    assert got.missing_handle == ()


def test_a_terminal_row_without_handle_is_reported_not_raised(tmp_path):
    reply = write_reply(
        tmp_path / "t.json",
        {"ok": True, "result": {"terminals": [term("term_a"), term(handle=...)]}},
    )
    got = evidence.read_terminals(reply)
    assert got.terminals[1].handle is None
    assert got.missing_handle == (1,)


@pytest.mark.parametrize(
    "payload",
    [
        "not json at all",
        [],
        {"ok": False, "result": {"terminals": []}},
        {"ok": True},
        {"ok": True, "result": {"terminals": "x"}},
        {"ok": True, "result": {"terminals": [1]}},
        {"ok": True, "result": {"terminals": [], "truncated": True}},
    ],
)
def test_an_unparseable_terminal_list_raises(tmp_path, payload):
    path = tmp_path / "t.json"
    path.write_text(payload if isinstance(payload, str) else json.dumps(payload))
    with pytest.raises(StandingStateError):
        evidence.read_terminals(path)


def test_a_missing_terminal_file_raises(tmp_path):
    with pytest.raises(StandingStateError):
        evidence.read_terminals(tmp_path / "absent.json")


def worktree_reply(tmp_path, *rows):
    return write_reply(
        tmp_path / "w.json", {"ok": True, "result": {"worktrees": list(rows)}}
    )


def test_a_truncated_worktree_list_raises_instead_of_proving_absence(tmp_path):
    # Issue 1399, Codex finding on PR 1410: a cut-short list can omit the coordinator worktree.
    path = write_reply(
        tmp_path / "w.json",
        {"ok": True, "result": {"worktrees": [], "truncated": True}},
    )
    with pytest.raises(StandingStateError):
        evidence.find_coordinator_worktree(path, "IronClaude")


def test_the_coordinator_worktree_is_found_by_path_or_by_repo_name(tmp_path):
    reply = worktree_reply(
        tmp_path,
        {
            "id": f"repo1::{OTHER}",
            "repoId": "repo1",
            "displayName": "issue-12",
            "path": OTHER,
        },
        {
            "id": f"repo1::{COORD}",
            "repoId": "repo1",
            "displayName": "Coordinator",
            "path": COORD,
        },
        {"repoId": "repo2", "displayName": "Coordinator", "path": TOOLS_COORD},
    )
    want = evidence.WorktreeRef(f"repo1::{COORD}", COORD)
    assert evidence.find_coordinator_worktree(reply, "IronClaude", COORD) == want
    assert evidence.find_coordinator_worktree(reply, "IronClaude") == want
    tools = evidence.find_coordinator_worktree(reply, "IronClaudeTools")
    assert tools == evidence.WorktreeRef(f"repo2::{TOOLS_COORD}", TOOLS_COORD)


def test_no_coordinator_row_is_none_and_ambiguity_raises(tmp_path):
    reply = worktree_reply(tmp_path, {"id": "a", "path": OTHER})
    assert evidence.find_coordinator_worktree(reply, "IronClaude") is None
    twice = worktree_reply(
        tmp_path, {"id": "a", "path": COORD}, {"id": "b", "path": COORD}
    )
    with pytest.raises(StandingStateError):
        evidence.find_coordinator_worktree(twice, "IronClaude", COORD)
    noid = worktree_reply(tmp_path, {"path": COORD})
    with pytest.raises(StandingStateError):
        evidence.find_coordinator_worktree(noid, "IronClaude", COORD)


# --- no writes ----------------------------------------------------------------------------------


def test_the_readers_write_nothing(tabs, projects, tmp_path):
    reply = write_reply(
        tmp_path / "t.json", {"ok": True, "result": {"terminals": [term()]}}
    )
    wreply = worktree_reply(tmp_path, {"id": "a", "path": COORD})
    roots = [tabs, projects, tmp_path]
    before = [tree_state(r) for r in roots]
    evidence.read_tab_records(tabs)
    evidence.read_conversations(projects, "IronClaude", COORD)
    evidence.read_conversations(projects, "IronClaude")
    evidence.read_terminals(reply)
    evidence.find_coordinator_worktree(wreply, "IronClaude", COORD)
    assert [tree_state(r) for r in roots] == before
