# ruff: noqa: F811
"""rulings.py: the append-only rulings.tsv and the rule of every ruling kind."""

import json
import sys
from datetime import datetime, timezone
from pathlib import Path

import pytest

SKILL = (
    Path(__file__).resolve().parents[3]
    / "src"
    / "superclaude"
    / "skills"
    / "sc-iteration-plan-protocol"
)
sys.path.insert(0, str(SKILL / "scripts"))
from lib import brief, rulings, state, tables  # noqa: E402

from .test_brief import brief_box  # noqa: E402,F401
from .test_ongoing_live import world  # noqa: E402,F401
from .test_review_loop import plan_box  # noqa: E402,F401
from .test_select import card_text  # noqa: E402

NOW = datetime(2026, 12, 12, 6, 0, tzinfo=timezone.utc)
QUOTE = 'Kim wrote: "yes, put it in"'


@pytest.fixture
def run(tmp_path):
    return state.create_run(tmp_path / "runs", "Iteration 4", NOW)


@pytest.fixture
def cfg(team_config):
    return team_config


def add(
    run,
    cfg,
    kind,
    key="WEB-12",
    value="",
    reason="because",
    source=QUOTE,
    by=None,
    **kw,
):
    return rulings.add(run, cfg, kind, key, value, reason, source, by=by, now=NOW, **kw)


def refused(run, cfg, kind, exit_code=2, **kw):
    with pytest.raises(rulings.RulingError) as ei:
        add(run, cfg, kind, **kw)
    assert (
        ei.value.code == "E-ITER-RULING-INVALID" and ei.value.exit_code == exit_code
    ), ei.value.message
    return ei.value


# ---------------------------------------------------------------- the kinds named in the task, each beside a passing case
def test_pipeline_ruling_refuses_none_and_accepts_the_three_levels(run, cfg):
    err = refused(run, cfg, "pipeline", value="None")
    assert "None" in err.message
    refused(run, cfg, "pipeline", value="Sideways")
    refused(
        run, cfg, "pipeline", key="12", value="Full"
    )  # a bare number is no story key
    for level in ("Worktree", "Full", "Full Submit"):
        assert add(run, cfg, "pipeline", value=level)["value"] == level


def test_release_status_and_launch_rulings(run, cfg):
    for bad in ("implement", "in-progress", "done", "Ready"):
        refused(run, cfg, "release-status", value=bad)
    for good in ("backlog", "research", "spec", "plan", "debug", "ready"):
        add(run, cfg, "release-status", value=good)
    refused(run, cfg, "launch", value="auto")
    for good in ("watcher", "manual"):
        add(run, cfg, "launch", value=good)


def test_assignee_remove_names_a_login_assigned_to_that_issue(run, cfg):
    ctx = {"assignees": {"WEB-12": ["old-login", "kim-sample"]}}
    refused(run, cfg, "assignee-remove", value="someone-else", ctx=ctx)
    refused(run, cfg, "assignee-remove", key="WEB-13", value="old-login", ctx=ctx)
    assert (
        add(run, cfg, "assignee-remove", value="OLD-LOGIN", ctx=ctx)["value"]
        == "OLD-LOGIN"
    )


def test_feature_ruling_names_a_configured_feature_or_other_with_the_closed_reason(
    run, cfg
):
    refused(
        run,
        cfg,
        "feature",
        key="Invoice fixes",
        value="nonsense",
        reason="approver-choice",
    )
    refused(
        run, cfg, "feature", key="Invoice fixes", value="payments", reason="because"
    )
    assert (
        add(
            run,
            cfg,
            "feature",
            key="Invoice fixes",
            value="payments",
            reason="approver-choice",
        )["kind"]
        == "feature"
    )
    assert (
        add(
            run,
            cfg,
            "feature",
            key="Odd theme",
            value="other",
            reason="approver-choice",
        )["value"]
        == "other"
    )


def test_task_merge_names_the_host_the_brief_proposed(run, cfg):
    ctx = {"proposed_merges": {"payments-lou": "payments-kim"}}
    refused(
        run,
        cfg,
        "task-merge",
        key="payments-lou",
        value="payments-other",
        reason="small-task",
        ctx=ctx,
    )
    refused(
        run,
        cfg,
        "task-merge",
        key="payments-zed",
        value="payments-kim",
        reason="small-task",
        ctx=ctx,
    )
    refused(
        run,
        cfg,
        "task-merge",
        key="payments-lou",
        value="payments-kim",
        reason="because",
        ctx=ctx,
    )
    assert (
        add(
            run,
            cfg,
            "task-merge",
            key="payments-lou",
            value="payments-kim",
            reason="small-task",
            ctx=ctx,
        )["kind"]
        == "task-merge"
    )


