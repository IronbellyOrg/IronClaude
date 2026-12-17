# ruff: noqa: F811
"""rulings.py: the append-only rulings.tsv and the rule of every ruling kind (REQ 7.9, design sections 7.1 and 7.2)."""

import hashlib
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
from lib import brief, qa, review, rulings, state, tables, workers  # noqa: E402

from .test_brief import brief_box  # noqa: E402,F401
from .test_ongoing_live import world  # noqa: E402,F401
from .test_review_loop import (  # noqa: E402,F401
    _in_the_run_folder,
    engine_ledger_cmd,
    finding,
    ledger_of,
    plan_box,
    review_round,
)
from .test_select import card_text  # noqa: E402

NOW = datetime(2026, 12, 12, 6, 0, tzinfo=timezone.utc)
QUOTE = 'Kim wrote: "yes, put it in"'


@pytest.fixture
def run(tmp_path):
    return state.create_run(tmp_path / "runs", "Iteration 4", NOW, "s1")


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


def test_assignee_keep_is_retired_and_unknown_kinds_are_refused(run, cfg):
    err = refused(run, cfg, "assignee-keep", value="x")
    assert "retired" in err.message
    refused(run, cfg, "nonsense", value="x")


def test_move_is_a_valid_approver_only_ruling_that_is_only_recorded(run, cfg):
    row = add(run, cfg, "move", value="Iteration 5")
    assert row["kind"] == "move" and row["by"] == "kim"
    assert tables.read(run.path / "rulings.tsv")[0]["kind"] == "move"
    refused(run, cfg, "move", value="")
    refused(run, cfg, "move", value="Iteration 5", by="lou")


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


def test_person_theme_owner_gate_card_branch_role_rules(run, cfg):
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
    refused(run, cfg, "branch-role", key="WEB:main", value="x")
    refused(run, cfg, "branch-role", key="NOPE:daily", value="x")
    assert (
        add(run, cfg, "branch-role", key="WEB:staging", value="stage-line")["by"]
        == "kim"
    )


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


def test_a_chain_of_corrections_leaves_only_the_last_row_in_force(run, cfg):
    r1 = add(run, cfg, "launch", value="manual")
    r2 = add(run, cfg, "launch", value="watcher", supersedes=r1["id"])
    r3 = add(run, cfg, "launch", value="manual", supersedes=r2["id"])
    add(run, cfg, "launch", key="WEB-13", value="watcher")  # another key, untouched
    assert [r["id"] for r in rulings.read_effective(run)] == [r3["id"], "R4"]


def test_a_ruling_that_was_already_corrected_cannot_be_corrected_again(run, cfg):
    r1 = add(run, cfg, "launch", value="manual")
    r2 = add(run, cfg, "launch", value="watcher", supersedes=r1["id"])
    with pytest.raises(rulings.RulingError) as ei:
        add(run, cfg, "launch", value="manual", supersedes=r1["id"])
    assert (
        ei.value.code == "E-ITER-RULING-INVALID"
        and r1["id"] in ei.value.message
        and r2["id"] in ei.value.message
    )
    assert len(rulings.read_all(run)) == 2  # nothing was appended
    add(run, cfg, "launch", value="manual", supersedes=r2["id"])  # the row in force


def test_of_two_corrections_of_the_same_row_in_a_hand_edited_file_only_the_later_stays():
    row = lambda i, s="": {"id": i, "supersedes": s}  # noqa: E731
    rows = [row("R1"), row("R2", "R1"), row("R3", "R1"), row("R4")]
    assert [r["id"] for r in rulings.effective(rows)] == ["R3", "R4"]
    chain = [row("R1"), row("R2", "R1"), row("R3", "R1"), row("R4", "R3")]
    assert [r["id"] for r in rulings.effective(chain)] == ["R4"]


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


def test_appending_a_ruling_changes_the_plan_hash_and_never_rewrites_a_row(run, cfg):
    h0 = state.plan_hash(run)
    add(run, cfg, "launch", value="manual")
    h1 = state.plan_hash(run)
    assert h1 != h0
    first_bytes = (run.path / "rulings.tsv").read_bytes()
    add(run, cfg, "launch", value="watcher")
    after = (run.path / "rulings.tsv").read_bytes()
    assert after.startswith(first_bytes) and state.plan_hash(run) != h1
    assert (
        after.count(b"\n") == first_bytes.count(b"\n") + 1
    )  # one new line, nothing rewritten


