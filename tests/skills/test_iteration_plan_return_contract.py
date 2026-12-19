# ruff: noqa: F811
"""The result block of the iteration planning skill: one root key, exactly nine keys, printed last and once.

The fixtures hold one block for each outcome (complete, partial, stopped). The real `status` verb is run on a run made by a real
`intake` (a fake `gh`, as in tests/skills/iteration_plan/test_intake.py): its block passes the same check.
"""

from __future__ import annotations

import json
import re
import sys
from pathlib import Path

import pytest
import yaml

REPO_ROOT = Path(__file__).resolve().parents[2]
SKILL = REPO_ROOT / "src" / "superclaude" / "skills" / "sc-iteration-plan-protocol"
sys.path.insert(0, str(SKILL / "scripts"))
import iterplan  # noqa: E402
from lib import closeout, state, tables  # noqa: E402

from .iteration_plan.test_intake import intake, runs, world  # noqa: E402,F401

FIXTURES = Path(__file__).resolve().parent / "fixtures" / "iteration_plan_return"
ROOT_KEY = "iteration_plan_return"
KEYS = "run wave outcome plan board published escalations stop next".split()
BOARD = ["written", "unchanged", "closed", "restricted", "mismatches"]
FENCE = re.compile(r"```yaml\n(.*?)```", re.DOTALL)
NAMES_AN_AGENT = re.compile(
    r"\b(claude|sonnet|opus|haiku|iterplan-worker|agent|model)\b", re.I
)


def check_block(text: str) -> dict:
    """Parse the one yaml block, which must come last; check the nine keys and what each may hold."""
    blocks = FENCE.findall(text)
    assert len(blocks) == 1 and text.rstrip().endswith("```"), "one block, last"
    data = yaml.safe_load(blocks[0])
    assert list(data) == [ROOT_KEY], "the block needs the single root key"
    body = data[ROOT_KEY]
    assert list(body) == KEYS, f"keys must be exactly {KEYS}, got {list(body)}"
    assert body["outcome"] in {"complete", "partial", "stopped"}
    assert body["run"] is None or (isinstance(body["run"], str) and body["run"])
    assert body["wave"] is None or (
        isinstance(body["wave"], int) and 0 <= body["wave"] <= 13
    )
    assert body["plan"] is None or re.fullmatch(r"[0-9a-f]{12}", body["plan"]), (
        "12 hex or null"
    )
    assert list(body["board"]) == BOARD and all(
        isinstance(v, int) and v >= 0 for v in body["board"].values()
    )
    assert body["published"] is None, "this skill has no publish wave"
    assert all(isinstance(e, str) and ": " in e for e in body["escalations"])
    assert (body["outcome"] == "stopped") == (body["stop"] is not None)
    if body["stop"] is not None:
        assert body["stop"].startswith("E-ITER-")
    if body["outcome"] == "partial":
        assert body["escalations"] and body["next"], (
            "a partial outcome has escalations and a next action"
        )
    if body["outcome"] == "complete":
        assert body["escalations"] == [] and body["next"].startswith("/sc:"), (
            "complete names the ClickUp call"
        )
    assert not NAMES_AN_AGENT.search(blocks[0]), (
        "the block never names an agent or a model"
    )
    assert not re.search(f"[{chr(0x2013)}{chr(0x2014)}]", blocks[0]), (
        "no dash wider than a hyphen"
    )
    return body


def fixture(name: str) -> str:
    return (FIXTURES / f"{name}.md").read_text(encoding="utf-8")


@pytest.mark.parametrize(
    "name,outcome",
    [("normal", "complete"), ("partial", "partial"), ("early_stop", "stopped")],
)
def test_each_fixture_is_a_block_of_nine_keys_in_order(name, outcome):
    assert check_block(fixture(name))["outcome"] == outcome


# ---------------------------------------------------------------- the real verb on a run made by a real intake
def status(capsys, run_dir, *extra):
    code = iterplan.main(["status", "--run", str(run_dir), *extra])
    return code, capsys.readouterr().out


def made_run(world, tmp_path, capsys, edit=None):  # noqa: F811
    code, line, _ = intake(capsys, tmp_path, edit=edit)
    assert code == 0, line
    return state.open_run(runs(tmp_path)[0])


def log_apply(run, outcomes):
    kinds = ["board-add"] * len(outcomes)
    tables.write(
        run.p("apply-log.tsv"),
        [
            {
                "action id": f"a-{i}",
                "kind": k,
                "story key": "WEB-12",
                "desired": "x",
                "outcome": o,
                "read back": "x",
                "detail": "",
            }
            for i, (k, o) in enumerate(zip(kinds, outcomes))
        ],
    )


def test_a_partial_outcome_a_fresh_run_waits_on_its_next_wave_and_the_block_is_last_and_once(
    world, tmp_path, capsys
):
    run = made_run(world, tmp_path, capsys)
    code, out = status(capsys, run.path)
    assert (
        code == 0
        and out.count("iteration_plan_return:") == 1
        and out.rstrip().endswith("```")
    )
    lines = out.splitlines()
    assert (
        lines[0].startswith("ITERPLAN status ok ")
        and sum(ln.startswith("ITERPLAN ") for ln in lines) == 1
    )
    assert "resume=1" in lines[0]
    body = check_block(out[out.index("```yaml") :])
    assert (body["run"], body["outcome"], body["wave"], body["plan"]) == (
        run.id,
        "partial",
        0,
        None,
    )
    assert body["escalations"][0].startswith("wave 1 has not ended")


