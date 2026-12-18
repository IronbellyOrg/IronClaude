"""The streaming reader, the source lookups, the mirror copy, the operator repair, the retire copy
and the ``source_retired`` lines of the decision ledger (issue 989, Tasks 3, 15, 16 and 17).

Every test writes under ``tmp_path``; the ``root`` fixture asserts it (M-7). The git reads are
made by a fake runner, except one test that runs the real runner on a throwaway repository. The
mirror tests pass a controllable clock into ``copy_mirror`` and never sleep.
"""

from __future__ import annotations

import contextlib
import errno
import hashlib
import json
import os
import shutil
import stat
import subprocess
import time
from datetime import datetime, timezone
from pathlib import Path

import pytest
from click.testing import CliRunner

from superclaude.cli.asks import decision_commands, decision_ingest
from superclaude.cli.asks import decision_store as ds
from superclaude.cli.asks import module as ask_module
from superclaude.cli.asks.commands import asks_group
from superclaude.cli.asks.decision_fold import Fold, fold
from superclaude.cli.asks.decision_record import (
    MAX_EVENT_BYTES,
    build_event_id,
    evidence_ref,
)
from superclaude.cli.asks.decision_store import (
    Checkout,
    Failure,
    ReadResult,
    Source,
    append,
    coordinator_checkout,
    read_registered,
    read_source,
    registered_sources,
)
from superclaude.cli.asks.policy import ASK_ROOT_GIT, ASK_WORKTREE_GIT
from superclaude.cli.engine.allowlist import ArgvRejected, check
from superclaude.cli.engine.contract import ModuleContext
from tests.asks.test_decision_append import AT, BY, answered, asked

ORIGIN = "https://github.com/IronbellyOrg/IronClaude.git\n"


@pytest.fixture
def root(tmp_path: Path) -> Path:
    path = tmp_path / "worktrees"
    path.mkdir()
    assert (
        tmp_path.resolve() in path.resolve().parents
    )  # every writable root is temporary
    return path


def source_file(root: Path, name: str = "issue-989") -> Path:
    return root / name / ".dev" / "decisions" / f"{name}.jsonl"


def porcelain(*entries: tuple[Path, str | None]) -> str:
    """``git worktree list --porcelain`` output; ``None`` is a detached head, ``bare`` a bare repo."""
    blocks = []
    for path, branch in entries:
        lines = [f"worktree {path}"]
        if branch == "bare":
            lines.append("bare")
        else:
            lines.append("HEAD 0123456789abcdef0123456789abcdef01234567")
            lines.append(
                "detached" if branch is None else f"branch refs/heads/{branch}"
            )
        blocks.append("\n".join(lines))
    return "\n\n".join(blocks) + "\n"


class FakeGit:
    """A git runner that answers the two reads of the lookups and keeps every argv it saw."""

    def __init__(
        self, listing: str | int, origins: dict[Path, str | int] | None = None
    ):
        self.listing = listing
        self.origins = origins or {}
        self.seen: list[list[str]] = []

    def __call__(self, argv: list[str]) -> tuple[int, str]:
        self.seen.append(list(argv))
        assert argv[0] == "-C" and argv[1].startswith("/")
        if argv[2:] == ["worktree", "list", "--porcelain"]:
            return (1, "") if isinstance(self.listing, int) else (0, self.listing)
        assert argv[2:] == ["remote", "get-url", "origin"]
        answer = self.origins.get(Path(argv[1]), ORIGIN)
        return (1, "") if isinstance(answer, int) else (0, answer)


# ------------------------------------------------------------------ lookups


def test_registered_sources_come_from_the_worktree_list_and_name_their_files(root):
    main, a, b = root / "IronClaude", root / "issue-989", root / "issue-7"
    git = FakeGit(
        porcelain(
            (main, "master"),
            (a, "ironbelly/issue-989"),
            (b, None),
            (root / "bare.git", "bare"),
        )
    )

    found = registered_sources(git, main)

    assert [(s.name, s.root, s.branch) for s in found] == [
        ("IronClaude", main, "master"),
        ("issue-989", a, "ironbelly/issue-989"),
        ("issue-7", b, None),
    ]
    assert found[1].path == a / ".dev" / "decisions" / "issue-989.jsonl"
    # one read, exactly the template of the allowlist
    assert git.seen == [["-C", str(main), "worktree", "list", "--porcelain"]]
    check(ASK_WORKTREE_GIT, git.seen[0])


def test_registered_sources_ignore_relative_paths_and_report_an_unreadable_list(root):
    odd = "worktree relative/path\nHEAD 0123\nbranch refs/heads/x\n"
    assert registered_sources(FakeGit(odd), root) == []
    assert registered_sources(FakeGit(1), root) == Failure("worktree_list_failed")


def test_sources_are_never_read_from_asks_json_keys(root):
    state = root / "asks.json"
    state.write_text(json.dumps({"asks": {"ask_x": {"worktree": str(root / "ghost")}}}))
    found = registered_sources(FakeGit(porcelain((root / "one", "x"))), root)
    assert [s.name for s in found] == ["one"]


def test_one_coordinator_checkout_is_found(root):
    main, coord = root / "IronClaude", root / "Coordinator"
    git = FakeGit(
        porcelain((main, "master"), (coord, "Coordinator"), (root / "w", "w"))
    )

    found = coordinator_checkout(git, main)

    assert found == Checkout(coord)
    assert found.source_path == coord / ".dev" / "decisions" / "Coordinator.jsonl"
    for argv in git.seen:  # only the two allowed -C reads
        assert argv[:2] == ["-C", argv[1]]
        try:
            check(ASK_WORKTREE_GIT, argv)
        except ArgvRejected:
            check(ASK_ROOT_GIT, argv)


def test_no_coordinator_checkout_is_missing(root):
    git = FakeGit(porcelain((root / "main", "master"), (root / "w", "issue-1")))
    assert coordinator_checkout(git, root / "main") == Failure(
        "coordinator_checkout_missing"
    )


@pytest.mark.parametrize("branch", ["coordinator", "ironbelly/Coordinator", None])
def test_a_branch_mismatch_is_missing(root, branch):
    git = FakeGit(porcelain((root / "main", "master"), (root / "Coordinator", branch)))
    assert coordinator_checkout(git, root / "main") == Failure(
        "coordinator_checkout_missing"
    )


def test_two_coordinator_checkouts_are_ambiguous(root):
    git = FakeGit(
        porcelain(
            (root / "main", "master"),
            (root / "Coordinator", "Coordinator"),
            (root / "Coordinator-2", "Coordinator"),
        )
    )
    assert coordinator_checkout(git, root / "main") == Failure(
        "coordinator_checkout_ambiguous"
    )


def test_a_checkout_of_another_project_is_not_the_coordinator(root):
    main, other, mine = root / "main", root / "other-Coordinator", root / "Coordinator"
    other_origin = "https://github.com/IronbellyOrg/SomethingElse.git\n"
    git = FakeGit(
        porcelain((main, "master"), (other, "Coordinator")),
        {other: other_origin},
    )
    assert coordinator_checkout(git, main) == Failure("coordinator_checkout_missing")
    # with the right one beside it, the other project's checkout is ignored, not ambiguous
    git = FakeGit(
        porcelain((main, "master"), (other, "Coordinator"), (mine, "Coordinator")),
        {other: other_origin},
    )
    assert coordinator_checkout(git, main) == Checkout(mine)


def test_an_unreadable_origin_or_list_is_a_named_failure(root):
    main, coord = root / "main", root / "Coordinator"
    listing = porcelain((main, "master"), (coord, "Coordinator"))
    assert coordinator_checkout(FakeGit(listing, {main: 1}), main) == Failure(
        "origin_unreadable"
    )
    assert coordinator_checkout(FakeGit(listing, {coord: 1}), main) == Failure(
        "coordinator_checkout_missing"
    )
    assert coordinator_checkout(FakeGit(1), main) == Failure("worktree_list_failed")


def test_the_real_runner_reads_a_throwaway_repository(root):
    repo, coord = root / "main", root / "Coordinator"
    env = {
        **os.environ,
        "GIT_AUTHOR_NAME": "t",
        "GIT_AUTHOR_EMAIL": "t@example.invalid",
        "GIT_COMMITTER_NAME": "t",
        "GIT_COMMITTER_EMAIL": "t@example.invalid",
        "GIT_CONFIG_GLOBAL": os.devnull,
        "GIT_CONFIG_SYSTEM": os.devnull,
    }

    def git(*args: str) -> None:
        subprocess.run(
            ["git", *args], cwd=repo, env=env, check=True, capture_output=True
        )

    repo.mkdir()
    git("init", "-q", "-b", "master")
    git("remote", "add", "origin", "https://github.com/IronbellyOrg/IronClaude.git")
    git("commit", "-q", "--allow-empty", "-m", "start")
    git("worktree", "add", "-q", "-b", "Coordinator", str(coord))

    found = registered_sources(ds.default_git_runner, repo)
    assert isinstance(found, list)
    assert {s.name: s.branch for s in found} == {
        "main": "master",
        "Coordinator": "Coordinator",
    }
    assert coordinator_checkout(ds.default_git_runner, repo) == Checkout(
        coord.resolve()
    )


def test_the_default_runner_refuses_an_argv_outside_the_allowlist_before_any_process(
    monkeypatch,
):
    def fail(*args, **kw):
        raise AssertionError("a process was started")

    monkeypatch.setattr(ds.subprocess, "run", fail)
    for argv in (
        ["worktree", "list", "--porcelain"],  # no -C
        ["-C", "relative", "worktree", "list", "--porcelain"],
        ["-C", "/x", "worktree", "list"],
        ["-C", "/x", "worktree", "add", "/y"],
        ["-C", "/x", "worktree", "prune"],
        ["-C", "/x", "status"],
        ["-C", "/x", "worktree", "list", "--porcelain", "-z"],
    ):
        with pytest.raises(ArgvRejected):
            ds.default_git_runner(argv)