def test_a_feature_or_task_merge_ruling_resumes_at_wave_7(run, cfg, monkeypatch):
    for rel in ("config.lock.json", "plan/selection.tsv", "plan/assignment.tsv"):
        (run.path / rel).parent.mkdir(parents=True, exist_ok=True)
        (run.path / rel).write_text(rel)
    for w, v in {5: "select", 6: "assign", 7: "check map"}.items():
        state.write_receipt(run, v, w, "ok")
    monkeypatch.setattr(state, "ENDS", {w: (lambda r: True) for w in range(14)})
    assert state.next_wave(run)[0] is None
    add(
        run,
        cfg,
        "feature",
        key="Invoice fixes",
        value="payments",
        reason="approver-choice",
    )
    assert state.next_wave(run)[0] == 7


# ---------------------------------------------------------------- through the driver (ruling add, ruling list)
def _driver(capsys, run, *argv):
    import iterplan

    code = iterplan.main([*argv, "--run", str(run.path), "--session", "s1"])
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


def test_driver_ruling_add_checks_assignee_remove_against_the_ongoing_file(
    driven, capsys
):
    tables.write(
        driven.path / "ongoing.tsv",
        [
            {
                "key": "WEB-12",
                "state": "open",
                "assignees": "old-login,kim-sample",
                "pull_requests": "",
                "branches": "",
                "picked_up": "none",
                "evidence": "",
            }
        ],
    )
    code, lines, _ = _driver(
        capsys,
        driven,
        "ruling",
        "add",
        "--kind",
        "assignee-remove",
        "--key",
        "WEB-12",
        "--value",
        "nobody-here",
        "--reason",
        "r",
        "--source",
        'Kim: "remove old-login"',
    )
    assert code == 2 and "E-ITER-RULING-INVALID" in lines[0]
    code, lines, _ = _driver(
        capsys,
        driven,
        "ruling",
        "add",
        "--kind",
        "assignee-remove",
        "--key",
        "WEB-12",
        "--value",
        "old-login",
        "--reason",
        "r",
        "--source",
        'Kim: "remove old-login"',
    )
    assert code == 0 and "id=R1" in lines[0]


def test_driver_ruling_add_checks_task_merge_against_the_map_proposals_and_records_before(
    driven, capsys
):
    import json

    (driven.path / "plan").mkdir()
    (driven.path / "plan" / "map.json").write_text(
        json.dumps({"task_merge_proposals": {"payments-lou": "payments-kim"}})
    )
    code, lines, _ = _driver(
        capsys,
        driven,
        "ruling",
        "add",
        "--kind",
        "task-merge",
        "--key",
        "payments-lou",
        "--value",
        "payments-zed",
        "--reason",
        "small-task",
        "--source",
        'Kim: "merge them"',
    )
    assert code == 2
    code, lines, _ = _driver(
        capsys,
        driven,
        "ruling",
        "add",
        "--kind",
        "task-merge",
        "--key",
        "payments-lou",
        "--value",
        "payments-kim",
        "--reason",
        "small-task",
        "--source",
        'Kim: "merge them"',
    )
    assert code == 0
    _driver(
        capsys,
        driven,
        "ruling",
        "add",
        "--kind",
        "launch",
        "--key",
        "WEB-12",
        "--value",
        "manual",
        "--reason",
        "r",
        "--source",
        'Kim: "yes do it"',
    )
    _driver(
        capsys,
        driven,
        "ruling",
        "add",
        "--kind",
        "launch",
        "--key",
        "WEB-12",
        "--value",
        "watcher",
        "--reason",
        "r",
        "--source",
        'Kim: "yes do it"',
        "--supersedes",
        "R2",
    )
    assert rulings.latest(driven, "launch", "WEB-12")["before"] == "manual"


def test_driver_ruling_list_filters_by_kind_and_the_plan_hash_moves(driven, capsys):
    h0 = state.plan_hash(driven)
    _driver(
        capsys,
        driven,
        "ruling",
        "add",
        "--kind",
        "launch",
        "--key",
        "WEB-12",
        "--value",
        "manual",
        "--reason",
        "r",
        "--source",
        'Kim: "yes do it"',
    )
    _driver(
        capsys,
        driven,
        "ruling",
        "add",
        "--kind",
        "route",
        "--key",
        "WEB-12",
        "--value",
        "x",
        "--reason",
        "r",
        "--source",
        "s",
    )
    assert state.plan_hash(driven) != h0
    code, lines, out = _driver(capsys, driven, "ruling", "list", "--kind", "route")
    assert (
        code == 0
        and "count=1" in lines[0]
        and "\troute\t" in out
        and "\tlaunch\t" not in out
    )
    code, lines, out = _driver(capsys, driven, "ruling", "list")
    assert "count=2" in lines[0]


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


