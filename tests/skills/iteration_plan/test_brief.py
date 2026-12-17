# ruff: noqa: F811
"""The approval brief (`brief`, design sections 10 and 11, DV1): what it holds, each refusal beside a passing brief, and the waits.

The review ledger is the real engine's (see test_review_loop.py); the brief is built from the run files a plan run leaves."""

import json
import re

import pytest
from lib import brief, review, state, tables  # noqa: E402

from .snapworld import issue
from .test_ongoing_live import world  # noqa: E402,F401
from .test_review_loop import (  # noqa: E402,F401
    _in_the_run_folder,
    finding,
    plan_box,
    review_round,
)
from .test_select import card_text

MAP_EXTRA = {
    "iteration": "Iteration 4",
    "themes": [
        {
            "theme": "Invoices",
            "feature": "billing",
            "reason": "meaning",
            "owner": "lou",
            "stories": ["WEB-12"],
        },
        {
            "theme": "Forms",
            "feature": "other",
            "reason": "none",
            "owner": "lou",
            "stories": ["WEB-13"],
        },
    ],
    "tasks": [
        {
            "id": "billing-lou",
            "person": "lou",
            "feature": "billing",
            "stories": 1,
            "merged_from": [],
        },
        {
            "id": "other-lou",
            "person": "lou",
            "feature": "other",
            "stories": 1,
            "merged_from": [],
        },
    ],
    "task_merge_proposals": {"other-lou": "billing-lou"},
    "task_merges": [],
}


def lines(out):
    return [ln for ln in out.splitlines()]


@pytest.fixture
def brief_box(plan_box, capsys):  # noqa: F811 (pytest fixtures imported from test_review_loop)
    """The plan run of test_review_loop with a fuller map (themes, tasks, a proposed task merge) and a clean review PASS."""
    run = plan_box.run
    data = json.loads(run.p("plan", "map.json").read_text(encoding="utf-8"))
    for k, s in data["stories"].items():
        s.update(
            owner="lou", split_rule="", feature="billing" if k == "WEB-12" else "other"
        )  # a member who is neither the approver nor the writer
    data.update(MAP_EXTRA)
    run.p("plan", "map.json").write_text(json.dumps(data), encoding="utf-8")
    run.p("cards", "batch-01.md").write_text(
        "Status: complete\n\n"
        + card_text("WEB-12", **{"kind": "bug-fix"})
        + card_text("WEB-13", **{"kind": "feature"}),
        encoding="utf-8",
    )
    for item in plan_box.world.issues["sample-org/web"]:
        item[
            "issue_field_values"
        ] = []  # an issue whose organization fields can be read, none set
    cfg = json.loads(run.p("config.lock.json").read_text(encoding="utf-8"))
    next(p for p in cfg["people"] if p["id"] == "lou")["launch"] = (
        "watcher"  # the owner's stories start by the watcher
    )
    run.p("config.lock.json").write_text(json.dumps(cfg), encoding="utf-8")
    plan_box.refresh(capsys)
    review_round(plan_box, capsys, [])
    return plan_box


def run_brief(box, capsys, *extra):
    code = box.drive(capsys, "brief", "--root", str(box.root), *extra)
    return code


def text_of(box):
    return box.run.p("approval-brief.md").read_text(encoding="utf-8")


# ---------------------------------------------------------------- a passing brief
def test_a_brief_is_built_on_a_current_review_and_live_read_and_is_the_approval_wait(
    brief_box, capsys
):
    code, line, out = run_brief(brief_box, capsys)
    assert code == 5 and "ITERPLAN brief wait" in line, line
    assert (
        lines(out)[-1].startswith("DECISION NEEDED:")
        and f"approved ap-{brief_box.run.id}-plan-{state.plan_code(brief_box.run)}"
        in lines(out)[-1]
    )
    text = text_of(brief_box)
    first = text.split("\n", 1)[0]
    assert (
        f"Plan code {state.plan_code(brief_box.run)}" in first
        and "Models: session" in first
        and "workers and reviewers sonnet" in first
    )
    assert "different model class" in first and "same model as the workers" in first
    assert (
        f"## What yes writes\n\n{brief.OPENING}" in text
        and "until increment I-2" not in text
    )
    assert (
        "A recorded `move` ruling to an iteration writes the Iteration of that one issue at `apply`, over the value now set; it starts nothing."
        in text
    )
    assert "moves nothing on the board" not in text
    for label in brief.WATCHER_LABELS:
        assert re.search(rf"(?m)^{re.escape(label)}", text), label
    assert (
        "coordinator must be running" in text
        and "`without approved`" in text
        and "at most 1 start per cycle and 50 per 24 hours" in text
    )
    assert (
        "- sample-org/web #12 (Issue 12): watcher" in text
        and "- sample-org/web #13 (Issue 13): watcher" in text
    )
    assert (
        "manual, claim it by hand" not in text
    )  # both stories are on the watcher route
    assert (
        "Writes: assignee-add 1, trigger-label 2, pipeline 2, status 2, approved 2"
        in text
    )  # the story nobody was assigned to gets its owner
    assert (
        "## Left alone" in text
        and "the iteration is already set to Iteration 3; the plan wanted Iteration 4; left alone (blocks Approved: no)"
        in text
    )
    assert "still has" not in text and "## Open findings at the cap\n\nNone." in text
    assert (
        "Invoices" in text
        and "Themes placed by meaning" in text
        and "feature billing: add the theme <<Invoices>>" in text
    )  # a theme a worker named is shown between the fence signs
    assert (
        "task other-lou would merge into billing-lou" in text
        and "Tasks by person:" in text
    )
    assert not re.search(f"[{chr(0x2013)}{chr(0x2014)}]", text) and "{{" not in text