def test_the_default_runner_turns_a_start_failure_into_a_failed_read(monkeypatch):
    def broken(*args, **kw):
        raise FileNotFoundError("git")

    monkeypatch.setattr(ds.subprocess, "run", broken)
    assert ds.default_git_runner(["-C", "/x", "worktree", "list", "--porcelain"]) == (
        -1,
        "",
    )


# ------------------------------------------------------------------- reader


def line(event: dict) -> bytes:
    body = {"v": 1, "at": AT, "by": BY, **event}
    return json.dumps(body, separators=(",", ":")).encode() + b"\n"


def flagged_torn(offset: int) -> dict:
    return {
        "event": "flagged",
        "event_id": build_event_id(
            "flagged", reason="torn_tail", source="issue-989.jsonl", ref=offset
        ),
        "ask_id": None,
        "reason": "torn_tail",
        "candidates": [],
        "words": None,
        "evidence": None,
        "offset": offset,
    }


def repaired(valid_bytes: int) -> dict:
    return {
        "event": "repaired",
        "event_id": build_event_id("repaired", source="issue-989.jsonl", time=AT),
        "ask_id": None,
        "source": "issue-989.jsonl",
        "evidence_copy": "/tmp/evidence-copy",
        "valid_bytes": valid_bytes,
    }


def test_a_missing_file_is_an_empty_ledger(root):
    got = read_source(source_file(root))
    assert (got.events, got.problems, got.bytes_read, got.damage) == ([], [], 0, [])
    assert got.fragment is None and got.file_problems == []


def test_the_reader_returns_events_with_their_byte_offsets(root):
    path = source_file(root)
    first = append(path, asked(0), by=BY)
    second = append(path, asked(1), by=BY)

    got = read_source(path)

    assert [e["event_id"] for e in got.events] == [
        first.event["event_id"],
        second.event["event_id"],
    ]
    assert got.offsets == [first.offset, second.offset]
    assert got.bytes_read == path.stat().st_size
    assert got.problems == [] and got.damage == [] and got.fragment is None


def test_a_malformed_terminated_line_is_damage_and_never_an_empty_result(root):
    path = source_file(root)
    path.parent.mkdir(parents=True)
    good = line(asked(0))
    path.write_bytes(b"this is not json\n" + good + b'{"v":1,"event":"asked"}\n' + good)

    got = read_source(path)

    assert [p.reason for p in got.problems] == [
        "not_json",
        "missing_field:event_id",
    ]
    assert [p.offset for p in got.problems] == [
        0,
        len(b"this is not json\n") + len(good),
    ]
    assert (
        got.problems == got.damage
    )  # no flag covers either: the view fails with damaged_source
    assert len(got.events) == 2  # the valid lines around the damage are still read
    assert got.bytes_read == path.stat().st_size


def test_a_first_line_that_is_malformed_stays_damage_even_if_alone(root):
    path = source_file(root)
    path.parent.mkdir(parents=True)
    path.write_bytes(b"{\n")
    got = read_source(path)
    assert got.events == [] and [p.reason for p in got.damage] == ["not_json"]


def test_a_final_fragment_without_lf_is_uncommitted_bytes_not_damage(root):
    path = source_file(root)
    path.parent.mkdir(parents=True)
    good = line(asked(0))
    path.write_bytes(good + b'{"v":1,"event":"ask')

    got = read_source(path)

    assert len(got.events) == 1
    assert got.problems == [] and got.damage == []
    assert got.fragment == len(good) and got.bytes_read == len(good)


def test_a_one_line_file_with_only_a_fragment_is_a_tail_not_damage(root):
    path = source_file(root)
    path.parent.mkdir(parents=True)
    path.write_bytes(b'{"v":1,"event":"ask')
    got = read_source(path)
    assert (got.events, got.problems, got.damage) == ([], [], [])
    assert got.fragment == 0 and got.bytes_read == 0


def test_a_fragment_that_a_torn_tail_flag_names_is_acknowledged(root):
    path = source_file(root)
    first = append(path, asked(0), by=BY)
    fragment = path.stat().st_size
    with open(path, "ab") as handle:
        handle.write(b'{"v":1,"event":"ans')  # a crash in the middle of a line
    append(path, asked(1), by=BY)  # writes LF, the flag, then its own event

    got = read_source(path)

    assert [p.offset for p in got.problems] == [
        fragment
    ]  # listed, so the view can show it
    assert got.covered == {fragment}
    assert got.damage == [] and got.fragment is None
    flags = [e for e in got.events if e["event"] == "flagged"]
    assert [(f["reason"], f["offset"]) for f in flags] == [("torn_tail", fragment)]
    assert first.offset == 0 and len(got.events) == 3


def test_a_torn_flag_at_another_offset_does_not_acknowledge_damage(root):
    path = source_file(root)
    path.parent.mkdir(parents=True)
    bad = b"garbage\n"
    path.write_bytes(bad + line(flagged_torn(3)))  # names an offset where no problem is
    got = read_source(path)
    assert [p.offset for p in got.damage] == [0]


def test_a_repaired_range_acknowledges_the_problems_inside_it(root):
    path = source_file(root)
    path.parent.mkdir(parents=True)
    good = line(asked(0))
    bad = b"garbage\n"
    inside = good + bad  # valid prefix, then a bad line, then the repair record
    path.write_bytes(inside + line(repaired(len(good))))
    got = read_source(path)
    assert [p.offset for p in got.problems] == [len(good)]
    assert got.damage == [] and got.covered == {len(good)}
    # a problem before the validated prefix is not covered
    path.write_bytes(bad + good + line(repaired(len(bad) + len(good))))
    assert [p.offset for p in read_source(path).damage] == [0]
    # nor is one after the repaired line
    path.write_bytes(good + line(repaired(len(good))) + bad)
    assert [p.offset for p in read_source(path).damage] == [
        len(good) + len(line(repaired(len(good))))
    ]


def test_a_higher_version_is_skipped_and_counted_but_is_not_damage(root):
    path = source_file(root)
    path.parent.mkdir(parents=True)
    newer = json.dumps({"v": 2, "event": "future", "anything": 1}).encode() + b"\n"
    path.write_bytes(line(asked(0)) + newer)
    got = read_source(path)
    assert len(got.events) == 1
    assert [p.reason for p in got.problems] == ["newer_version"]
    assert got.skipped_newer == 1 and got.damage == []


def test_a_line_past_the_event_cap_is_one_problem_and_the_reader_goes_on(root):
    path = source_file(root)
    path.parent.mkdir(parents=True)
    good = line(asked(0))
    huge = b'{"v":1,"pad":"' + b"x" * (3 * MAX_EVENT_BYTES) + b'"}\n'
    path.write_bytes(good + huge + good)

    got = read_source(path)

    assert [(p.offset, p.reason) for p in got.problems] == [(len(good), "oversized")]
    assert len(got.events) == 2 and got.bytes_read == path.stat().st_size


def test_a_huge_final_fragment_is_a_tail_and_a_line_at_the_cap_is_a_problem_from_the_validator(
    root,
):
    path = source_file(root)
    path.parent.mkdir(parents=True)
    good = line(asked(0))
    path.write_bytes(good + b"y" * (2 * MAX_EVENT_BYTES))  # no LF at the end
    got = read_source(path)
    assert got.fragment == len(good) and got.problems == []
    # exactly the cap plus one byte of content, then LF: refused by the format check
    path.write_bytes(good + b"z" * (MAX_EVENT_BYTES + 1) + b"\n")
    got = read_source(path)
    assert [p.reason for p in got.problems] == ["oversized"]


def test_bytes_that_are_not_utf8_are_a_problem_of_their_line(root):
    path = source_file(root)
    path.parent.mkdir(parents=True)
    path.write_bytes(b"\xff\xfe\n" + line(asked(0)))
    got = read_source(path)
    assert [p.reason for p in got.problems] == ["not_utf8"] and len(got.events) == 1


def test_an_unreadable_source_is_a_file_level_problem_not_an_empty_ledger(root):
    path = source_file(root)
    path.mkdir(parents=True)  # a folder where the file should be
    got = read_source(path)
    assert got.events == [] and got.damage == []
    assert [p.reason for p in got.file_problems] == ["unreadable:EISDIR"]


# --------------------------------------------------- mirrors and missing files


def test_a_source_never_created_reads_as_an_empty_ledger(root):
    coord = Checkout(root / "Coordinator")
    src = Source("issue-989", root / "issue-989")
    got = read_registered(src, coord)
    assert isinstance(got, ReadResult)
    assert (got.events, got.problems, got.damage) == ([], [], [])
    assert read_registered(src, None).problems == []


def test_a_source_that_exists_is_read_as_it_is(root):
    src = Source("issue-989", root / "issue-989")
    append(src.path, asked(0), by=BY)
    assert len(read_registered(src, Checkout(root / "Coordinator")).events) == 1


@pytest.mark.parametrize("mirror", ["issue-989.jsonl", "issue-989.0a1b2c3d.jsonl"])
def test_a_mirror_without_its_source_is_missing_evidence_never_empty(root, mirror):
    coord = Checkout(root / "Coordinator")
    src = Source("issue-989", root / "issue-989")
    coord.folder.mkdir(parents=True)
    (coord.folder / mirror).write_bytes(line(asked(0)))

    got = read_registered(src, coord)

    assert got.events == []
    assert [(p.reason, p.source) for p in got.problems] == [
        ("missing_source", str(src.path))
    ]
    assert [p.reason for p in got.file_problems] == ["missing_source"]
    assert got.damage == []  # it is not an unreadable line: its own exit reason applies


def test_a_mirror_of_another_worktree_does_not_count(root):
    coord = Checkout(root / "Coordinator")
    coord.folder.mkdir(parents=True)
    for name in ("issue-9890.jsonl", "issue-989.extra.jsonl", "xissue-989.jsonl"):
        (coord.folder / name).write_bytes(b"")
    assert (
        read_registered(Source("issue-989", root / "issue-989"), coord).problems == []
    )


def test_the_coordinators_own_source_has_no_mirror(root):
    coord = Checkout(root / "Coordinator")
    coord.folder.mkdir(parents=True)
    own = Source("Coordinator", coord.root)
    assert own.path == coord.source_path
    assert read_registered(own, coord).problems == []


