"""pull and carryover (wave 1): snapshot counts, the current-snapshot rule, and the carry-over read of /sc:closeout's note."""

import json
from datetime import timedelta
from pathlib import Path

import iterplan  # noqa: E402
import pytest
from lib import state, tables  # noqa: E402

from .snapworld import (  # noqa: E402
    BASE,
    NOW,
    SAMPLE,
    World,
    issue,
    item,
    make_run,
    pr,
    single,
)

NOTE_TEMPLATE = (
    Path(__file__).resolve().parents[3]
    / "src"
    / "superclaude"
    / "skills"
    / "sc-closeout-protocol"
    / "templates"
    / "not-done-note.md"
)


def closeout_comment(
    pr_number,
    verdict,
    remaining="- first thing\n- second thing",
    why="the migration is not written",
):
    """A comment built from the real closeout template, with the verdict of the marker replaced when it is not `not_done`."""
    text = NOTE_TEMPLATE.read_text()
    text = text.split("-->\n", 1)[1]  # drop the template's own slot comment
    for slot, value in (
        ("{{REPO}}", "sample-org/web"),
        ("{{PR}}", str(pr_number)),
        ("{{DATE}}", "2026-12-05"),
        ("{{NAME}}", "A Person"),
        ("{{COMMIT}}", "abc123"),
        ("{{REMAINING}}", remaining),
        ("{{REASON}}", why),
    ):
        text = text.replace(slot, value)
    return {"body": text.replace("verdict=not_done", f"verdict={verdict}")}


@pytest.fixture
def world():
    w = World()
    w.issues["sample-org/web"] = [
        issue(12, ["lou-sample"]),
        issue(13),
        issue(14, parent="sample-org/web/issues/12"),
    ]
    w.issues["sample-org/docs"] = [issue(5)]
    w.pulls["sample-org/web"] = [
        pr(40, "Work on #12", "Closes #12", merged=True, base=BASE)
    ]
    w.board = [
        item(
            12,
            "sample-org/web",
            "Iteration 3",
            [single("Size", "M"), single("Status", "Ready")],
        ),
        item(13, "sample-org/web", "Iteration 3"),
        item(14, "sample-org/web", "Iteration 3"),
        item(5, "sample-org/docs", "Iteration 4"),
        item(99, "other-org/elsewhere", "Iteration 3"),
    ]
    return w


def drive(capsys, run, *argv):
    code = iterplan.main([*argv, "--run", str(run.path), "--session", "s1"])
    out = capsys.readouterr().out
    lines = [ln for ln in out.splitlines() if ln.startswith("ITERPLAN ")]
    assert len(lines) == 1, out
    return code, lines[0]


