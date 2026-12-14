# ruff: noqa: F811
"""The end of wave 11 (design G13), the board counts in the escalations and the lock order of `status --final`.

The fake GitHub, the approved-run fixture and the helpers are those of the apply tests."""

import iterplan
from lib import apply as applymod
from lib import closeout, journal, state, tables

from tests.skills.test_iteration_plan_return_contract import check_block

from .test_apply import (  # noqa: F401  (pytest fixtures and helpers of the apply tests)
    APPROVED_YES,
    approve,
    go,
    live_box,
    planned,
    run_live,
    set_iteration,
    verb,
    web_issue,
    world,
    write_cards,
)

WEB = "sample-org/web"
TWO = ["wave 8 is not built", "wave 12 is not built"]
NEXT = "install a later increment of the skill, then resume this run"


def walked(run, monkeypatch, through=10):
    """The apply fixture is built straight from files, so its waves 0 to 10 have no receipts: here their end checks hold and the two unbuilt waves have
    their record line, as in a run that walked to wave 11 (the full walk is the replay test)."""
    for w in range(0, through + 1):
        if w != 8:
            monkeypatch.setitem(state.ENDS, w, lambda r: True)
    for w in (8, 12):
        state.append_record(run, f"wave {w} not built in this version")
    return run


def block(capsys, run, *extra, session="s1"):
    """(exit code, the result block of `status`)."""
    code = iterplan.main(
        ["status", "--run", str(run.path), "--session", session, *extra]
    )
    out = capsys.readouterr().out
    return code, (
        check_block(out[out.index("```yaml") :]) if "```yaml" in out else None
    )


def heads(body):
    return [e.split(":")[0] for e in body["escalations"]]


def ready(capsys, run):
    code, line = verb(capsys, run, "ready-check")
    assert code == 0, line


# ---------------------------------------------------------------- the escalations
def test_a_run_with_one_failed_one_drifted_and_one_restricted_row_names_each_and_states_the_counts(
    world, planned, capsys
):
    web_issue(world, 12)["issue_field_values"] = (
        APPROVED_YES  # WEB-12 was approved since planning: drift
    )
    planned.hub.mode["pipeline"] = "error"  # WEB-13's Pipeline fails
    planned.hub.mode["trigger-label"] = "refused"  # WEB-13's label is refused
    go(capsys, planned, code=1)
    code, body = block(capsys, planned)
    assert code == 0 and body["outcome"] == "partial"
    # WEB-12: board-add and assignee re-read (unchanged), iteration written, label, Pipeline, Status and approved drifted;
    # WEB-13: board-add, iteration and assignee written, label restricted, Pipeline failed, Status failed on it, approved restricted on the label
    five = {"written": 4, "unchanged": 2, "closed": 0, "restricted": 2, "mismatches": 6}
    assert closeout.board_counts(planned) == five
    assert body["board"] == five
    text = "\n".join(body["escalations"])
    assert "WEB-13 pipeline: failed" in text
    assert "WEB-12 trigger-label: drift" in text
    assert "WEB-13 trigger-label: the writer's account may not make this write" in text
    counts = [e for e in body["escalations"] if e.startswith("board counts:")]
    assert len(counts) == 1
    assert all(f"{k} {v}" in counts[0] for k, v in five.items())


def test_a_clean_run_adds_no_failed_drift_restricted_or_count_item_at_any_point(
    world, planned, capsys, monkeypatch
):
    walked(planned, monkeypatch)
    # right after apply --approved: wave 11 has not ended, beside the two not-built items
    go(capsys, planned)
    _, body = block(capsys, planned)
    assert (
        heads(body) == ["wave 11 has not ended (unfinished)", *TWO]
        and body["outcome"] == "partial"
    )
    # after ready-check and before status --final: wave 13 has not ended
    ready(capsys, planned)
    _, body = block(capsys, planned)
    assert len(body["escalations"]) == 3 and heads(body)[0].startswith(
        "wave 13 has not ended"
    )
    assert heads(body)[1:] == TWO
    # the block status --final writes
    code, body = block(capsys, planned, "--final")
    assert code == 0
    assert body["outcome"] == "partial" and body["wave"] == 13
    assert body["escalations"] == [
        f"wave {n} is not built: this version of the skill ends before it, so it waits for a later increment: {NEXT}."
        for n in (8, 12)
    ]
    assert body["next"] == NEXT
    assert (
        body["board"] == closeout.board_counts(planned)
        and body["board"]["mismatches"] == 0
    )
    assert planned.p("result.md").is_file()