# ------------------------------------------------------------- the mirror copy
# Check O of the requirements (14.3): a grown source reaches its mirror, a non-prefix mirror is kept,
# a repair re-copy renames the old mirror, a reused name gets a hash suffix, the folder only warns.

STAMP_NOW = datetime(2026, 12, 18, 10, 15, 0, tzinfo=timezone.utc)
PLENTY = lambda: 100.0  # noqa: E731  (a clock with all the time in the world)


class Clock:
    """The remaining module time, as a function of how often it has been asked (never sleeps)."""

    def __init__(self, *answers: float, then: float):
        self.answers = list(answers)
        self.then = then
        self.asked = 0

    def __call__(self) -> float:
        self.asked += 1
        return self.answers.pop(0) if self.answers else self.then


class World:
    """One registered worktree, a Coordinator checkout, and helpers over their files."""

    def __init__(self, base: Path):
        self.base = base
        self.coord = Checkout(base / "Coordinator")
        self.src = Source("issue-989", base / "issue-989")

    def worktree(self, name: str) -> Source:
        return Source(name, self.base / name)

    @property
    def mirror(self) -> Path:
        return self.coord.folder / "issue-989.jsonl"

    def grow(self, *numbers: int, src: Source | None = None) -> None:
        for n in numbers:
            result = append((src or self.src).path, asked(n), by=BY)
            assert result.status == "appended"

    def copy(self, remaining=PLENTY, src: Source | None = None, **kw) -> ds.CopyResult:
        kw.setdefault("now", STAMP_NOW)
        return ds.copy_mirror(src or self.src, self.coord, remaining, **kw)

    def folder_names(self) -> list[str]:
        return sorted(p.name for p in self.coord.folder.iterdir())


@pytest.fixture
def world(root: Path) -> World:
    made = World(root)
    for folder in (made.coord.root, made.src.root):
        assert (
            root.resolve() in folder.resolve().parents
        )  # every writable root is temporary
    return made


def digest_of(path: Path) -> str:
    return hashlib.sha256(path.read_bytes().split(b"\n", 1)[0]).hexdigest()


def test_the_reserve_is_a_named_constant_of_at_least_five_seconds():
    assert ds.MIRROR_RESERVE_S >= 5.0
    assert ask_module.REASON_MIRROR_DIVERGED == ds.MIRROR_DIVERGED == "mirror_diverged"
    assert ask_module.REASON_MIRROR_PENDING == ds.MIRROR_PENDING == "mirror_pending"


def test_a_grown_source_reaches_its_mirror_within_one_tick(world):
    world.grow(0, 1)

    first = world.copy()

    assert (first.status, first.mirror, first.reason) == ("copied", world.mirror, None)
    assert world.mirror.read_bytes() == world.src.path.read_bytes()
    assert stat.S_IMODE(world.mirror.stat().st_mode) == 0o600
    assert stat.S_IMODE(world.coord.folder.stat().st_mode) == 0o700
    # nothing new: nothing written
    held = world.mirror.stat().st_mtime_ns
    again = world.copy()
    assert again.status == "current" and world.mirror.stat().st_mtime_ns == held
    # growth reaches the mirror at the next call, as a byte prefix extension
    world.grow(2)
    assert world.copy().status == "copied"
    assert world.mirror.read_bytes() == world.src.path.read_bytes()
    assert world.folder_names() == [
        "decisions.lock",
        "issue-989.jsonl",
    ]  # no temporary file left


def test_resolved_events_stay_in_the_mirror(world):
    world.grow(0)
    assert append(world.src.path, answered("approved"), by=BY).ok
    world.copy()

    got = read_source(world.mirror)

    assert [e["event"] for e in got.events] == ["asked", "answered"]
    assert got.events[1]["answer"] == "approved"
    assert got.problems == []


def test_an_unterminated_final_fragment_is_neither_copied_nor_compared(world):
    world.grow(0)
    committed = world.src.path.read_bytes()
    with open(world.src.path, "ab") as handle:
        handle.write(b'{"v":1,"event":"ask')  # a crash in the middle of a line

    first = world.copy()

    assert first.status == "copied" and world.mirror.read_bytes() == committed
    # the fragment makes the file longer than the mirror, which is neither a change nor a divergence
    assert world.copy().status == "current"
    # a mirror that holds the whole committed prefix is never "not a prefix" because of the fragment
    assert world.mirror.read_bytes() == committed


def test_a_source_that_is_only_a_fragment_or_empty_or_never_created_has_no_mirror(
    world,
):
    assert world.copy().status == "current"  # never created: an empty ledger
    world.src.path.parent.mkdir(parents=True)
    world.src.path.write_bytes(b"")
    assert world.copy().status == "current"
    world.src.path.write_bytes(b'{"v":1,"event":"ask')
    assert world.copy().status == "current"
    assert not world.coord.folder.exists()


def test_a_mirror_that_is_not_a_byte_prefix_is_kept_and_reported(world):
    world.grow(0, 1)
    first_line = world.src.path.read_bytes().split(b"\n", 1)[0] + b"\n"
    world.coord.folder.mkdir(parents=True)
    world.mirror.write_bytes(first_line + b'{"someone":"edited the mirror"}\n')
    before = world.mirror.read_bytes()

    got = world.copy()

    assert (got.status, got.reason, got.mirror) == (
        "diverged",
        "mirror_diverged",
        world.mirror,
    )
    assert got.renamed is None
    assert world.mirror.read_bytes() == before  # kept, untouched
    assert world.folder_names() == ["decisions.lock", "issue-989.jsonl"]
    # a mirror longer than its source is not a prefix either
    world.mirror.write_bytes(world.src.path.read_bytes() + b'{"extra":1}\n')
    assert world.copy().reason == "mirror_diverged"


def damaged_then_repaired(world) -> bytes:
    """Copy a source with a damaged interior line, then repair it the way ``repair`` leaves it:
    the valid prefix, the replayed input, a ``repaired`` event. Returns the mirror made before."""
    world.grow(0)
    with open(world.src.path, "ab") as handle:
        handle.write(b"garbage\n")
    world.grow(1)
    assert world.copy().status == "copied"
    old = world.mirror.read_bytes()
    prefix = old.split(b"\n", 1)[0] + b"\n"
    world.src.path.write_bytes(prefix)
    world.grow(1)
    assert append(world.src.path, repaired(len(prefix)), by=BY).ok
    return old


def test_after_a_repaired_event_the_old_mirror_is_renamed_and_a_fresh_copy_written(
    world,
):
    old = damaged_then_repaired(world)
    assert not old.startswith(
        world.src.path.read_bytes()
    )  # the mirror is no longer a prefix

    got = world.copy()

    renamed = world.coord.folder / "issue-989.diverged-20261218T101500Z.jsonl"
    assert (got.status, got.renamed, got.reason) == ("copied", renamed, None)
    assert renamed.read_bytes() == old  # the evidence is kept whole
    assert world.mirror.read_bytes() == world.src.path.read_bytes()
    # the next tick has nothing to do: the repaired event is in the mirror now
    assert world.copy().status == "current"
    assert world.folder_names() == [
        "decisions.lock",
        "issue-989.diverged-20261218T101500Z.jsonl",
        "issue-989.jsonl",
    ]


def test_a_mirror_that_already_holds_the_repaired_event_is_not_renamed_again(world):
    damaged_then_repaired(world)
    world.copy()
    world.mirror.write_bytes(
        world.src.path.read_bytes() + b"tampered afterwards\n"
    )  # still holds the repaired line, but is no prefix

    got = world.copy()

    assert (got.status, got.reason, got.renamed) == (
        "diverged",
        "mirror_diverged",
        None,
    )
    assert len(list(world.coord.folder.glob("*.diverged-*"))) == 1


def test_two_repair_copies_in_one_second_do_not_overwrite_each_other(world):
    damaged_then_repaired(world)
    world.copy()
    other = world.coord.folder / "issue-989.diverged-20261218T101500Z.jsonl"
    tampered = world.mirror.read_bytes().split(b"\n", 1)[0] + b"\nx\n"
    world.mirror.write_bytes(
        tampered
    )  # to be renamed next: no prefix, and a newer repair
    assert append(
        world.src.path,
        {**repaired(5), "event_id": "repaired:issue-989.jsonl:later"},
        by=BY,
    ).ok

    got = world.copy()

    assert (
        got.renamed
        == world.coord.folder / "issue-989.diverged-20261218T101500Z-2.jsonl"
    )
    assert other.exists() and got.renamed.read_bytes() == tampered


def test_a_reused_worktree_name_gets_a_hash_suffixed_mirror(world):
    old_worktree = asked(7, question="A question of the retired worktree")
    world.coord.folder.mkdir(parents=True)
    old_source = world.src.root.parent / "old" / "issue-989.jsonl"
    assert append(old_source, old_worktree, by=BY).ok
    world.mirror.write_bytes(old_source.read_bytes())  # the retired worktree's mirror
    world.grow(0, 1)  # the new worktree of the same name has another first line
    plain = world.mirror.read_bytes()

    got = world.copy()

    suffixed = world.coord.folder / f"issue-989.{digest_of(world.src.path)[:8]}.jsonl"
    assert (got.status, got.mirror, got.reason) == ("copied", suffixed, None)
    assert suffixed.read_bytes() == world.src.path.read_bytes()
    assert (
        world.mirror.read_bytes() == plain
    )  # the retired worktree's history is untouched
    # never "diverged": the next ticks keep using the suffixed file, and growth reaches it
    world.grow(2)
    assert (
        world.copy().mirror == suffixed
        and suffixed.read_bytes() == world.src.path.read_bytes()
    )
    assert world.coord.mirrors_of("issue-989") == sorted([world.mirror, suffixed])


