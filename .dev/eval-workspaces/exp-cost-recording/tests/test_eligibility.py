"""The walk that picks 12 finished packages without looking at a gap (issue 1666, part 02)."""

import json
import os
import time

import builders as b
import packages as p
import pytest
from expcost import eligibility

OLD = time.time() - 7200


def age(folder):
    for path in folder.rglob("*.jsonl"):
        os.utime(path, (OLD, OLD))


def name(number):
    return f"TASK-WF-made-20260101-{number:06d}"


def make(tmp_path, number, *, total=(3, 0, 0, 3), main=None, lines=None, helper=None, after=(), record=True, sid=None):
    """One package and its one session; the defaults are eligible."""
    done, projects = tmp_path / "done", tmp_path / "projects"
    pkg, sid = name(number), sid or f"s{number}"
    rec = f"/x/.dev/tasks/to-do/{pkg}/progress.md"
    ids = f"{number}-"
    records = main or [
        *p.turn(ids + "1", 0, 1, p.bash("c1", p.start(1), rec=rec)),
        *p.turn(ids + "2", 10, 2, p.bash("c2", p.done(1), rec=rec)),
    ]
    totals = [b.total({"model-a": total})] if total is not None else []
    folder = projects / "-home-x-IronClaude"
    b.write_session(folder, sid, [*records, *totals, *after])
    if helper is not None:
        b.write_helper(folder, sid, "h", helper)
    (done / pkg).mkdir(parents=True, exist_ok=True)
    if record:
        b.write_record(done / pkg, lines or [p.start(1), p.done(1)])
    age(projects)
    return pkg


def walk(tmp_path, **more):
    return eligibility.walk(tmp_path / "done", tmp_path / "projects", tmp_path / "private", **more)


def reasons(result):
    return {row["package"]: row["reason"] for row in result["rejected"]}


def twelve(tmp_path, start=1, **more):
    return [make(tmp_path, number, **more) for number in range(start, start + 12)]


def test_the_twelve_newest_of_thirteen_are_taken_and_copied_with_their_helpers(tmp_path):
    twelve(tmp_path, start=1)
    make(tmp_path, 13, helper=p.turn("13-h", 5, 4))
    got = walk(tmp_path)
    assert [row["package"] for row in got["accepted"]] == [name(n) for n in range(13, 1, -1)]
    assert got["count"] == 12 and got["rejected"] == []
    copies = tmp_path / "private" / "copies" / name(13) / "-home-x-IronClaude"
    assert (copies / "s13.jsonl").is_file() and (copies / "s13" / "subagents" / "agent-h.jsonl").is_file()
    assert sorted(got["accepted"][0]["files"]) == [
        f"{name(13)}/-home-x-IronClaude/s13.jsonl",
        f"{name(13)}/-home-x-IronClaude/s13/subagents/agent-h.jsonl",
    ]
    assert got["accepted"][0]["sessions"] == [{"project": "-home-x-IronClaude", "id": "s13"}]
    assert json.loads((tmp_path / "private" / "walk.json").read_text()) == got
    assert (tmp_path / "private").stat().st_mode & 0o777 == 0o700


def test_fewer_than_twelve_leaves_no_copy(tmp_path):
    for number in range(1, 12):
        make(tmp_path, number)
    got = walk(tmp_path)
    assert got["count"] == 11 and not (tmp_path / "private" / "copies").exists()


def test_each_fault_is_rejected_with_its_own_reason(tmp_path):
    pkg = name(1)
    rec = f"/x/.dev/tasks/to-do/{pkg}/progress.md"
    stale = make(tmp_path, 1, after=p.turn("late", 30, 1))
    falling = make(tmp_path, 2, after=[b.total({"model-a": (1, 0, 0, 1)})])
    unmatched = make(tmp_path, 3, lines=[p.start(1), p.done(1), p.done(2)])
    broken = make(tmp_path, 4, after=[b.other("no-such-type")])
    fraction = make(tmp_path, 5, total=(1.5, 0, 0, 3))
    missing = make(tmp_path, 6, main=[
        *p.turn("6-1", 0, 1, p.bash("c1", p.start(1), rec=rec.replace(pkg, name(6)))),
        *p.turn("6-a", 5, 1, b.agent("a1"), helpers={"a1": "gone"}),
        *p.turn("6-2", 10, 1, p.bash("c2", p.done(1), rec=rec.replace(pkg, name(6)))),
    ])
    no_record = make(tmp_path, 7, record=False)
    recent = make(tmp_path, 8)
    no_total = make(tmp_path, 9, total=None)
    helper_late = make(tmp_path, 10, helper=p.turn("10-h", 99, 1))
    no_session = name(11)
    b.write_record(tmp_path / "done" / no_session, [p.start(1)])
    left = make(tmp_path, 12, sid="left-id")
    os.utime(tmp_path / "projects" / "-home-x-IronClaude" / "s8.jsonl")  # after every make, which ages the files
    got = walk(tmp_path, leave_out_ids=["left-id", "nowhere"])
    assert reasons(got) == {
        stale: "stale-total", falling: "falling-total", unmatched: "unmatched-record", broken: "unreadable",
        fraction: "total-count", missing: "missing-helper", no_record: "no-record", recent: "recent",
        no_total: "no-total", helper_late: "stale-total", no_session: "no-session", left: "left-out-session",
    }
    assert got["left_out_ids"] == {"left-id": True, "nowhere": False}