def test_the_brief_names_each_stories_level_with_its_reason_and_the_four_card_facts(
    brief_box, capsys
):
    run_brief(brief_box, capsys)
    text = text_of(brief_box)
    assert (
        "- sample-org/web #12 (Issue 12): Full, because bug (kind bug-fix, size S, gate none, architecture change none)"
        in text
    )
    assert (
        "- sample-org/web #13 (Issue 13): Full, because feature (kind feature, size S, gate none, architecture change none)"
        in text
    )


def test_counts_leave_re_read_and_left_alone_rows_out(brief_box, capsys):
    rows = tables.read(brief_box.run.p("apply-plan.tsv"))
    kinds = {
        name: [r for r in rows if brief.writeplan.classify(r) == name]
        for name in ("write", "re-read", "left-alone")
    }
    assert (
        kinds["re-read"] and kinds["left-alone"] and len(kinds["write"]) < len(rows)
    )  # rows that no call writes exist beside the writes
    run_brief(brief_box, capsys)
    assert f"Writes: {brief.counts_text(rows)}" in text_of(brief_box)
    assert sum(brief.write_counts(rows).values()) == len(kinds["write"])


# ---------------------------------------------------------------- each missing part is a refusal, beside the passing brief
def refused_then_passes(box, capsys, monkeypatch, what, why):
    code, line, _ = run_brief(box, capsys)
    assert code == 1 and why in line, line
    assert not box.run.p("approval-brief.md").exists()
    monkeypatch.undo()
    assert run_brief(box, capsys)[0] == 5  # the same run passes once the part is back
    box.run.p("approval-brief.md").unlink()


def test_a_first_line_without_the_plan_code_is_refused(brief_box, capsys, monkeypatch):
    monkeypatch.setattr(
        brief,
        "first_line",
        lambda code, models: (
            f"Models: {models}. Reviewer model: {brief.REVIEWER_LINE}."
        ),
    )
    refused_then_passes(
        brief_box,
        capsys,
        monkeypatch,
        "plan code",
        "the first line does not hold the plan code",
    )


def test_a_first_line_without_the_models_is_refused(brief_box, capsys, monkeypatch):
    monkeypatch.setattr(
        brief,
        "first_line",
        lambda code, models: (
            f"Plan code {code}. Reviewer model: {brief.REVIEWER_LINE}."
        ),
    )
    refused_then_passes(
        brief_box,
        capsys,
        monkeypatch,
        "models",
        "the first line does not name the models",
    )


def test_a_first_line_without_the_reviewer_model_statement_is_refused(
    brief_box, capsys, monkeypatch
):
    monkeypatch.setattr(
        brief, "first_line", lambda code, models: f"Plan code {code}. Models: {models}."
    )
    refused_then_passes(
        brief_box,
        capsys,
        monkeypatch,
        "reviewer",
        "the first line does not carry the reviewer-model statement",
    )


def test_the_checker_refuses_the_old_opening_and_a_missing_one_and_passes_the_new_one():
    old = "Approval records your go; nothing is written to GitHub until increment I-2."
    first = "Plan code abc. Models: m, workers and reviewers w. Reviewer model: different model class, same model as the workers."
    body = lambda opening: f"{first}\n\n## What yes writes\n\n{opening}\n"  # noqa: E731
    sentence = "does not open with the sentence about what a yes lets `apply` write"
    assert not brief.check_brief(body(brief.OPENING), "abc", 0, False)
    assert any(sentence in p for p in brief.check_brief(body(old), "abc", 0, False))
    assert any(sentence in p for p in brief.check_brief(body(""), "abc", 0, False))
    assert "until increment I-2" not in brief.OPENING
    assert "apply --approved" in brief.OPENING and "writer account" in brief.OPENING


