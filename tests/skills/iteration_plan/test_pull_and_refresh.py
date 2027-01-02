"""pull and carryover (wave 1): snapshot counts, the current-snapshot rule, and the carry-over read of /sc:closeout's note."""

import re
from datetime import timedelta
from pathlib import Path

import iterplan  # noqa: E402
import pytest
from lib import cards, state, tables  # noqa: E402

from .snapworld import (  # noqa: E402
    BASE,
    NOW,
    World,
    issue,
    item,
    make_run,
    pr,
    single,
)
from .test_checks_cards_buckets_links import Box  # noqa: E402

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
    code = iterplan.main([*argv, "--run", str(run.path)])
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


def test_a_refresh_writes_refresh_md_clears_waves_2_and_later_and_prepare_judges_only_new_and_edited_issues(
    world, tmp_path, monkeypatch, capsys
):
    run = make_run(tmp_path, world, monkeypatch)
    assert drive(capsys, run, "pull", "--refresh")[0] == 1  # nothing to refresh yet
    for verb in ("pull", "carryover", "ongoing", "prepare"):
        assert drive(capsys, run, verb)[0] == 0
    box = Box(run, world)
    box.fill(**{"evidence-read": "the merged work in PR 40"})
    assert drive(capsys, run, "check", "cards")[0] == 0
    assert state.ended_waves(run) == [1, 2]
    first = cards.card_blocks(box.stub().read_text())
    monkeypatch.setattr(state, "utc_now", lambda: NOW + timedelta(hours=3))
    web = world.issues["sample-org/web"]
    world.issues["sample-org/web"] = [
        i
        for i in web
        if i["number"] != 13  # closed
    ] + [issue(15, title="A new issue")]  # opened
    edited = next(i for i in world.issues["sample-org/web"] if i["number"] == 14)
    edited.update(body="the scope changed", updated_at="2026-12-12T01:00:00Z")
    world.board = [b for b in world.board if b["content"]["number"] != 13] + [
        item(15, "sample-org/web", "Iteration 3")
    ]
    code, line = drive(capsys, run, "pull", "--refresh")
    assert code == 0 and "closed=1 opened=1 changed=1" in line, line
    text = run.p("refresh.md").read_text()
    for want in (
        "Closed since: 1",
        "Opened since: 1",
        "Changed since (a later updatedAt): 1",
        "WEB-13",
        "WEB-15",
        "WEB-14",
        "`develop`, as at intake",
        "merged into `develop`",
    ):
        assert want in text, want
    assert state.ended_waves(run) == [1]  # waves 2 and later are not ended
    code, line = drive(capsys, run, "prepare")
    assert (
        code == 0 and "issues=2" in line and "workers=1" in line and "reused=1" in line
    )
    assert set(cards.parse_cards(box.stub().read_text())) == {"WEB-14", "WEB-15"}
    reused = cards.card_blocks(run.p("cards", "reused.md").read_text())
    assert reused == {"WEB-12": first["WEB-12"]}  # the unchanged card, byte for byte


def test_prepare_place_keeps_every_earlier_theme_line_and_asks_only_for_the_new_issue(
    world, tmp_path, monkeypatch, capsys
):
    run = make_run(tmp_path, world, monkeypatch)
    for verb in ("pull", "carryover", "ongoing", "prepare"):
        assert drive(capsys, run, verb)[0] == 0
    box = Box(run, world)
    box.fill()
    assert drive(capsys, run, "check", "cards")[0] == 0
    assert drive(capsys, run, "prepare", "merge")[0] == 0
    buckets = run.p("plan", "buckets.md")
    buckets.write_text(
        buckets.read_text()
        .replace(
            "{{RF_PLACEHOLDER:themes}}",
            "### Theme: Invoice fixes\nfeature: payments\nfeature_reason: listed\n"
            "- WEB-12 | 1 | the total is wrong\n- WEB-13 | 2 | tidy only\n"
            "### Theme: Old form\nfeature: other\nfeature_reason: none\n- WEB-14 | 1 | a form",
        )
        .replace(
            "{{RF_PLACEHOLDER:dependencies}}",
            "- WEB-14 -> WEB-13 | hard | - | - | the card says so",
        )
    )
    assert drive(capsys, run, "check", "buckets")[0] == 0
    world.issues["sample-org/web"] = [
        i for i in world.issues["sample-org/web"] if i["number"] != 13
    ] + [issue(15, title="A new issue")]
    world.board.append(item(15, "sample-org/web", "Iteration 3"))
    assert drive(capsys, run, "pull", "--refresh")[0] == 0
    assert drive(capsys, run, "prepare")[0] == 0
    box.fill()
    assert drive(capsys, run, "check", "cards")[0] == 0
    code, line = drive(capsys, run, "prepare", "place")
    assert (
        code == 0
        and "worker=place-01" in line
        and "new=1" in line
        and "dropped=1" in line
    )
    stub = buckets.read_text()
    assert (
        "New issues to place: WEB-15" in stub and "WEB-13" not in stub
    )  # the closed one dropped out
    assert (
        "- WEB-12 | 1 | the total is wrong" in stub and "- WEB-14 | 1 | a form" in stub
    )
    assert "-> WEB-13" not in stub  # a dependency line on a closed issue dropped out
    assert "@@" not in run.p("prompts", "place-01.md").read_text()
    filled = re.sub(
        r"\{\{RF_PLACEHOLDER:add-1\}\}", "- WEB-15 | 2 | joins the invoice work", stub
    )
    filled = filled.replace("{{RF_PLACEHOLDER:add-2}}", "").replace(
        "{{RF_PLACEHOLDER:themes}}", ""
    )
    buckets.write_text(filled.replace("{{RF_PLACEHOLDER:dependencies}}", ""))
    code, line = drive(capsys, run, "check", "buckets")
    assert code == 0 and "themes=2" in line, line
    buckets.write_text(
        buckets.read_text().replace(
            "- WEB-12 | 1 | the total is wrong", "- WEB-12 | 1 | changed"
        )
    )
    assert (
        drive(capsys, run, "check", "buckets")[0] == 1
    )  # an earlier line cannot change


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