def test_the_coordinators_own_source_is_never_copied_over_itself_and_is_read_as_a_source(
    world,
):
    own = Source("Coordinator", world.coord.root)
    assert own.path == world.coord.source_path
    assert append(own.path, asked(5), by=BY).ok
    held = own.path.read_bytes()
    stamp = own.path.stat().st_mtime_ns

    got = world.copy(src=own)

    assert (got.status, got.mirror) == ("current", None)
    assert own.path.read_bytes() == held and own.path.stat().st_mtime_ns == stamp
    assert world.folder_names() == ["Coordinator.jsonl", "decisions.lock"]
    # it is read like any registered source, from its own file
    assert len(read_registered(own, world.coord).events) == 1
    # a worktree of another path that is also called "Coordinator" never writes over it
    other = Source("Coordinator", world.base / "elsewhere" / "Coordinator")
    assert append(other.path, asked(6), by=BY).ok
    got = world.copy(src=other)
    assert got.status == "copied" and got.mirror.name != "Coordinator.jsonl"
    assert own.path.read_bytes() == held


def test_the_folder_total_only_warns_at_75_percent_and_never_refuses_a_copy(
    world, monkeypatch
):
    world.grow(0)
    size = len(world.src.path.read_bytes())

    assert world.copy().folder_warning is False  # far below 75 percent of 256 MiB

    monkeypatch.setattr(
        ds, "MAX_FOLDER_BYTES", size * 4 // 3 + 4
    )  # the total is 75 percent or more
    world.grow(1)
    warned = world.copy()
    assert (warned.status, warned.folder_warning) == ("copied", True)

    monkeypatch.setattr(
        ds, "MAX_FOLDER_BYTES", 10
    )  # the total is far over the cap: still copied
    world.grow(2)
    over = world.copy()
    assert (over.status, over.folder_warning) == ("copied", True)
    assert world.mirror.read_bytes() == world.src.path.read_bytes()


def test_a_mirror_carries_the_cap_of_its_source(world, monkeypatch):
    world.grow(0)
    monkeypatch.setattr(ds, "MAX_SOURCE_BYTES", len(world.src.path.read_bytes()) - 1)

    got = world.copy()

    assert (got.status, got.reason) == ("failed", "oversized")
    assert not world.coord.folder.exists() or not world.mirror.exists()


# ---- a crash between the temporary file and os.replace


def test_a_crash_between_the_temporary_file_and_the_replace_leaves_the_old_mirror(
    world, monkeypatch
):
    world.grow(0)
    assert world.copy().status == "copied"
    old = world.mirror.read_bytes()
    world.grow(1)
    seen: list[bytes] = []

    def crash(tmp, target):
        seen.append(
            Path(tmp).read_bytes()
        )  # the whole new copy is on disk, not yet in place
        raise OSError(errno.EIO, "power cut")

    monkeypatch.setattr(ds, "_replace", crash)

    got = world.copy()

    assert (got.status, got.reason) == ("failed", "io_error")
    assert seen == [world.src.path.read_bytes()]
    assert world.mirror.read_bytes() == old  # still a byte prefix of its source
    assert world.src.path.read_bytes().startswith(old)
    assert world.folder_names() == ["decisions.lock", "issue-989.jsonl"]

    monkeypatch.undo()  # the next tick
    done = world.copy()
    assert (
        done.status == "copied"
        and world.mirror.read_bytes() == world.src.path.read_bytes()
    )


def test_a_killed_process_leaves_a_stale_temporary_file_that_the_next_copy_overwrites(
    world,
):
    world.grow(0)
    world.coord.folder.mkdir(parents=True)
    stale = world.coord.folder / ".issue-989.jsonl.tmp"
    stale.write_bytes(b"half a copy from a process that was killed " * 50)

    got = world.copy()

    assert (
        got.status == "copied"
        and world.mirror.read_bytes() == world.src.path.read_bytes()
    )
    assert not stale.exists()


def test_a_crash_that_is_not_an_oserror_still_leaves_no_temporary_file(
    world, monkeypatch
):
    class Killed(BaseException):
        pass

    world.grow(0)

    def crash(tmp, target):
        raise Killed

    monkeypatch.setattr(ds, "_replace", crash)
    with pytest.raises(Killed):
        world.copy()
    assert not world.mirror.exists()
    assert world.folder_names() == ["decisions.lock"]


# ---- the time reserve


def test_a_clock_that_expires_before_a_source_copies_nothing_further(world):
    other = world.worktree("issue-7")
    world.grow(0)
    world.grow(3, src=other)
    # the first source starts with time to spare and ends with time to spare; the second starts short
    clock = Clock(
        ds.MIRROR_RESERVE_S, ds.MIRROR_RESERVE_S, then=ds.MIRROR_RESERVE_S - 0.1
    )

    first = world.copy(clock)
    second = world.copy(clock, src=other)

    assert first.status == "copied"  # exactly the reserve is enough
    assert (second.status, second.reason) == ("pending", "mirror_pending")
    assert not (world.coord.folder / "issue-7.jsonl").exists()
    world.grow(
        1
    )  # the first source grows meanwhile: still no time, so its mirror stays behind
    assert world.copy(clock).status == "pending"
    assert world.mirror.read_bytes() != world.src.path.read_bytes()
    # the next tick, with time again, copies both
    assert world.copy().status == "copied" and world.copy(src=other).status == "copied"


def test_the_check_runs_before_each_source_and_again_before_the_replace(world):
    world.grow(0)
    clock = Clock(then=100.0)

    world.copy(clock)

    assert clock.asked == 2  # once before the source, once before the os.replace
    world.grow(1)
    clock = Clock(then=100.0)
    assert world.copy(clock).status == "copied" and clock.asked == 2
    clock = Clock(then=100.0)
    assert (
        world.copy(clock).status == "current" and clock.asked == 1
    )  # nothing to replace


def test_a_clock_that_expires_while_a_large_source_is_read_keeps_the_old_mirror(
    world, monkeypatch
):
    world.grow(0)
    assert world.copy().status == "copied"
    old = world.mirror.read_bytes()
    line = b'{"v":1,"event":"flagged","pad":"' + b"x" * 200 + b'"}\n'
    with open(world.src.path, "ab") as handle:
        handle.write(line * 18)  # a source near the (lowered) cap of one mirror
    size = world.src.path.stat().st_size
    monkeypatch.setattr(ds, "MAX_SOURCE_BYTES", size + 100)
    # time to spare when the source is started, none left by the time the new copy is ready
    clock = Clock(100.0, then=0.5)

    got = world.copy(clock)

    assert (got.status, got.reason) == ("pending", "mirror_pending")
    assert world.mirror.read_bytes() == old
    assert world.folder_names() == [
        "decisions.lock",
        "issue-989.jsonl",
    ]  # temporary file removed
    # the next tick completes the copy
    done = world.copy()
    assert (
        done.status == "copied"
        and world.mirror.read_bytes() == world.src.path.read_bytes()
    )


# ---- one lock at a time, and a busy lock


def test_no_operation_holds_two_locks(world, monkeypatch):
    world.grow(0, 1)
    held: list[Path] = []
    log: list[tuple[str, str]] = []
    real = ds.locked

    @contextlib.contextmanager
    def tracking(path, lock_name, timeout=10):
        with real(path, lock_name, timeout):
            held.append(Path(path))
            log.append(("take", str(Path(path).parent)))
            assert len(held) == 1, f"two locks held at once: {held}"
            try:
                yield
            finally:
                held.pop()

    monkeypatch.setattr(ds, "locked", tracking)

    assert world.copy().status == "copied"

    assert log == [
        (
            "take",
            str(world.src.root / ".dev" / "decisions"),
        ),  # the source lock, released first
        ("take", str(world.coord.folder)),  # then the destination folder's lock
    ]


@pytest.mark.parametrize("which", ["source", "destination"])
def test_a_busy_lock_is_a_retryable_failure_and_changes_nothing(world, which):
    world.grow(0)
    assert world.copy().status == "copied"
    old = world.mirror.read_bytes()
    world.grow(1)
    busy = world.src.path if which == "source" else world.coord.source_path

    with ds.locked(busy, ds.LOCK_NAME):
        got = world.copy(lock_timeout=0.2)

    assert (got.status, got.reason) == ("failed", "lock_timeout")
    assert world.mirror.read_bytes() == old
    assert world.copy().status == "copied"


def test_a_symlinked_mirror_is_refused_and_nothing_is_written_through_it(world, root):
    world.grow(0)
    world.coord.folder.mkdir(parents=True)
    target = root / "elsewhere.jsonl"
    target.write_bytes(b"precious\n")
    world.mirror.symlink_to(target)

    got = world.copy()

    assert (got.status, got.reason) == ("failed", "symlink")
    assert target.read_bytes() == b"precious\n"


# ---- the module step: tokens, the Coordinator lookup failure, the module's clock


def ctx_for(root: Path, *, seconds_left: float = 100.0, **params) -> ModuleContext:
    return ModuleContext(
        now=STAMP_NOW,
        deadline=time.monotonic() + seconds_left,
        root=root,
        state_dir=root / "state",
        params=params,
    )


def source_map_of(
    world, *sources: Source, coordinator=None
) -> decision_ingest.SourceMap:
    return decision_ingest.SourceMap(
        list(sources), world.coord if coordinator is None else coordinator
    )


def test_the_module_step_copies_every_registered_source_and_reports_nothing_when_healthy(
    world, root
):
    other = world.worktree("issue-7")
    world.grow(0)
    world.grow(3, src=other)
    own = Source("Coordinator", world.coord.root)
    append(own.path, asked(5), by=BY)
    sources = source_map_of(world, own, world.src, other)

    tokens, warning = ask_module.MODULE._mirror(sources, ctx_for(root))

    assert (tokens, warning) == (set(), False)
    assert (
        world.coord.folder / "issue-989.jsonl"
    ).read_bytes() == world.src.path.read_bytes()
    assert (
        world.coord.folder / "issue-7.jsonl"
    ).read_bytes() == other.path.read_bytes()
    assert world.folder_names() == [
        "Coordinator.jsonl",
        "decisions.lock",
        "issue-7.jsonl",
        "issue-989.jsonl",
    ]


