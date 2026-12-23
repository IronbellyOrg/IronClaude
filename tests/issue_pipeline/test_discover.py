"""Issue 770: the read-only listing of unadopted claims and of result and stage files.

``discover.claims`` joins the watcher's claimed entries, the launch prompt words and the
adoption rows. These tests build real ``record.Entry`` values, real adoption rows
(``approval_record``) and real files, and patch only the one call a case needs to fail.
"""

from __future__ import annotations

import ast
import builtins
import contextlib
import json
import os
import re
import socket
import subprocess
from collections.abc import Iterator
from dataclasses import replace
from datetime import datetime, timedelta, timezone
from pathlib import Path

import pytest

from superclaude.cli.issue_pipeline import approval_record, discover, stage_steps
from superclaude.cli.issue_watch import cycle, record

NOW = datetime(2026, 12, 4, 5, 0, 0, tzinfo=timezone.utc)
NOW_TEXT = "2026-12-04T05:00:00Z"
ROW_TIME = "2026-12-03T00:00:00Z"


def entry(n: int, **fields: object) -> record.Entry:
    base: dict[str, object] = {
        "issue": n,
        "state": "claimed",
        "attempts": 0,
        "launches": 0,
        "operation_id": None,
        "approver_id": 7,
        "approval_event_id": 1000 + n,
        "approved_at": NOW,
        "launch_cwd": None,
        "launch_login": "bot",
        "launch_account_id": 5,
        "consumed_at": None,
        "pending_at": None,
        "created_at": NOW,
        "updated_at": NOW,
        "lease_expires_at": None,
        "last_reason": "claimed",
        "retry_at": None,
        "launch_prompt": None,
    }
    base.update(fields)
    return record.Entry(**base)  # type: ignore[arg-type]


def doc_of(*entries: record.Entry) -> record.StoreDoc:
    return record.StoreDoc(
        schema_version=record.SCHEMA_VERSION,
        created_at=NOW,
        next_permitted_at=None,
        last_completed_cycle_at=None,
        considered={},
        consumed_log=(),
        entries={e.issue: e for e in entries},
        seen_status={},
        rearmed={},
    )


def prompt(n: int, level: str, stage: str) -> str:
    return f"/sc:issue --claim {n} --pipeline {level} --stage {stage}"


class World:
    """One state directory, one approvals directory and one worktree folder."""

    def __init__(self, tmp_path: Path) -> None:
        self.state = tmp_path / "state"
        self.state.mkdir()
        self.approvals = tmp_path / "approvals"
        approval_record.init_dir(self.approvals)
        self.root = tmp_path / "worktrees"
        self.root.mkdir()

    def cwd(self, n: int, *, summary: bool = True, steps: str | None = None) -> str:
        """A worktree for issue ``n`` holding the claim files asked for."""
        folder = self.root / f"issue-{n}" / ".dev" / "issues" / str(n)
        folder.mkdir(parents=True)
        if summary:
            (folder / "issue-summary.md").write_text("summary")
        if steps is not None:
            (folder / "next-steps.md").write_text(steps)
        return str(self.root / f"issue-{n}")

    def steps_path(self, n: int) -> Path:
        return self.root / f"issue-{n}" / ".dev" / "issues" / str(n) / "next-steps.md"

    def keep(self, **prompts: str) -> None:
        (self.state / cycle.PROMPTS_FILE).write_text(
            json.dumps({k.removeprefix("n"): v for k, v in prompts.items()})
        )

    def run(self, *entries: record.Entry) -> dict:
        return discover.claims(doc_of(*entries), self.state, self.approvals)


@pytest.fixture
def world(tmp_path: Path) -> World:
    return World(tmp_path)


def words(out: dict) -> list[tuple[int, str]]:
    return [(r["issue"], r["word"]) for r in out["report"]]


# --- unadopted claims ----------------------------------------------------------------


def test_an_unadopted_level_none_claim_lists_with_stage_source_and_ready(world):
    cwd = world.cwd(9, steps="Stage: spec\nLevel: none\n")
    out = world.run(entry(9, launch_prompt=prompt(9, "none", "spec"), launch_cwd=cwd))
    assert out["unadopted"] == [
        {
            "issue": 9,
            "stage": "spec",
            "approval_event_id": 1009,
            "claimed_at": NOW_TEXT,
            "level_source": "entry",
            "ready": True,
        }
    ]
    assert out["adopted"] == out["governed"] == out["report"] == []


@pytest.mark.parametrize("stage", ["research", "spec", "plan", "debug"])
def test_each_stage_with_a_brief_row_lists_when_unadopted(world, stage):
    out = world.run(entry(9, launch_prompt=prompt(9, "none", stage)))
    assert [r["stage"] for r in out["unadopted"]] == [stage]


@pytest.mark.parametrize("missing", ["issue-summary.md", "next-steps.md"])
def test_ready_is_false_while_either_claim_file_is_missing(world, missing):
    cwd = world.cwd(9, steps="Stage: plan\nLevel: none\n")
    (world.root / "issue-9" / ".dev" / "issues" / "9" / missing).unlink()
    out = world.run(entry(9, launch_prompt=prompt(9, "none", "plan"), launch_cwd=cwd))
    assert [r["ready"] for r in out["unadopted"]] == [False]


def test_ready_is_false_for_a_symlinked_or_non_regular_claim_file(world):
    cwd = world.cwd(9, steps="Stage: plan\nLevel: none\n")
    folder = world.root / "issue-9" / ".dev" / "issues" / "9"
    (folder / "issue-summary.md").unlink()
    (folder / "issue-summary.md").symlink_to(folder / "next-steps.md")
    out = world.run(entry(9, launch_prompt=prompt(9, "none", "plan"), launch_cwd=cwd))
    assert [r["ready"] for r in out["unadopted"]] == [False]
    (folder / "issue-summary.md").unlink()
    (folder / "issue-summary.md").mkdir()
    out = world.run(entry(9, launch_prompt=prompt(9, "none", "plan"), launch_cwd=cwd))
    assert [r["ready"] for r in out["unadopted"]] == [False]


def test_a_missing_or_relative_launch_cwd_is_missing_evidence_not_ready(world):
    for cwd in (None, "relative/path"):
        out = world.run(
            entry(9, launch_prompt=prompt(9, "none", "plan"), launch_cwd=cwd)
        )
        assert [r["ready"] for r in out["unadopted"]] == [False]
    out = world.run(entry(9, launch_cwd="relative/path"))
    assert words(out) == [(9, "level-unknown")]