def test_a_count_error_in_a_reply_is_rejected(tmp_path):
    bad = b.reply("1-bad")
    bad["message"]["usage"]["output_tokens"] = -1
    pkg = name(1)
    rec = f"/x/.dev/tasks/to-do/{pkg}/progress.md"
    make(tmp_path, 1, main=[*p.turn("1-1", 0, 1, p.bash("c1", p.start(1), rec=rec)), bad,
                            *p.turn("1-2", 10, 2, p.bash("c2", p.done(1), rec=rec))])
    assert reasons(walk(tmp_path)) == {pkg: "count-error"}


def test_a_file_that_cannot_be_opened_rejects_instead_of_stopping(tmp_path):
    pkg = make(tmp_path, 1)
    (tmp_path / "projects" / "-home-x-IronClaude" / "gone.jsonl").symlink_to(tmp_path / "nothing")
    assert reasons(walk(tmp_path)) == {pkg: "unreadable"}


@pytest.mark.parametrize("kind", ["broken-link", "no-permission", "record-not-utf-8"])
def test_a_helper_or_record_that_cannot_be_read_rejects_instead_of_stopping(tmp_path, kind):
    pkg = make(tmp_path, 1, helper=p.turn("1-h", 5, 1))
    helpers = tmp_path / "projects" / "-home-x-IronClaude" / "s1" / "subagents"
    if kind == "broken-link":
        (helpers / "agent-gone.jsonl").symlink_to(tmp_path / "nothing")
    elif kind == "no-permission":
        (helpers / "agent-h.jsonl").chmod(0)
    else:
        (tmp_path / "done" / pkg / "progress.md").write_bytes(b"\xff\n")
    assert reasons(walk(tmp_path)) == {pkg: "unreadable"}


@pytest.mark.parametrize("field, value", [("message", "text"), ("timestamp", 5)])
def test_a_badly_formed_reply_line_is_a_count_error(tmp_path, field, value):
    pkg = name(1)
    rec = f"/x/.dev/tasks/to-do/{pkg}/progress.md"
    bad = b.reply("1-bad")
    bad[field] = value
    make(tmp_path, 1, main=[*p.turn("1-1", 0, 1, p.bash("c1", p.start(1), rec=rec)), bad,
                            *p.turn("1-2", 10, 2, p.bash("c2", p.done(1), rec=rec))])
    assert reasons(walk(tmp_path))[pkg] in ("count-error", "unreadable")


def test_a_left_out_package_is_not_walked(tmp_path):
    twelve(tmp_path, start=2)
    make(tmp_path, 14)
    got = walk(tmp_path, leave_out_names=[name(14), "TASK-WF-not-there-20260101-000000"])
    assert name(14) not in [row["package"] for row in got["accepted"]] and got["count"] == 12
    assert got["left_out_packages"] == {name(14): True, "TASK-WF-not-there-20260101-000000": False}


def test_the_size_of_the_gap_is_never_looked_at(tmp_path):
    twelve(tmp_path, total=(10**9, 10**9, 10**9, 10**9))
    assert walk(tmp_path)["count"] == 12


def test_a_private_folder_with_a_file_is_refused(tmp_path):
    make(tmp_path, 1)
    (tmp_path / "private").mkdir()
    (tmp_path / "private" / "old").write_text("x")
    with pytest.raises(eligibility.Refused):
        walk(tmp_path)


def test_the_command_prints_no_text(tmp_path, capsys):
    make(tmp_path, 1)
    args = [str(tmp_path / "done"), str(tmp_path / "projects"), str(tmp_path / "private")]
    assert eligibility.main(args) == 0
    out = capsys.readouterr().out
    assert "count=1" in out and b.MARKER not in out
    assert b.MARKER not in (tmp_path / "private" / "walk.json").read_text()