def test_a_failed_coordinator_lookup_copies_nothing_and_records_its_token(world, root):
    world.grow(0)
    for failure, token in (
        (Failure("coordinator_checkout_missing"), "coordinator_checkout_missing"),
        (Failure("coordinator_checkout_ambiguous"), "coordinator_checkout_ambiguous"),
        (Failure("origin_unreadable"), "ledger_unwritten"),
        (Failure("worktree_list_failed"), "ledger_unwritten"),
    ):
        sources = source_map_of(world, world.src, coordinator=failure)
        assert ask_module.MODULE._mirror(sources, ctx_for(root)) == ({token}, False)
    assert not world.coord.folder.exists()
    sources = decision_ingest.SourceMap(Failure("worktree_list_failed"), world.coord)
    assert ask_module.MODULE._mirror(sources, ctx_for(root)) == (
        {"ledger_unwritten"},
        False,
    )


def test_the_module_step_reports_the_diverged_and_pending_tokens(world, root):
    world.grow(0, 1)
    first_line = world.src.path.read_bytes().split(b"\n", 1)[0] + b"\n"
    world.coord.folder.mkdir(parents=True)
    world.mirror.write_bytes(first_line + b"not the second line\n")
    sources = source_map_of(world, world.src)

    assert ask_module.MODULE._mirror(sources, ctx_for(root)) == (
        {"mirror_diverged"},
        False,
    )
    # under the reserve of the module's own budget: pending, and nothing is touched
    world.mirror.write_bytes(first_line)
    short = ctx_for(root, seconds_left=ds.MIRROR_RESERVE_S - 1.0)
    assert ask_module.MODULE._mirror(sources, short) == ({"mirror_pending"}, False)
    assert world.mirror.read_bytes() == first_line
    # a busy lock is the lock token and the mirror is still not current
    with ds.locked(world.src.path, ds.LOCK_NAME):
        busy = ask_module.MODULE._mirror(
            sources, ctx_for(root, ledger_lock_timeout=0.2)
        )
    assert busy == ({"lock_timeout", "mirror_pending"}, False)
    # the next tick completes the copy
    assert ask_module.MODULE._mirror(sources, ctx_for(root)) == (set(), False)
    assert world.mirror.read_bytes() == world.src.path.read_bytes()


def test_the_module_step_reports_the_folder_warning_and_survives_a_fault(
    world, root, monkeypatch
):
    world.grow(0)
    sources = source_map_of(world, world.src)
    monkeypatch.setattr(ds, "MAX_FOLDER_BYTES", 10)
    assert ask_module.MODULE._mirror(sources, ctx_for(root)) == (set(), True)

    def boom(*a, **k):
        raise RuntimeError("a ledger fault")

    monkeypatch.setattr(ds, "copy_mirror", boom)
    assert ask_module.MODULE._mirror(sources, ctx_for(root)) == (
        {"ledger_unwritten"},
        False,
    )


# ---- the operator repair (requirements 6.8, Task 16)

GARBAGE = b'{"v":1,"event":"asked", this line is damaged\n'


def answer_for(n: int) -> dict:
    """The owner's answer to ``asked(n)``."""
    ask_id = asked(n)["ask_id"]
    event = answered()
    event["ask_id"] = ask_id
    event["event_id"] = build_event_id(
        "answered", ask_id=ask_id, ref=evidence_ref(event["evidence"])
    )
    return event


def build_ledger(path: Path, items: list[tuple[str, object]]) -> None:
    """Write ``("ok", event)`` through ``append`` and ``("bad", raw bytes)`` as they are."""
    path.parent.mkdir(parents=True, exist_ok=True)
    for kind, item in items:
        if kind == "bad":
            with open(path, "ab") as handle:
                handle.write(item)
        else:
            # a chat answer is written by a coordinator: the replay must keep that writer
            by = "coordinator:main" if item["event"] == "answered" else BY
            assert append(path, item, by=by).status == "appended"


def good_events() -> list[dict]:
    # five asks' worth of history: asks 0, 2 and 3 stay open, ask 1 is answered
    return [asked(0), asked(1), asked(2), answer_for(1), asked(3)]


def damaged_items(at: int) -> list[tuple[str, object]]:
    items: list[tuple[str, object]] = [("ok", e) for e in good_events()]
    items.insert(at, ("bad", GARBAGE))
    return items


def as_coordinator(path: Path) -> Fold:
    """Fold one file under the Coordinator's own name.

    These tests are about the replay of a damaged file, not about authority; the file holds a chat
    answer, which counts only when it is read from ``Coordinator.jsonl``.
    """
    return fold([("Coordinator.jsonl", read_source(path))])


def open_ids(path: Path) -> list[str]:
    return [r.ask_id for r in as_coordinator(path).outstanding]


@pytest.fixture
def evidence_dir(world: World, root: Path) -> Path:
    path = root / "evidence"
    assert root.resolve() in path.resolve().parents  # every writable root is temporary
    return path


def events_of(path: Path) -> list[dict]:
    got = read_source(path)
    assert got.damage == [] and got.file_problems == []
    return got.events


@pytest.mark.parametrize("at", [0, 2, 5], ids=["first_line", "interior", "last_line"])
def test_a_damaged_source_is_repaired_to_its_valid_prefix_and_keeps_its_open_asks(
    world, evidence_dir, root, at
):
    twin = root / "twin" / "issue-989.jsonl"
    build_ledger(twin, [("ok", e) for e in good_events()])
    build_ledger(world.src.path, damaged_items(at))
    original = world.src.path.read_bytes()
    prefix = b"".join(original.splitlines(keepends=True)[:at])
    before = as_coordinator(world.src.path)
    assert not before.complete  # the damage is visible before the repair

    got = ds.repair(world.src.path, original_copy_dir=evidence_dir, now=STAMP_NOW)

    assert got.ok and got.status == "repaired" and got.changed
    assert (
        got.valid_bytes == len(prefix) and got.replayed == 5 - at and got.skipped == ()
    )
    stamp = "2026-12-18T10:15:00Z"
    assert got.evidence_copy == evidence_dir / f"issue-989.jsonl.evidence-{stamp}"
    assert (
        got.evidence_copy.read_bytes() == original
    )  # the evidence keeps every original byte
    assert stat.S_IMODE(got.evidence_copy.stat().st_mode) == 0o600
    assert stat.S_IMODE(evidence_dir.stat().st_mode) == 0o700
    assert stat.S_IMODE(world.src.path.stat().st_mode) == 0o600
    # the source holds the valid prefix, the replayed lines with their ids, and the repaired event last
    assert world.src.path.read_bytes().startswith(prefix)
    assert GARBAGE not in world.src.path.read_bytes()
    events = events_of(world.src.path)
    assert [e["event_id"] for e in events[:-1]] == [
        e["event_id"] for e in good_events()
    ]
    last = events[-1]
    assert (last["event"], last["by"], last["ask_id"], last["at"]) == (
        "repaired",
        "repair",
        None,
        stamp,
    )
    assert last["event_id"] == f"repaired:issue-989.jsonl:{stamp}"
    assert last["source"] == "issue-989.jsonl"
    assert last["evidence_copy"] == str(got.evidence_copy)
    assert last["valid_bytes"] == len(prefix)
    # the fold lists the same open asks as the same history without the damage
    after = as_coordinator(world.src.path)
    assert after.complete
    assert (
        open_ids(world.src.path)
        == open_ids(twin)
        == [asked(n)["ask_id"] for n in (0, 2, 3)]
    )
    assert [r.ask_id for r in after.resolved] == [asked(1)["ask_id"]]
    assert sorted(p.name for p in world.src.path.parent.iterdir()) == [
        "decisions.lock",
        "issue-989.jsonl",
    ]  # no temporary file is left


def test_a_prefix_that_holds_an_acknowledged_torn_tail_is_still_a_valid_prefix(
    world, evidence_dir
):
    build_ledger(world.src.path, [("ok", asked(0))])
    with open(world.src.path, "ab") as handle:
        handle.write(b'{"v":1,"event":"ask')  # a crash in the middle of a line
    build_ledger(world.src.path, [("ok", asked(1)), ("bad", GARBAGE), ("ok", asked(2))])
    assert read_source(world.src.path).damage != []
    garbage_at = world.src.path.read_bytes().index(GARBAGE)

    got = ds.repair(world.src.path, original_copy_dir=evidence_dir, now=STAMP_NOW)

    assert got.ok and got.valid_bytes == garbage_at and got.replayed == 1
    after = read_source(world.src.path)
    assert (
        after.damage == [] and after.problems != []
    )  # the torn line is listed, acknowledged
    assert [e["event"] for e in after.events] == [
        "asked",
        "flagged",
        "asked",
        "asked",
        "repaired",
    ]
    assert open_ids(world.src.path) == [asked(n)["ask_id"] for n in (0, 1, 2)]


def test_a_source_that_is_not_damaged_is_refused_and_nothing_changes(
    world, evidence_dir, root
):
    # a source that was never created, a clean one, one with only an unterminated fragment, and one
    # whose only bad line a torn_tail flag acknowledges
    assert (
        ds.repair(world.src.path, original_copy_dir=evidence_dir).reason
        == "not_damaged"
    )
    assert not world.src.path.parent.exists() and not evidence_dir.exists()
    cases = {}
    for name, items in {
        "clean": [("ok", e) for e in good_events()],
        "fragment": [("ok", asked(0)), ("bad", b'{"v":1,"event":"ask')],
        "torn": [("ok", asked(0)), ("bad", b'{"v":1,"event":"ask'), ("ok", asked(1))],
    }.items():
        src = root / name / "issue-989.jsonl"
        build_ledger(src, items)
        cases[name] = src
    assert read_source(cases["torn"]).problems != []  # a covered problem, not damage

    for name, src in cases.items():
        held = src.read_bytes()
        folder = sorted(p.name for p in src.parent.iterdir())

        got = ds.repair(src, original_copy_dir=evidence_dir, now=STAMP_NOW)

        assert (got.status, got.reason, got.changed) == (
            "refused",
            "not_damaged",
            False,
        ), name
        assert got.evidence_copy is None
        assert (
            src.read_bytes() == held
            and sorted(p.name for p in src.parent.iterdir()) == folder
        )
    assert not evidence_dir.exists()  # not even the evidence directory is made