def test_only_claimed_entries_are_considered(world):
    states = ["pending", "launched", "unknown", "failed", "abandoned"]
    entries = [
        entry(n, state=s, launch_prompt=prompt(n, "none", "plan"))
        for n, s in enumerate(states, start=1)
    ]
    out = world.run(*entries)
    assert out == {"unadopted": [], "adopted": [], "governed": [], "report": []}


def test_every_list_is_sorted_by_issue(world):
    out = world.run(
        *[entry(n, launch_prompt=prompt(n, "none", "plan")) for n in (12, 3, 40, 9)]
    )
    assert [r["issue"] for r in out["unadopted"]] == [3, 9, 12, 40]


# --- adoption rows -------------------------------------------------------------------


@pytest.mark.parametrize("state", ["reserved", "uncertain", "started"])
def test_each_adoption_state_is_adopted_and_not_listed(world, state):
    approval_record.adopt_create(world.approvals, 9, "spec", ROW_TIME)
    stamp = ROW_TIME
    if state == "uncertain":
        stamp = "2026-12-03T01:00:00Z"
        approval_record.adopt_mark(world.approvals, 9, "spec", "uncertain", None, stamp)
    if state == "started":
        stamp = "2026-12-03T02:00:00Z"
        approval_record.adopt_mark(world.approvals, 9, "spec", "started", "d-1", stamp)
    out = world.run(entry(9, launch_prompt=prompt(9, "none", "spec")))
    assert out["unadopted"] == [] and out["report"] == []
    assert out["adopted"] == [
        {
            "issue": 9,
            "stage": "spec",
            "state": state,
            "updated_at": stamp,
            "claimed_at": NOW_TEXT,
            "level_source": "entry",
        }
    ]


def test_an_adoption_row_for_another_stage_does_not_adopt_this_one(world):
    approval_record.adopt_create(world.approvals, 9, "plan", ROW_TIME)
    out = world.run(entry(9, launch_prompt=prompt(9, "none", "spec")))
    assert [r["stage"] for r in out["unadopted"]] == ["spec"]


@pytest.mark.parametrize("text", ["{not json", "[]", '{"kind": "adoption"}'])
def test_an_invalid_adoption_row_is_reported_and_never_read_as_absent(world, text):
    (world.approvals / "adoption-9-spec.json").write_text(text)
    out = world.run(entry(9, launch_prompt=prompt(9, "none", "spec")))
    assert out["unadopted"] == [] and out["adopted"] == []
    assert words(out) == [(9, "adoption-row-invalid")]


def test_a_non_regular_adoption_row_is_reported(world):
    (world.approvals / "adoption-9-spec.json").mkdir()
    out = world.run(entry(9, launch_prompt=prompt(9, "none", "spec")))
    assert words(out) == [(9, "adoption-row-invalid")]


# --- levels --------------------------------------------------------------------------


@pytest.mark.parametrize(
    ("text", "level"),
    [
        ("worktree", "worktree"),
        ("full", "full"),
        ("full --submit", "full-submit"),
    ],
)
def test_governed_levels_are_counted_and_never_listed_as_unadopted(world, text, level):
    out = world.run(entry(9, launch_prompt=prompt(9, text, "plan")))
    assert out["unadopted"] == [] and out["report"] == []
    assert out["governed"] == [
        {"issue": 9, "level": level, "claimed_at": NOW_TEXT, "level_source": "entry"}
    ]


def test_a_ready_claim_without_a_stage_is_governed(world):
    out = world.run(entry(9, launch_prompt="/sc:issue --claim 9 --pipeline worktree"))
    assert [r["level"] for r in out["governed"]] == ["worktree"]


def test_none_with_implement_is_stage_no_brief_from_every_source(world):
    world.keep(n11=prompt(11, "none", "implement"))
    cwd12 = world.cwd(12, steps="Stage: implement\nLevel: none\n")
    out = world.run(
        entry(10, launch_prompt=prompt(10, "none", "implement")),
        entry(11),
        entry(12, launch_cwd=cwd12),
    )
    assert out["unadopted"] == []
    assert words(out) == [
        (10, "stage-no-brief"),
        (11, "stage-no-brief"),
        (12, "stage-no-brief"),
    ]


# --- the three sources ---------------------------------------------------------------


def test_the_entry_prompt_beats_the_kept_line(world):
    world.keep(n9=prompt(9, "worktree", "plan"))
    out = world.run(entry(9, launch_prompt=prompt(9, "none", "spec")))
    assert [(r["stage"], r["level_source"]) for r in out["unadopted"]] == [
        ("spec", "entry")
    ]
    assert out["governed"] == []


def test_the_kept_line_is_used_when_the_entry_has_no_prompt(world):
    world.keep(n9=prompt(9, "none", "debug"))
    out = world.run(entry(9))
    assert [(r["stage"], r["level_source"]) for r in out["unadopted"]] == [
        ("debug", "kept-line")
    ]


@pytest.mark.parametrize(
    "steps",
    [
        "Stage: plan\nLevel: none\n",
        "Stage: plan\n",
        "Level: none\n",
        "no declared lines\n",
    ],
)
def test_a_kept_line_that_agrees_with_next_steps_is_trusted(world, steps):
    world.keep(n9=prompt(9, "none", "plan"))
    out = world.run(entry(9, launch_cwd=world.cwd(9, steps=steps)))
    assert [(r["stage"], r["level_source"]) for r in out["unadopted"]] == [
        ("plan", "kept-line")
    ]


@pytest.mark.parametrize(
    "steps",
    [
        "Stage: spec\nLevel: none\n",
        "Stage: plan\nLevel: worktree\n",
        "Stage: spec\n",
        "Level: full\n",
        "Level: full --submit\n",
    ],
)
def test_a_kept_line_that_disagrees_with_next_steps_is_level_conflict(world, steps):
    world.keep(n9=prompt(9, "none", "plan"))
    out = world.run(entry(9, launch_cwd=world.cwd(9, steps=steps)))
    assert out["unadopted"] == [] and out["governed"] == []
    assert words(out) == [(9, "level-conflict")]


def test_a_kept_line_that_does_not_parse_falls_through_to_next_steps(world):
    world.keep(n9="/sc:issue --claim 9 --pipeline none --stage plan --extra")
    out = world.run(
        entry(9, launch_cwd=world.cwd(9, steps="Stage: research\nLevel: none\n"))
    )
    assert [(r["stage"], r["level_source"]) for r in out["unadopted"]] == [
        ("research", "next-steps")
    ]