def test_a_missing_approver_quote_is_refused_with_exit_4_beside_a_quoted_one(run, cfg):
    err = refused(
        run, cfg, "pipeline", exit_code=4, value="Full", source="the approver agreed"
    )
    assert "quoted words" in err.message
    # an empty source is exit 2 (a ruling needs a source); a non-empty one without the approver's quotes is exit 4
    refused(run, cfg, "include", exit_code=2, source="")
    assert (
        add(
            run,
            cfg,
            "pipeline",
            value="Full",
            source='Kim said "Full is fine for this"',
        )["by"]
        == "kim"
    )


def test_the_approver_must_be_by_for_an_approver_only_kind(run, cfg):
    refused(run, cfg, "pipeline", value="Full", by="lou")
    refused(run, cfg, "pipeline", value="Full", by="nobody")
    assert add(run, cfg, "pipeline", value="Full", by="kim")["by"] == "kim"


def test_session_kinds_need_no_approver_quote_but_a_source(run, cfg):
    row = add(
        run, cfg, "route", value="continue the open pull request", source="finding F3"
    )
    assert row["by"] == "session"
    refused(run, cfg, "route", value="x", source="")
    refused(run, cfg, "route", value="")
    assert (
        add(
            run,
            cfg,
            "goal",
            key="kim",
            value="Ship the planning skill",
            source="session",
        )["key"]
        == "kim"
    )
    refused(run, cfg, "goal", key="nobody", value="x")


def test_person_theme_owner_gate_card_rules(run, cfg):
    refused(run, cfg, "person", value="nobody", source="finding F1")
    assert add(run, cfg, "person", value="lou", source="finding F1")["value"] == "lou"
    refused(
        run,
        cfg,
        "person",
        value="kim",
        source="finding F1",
        ctx={"candidates": {"WEB-12": ["lou"]}},
    )
    refused(run, cfg, "theme-owner", key="A theme", value="nobody")
    add(run, cfg, "theme-owner", key="A theme", value="kim")
    refused(run, cfg, "gate", value="stuck")
    add(run, cfg, "gate", value="hold: waits for the owner", source="finding F2")
    refused(run, cfg, "card", key="WEB-12:nonsense", value="x", source="finding F2")
    add(run, cfg, "card", key="WEB-12:size", value="M", source="finding F2")


# ---------------------------------------------------------------- the file: append only, ids, before, supersedes, plan hash
def test_rows_get_sequential_ids_before_and_supersedes(run, cfg):
    r1 = add(run, cfg, "launch", value="manual", ctx={"before": "watcher"})
    r2 = add(run, cfg, "launch", value="watcher", supersedes=r1["id"])
    assert (
        (r1["id"], r2["id"]) == ("R1", "R2")
        and r1["before"] == "watcher"
        and r2["supersedes"] == "R1"
    )
    with pytest.raises(rulings.RulingError, match="supersedes"):
        add(run, cfg, "launch", value="manual", supersedes="R99")
    assert [r["id"] for r in rulings.list_rulings(run)] == ["R1", "R2"]
    assert rulings.latest(run, "launch", "WEB-12")["id"] == "R2"
    assert [r["id"] for r in rulings.list_rulings(run, "launch")] == ["R1", "R2"]


def test_a_superseded_ruling_stays_in_the_file_but_no_plan_reads_it(run, cfg):
    ctx = {"assignees": {"WEB-12": ["old-login", "kim-sample"]}}
    r1 = add(run, cfg, "assignee-remove", value="old-login", ctx=ctx)
    r2 = add(
        run, cfg, "assignee-remove", value="kim-sample", ctx=ctx, supersedes=r1["id"]
    )
    assert [r["id"] for r in rulings.read_all(run)] == [
        r1["id"],
        r2["id"],
    ]  # the record
    assert [r["id"] for r in rulings.read_effective(run)] == [
        r2["id"]
    ]  # what a plan reads
    assert rulings.effective(rulings.read_all(run)) == rulings.read_effective(run)
    assert rulings.latest(run, "assignee-remove", "WEB-12")["id"] == r2["id"]