def test_a_person_ruling_for_a_person_who_left_is_refused_beside_an_active_one(
    driven, capsys
):
    _stories(driven)
    _edit_team(
        driven,
        lambda t: t["people"][1].update({"status": "left", "since": "2026-11-01"}),
    )
    code, lines, _ = _person(capsys, driven, "lou", "WEB-13")
    _refused_for_the_candidates(code, lines, driven, "lou", "not an active person")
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


def test_a_person_ruling_for_a_light_person_on_a_story_inside_the_light_profile_is_accepted(
    driven, capsys
):
    _stories(driven, needs="none", size="S")
    code, lines, _ = _person(capsys, driven, "lou")
    assert code == 0 and "id=R1" in lines[0], lines


def _shared_scope_world(run):
    """Light persons keep off the stories of `shared-scope`; WEB-12 and WEB-13 are a same-owner pair, so both are of shared scope."""
    _stories(run, needs="none", size="S")
    _edit_team(run, lambda t: t["light_profile"]["exclude"].append("shared-scope"))
    (run.path / "plan").mkdir(exist_ok=True)
    tables.write(
        run.path / "plan" / "same-owner.tsv",
        [{"key_a": "WEB-12", "key_b": "WEB-13", "evidence": "same files"}],
    )


def test_a_person_ruling_for_a_light_person_on_a_story_of_shared_scope_is_refused(
    driven, capsys
):
    _shared_scope_world(driven)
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


def test_a_person_ruling_for_a_light_person_is_accepted_when_no_story_is_of_shared_scope(
    driven, capsys
):
    _shared_scope_world(driven)
    (driven.path / "plan" / "same-owner.tsv").unlink()
    code, lines, _ = _person(capsys, driven, "lou")
    assert code == 0 and "id=R1" in lines[0], lines


STUB_CARD = "\n".join(
    f"{k}: {{{{RF_PLACEHOLDER:{k}}}}}"
    for k in (
        "theme",
        "still-relevant",
        "size",
        "architecture-change",
        "hard-depends-on",
        "gate",
        "priority-proposal",
        "iteration-fit",
        "needs",
        "open-questions",
    )
)


def test_a_person_ruling_is_accepted_while_the_card_file_is_still_an_unfilled_stub(
    driven, capsys
):
    _stories(driven)
    # the file as `prepare` writes it: first line `Status: incomplete`, every field a fill marker
    stub = "Status: incomplete\n\n" + "".join(
        f"## {k}\n{STUB_CARD}\n\n" for k in ("WEB-12", "WEB-13")
    )
    (driven.path / "cards" / "batch-01.md").write_text(stub, encoding="utf-8")
    code, lines, _ = _person(capsys, driven, "lou")  # a stub's `needs` is no capability
    assert code == 0 and "id=R1" in lines[0], lines


def test_a_card_file_still_marked_incomplete_is_not_judged_even_with_no_marker_left(
    driven, capsys
):
    _stories(driven)  # lou lacks org-admin, which the card of WEB-12 needs
    card = driven.path / "cards" / "batch-01.md"
    card.write_text(
        card.read_text(encoding="utf-8").replace(
            "Status: complete", workers.STUB_FIRST_LINE, 1
        ),
        encoding="utf-8",
    )
    code, lines, _ = _person(capsys, driven, "lou")
    assert code == 0 and "id=R1" in lines[0], lines


def test_a_filled_card_file_is_still_judged_beside_an_unfilled_one(driven, capsys):
    _stories(driven)
    (driven.path / "cards" / "batch-01.md").write_text(
        "Status: incomplete\n\n## WEB-12\n" + STUB_CARD + "\n", encoding="utf-8"
    )
    (driven.path / "cards" / "batch-02.md").write_text(
        "Status: complete\n\n" + card_text("WEB-13"), encoding="utf-8"
    )
    _edit_team(driven, lambda t: t["people"][1]["access"].update({"WEB": "read"}))
    # the control: the filled file is judged as before the change, so this passes on the old code and on the new
    code, lines, _ = _person(capsys, driven, "lou", "WEB-13")  # lou cannot write
    _refused_for_the_candidates(
        code, lines, driven, "is not a candidate for WEB-13", "no write access on WEB"
    )


