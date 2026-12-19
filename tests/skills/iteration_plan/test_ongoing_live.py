"""ongoing (wave 1, and inside `live`): exact issue-number matching of branches and pull requests, and no branch read without a pattern.

Every branch string here is built from the fixture config's pattern (or the fixture identity file's), never typed."""

import iterplan  # noqa: E402
import pytest
from lib import live, tables  # noqa: E402

from .snapworld import World, issue, item, make_run, pr  # noqa: E402
from .test_select import card_text  # noqa: E402

PATTERN = (
    "wk{number}"  # a fixture value in the config, the only place a pattern is written
)


def with_pattern(raw):
    raw["branch_issue_pattern"] = PATTERN


@pytest.fixture
def world():
    w = World()
    w.issues["sample-org/web"] = [issue(12, ["lou-sample"]), issue(123), issue(13)]
    w.issues["sample-org/docs"] = [issue(5)]
    w.board = [
        item(12, "sample-org/web", "Iteration 3"),
        item(123, "sample-org/web", "Iteration 3"),
        item(13, "sample-org/web", "Iteration 3"),
        item(5, "sample-org/docs", "Iteration 3"),
    ]
    return w


def run_ongoing(capsys, run):
    for verb in ("pull", "ongoing"):
        code = iterplan.main([verb, "--run", str(run.path)])
        out = capsys.readouterr().out
        assert code == 0, out
    return {r["key"]: r for r in tables.read(run.p("ongoing.tsv"))}


def test_issue_12_does_not_match_a_branch_built_for_123_and_matches_one_built_for_12(
    world, tmp_path, monkeypatch, capsys
):
    world.branches["sample-org/web"] = [
        PATTERN.format(number=123) + "-fix",
        PATTERN.format(number=12) + "-fix",
        PATTERN.format(number=13),
    ]
    run = make_run(tmp_path, world, monkeypatch, with_pattern)
    rows = run_ongoing(capsys, run)
    assert (
        rows["WEB-12"]["branches"] == PATTERN.format(number=12) + "-fix"
        and rows["WEB-12"]["picked_up"] == "picked-up"
    )
    assert rows["WEB-123"]["branches"] == PATTERN.format(number=123) + "-fix"
    assert rows["WEB-13"]["branches"] == PATTERN.format(
        number=13
    )  # the end of the name also closes the number
    assert "branch" in rows["WEB-12"]["evidence"]


def test_pull_requests_name_or_close_an_issue_by_exact_number_or_head_branch(
    world, tmp_path, monkeypatch, capsys
):
    world.pulls["sample-org/web"] = [
        pr(40, "Fix", "Closes #12"),
        pr(41, "Mentions #123 only", ""),
        pr(42, "see #13 for context", ""),
        pr(43, "Topic", "no number at all", head=PATTERN.format(number=13) + "-topic"),
        pr(44, "Cross", "fixes sample-org/web#123"),
    ]
    world.branches["sample-org/web"] = []
    run = make_run(tmp_path, world, monkeypatch, with_pattern)
    rows = run_ongoing(capsys, run)
    assert rows["WEB-12"]["pull_requests"] == "closes:40"  # 41 names 123, never 12
    assert rows["WEB-123"]["pull_requests"] == "closes:44,names:41"
    assert rows["WEB-13"]["pull_requests"] == "names:42,names:43"
    assert (
        "pull-request" in rows["WEB-13"]["evidence"]
        and rows["WEB-13"]["picked_up"] == "picked-up"
    )


# ---------------------------------------------------------------- live (wave 10): a read-only look, the projection, drift
import json  # noqa: E402

TRIGGER = "issue-watch:trigger"  # the label of the fixture config's release block