def test_the_plan_loaders_read_only_the_rulings_in_force():
    scripts = (
        Path(__file__).resolve().parents[3]
        / "src/superclaude/skills/sc-iteration-plan-protocol/scripts/lib"
    )
    for name in ("selection.py", "writeplan.py", "qa.py"):
        text = (scripts / name).read_text(encoding="utf-8")
        assert (
            "rulings.read_all(" not in text and "rulings_mod.read_all(" not in text
        ), name


def test_appending_a_ruling_never_rewrites_a_row(run, cfg):
    add(run, cfg, "launch", value="manual")
    first_bytes = (run.path / "rulings.tsv").read_bytes()
    add(run, cfg, "launch", value="watcher")
    after = (run.path / "rulings.tsv").read_bytes()
    assert after.startswith(first_bytes)
    assert (
        after.count(b"\n") == first_bytes.count(b"\n") + 1
    )  # one new line, nothing rewritten


# ---------------------------------------------------------------- through the driver (ruling add, ruling list)
def _driver(capsys, run, *argv):
    import iterplan

    code = iterplan.main([*argv, "--run", str(run.path)])
    out = capsys.readouterr().out
    return code, [ln for ln in out.splitlines() if ln.startswith("ITERPLAN ")], out


@pytest.fixture
def driven(run):
    import shutil

    shutil.copy(
        Path(__file__).parent / "fixtures" / "team-sample.json",
        run.path / "config.lock.json",
    )
    return run


# ---------------------------------------------------------------- a person ruling is checked against the people who can write the story
def _stories(run, needs="org-admin", size="S"):
    """Cards for WEB-12 (needs the capability `needs`, of size `size`) and WEB-13 (needs nothing), with the keys and manifest the selection reads."""
    krow = lambda k, n: {  # noqa: E731
        "key": k,
        "repo": "sample-org/web",
        "repo_node_id": "R1",
        "number": str(n),
        "issue_node_id": f"I{n}",
        "state": "open",
        "title": f"T {k}",
        "assignees": "",
        "board_item_id": "",
        "iteration": "",
    }
    tables.write(run.path / "keys.tsv", [krow("WEB-12", 12), krow("WEB-13", 13)])
    tables.write(
        run.path / "manifest.tsv",
        [
            {"key": k, "input_file": f"inputs/{k}.md", "batch": "01"}
            for k in ("WEB-12", "WEB-13")
        ],
    )
    (run.path / "cards").mkdir()
    (run.path / "cards" / "batch-01.md").write_text(
        "Status: complete\n\n"
        + card_text("WEB-12", needs=needs, size=size)
        + card_text("WEB-13"),
        encoding="utf-8",
    )


def _edit_team(run, change):
    p = run.path / "config.lock.json"
    team = json.loads(p.read_text())
    change(team)
    p.write_text(json.dumps(team))


def _person(capsys, run, person, key="WEB-12"):
    return _driver(
        capsys,
        run,
        "ruling",
        "add",
        "--kind",
        "person",
        "--key",
        key,
        "--value",
        person,
        "--reason",
        "r",
        "--source",
        'Kim: "put him on it"',
    )


def _refused_for_the_candidates(code, lines, run, *reason_words):
    assert code == 2 and "E-ITER-RULING-INVALID" in lines[0], lines
    assert all(w in lines[0] for w in reason_words), lines[0]
    assert rulings.list_rulings(run, None) == []  # no row was written


def test_a_person_ruling_for_someone_who_lacks_a_capability_the_card_needs_is_refused(
    driven, capsys
):
    _stories(driven)
    code, lines, _ = _person(capsys, driven, "lou")  # lou has no capability
    _refused_for_the_candidates(
        code, lines, driven, "is not a candidate for WEB-12", "lacks org-admin"
    )
    code, lines, _ = _person(capsys, driven, "kim")  # the paired case: kim has it
    assert code == 0 and "id=R1" in lines[0], lines


def test_a_person_ruling_for_someone_with_no_write_access_on_the_repository_is_refused(
    driven, capsys
):
    _stories(driven)
    _edit_team(driven, lambda t: t["people"][1]["access"].update({"WEB": "read"}))
    code, lines, _ = _person(capsys, driven, "lou", "WEB-13")
    _refused_for_the_candidates(
        code, lines, driven, "is not a candidate for WEB-13", "no write access on WEB"
    )
    code, lines, _ = _person(capsys, driven, "kim", "WEB-13")
    assert code == 0 and "id=R1" in lines[0], lines