@pytest.mark.parametrize(
    ("steps", "kind", "expected"),
    [
        ("Stage: research\nLevel: none\n", "unadopted", ("research", "next-steps")),
        ("Stage: spec\nLevel: none \n", "unadopted", ("spec", "next-steps")),
        (
            "Stage: debug\nLevel: full --submit\n",
            "governed",
            ("full-submit", "next-steps"),
        ),
        ("Stage: plan\nLevel: worktree\n", "governed", ("worktree", "next-steps")),
    ],
)
def test_next_steps_is_the_last_source(world, steps, kind, expected):
    out = world.run(entry(9, launch_cwd=world.cwd(9, steps=steps)))
    row = out[kind][0]
    assert (row.get("stage") or row["level"], row["level_source"]) == expected


@pytest.mark.parametrize("steps", [None, "Level: none\n", "Stage: plan\n", "text\n"])
def test_no_usable_source_is_level_unknown(world, steps):
    out = world.run(entry(9, launch_cwd=world.cwd(9, steps=steps)))
    assert words(out) == [(9, "level-unknown")]


def test_no_prompt_and_no_next_steps_file_is_level_unknown(world):
    assert words(world.run(entry(9))) == [(9, "level-unknown")]


@pytest.mark.parametrize(
    "bad",
    [
        "",
        "/sc:issue --claim 9 --pipeline bogus --stage plan",
        "/sc:issue --claim 9 --pipeline none --stage bogus",
        "/sc:issue --claim 9 --pipeline none",
        "/sc:issue --claim 9 --pipeline none --stage plan --submit",
        "run something else",
    ],
)
def test_a_set_but_invalid_entry_prompt_is_launch_prompt_invalid(world, bad):
    world.keep(n9=prompt(9, "none", "plan"))
    cwd = world.cwd(9, steps="Stage: plan\nLevel: none\n")
    out = world.run(entry(9, launch_prompt=bad, launch_cwd=cwd))
    assert out["unadopted"] == [] and out["governed"] == []
    assert words(out) == [(9, "launch-prompt-invalid")]


# --- values outside the closed sets never reach the adoption lookup -------------------


@pytest.fixture
def lookups(monkeypatch):
    calls: list[tuple[int, str]] = []

    def spy(directory, issue, stage):
        calls.append((issue, stage))
        raise approval_record.ApprovalError("no-row")

    monkeypatch.setattr(approval_record, "adopt_show", spy)
    return calls


@pytest.mark.parametrize(
    "steps",
    [
        "Stage: bogus\nLevel: none\n",
        "Stage:\nLevel: none\n",
        "Stage: Spec\nLevel: none\n",
        "Stage: PLAN\nLevel: none\n",
        "Stage: spec\nLevel: bogus\n",
        "Stage: spec\nLevel:\n",
        "Stage: spec\nLevel: None\n",
        "Stage: spec\nLevel: FULL\n",
        "Stage: spec\nLevel: full-submit-x\n",
    ],
)
def test_an_unknown_blank_or_upper_case_value_in_next_steps_never_reaches_adopt_show(
    world, lookups, steps
):
    cwd = world.cwd(9, steps=steps)
    out = world.run(entry(9, launch_cwd=cwd))
    assert words(out) == [(9, "level-unknown")]
    world.keep(n9=prompt(9, "none", "spec"))  # the same bad file beside a kept line
    out = world.run(entry(9, launch_cwd=cwd))
    assert words(out) == [(9, "level-unknown")]
    assert lookups == []


def test_a_bad_stage_error_and_any_other_per_item_failure_become_rows(
    world, monkeypatch
):
    def fake(directory, issue, stage):
        if issue == 9:
            raise approval_record.ApprovalError("bad-stage")
        if issue == 10:
            raise RuntimeError("boom")
        if issue == 11:
            raise OSError("denied")
        if issue == 12:
            raise approval_record.ApprovalError("unexpected")
        raise approval_record.ApprovalError("no-row")

    monkeypatch.setattr(approval_record, "adopt_show", fake)
    out = world.run(
        *[entry(n, launch_prompt=prompt(n, "none", "plan")) for n in range(9, 14)]
    )
    assert words(out) == [
        (9, "level-unknown"),
        (10, "level-unknown"),
        (11, "adoption-row-invalid"),
        (12, "adoption-row-invalid"),
    ]
    assert [r["issue"] for r in out["unadopted"]] == [13]  # the rest still prints


def test_a_failing_entry_does_not_stop_the_listing(world, monkeypatch):
    monkeypatch.setattr(
        discover.predicates,
        "format_utc",
        lambda value: (_ for _ in ()).throw(ValueError("naive")),
    )
    out = world.run(entry(9, launch_prompt=prompt(9, "none", "plan")))
    assert words(out) == [(9, "level-unknown")]


# --- next-steps.md that cannot be read ------------------------------------------------


def _break_next_steps(world: World, kind: str) -> str:
    cwd = world.cwd(9)
    path = world.steps_path(9)
    if kind == "oversize":
        path.write_text("Stage: plan\nLevel: none\n" + "x" * stage_steps.MAX_BYTES)
    elif kind == "symlink":
        target = path.parent / "real.md"
        target.write_text("Stage: plan\nLevel: none\n")
        path.symlink_to(target)
    elif kind == "directory":
        path.mkdir()
    elif kind == "not-utf8":
        path.write_bytes(b"Stage: plan\n\xff\xfe\nLevel: none\n")
    elif kind == "linked-folder":
        target_dir = world.root / "elsewhere" / "9"
        target_dir.mkdir(parents=True)
        (target_dir / "next-steps.md").write_text("Stage: plan\nLevel: none\n")
        issues = world.root / "issue-9" / ".dev" / "issues"
        (issues / "9" / "issue-summary.md").unlink()
        (issues / "9").rmdir()
        (issues / "9").symlink_to(target_dir)
    return cwd


@pytest.mark.parametrize(
    "kind", ["oversize", "symlink", "directory", "not-utf8", "linked-folder"]
)
def test_an_unreadable_next_steps_is_never_read_and_is_reported_when_needed(
    world, monkeypatch, kind
):
    cwd = _break_next_steps(world, kind)
    opened: list[str] = []
    real_open = os.open

    def spy(path, flags, *args, **kwargs):
        opened.append(str(path))
        return real_open(path, flags, *args, **kwargs)

    monkeypatch.setattr(os, "open", spy)
    out = world.run(entry(9, launch_cwd=cwd))  # no prompt: the file is needed
    assert words(out) == [(9, "next-steps-unreadable")]
    if kind != "not-utf8":  # the others are refused before any open
        assert opened == []
    world.keep(n9=prompt(9, "none", "plan"))  # a kept line needs the file to be checked
    out = world.run(entry(9, launch_cwd=cwd))
    assert words(out) == [(9, "next-steps-unreadable")]