def test_the_writers_own_story_and_a_held_back_story_are_never_escalations(
    world, planned, capsys, monkeypatch
):
    walked(planned, monkeypatch)
    import json

    mp = planned.p("plan", "map.json")
    data = json.loads(mp.read_text())
    data["stories"]["WEB-13"]["owner"] = (
        "kim"  # kim is the writer: no approved row for the story
    )
    mp.write_text(json.dumps(data))
    assert (
        run_live(planned, capsys)[0] == 0
        and verb(capsys, planned, "plan-writes")[0] == 0
    )
    go(capsys, planned)
    ready(capsys, planned)
    _, body = block(capsys, planned, "--final")
    assert heads(body) == TWO and body["outcome"] == "partial"
    assert "start left" not in "\n".join(body["escalations"])


def test_a_story_the_watcher_would_skip_is_an_escalation_and_a_start_left_story_is_not(
    world, planned, capsys
):
    go(capsys, planned)
    web_issue(world, 12)["assignees"] = []  # the watcher would skip it: unassigned
    code, line = verb(capsys, planned, "ready-check")
    assert code == 1 and "E-ITER-WATCH-NOT-READY" in line
    _, body = block(capsys, planned)
    mine = [
        e
        for e in body["escalations"]
        if e.startswith("WEB-12: the watcher would skip it")
    ]
    assert len(mine) == 1 and "unassigned" in mine[0]


def test_a_repeat_apply_does_not_double_the_counts(world, planned, capsys):
    go(capsys, planned)
    n = len(journal.last_states(planned))
    first = sum(closeout.board_counts(planned).values())
    assert verb(capsys, planned, "apply", "--approved", "A1")[0] == 0
    assert len(journal.last_states(planned)) == n
    assert (
        sum(closeout.board_counts(planned).values()) == first
    )  # the last state of each action, not every row


def test_a_failure_fixed_by_a_later_run_stops_escalating(world, planned, capsys):
    planned.hub.mode["pipeline"] = "error"
    go(capsys, planned, code=1)
    assert any("failed" in e for e in block(capsys, planned)[1]["escalations"])
    planned.hub.mode.clear()
    assert (
        verb(capsys, planned, "apply", "--approved", "A1")[0] == 0
    )  # the same approval, the world is well again
    ready(capsys, planned)
    _, body = block(capsys, planned)
    assert not any(": failed" in e for e in body["escalations"])


def test_a_journal_with_fewer_columns_than_the_schema_is_read_for_its_states(tmp_path):
    run = state.Run(tmp_path)
    run.p("apply-journal.tsv").write_text(
        "action id\tstate\nA\tintent\nA\tverified\nB\tdrift\n", encoding="utf-8"
    )
    assert journal.last_states(run) == {"A": "verified", "B": "drift"}
    assert closeout.board_counts(run) == {
        "written": 1,
        "unchanged": 0,
        "closed": 0,
        "restricted": 0,
        "mismatches": 1,
    }


def test_a_fresh_run_that_stops_after_wave_10_says_what_waits_not_that_wave_11_is_not_built(
    world, planned, capsys, monkeypatch
):
    walked(planned, monkeypatch, through=9)
    _, body = block(capsys, planned)
    assert not any("wave 11 is not built" in e for e in body["escalations"])
    assert any(
        e.startswith("approval:") for e in body["escalations"]
    )  # nobody approved the plan yet
    assert body["outcome"] == "partial"
    approve(planned)
    _, body = block(capsys, planned)
    assert any(e.startswith("wave 11 has not ended") for e in body["escalations"])
    assert not any("wave 11 is not built" in e for e in body["escalations"])
    assert body["outcome"] == "partial"


