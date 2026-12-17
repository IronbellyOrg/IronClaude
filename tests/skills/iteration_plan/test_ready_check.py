# ruff: noqa: F811
"""`ready-check` (wave 11, DV6): would the watcher start each story this run approved? Read only.

One paired negative for each watcher skip word and for this skill's own word `blocked`, each beside a story that is ready. The verb makes no write call."""

import json
import re

import pytest
from lib import readycheck, state, tables

from .test_apply import (  # noqa: F401  (pytest fixtures and helpers of the apply tests)
    go,
    run_live,
    verb,
    web_issue,
    write_calls,
    write_cards,
)

WEB = "sample-org/web"
SECTIONS = ("Would be skipped by the watcher", "Start left to a person")
BLOCKED = {
    "blocked": [
        {
            "number": 9,
            "state": "open",
            "repository_url": "https://api.github.com/repos/sample-org/web",
        }
    ]
}


def check(capsys, run):
    return verb(capsys, run, "ready-check")


def sections(run) -> dict:
    """The two sections of ready-check.md: heading -> its lines."""
    out, head = {}, None
    for ln in run.p("ready-check.md").read_text(encoding="utf-8").splitlines():
        if ln.startswith("## "):
            head = ln[3:]
            out[head] = []
        elif head and ln.startswith("- "):
            out[head].append(ln)
    return out


def set_field(world, number, field, value):
    node = next(i for i in world.board if i["content"]["number"] == number)
    kept = [
        n
        for n in node["fieldValues"]["nodes"]
        if (n.get("field") or {}).get("name") != field
    ]
    node["fieldValues"]["nodes"] = kept + [
        {
            "__typename": "ProjectV2ItemFieldSingleSelectValue",
            "name": value,
            "field": {"name": field},
        }
    ]


def when(planned, key, at):
    """Move the trigger label's event of one story to a time."""
    for e in planned.world.events[(WEB, int(key.split("-")[1]))]:
        e["created_at"] = at


def comment(author, created, edited=None):
    return {"author": {"login": author}, "createdAt": created, "lastEditedAt": edited}


def edits(planned, **kw):
    base = {"createdAt": "2026-11-01T00:00:00Z", "lastEditedAt": None, "comments": []}
    planned.hub.edits[(WEB, 12)] = {**base, **kw}


def approval(planned, **kw):
    node = planned.hub.timeline[(WEB, 12)][0]
    node.update(kw)


def removed_later(planned):
    planned.hub.timeline[(WEB, 12)].append(
        {
            "__typename": "IssueFieldRemovedEvent",
            "createdAt": "2026-12-12T06:01:00Z",
            "actor": {"__typename": "User", "login": "kim-sample"},
            "issueField": {"name": "Approved"},
        }
    )


MUTATIONS = {
    "unassigned": lambda w, p: web_issue(w, 12).update(assignees=[]),
    "assigned_other": lambda w, p: web_issue(w, 12).update(
        assignees=[{"login": "lou-sample"}, {"login": "max-sample"}]
    ),
    "approval_before_trigger": lambda w, p: when(p, "WEB-12", "2026-12-12T06:00:30Z"),
    "not_approved": lambda w, p: approval(
        p, actor={"__typename": "Bot", "login": "release[bot]"}
    ),
    "not_approved ": lambda w, p: removed_later(p),  # an approval removed later
    "project_mismatch": lambda w, p: set_field(w, 12, "Status", "Backlog"),
    "ready_level_none": lambda w, p: set_field(w, 12, "Pipeline", "None"),
    "edited_after_approval": lambda w, p: edits(p, lastEditedAt="2026-12-12T06:00:00Z"),
    "edited_after_approval  ": lambda w, p: edits(
        p, comments=[comment("max-sample", "2026-12-12T06:00:05Z")]
    ),
    "edited_after_approval   ": lambda w, p: w.events[(WEB, 12)].append(
        {"event": "renamed", "created_at": "2026-12-12T06:00:09Z"}
    ),
    "events_incomplete": lambda w, p: when(p, "WEB-12", "2026-12-12T06:00:00Z"),
    "revalidation_failed": lambda w, p: web_issue(w, 12).update(state="closed"),
    "blocked": lambda w, p: w.blocked.update(
        {(WEB, 12): [{"number": 9, "state": "open"}]}
    ),
    "blocked  ": lambda w, p: w.blocked.update(
        {(WEB, 12): None}
    ),  # the blocker read failed
}