def test_a_second_repair_of_a_repaired_source_is_refused(world, evidence_dir):
    build_ledger(world.src.path, damaged_items(2))
    first = ds.repair(world.src.path, original_copy_dir=evidence_dir, now=STAMP_NOW)
    assert first.ok
    held = world.src.path.read_bytes()

    again = ds.repair(world.src.path, original_copy_dir=evidence_dir, now=STAMP_NOW)

    assert (again.status, again.reason) == ("refused", "not_damaged")
    assert world.src.path.read_bytes() == held
    assert list(evidence_dir.iterdir()) == [first.evidence_copy]


def test_the_evidence_copy_is_never_overwritten_or_deleted(world, evidence_dir):
    build_ledger(world.src.path, damaged_items(2))
    first_original = world.src.path.read_bytes()
    first = ds.repair(world.src.path, original_copy_dir=evidence_dir, now=STAMP_NOW)
    # the same second again: a new damage, and a file already sits at the first evidence name
    with open(world.src.path, "ab") as handle:
        handle.write(GARBAGE)
    build_ledger(world.src.path, [("ok", asked(9))])
    second_original = world.src.path.read_bytes()

    second = ds.repair(world.src.path, original_copy_dir=evidence_dir, now=STAMP_NOW)

    assert first.ok and second.ok and first.evidence_copy != second.evidence_copy
    assert first.evidence_copy.read_bytes() == first_original  # untouched
    assert second.evidence_copy.read_bytes() == second_original
    assert second.evidence_copy.name == "issue-989.jsonl.evidence-2026-12-18T10:15:01Z"
    ids = [e["event_id"] for e in events_of(world.src.path) if e["event"] == "repaired"]
    assert ids == [
        "repaired:issue-989.jsonl:2026-12-18T10:15:00Z",
        "repaired:issue-989.jsonl:2026-12-18T10:15:01Z",
    ]
    assert len(list(evidence_dir.iterdir())) == 2


def test_an_unwritable_evidence_directory_fails_and_changes_nothing(world, root):
    build_ledger(world.src.path, damaged_items(2))
    held = world.src.path.read_bytes()
    folder = sorted(p.name for p in world.src.path.parent.iterdir())
    blocker = root / "not-a-folder"
    blocker.write_text("a file where the evidence folder would go")

    got = ds.repair(world.src.path, original_copy_dir=blocker / "evidence")

    assert (got.status, got.reason, got.changed) == (
        "failed",
        "evidence_unwritable",
        False,
    )
    assert not got.ok and got.evidence_copy is None
    assert world.src.path.read_bytes() == held
    assert sorted(p.name for p in world.src.path.parent.iterdir()) == folder
    assert blocker.read_text() == "a file where the evidence folder would go"


def test_a_lock_held_past_its_timeout_fails_and_changes_nothing(world, evidence_dir):
    build_ledger(world.src.path, damaged_items(2))
    held = world.src.path.read_bytes()

    with ds.locked(world.src.path, ds.LOCK_NAME):
        got = ds.repair(
            world.src.path, original_copy_dir=evidence_dir, lock_timeout=0.2
        )

    assert (got.status, got.reason, got.changed) == ("failed", "lock_timeout", False)
    assert world.src.path.read_bytes() == held and not evidence_dir.exists()
    assert ds.repair(
        world.src.path, original_copy_dir=evidence_dir
    ).ok  # a later run works


def test_a_crash_at_the_replace_leaves_the_source_whole_and_the_evidence_kept(
    world, evidence_dir, monkeypatch
):
    build_ledger(world.src.path, damaged_items(2))
    held = world.src.path.read_bytes()

    def crash(tmp, target):
        raise OSError(errno.EIO, "disk gone")

    monkeypatch.setattr(ds, "_replace", crash)

    got = ds.repair(world.src.path, original_copy_dir=evidence_dir, now=STAMP_NOW)

    assert (got.status, got.reason, got.changed) == ("failed", "io_error", False)
    assert world.src.path.read_bytes() == held
    assert sorted(p.name for p in world.src.path.parent.iterdir()) == [
        "decisions.lock",
        "issue-989.jsonl",
    ]
    [kept] = evidence_dir.iterdir()  # written before the replace, never deleted
    assert kept.read_bytes() == held


def test_a_failure_after_the_replace_is_reported_with_the_evidence(
    world, evidence_dir, monkeypatch
):
    build_ledger(world.src.path, damaged_items(2))
    held = world.src.path.read_bytes()
    prefix = b"".join(held.splitlines(keepends=True)[:2])

    def disk_full(*args, **kw):
        raise OSError(errno.ENOSPC, "no space left")

    monkeypatch.setattr(ds, "_put", disk_full)

    got = ds.repair(world.src.path, original_copy_dir=evidence_dir, now=STAMP_NOW)

    assert (got.status, got.reason, got.changed) == (
        "failed",
        "replay_incomplete",
        True,
    )
    assert not got.ok and got.valid_bytes == len(prefix)
    assert world.src.path.read_bytes() == prefix  # nothing was acknowledged as repaired
    assert (
        got.evidence_copy.read_bytes() == held
    )  # every later line is still in the evidence


def test_a_source_with_a_line_of_a_newer_version_is_refused(world, evidence_dir):
    newer = (
        json.dumps({"v": 2, "event": "asked", "event_id": "asked:x"}).encode() + b"\n"
    )
    build_ledger(world.src.path, [("ok", asked(0)), ("bad", GARBAGE), ("bad", newer)])
    held = world.src.path.read_bytes()

    got = ds.repair(world.src.path, original_copy_dir=evidence_dir)

    assert (got.status, got.reason, got.changed) == ("refused", "newer_version", False)
    assert world.src.path.read_bytes() == held and not evidence_dir.exists()


def test_a_later_line_that_conflicts_with_a_kept_one_is_skipped_and_listed(
    world, evidence_dir
):
    other = asked(0, question="Another question under the same ask id")
    build_ledger(
        world.src.path,
        [("ok", asked(0)), ("bad", GARBAGE), ("bad", line(other)), ("ok", asked(1))],
    )

    got = ds.repair(world.src.path, original_copy_dir=evidence_dir, now=STAMP_NOW)

    assert got.ok and got.skipped == (asked(0)["event_id"],) and got.replayed == 1
    assert (
        json.loads(got.evidence_copy.read_bytes().splitlines()[2])["question"]
        == other["question"]
    )
    events = events_of(world.src.path)
    assert events[-1]["event"] == "repaired"
    assert open_ids(world.src.path) == [asked(n)["ask_id"] for n in (0, 1)]


def test_a_symlinked_source_is_refused(world, evidence_dir, root):
    build_ledger(root / "real.jsonl", damaged_items(2))
    world.src.path.parent.mkdir(parents=True)
    world.src.path.symlink_to(root / "real.jsonl")
    held = (root / "real.jsonl").read_bytes()

    got = ds.repair(world.src.path, original_copy_dir=evidence_dir)

    assert (got.status, got.reason) == ("refused", "symlink")
    assert (root / "real.jsonl").read_bytes() == held and not evidence_dir.exists()


def test_a_mirror_that_is_no_longer_a_byte_prefix_after_a_repair_is_renamed_and_copied_afresh(
    world, evidence_dir
):
    build_ledger(world.src.path, damaged_items(2))
    assert world.copy().status == "copied"  # the damaged bytes reach the mirror
    old = world.mirror.read_bytes()
    assert old == world.src.path.read_bytes()

    got = ds.repair(world.src.path, original_copy_dir=evidence_dir, now=STAMP_NOW)

    assert got.ok
    assert not old.startswith(world.src.path.read_bytes())  # the repair rewrote bytes
    copied = world.copy()
    renamed = world.coord.folder / "issue-989.diverged-20261218T101500Z.jsonl"
    assert (copied.status, copied.renamed, copied.reason) == ("copied", renamed, None)
    assert renamed.read_bytes() == old  # the old mirror is kept whole
    assert (
        world.mirror.read_bytes() == world.src.path.read_bytes()
    )  # and a fresh copy written
    assert world.copy().status == "current"
    assert world.folder_names() == [
        "decisions.lock",
        "issue-989.diverged-20261218T101500Z.jsonl",
        "issue-989.jsonl",
    ]


def test_a_repair_of_a_damaged_first_line_is_not_mistaken_for_a_reused_worktree_name(
    world, evidence_dir
):
    """PR 1458 review: repairing a damaged FIRST line changes the first-line hash the mirror name is
    chosen by, so the repaired source looked like another worktree's reused name and got a hash-
    suffixed mirror, leaving the damaged mirror to be read as retired history."""
    build_ledger(world.src.path, damaged_items(0))
    assert world.copy().status == "copied"  # the damaged bytes reach the mirror
    old = world.mirror.read_bytes()
    assert old.startswith(GARBAGE)

    got = ds.repair(world.src.path, original_copy_dir=evidence_dir, now=STAMP_NOW)

    assert got.ok
    copied = world.copy()
    renamed = world.coord.folder / "issue-989.diverged-20261218T101500Z.jsonl"
    assert (copied.status, copied.renamed, copied.reason) == ("copied", renamed, None)
    assert renamed.read_bytes() == old  # the damaged mirror is kept whole as evidence
    assert world.mirror.read_bytes() == world.src.path.read_bytes()
    assert world.copy().status == "current"
    assert world.folder_names() == [
        "decisions.lock",
        "issue-989.diverged-20261218T101500Z.jsonl",
        "issue-989.jsonl",
    ]  # no hash-suffixed second mirror