def test_a_person_ruling_is_not_checked_against_candidates_before_the_cards_exist(
    driven, capsys
):
    assert not (driven.path / "cards").exists()
    code, lines, _ = _person(capsys, driven, "lou")  # lou would lack org-admin later
    assert code == 0 and "id=R1" in lines[0], lines


def test_the_candidates_ignore_the_person_rulings_already_in_force(driven, capsys):
    _stories(driven)
    assert _person(capsys, driven, "kim", "WEB-13")[0] == 0
    # with kim forced for WEB-13, lou is still a candidate there: the check reads the people, not the earlier ruling
    code, lines, _ = _person(capsys, driven, "lou", "WEB-13")
    assert code == 0 and "id=R2" in lines[0], lines


# ---------------------------------------------------------------- the strictest member of a ledger row (design section 10), and what blocks the later steps
def ledger_run(run, rows, reports):
    """A run holding the ledger the engine would have written for the plan loop: `rows` is [(lid, status, [(round, finding id)])] and `reports`
    maps a round to the categories its reviewer filed, by finding id. The shared helper reads exactly these files, so it is called directly."""
    run.p("qa").mkdir(exist_ok=True)
    rounds = []
    for n, cats in sorted(reports.items()):
        lines = "\n".join(
            json.dumps(
                {
                    "id": fid,
                    "severity": "MAJOR",
                    "blocking": True,
                    "category": cat,
                    "anchor": "an anchor of twelve or more",
                    "claim": "c",
                }
            )
            for fid, cat in cats.items()
        )
        text = f"Status: complete\n## Findings block\n```findings-v1\n{lines}\n```\n"
        run.p("qa", f"plan-r{n}.md").write_text(text, encoding="utf-8")
        rounds.append(
            {
                "n": n,
                "verdict": "FAIL",
                "decision": "REVISE",
                "doc_sha256": "x",
                "reviewers": [
                    {
                        "reviewer_id": "qa",
                        "report": f"qa/plan-r{n}.md",
                        "report_sha256": hashlib.sha256(text.encode()).hexdigest(),
                    }
                ],
            }
        )
    ledger = {
        "schema": "x",
        "cap_reviews": 3,
        "rounds": rounds,
        "rows": [
            {
                "lid": lid,
                "status": status,
                "blocking": True,
                "category": "other",
                "claim": "c",
                "members": [
                    {"round": n, "reviewer_id": "qa", "fid": fid, "blocking": True}
                    for n, fid in members
                ],
            }
            for lid, status, members in rows
        ],
    }
    run.p(qa.ledger_rel("plan", qa.loop_hash(run, "plan"))).write_text(
        json.dumps(ledger), encoding="utf-8"
    )
    return ledger


@pytest.mark.parametrize("category", ["missing-requirement", "safety", "data-loss"])
def test_an_unresolved_row_of_a_strict_category_makes_the_shared_helper_refuse(
    run, category
):
    ledger_run(run, [("L1", "open", [(1, "F1")])], {1: {"F1": category}})
    assert (
        review.strictest(
            run,
            review.loop_ledger(run, "plan")[1],
            review.loop_ledger(run, "plan")[1]["rows"][0],
        )
        == category
    )
    with pytest.raises(qa.QaRefused) as ei:
        review.refuse_while_blocking(run)
    assert (
        ei.value.code == "E-ITER-REVIEW-CAP"
        and ei.value.exit_code == 5
        and f"plan:L1 ({category}, open)" in ei.value.message
        and ei.value.wait.startswith("DECISION NEEDED:")
    )


def test_a_row_whose_first_member_is_other_and_whose_other_member_is_safety_counts_at_safety(
    run,
):
    ledger = ledger_run(
        run,
        [("L1", "open", [(1, "F1"), (2, "F1")])],
        {1: {"F1": "other"}, 2: {"F1": "safety"}},
    )
    assert (
        ledger["rows"][0]["category"] == "other"
        and review.strictest(run, ledger, ledger["rows"][0]) == "safety"
    )
    with pytest.raises(qa.QaRefused):
        review.refuse_while_blocking(run)
    assert [b["category"] for b in review.blocking_rows(run)] == ["safety"]