def test_a_stopped_outcome_a_stop_named_on_the_command_line_prints_its_block_with_or_without_a_run(
    world, tmp_path, capsys
):
    assert iterplan.main(["status", "--stop", "E-ITER-CONFIG-MISSING"]) == 0
    out = capsys.readouterr().out
    body = check_block(out[out.index("```yaml") :])
    assert (body["run"], body["outcome"], body["stop"]) == (
        None,
        "stopped",
        "E-ITER-CONFIG-MISSING",
    )
    run = made_run(world, tmp_path, capsys)
    out = status(capsys, run.path, "--stop", "E-ITER-GH-AUTH")[1]
    body = check_block(out[out.index("```yaml") :])
    assert body["stop"] == "E-ITER-GH-AUTH" and body["run"] == run.id


def test_a_complete_outcome_a_verified_board_write_closes_the_run_and_next_names_the_clickup_call(
    world, tmp_path, capsys
):
    run = made_run(world, tmp_path, capsys)
    for wave in (w for w in state.WAVES if 0 < w < 13):
        state.end_wave(run, wave)
    log_apply(run, ["written", "written", "already-correct", "left-alone"])
    iteration = json.loads(run.p("facts.json").read_text(encoding="utf-8"))[
        "iteration"
    ]["id"]
    code, out = status(capsys, run.path, "--final")
    body = check_block(out[out.index("```yaml") :])
    assert code == 0 and "outcome: complete" in out
    assert (
        body["next"]
        == f"/sc:iteration-clickup --plan-run {run.path} --iteration {iteration}"
    )
    assert (
        body["wave"] == 13
        and body["board"]["written"] == 2
        and body["board"]["unchanged"] == 1
    )
    assert (
        run.p("record.md").read_text(encoding="utf-8").split("\n", 1)[0]
        == "Status: complete"
    )
    assert (
        state.ended(run, 13)
        and check_block(run.p("result.md").read_text(encoding="utf-8")) == body
    )
    assert status(capsys, run.path, "--final")[0] == 0  # closing twice changes nothing


def test_final_closes_a_run_that_is_not_done_as_partial(world, tmp_path, capsys):
    run = made_run(world, tmp_path, capsys)
    code, out = status(capsys, run.path, "--final")
    assert (
        code == 0 and check_block(out[out.index("```yaml") :])["outcome"] == "partial"
    )
    assert (
        run.p("record.md").read_text(encoding="utf-8").split("\n", 1)[0]
        == "Status: complete"
    )


def test_the_plan_is_the_12_hex_plan_code_once_a_map_exists_and_null_before(
    world, tmp_path, capsys
):
    run = made_run(world, tmp_path, capsys)
    assert check_block(status(capsys, run.path)[1])["plan"] is None
    run.p("plan").mkdir(exist_ok=True)
    run.p("plan", "map.json").write_text('{"stories": {}}', encoding="utf-8")
    assert check_block(status(capsys, run.path)[1])["plan"] == state.plan_code(run)


def test_a_usage_stop_and_a_wait_print_no_block(world, tmp_path, capsys):
    for argv in (["status"], ["status", "--bogus"], ["status", "--final"]):
        code = iterplan.main(argv)
        out = capsys.readouterr().out
        assert code == 2 and "```" not in out, argv
    code = iterplan.main(["status", "--stop", "E-ITER-REVIEW-BLOCKING"])
    out = capsys.readouterr().out.rstrip().splitlines()
    assert (
        code == 5
        and out[0].startswith("ITERPLAN status wait ")
        and out[-1].startswith("DECISION NEEDED:")
    )
    assert closeout.WAIT_CODES == ("E-ITER-REVIEW-BLOCKING",) and closeout.prints_block(
        "E-ITER-GH-AUTH"
    )


def test_the_board_counts_only_written_unchanged_closed_restricted_and_mismatches_and_no_left_alone_row(
    world, tmp_path, capsys
):
    run = made_run(world, tmp_path, capsys)
    log_apply(
        run,
        ["written"] * 3
        + ["already-correct"] * 2
        + ["skipped-closed", "restricted", "failed", "failed"]
        + ["left-alone"] * 4,
    )
    body = check_block(status(capsys, run.path)[1])
    assert body["board"] == {
        "written": 3,
        "unchanged": 2,
        "closed": 1,
        "restricted": 1,
        "mismatches": 2,
    }


def test_the_block_template_is_a_class_b_template_with_only_its_markers():
    text = (SKILL / "templates" / "build" / "result.md").read_text(encoding="utf-8")
    assert sorted(re.findall(r"\{\{([A-Z]+)\}\}", text)) == sorted(
        k.upper() for k in KEYS
    )
    assert "@@" not in text and "RF_PLACEHOLDER" not in text
