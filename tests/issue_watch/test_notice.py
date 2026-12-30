"""The notice after a cancelled approval: one comment, one note row (issue 775)."""

from __future__ import annotations

import json
import stat
from contextlib import contextmanager
from datetime import timedelta

import pytest

from superclaude.cli.issue_watch import audit, github, notice, record

from .conftest import (
    APPROVER_ID,
    FIXED_NOW,
    OWN_LOGIN,
    T_APPROVED,
    FailingStore,
    FakeRunner,
    default_events,
    label_event,
    marker_comment,
    result,
)
from .test_no_text import text_requests

REPO = "example-org/example-repo"
EVENT = 4242
T = "2026-11-07T12:00:00Z"
DAY = timedelta(days=1)


def _read_argv(page: int = 1, event_id: int = EVENT) -> tuple[str, ...]:
    return tuple(
        github.argv_comments(9, page, repo=REPO, marker=notice.marker(event_id))
    )


def _asked(runner: FakeRunner, items: list[dict], login: str = OWN_LOGIN):
    runner.script[_read_argv()] = result(json.dumps(items))
    return notice.already_posted(runner, 9, EVENT, login, lambda: 20.0, repo=REPO)


# --- the comment half --------------------------------------------------------


def test_marker_carries_the_event_id_and_rejects_anything_else():
    assert notice.marker(EVENT) == "<!-- sc:issue:approval-cancelled event=4242 -->"
    for bad in (0, -1, True, "7", None, 1.0):
        with pytest.raises(ValueError):
            notice.marker(bad)


def test_the_read_is_a_get_of_the_comments_with_the_marker_projection(fake_runner):
    runner = fake_runner()
    got = _asked(runner, [marker_comment(1, T)])
    assert got.value is True
    ((argv, _cwd),) = runner.calls
    assert argv[:4] == ("gh", "api", "--method", "GET")
    assert argv[4] == f"repos/{REPO}/issues/9/comments"
    assert notice.marker(EVENT) in argv[-1] and argv[-2] == "--jq"
    assert text_requests(argv) == []
    assert runner.timeouts == [20.0]


def test_a_marker_from_another_login_or_no_marker_does_not_count(fake_runner):
    assert _asked(fake_runner(), [marker_comment(1, T, login="someone")]).value is False
    assert _asked(fake_runner(), [marker_comment(1, T, marker=False)]).value is False
    assert _asked(fake_runner(), []).value is False
    assert _asked(fake_runner(), [marker_comment(1, T)], login="").value is False


def test_a_failed_read_is_returned_as_failed_and_no_time_makes_no_call(fake_runner):
    runner = fake_runner()
    runner.script[_read_argv()] = result(
        stderr="HTTP 429: API rate limit exceeded", returncode=1
    )
    got = notice.already_posted(runner, 9, EVENT, OWN_LOGIN, lambda: 20.0, repo=REPO)
    assert (got.value, got.kind) == (None, "rate_limited")
    runner.script[_read_argv()] = result(stderr="HTTP 404", returncode=1)
    got = notice.already_posted(runner, 9, EVENT, OWN_LOGIN, lambda: 20.0, repo=REPO)
    assert got.value is None and got.kind != "rate_limited"
    silent = fake_runner()
    got = notice.already_posted(silent, 9, EVENT, OWN_LOGIN, lambda: None, repo=REPO)
    assert (got.value, got.kind) == (None, "budget_exhausted")
    assert silent.calls == []


def test_the_post_is_exactly_one_post_of_the_constant_plus_the_marker():
    argv = notice.argv_post(9, EVENT, repo=REPO)
    assert argv == [
        "gh",
        "api",
        "--method",
        "POST",
        f"repos/{REPO}/issues/9/comments",
        "-f",
        f"body={notice.NOTICE_TEXT}\n\n<!-- sc:issue:approval-cancelled event=4242 -->",
        "--jq",
        ".id",
    ]
    assert text_requests(argv) == []
    assert "new work" in notice.NOTICE_TEXT and "{" not in notice.NOTICE_TEXT