# ---------------------------------------------------------------- the lock order of `status --final`
def test_status_final_while_another_session_holds_the_lock_exits_4_and_leaves_no_result_md(
    world, planned, capsys
):
    go(capsys, planned)
    ready(capsys, planned)
    assert not planned.p("result.md").exists()
    code, body = block(capsys, planned, "--final", session="someone-else")
    assert code == 4 and body is None
    assert not planned.p("result.md").exists()  # a refused --final writes nothing
    assert state.record_text(planned).split("\n", 1)[0] != "Status: complete"
    code, body = block(
        capsys, planned, "--final"
    )  # the session that holds the lock may close
    assert code == 0 and planned.p("result.md").is_file()


# ---------------------------------------------------------------- ends_11
def test_ends_11_holds_only_after_a_clean_apply_and_a_clean_ready_check(
    world, planned, capsys
):
    assert not state.ENDS[11](planned)  # no approval
    go(capsys, planned)
    assert not state.ENDS[11](planned)  # no ready-check yet
    ready(capsys, planned)
    assert state.ENDS[11](planned)


def test_ends_11_does_not_hold_with_one_drifted_row(world, planned, capsys):
    web_issue(world, 12)["issue_field_values"] = APPROVED_YES
    go(capsys, planned, code=1)
    ready(capsys, planned)
    assert not state.ENDS[11](planned)


def test_ends_11_does_not_hold_when_every_row_is_verified_but_the_count_rule_made_apply_exit_1(
    world, planned, capsys, monkeypatch
):
    real = applymod.count_rule

    def flipped(*a, **k):
        set_iteration(world, 12, "Iteration 3")
        return real(*a, **k)

    monkeypatch.setattr(applymod, "count_rule", flipped)
    go(capsys, planned, code=1)
    assert set(journal.last_states(planned).values()) <= {"verified", "already-correct"}
    ready(capsys, planned)
    assert not state.ENDS[11](planned)


def test_ends_11_goes_stale_when_the_write_plan_is_edited_afterwards(
    world, planned, capsys
):
    go(capsys, planned)
    ready(capsys, planned)
    assert state.ENDS[11](planned)
    rows = tables.read(planned.p("apply-plan.tsv"))
    rows[0] = {**rows[0], "reason": rows[0]["reason"] + " edited"}
    tables.write(planned.p("apply-plan.tsv"), rows)
    assert not state.ENDS[11](planned)


def test_a_second_apply_after_ready_check_needs_ready_check_again(
    world, planned, capsys
):
    go(capsys, planned)
    ready(capsys, planned)
    assert verb(capsys, planned, "apply", "--approved", "A1")[0] == 0
    assert not state.ENDS[11](planned)  # the journal is newer than the check
    ready(capsys, planned)
    assert state.ENDS[11](planned)


def test_a_restricted_item_names_who_can_make_the_write_for_its_kind_and_an_open_intent_is_called_interrupted(
    tmp_path,
):
    run = state.Run(tmp_path)
    run.p("apply-journal.tsv").write_text(
        "action id\tstory key\tkind\tstate\tdetail\n"
        "A\tWEB-1\tstatus\trestricted\tneeds the Project\n"
        "B\tWEB-1\ttrigger-label\trestricted\tneeds the repository\n"
        "C\tWEB-2\tassignee-add\tintent\t\n",
        encoding="utf-8",
    )
    items = [t for t, _ in closeout.write_items(run)]
    assert (
        "WEB-1 status: the writer's account may not make this write: ask an owner of the organization"
        in items[0]
    )
    assert "ask a collaborator with write access to the repository" in items[1]
    assert items[2].startswith(
        "WEB-2 assignee-add: interrupted, its call was never settled"
    )
    assert "failed" not in items[2]