def test_two_approved_stories_that_the_watcher_would_start_exit_0_with_two_sections(
    world, planned, capsys
):
    go(capsys, planned)
    n = len(write_calls(world))
    code, line = check(capsys, planned)
    assert code == 0 and "checked=2" in line and "skipped=0" in line, line
    got = sections(planned)
    assert list(got) == list(SECTIONS) and got[SECTIONS[0]] == [] == got[SECTIONS[1]]
    headings = [
        ln
        for ln in planned.p("ready-check.md").read_text().splitlines()
        if ln.startswith("## ")
    ]
    assert len(headings) == 2  # exactly two sections
    assert len(write_calls(world)) == n  # the verb makes no write call


@pytest.mark.parametrize("name", list(MUTATIONS))
def test_a_story_the_watcher_would_skip_is_listed_with_its_word_beside_a_ready_story(
    world, planned, capsys, name
):
    word = name.strip()
    go(capsys, planned)
    assert check(capsys, planned)[0] == 0  # beside the passing case: every story ready
    MUTATIONS[name](world, planned)
    n = len(write_calls(world))
    code, line = check(capsys, planned)
    assert code == 1 and "E-ITER-WATCH-NOT-READY" in line, line
    skipped = sections(planned)[SECTIONS[0]]
    assert len(skipped) == 1 and skipped[0].startswith(f"- WEB-12: {word}:"), skipped
    assert not any("WEB-13" in s for s in skipped)  # the ready story is not listed
    assert len(write_calls(world)) == n
    text = planned.p("ready-check.md").read_text()
    assert ("Repair (the watcher's setup guide)" in text) == (
        word in ("events_incomplete", "approval_before_trigger")
    )


def test_a_story_approved_by_an_earlier_apply_is_still_checked_after_a_repeat_apply(
    world, planned, capsys
):
    go(capsys, planned)
    code, line = verb(capsys, planned, "apply", "--approved", "A1")
    assert code == 0, line  # the repeat apply notes the approved row `already-correct`
    MUTATIONS["unassigned"](world, planned)
    code, line = check(capsys, planned)
    assert code == 1 and "E-ITER-WATCH-NOT-READY" in line and "checked=2" in line, line
    skipped = sections(planned)[SECTIONS[0]]
    assert len(skipped) == 1 and skipped[0].startswith("- WEB-12: unassigned:"), skipped


def test_a_story_this_run_approved_is_still_checked_after_the_write_plan_is_built_again(
    world, planned, capsys
):
    go(capsys, planned)
    assert (
        run_live(planned, capsys)[0] == 1
    )  # the apply moved things: the drift is found
    mp = planned.p("plan", "map.json")
    mp.write_text(json.dumps({**json.loads(mp.read_text()), "rebuilt": True}))
    assert run_live(planned, capsys)[0] == 0  # a rebuilt map answers it
    code, line = verb(capsys, planned, "plan-writes")
    assert code == 0 and "approved_rows=0" in line, line
    assert (
        "approved"
        not in {  # the rebuilt plan holds no approved row for an issue that is approved
            r["kind"] for r in tables.read(planned.p("apply-plan.tsv"))
        }
    )
    code, line = check(capsys, planned)  # paired control: both stories ready
    assert code == 0 and "checked=2" in line and "left_to_a_person=0" in line, line
    MUTATIONS["unassigned"](world, planned)
    code, line = check(capsys, planned)
    assert code == 1 and "E-ITER-WATCH-NOT-READY" in line and "checked=2" in line, line
    skipped = sections(planned)[SECTIONS[0]]
    assert len(skipped) == 1 and skipped[0].startswith("- WEB-12: unassigned:"), skipped


def test_a_story_left_unapproved_on_purpose_is_listed_and_the_exit_is_0(
    world, planned, capsys
):
    go(capsys, planned, without="approved")
    n = len(write_calls(world))
    code, line = check(capsys, planned)
    assert code == 0 and "checked=0" in line and "left_to_a_person=2" in line, line
    left = sections(planned)[SECTIONS[1]]
    assert len(left) == 2 and all(
        "the approval line left out approved" in x for x in left
    )
    assert sections(planned)[SECTIONS[0]] == [] and len(write_calls(world)) == n


