"""Who made the claim: the watcher, or a person (issue 985)."""

from __future__ import annotations

import json
import socket
import subprocess
from dataclasses import replace
from datetime import datetime, timedelta, timezone
from pathlib import Path

import pytest
from click.testing import CliRunner

from superclaude.cli.issue_pipeline import discover
from superclaude.cli.issue_pipeline import handoff as ho
from superclaude.cli.issue_pipeline import start_mark as sm
from superclaude.cli.issue_pipeline.cli import issue_pipeline_group
from superclaude.cli.issue_watch import record
from tests.issue_pipeline.fake_watcher import LATER, put_watcher, watcher_entry
from tests.issue_pipeline.test_discover import World, doc_of
from tests.issue_pipeline.test_handoff_cli import INPUT_TEXT

ISSUE = 949
REPO = "IronbellyOrg/IronClaude"
STARTED = datetime(2026, 12, 1, 0, 0, 0, tzinfo=timezone.utc)
UNKNOWN_WARNING = "watcher-store-unreadable"
OLD = STARTED - timedelta(days=2)
SLACK = record.RETRY_ID_FUTURE_SLACK


def retried(state: str, reason: str) -> record.Entry:
    """An old launch whose retry was recorded at the claim start time."""
    return watcher_entry(
        1, state=state, pending_at=OLD, retry_at=STARTED, last_reason=reason
    )


@pytest.mark.parametrize(
    ("entry", "origin"),
    [
        (None, "manual"),
        (watcher_entry(1, state="pending"), "watcher"),
        (watcher_entry(1, state="launched"), "watcher"),
        (watcher_entry(1, state="unknown"), "watcher"),
        (watcher_entry(1, state="abandoned"), "watcher"),
        (watcher_entry(1, state="abandoned", launches=0, pending_at=None), "manual"),
        # The launch never started, so nothing was sent.
        (watcher_entry(1, state="abandoned", last_reason="spawn_error"), "manual"),
        (watcher_entry(1), "watcher"),
        (watcher_entry(1, updated_at=STARTED), "watcher"),
        (watcher_entry(1, updated_at=STARTED - timedelta(seconds=1)), "manual"),
        (watcher_entry(1, launches=0), "manual"),
        (watcher_entry(1, state="failed", launches=0), "manual"),
        # A launch explains only a claim that started soon after it.
        (watcher_entry(1, state="abandoned", pending_at=OLD), "manual"),
        (watcher_entry(1, state="unknown", pending_at=OLD), "manual"),
        (watcher_entry(1, pending_at=OLD), "manual"),
        # retry_at is also written when no retry was sent, so it proves no launch.
        (
            watcher_entry(1, state="unknown", pending_at=OLD, retry_at=STARTED),
            "manual",
        ),
        (
            watcher_entry(1, state="launched", pending_at=STARTED - record.LEASE),
            "watcher",
        ),
        (
            watcher_entry(
                1,
                state="launched",
                pending_at=STARTED - record.LEASE - timedelta(seconds=1),
            ),
            "manual",
        ),
        (watcher_entry(1, state="launched", pending_at=STARTED + SLACK), "watcher"),
        (
            watcher_entry(
                1, state="launched", pending_at=STARTED + SLACK + timedelta(seconds=1)
            ),
            "manual",
        ),
        # A retry that was sent explains a claim that started with it.
        (retried("launched", "retry_launched"), "watcher"),
        (retried("unknown", "retry_unknown"), "watcher"),
        (retried("unknown", "retry_started"), "watcher"),
        (retried("unknown", "retry_not_attempted"), "manual"),
        (retried("unknown", "retry_refused"), "manual"),
        (retried("unknown", "retry_spawn_error"), "manual"),
    ],
)
def test_claim_origin_one_case_per_branch(
    entry: record.Entry | None, origin: str
) -> None:
    assert discover.claim_origin(entry, STARTED) == origin