def test_post_returns_sent_failed_or_rate_limited_and_never_raises(fake_runner):
    key = tuple(notice.argv_post(9, EVENT, repo=REPO))
    runner = fake_runner({key: result("123")})
    assert notice.post(runner, 9, EVENT, 7.0, repo=REPO) == notice.SENT
    assert runner.timeouts == [7.0]
    for reply in (
        result(stderr="HTTP 500", returncode=1),
        result(timed_out=True),
        result(spawn_error="no gh"),
    ):
        assert notice.post(fake_runner({key: reply}), 9, EVENT, 7.0, repo=REPO) == (
            notice.FAILED
        )
    limited = result(stderr="HTTP 403: API rate limit exceeded", returncode=1)
    assert (
        notice.post(fake_runner({key: limited}), 9, EVENT, 7.0, repo=REPO)
        == notice.RATE_LIMITED
    )

    class Boom:
        def run(self, argv, timeout, *, cwd=None):
            raise RuntimeError("boom")

    assert notice.post(Boom(), 9, EVENT, 7.0, repo=REPO) == notice.FAILED
    # an invalid repository or issue number makes no call and does not raise
    idle = fake_runner()
    assert notice.post(idle, 9, EVENT, 7.0, repo="not a repo") == notice.FAILED
    assert notice.post(idle, 0, EVENT, 7.0, repo=REPO) == notice.FAILED
    assert idle.calls == []


# --- the note half -----------------------------------------------------------


def _file(tmp_path):
    return tmp_path / notice.CANCELLED_FILE


def _raw(tmp_path) -> dict:
    return json.loads(_file(tmp_path).read_text("utf-8"))


def test_a_remembered_row_is_read_back_with_its_noted_at(tmp_path):
    assert notice.read_cancelled(tmp_path, FIXED_NOW) == ()
    assert notice.remember_cancelled(tmp_path, 9, EVENT, FIXED_NOW) is True
    assert notice.read_cancelled(tmp_path, FIXED_NOW) == (
        notice.Cancelled(9, EVENT, FIXED_NOW),
    )
    assert _raw(tmp_path) == {
        "9": {"approval_event_id": EVENT, "noted_at": T, "last_seen": T}
    }
    assert stat.S_IMODE(_file(tmp_path).stat().st_mode) == 0o600


def test_a_row_still_seen_keeps_noted_at_and_a_gap_over_14_days_renews_it(tmp_path):
    notice.remember_cancelled(tmp_path, 9, EVENT, FIXED_NOW)
    day13 = FIXED_NOW + 13 * DAY
    assert notice.remember_cancelled(tmp_path, 9, EVENT, day13) is True
    assert notice.read_cancelled(tmp_path, day13) == (
        notice.Cancelled(9, EVENT, FIXED_NOW),
    )
    assert _raw(tmp_path)["9"]["last_seen"] == "2026-11-20T12:00:00Z"
    # 20 days after that the row was not seen for more than 14 days: noted anew
    later = day13 + 20 * DAY
    assert notice.remember_cancelled(tmp_path, 9, EVENT, later) is True
    assert notice.read_cancelled(tmp_path, later) == (
        notice.Cancelled(9, EVENT, later),
    )


def test_a_row_the_watcher_keeps_seeing_is_never_dropped_by_age(tmp_path):
    for day in (0, 13, 26, 39):  # each sighting within 14 days of the one before
        assert notice.remember_cancelled(tmp_path, 9, EVENT, FIXED_NOW + day * DAY)
    # a row the watcher keeps seeing: 39 days after the first noting it is still
    # listed, with its first time
    assert notice.read_cancelled(tmp_path, FIXED_NOW + 39 * DAY) == (
        notice.Cancelled(9, EVENT, FIXED_NOW),
    )


def test_overlapping_writes_use_their_own_temporary_file(tmp_path, monkeypatch):
    # a second write that runs inside the first (while it serializes) must not
    # share its temporary file: afterwards the file is whole and readable
    real_dump = json.dump
    inner_done = []

    def dump_with_overlap(data, handle, **kw):
        if not inner_done:
            inner_done.append(True)
            assert notice.remember_cancelled(tmp_path, 10, 5, FIXED_NOW) is True
        real_dump(data, handle, **kw)

    monkeypatch.setattr(notice.json, "dump", dump_with_overlap)
    assert notice.remember_cancelled(tmp_path, 9, EVENT, FIXED_NOW) is True
    assert notice.read_cancelled(tmp_path, FIXED_NOW) == (
        notice.Cancelled(9, EVENT, FIXED_NOW),
    )  # the outer write won; the inner update is the one lost
    assert [p.name for p in tmp_path.iterdir()] == [notice.CANCELLED_FILE]