@pytest.mark.parametrize("world", [BLOCKED], indirect=True)
def test_a_story_held_back_at_planning_has_no_approved_row_is_listed_with_its_reason_and_is_no_failure(
    world, planned, capsys
):
    go(capsys, planned)
    n = len(write_calls(world))
    code, line = check(capsys, planned)
    assert code == 0 and "checked=1" in line, line
    left = sections(planned)[SECTIONS[1]]
    assert len(left) == 1 and left[0].startswith("- WEB-12: waits for"), left
    assert len(write_calls(world)) == n


def test_the_writers_own_story_is_listed_as_start_left_to_a_person(
    world, planned, capsys
):
    mp = planned.p("plan", "map.json")
    data = json.loads(mp.read_text())
    data["stories"]["WEB-13"]["owner"] = "kim"  # kim is the writer
    mp.write_text(json.dumps(data))
    assert run_live(planned, capsys)[0] == 0
    assert verb(capsys, planned, "plan-writes")[0] == 0
    go(capsys, planned)
    n = len(write_calls(world))
    code, line = check(capsys, planned)
    assert code == 0, line
    left = sections(planned)[SECTIONS[1]]
    assert any(x.startswith("- WEB-13:") and "writer" in x for x in left), left
    assert len(write_calls(world)) == n


def test_a_story_whose_approved_row_failed_is_listed_not_checked(
    world, planned, capsys
):
    planned.hub.mode["trigger-label"] = (
        "error"  # the label fails, so `approved` fails on its requirement
    )
    go(capsys, planned, code=1)
    n = len(write_calls(world))
    code, line = check(capsys, planned)
    assert code == 0, line
    assert all("approved row is failed" in x for x in sections(planned)[SECTIONS[1]])
    assert len(write_calls(world)) == n


def test_the_skip_words_of_the_file_are_the_ones_of_the_release_data():
    pieces = json.loads((state.SKILL_BASE / "data" / "release-pieces.json").read_text())
    assert readycheck.SKIP_WORDS == pieces["watcher_skip_words"]
    assert readycheck.OWN_WORD == pieces["own_skip_word"] == "blocked"
    assert set(readycheck.EXPLAIN) == set(pieces["watcher_skip_words"]) | {"blocked"}
    judged = {w.strip() for w in MUTATIONS}
    assert judged == set(pieces["watcher_skip_words"]) | {
        "blocked"
    }  # every word has its negative case


def test_the_module_reads_through_a_wrapper_that_holds_no_change_method():
    text = (state.SKILL_BASE / "scripts" / "lib" / "readycheck.py").read_text()
    assert not re.search(
        r"\bwrite\b|\.write\(|build_write|set_approved|validate_write|\bpost\b", text
    )
    holder = readycheck.ReadOnly(
        type(
            "G", (), {"api_json": 1, "api_json_optional": 2, "graphql": 3, "write": 4}
        )()
    )
    assert sorted(vars(holder)) == ["api_json", "api_json_optional", "graphql"]


@pytest.mark.parametrize("world", [BLOCKED], indirect=True)
def test_nothing_of_github_reaches_the_file_unneutralised(
    world, planned, capsys, monkeypatch
):
    go(capsys, planned)
    n = len(write_calls(world))
    hostile = "`x` \u202e <b>y</b> <<fake>>"
    # WEB-12 has no approved row, so the reason `plan-writes` recorded for it is what the file shows
    monkeypatch.setattr(
        readycheck, "_start_left_reasons", lambda run: {"WEB-12": [hostile]}
    )
    assert check(capsys, planned)[0] == 0
    line = [x for x in sections(planned)[SECTIONS[1]] if x.startswith("- WEB-12:")]
    assert len(line) == 1 and "x" in line[0] and "y" in line[0]  # the text was reached
    text = planned.p("ready-check.md").read_text()
    assert (
        "\u202e" not in text
        and "`" not in text
        and "<b>" not in text
        and "<" not in line[0]
    )
    assert len(write_calls(world)) == n