def test_a_row_whose_members_are_all_other_and_a_resolved_row_do_not_block(run):
    ledger_run(
        run,
        [("L1", "open", [(1, "F1"), (2, "F1")]), ("L2", "resolved", [(1, "F2")])],
        {1: {"F1": "other", "F2": "missing-requirement"}, 2: {"F1": "other"}},
    )
    assert review.blocking_rows(run) == []
    review.refuse_while_blocking(run)  # returns: nothing blocks


def test_a_deferred_or_checked_row_of_a_strict_category_still_blocks_and_only_resolved_clears_it(
    run,
):
    for status in ("deferred", "resolved_check", "regressed"):
        ledger_run(
            run, [("L1", status, [(1, "F1")])], {1: {"F1": "missing-requirement"}}
        )
        assert [b["lid"] for b in review.blocking_rows(run)] == ["L1"], status
    ledger_run(
        run, [("L1", "resolved", [(1, "F1")])], {1: {"F1": "missing-requirement"}}
    )
    assert review.blocking_rows(run) == []


def test_a_member_whose_report_cannot_be_read_back_counts_as_the_strictest_kind(run):
    ledger_run(run, [("L1", "open", [(1, "F1")])], {1: {"F1": "other"}})
    run.p("qa", "plan-r1.md").write_text(
        "Status: complete\nchanged after the merge\n", encoding="utf-8"
    )  # the merged report no longer matches its recorded hash
    assert [b["category"] for b in review.blocking_rows(run)] == ["unreadable"]
    run.p("qa", "plan-r1.md").unlink()
    assert [b["category"] for b in review.blocking_rows(run)] == ["unreadable"]


def test_only_the_current_loops_ledgers_are_read(run):
    ledger_run(run, [("L1", "open", [(1, "F1")])], {1: {"F1": "safety"}})
    assert review.blocking_rows(run)
    run.p("config.lock.json").write_text(
        '{"time_zone": "Asia/Tokyo"}', encoding="utf-8"
    )  # a change from outside the loop: a new ledger name
    assert review.blocking_rows(run) == []