# ---------------------------------------------------------------- pull
def test_a_pull_writes_the_snapshot_and_the_tables_and_current_last(
    world, tmp_path, monkeypatch, capsys
):
    run = make_run(tmp_path, world, monkeypatch)
    world.blocked[("sample-org/web", 13)] = (
        None  # a refused read is unknown, never no blocker
    )
    world.blocked[("sample-org/web", 14)] = [
        {"number": 12, "state": "open", "repository": {"full_name": "sample-org/web"}}
    ]
    code, line = drive(capsys, run, "pull")
    assert code == 0 and "count_agrees=yes" in line
    stamp = run.p("snapshot", "current").read_text().strip()
    assert (
        stamp == "20261212T060000Z"
        and run.p("snapshot", stamp, "issues.json").is_file()
    )
    keys = {r["key"]: r for r in tables.read(run.p("keys.tsv"))}
    assert set(keys) == {
        "WEB-12",
        "WEB-13",
        "WEB-14",
        "DOCS-5",
    }  # the pull request listed as an issue is dropped
    assert (
        keys["WEB-12"]["assignees"] == "lou-sample"
        and keys["WEB-12"]["iteration"] == "Iteration 3"
        and keys["WEB-12"]["repo_node_id"] == "R_web"
    )
    board = {r["key"]: r for r in tables.read(run.p("board.tsv"))}
    assert (
        board["WEB-12"]["size"] == "M" and "WEB-99" not in board and len(board) == 4
    )  # an unconfigured repository's item is ignored
    assert {
        (r["field"], r["value"])
        for r in tables.read(run.p("fields.tsv"))
        if r["key"] == "WEB-12"
    } == {("Size", "M"), ("Status", "Ready")}
    assert tables.read(run.p("parents.tsv")) == [
        {"child": "WEB-14", "parent": "WEB-12"}
    ]
    blocked = {
        (r["key"], r["blocker"], r["blocker_state"])
        for r in tables.read(run.p("blocked-by.tsv"))
    }
    assert blocked == {
        ("WEB-13", "", "unknown"),
        ("WEB-14", "WEB-12", "open"),
    }  # DOCS is out of scope: no blocker read
    assert not any(
        "sample-org/docs/issues/5/dependencies" in " ".join(c) for c in world.calls
    )
    known = {(r["key"], r["kind"], r["state"]) for r in tables.read(run.p("known.tsv"))}
    assert ("WEB-40", "pull-request", "merged") in known and (
        "WEB-12",
        "issue",
        "open",
    ) in known
    assert state.latest(run, "pull", 1)["extra"]["count_agrees"] is True


def test_a_second_count_that_differs_fails_with_snapshot_count_and_keeps_the_old_snapshot(
    world, tmp_path, monkeypatch, capsys
):
    run = make_run(tmp_path, world, monkeypatch)
    assert drive(capsys, run, "pull")[0] == 0
    first = run.p("snapshot", "current").read_text()
    keys_before = run.p("keys.tsv").read_bytes()
    monkeypatch.setattr(state, "utc_now", lambda: NOW + timedelta(seconds=5))
    world.counts["web"] = 7  # 42 issues appeared in an hour
    code, line = drive(capsys, run, "pull")
    assert (
        code == 1
        and "E-ITER-SNAPSHOT-COUNT" in line
        and "WEB: snapshot 3, live 7" in line
    )
    assert (
        run.p("snapshot", "current").read_text() == first
        and run.p("keys.tsv").read_bytes() == keys_before
    )
    assert (
        len(list(run.p("snapshot").iterdir())) == 2
    )  # the first snapshot folder and `current`: the failed pull wrote none
    rec = state.latest(run, "pull")
    assert rec["status"] == "failed" and rec["extra"]["count_agrees"] is False


def test_one_re_pull_is_allowed_before_the_count_fails(
    world, tmp_path, monkeypatch, capsys
):
    run = make_run(tmp_path, world, monkeypatch)
    world.counts["web"] = [9, 3]  # differs once, then agrees with the 3 open issues
    code, line = drive(capsys, run, "pull")
    assert code == 0 and "count_agrees=yes" in line


def test_an_incomplete_board_read_fails_the_pull(world, tmp_path, monkeypatch, capsys):
    run = make_run(tmp_path, world, monkeypatch)
    world.board_total = len(world.board) + 3
    code, line = drive(capsys, run, "pull")
    assert code == 1 and "board" in line and not run.p("snapshot", "current").exists()


def test_pull_refresh_is_not_built(world, tmp_path, monkeypatch, capsys):
    run = make_run(tmp_path, world, monkeypatch)
    code, line = drive(capsys, run, "pull", "--refresh")
    assert code == 2 and "not built in this version" in line
    assert (
        not run.p("snapshot").exists() and not world.calls
    )  # nothing was read or written


