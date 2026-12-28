"""Reading the planning run and the previous iteration's stories."""

import json
import subprocess
import sys

import pytest

from . import planrun
from .loader import FIXTURES, REPO, load_lib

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


# A subprocess, because the planning skill has a package named ``lib`` too.
_BUILD = """
import sys
sys.path.insert(0, "src/superclaude/skills/sc-iteration-plan-protocol/scripts")
from lib import handoffs
from tests.skills.iteration_plan.test_map import clean_map
inp, data, _plan, _overviews = clean_map()
print(handoffs.build(inp, data, "run-1")["handoff/stories.json"])
"""


def test_the_story_list_the_planning_skill_builds_today_is_read_whole(tmp_path):
    made = subprocess.run(
        [sys.executable, "-c", _BUILD],
        cwd=REPO,
        capture_output=True,
        text=True,
        check=True,
    ).stdout
    (tmp_path / "stories.json").write_text(made, encoding="utf-8")
    rows = json.loads(made)
    found = plan_lib.read_handoff(tmp_path)
    assert rows and found["warnings"] == []
    assert [(s["repo"], s["number"], s["owner"]) for s in found["stories"]] == [
        (r["repo"], r["number"], r["owner"]) for r in rows
    ]
    first = found["stories"][0]
    assert first["title"] == ""
    assert first["url"] == f"https://github.com/{first['ref'].replace('#', '/issues/')}"


def test_a_row_with_no_number_or_repository_is_still_a_warning(tmp_path):
    rows = [{"key": "web-1", "repo": "sample-org/web"}, {"number": 2}]
    (tmp_path / "stories.json").write_text(json.dumps(rows), encoding="utf-8")
    found = plan_lib.read_handoff(tmp_path)
    assert found["stories"] == [] and len(found["warnings"]) == 2


@pytest.mark.parametrize("title", ["x" * 200, "x" * 108 + " tail", "word " * 40])
def test_a_cut_title_never_passes_the_limit(title):
    cut = plan_lib.clean_title(title)
    assert len(cut) <= plan_lib.TITLE_LIMIT and cut.endswith("...")
    if " " not in title:
        assert len(cut) == plan_lib.TITLE_LIMIT