def test_a_failed_start_stays_manual_after_the_claim_marker_relabels_it() -> None:
    failed = watcher_entry(1, state="abandoned", last_reason="spawn_error")
    entry = record.mark_claimed(doc_of(failed), 1, LATER).entries[1]
    assert (entry.state, entry.launches) == ("claimed", 1)
    assert discover.claim_origin(entry, STARTED) == "manual"


def test_a_sent_retry_stays_the_watchers_after_the_claim_marker_relabels_it() -> None:
    sent = retried("launched", "retry_launched")
    entry = record.mark_claimed(doc_of(sent), 1, LATER).entries[1]
    assert (entry.state, entry.launches) == ("claimed", 1)
    assert discover.claim_origin(entry, STARTED) == "watcher"


@pytest.fixture
def home(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> Path:
    path = tmp_path / "home"
    path.mkdir()
    monkeypatch.setenv("HOME", str(path))
    monkeypatch.delenv("XDG_STATE_HOME", raising=False)
    return path


@pytest.fixture
def folder(tmp_path: Path) -> Path:
    path = tmp_path / str(ISSUE)
    path.mkdir()
    return path


@pytest.fixture
def inputs(tmp_path: Path) -> dict[str, Path]:
    files = {}
    for name, text in INPUT_TEXT.items():
        path = tmp_path / name
        path.write_text(text)
        files[name] = path
    return files


def create(folder: Path, inputs: dict[str, Path], **over: str | None) -> dict:
    opts: dict[str, object] = {
        "--repo": REPO,
        "--level": "worktree",
        "--outcome": "ready",
        "--path": "/wt/issue-949",
        "--branch": "me/issue-949",
        "--claim-started-at": "2026-12-01T00:00:00Z",
        "--launch-prompt": inputs["launch-prompt.md"],
        "--next-steps": inputs["next-steps.md"],
        "--issue-summary": inputs["issue-summary.md"],
    }
    opts.update(over)
    args = ["handoff-create", str(folder), "--issue", str(ISSUE)]
    for key, value in opts.items():
        if value is not None:
            args += [key, str(value)]
    res = CliRunner().invoke(issue_pipeline_group, args)
    out = json.loads(res.output)
    # a blocked result prints its JSON and exits 1
    assert res.exit_code == (1 if out["status"] == "blocked" else 0), res.output
    return out


def stored(folder: Path) -> dict:
    (doc,) = ho.read_all(folder)
    return doc


def test_a_watcher_launched_claim_is_written_ready_as_before(
    home: Path, folder: Path, inputs: dict[str, Path]
) -> None:
    put_watcher(home, REPO, watcher_entry(ISSUE))
    out = create(folder, inputs)
    assert set(out) == {"status", "state", "revision", "reason", "handoff_id"}
    assert out["status"] == "written"
    assert (stored(folder)["outcome"], stored(folder)["reason"]) == ("ready", None)


def test_the_generated_config_of_the_repository_is_found(
    home: Path, folder: Path, inputs: dict[str, Path]
) -> None:
    name = "issue-watch.d/IronClaude.json"
    put_watcher(home, REPO, watcher_entry(ISSUE), name=name)
    create(folder, inputs)
    assert stored(folder)["outcome"] == "ready"


def test_a_typed_claim_is_written_blocked_manual_claim_with_the_same_facts(
    home: Path, folder: Path, inputs: dict[str, Path], tmp_path: Path
) -> None:
    put_watcher(home, REPO)  # a readable store that knows nothing of the issue
    out = create(folder, inputs)
    assert (out["status"], out["outcome"], out["record_reason"], out["start_mark"]) == (
        "written",
        "blocked",
        "manual-claim",
        None,
    )
    assert "warning" not in out
    blocked = stored(folder)
    assert (blocked["outcome"], blocked["reason"], blocked["state"]) == (
        "blocked",
        "manual-claim",
        "handed-off",
    )
    other = tmp_path / "watched" / str(ISSUE)
    other.mkdir(parents=True)
    put_watcher(home, REPO, watcher_entry(ISSUE))
    create(other, inputs)
    ready = stored(other)
    for key in ("worktree_path", "branch", "level", "stage", "inputs"):
        assert blocked[key] == ready[key], key


def _no_config(home: Path) -> None:
    return None


def _bad_config(home: Path) -> None:
    put_watcher(home, REPO, watcher_entry(ISSUE))
    (home / ".config/superclaude/issue-watch.json").write_text("{")


def _other_repository(home: Path) -> None:
    put_watcher(home, "IronbellyOrg/Other", watcher_entry(ISSUE))


def _no_store(home: Path) -> None:
    state = put_watcher(home, REPO, watcher_entry(ISSUE))
    (state / record.STORE_FILE).unlink()


def _bad_store(home: Path) -> None:
    state = put_watcher(home, REPO, watcher_entry(ISSUE))
    (state / record.STORE_FILE).write_text("{}")


@pytest.mark.parametrize(
    "fault", [_no_config, _bad_config, _other_repository, _no_store, _bad_store]
)
def test_any_fault_in_the_config_or_store_gives_manual_claim_with_a_warning(
    home: Path, folder: Path, inputs: dict[str, Path], fault
) -> None:
    fault(home)
    out = create(folder, inputs)
    assert (out["outcome"], out["record_reason"], out["warning"]) == (
        "blocked",
        "manual-claim",
        UNKNOWN_WARNING,
    )
    assert stored(folder)["reason"] == "manual-claim"


@pytest.mark.parametrize("owner", ["hand", "coordinator", "invalid"])
def test_an_existing_mark_is_named_at_once(
    home: Path, folder: Path, inputs: dict[str, Path], tmp_path: Path, owner: str
) -> None:
    put_watcher(home, REPO)
    now = "2026-12-01T00:00:00Z"
    if owner == "coordinator":
        sm.create(sm.coordinator_mark(REPO, ISSUE, str(tmp_path), now))
    else:
        sm.create(sm.hand_mark(REPO, ISSUE, "a" * 32, "/wt/issue-949", now))
        if owner == "invalid":
            sm.mark_path(REPO, ISSUE).write_text("{")
    assert create(folder, inputs)["start_mark"] == owner


@pytest.mark.parametrize("outcome", ["failed", "blocked"])
def test_failed_and_blocked_calls_are_unchanged(
    home: Path, folder: Path, inputs: dict[str, Path], outcome: str
) -> None:
    out = create(folder, inputs, **{"--outcome": outcome, "--reason": "w-some-code"})
    assert set(out) == {"status", "state", "revision", "reason", "handoff_id"}
    assert (stored(folder)["outcome"], stored(folder)["reason"]) == (
        outcome,
        "w-some-code",
    )


def test_a_rerun_whose_classification_changed_is_a_collision_and_writes_nothing(
    home: Path, folder: Path, inputs: dict[str, Path]
) -> None:
    put_watcher(home, REPO)
    create(folder, inputs)
    before = {p: p.read_bytes() for p in (folder / "handoff").glob("*.json")}
    again = create(folder, inputs)
    assert again["status"] == "already"
    put_watcher(home, REPO, watcher_entry(ISSUE))
    out = create(folder, inputs)
    assert (out["status"], out["reason"]) == ("blocked", "handoff-id-collision")
    assert {p: p.read_bytes() for p in before} == before


def test_a_call_that_writes_no_record_prints_no_rewrite_keys(
    home: Path, folder: Path, inputs: dict[str, Path]
) -> None:
    put_watcher(home, REPO, watcher_entry(ISSUE))
    create(folder, inputs)  # stored ready
    put_watcher(home, REPO)  # now judged manual: a collision with the ready record
    plain = {"status", "state", "revision", "reason", "handoff_id"}
    collided = create(folder, inputs)
    assert collided["reason"] == "handoff-id-collision"
    assert set(collided) == plain
    held = create(folder, inputs, **{"--claim-started-at": "2026-12-02T00:00:00Z"})
    assert held["reason"] == "handoff-open"
    assert set(held) == plain
    assert stored(folder)["outcome"] == "ready"


def test_a_blocked_claim_with_no_start_time_does_not_reuse_a_manual_claim(
    home: Path, folder: Path, inputs: dict[str, Path]
) -> None:
    """A manual claim is a rewritten ready claim, not a failed one to retry."""
    put_watcher(home, REPO)
    create(folder, inputs)
    no_ready_facts: dict[str, str | None] = {
        "--path": None,
        "--branch": None,
        "--claim-started-at": None,
        "--launch-prompt": None,
        "--next-steps": None,
        "--issue-summary": None,
    }
    out = create(
        folder,
        inputs,
        **{"--outcome": "blocked", "--reason": "w-some-code"},
        **no_ready_facts,
    )
    assert (out["status"], out["reason"]) == ("blocked", "handoff-open")


@pytest.mark.parametrize(
    "started", ["2026-02-30T00:00:00Z", "2026-12-01T00:00:60Z", "yesterday"]
)
def test_a_claim_time_that_is_not_a_time_is_bad_claim_and_writes_nothing(
    home: Path, folder: Path, inputs: dict[str, Path], started: str
) -> None:
    args = ["handoff-create", str(folder), "--issue", str(ISSUE), "--repo", REPO]
    args += ["--level", "worktree", "--outcome", "ready", "--path", "/wt/issue-949"]
    args += ["--branch", "me/issue-949", "--claim-started-at", started]
    for name, path in inputs.items():
        args += [f"--{name.removesuffix('.md')}", str(path)]
    res = CliRunner().invoke(issue_pipeline_group, args)
    assert (res.exit_code, res.output.strip()) == (1, "refused:bad-claim")
    assert not (folder / "handoff").exists()


def test_the_classification_only_reads(
    home: Path,
    folder: Path,
    inputs: dict[str, Path],
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    state = put_watcher(home, REPO, watcher_entry(ISSUE))

    def snapshot() -> dict:
        return {
            str(p): (p.stat().st_mtime_ns, p.read_bytes() if p.is_file() else None)
            for p in sorted([*state.rglob("*"), *(home / ".config").rglob("*")])
        }

    def refuse(*_args: object, **_kwargs: object) -> None:
        raise AssertionError("no process and no network call")

    before = snapshot()
    monkeypatch.setattr(subprocess, "Popen", refuse)
    monkeypatch.setattr(socket, "socket", refuse)
    create(folder, inputs)
    assert snapshot() == before
    assert stored(folder)["outcome"] == "ready"


def test_a_settled_manual_claim_lets_the_next_claim_write_a_handoff(
    home: Path, folder: Path, inputs: dict[str, Path]
) -> None:
    put_watcher(home, REPO)
    first = create(folder, inputs)
    later = {"--claim-started-at": "2026-12-02T00:00:00Z"}
    held = create(folder, inputs, **later)
    assert (held["status"], held["reason"]) == ("blocked", "handoff-open")
    ho.mark(folder, first["handoff_id"], 1, "settled", {})
    assert create(folder, inputs, **later)["status"] == "written"


def test_pending_list_reports_a_never_launched_claim_and_no_other(
    tmp_path: Path,
) -> None:
    world = World(tmp_path)
    typed = watcher_entry(1, launches=0, consumed_at=None, pending_at=None)
    launched = watcher_entry(2, launch_prompt="/sc:issue --claim 2 --pipeline full")
    out = world.run(typed, launched)
    assert {"issue": 1, "word": "manual-claim"} in out["report"]
    listed = [r["issue"] for k in ("unadopted", "governed") for r in out[k]]
    assert 1 not in listed and listed == [2]


def test_a_compacted_watcher_claim_is_listed_as_before(tmp_path: Path) -> None:
    world = World(tmp_path)
    row = record.Completed(kind="claimed", since=LATER, floor=LATER)
    doc = record.expand_completed(replace(doc_of(), completed={3: row}))
    rebuilt = doc.entries[3]
    assert (rebuilt.launches, rebuilt.pending_at) == (0, LATER)
    out = discover.claims(doc, world.state, world.approvals)
    # listed by its level as before this change (no prompt is kept: level-unknown)
    assert out["report"] == [{"issue": 3, "word": "level-unknown"}]