@pytest.mark.parametrize("kind", ["oversize", "symlink", "directory", "linked-folder"])
def test_a_valid_entry_prompt_never_reads_next_steps(world, monkeypatch, kind):
    cwd = _break_next_steps(world, kind)
    opened: list[str] = []
    real_open = os.open
    monkeypatch.setattr(
        os,
        "open",
        lambda p, f, *a, **k: opened.append(str(p)) or real_open(p, f, *a, **k),
    )
    out = world.run(entry(9, launch_prompt=prompt(9, "none", "plan"), launch_cwd=cwd))
    assert [r["stage"] for r in out["unadopted"]] == ["plan"]
    assert opened == []


# --- the real store, the old schemas and the read-only promise -------------------------

_T = NOW_TEXT
_STORE_V1 = {
    "schema_version": 1,
    "created_at": _T,
    "next_permitted_at": None,
    "last_completed_cycle_at": None,
    "considered": {},
    "consumed_log": [],
    "entries": {},
}


def _raw_entry(n: int) -> dict:
    keys = (
        "operation_id approver_id approval_event_id approved_at launch_cwd "
        "launch_login launch_account_id consumed_at pending_at lease_expires_at"
    ).split()
    raw: dict = {k: None for k in keys}
    raw.update(
        issue=n,
        state="claimed",
        attempts=0,
        launches=0,
        created_at=_T,
        updated_at=_T,
        last_reason="claimed",
        approval_event_id=77,
    )
    return raw


@pytest.mark.parametrize("version", [1, 2])
def test_an_older_store_is_read_and_its_bytes_and_time_do_not_change(world, version):
    raw = {**_STORE_V1, "entries": {"9": _raw_entry(9)}}
    if version == 2:
        raw = {**raw, "schema_version": 2, "seen_status": {}, "rearmed": {}}
    path = world.state / record.STORE_FILE
    path.write_text(json.dumps(raw, sort_keys=True, indent=2))
    world.keep(n9=prompt(9, "none", "research"))
    before = (path.read_bytes(), path.stat().st_mtime_ns)
    names = sorted(p.name for p in world.state.iterdir())
    doc = record.FileStore(world.state).load()
    out = discover.claims(doc, world.state, world.approvals)
    assert [
        (r["issue"], r["stage"], r["approval_event_id"]) for r in out["unadopted"]
    ] == [(9, "research", 77)]
    assert (path.read_bytes(), path.stat().st_mtime_ns) == before
    assert sorted(p.name for p in world.state.iterdir()) == names


def test_the_closed_report_words_are_seven_and_every_row_uses_one(world):
    assert len(discover.REPORT_WORDS) == 7 and len(set(discover.REPORT_WORDS)) == 7
    assert set(discover.REPORT_WORDS) == {
        "level-unknown",
        "level-conflict",
        "launch-prompt-invalid",
        "stage-no-brief",
        "adoption-row-invalid",
        "next-steps-unreadable",
        "worktree-too-large",
    }
    (world.approvals / "adoption-4-plan.json").write_text("junk")
    world.keep(n5=prompt(5, "none", "plan"))
    out = world.run(
        entry(1),
        entry(2, launch_prompt="junk"),
        entry(3, launch_prompt=prompt(3, "none", "implement")),
        entry(4, launch_prompt=prompt(4, "none", "plan")),
        entry(5, launch_cwd=world.cwd(5, steps="Stage: spec\nLevel: none\n")),
    )
    assert {r["word"] for r in out["report"]} == set(discover.REPORT_WORDS) - {
        "next-steps-unreadable",
        "worktree-too-large",
    }


_FORBIDDEN_IMPORTS = {
    "subprocess",
    "socket",
    "urllib",
    "http",
    "requests",
    "shutil",
    "tempfile",
}
_FORBIDDEN_CALLS = {
    "save",
    "lock",
    "adopt_create",
    "adopt_mark",
    "init_dir",
    "write_text",
    "write_bytes",
    "rename",
    "replace",
    "unlink",
    "remove",
    "mkdir",
    "makedirs",
    "system",
    "Popen",
    "run",
    "fsync",
    "chmod",
}


def test_the_module_imports_no_process_or_network_and_calls_no_writer():
    source = Path(discover.__file__).read_text("utf-8")
    tree = ast.parse(source)
    imported: set[str] = set()
    called: set[str] = set()
    for node in ast.walk(tree):
        if isinstance(node, ast.Import):
            imported |= {a.name.split(".")[0] for a in node.names}
        elif isinstance(node, ast.ImportFrom) and node.module:
            imported.add(node.module.split(".")[0])
        elif isinstance(node, ast.Call):
            func = node.func
            called.add(
                func.attr
                if isinstance(func, ast.Attribute)
                else getattr(func, "id", "")
            )
    assert not imported & _FORBIDDEN_IMPORTS
    assert not called & _FORBIDDEN_CALLS
    # no write flag is ever passed to os.open: its only flags are the read-only pair
    flags = re.findall(r"os\.O_[A-Z_]+", source)
    assert set(flags) <= {"os.O_RDONLY", "os.O_NOFOLLOW"}
    assert not re.search(r"""["'](POST|PUT|PATCH|DELETE)["']""", source)


def test_a_claims_run_changes_nothing_on_disk(world):
    cwd = world.cwd(9, steps="Stage: spec\nLevel: none\n")
    world.keep(n9=prompt(9, "none", "spec"))
    (world.approvals / "adoption-8-plan.json").write_text("junk")

    def snapshot() -> list[tuple[str, int, int]]:
        return sorted(
            (str(p), p.lstat().st_size, p.lstat().st_mtime_ns)
            for root in (world.state, world.approvals, world.root)
            for p in [root, *root.rglob("*")]
        )

    before = snapshot()
    world.run(
        entry(9, launch_cwd=cwd),
        entry(8, launch_prompt=prompt(8, "none", "plan")),
        replace(entry(7), launch_prompt=None),
    )
    assert snapshot() == before


# --- the file half and the whole listing (``build``) ---------------------------------


def store(world: World, *entries: record.Entry) -> None:
    """Write a real ``dispatch.json`` holding ``entries`` into the world's state folder."""
    record.init_state(world.state, NOW).save(doc_of(*entries))


def put(world: World, worktree: str, n: int, name: str, text: str = "body") -> Path:
    folder = world.root / worktree / ".dev" / "issues" / str(n)
    folder.mkdir(parents=True, exist_ok=True)
    path = folder / name
    path.write_text(text)
    return path