# ---------------------------------------------------------------- carryover
def test_carryover_copies_a_not_done_note_and_marks_no_status_note_needed(
    world, tmp_path, monkeypatch, capsys
):
    run = make_run(tmp_path, world, monkeypatch)
    world.comments[("sample-org/web", 12)] = [
        {"body": "just a comment"},
        closeout_comment(40, "not_done"),
    ]
    world.comments[("sample-org/web", 14)] = [
        closeout_comment(41, "done")
    ]  # a marker that names another verdict
    assert drive(capsys, run, "pull")[0] == 0
    code, line = drive(capsys, run, "carryover")
    assert code == 0 and "count=3" in line and "from_closeout_note=1" in line
    rows = {r["key"]: r for r in tables.read(run.p("carryover.tsv"))}
    assert set(rows) == {
        "WEB-12",
        "WEB-13",
        "WEB-14",
    }  # the ending iteration's open issues; DOCS-5 is Iteration 4
    noted = rows["WEB-12"]
    assert noted["source"] == "closeout-note" and noted["needs_status_note"] == "no"
    assert (
        noted["remaining"] == "first thing | second thing"
        and noted["why"] == "the migration is not written"
    )
    for key in ("WEB-13", "WEB-14"):
        assert (
            rows[key]["source"] == "none"
            and rows[key]["needs_status_note"] == "yes"
            and rows[key]["remaining"] == ""
            and rows[key]["why"] == ""
        )
    assert (
        noted["merged_pr"] == "40"
        and noted["merged_branch"] == BASE
        and noted["needs_route"] == "yes"
    )
    assert (
        rows["WEB-13"]["needs_route"] == "no"
        and noted["assignees"] == "lou-sample"
        and noted["iteration"] == "Iteration 3"
    )


def test_the_latest_not_done_note_wins_and_a_later_other_verdict_does_not_replace_it(
    world, tmp_path, monkeypatch, capsys
):
    run = make_run(tmp_path, world, monkeypatch)
    world.comments[("sample-org/web", 12)] = [
        closeout_comment(40, "not_done", "- old item", "old reason"),
        closeout_comment(41, "not_done", "- new item", "new reason"),
        closeout_comment(42, "done"),
    ]
    drive(capsys, run, "pull")
    drive(capsys, run, "carryover")
    row = {r["key"]: r for r in tables.read(run.p("carryover.tsv"))}["WEB-12"]
    assert row["remaining"] == "new item" and row["why"] == "new reason"


def test_carryover_and_ongoing_need_a_complete_snapshot(
    world, tmp_path, monkeypatch, capsys
):
    run = make_run(tmp_path, world, monkeypatch)
    for verb in ("carryover", "ongoing"):
        code, line = drive(capsys, run, verb)
        assert code == 1 and "E-ITER-SNAPSHOT-COUNT" in line


def test_ends_1_holds_only_with_all_three_tables_and_an_agreeing_count(
    world, tmp_path, monkeypatch, capsys
):
    run = make_run(tmp_path, world, monkeypatch)
    assert not state.ENDS[1](run)
    drive(capsys, run, "pull")
    assert not state.ENDS[1](run)
    drive(capsys, run, "carryover")
    assert not state.ENDS[1](run)
    drive(capsys, run, "ongoing")
    assert state.ENDS[1](run)
    run.p("ongoing.tsv").unlink()
    assert not state.ENDS[1](run)
    drive(capsys, run, "ongoing")
    assert state.ENDS[1](run)
    monkeypatch.setattr(state, "utc_now", lambda: NOW + timedelta(seconds=9))
    world.counts["web"] = 99
    assert drive(capsys, run, "pull")[0] == 1
    assert not state.ENDS[1](run)  # the latest pull's count disagreed


def test_the_config_copy_is_unchanged_by_the_verbs(
    world, tmp_path, monkeypatch, capsys
):
    run = make_run(tmp_path, world, monkeypatch)
    before = run.p("config.lock.json").read_bytes()
    for verb in ("pull", "carryover", "ongoing"):
        assert drive(capsys, run, verb)[0] == 0
    assert (
        run.p("config.lock.json").read_bytes() == before
        and json.loads(before)["organization"] == SAMPLE["organization"]
    )
