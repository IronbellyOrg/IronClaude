"""Task 5 of issue 1399: the answer when no coordinator terminal is connected."""

from __future__ import annotations

import json
import os
import subprocess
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
    def __init__(self, root: Path):
        self.root = root
        self.tabs = root / "tabs"
        self.projects = root / "projects"
        self.state = root / "state"
        self.terminals_file = root / "terminals.json"
        self.worktrees_file = root / "worktrees.json"
        for p in (self.tabs, self.projects, self.state):
            p.mkdir()
        self.terminals_file.write_text(
            json.dumps({"ok": True, "result": {"terminals": []}})
        )

    def conversation(self, session, mtime=1_700_000_000, folder=FOLDER):
        (self.projects / folder).mkdir(exist_ok=True)
        f = self.projects / folder / f"{session}.jsonl"
        f.write_text("{}\n")
        os.utime(f, (mtime, mtime))

    def tab(self, session, handle, folder=COORD):
        (self.tabs / f"pane-{session}").write_text(f"{session}\n{folder}\n{handle}\n")

    def pile(self):
        """The real 2026-12-13 shape: one saved conversation and 30 tab records, nothing connected."""
        self.conversation("sess-live", 1_700_000_500)
        for i in range(30):
            self.tab(f"old-{i:02d}", f"term_old{i:02d}")

    def record(self, session="sess-recorded"):
        store.write_record(REPO, session, "person", self.state, NOW)

    def spend(self):
        assert store.try_create_marker(REPO, self.state, NOW)

    def snapshot(self):
        return sorted(
            (str(p.relative_to(self.root)), p.read_bytes() if p.is_file() else b"")
            for p in self.root.rglob("*")
        )

    def ask(self, *, missing=False, path=COORD, **kw):
        args = dict(
            worktree_path=path,
            terminals_json=self.terminals_file,
            state_dir=self.state,
            tab_records_dir=self.tabs,
            projects_dir=self.projects,
        )
        if missing:
            args["worktree_missing"] = True
            args["terminals_json"] = None
        else:
            args["worktree_id"] = WID
        args.update(kw)
        return decide.answer(REPO, now=NOW, **args)


@pytest.fixture
def lab(tmp_path):
    return Lab(tmp_path)


def pair(got):
    return (got.answer, got.reason)


def test_the_real_2026_12_13_shape_is_ambiguous_and_never_create(lab):
    lab.pile()
    got = lab.ask()
    assert pair(got) == ("ambiguous", "saved-evidence-blocks-create")
    assert got.answer != "create"
    ids = [c["session_id"] for c in got.candidates]
    assert ids[0] == "sess-live"  # the one with a conversation date is newest
    assert len(ids) == 31 and len(set(ids)) == 31
    assert got.candidates[0]["label"] == "saved conversation"
    assert (
        got.candidates[1]["label"] == "tab record"
        and got.candidates[1]["last_activity"] is None
    )


def test_the_same_state_without_the_saved_evidence_is_create(lab):
    # mutation check: the block is the only thing that stops this answer being create
    assert pair(lab.ask()) == ("create", "no-prior-session")


def test_one_tab_record_alone_blocks_create(lab):
    lab.tab("sess-x", "term_x")
    assert pair(lab.ask()) == ("ambiguous", "saved-evidence-blocks-create")


def test_one_saved_conversation_alone_blocks_create(lab):
    lab.conversation("sess-x")
    assert pair(lab.ask()) == ("ambiguous", "saved-evidence-blocks-create")


def test_the_same_state_with_a_record_is_wait_record_no_terminal(lab):
    lab.pile()
    lab.record()
    assert pair(lab.ask()) == ("wait", "record-no-terminal")


def test_after_the_marker_is_spent_the_answer_is_wait_even_when_evidence_appears(lab):
    assert pair(lab.ask()) == ("create", "no-prior-session")
    lab.spend()
    assert pair(lab.ask()) == ("wait", "marker-spent")
    lab.pile()  # a launched session left its evidence behind
    assert pair(lab.ask()) == ("wait", "marker-spent")


def test_worktree_missing_with_a_record_is_wait(lab):
    lab.record()
    assert pair(lab.ask(missing=True)) == ("wait", "worktree-missing")


def test_worktree_missing_without_anything_is_create_and_then_wait(lab):
    assert pair(lab.ask(missing=True)) == ("create", "no-prior-session")
    lab.spend()
    assert pair(lab.ask(missing=True)) == ("wait", "marker-spent")


def test_a_coordinator_row_absent_from_the_worktree_list_counts_as_missing(lab):
    lab.worktrees_file.write_text(
        json.dumps(
            {
                "ok": True,
                "result": {"worktrees": [{"id": "a", "path": "/x/IronClaude/issue-1"}]},
            }
        )
    )
    got = decide.answer(
        REPO,
        now=NOW,
        terminals_json=lab.terminals_file,
        worktrees_json=lab.worktrees_file,
        state_dir=lab.state,
        tab_records_dir=lab.tabs,
        projects_dir=lab.projects,
    )
    assert pair(got) == ("create", "no-prior-session")