def listing(world: World, include_all: bool = False) -> dict:
    return discover.build(world.state, world.approvals, world.root, include_all)


def tree_snapshot(*roots: Path) -> list[tuple[str, int, int, int]]:
    """Names, kinds, sizes and modification times of every path under ``roots``."""
    rows = []
    for root in roots:
        for p in [root, *root.rglob("*")]:
            info = p.lstat()
            rows.append((str(p), info.st_mode, info.st_size, info.st_mtime_ns))
    return sorted(rows)


@contextlib.contextmanager
def writers_forbidden(monkeypatch: pytest.MonkeyPatch) -> Iterator[list[str]]:
    """Patch every writer, process starter and socket to record an attempt and raise.

    ``builtins.open`` and ``os.open`` fail only for a write, append or create request,
    so ``Path.read_bytes``, ``read_text`` and ``os.lstat`` keep working. Yields the list
    of attempts, which a read-only call leaves empty.
    """
    attempts: list[str] = []

    def refuse(name: str):
        def raiser(*args, **kwargs):
            attempts.append(name)
            raise PermissionError(name)

        return raiser

    real_open = builtins.open
    real_os_open = os.open
    write_bits = os.O_WRONLY | os.O_RDWR | os.O_CREAT | os.O_APPEND | os.O_TRUNC

    def guarded_open(file, mode="r", *args, **kwargs):
        if set(str(mode)) & set("wax+"):
            attempts.append("builtins.open")
            raise PermissionError("builtins.open")
        return real_open(file, mode, *args, **kwargs)

    def guarded_os_open(path, flags, *args, **kwargs):
        if flags & write_bits:
            attempts.append("os.open")
            raise PermissionError("os.open")
        return real_os_open(path, flags, *args, **kwargs)

    with monkeypatch.context() as m:
        m.setattr(subprocess, "run", refuse("subprocess.run"))
        m.setattr(subprocess, "Popen", refuse("subprocess.Popen"))
        m.setattr(socket, "socket", refuse("socket.socket"))
        for name in ("rename", "replace", "remove", "unlink", "mkdir", "makedirs"):
            m.setattr(os, name, refuse(f"os.{name}"))
        m.setattr(Path, "write_text", refuse("Path.write_text"))
        m.setattr(Path, "write_bytes", refuse("Path.write_bytes"))
        m.setattr(builtins, "open", guarded_open)
        m.setattr(os, "open", guarded_os_open)
        yield attempts


def test_build_lists_fresh_result_and_stage_files_with_the_closed_row_shape(world):
    store(world, entry(9, launch_prompt=prompt(9, "none", "plan")))
    put(world, "issue-9", 9, "result.md", "abc")
    put(world, "issue-9", 9, "stage.md", "hello!")
    out = listing(world)
    where = str(world.root / "issue-9")
    assert out["files"] == [
        {"issue": 9, "kind": "result", "worktree": where, "size": 3, "copies": 1},
        {"issue": 9, "kind": "stage", "worktree": where, "size": 6, "copies": 1},
    ]
    assert out["schema"] == "sc-pending-list/v1"
    assert set(out) == {"schema", "unadopted", "report", "files", "counts"}
    assert out["counts"] == {
        "claimed": 1,
        "unadopted": 1,
        "adopted": 0,
        "governed": 0,
        "report": 0,
        "files": 2,
    }


def test_the_all_mode_adds_the_adopted_and_governed_rows(world):
    approval_record.adopt_create(world.approvals, 2, "plan", ROW_TIME)
    store(
        world,
        entry(1, launch_prompt=prompt(1, "none", "plan")),
        entry(2, launch_prompt=prompt(2, "none", "plan")),
        entry(3, launch_prompt=prompt(3, "full", "plan")),
    )
    short, full = listing(world), listing(world, include_all=True)
    assert "adopted" not in short and "governed" not in short
    assert short["counts"]["adopted"] == 1 and short["counts"]["governed"] == 1
    assert [r["issue"] for r in full["adopted"]] == [2]
    assert [r["issue"] for r in full["governed"]] == [3]
    assert {k: v for k, v in full.items() if k not in ("adopted", "governed")} == short


@pytest.mark.parametrize(
    "name", ["result.done", "stage.done", "result.md.bak", "RESULT.md"]
)
def test_files_with_another_name_are_never_listed(world, name):
    store(world, entry(9, launch_prompt=prompt(9, "none", "plan")))
    put(world, "issue-9", 9, name)
    assert listing(world)["files"] == []


def test_two_consecutive_builds_give_identical_output(world):
    store(
        world,
        entry(9, launch_prompt=prompt(9, "none", "plan")),
        entry(5, launch_prompt=prompt(5, "worktree", "plan")),
    )
    put(world, "issue-9", 9, "result.md")
    put(world, "issue-5", 5, "stage.md")
    first = json.dumps(listing(world, True), sort_keys=True)
    assert json.dumps(listing(world, True), sort_keys=True) == first


def test_renaming_a_listed_file_makes_it_vanish_on_the_next_call(world):
    store(world, entry(9, launch_prompt=prompt(9, "none", "plan")))
    path = put(world, "issue-9", 9, "result.md")
    assert [r["kind"] for r in listing(world)["files"]] == ["result"]
    path.rename(path.with_name("result.done"))
    assert listing(world)["files"] == []


def test_the_same_file_in_two_worktrees_gives_copies_of_two_on_both_rows(world):
    store(world, entry(9, launch_prompt=prompt(9, "none", "plan")))
    put(world, "issue-9", 9, "result.md")
    put(world, "other-9", 9, "result.md")
    put(world, "other-9", 9, "stage.md")
    rows = listing(world)["files"]
    assert [
        (r["kind"], r["worktree"].rsplit("/", 1)[1], r["copies"]) for r in rows
    ] == [
        ("result", "issue-9", 2),
        ("result", "other-9", 2),
        ("stage", "other-9", 1),
    ]