def build_live_box(world, tmp_path, monkeypatch, capsys):
    """The run of `live_box` over any world (a test file with its own world fixture builds its run from here)."""
    run = make_run(tmp_path, world, monkeypatch)
    facts = json.loads(run.p("facts.json").read_text())
    facts["release"] = {"trigger_label": TRIGGER}
    facts["repositories"]["WEB"].update(
        watched=True, watcher_ready=True, approver_rule="yes"
    )
    facts["repositories"]["DOCS"].update(
        watched=False, watcher_ready=False, approver_rule="not-applicable"
    )
    run.p("facts.json").write_text(json.dumps(facts))
    owner = json.loads(run.p("config.lock.json").read_text())["people"][0]["id"]
    for verb in (
        "pull",
        "carryover",
        "ongoing",
    ):  # the wave 1 files the plan was built on
        assert iterplan.main([verb, "--run", str(run.path)]) == 0
        capsys.readouterr()
    run.p("plan").mkdir(exist_ok=True)
    cols = {
        "in_out": "in",
        "reason": "ready",
        "detail": "",
        "fit": "ready",
        "size": "S",
        "priority": "Medium",
        "theme": "T",
        "title": "t",
    }
    tables.write(
        run.p("plan", "selection.tsv"),
        [{"key": k, **cols} for k in ("WEB-12", "WEB-13")],
    )
    tables.write(
        run.p("manifest.tsv"),
        [
            {"key": k, "input_file": f"inputs/{k}.md", "batch": "01"}
            for k in ("WEB-12", "WEB-13")
        ],
    )
    tables.write(
        run.p("plan", "themes.tsv"),
        [
            {
                "theme": "T",
                "feature": "other",
                "feature_reason": "none",
                "owner": owner,
                "basis": "most-held",
                "stories": "WEB-12,WEB-13",
            }
        ],
    )
    tables.write(
        run.p("plan", "assignment.tsv"),
        [
            {
                "key": k,
                "person": owner,
                "rule": "theme-owner",
                "theme": "T",
                "split_rule": "",
                "start_check": "no",
                "detail": "",
            }
            for k in ("WEB-12", "WEB-13")
        ],
    )
    return run


def run_live(run, capsys, *extra):
    code = iterplan.main(["live", "--run", str(run.path), *extra])
    lines = [
        ln for ln in capsys.readouterr().out.splitlines() if ln.startswith("ITERPLAN ")
    ]
    assert len(lines) == 1
    return code, lines[0]


def facts_rows(run):
    """The rows of the newest full live read."""
    newest = live.reads_in_order(run)[-1].with_suffix(".tsv")
    return {r["key"]: r for r in tables.read(newest, "live-read.tsv")}


def test_a_live_read_with_nothing_changed_exits_0_and_writes_no_drift_file(
    live_box, capsys
):
    code, line = run_live(live_box, capsys)
    assert code == 0 and "drift=0" in line
    assert sorted(facts_rows(live_box)) == ["WEB-12", "WEB-13"]
    assert facts_rows(live_box)["WEB-12"]["assignees"] == "lou-sample"
    assert (
        run_live(live_box, capsys)[0] == 0 and not live_box.p("live-drift.md").exists()
    )
    assert (
        len(list(live_box.p("live").glob("*.json"))) == 2
    )  # each read keeps its own file


def test_a_drift_is_reported_again_by_the_next_live_and_refuses_a_fresh_check(
    world, live_box, capsys
):
    world.board[0] = item(12, "sample-org/web", "Iteration 5")
    assert run_live(live_box, capsys)[0] == 1
    assert run_live(live_box, capsys)[0] == 1  # it stays until the snapshot is rebuilt
    code, line = run_live(live_box, capsys, "--require-fresh")
    assert code == 4 and "E-ITER-LIVE-STALE" in line and "rebuild" in line
    assert "board_value was Iteration 3" in live_box.p("live-drift.md").read_text()


def test_a_blocked_by_read_that_fails_is_unknown_and_an_open_blocker_is_recorded(
    world, live_box, capsys
):
    world.blocked[("sample-org/web", 12)] = None
    code, _line = run_live(live_box, capsys)
    assert (
        facts_rows(live_box)["WEB-12"]["blocker_read"] == "unknown"
        and facts_rows(live_box)["WEB-12"]["open_blockers"] == ""
    )
    assert (
        code == 1
    )  # the snapshot read it as fine: a read that is now unknown is a change
    world.blocked[("sample-org/web", 12)] = []
    world.blocked[("sample-org/web", 13)] = [
        {"number": 12, "state": "open", "repository": {"full_name": "sample-org/web"}}
    ]
    code, line = run_live(live_box, capsys)
    assert code == 1 and "E-ITER-LIVE-DRIFT" in line
    assert (
        facts_rows(live_box)["WEB-13"]["open_blockers"] == "WEB-12"
        and facts_rows(live_box)["WEB-12"]["blocker_read"] == "ok"
    )


def test_a_drifted_iteration_a_closed_issue_and_a_new_issue_are_live_drift(
    world, live_box, capsys
):
    world.board[0] = item(12, "sample-org/web", "Iteration 5")
    code, line = run_live(live_box, capsys)
    assert (
        code == 1
        and "E-ITER-LIVE-DRIFT" in line
        and "board_value was Iteration 3 and is Iteration 5" in line
    )
    assert (
        facts_rows(live_box)["WEB-12"]["board_value"] == "Iteration 5"
    )  # the projection moves, so wave 5 and wave 10 go stale
    world.issues["sample-org/web"] = [
        i for i in world.issues["sample-org/web"] if i["number"] != 13
    ] + [issue(14)]
    code, line = run_live(live_box, capsys)
    assert code == 1 and facts_rows(live_box)["WEB-13"]["state"] == "closed"
    assert (
        "WEB-14: opened since the snapshot"
        in json.loads(live.reads_in_order(live_box)[-1].read_text())["drift"]
    )


