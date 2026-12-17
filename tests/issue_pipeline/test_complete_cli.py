"""Task 14: the coordinator-only ``issue-pipeline complete`` verb."""

from __future__ import annotations

from pathlib import Path

import pytest
from click.testing import CliRunner

from superclaude.cli.issue_pipeline import cli as cli_mod
from superclaude.cli.issue_pipeline import complete
from superclaude.cli.issue_pipeline.cli import issue_pipeline_group
from tests.issue_pipeline.test_complete import (
    CANARY,
    ISSUE,
    PROJECT,
    REPO,
    RUN,
    World,
    adv_world,
    node,
    writes,
)


def invoke(world: World, monkeypatch, *extra: str, **over: str):
    monkeypatch.setattr(cli_mod, "_make_runner", lambda: world)
    args = {
        "--repo": REPO,
        "--issue": str(ISSUE),
        "--project-id": PROJECT,
        "--run": str(RUN),
        "--outcome": "succeeded",
    }
    args.update(over)
    argv = ["complete", *(x for kv in args.items() for x in kv), *extra]
    return CliRunner().invoke(issue_pipeline_group, argv)


def test_a_succeeded_call_prints_the_closed_success_word(monkeypatch) -> None:
    world = World(node(status="Plan"))
    result = invoke(world, monkeypatch)
    assert result.exit_code == 0 and result.output == "completed\n"
    assert len(world.posts) == 1 and len(world.mutations) == 1


def test_a_failed_outcome_prints_commented_and_moves_nothing(monkeypatch) -> None:
    world = World(node(status="Plan"))
    result = invoke(world, monkeypatch, **{"--outcome": "failed"})
    assert result.exit_code == 0 and result.output == "commented\n"
    assert world.mutations == []


def test_a_person_moved_status_exits_zero_with_its_word(monkeypatch) -> None:
    result = invoke(World(node(status="Done")), monkeypatch)
    assert result.exit_code == 0 and result.output == "status_moved_by_person\n"


@pytest.mark.parametrize(
    "over,word",
    [
        ({"--outcome": "done"}, "refused:bad_outcome"),
        ({"--issue": "0"}, "refused:bad_issue"),
        ({"--project-id": "PVT_x y"}, "refused:bad_project_id"),
        ({"--repo": "SuperClaude-Org"}, "refused:bad_repo"),
        ({"--run": "0"}, "refused:bad_run"),
    ],
)
def test_a_refused_call_prints_a_refused_word_and_exits_one(
    monkeypatch, over: dict, word: str
) -> None:
    world = World()
    result = invoke(world, monkeypatch, **over)
    assert result.exit_code == 1 and result.output == f"{word}\n"
    assert world.argvs == []


def test_a_project_the_issue_is_not_on_is_refused_with_exit_one(monkeypatch) -> None:
    world = World(node("PVTI_other", "PVT_other", "Plan"))
    result = invoke(world, monkeypatch)
    assert result.exit_code == 1 and result.output == "refused:project_missing\n"
    assert world.posts == [] and world.mutations == []


def test_a_failed_move_prints_a_failed_word_and_exits_one(monkeypatch) -> None:
    world = World(node(status="Plan"))
    world.fail_move = True
    result = invoke(world, monkeypatch)
    assert result.exit_code == 1 and result.output == "failed:status_move\n"
    assert len(world.posts) == 1  # the comment stays


def test_the_project_id_and_run_id_are_passed_through(monkeypatch) -> None:
    world = World(node("PVTI_a", "PVT_other", "Plan"), node("PVTI_b", PROJECT, "Plan"))
    result = invoke(world, monkeypatch, **{"--run": "777"})
    assert result.exit_code == 0
    assert f"projectId={PROJECT}" in world.mutations[0]
    assert "itemId=PVTI_b" in world.mutations[0]
    assert complete.result_marker(ISSUE, 777) in world.posts[0]
    assert f"issues/{ISSUE}/comments" in " ".join(
        a for argv in world.argvs for a in argv if "POST" in argv
    )


def test_the_summary_file_is_read_and_no_issue_text_reaches_the_output(
    monkeypatch, tmp_path: Path
) -> None:
    summary = tmp_path / "result.md"
    summary.write_text("outcome: succeeded\nartifacts: a.md\npull_request: none\n")
    world = World(node(status="Plan"))
    world.other_comment("someone", f"{CANARY} a hostile comment")
    result = invoke(world, monkeypatch, "--summary", str(summary))
    assert result.exit_code == 0 and CANARY not in result.output
    assert "Artifacts: a.md" in world.posts[0]
    bad = tmp_path / "bad.md"
    bad.write_text(f"outcome: failed\nartifacts: {CANARY} x\npull_request: none\n")
    result = invoke(World(), monkeypatch, "--summary", str(bad))
    assert result.output == "refused:bad_summary\n" and CANARY not in result.output