def test_a_person_ruling_for_a_light_person_on_a_story_outside_the_light_profile_is_refused(
    driven, capsys
):
    _stories(
        driven, needs="none", size="L"
    )  # lou is `light`; the light sizes are XS and S
    code, lines, _ = _person(capsys, driven, "lou")
    _refused_for_the_candidates(
        code,
        lines,
        driven,
        "is not a candidate for WEB-12",
        "outside the light profile",
    )
    code, lines, _ = _person(capsys, driven, "kim")  # the paired case: kim is not light
    assert code == 0 and "id=R1" in lines[0], lines


# ---------------------------------------------------------------- ruling approve: the exact line, bound to the plan hash
AT = "2026-12-12T09:30:00Z"


def approval_line(box, tail=""):
    return f"approved ap-{box.run.id}-plan-{state.plan_code(box.run)}{tail}"


def approve(box, capsys, message, by="kim", channel="chat", relayed_by=None, at=AT):
    argv = [
        "ruling",
        "approve",
        "--message",
        message,
        "--at",
        at,
        "--by",
        by,
        "--channel",
        channel,
    ]
    if relayed_by is not None:
        argv += ["--relayed-by", relayed_by]
    return box.drive(capsys, *argv)


def approvals(box):
    p = box.run.p("approvals.tsv")
    return tables.read(p) if p.is_file() else []


def built(box, capsys):
    assert box.drive(capsys, "brief", "--root", str(box.root))[0] == 5
    return box


def test_ruling_approve_accepts_the_exact_line_from_chat_and_from_relay_with_a_name_and_a_quoted_line(
    brief_box, capsys
):  # noqa: F811
    built(brief_box, capsys)
    code, line, _ = approve(brief_box, capsys, approval_line(brief_box))
    assert code == 0 and "approval=A1" in line and "channel=chat" in line, line
    row = approvals(brief_box)[0]
    assert (
        row["approver"],
        row["channel"],
        row["relayed_by"],
        row["line"],
        row["time"],
    ) == ("kim", "chat", "", approval_line(brief_box), AT)
    assert row["plan_code"] == state.plan_code(brief_box.run) and state.ended(
        brief_box.run, 10
    )
    code, line, _ = approve(
        brief_box,
        capsys,
        f'"{approval_line(brief_box)}"',
        channel="relay",
        relayed_by="Coordinator Sam",
    )
    assert code == 0 and "approval=A2" in line
    second = approvals(brief_box)[1]
    assert (second["channel"], second["relayed_by"], second["line"]) == (
        "relay",
        "Coordinator Sam",
        approval_line(brief_box),
    )


def test_ruling_approve_refuses_a_plan_that_a_later_live_read_made_stale(
    brief_box, capsys
):  # noqa: F811
    built(brief_box, capsys)
    assert brief_box.drive(capsys, "live")[0] == 0  # a second full read of GitHub
    code, line, _ = approve(brief_box, capsys, approval_line(brief_box))
    assert code == 4 and "E-ITER-LIVE-STALE" in line, line
    assert approvals(brief_box) == []  # a stale plan never gets an approval row


def test_ruling_approve_refuses_a_plan_that_a_ruling_after_plan_writes_made_stale(
    brief_box, capsys
):  # noqa: F811
    built(brief_box, capsys)
    brief_box.ruling("R9", "chat", "a note after the plan was written")
    code, line, _ = approve(brief_box, capsys, approval_line(brief_box))
    assert code == 4 and "E-ITER-LIVE-STALE" in line, line
    assert approvals(brief_box) == []