def test_a_row_not_seen_again_is_listed_at_13_days_and_left_out_at_15(tmp_path):
    notice.remember_cancelled(tmp_path, 9, EVENT, FIXED_NOW)
    before = _file(tmp_path).read_bytes()
    assert len(notice.read_cancelled(tmp_path, FIXED_NOW + 13 * DAY)) == 1
    assert notice.read_cancelled(tmp_path, FIXED_NOW + 15 * DAY) == ()
    assert _file(tmp_path).read_bytes() == before  # reading never writes
    # and the next write drops it for good
    notice.remember_cancelled(tmp_path, 10, 5, FIXED_NOW + 15 * DAY)
    assert set(_raw(tmp_path)) == {"10"}


def test_a_new_event_id_for_the_same_issue_replaces_the_row(tmp_path):
    notice.remember_cancelled(tmp_path, 9, EVENT, FIXED_NOW)
    later = FIXED_NOW + DAY
    notice.remember_cancelled(tmp_path, 9, EVENT + 1, later)
    assert notice.read_cancelled(tmp_path, later) == (
        notice.Cancelled(9, EVENT + 1, later),
    )


def test_above_500_rows_the_one_seen_longest_ago_is_dropped(tmp_path):
    rows = {
        str(n): {"approval_event_id": n, "noted_at": T, "last_seen": T}
        for n in range(1, 501)
    }
    rows["7"]["last_seen"] = "2026-11-06T12:00:00Z"  # the one seen longest ago
    _file(tmp_path).write_text(json.dumps(rows), "utf-8")
    assert notice.remember_cancelled(tmp_path, 501, 1, FIXED_NOW + DAY) is True
    kept = _raw(tmp_path)
    assert len(kept) == 500 and "7" not in kept and "501" in kept


@pytest.mark.parametrize(
    "content",
    [
        "not json",
        "[]",
        json.dumps({"abc": {"approval_event_id": 1, "noted_at": T, "last_seen": T}}),
        json.dumps({"09": {"approval_event_id": 1, "noted_at": T, "last_seen": T}}),
        json.dumps({"9": {"approval_event_id": "1", "noted_at": T, "last_seen": T}}),
        json.dumps({"9": {"approval_event_id": True, "noted_at": T, "last_seen": T}}),
        json.dumps({"9": {"approval_event_id": 0, "noted_at": T, "last_seen": T}}),
        json.dumps({"9": {"approval_event_id": 1, "noted_at": "soon", "last_seen": T}}),
        json.dumps({"9": {"approval_event_id": 1, "noted_at": T, "last_seen": None}}),
        json.dumps({"9": "row"}),
        json.dumps(
            {"9" * 5000: {"approval_event_id": 1, "noted_at": T, "last_seen": T}}
        ),
    ],
)
def test_a_malformed_file_or_row_reads_as_no_row(tmp_path, content):
    _file(tmp_path).write_text(content, "utf-8")
    assert notice.read_cancelled(tmp_path, FIXED_NOW) == ()
    # a malformed row counts as absent: the next note is written new
    assert notice.remember_cancelled(tmp_path, 9, EVENT, FIXED_NOW) is True
    assert notice.read_cancelled(tmp_path, FIXED_NOW) == (
        notice.Cancelled(9, EVENT, FIXED_NOW),
    )


def test_an_unreadable_file_is_left_alone(tmp_path, monkeypatch):
    assert notice.remember_cancelled(tmp_path, 9, EVENT, FIXED_NOW) is True
    before = _file(tmp_path).read_bytes()

    def denied(self, *args, **kwargs):
        raise PermissionError("fake: unreadable")

    with monkeypatch.context() as patch:
        patch.setattr("pathlib.Path.read_text", denied)
        assert notice.remember_cancelled(tmp_path, 10, EVENT, FIXED_NOW) is False
        assert notice.read_cancelled(tmp_path, FIXED_NOW) == ()
    assert _file(tmp_path).read_bytes() == before