def test_missing_worktree_and_no_path_checks_saved_evidence_by_repo_name(lab):
    lab.conversation("sess-x")  # planted under the repo's Coordinator folder name
    assert pair(lab.ask(missing=True, path=None)) == (
        "ambiguous",
        "saved-evidence-blocks-create",
    )
    lab.tab(
        "sess-y", "term_y"
    )  # by repo name the tab records match by their folder suffix
    assert len(lab.ask(missing=True, path=None).candidates) == 2


def test_evidence_of_a_longer_repo_name_does_not_block_create(lab):
    lab.conversation(
        "sess-t", folder="-home-coder-workspaces-worktrees-IronClaudeTools-Coordinator"
    )
    lab.tab(
        "sess-t2",
        "term_t",
        folder="/home/coder/workspaces/worktrees/IronClaudeTools/Coordinator",
    )
    assert pair(lab.ask(missing=True, path=None)) == ("create", "no-prior-session")


def test_an_unevaluable_by_name_pattern_is_unknown(lab):
    (lab.root / "projects").rmdir()
    (lab.root / "projects").write_text("a file where the projects folder should be")
    assert pair(lab.ask(missing=True, path=None)) == ("unknown", "unreadable-input")


def test_an_unreadable_marker_is_unknown(lab):
    store.marker_path(REPO, lab.state).mkdir()  # a marker that is not a plain file
    assert pair(lab.ask()) == ("unknown", "unreadable-input")


def test_a_record_answer_does_not_need_the_saved_evidence_to_be_readable(lab):
    lab.record()
    (lab.root / "projects").rmdir()
    (lab.root / "projects").write_text("not a folder")
    assert pair(lab.ask()) == ("wait", "record-no-terminal")


@pytest.mark.parametrize(
    "state, expected",
    [
        # (record, marker, evidence, missing) -> the stated order: worktree-missing, record, marker, evidence, create
        (dict(record=1, marker=1, evidence=1, missing=1), ("wait", "worktree-missing")),
        (
            dict(record=1, marker=1, evidence=1, missing=0),
            ("wait", "record-no-terminal"),
        ),
        (
            dict(record=1, marker=0, evidence=0, missing=0),
            ("wait", "record-no-terminal"),
        ),
        (dict(record=0, marker=1, evidence=1, missing=0), ("wait", "marker-spent")),
        (dict(record=0, marker=1, evidence=1, missing=1), ("wait", "marker-spent")),
        (
            dict(record=0, marker=0, evidence=1, missing=0),
            ("ambiguous", "saved-evidence-blocks-create"),
        ),
        (
            dict(record=0, marker=0, evidence=1, missing=1),
            ("ambiguous", "saved-evidence-blocks-create"),
        ),
        (
            dict(record=0, marker=0, evidence=0, missing=0),
            ("create", "no-prior-session"),
        ),
        (
            dict(record=0, marker=0, evidence=0, missing=1),
            ("create", "no-prior-session"),
        ),
    ],
)
def test_overlapping_answers_follow_one_order(lab, state, expected):
    if state["record"]:
        lab.record()
    if state["marker"]:
        lab.spend()
    if state["evidence"]:
        lab.pile()
    assert pair(lab.ask(missing=bool(state["missing"]))) == expected


def test_a_connected_terminal_is_decided_by_the_connected_rules_before_the_idle_ones(
    lab,
):
    lab.spend()
    lab.pile()
    lab.terminals_file.write_text(
        json.dumps(
            {
                "ok": True,
                "result": {
                    "terminals": [
                        {
                            "handle": "term_live",
                            "title": "COORD-IronClaude",
                            "connected": True,
                            "agentIdentity": "claude",
                            "worktreeId": WID,
                            "worktreePath": COORD,
                        }
                    ]
                },
            }
        )
    )
    lab.tab("sess-live", "term_live")
    assert pair(lab.ask()) == ("keep", "first-seen-recorded")  # not wait/marker-spent


def test_the_idle_answer_writes_nothing_and_calls_no_orca(lab, monkeypatch):
    def boom(*_a, **_k):
        raise AssertionError("an Orca or child process call")

    for name in ("run", "Popen", "check_output", "call", "check_call"):
        monkeypatch.setattr(subprocess, name, boom)
    monkeypatch.setattr(os, "system", boom)
    cases = [lab.ask(), lab.ask(missing=True)]
    lab.pile()
    cases += [lab.ask(), lab.ask(missing=True)]
    lab.record()
    cases += [lab.ask(), lab.ask(missing=True)]
    lab.spend()
    lab_snap = lab.snapshot()
    cases += [lab.ask(), lab.ask(missing=True)]
    assert lab.snapshot() == lab_snap
    assert {c.answer for c in cases} <= {"create", "ambiguous", "wait"}


def test_no_idle_answer_creates_files(lab):
    before = lab.snapshot()
    lab.ask()
    lab.ask(missing=True)
    assert lab.snapshot() == before