def test_a_what_yes_writes_part_without_the_opening_is_refused(
    brief_box, capsys, monkeypatch
):
    monkeypatch.setattr(brief, "what_yes_writes", lambda r: "Counts only.")
    refused_then_passes(
        brief_box,
        capsys,
        monkeypatch,
        "opening",
        "does not open with the sentence about what a yes lets `apply` write",
    )


def test_a_watcher_story_without_the_watcher_paragraph_is_refused(
    brief_box, capsys, monkeypatch
):
    assert brief.OPENING  # the opening stays; only the paragraph goes
    monkeypatch.setattr(brief, "watcher_paragraph", lambda r: "")
    refused_then_passes(
        brief_box,
        capsys,
        monkeypatch,
        "paragraph",
        "the watcher paragraph is missing or incomplete",
    )


@pytest.mark.parametrize("label", list(brief.WATCHER_LABELS))
def test_a_watcher_paragraph_missing_one_of_its_parts_is_refused(
    label, brief_box, capsys, monkeypatch
):
    real = brief.watcher_paragraph
    monkeypatch.setattr(
        brief, "watcher_paragraph", lambda r: real(r).replace(label, "Dropped:")
    )
    refused_then_passes(
        brief_box,
        capsys,
        monkeypatch,
        label,
        "the watcher paragraph is missing or incomplete",
    )


@pytest.mark.parametrize("phrase", list(brief.WATCHER_PHRASES))
def test_a_watcher_paragraph_without_one_of_its_statements_is_refused(
    phrase, brief_box, capsys, monkeypatch
):
    """The statement of what `Approved` lets the watcher do, the three levels, the coordinator and `without approved`: none carries a label."""
    real = brief.watcher_paragraph
    monkeypatch.setattr(
        brief, "watcher_paragraph", lambda r: real(r).replace(phrase, "something else")
    )
    refused_then_passes(
        brief_box,
        capsys,
        monkeypatch,
        phrase,
        "the watcher paragraph is missing or incomplete",
    )


def test_a_watcher_story_without_its_pipeline_line_or_with_a_line_missing_its_card_facts_is_refused(
    brief_box, capsys, monkeypatch
):
    real = brief.pipeline_lines
    monkeypatch.setattr(
        brief, "pipeline_lines", lambda r: real(r)[:1]
    )  # one of the two stories has no line
    refused_then_passes(
        brief_box,
        capsys,
        monkeypatch,
        "line",
        "shows 1 story lines with a Pipeline level, its reason and the four card facts, but 2 stories",
    )
    monkeypatch.setattr(
        brief, "pipeline_lines", lambda r: [ln.split(" (kind ")[0] for ln in real(r)]
    )  # the level and reason, but not the card facts
    refused_then_passes(
        brief_box,
        capsys,
        monkeypatch,
        "facts",
        "shows 0 story lines with a Pipeline level, its reason and the four card facts, but 2 stories",
    )


def test_with_no_story_on_the_watcher_route_no_paragraph_is_needed(
    brief_box, capsys, monkeypatch
):
    monkeypatch.setattr(brief, "watcher_keys", lambda r: [])
    monkeypatch.setattr(
        brief, "story_routes", lambda r: {k: "manual" for k in ("WEB-12", "WEB-13")}
    )
    monkeypatch.setattr(brief, "watcher_paragraph", lambda r: "")
    assert run_brief(brief_box, capsys)[0] == 5
    assert "claim it by hand" in text_of(
        brief_box
    ) and "Left to a person:" not in text_of(brief_box)


@pytest.fixture
def left_box(world, brief_box, capsys):  # noqa: F811 (pytest fixtures imported from test_ongoing_live)
    """The brief run, with another person assigned beside the owner of one story: a `left-alone` row that blocks Approved."""
    world.issues["sample-org/web"][2] = {
        **issue(13, ["lou-sample", "other-person"], title="Tidy the form"),
        "issue_field_values": [],
    }
    return brief_box