def test_a_repair_of_a_source_whose_only_line_was_damaged_takes_the_hash_suffixed_mirror(
    world, evidence_dir
):
    """The known limit (the ``shortcut:`` note of ``_repaired_from``): the repaired source holds only
    the ``repaired`` event and the old mirror holds no readable event, so no ask id ties them. By
    content that is a reused name: the damaged plain mirror stays and nothing is renamed."""
    build_ledger(world.src.path, [("bad", GARBAGE)])
    assert world.copy().status == "copied"
    assert world.mirror.read_bytes() == GARBAGE

    assert ds.repair(world.src.path, original_copy_dir=evidence_dir, now=STAMP_NOW).ok
    copied = world.copy()

    suffixed = world.coord.folder / f"issue-989.{digest_of(world.src.path)[:8]}.jsonl"
    assert (copied.status, copied.renamed, copied.reason) == ("copied", None, None)
    assert suffixed.read_bytes() == world.src.path.read_bytes()
    assert world.mirror.read_bytes() == GARBAGE  # the damaged plain mirror is untouched
    assert not [n for n in world.folder_names() if ".diverged-" in n]
    assert world.copy().status == "current"


def test_a_reused_name_whose_new_source_was_repaired_keeps_the_hash_suffixed_mirror(
    world, evidence_dir
):
    """A repair is not a reused name, but a reused name is not a repair either: a new worktree of the
    same name that holds a ``repaired`` event of its own shares no event with the retired worktree's
    mirror, which must stay untouched and in the read world."""
    world.coord.folder.mkdir(parents=True)
    old_source = world.src.root.parent / "old" / "issue-989.jsonl"
    assert append(
        old_source, asked(7, question="A retired worktree's question"), by=BY
    ).ok
    world.mirror.write_bytes(old_source.read_bytes())  # the retired worktree's mirror
    plain = world.mirror.read_bytes()
    build_ledger(world.src.path, damaged_items(2))  # the new worktree of the same name
    assert ds.repair(world.src.path, original_copy_dir=evidence_dir, now=STAMP_NOW).ok

    got = world.copy()

    suffixed = world.coord.folder / f"issue-989.{digest_of(world.src.path)[:8]}.jsonl"
    assert (got.status, got.mirror, got.renamed) == ("copied", suffixed, None)
    assert world.mirror.read_bytes() == plain
    assert list(world.coord.folder.glob("*.diverged-*")) == []


def test_a_reused_name_sharing_only_a_file_keyed_event_id_keeps_the_hash_suffixed_mirror(
    world,
):
    """PR 1462 review: the torn-tail flag's event id comes from the file name and a byte offset, so two
    unrelated worktrees of one name can hold the same id. Sharing it is not a shared history."""
    world.coord.folder.mkdir(parents=True)
    old_source = world.src.root.parent / "old" / "issue-989.jsonl"
    for event in (asked(7, question="A retired worktree's question"), flagged_torn(5)):
        assert append(old_source, event, by=BY).ok
    world.mirror.write_bytes(old_source.read_bytes())  # the retired worktree's mirror
    plain = world.mirror.read_bytes()
    for event in (
        asked(0),
        flagged_torn(5),
        repaired(5),
    ):  # a new worktree, repaired once
        assert append(world.src.path, event, by=BY).ok

    got = world.copy()

    suffixed = world.coord.folder / f"issue-989.{digest_of(world.src.path)[:8]}.jsonl"
    assert (got.status, got.mirror, got.renamed) == ("copied", suffixed, None)
    assert world.mirror.read_bytes() == plain
    assert list(world.coord.folder.glob("*.diverged-*")) == []


def test_a_reused_name_whose_retired_mirror_is_unreadable_keeps_the_hash_suffixed_mirror(
    world,
):
    """PR 1462 review: a retired worktree's mirror that holds no readable event proves no lineage, so a
    repaired new worktree of the same name is not taken for its continuation."""
    world.coord.folder.mkdir(parents=True)
    world.mirror.write_bytes(GARBAGE)  # the retired worktree's mirror, unreadable
    for event in (asked(0), repaired(5)):  # a new worktree, repaired once
        assert append(world.src.path, event, by=BY).ok

    got = world.copy()

    suffixed = world.coord.folder / f"issue-989.{digest_of(world.src.path)[:8]}.jsonl"
    assert (got.status, got.mirror, got.renamed) == ("copied", suffixed, None)
    assert world.mirror.read_bytes() == GARBAGE
    assert list(world.coord.folder.glob("*.diverged-*")) == []


def test_nothing_in_the_module_or_the_tick_calls_the_repair():
    import re

    cli = Path(ds.__file__).parent.parent
    call = re.compile(
        r"\brepair\(|decision_store import[^\n]*\brepair\b|\bds\.repair\b"
    )
    callers = [
        path.relative_to(cli).as_posix()
        for path in cli.rglob("*.py")
        if path.name not in ("decision_store.py", "decision_commands.py")
        and call.search(path.read_text(encoding="utf-8"))
    ]
    assert callers == []


# ---- the retire copy and the source_retired lines (requirements 6.7 steps 3 and 4, Task 17)


def retire_git(world: World, *, listed: bool = True) -> FakeGit:
    """The git reads of the retire copy: the Coordinator checkout, and the worktree while it exists."""
    entries = [(world.coord.root, "Coordinator")]
    if listed:
        entries.append((world.src.root, "ironbelly/issue-989"))
    return FakeGit(porcelain(*entries))


def diverged_mirror(world: World) -> bytes:
    """Bytes for the mirror of ``world.src`` that keep its first line and are not a prefix of it."""
    first = world.src.path.read_bytes().split(b"\n", 1)[0] + b"\n"
    return first + b'{"not":"in the source"}\n'


def test_a_worktree_with_no_ledger_source_is_equal_and_nothing_is_looked_up(world):
    git = retire_git(world)

    got = ds.retire_copy(world.src.root, git_runner=git)

    assert (got.code, got.ok, got.reason, got.annotated) == (0, True, None, 0)
    assert git.seen == [] and not world.coord.folder.exists()
    world.src.path.parent.mkdir(parents=True)  # a folder with no .jsonl file in it
    (world.src.path.parent / "notes.txt").write_text("not a ledger\n")
    assert ds.retire_copy(world.src.root, git_runner=git).code == 0 and git.seen == []


def test_retire_copy_copies_every_source_and_is_equal_when_the_mirror_equals_the_committed_bytes(
    world,
):
    world.grow(0, 1)
    second = Source(
        "issue-7", world.src.root
    ).path  # a second source in the same worktree
    assert append(second, asked(5), by=BY).ok
    git = retire_git(world)

    got = ds.retire_copy(world.src.root, git_runner=git)

    assert (got.code, got.reason) == (0, None)
    assert world.mirror.read_bytes() == world.src.path.read_bytes()
    assert (world.coord.folder / "issue-7.jsonl").read_bytes() == second.read_bytes()
    # the lookup used the worktree as its root
    assert git.seen[0][:2] == ["-C", str(world.src.root)]
    held = world.mirror.stat().st_mtime_ns
    assert ds.retire_copy(world.src.root, git_runner=git).code == 0
    assert world.mirror.stat().st_mtime_ns == held  # equal: nothing is written again


def test_retire_copy_equality_is_committed_bytes_and_an_unterminated_fragment_is_not_compared(
    world,
):
    world.grow(0)
    committed = world.src.path.read_bytes()
    with open(world.src.path, "ab") as handle:
        handle.write(b'{"v":1,"event":"ask')  # a crash in the middle of a line

    got = ds.retire_copy(world.src.root, git_runner=retire_git(world))

    assert got.code == 0 and world.mirror.read_bytes() == committed
    assert ds.retire_copy(world.src.root, git_runner=retire_git(world)).code == 0


def test_retire_copy_refuses_while_source_and_mirror_differ_and_succeeds_when_equal(
    world,
):
    world.grow(0, 1)
    world.coord.folder.mkdir(parents=True)
    world.mirror.write_bytes(diverged_mirror(world))
    held = world.mirror.read_bytes()

    got = ds.retire_copy(world.src.root, git_runner=retire_git(world))

    assert (got.code, got.reason, got.ok) == (2, "mirror_diverged", False)
    assert (
        world.mirror.read_bytes() == held
    )  # a mirror that is not a byte prefix is kept
    # a mirror longer than its source differs too
    world.mirror.write_bytes(world.src.path.read_bytes() + b'{"extra":"line"}\n')
    assert ds.retire_copy(world.src.root, git_runner=retire_git(world)).code == 2
    world.mirror.unlink()
    assert ds.retire_copy(world.src.root, git_runner=retire_git(world)).code == 0
    assert world.mirror.read_bytes() == world.src.path.read_bytes()


def test_retire_copy_fails_when_it_cannot_tell(world, monkeypatch):
    world.grow(0)
    no_coordinator = FakeGit(porcelain((world.src.root, "ironbelly/issue-989")))
    assert ds.retire_copy(world.src.root, git_runner=no_coordinator).reason == (
        "coordinator_checkout_missing"
    )
    assert ds.retire_copy(world.src.root, git_runner=FakeGit(1)) == ds.RetireResult(
        3, "worktree_list_failed"
    )
    with ds.locked(world.src.path, ds.LOCK_NAME):  # a writer holds the source lock
        busy = ds.retire_copy(
            world.src.root, git_runner=retire_git(world), lock_timeout=0.2
        )
    assert (busy.code, busy.reason) == (3, "lock_timeout")
    world.coord.folder.mkdir(parents=True)
    with ds.locked(
        world.coord.source_path, ds.LOCK_NAME
    ):  # the destination folder is busy
        busy = ds.retire_copy(
            world.src.root, git_runner=retire_git(world), lock_timeout=0.2
        )
    assert (busy.code, busy.reason) == (3, "lock_timeout")
    assert not world.mirror.exists()  # nothing was proven, nothing was written
    # a symlinked mirror is refused, never written through
    target = world.coord.folder / "elsewhere"
    target.write_text("x")
    world.mirror.symlink_to(target)
    assert ds.retire_copy(world.src.root, git_runner=retire_git(world)).code == 3
    assert target.read_text() == "x"
    # a disk fault is a failure, not a "differs"
    world.mirror.unlink()

    def fault(*args, **kw):
        raise OSError(errno.EIO, "disk gone")

    monkeypatch.setattr(ds, "_replace", fault)
    failed = ds.retire_copy(world.src.root, git_runner=retire_git(world))
    assert (failed.code, failed.reason) == (3, "io_error")