def test_an_unwritable_state_directory_returns_false_without_raising(tmp_path):
    missing = tmp_path / "no-such-directory"
    assert notice.remember_cancelled(missing, 9, EVENT, FIXED_NOW) is False
    assert notice.read_cancelled(missing, FIXED_NOW) == ()
    assert notice.remember_cancelled(tmp_path, 0, EVENT, FIXED_NOW) is False
    assert notice.remember_cancelled(tmp_path, 9, 0, FIXED_NOW) is False
    assert not _file(tmp_path).exists()


# --- the step after the cycle ------------------------------------------------

EV = int(
    T_APPROVED.timestamp()
)  # the id the cycle gives the approval of the fake world
CYCLE_ID = "0" * 32


def _world(gh_world, *numbers: int):
    """Approved issues (default: issue 9) with the step's read and post served."""
    world = gh_world()
    for n in numbers or (9,):
        world.issue(n).serve_notice(n, EV)
    return world


def _send(world, tmp_state, cancelled=((9, EV),), **over):
    kwargs = {
        "cancelled": cancelled,
        "own_login": OWN_LOGIN,
        "cycle_id": CYCLE_ID,
        "host": "test-host",
        "repo": world.config.repo,
        "state_dir": tmp_state.state_dir,
        "store": tmp_state,
        "log": audit.AuditLog(tmp_state.state_dir),
        "runner": world.runner,
        "clock": world.clock,
        "timeout_for": lambda: 20.0,
    }
    kwargs.update(over)
    notice.send_due(**kwargs)


def _posts(world) -> list[tuple[str, ...]]:
    return [argv for argv in world.gh_argvs if "POST" in argv]


def _lines(tmp_state) -> list[tuple[str, int]]:
    """``(reason, issue)`` of every audit line, each checked against the schema."""
    path = tmp_state.state_dir / "audit.jsonl"
    if not path.exists():
        return []
    lines = [json.loads(ln) for ln in path.read_text("utf-8").splitlines()]
    for ln in lines:
        fields = {key: value for key, value in ln.items() if key != "kind"}
        assert audit.line(ln["kind"], **fields) == ln  # passes the schema check
        assert ln["kind"] == "warning" and ln["dry_run"] is False
        assert (ln["cycle_id"], ln["host"], ln["login"]) == (
            CYCLE_ID,
            "test-host",
            OWN_LOGIN,
        )
        assert audit.REASON_TABLE[ln["reason"]] == ("warning", 0)
    return [(ln["reason"], ln["issue"]) for ln in lines]


def _rows(tmp_state) -> dict:
    return _raw(tmp_state.state_dir)


def _later_field_event(world, event: str):
    return label_event(
        3,
        event,
        world.config.approval_label,
        T_APPROVED + timedelta(minutes=10),
        actor_id=APPROVER_ID,
        actor_login=OWN_LOGIN,
    )


def test_the_first_run_posts_one_notice_and_a_second_run_posts_none(
    tmp_state, gh_world
):
    world = _world(gh_world)
    _send(world, tmp_state, timeout_for=lambda: 7.0)
    assert _posts(world) == [tuple(notice.argv_post(9, EV, repo=world.config.repo))]
    assert world.runner.timeouts == [7.0, 7.0, 7.0]  # marker read, field events, post
    first = _rows(tmp_state)
    assert list(first) == ["9"] and first["9"]["approval_event_id"] == EV
    assert _lines(tmp_state) == [("notice_sent", 9)]
    world.clock.advance(300)
    calls = len(world.runner.calls)
    _send(world, tmp_state)
    assert len(_posts(world)) == 1
    assert len(world.runner.calls) == calls + 1  # the marker read only
    second = _rows(tmp_state)
    assert second["9"]["noted_at"] == first["9"]["noted_at"]
    assert second["9"]["last_seen"] > first["9"]["last_seen"]
    assert _lines(tmp_state) == [("notice_sent", 9)]