def _make_ignored(world: World, tmp_path: Path, kind: str) -> None:
    elsewhere = tmp_path / "elsewhere"
    real = elsewhere / "real" / ".dev" / "issues" / "9"
    real.mkdir(parents=True)
    (real / "result.md").write_text("x")
    if kind == "linked-child":
        (world.root / "linked").symlink_to(elsewhere / "real")
    elif kind == "linked-dev":
        (world.root / "wt").mkdir()
        (world.root / "wt" / ".dev").symlink_to(elsewhere / "real" / ".dev")
    elif kind == "linked-issues":
        (world.root / "wt" / ".dev").mkdir(parents=True)
        (world.root / "wt" / ".dev" / "issues").symlink_to(
            elsewhere / "real" / ".dev" / "issues"
        )
    elif kind == "linked-issue-folder":
        (world.root / "wt" / ".dev" / "issues").mkdir(parents=True)
        (world.root / "wt" / ".dev" / "issues" / "9").symlink_to(real)
    elif kind == "linked-file":
        folder = world.root / "wt" / ".dev" / "issues" / "9"
        folder.mkdir(parents=True)
        (folder / "result.md").symlink_to(real / "result.md")
    elif kind == "directory-file":
        (world.root / "wt" / ".dev" / "issues" / "9" / "result.md").mkdir(parents=True)
    elif kind == "fifo-file":
        folder = world.root / "wt" / ".dev" / "issues" / "9"
        folder.mkdir(parents=True)
        os.mkfifo(folder / "result.md")
    elif kind == "outside":
        pass  # the files exist only outside the worktrees root
    elif kind == "grandchild":
        (world.root / "group" / "wt" / ".dev" / "issues" / "9").mkdir(parents=True)
        (
            world.root / "group" / "wt" / ".dev" / "issues" / "9" / "result.md"
        ).write_text("x")


@pytest.mark.parametrize(
    "kind",
    [
        "linked-child",
        "linked-dev",
        "linked-issues",
        "linked-issue-folder",
        "linked-file",
        "directory-file",
        "fifo-file",
        "outside",
        "grandchild",
    ],
)
def test_a_symlink_a_non_regular_file_or_a_file_outside_the_root_is_ignored(
    world, tmp_path, kind
):
    store(world, entry(9, launch_prompt=prompt(9, "none", "plan")))
    _make_ignored(world, tmp_path, kind)
    assert listing(world)["files"] == []


def test_issue_numbers_with_no_claimed_entry_are_ignored(world):
    store(
        world,
        entry(9, launch_prompt=prompt(9, "none", "plan")),
        entry(7, state="launched", launch_prompt=prompt(7, "none", "plan")),
    )
    for n in (7, 8, 9):  # 8 has no entry at all, 7 is not claimed
        put(world, "issue-x", n, "result.md")
    assert [r["issue"] for r in listing(world)["files"]] == [9]


@pytest.mark.parametrize("name", ["abc", "09", "0", "1234567890", "9.bak", "-9", "9 "])
def test_a_folder_that_is_not_a_plain_issue_number_is_ignored(world, name):
    store(world, entry(9, launch_prompt=prompt(9, "none", "plan")))
    folder = world.root / "wt" / ".dev" / "issues" / name
    folder.mkdir(parents=True)
    (folder / "result.md").write_text("x")
    assert listing(world)["files"] == []


def test_the_file_part_reads_directory_listings_and_lstat_only(world):
    store(world, entry(9, launch_prompt=prompt(9, "none", "plan")))
    path = put(world, "issue-9", 9, "result.md", "12345")
    path.chmod(0)  # a read would fail
    try:
        rows = listing(world)["files"]
    finally:
        path.chmod(0o600)
    assert [(r["kind"], r["size"]) for r in rows] == [("result", 5)]


@pytest.mark.parametrize(
    ("fault", "word"),
    [
        ("approvals-missing", "approvals-dir-missing"),
        ("approvals-link", "approvals-dir-missing"),
        ("approvals-file", "approvals-dir-missing"),
        ("root-missing", "worktrees-root-missing"),
        ("root-link", "worktrees-root-missing"),
        ("root-file", "worktrees-root-missing"),
        ("store-missing", "store_missing"),
        ("store-bad-json", "store_invalid"),
        ("store-bad-schema", "store_invalid"),
    ],
)
def test_a_bad_directory_or_store_is_refused_with_a_closed_word(
    world, tmp_path, fault, word
):
    approvals, root = world.approvals, world.root
    if fault != "store-missing":
        store(world, entry(9, launch_prompt=prompt(9, "none", "plan")))
    if fault == "approvals-missing":
        approvals = tmp_path / "nope"
    elif fault == "approvals-link":
        approvals = tmp_path / "approvals-link"
        approvals.symlink_to(world.approvals)
    elif fault == "approvals-file":
        approvals = tmp_path / "approvals-file"
        approvals.write_text("x")
    elif fault == "root-missing":
        root = tmp_path / "nope"
    elif fault == "root-link":
        root = tmp_path / "root-link"
        root.symlink_to(world.root)
    elif fault == "root-file":
        root = tmp_path / "root-file"
        root.write_text("x")
    elif fault == "store-bad-json":
        (world.state / record.STORE_FILE).write_text("{bad")
    elif fault == "store-bad-schema":
        (world.state / record.STORE_FILE).write_text(json.dumps({"schema_version": 99}))
    with pytest.raises(discover.Refused) as raised:
        discover.build(world.state, approvals, root, False)
    assert raised.value.word == word
    assert word in discover.REFUSAL_WORDS


def test_a_missing_approvals_directory_is_not_read_as_every_claim_unadopted(
    world, tmp_path
):
    store(world, entry(9, launch_prompt=prompt(9, "none", "plan")))
    with pytest.raises(discover.Refused):
        discover.build(world.state, tmp_path / "typo", world.root, False)


def test_the_500_name_bound_reports_the_folder_and_skips_the_rest(world):
    names = [str(n) for n in range(1, 502)]  # 501 names
    folder = world.root / "wt" / ".dev" / "issues"
    for name in names:
        (folder / name).mkdir(parents=True, exist_ok=True)
    first, last = sorted(names)[0], sorted(names)[-1]
    store(
        world,
        entry(int(first), launch_prompt=prompt(int(first), "none", "plan")),
        entry(int(last), launch_prompt=prompt(int(last), "none", "plan")),
    )
    put(world, "wt", int(first), "result.md")
    put(world, "wt", int(last), "result.md")
    out = listing(world)
    assert [r["issue"] for r in out["files"]] == [
        int(first)
    ]  # the last name is skipped
    assert {"worktree": str(world.root / "wt"), "word": "worktree-too-large"} in out[
        "report"
    ]
    assert out["counts"]["report"] == len(out["report"])


def test_exactly_500_names_is_not_too_large(world):
    folder = world.root / "wt" / ".dev" / "issues"
    for n in range(1, 501):
        (folder / str(n)).mkdir(parents=True, exist_ok=True)
    store(world, entry(500, launch_prompt=prompt(500, "none", "plan")))
    put(world, "wt", 500, "result.md")
    out = listing(world)
    assert out["report"] == [] and [r["issue"] for r in out["files"]] == [500]