@pytest.mark.parametrize(
    "name,kwargs,code_word,exit_code",
    [
        (
            "a paraphrase",
            {"message": "yes, go ahead and approve the plan"},
            "E-ITER-APPROVAL-REFUSED",
            4,
        ),
        (
            "a wrong plan code",
            {"tail": None, "message": "approved ap-{run}-plan-000000000000"},
            "E-ITER-APPROVAL-STALE",
            4,
        ),
        (
            "a short plan code",
            {"message": "approved ap-{run}-plan-abc"},
            "E-ITER-APPROVAL-REFUSED",
            4,
        ),
        ("a non-approver", {"by": "lou"}, "E-ITER-NOT-APPROVER", 4),
        ("a relay with no name", {"channel": "relay"}, "E-ITER-APPROVAL-REFUSED", 4),
        (
            "a name given to a chat approval",
            {"relayed_by": "Someone"},
            "E-ITER-APPROVAL-REFUSED",
            4,
        ),
        (
            "words after the allowed parts",
            {"tail": " and also merge it"},
            "E-ITER-APPROVAL-REFUSED",
            4,
        ),
        (
            "a kind that is not a write kind",
            {"tail": " without everything"},
            "E-ITER-APPROVAL-REFUSED",
            4,
        ),
        (
            "the parts in another order",
            {"tail": " no-publish without approved"},
            "E-ITER-APPROVAL-REFUSED",
            4,
        ),
        (
            "another run's line",
            {"message": "approved ap-other-run-plan-{code}"},
            "E-ITER-APPROVAL-REFUSED",
            4,
        ),
        (
            "a time that is not a time",
            {"at": "yesterday"},
            "E-ITER-APPROVAL-REFUSED",
            4,
        ),
    ],
)
def test_ruling_approve_refuses_anything_but_the_exact_line_from_the_approver(
    name, kwargs, code_word, exit_code, brief_box, capsys
):  # noqa: F811
    built(brief_box, capsys)
    kw = dict(kwargs)
    message = kw.pop("message", None)
    tail = kw.pop("tail", "")
    message = (message or approval_line(brief_box, tail)).format(
        run=brief_box.run.id, code=state.plan_code(brief_box.run)
    )
    code, line, _ = approve(brief_box, capsys, message, **kw)
    assert code == exit_code and code_word in line, line
    assert approvals(brief_box) == []  # nothing was recorded
    assert (
        approve(brief_box, capsys, approval_line(brief_box))[0] == 0
    )  # beside the exact line, which is


def test_ruling_approve_needs_the_brief_that_was_built_for_this_plan(brief_box, capsys):  # noqa: F811
    code, line, _ = approve(brief_box, capsys, approval_line(brief_box))
    assert code == 4 and "E-ITER-APPROVAL-STALE" in line and "run brief again" in line
    built(brief_box, capsys)
    assert approve(brief_box, capsys, approval_line(brief_box))[0] == 0


def test_a_changed_plan_after_approval_voids_the_recorded_approval(brief_box, capsys):  # noqa: F811
    built(brief_box, capsys)
    old = approval_line(brief_box)
    assert approve(brief_box, capsys, old)[0] == 0
    assert brief.approval_current(brief_box.run)["id"] == "A1"
    before = state.plan_code(brief_box.run)
    plan = brief_box.run.p("apply-plan.tsv")
    plan.write_text(plan.read_text(encoding="utf-8") + "\n", encoding="utf-8")
    assert state.plan_code(brief_box.run) != before
    assert brief.approval_current(brief_box.run) is None
    code, line, _ = approve(brief_box, capsys, old)
    assert (
        code == 4 and "E-ITER-APPROVAL-STALE" in line and len(approvals(brief_box)) == 1
    )


@pytest.mark.parametrize("at", ["2026-12-25T10:00:00", "2026-12-25"])
def test_ruling_approve_refuses_a_time_without_a_zone(brief_box, capsys, at):  # noqa: F811
    built(brief_box, capsys)
    code, line, _ = approve(brief_box, capsys, approval_line(brief_box), at=at)
    assert code == 4 and "E-ITER-APPROVAL-REFUSED" in line, line
    assert approvals(brief_box) == []


@pytest.mark.parametrize(
    "key, value",
    [
        ("12:size", "M"),
        ("NOPE-1:size", "M"),
        ("WEB-12:nonsense", "x"),
        ("WEB-12:iteration-fit", "soon"),
        ("WEB-12:size", "huge"),
        ("WEB-12:gate", "hodl: later"),
    ],
)
def test_a_card_ruling_no_step_can_read_is_refused(run, cfg, key, value):
    refused(run, cfg, "card", key=key, value=value, source="finding F2")
    assert rulings.read_all(run) == []


def test_a_card_ruling_of_a_listed_word_or_of_free_text_is_accepted(run, cfg):
    add(run, cfg, "card", key="WEB-12:gate", value="hold: waits", source="finding F2")
    add(run, cfg, "card", key="WEB-12:theme", value="Any words", source="finding F2")