def test_a_fresh_approval_cancelled_again_gets_a_new_notice_and_replaces_the_row(
    tmp_state, gh_world
):
    world = _world(gh_world)
    _send(world, tmp_state)
    newer = int((T_APPROVED + timedelta(minutes=10)).timestamp())
    world.update(
        9, events=[*default_events(world.config), _later_field_event(world, "labeled")]
    )
    world.serve_notice(9, newer)
    world.clock.advance(900)
    _send(world, tmp_state, cancelled=((9, newer),))
    assert _posts(world) == [
        tuple(notice.argv_post(9, EV, repo=world.config.repo)),
        tuple(notice.argv_post(9, newer, repo=world.config.repo)),
    ]
    assert _rows(tmp_state)["9"]["approval_event_id"] == newer
    assert _lines(tmp_state) == [("notice_sent", 9), ("notice_sent", 9)]


def test_a_set_off_switch_posts_none_and_still_writes_the_note(tmp_state, gh_world):
    world = _world(gh_world)
    (tmp_state.state_dir / "DISABLED").touch()
    _send(world, tmp_state)
    assert world.runner.calls == []
    assert list(_rows(tmp_state)) == ["9"] and _lines(tmp_state) == []


def test_a_stored_wait_in_the_future_makes_no_call_and_still_writes_the_note(
    tmp_state, gh_world
):
    world = _world(gh_world)
    wait = world.clock.now() + timedelta(minutes=30)
    tmp_state.save(record.set_next_permitted(tmp_state.load(), wait))
    _send(world, tmp_state)
    assert world.runner.calls == []
    assert list(_rows(tmp_state)) == ["9"] and _lines(tmp_state) == []
    world.clock.advance(1801)  # the wait is over: the comment goes out
    _send(world, tmp_state)
    assert len(_posts(world)) == 1


def test_no_time_left_makes_no_call_writes_no_line_and_still_notes(tmp_state, gh_world):
    world = _world(gh_world)
    _send(world, tmp_state, timeout_for=lambda: None)
    assert world.runner.calls == []
    assert list(_rows(tmp_state)) == ["9"] and _lines(tmp_state) == []


@pytest.mark.parametrize("event", ["labeled", "unlabeled"])
def test_a_newer_set_event_or_a_newer_clearing_posts_none(tmp_state, gh_world, event):
    world = _world(gh_world)
    world.update(
        9, events=[*default_events(world.config), _later_field_event(world, event)]
    )
    _send(world, tmp_state)
    assert _posts(world) == [] and len(world.runner.calls) == 2
    assert list(_rows(tmp_state)) == ["9"] and _lines(tmp_state) == []


@pytest.mark.parametrize("call", ["notice_read", "approval_events"])
def test_a_failed_read_posts_none_and_writes_the_failed_line(tmp_state, gh_world, call):
    world = _world(gh_world, 9, 10)
    world.fail(call, "failed", n=9)
    _send(world, tmp_state, cancelled=((9, EV), (10, EV)))
    assert _posts(world) == [tuple(notice.argv_post(10, EV, repo=world.config.repo))]
    assert _lines(tmp_state) == [("notice_failed", 9), ("notice_sent", 10)]
    assert tmp_state.load().next_permitted_at is None
    _send(world, tmp_state)  # a later run tries again
    assert len(_posts(world)) == 2


class _SpyStore:
    """Delegates to a real store and records the order of the calls."""

    def __init__(self, real, fail_load: int = 0):
        self.real, self.seen, self.fail_load = real, [], fail_load
        self.state_dir = real.state_dir

    def disabled(self):
        return self.real.disabled()

    def load(self):
        self.seen.append("load")
        if self.seen.count("load") == self.fail_load:
            raise RuntimeError("fake: unreadable store")
        return self.real.load()

    def save(self, doc):
        self.seen.append("save")
        self.real.save(doc)

    @contextmanager
    def lock(self):
        self.seen.append("lock")
        with self.real.lock():
            yield
        self.seen.append("unlock")


@pytest.mark.parametrize("call", ["notice_read", "approval_events", "notice_post"])
def test_a_rate_limit_reply_stores_the_wait_and_ends_the_calls_of_the_run(
    tmp_state, gh_world, call
):
    world = _world(gh_world, 9, 10)
    world.fail(call, "rate", n=9)
    store = _SpyStore(tmp_state)
    _send(world, tmp_state, cancelled=((9, EV), (10, EV)), store=store)
    assert store.seen == ["load", "lock", "load", "save", "unlock"]
    assert tmp_state.load().next_permitted_at == world.clock.now() + timedelta(hours=1)
    made = {"notice_read": 1, "approval_events": 2, "notice_post": 3}[call]
    assert len(world.runner.calls) == made  # nothing for issue 10, nothing after
    assert sorted(_rows(tmp_state)) == ["10", "9"]
    assert _lines(tmp_state) == [("notice_rate_limited", 9)]
    _send(world, tmp_state, cancelled=((9, EV), (10, EV)))  # inside the stored wait
    assert len(world.runner.calls) == made