# ---------------------------------------------------------------- ruling approve (design section 10, DV1): the exact line, bound to the plan hash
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
    assert (
        row["plan_hash"] == state.plan_hash(brief_box.run)
        and row["plan_code"] == state.plan_code(brief_box.run)
        and state.ends_10(brief_box.run)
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


def test_ruling_approve_records_the_same_line_after_live_and_plan_writes_ran_again(
    brief_box, capsys
):  # noqa: F811
    built(brief_box, capsys)
    code_before = state.plan_code(brief_box.run)
    brief_box.refresh(capsys)  # live, then plan-writes: its bytes do not change
    assert state.plan_code(brief_box.run) == code_before
    code, line, _ = approve(brief_box, capsys, approval_line(brief_box))
    assert code == 0 and "approval=A1" in line, line
    assert len(approvals(brief_box)) == 1


def test_ruling_approve_records_what_the_approver_dropped(brief_box, capsys):  # noqa: F811
    built(brief_box, capsys)
    code, line, _ = approve(
        brief_box,
        capsys,
        approval_line(brief_box, " without approved,status no-publish"),
    )
    assert code == 0 and "without=approved,status" in line and "no_publish=yes" in line
    row = approvals(brief_box)[0]
    assert (
        row["without"] == "approved,status"
        and row["no_publish"] == "yes"
        and row["accept_findings"] == ""
    )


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


def test_a_ruling_after_approval_changes_the_plan_hash_so_the_recorded_approval_no_longer_matches(
    brief_box, capsys
):  # noqa: F811
    built(brief_box, capsys)
    old = approval_line(brief_box)
    assert approve(brief_box, capsys, old)[0] == 0
    assert (
        state.ends_10(brief_box.run)
        and brief.approval_current(brief_box.run)["id"] == "A1"
    )
    before = state.plan_hash(brief_box.run)
    brief_box.ruling("R8", "note")
    assert state.plan_hash(brief_box.run) != before
    assert (
        not state.ends_10(brief_box.run)
        and brief.approval_current(brief_box.run) is None
    )
    code, line, _ = approve(brief_box, capsys, old)
    assert (
        code == 4 and "E-ITER-APPROVAL-STALE" in line and len(approvals(brief_box)) == 1
    )


# ---------------------------------------------------------------- an unresolved Missing or Safety row, and accept-findings (moved from Task 24)
def test_ruling_approve_refuses_on_an_unresolved_missing_requirement_row_with_the_cap_wait(
    plan_box, capsys
):  # noqa: F811
    review_round(plan_box, capsys, [finding()])
    code, line, out = approve(plan_box, capsys, approval_line(plan_box))
    assert (
        code == 5
        and "E-ITER-REVIEW-CAP" in line
        and "plan:L1 (missing-requirement, open)" in out
        and out.splitlines()[-1].startswith("DECISION NEEDED:")
    )
    assert approvals(plan_box) == []


def test_accept_findings_of_a_safety_row_is_refused_and_nothing_is_deferred(
    plan_box, capsys
):  # noqa: F811
    review_round(plan_box, capsys, [finding(category="safety")])
    before = ledger_of(plan_box)[1]
    code, line, _ = approve(
        plan_box, capsys, approval_line(plan_box, " accept-findings plan:L1")
    )
    assert (
        code == 4
        and "E-ITER-APPROVAL-REFUSED" in line
        and "plan:L1 counts as safety" in line
    )
    assert (
        ledger_of(plan_box)[1] == before
        and not any(r["status"] == "deferred" for r in before["rows"])
        and approvals(plan_box) == []
    )


def test_accept_findings_for_a_row_whose_first_member_is_other_and_other_member_is_safety_is_refused_before_any_defer(
    plan_box, capsys
):  # noqa: F811
    for tail in (finding(category="other"), finding(fid="F2", category="safety")):
        review_round(plan_box, capsys, [tail])
    assert (
        review.strictest(
            plan_box.run, ledger_of(plan_box)[1], ledger_of(plan_box)[1]["rows"][0]
        )
        == "safety"
    )
    code, line, _ = approve(
        plan_box, capsys, approval_line(plan_box, " accept-findings plan:L1")
    )
    assert (
        code == 4 and "E-ITER-APPROVAL-REFUSED" in line and "counts as safety" in line
    )
    assert all(r["status"] != "deferred" for r in ledger_of(plan_box)[1]["rows"])
    assert (
        plan_box.drive(capsys, "brief", "--root", str(plan_box.root))[0] == 5
    )  # the brief refuses on it too: the cap wait
    assert not plan_box.run.p("approval-brief.md").exists()


def test_accept_findings_takes_an_all_other_row_at_the_cap_and_the_session_then_defers_it(
    plan_box, capsys
):  # noqa: F811
    for _ in range(3):
        review_round(plan_box, capsys, [finding(category="other")])
    assert review.loop_state(plan_box.run, "plan")["state"] == "escalate"
    built(plan_box, capsys)
    code, line, _ = approve(
        plan_box, capsys, approval_line(plan_box)
    )  # an open Decision row nobody accepted
    assert code == 4 and "E-ITER-REVIEW-STALE" in line and approvals(plan_box) == []
    code, line, _ = approve(
        plan_box, capsys, approval_line(plan_box, " accept-findings plan:L1")
    )
    assert code == 0 and "accept_findings=plan:L1" in line, line
    assert approvals(plan_box)[0]["accept_findings"] == "plan:L1"
    assert all(
        r["status"] != "deferred" for r in ledger_of(plan_box)[1]["rows"]
    )  # the verb defers nothing: the session does, with the engine
    assert (
        engine_ledger_cmd(
            plan_box,
            "defer",
            "--lid",
            "L1",
            "--reason",
            approval_line(plan_box, " accept-findings plan:L1"),
        ).exit_code
        == 0
    )
    assert review.loop_state(plan_box.run, "plan")[
        "state"
    ] == "accepted-at-cap" and review.record_acceptance(plan_box.run, "plan")


def test_accept_findings_naming_a_row_that_is_not_open_or_not_at_the_cap_is_refused(
    plan_box, capsys
):  # noqa: F811
    review_round(
        plan_box, capsys, [finding(category="other")]
    )  # round 1 of 3: fix it, do not accept it
    code, line, _ = approve(
        plan_box, capsys, approval_line(plan_box, " accept-findings plan:L1")
    )
    assert code == 4 and "is not at its cap" in line
    code, line, _ = approve(
        plan_box, capsys, approval_line(plan_box, " accept-findings plan:L9")
    )
    assert code == 4 and "is not a row of the plan review" in line
    code, line, _ = approve(
        plan_box, capsys, approval_line(plan_box, " accept-findings elsewhere:L1")
    )
    assert code == 4 and "E-ITER-APPROVAL-REFUSED" in line