def test_the_hard_prerequisites_of_a_story_are_read_with_their_state(
    world, live_box, capsys
):
    tables.write(
        live_box.p("plan", "link-dependencies.tsv"),
        [
            {
                "from_key": "WEB-13",
                "to_key": "WEB-12",
                "kind": "hard",
                "scope": "",
                "condition": "",
                "evidence": "e",
            },
            {
                "from_key": "WEB-13",
                "to_key": "WEB-99",
                "kind": "hard",
                "scope": "",
                "condition": "",
                "evidence": "e",
            },
        ],
    )
    run_live(live_box, capsys)
    stamp_file = [f for f in live_box.p("live").glob("*.tsv")][0]
    assert {r["key"]: r for r in tables.read(stamp_file, "live-read.tsv")}["WEB-13"][
        "hard_prereqs"
    ] == "WEB-12:open,WEB-99:closed"


def test_live_only_reads(world, live_box, capsys):
    world.calls.clear()
    run_live(live_box, capsys)
    assert world.calls
    for args in world.calls:
        text = " ".join(args)
        assert not {"-X", "--method", "--input"} & set(args) and "mutation" not in text
        if "graphql" not in args:
            assert not {"-f", "-F", "--field", "--raw-field"} & set(args)


def test_a_stale_read_is_e_iter_live_stale_and_exit_4(live_box, capsys):
    code, line = run_live(live_box, capsys, "--require-fresh")
    assert code == 4 and "E-ITER-LIVE-STALE" in line  # no read yet
    assert run_live(live_box, capsys)[0] == 0
    assert run_live(live_box, capsys, "--require-fresh")[0] == 0
    live_box.p("plan", "map.json").write_text("{}", encoding="utf-8")  # a later build
    code, line = run_live(live_box, capsys, "--require-fresh")
    assert code == 4 and "map changed" in line
    assert run_live(live_box, capsys)[0] in (0, 1)
    assert run_live(live_box, capsys, "--require-fresh")[0] == 0


def write_cards(run, card13):
    run.p("cards").mkdir(exist_ok=True)
    run.p("cards", "batch-01.md").write_text(
        "Status: complete\n\n"
        + card_text("WEB-12", **{"hard-depends-on": "none"})
        + card_text("WEB-13", **{"hard-depends-on": card13}),
        encoding="utf-8",
    )


def hard_prereqs(run, capsys):
    run_live(run, capsys)
    stamp_file = [f for f in run.p("live").glob("*.tsv")][0]
    return {r["key"]: r for r in tables.read(stamp_file, "live-read.tsv")}["WEB-13"][
        "hard_prereqs"
    ]


def move_ruling(run, value, rid="R7", key="WEB-123"):
    tables.append(
        run.p("rulings.tsv"),
        {
            "id": rid,
            "time": "t",
            "kind": "move",
            "key": key,
            "before": "",
            "value": value,
            "reason": "r",
            "source": "s",
            "by": "kim",
            "supersedes": "",
        },
    )


def test_a_move_ruling_to_an_iteration_puts_its_key_in_the_live_read_and_one_to_a_person_does_not(
    live_box, capsys
):
    run_live(live_box, capsys)
    assert sorted(facts_rows(live_box)) == ["WEB-12", "WEB-13"]  # no ruling yet
    owner = json.loads(live_box.p("config.lock.json").read_text())["people"][0]["id"]
    move_ruling(live_box, owner)  # a person id: not an iteration move
    run_live(live_box, capsys)
    assert sorted(facts_rows(live_box)) == ["WEB-12", "WEB-13"]
    move_ruling(live_box, "Iteration 5", "R8")
    run_live(live_box, capsys)
    rows = facts_rows(live_box)
    assert sorted(rows) == ["WEB-12", "WEB-123", "WEB-13"]
    assert rows["WEB-123"]["board_value"] == "Iteration 3"
    # the newest read: the glob order of a folder is the file system's, not the time's
    newest = live.reads_in_order(live_box)[-1]
    stamp_file = newest.with_suffix(".tsv")
    full = {r["key"]: r for r in tables.read(stamp_file, "live-read.tsv")}
    assert (
        full["WEB-123"]["watcher"] == "no"
    )  # its route is by hand: no trigger events are read