def test_the_coordinator_checkout_itself_is_never_retired(world):
    assert append(world.coord.source_path, asked(0), by=BY).ok
    git = FakeGit(porcelain((world.coord.root, "Coordinator")))

    got = ds.retire_copy(world.coord.root, git_runner=git)

    assert (got.code, got.reason) == (3, "coordinator_checkout")


def test_source_retired_is_written_once_per_still_open_ask_and_only_after_the_removal(
    world,
):
    world.grow(0, 1, 2, 3)
    # asks 1 and 2 are answered by the owner in the Coordinator's own source, the only source a chat
    # answer counts from, not in the worktree's
    assert append(world.coord.source_path, answer_for(1), by="coordinator:main").ok
    assert append(world.coord.source_path, answer_for(2), by="coordinator:main").ok
    held_before = world.coord.source_path.read_bytes()

    first = ds.retire_copy(world.src.root, git_runner=retire_git(world), now=STAMP_NOW)

    assert (first.code, first.annotated) == (
        0,
        0,
    )  # the copy before the removal writes none
    assert world.coord.source_path.read_bytes() == held_before
    shutil.rmtree(world.src.root)  # the removal

    got = ds.retire_copy(
        world.src.root,
        annotate=True,
        git_runner=retire_git(world, listed=False),
        root=world.coord.root,
        now=STAMP_NOW,
    )

    assert (got.code, got.annotated) == (0, 2)
    events = [
        e for e in read_source(world.coord.source_path).events
        if e["event"] == "source_retired"
    ]  # fmt: skip
    assert [e["ask_id"] for e in events] == [asked(n)["ask_id"] for n in (0, 3)]
    stamp = "2026-12-18T10:15:00Z"
    for e in events:
        assert (e["by"], e["source"], e["at"], e["retired_at"]) == (
            "retire",
            "issue-989.jsonl",
            stamp,
            stamp,
        )
        assert e["event_id"] == f"source_retired:{e['ask_id']}:issue-989.jsonl"
    # a second call finds the same event ids and writes nothing new, whatever the time is
    held = world.coord.source_path.read_bytes()
    later = datetime(2026, 12, 19, 8, 0, 0, tzinfo=timezone.utc)
    again = ds.retire_copy(
        world.src.root,
        annotate=True,
        git_runner=retire_git(world, listed=False),
        root=world.coord.root,
        now=later,
    )
    assert (again.code, again.annotated) == (0, 0)
    assert world.coord.source_path.read_bytes() == held
    # the mirror is still read as complete history, and the open asks stay open (only the owner closes)
    after = fold(
        [
            ("issue-989.jsonl", read_source(world.mirror)),
            ("Coordinator", read_source(world.coord.source_path)),
        ]
    )
    assert after.complete and after.problems == []
    assert [r.ask_id for r in after.outstanding] == [asked(n)["ask_id"] for n in (0, 3)]
    assert sorted(r.ask_id for r in after.resolved) == sorted(
        asked(n)["ask_id"] for n in (1, 2)
    )


def test_source_retired_is_not_written_when_the_mirror_differs_or_nothing_can_be_read(
    world,
):
    world.grow(0)
    world.coord.folder.mkdir(parents=True)
    world.mirror.write_bytes(diverged_mirror(world))

    got = ds.retire_copy(
        world.src.root, annotate=True, git_runner=retire_git(world), now=STAMP_NOW
    )

    assert got.code == 2 and got.annotated == 0 and not world.coord.source_path.exists()
    world.mirror.unlink()
    assert ds.retire_copy(world.src.root, git_runner=retire_git(world)).code == 0
    shutil.rmtree(world.src.root)
    lost = ds.retire_copy(
        world.src.root, annotate=True, git_runner=FakeGit(1), root=world.coord.root
    )
    assert (lost.code, lost.reason) == (3, "worktree_list_failed")
    assert not world.coord.source_path.exists()


def test_a_refused_source_retired_line_is_a_failure(world, root):
    world.grow(0)
    assert ds.retire_copy(world.src.root, git_runner=retire_git(world)).code == 0
    shutil.rmtree(world.src.root)
    elsewhere = root / "elsewhere.jsonl"
    elsewhere.write_text("")
    world.coord.source_path.symlink_to(
        elsewhere
    )  # the roll-up file may not be a symlink

    got = ds.retire_copy(
        world.src.root,
        annotate=True,
        git_runner=retire_git(world, listed=False),
        root=world.coord.root,
    )

    assert (got.code, got.reason, got.annotated) == (3, "symlink", 0)
    assert elsewhere.read_bytes() == b""


# ---- the two commands (Task 17)


def run_repair(source: Path, evidence: Path):
    return CliRunner().invoke(asks_group, ["repair", str(source), str(evidence)])


def test_asks_repair_exits_0_for_a_damaged_source_and_keeps_the_original_bytes(
    world, evidence_dir
):
    build_ledger(
        world.src.path, damaged_items(2)
    )  # a damaged line, raw bytes ending in LF
    original = world.src.path.read_bytes()
    prefix = b"".join(original.splitlines(keepends=True)[:2])
    assert original.endswith(b"\n") and read_source(world.src.path).damage != []

    result = run_repair(world.src.path, evidence_dir)

    assert result.exit_code == 0, result.output
    said = json.loads(result.output)
    assert (said["status"], said["reason"], said["changed"]) == ("repaired", None, True)
    assert said["valid_bytes"] == len(prefix) and said["replayed"] == 3
    [kept] = evidence_dir.iterdir()
    assert said["evidence_copy"] == str(kept) and kept.read_bytes() == original
    assert world.src.path.read_bytes().startswith(prefix)
    events = events_of(world.src.path)
    assert events[-1]["event"] == "repaired" and events[-1]["by"] == "repair"
    assert events[-1]["evidence_copy"] == str(kept)
    assert open_ids(world.src.path) == [asked(n)["ask_id"] for n in (0, 2, 3)]


def test_asks_repair_exit_2_is_the_refusal_of_repair_not_a_usage_error(
    world, evidence_dir, root
):
    build_ledger(world.src.path, [("ok", e) for e in good_events()])
    held = world.src.path.read_bytes()
    folder = sorted(p.name for p in world.src.path.parent.iterdir())

    result = run_repair(world.src.path, evidence_dir)

    assert result.exit_code == 2
    said = json.loads(
        result.output
    )  # the JSON of the refusal, which a usage error never prints
    assert (said["status"], said["reason"], said["changed"]) == (
        "refused",
        "not_damaged",
        False,
    )
    assert "Usage:" not in result.output and said["evidence_copy"] is None
    assert world.src.path.read_bytes() == held and not evidence_dir.exists()
    assert sorted(p.name for p in world.src.path.parent.iterdir()) == folder
    # a source that does not exist is the same refusal, not a Click error
    missing = run_repair(root / "no-such-folder" / "x.jsonl", evidence_dir)
    assert (
        missing.exit_code == 2 and json.loads(missing.output)["reason"] == "not_damaged"
    )
    assert not evidence_dir.exists()
    # a real usage error is also 2, and is told apart by what it prints
    usage = CliRunner().invoke(asks_group, ["repair", str(world.src.path)])
    assert usage.exit_code == 2 and "Usage:" in usage.output


def test_asks_repair_exit_3_for_an_unwritable_evidence_directory_and_for_a_busy_lock(
    world, root, monkeypatch
):
    build_ledger(world.src.path, damaged_items(2))
    held = world.src.path.read_bytes()
    folder = sorted(p.name for p in world.src.path.parent.iterdir())
    blocker = root / "not-a-folder"
    blocker.write_text("a file where the evidence folder would go")

    result = run_repair(world.src.path, blocker / "evidence")

    assert result.exit_code == 3
    said = json.loads(result.output)
    assert (said["status"], said["reason"], said["changed"]) == (
        "failed",
        "evidence_unwritable",
        False,
    )  # no success was acknowledged
    assert world.src.path.read_bytes() == held  # byte-identical
    assert sorted(p.name for p in world.src.path.parent.iterdir()) == folder
    assert blocker.read_text() == "a file where the evidence folder would go"
    # separately: a lock held past its timeout
    monkeypatch.setattr(decision_commands, "LOCK_TIMEOUT_S", 0.2)
    evidence = root / "evidence"
    with ds.locked(world.src.path, ds.LOCK_NAME):
        busy = run_repair(world.src.path, evidence)
    assert busy.exit_code == 3
    said = json.loads(busy.output)
    assert (said["status"], said["reason"], said["changed"]) == (
        "failed",
        "lock_timeout",
        False,
    )
    assert world.src.path.read_bytes() == held and not evidence.exists()


def test_asks_retire_copy_exit_codes_and_its_output(world, root, monkeypatch):
    # no ledger source: equal, and no git is read (the folder is not even a repository)
    plain = root / "plain"
    plain.mkdir()
    result = CliRunner().invoke(asks_group, ["retire-copy", str(plain)])
    assert result.exit_code == 0
    assert json.loads(result.output) == {
        "status": "equal",
        "reason": None,
        "detail": None,
        "annotated": 0,
    }
    # a source that no git can place: it could not be told, which is not "equal" (exit 3)
    assert append(world.src.path, asked(0), by=BY).ok
    result = CliRunner().invoke(asks_group, ["retire-copy", str(world.src.root)])
    assert result.exit_code == 3 and json.loads(result.output)["status"] == "failed"
    assert not world.coord.folder.exists()  # nothing was copied
    # the mirror differs: exit 2; equal after it is gone: exit 0
    monkeypatch.setattr(ds, "default_git_runner", retire_git(world))
    world.coord.folder.mkdir(parents=True)
    world.mirror.write_bytes(diverged_mirror(world))
    differs = CliRunner().invoke(asks_group, ["retire-copy", str(world.src.root)])
    assert differs.exit_code == 2
    assert json.loads(differs.output)["reason"] == "mirror_diverged"
    world.mirror.unlink()
    equal = CliRunner().invoke(asks_group, ["retire-copy", str(world.src.root)])
    assert equal.exit_code == 0 and json.loads(equal.output)["status"] == "equal"