def _too_large_worktree(world: World, name: str) -> str:
    """A worktree whose ``.dev/issues`` holds 501 numbered folders; returns the last name."""
    folder = world.root / name / ".dev" / "issues"
    names = [str(n) for n in range(1, 502)]
    for n in names:
        (folder / n).mkdir(parents=True, exist_ok=True)
    return sorted(names)[-1]  # the one name the 500-name bound skips


def test_a_truncated_scan_cannot_hide_a_duplicate_behind_one_copy(world):
    last = _too_large_worktree(world, "wt-big")
    n = int(last)
    store(world, entry(n, launch_prompt=prompt(n, "none", "plan")))
    put(world, "wt-big", n, "result.md")  # in the skipped folder: never read
    put(world, "wt-small", n, "result.md")
    out = listing(world)
    where = str(world.root / "wt-small")
    assert [(r["issue"], r["worktree"], r["copies"]) for r in out["files"]] == [
        (n, where, 2)  # one seen copy plus the skipped folder that may hold another
    ]
    assert {"worktree": str(world.root / "wt-big"), "word": "worktree-too-large"} in (
        out["report"]
    )


def test_each_truncated_worktree_that_skipped_the_issue_adds_one_possible_copy(world):
    last = _too_large_worktree(world, "wt-big-1")
    _too_large_worktree(world, "wt-big-2")
    n = int(last)
    store(world, entry(n, launch_prompt=prompt(n, "none", "plan")))
    put(world, "wt-small", n, "result.md")
    put(world, "wt-small", n, "stage.md")
    rows = listing(world)["files"]
    assert [(r["kind"], r["copies"]) for r in rows] == [("result", 3), ("stage", 3)]


def test_a_truncated_worktree_does_not_inflate_other_issues(world):
    last = _too_large_worktree(world, "wt-big")
    other = 7  # inside the first 500 names of the big worktree, and a different issue
    store(
        world,
        entry(int(last), launch_prompt=prompt(int(last), "none", "plan")),
        entry(other, launch_prompt=prompt(other, "none", "plan")),
    )
    put(world, "wt-small", other, "result.md")
    put(world, "wt-big", other, "stage.md")
    rows = {(r["issue"], r["kind"]): r["copies"] for r in listing(world)["files"]}
    assert rows == {(other, "result"): 1, (other, "stage"): 1}


def test_a_skipped_folder_of_an_unclaimed_issue_adds_nothing(world):
    last = _too_large_worktree(world, "wt-big")
    store(
        world, entry(9, launch_prompt=prompt(9, "none", "plan"))
    )  # not the skipped name
    put(world, "wt-small", 9, "result.md")
    assert [r["copies"] for r in listing(world)["files"]] == [1]
    assert last != "9"


def test_a_symlink_in_an_ancestor_of_the_worktrees_root_is_refused(world, tmp_path):
    store(world, entry(9, launch_prompt=prompt(9, "none", "plan")))
    real = tmp_path / "real-parent"
    (real / "wts" / "wt" / ".dev" / "issues" / "9").mkdir(parents=True)
    (real / "wts" / "wt" / ".dev" / "issues" / "9" / "result.md").write_text("x")
    (tmp_path / "link-parent").symlink_to(real)
    # the root itself is a real directory; only an ancestor on its path is a symlink
    via_link = tmp_path / "link-parent" / "wts"
    assert via_link.is_dir() and not via_link.is_symlink()
    with pytest.raises(discover.Refused) as raised:
        discover.build(world.state, world.approvals, via_link, False)
    assert raised.value.word == "worktrees-root-missing"
    # the same folder reached by its real path is listed
    out = discover.build(world.state, world.approvals, real / "wts", False)
    assert [r["issue"] for r in out["files"]] == [9]


def test_a_dot_dot_component_in_the_worktrees_root_is_refused(world, tmp_path):
    store(world, entry(9, launch_prompt=prompt(9, "none", "plan")))
    (tmp_path / "elsewhere").mkdir()
    sneaky = world.root / ".." / "worktrees"  # lexically the same folder
    with pytest.raises(discover.Refused) as raised:
        discover.build(world.state, world.approvals, sneaky, False)
    assert raised.value.word == "worktrees-root-missing"


def test_path_has_symlink_names_the_link_wherever_it_is(tmp_path):
    (tmp_path / "a" / "b").mkdir(parents=True)
    (tmp_path / "link").symlink_to(tmp_path / "a")
    assert not discover._path_has_symlink(tmp_path / "a" / "b")
    assert discover._path_has_symlink(tmp_path / "link")
    assert discover._path_has_symlink(tmp_path / "link" / "b")
    assert discover._path_has_symlink(
        tmp_path / "missing"
    )  # unreadable counts as a link


def test_report_rows_are_sorted_with_the_too_large_rows_merged_in(world):
    folder = world.root / "wt" / ".dev" / "issues"
    for n in range(1, 502):
        (folder / str(n)).mkdir(parents=True, exist_ok=True)
    store(
        world,
        entry(30),  # no source: level-unknown
        entry(4, launch_prompt="junk"),
    )
    out = listing(world)
    assert out["report"] == [
        {"worktree": str(world.root / "wt"), "word": "worktree-too-large"},
        {"issue": 4, "word": "launch-prompt-invalid"},
        {"issue": 30, "word": "level-unknown"},
    ]


def test_the_output_holds_no_file_text_and_no_issue_text(world):
    secret = "SECRET-TEXT-9f31"
    cwd = world.cwd(9, steps=f"Stage: plan\nLevel: none\n{secret}\n")
    store(world, entry(9, launch_cwd=cwd, last_reason=secret, launch_login=secret))
    put(world, "issue-9", 9, "result.md", secret)
    put(world, "issue-9", 9, "stage.md", secret)
    text = json.dumps(listing(world, True))
    assert secret not in text
    assert "outcome" not in text and "summary" not in text


def test_the_counts_match_the_lists(world):
    approval_record.adopt_create(world.approvals, 2, "plan", ROW_TIME)
    store(
        world,
        entry(1, launch_prompt=prompt(1, "none", "plan")),
        entry(2, launch_prompt=prompt(2, "none", "plan")),
        entry(3, launch_prompt=prompt(3, "full", "plan")),
        entry(4),
        entry(5, state="launched", launch_prompt=prompt(5, "none", "plan")),
    )
    put(world, "issue-1", 1, "result.md")
    out = listing(world, True)
    assert out["counts"] == {
        "claimed": 4,
        "unadopted": 1,
        "adopted": 1,
        "governed": 1,
        "report": 1,
        "files": 1,
    }
    assert [r["issue"] for r in out["unadopted"]] == [1]
    assert [r["issue"] for r in out["report"]] == [4]


