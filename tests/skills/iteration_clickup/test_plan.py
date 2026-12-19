"""Reading the planning run and the previous iteration's stories."""

import pytest

from . import planrun
from .loader import FIXTURES, load_lib

plan_lib = load_lib("plan")
ID = planrun.ITERATION["id"]


def test_a_planning_run_becomes_one_projection_with_cleaned_titles(tmp_path):
    run = planrun.build_planning_run(tmp_path / "run")
    plan = plan_lib.read_plan(run, ID)
    assert [f["id"] for f in plan["features"]] == ["alpha", "beta"]
    assert [t["person"] for t in plan["tasks"]] == ["ceri", "rhea", "rhea"]
    assert [s["title"] for s in plan["stories"]][:2] == ["first story", "second story"]
    assert plan["stories"][0]["url"] == "https://github.com/sample-org/web/issues/1"
    assert plan["end"] == "2027-01-15" and plan["time_zone"] == "UTC"


def test_the_iteration_shaped_plan_has_the_counts_of_the_real_one(tmp_path):
    plan = plan_lib.read_plan(planrun.build_iteration4_shaped(tmp_path / "run"), ID)
    assert (len(plan["features"]), len(plan["tasks"]), len(plan["stories"])) == (
        5,
        12,
        129,
    )


def test_the_planning_skills_other_feature_is_a_feature_named_other(tmp_path):
    run = planrun.build_planning_run(tmp_path / "run")
    path = run / "plan" / "map.json"
    text = path.read_text(encoding="utf-8").replace('"beta"', '"other"')
    path.write_text(
        text, encoding="utf-8"
    )  # the planning skill puts work that fits no feature there
    plan = plan_lib.read_plan(run, ID)
    assert {f["id"]: f["name"] for f in plan["features"]}["other"] == "Other"


def test_a_plan_of_another_iteration_or_no_folder_is_refused(tmp_path):
    with pytest.raises(plan_lib.PlanError, match="iteration id"):
        plan_lib.read_plan(planrun.build_planning_run(tmp_path / "run"), "another-id")
    with pytest.raises(plan_lib.PlanError, match="does not exist"):
        plan_lib.read_plan(tmp_path / "no-such-run", ID)


def test_the_previous_stories_come_from_a_handoff_folder_or_from_an_earlier_plan(
    tmp_path,
):
    found = plan_lib.read_handoff(FIXTURES / "handoff" / "iteration-4")
    assert (
        found["stories"][0]["ref"] == "sample-org/web#1"
        and found["stories"][0]["owner"] == "Rhea"
    )
    plan = plan_lib.read_plan(planrun.build_planning_run(tmp_path / "run"), ID)
    earlier = plan_lib.previous_from_plan(plan)
    assert [s["owner"] for s in earlier["stories"]] == ["Ceri", "Ceri", "Rhea", "Rhea"]
    with pytest.raises(plan_lib.PlanError):
        plan_lib.read_handoff(tmp_path / "no-such-folder")