def test_a_pull_request_named_with_its_repository_is_read_in_that_repository():
    from lib import snapshot

    cards_by_key = {
        "WEB-1": {
            "Repository": "sample-org/web",
            "Note": "waits for sample-org/docs PR 5, https://github.com/sample-org/docs/pull/6 and PR 7; other/elsewhere PR 8",
        }
    }
    known = {"sample-org/web", "sample-org/docs"}
    got = snapshot.named_pull_requests(cards_by_key, known)
    assert (
        set(got)
        == {
            ("sample-org/docs", 5),
            ("sample-org/docs", 6),
            ("sample-org/web", 7),
        }
    )  # a bare number is the card's own repository; a repository that is not configured is not read


def _stop(*args, **kwargs):
    raise RuntimeError("stopped")


def test_a_refresh_that_fails_resumes_at_wave_1_and_the_next_one_at_wave_2(
    world, tmp_path, monkeypatch, capsys
):
    run = make_run(tmp_path, world, monkeypatch)
    for verb in ("pull", "carryover", "ongoing"):
        assert drive(capsys, run, verb)[0] == 0
    state.set_approval(run, "A1")
    monkeypatch.setattr(state, "utc_now", lambda: NOW + timedelta(hours=3))
    with monkeypatch.context() as m:
        m.setattr(iterplan.snapshot, "ongoing_rows", _stop)
        assert drive(capsys, run, "pull", "--refresh")[0] == 2
    assert state.ended_waves(run) == []
    assert state.load_state(run)["approval"] is None
    monkeypatch.setattr(state, "utc_now", lambda: NOW + timedelta(hours=4))
    assert drive(capsys, run, "pull", "--refresh")[0] == 0
    assert state.ended_waves(run) == [1]


def test_a_stopped_first_write_of_a_pull_leaves_no_wave_ended(
    world, tmp_path, monkeypatch, capsys
):
    run = make_run(tmp_path, world, monkeypatch)
    for verb in ("pull", "carryover", "ongoing"):
        assert drive(capsys, run, verb)[0] == 0
    monkeypatch.setattr(iterplan.snapshot, "write_pull", _stop)
    assert drive(capsys, run, "pull")[0] == 2
    assert state.ended_waves(run) == []


def test_a_pull_stopped_while_writing_leaves_no_current_snapshot(
    world, tmp_path, monkeypatch, capsys
):
    run = make_run(tmp_path, world, monkeypatch)
    assert drive(capsys, run, "pull")[0] == 0
    monkeypatch.setattr(state, "utc_now", lambda: NOW + timedelta(hours=1))
    real, done = tables.write, []

    def third_write_stops(path, rows, name=None):
        if len(done) == 2:
            _stop()
        done.append(path)
        return real(path, rows, name)

    with monkeypatch.context() as m:
        m.setattr(tables, "write", third_write_stops)
        assert drive(capsys, run, "pull")[0] == 2
    assert len(done) == 2
    assert iterplan.snapshot.load_current(run) is None
    for verb in ("live", "carryover"):
        code, line = drive(capsys, run, verb)
        assert code == 1 and "E-ITER-SNAPSHOT-COUNT" in line, line


def test_a_refused_row_keeps_the_previous_snapshot(
    world, tmp_path, monkeypatch, capsys
):
    run = make_run(tmp_path, world, monkeypatch)
    assert drive(capsys, run, "pull")[0] == 0
    names = ("keys", "issues", "board", "fields", "parents", "blocked-by", "known")
    before = {n: run.p(f"{n}.tsv").read_bytes() for n in names}
    current = run.p("snapshot", "current").read_text()
    stamps = sorted(f.name for f in run.p("snapshot").iterdir())
    monkeypatch.setattr(state, "utc_now", lambda: NOW + timedelta(hours=1))
    real = tables.render

    def last_table_refused(name, rows):
        if name == "known.tsv":
            _stop()
        return real(name, rows)

    monkeypatch.setattr(tables, "render", last_table_refused)
    assert drive(capsys, run, "pull")[0] == 2
    assert {n: run.p(f"{n}.tsv").read_bytes() for n in names} == before
    assert run.p("snapshot", "current").read_text() == current
    assert sorted(f.name for f in run.p("snapshot").iterdir()) == stamps


def test_closed_pull_requests_are_read_no_further_than_the_first_old_page():
    since = NOW.date()
    old = {"state": "closed", "merged_at": None, "updated_at": "2020-01-01T00:00:00Z"}
    new = {
        "state": "closed",
        "merged_at": NOW.isoformat(),
        "updated_at": NOW.isoformat(),
    }
    pages = {
        1: [{**new, "number": n} for n in range(100, 199)] + [{**new, "number": 5}],
        2: [{**old, "number": n} for n in range(200, 300)],
        3: [{**old, "number": 999}],
    }
    asked = []

    class Fake:
        def api_json(self, path, paginate=False):
            if "state=open" in path:
                return [{"number": 5, "state": "open"}, {"number": 7, "state": "open"}]
            asked.append(int(path.rsplit("=", 1)[1]))
            return pages[asked[-1]]

    got = iterplan.snapshot.read_pulls(Fake(), "o/r", since)
    assert asked == [1, 2]
    numbers = [p["number"] for p in got]
    assert numbers == [5, 7, *range(100, 199)]
    assert got[0]["state"] == "closed"  # in both lists: kept once, the closed copy