def test_build_is_read_only_and_leaves_every_tree_unchanged(
    world, tmp_path, monkeypatch
):
    outside = tmp_path / "launch-elsewhere"
    steps = outside / ".dev" / "issues" / "10"
    steps.mkdir(parents=True)
    (steps / "issue-summary.md").write_text("s")
    (steps / "next-steps.md").write_text("Stage: spec\nLevel: none\n")
    cwd9 = world.cwd(9, steps="Stage: plan\nLevel: none\n")
    approval_record.adopt_create(world.approvals, 11, "plan", ROW_TIME)
    (world.approvals / "adoption-12-plan.json").write_text("junk")
    world.keep(n10=prompt(10, "none", "spec"))
    store(
        world,
        entry(9, launch_cwd=cwd9),
        entry(10, launch_cwd=str(outside)),
        entry(11, launch_prompt=prompt(11, "none", "plan")),
        entry(12, launch_prompt=prompt(12, "none", "plan")),
        entry(13, launch_prompt=prompt(13, "worktree", "plan")),
    )
    put(world, "issue-9", 9, "result.md")
    put(world, "issue-10", 10, "stage.md")
    roots = (world.state, world.approvals, world.root, outside)
    before = tree_snapshot(*roots)
    with writers_forbidden(monkeypatch) as attempts:
        out = listing(world, True)
    assert attempts == []
    assert tree_snapshot(*roots) == before
    assert out["counts"]["claimed"] == 5 and out["counts"]["files"] == 2


def test_claims_are_identical_before_and_after_a_trim__w13(world):
    cwd9 = world.cwd(9, steps="Stage: spec\nLevel: none\n")
    cwd12 = world.cwd(12, steps="Stage: plan\nLevel: none\n")
    doc = doc_of(
        entry(9, launch_prompt=prompt(9, "none", "spec"), launch_cwd=cwd9),
        entry(12, launch_prompt=prompt(12, "none", "plan"), launch_cwd=cwd12),
    )
    for n in (101, 102, 103):  # launch-free failed entries, long past their backoff
        doc = record.fail(doc, n, "revalidation_transient", NOW - timedelta(days=1))
    put(world, "issue-9", 9, "result.md")
    store = record.init_state(world.state, NOW)
    store.save(doc)
    before = listing(world, True)
    trimmed, removed, _ = record.trim_store(doc, frozenset(), NOW, 0)
    assert removed == (101, 102, 103) and sorted(trimmed.entries) == [9, 12]
    store.save(trimmed)
    after = listing(world, True)
    assert after == before  # the same claimed entries, rows, files and counts
    assert before["counts"]["claimed"] == 2


# --- W13 stage 2: a compact row is listed as the claim it stands for (issue 821) -------

OLD = NOW - timedelta(days=40)  # old enough for a claimed entry to compact


def store_compacted(
    world: World, doc: record.StoreDoc
) -> tuple[record.StoreDoc, tuple]:
    """Save ``doc`` after compaction; return the compacted document and its issues."""
    compacted, done, _ = record.compact_store(doc, frozenset(), NOW, 0)
    if (world.state / "dispatch.json").exists():
        record.FileStore(world.state).save(compacted)
    else:
        record.init_state(world.state, NOW).save(compacted)
    return compacted, done


def test_a_compacted_claimed_entry_stays_in_the_listing_and_its_files_are_found__w13s2(
    world,
):
    doc = doc_of(
        entry(9, launch_prompt=prompt(9, "none", "plan"), updated_at=OLD),
        entry(12, launch_prompt=prompt(12, "none", "plan")),  # young
    )
    record.init_state(world.state, NOW).save(doc)
    put(world, "issue-9", 9, "result.md", "abc")
    put(world, "issue-12", 12, "result.md", "defg")
    before = listing(world, True)
    twelve = [r for r in before["unadopted"] if r["issue"] == 12]
    assert len(twelve) == 1  # the young neighbour is listed before the compaction
    files_before = json.dumps(before["files"], sort_keys=True)
    compacted, done = store_compacted(world, doc)
    assert done == (9,) and sorted(compacted.completed) == [9]
    assert 9 not in compacted.entries  # only a row is stored for issue 9
    after = listing(world, True)
    assert after["counts"]["claimed"] == before["counts"]["claimed"] == 2
    assert json.dumps(after["files"], sort_keys=True) == files_before
    assert [r["issue"] for r in after["files"]] == [9, 12]
    assert [r for r in after["unadopted"] if r["issue"] == 12] == twelve  # neighbour
    assert json.dumps(after["files"][1], sort_keys=True) == json.dumps(
        before["files"][1], sort_keys=True
    )


def test_a_turned_back_claim_without_a_kept_line_is_a_report_row__w13s2(world):
    doc = doc_of(entry(9, launch_prompt=prompt(9, "none", "plan"), updated_at=OLD))
    store_compacted(world, doc)
    out = listing(world, True)
    assert out["report"] == [{"issue": 9, "word": discover.LEVEL_UNKNOWN}]
    assert out["unadopted"] == out["governed"] == out["adopted"] == []
    assert out["counts"]["claimed"] == 1 and out["counts"]["report"] == 1


def test_a_turned_back_claim_with_a_kept_line_is_listed_by_it__w13s2(world):
    doc = doc_of(entry(9, launch_prompt=prompt(9, "none", "plan"), updated_at=OLD))
    store_compacted(world, doc)
    world.keep(n9=prompt(9, "full", "plan"))
    governed = listing(world, True)
    assert governed["report"] == [] and governed["unadopted"] == []
    [row] = governed["governed"]
    assert (row["issue"], row["level"], row["level_source"]) == (9, "full", "kept-line")
    world.keep(n9=prompt(9, "none", "plan"))
    unadopted = listing(world, True)
    assert unadopted["report"] == [] and unadopted["governed"] == []
    [row] = unadopted["unadopted"]
    assert (row["issue"], row["stage"], row["level_source"]) == (9, "plan", "kept-line")
    assert row["approval_event_id"] == 1009  # the row keeps the approval event
    assert row["ready"] is False  # no launch folder is known


def test_build_never_saves_the_store_it_expands__w13s2(world):
    doc = doc_of(entry(9, launch_prompt=prompt(9, "none", "plan"), updated_at=OLD))
    store_compacted(world, doc)
    path = world.state / "dispatch.json"
    before = (path.read_bytes(), path.stat().st_mtime_ns)
    listing(world, True)
    assert (path.read_bytes(), path.stat().st_mtime_ns) == before
    assert sorted(record.FileStore(world.state).load().completed) == [9]  # still a row