def test_a_rate_limit_whose_wait_cannot_be_saved_still_writes_the_line(
    tmp_state, gh_world
):
    world = _world(gh_world, 9, 10)
    world.fail("notice_read", "rate", n=9)
    store = FailingStore(tmp_state, fail_saves=(1,))
    _send(world, tmp_state, cancelled=((9, EV), (10, EV)), store=store)
    assert tmp_state.load().next_permitted_at is None
    assert len(world.runner.calls) == 1
    assert _lines(tmp_state) == [("notice_rate_limited", 9)]


def test_a_failed_post_writes_the_failed_line_and_a_later_run_posts(
    tmp_state, gh_world
):
    world = _world(gh_world)
    world.fail("notice_post", "failed", n=9)
    _send(world, tmp_state)
    assert world.notices[(9, EV)] == [] and list(_rows(tmp_state)) == ["9"]
    assert _lines(tmp_state) == [("notice_failed", 9)]
    _send(world, tmp_state)
    assert len(world.notices[(9, EV)]) == 1
    assert _lines(tmp_state) == [("notice_failed", 9), ("notice_sent", 9)]


def test_a_failed_note_write_writes_note_failed_and_the_comment_still_goes_out(
    tmp_state, gh_world
):
    world = _world(gh_world)
    (tmp_state.state_dir / notice.CANCELLED_FILE).mkdir()  # the write cannot replace it
    _send(world, tmp_state)
    assert len(_posts(world)) == 1
    assert _lines(tmp_state) == [("note_failed", 9), ("notice_sent", 9)]


def test_when_note_and_audit_writes_both_fail_every_comment_still_goes_out(
    tmp_state, gh_world
):
    world = _world(gh_world, 9, 10)
    (tmp_state.state_dir / notice.CANCELLED_FILE).mkdir()

    class NoLog:
        def append(self, line):
            raise OSError("fake: read-only state directory")

    with pytest.raises(OSError, match="read-only state directory"):
        _send(world, tmp_state, cancelled=((9, EV), (10, EV)), log=NoLog())
    assert _posts(world) == [
        tuple(notice.argv_post(n, EV, repo=world.config.repo)) for n in (9, 10)
    ]


def test_a_held_audit_error_after_a_rate_limit_leads_to_no_further_call(
    tmp_state, gh_world
):
    world = _world(gh_world, 9, 10)
    world.fail("notice_read", "rate", n=9)

    class NoLog:
        def append(self, line):
            raise OSError("fake: read-only state directory")

    with pytest.raises(OSError):
        _send(world, tmp_state, cancelled=((9, EV), (10, EV)), log=NoLog())
    assert len(world.runner.calls) == 1
    assert sorted(_rows(tmp_state)) == ["10", "9"]


def test_an_exception_for_the_first_approval_leaves_the_second_its_two_notices(
    tmp_state, gh_world
):
    world = _world(gh_world, 9, 10)
    store = _SpyStore(tmp_state, fail_load=1)
    _send(world, tmp_state, cancelled=((9, EV), (10, EV)), store=store)
    assert _posts(world) == [tuple(notice.argv_post(10, EV, repo=world.config.repo))]
    assert sorted(_rows(tmp_state)) == ["10", "9"]
    assert _lines(tmp_state) == [("notice_failed", 9), ("notice_sent", 10)]


def test_the_step_never_passes_issue_text_and_writes_only_the_one_post(
    tmp_state, gh_world
):
    world = _world(gh_world)
    _send(world, tmp_state)
    for argv in world.gh_argvs:
        assert text_requests(argv) == []
    writes = [
        argv for argv in world.gh_argvs if "GET" not in argv and "graphql" not in argv
    ]
    assert writes == _posts(world)