def test_the_stage_option_keys_the_comment_and_two_stages_post_two(monkeypatch) -> None:
    world = World(node(status="Plan"))
    first = invoke(world, monkeypatch, "--stage", "plan")
    second = invoke(world, monkeypatch, "--stage", "implement")
    again = invoke(world, monkeypatch, "--stage", "plan")
    assert [first.output, second.output, again.output] == ["completed\n"] * 3
    assert len(world.posts) == 2
    assert complete.result_marker(ISSUE, RUN, "plan") in world.posts[0]
    assert complete.result_marker(ISSUE, RUN, "implement") in world.posts[1]


def test_a_bad_stage_prints_its_refused_word_and_exits_one(monkeypatch) -> None:
    world = World()
    result = invoke(world, monkeypatch, "--stage", "bogus")
    assert result.exit_code == 1 and result.output == "refused:bad_stage\n"
    assert world.argvs == []


def test_a_call_without_stage_keeps_the_plain_marker(monkeypatch) -> None:
    world = World(node(status="Plan"))
    assert invoke(world, monkeypatch).exit_code == 0
    assert complete.result_marker(ISSUE, RUN) in world.posts[0]
    assert "stage=" not in world.posts[0]


@pytest.mark.parametrize("status", ["Ready", "In progress"])
def test_began_at_ready_completes_a_ready_claim__i1057(monkeypatch, status) -> None:
    world = World(node(status=status))
    result = invoke(world, monkeypatch, "--began-at", "ready")
    assert result.exit_code == 0 and result.output == "completed\n"
    assert len(world.mutations) == 1
    # without the flag the same Status is a person's move and nothing moves
    other = World(node(status=status))
    plain = invoke(other, monkeypatch)
    assert plain.exit_code == 0 and plain.output == "status_moved_by_person\n"
    assert other.mutations == []


def test_a_bad_began_at_prints_its_refused_word_and_exits_one__i1057(
    monkeypatch,
) -> None:
    world = World()
    result = invoke(world, monkeypatch, "--began-at", "plan")
    assert result.exit_code == 1 and result.output == "refused:bad_began_at\n"
    assert world.argvs == []


def test_every_printed_word_is_a_closed_word(monkeypatch) -> None:
    for status in ("Plan", "Done"):
        out = invoke(World(node(status=status)), monkeypatch).output.strip()
        assert out in complete.RESULT_WORDS
    assert (
        invoke(World(), monkeypatch, **{"--outcome": "x"}).output.strip()
        in complete.RESULT_WORDS
    )


def test_the_verb_is_listed_in_the_group_help() -> None:
    result = CliRunner().invoke(issue_pipeline_group, ["--help"])
    assert "complete" in result.output
    help_text = CliRunner().invoke(issue_pipeline_group, ["complete", "--help"]).output
    assert "coordinator only" in help_text
    assert "--stage" in help_text


# --- advance (Task 11) ---------------------------------------------------------


def invoke_advance(world: World, monkeypatch, **over: str):
    monkeypatch.setattr(cli_mod, "_make_runner", lambda: world)
    args = {
        "--repo": REPO,
        "--issue": str(ISSUE),
        "--project-id": PROJECT,
        "--from": "Plan",
        "--to": "Implement",
    }
    args.update(over)
    argv = ["advance", *(x for kv in args.items() for x in kv)]
    return CliRunner().invoke(issue_pipeline_group, argv)


def test_advance_to_implement_posts_one_comment_then_one_mutation(monkeypatch) -> None:
    world = adv_world("Plan")
    result = invoke_advance(world, monkeypatch)
    assert result.exit_code == 0 and result.output == "advanced\n"
    assert writes(world) == ["post", "mutation"]


def test_advance_spec_to_plan_posts_no_comment(monkeypatch) -> None:
    world = adv_world("Spec")
    result = invoke_advance(world, monkeypatch, **{"--from": "Spec", "--to": "Plan"})
    assert result.exit_code == 0 and result.output == "advanced\n"
    assert writes(world) == ["mutation"]


def test_advance_refusals_exit_one_and_a_person_move_exits_zero(monkeypatch) -> None:
    world = adv_world("Plan")
    result = invoke_advance(world, monkeypatch, **{"--from": "Plan", "--to": "Spec"})
    assert result.exit_code == 1 and result.output == "refused:bad_transition\n"
    assert world.argvs == []
    moved = invoke_advance(adv_world("Done"), monkeypatch)
    assert moved.exit_code == 0 and moved.output == "status_moved_by_person\n"
    failing = adv_world("Plan")
    failing.fail_post = True
    result = invoke_advance(failing, monkeypatch)
    assert result.exit_code == 1 and result.output == "failed:advance_marker\n"


def test_advance_echoes_no_issue_text(monkeypatch) -> None:
    world = adv_world("Plan")
    world.other_comment("someone", f"{CANARY} hostile")
    result = invoke_advance(world, monkeypatch)
    assert CANARY not in result.output
    assert result.output.strip() in complete.RESULT_WORDS


def test_advance_is_listed_in_the_group_help() -> None:
    assert "advance" in CliRunner().invoke(issue_pipeline_group, ["--help"]).output
    help_text = CliRunner().invoke(issue_pipeline_group, ["advance", "--help"]).output
    assert "--from" in help_text and "--to" in help_text