def test_a_left_alone_row_needs_its_section_in_the_brief(left_box, capsys, monkeypatch):
    assert (
        left_box.drive(capsys, "live")[0] == 1
    )  # someone was assigned on GitHub since the last read: drift
    # the drift stays reported until the map is rebuilt or a ruling is added: a rebuild changes the map file (here by one byte)
    map_file = left_box.run.p("plan", "map.json")
    map_file.write_text(map_file.read_text(encoding="utf-8") + "\n", encoding="utf-8")
    left_box.refresh(capsys)
    review_round(
        left_box, capsys, [], rebuild=True
    )  # the facts changed, so a new loop opens: its first round (a file the old loop's round 1 used) passes
    rows = [
        r
        for r in tables.read(left_box.run.p("apply-plan.tsv"))
        if brief.writeplan.classify(r) == "left-alone"
    ]
    assert [r["kind"] for r in rows if r["blocks approved"] == "yes"] == [
        "assignee-add"
    ]  # beside the iteration row, which blocks nothing
    code, line, _ = run_brief(left_box, capsys)
    assert code == 5, line
    text = text_of(left_box)
    assert (
        "## Left alone" in text
        and "still has other-person assigned; ruling `assignee-remove` would clear it (blocks Approved: yes)"
        in text
    )
    left_box.run.p("approval-brief.md").unlink()
    monkeypatch.setattr(brief, "left_alone_section", lambda r: "")
    code, line, _ = run_brief(left_box, capsys)
    assert code == 1 and "no 'Left alone' section" in line


# ---------------------------------------------------------------- the stops
def test_a_ruling_after_the_live_read_makes_the_brief_refuse_with_the_live_code_and_a_new_read_lifts_it(
    brief_box, capsys
):
    brief_box.ruling("R5", "note")
    code, line, _ = run_brief(brief_box, capsys)
    assert (
        code == 4
        and "E-ITER-LIVE-STALE" in line
        and "`live`" in line
        and "`plan-writes`" in line
    )
    assert not brief_box.run.p("approval-brief.md").exists()


def test_a_plan_changed_after_the_review_passed_makes_the_brief_refuse_with_the_review_code_and_a_new_round_lifts_it(
    brief_box, capsys
):
    brief_box.ruling("R5", "note")
    brief_box.refresh(capsys)  # the live read is current again, the review is not
    code, line, _ = run_brief(brief_box, capsys)
    assert (
        code == 4
        and "E-ITER-REVIEW-STALE" in line
        and "hashes recorded then differ" in line
    )
    review_round(
        brief_box, capsys, []
    )  # a ruling inside the loop keeps the ledger: round 2 passes
    assert run_brief(brief_box, capsys)[0] == 5


def test_an_unresolved_missing_requirement_row_is_the_review_cap_wait_with_its_row_ids_and_strictest_category(
    plan_box, capsys
):  # noqa: F811
    review_round(plan_box, capsys, [finding()])
    code, line, out = run_brief(plan_box, capsys)
    assert code == 5 and "E-ITER-REVIEW-CAP" in line
    assert (
        "plan:L1 (missing-requirement, open)" in out
        and lines(out)[-1].startswith("DECISION NEEDED:")
        and "plan:L1" in lines(out)[-1]
    )
    assert not plan_box.run.p("approval-brief.md").exists()


def test_a_row_whose_first_member_is_other_and_later_member_is_safety_is_the_cap_wait_beside_an_all_other_row_that_builds(
    plan_box, capsys
):  # noqa: F811
    review_round(plan_box, capsys, [finding(category="other")])
    review_round(plan_box, capsys, [finding(fid="F2", category="safety")])
    code, line, out = run_brief(plan_box, capsys)
    assert code == 5 and "E-ITER-REVIEW-CAP" in line and "plan:L1 (safety, " in out


def test_at_the_cap_with_only_decision_rows_the_brief_lists_them_for_accept_findings(
    plan_box, capsys
):  # noqa: F811
    for _ in range(3):
        review_round(plan_box, capsys, [finding(category="other", severity="MAJOR")])
    assert review.loop_state(plan_box.run, "plan")["state"] == "escalate"
    code, line, out = run_brief(plan_box, capsys)
    assert code == 5 and "ITERPLAN brief wait" in line, out
    text = text_of(plan_box)
    assert "plan:L1 (a Decision row)" in text and "`accept-findings plan:L1`" in text


def test_no_review_yet_is_the_review_stop(plan_box, capsys):  # noqa: F811
    code, line, _ = run_brief(plan_box, capsys)
    assert code == 4 and "E-ITER-REVIEW-STALE" in line and "has not run" in line


def test_a_brief_needs_a_map(live_box, capsys):  # noqa: F811
    import iterplan

    assert iterplan.main(["brief", "--run", str(live_box.path), "--session", "s1"]) == 1
    assert "no map" in capsys.readouterr().out
