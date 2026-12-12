# ruff: noqa: F811
"""The result block of the iteration planning skill (design section 12, REQ 12.4): one root key, exactly nine keys, printed last and once.

Every check is a function of a text, so each negative test breaks one thing in a copy and asserts that the same check raises. The real `status`
verb is run on a run made by a real `intake` (a fake `gh`, as in tests/skills/iteration_plan/test_intake.py): its block passes the same check.
"""

from __future__ import annotations

import re
import sys
from pathlib import Path

import pytest
import yaml

REPO_ROOT = Path(__file__).resolve().parents[2]
SKILL = REPO_ROOT / "src" / "superclaude" / "skills" / "sc-iteration-plan-protocol"
sys.path.insert(0, str(SKILL / "scripts"))
import iterplan  # noqa: E402
from lib import closeout, state  # noqa: E402

from .iteration_plan.test_intake import engine, intake, runs, world  # noqa: E402,F401

FIXTURES = Path(__file__).resolve().parent / "fixtures" / "iteration_plan_return"
ROOT_KEY = "iteration_plan_return"
KEYS = [
    "run",
    "wave",
    "outcome",
    "plan",
    "board",
    "published",
    "escalations",
    "stop",
    "next",
]
BOARD = ["written", "unchanged", "closed", "restricted", "mismatches"]
OUTCOMES = {"complete", "partial", "stopped"}
FENCE = re.compile(r"```yaml\n(.*?)```", re.DOTALL)
NAMES_AN_AGENT = re.compile(
    r"\b(claude|sonnet|opus|haiku|iterplan-worker|agent|model)\b", re.I
)


def check_block(text: str, *, last: bool = True) -> dict:
    """Parse the last yaml block; with last=True nothing but whitespace may follow it and it must be the only one."""
    blocks = FENCE.findall(text)
    assert blocks, "no yaml block"
    if last:
        assert len(blocks) == 1, "more than one yaml block"
        assert text.rstrip().endswith("```"), "text after the block"
    data = yaml.safe_load(blocks[-1])
    assert list(data) == [ROOT_KEY], "the block needs the single root key"
    body = data[ROOT_KEY]
    assert list(body) == KEYS, f"keys must be exactly {KEYS}, got {list(body)}"
    assert body["outcome"] in OUTCOMES, "outcome is not complete, partial or stopped"
    assert body["run"] is None or (isinstance(body["run"], str) and body["run"])
    if body["run"] is None:
        assert body["outcome"] == "stopped" and body["wave"] is None, (
            "only a stop may precede the run"
        )
    assert body["wave"] is None or (
        isinstance(body["wave"], int)
        and not isinstance(body["wave"], bool)
        and 0 <= body["wave"] <= 13
    )
    assert body["plan"] is None or (
        isinstance(body["plan"], str) and re.fullmatch(r"[0-9a-f]{12}", body["plan"])
    ), "plan is the 12 hex plan code or null"
    assert isinstance(body["board"], dict) and list(body["board"]) == BOARD
    assert all(
        isinstance(v, int) and not isinstance(v, bool) and v >= 0
        for v in body["board"].values()
    )
    assert body["published"] is None or (
        isinstance(body["published"], str) and body["published"]
    )
    assert isinstance(body["escalations"], list) and all(
        isinstance(e, str) and ": " in e for e in body["escalations"]
    ), "an escalation is `<item>: <one sentence>`"
    assert body["stop"] is None or (
        isinstance(body["stop"], str) and body["stop"].startswith("E-ITER-")
    )
    assert (body["outcome"] == "stopped") == (body["stop"] is not None), (
        "stop holds a code exactly when the outcome is stopped"
    )
    if body["outcome"] == "partial":
        assert body["escalations"] and isinstance(body["next"], str) and body["next"], (
            "a partial outcome has escalations and a next action"
        )
    if body["outcome"] == "complete":
        assert body["escalations"] == [] and body["next"] is None
    assert body["next"] is None or isinstance(body["next"], str)
    assert not NAMES_AN_AGENT.search(blocks[-1]), (
        "the block never names an agent or a model"
    )
    assert not re.search(f"[{chr(0x2013)}{chr(0x2014)}]", blocks[-1]), (
        "no dash wider than a hyphen"
    )
    return body


def fixture(name: str) -> str:
    return (FIXTURES / f"{name}.md").read_text(encoding="utf-8")


# ---------------------------------------------------------------- the fixtures
@pytest.mark.parametrize(
    "name,outcome",
    [("normal", "complete"), ("partial", "partial"), ("early_stop", "stopped")],
)
def test_each_fixture_is_a_block_of_nine_keys_in_order(name, outcome):
    assert check_block(fixture(name))["outcome"] == outcome


def test_the_partial_fixture_names_the_three_unbuilt_waves_and_the_early_stop_has_no_run():
    body = check_block(fixture("partial"))
    assert [e.split(":")[0] for e in body["escalations"]] == [
        "wave 8 is not built",
        "wave 11 is not built",
        "wave 12 is not built",
    ]
    stop = check_block(fixture("early_stop"))
    assert (
        stop["run"] is None
        and stop["wave"] is None
        and stop["plan"] is None
        and stop["stop"] == "E-ITER-CONFIG-MISSING"
    )


@pytest.mark.parametrize(
    "name,change,why",
    [
        ("normal", lambda t: t.replace("  wave: 13\n", ""), "keys must be exactly"),
        (
            "normal",
            lambda t: t.replace(
                "  outcome: complete\n", "  outcome: complete\n  extra: 1\n"
            ),
            "keys must be exactly",
        ),
        (
            "normal",
            lambda t: t.replace(
                "wave: 13\n  outcome: complete\n  plan:",
                "outcome: complete\n  wave: 13\n  plan:",
            ),
            "keys must be exactly",
        ),
        (
            "normal",
            lambda t: t.replace("iteration_plan_return", "other_return"),
            "single root key",
        ),
        (
            "normal",
            lambda t: t.replace("outcome: complete", "outcome: done"),
            "outcome is not",
        ),
        ("normal", lambda t: t.replace('"0a1b2c3d4e5f"', '"0a1b2c"'), "12 hex"),
        ("normal", lambda t: t.replace("mismatches: 0", "mismatches: -1"), ""),
        ("normal", lambda t: t.replace("written: 14, ", ""), ""),
        (
            "normal",
            lambda t: t.rstrip() + "\n\nAnd a closing remark.\n",
            "text after the block",
        ),
        (
            "normal",
            lambda t: t + "\n" + FENCE.findall(t)[0].join(["```yaml\n", "```\n"]),
            "more than one yaml block",
        ),
        (
            "partial",
            lambda t: t.replace("stop: null", 'stop: "E-ITER-CONFIG-INVALID"'),
            "exactly when the outcome is stopped",
        ),
        (
            "partial",
            lambda t: t.replace(
                'next: "install a later increment of the skill, then resume this run"',
                "next: null",
            ),
            "has escalations and a next action",
        ),
        (
            "partial",
            lambda t: t.replace('escalations: ["wave 8', 'escalations: ["", "wave 8'),
            "<item>",
        ),
        (
            "partial",
            lambda t: t.replace("this run.", "this run, agent sonnet.", 1),
            "never names an agent or a model",
        ),
        (
            "partial",
            lambda t: t.replace("is not built:", f"is not built {chr(0x2014)}", 1),
            "",
        ),
        ("early_stop", lambda t: t.replace("outcome: stopped", "outcome: partial"), ""),
        (
            "early_stop",
            lambda t: t.replace('stop: "E-ITER-CONFIG-MISSING"', "stop: null"),
            "",
        ),
    ],
)
def test_a_broken_copy_of_a_fixture_fails_the_same_check(name, change, why):
    broken = change(fixture(name))
    assert broken != fixture(name)
    with pytest.raises((AssertionError, KeyError, yaml.YAMLError)) as err:
        check_block(broken)
    assert why in str(err.value)


# ---------------------------------------------------------------- the real verb on a run made by a real intake
def status(capsys, run_dir, *extra):
    code = iterplan.main(["status", "--run", str(run_dir), "--session", "s1", *extra])
    return code, capsys.readouterr().out


def made_run(world, engine, tmp_path, capsys, edit=None):  # noqa: F811
    code, line, _ = intake(capsys, tmp_path, edit=edit)
    assert code == 0, line
    return state.open_run(runs(tmp_path)[0])


def test_status_of_an_i1_run_is_partial_with_the_three_unbuilt_waves_and_the_block_is_last_and_once(
    world, engine, tmp_path, capsys
):  # noqa: F811
    run = made_run(world, engine, tmp_path, capsys)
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
    body = check_block(out[out.index("```yaml") :])
    assert (
        body["run"] == run.id
        and body["outcome"] == "partial"
        and body["stop"] is None
        and body["wave"] == 0
        and body["plan"] is None
    )
    unbuilt = [
        e for e in body["escalations"] if re.match(r"wave (8|11|12) is not built", e)
    ]
    assert [e.split(":")[0] for e in unbuilt] == [
        "wave 8 is not built",
        "wave 11 is not built",
        "wave 12 is not built",
    ]
    assert (
        body["escalations"][0].startswith("wave 1 has not ended")
        and body["board"] == dict.fromkeys(BOARD, 0)
        and body["published"] is None
    )


def test_the_plan_is_the_12_hex_plan_code_once_a_map_exists_and_null_before(
    world, engine, tmp_path, capsys
):  # noqa: F811
    run = made_run(world, engine, tmp_path, capsys)
    assert check_block(status(capsys, run.path)[1])["plan"] is None
    run.p("plan").mkdir(exist_ok=True)
    run.p("plan", "map.json").write_text('{"stories": {}}', encoding="utf-8")
    body = check_block(status(capsys, run.path)[1])
    assert body["plan"] == state.plan_code(run) and re.fullmatch(
        r"[0-9a-f]{12}", body["plan"]
    )


def test_a_stopped_run_prints_its_code(world, engine, tmp_path, capsys):  # noqa: F811
    run = made_run(world, engine, tmp_path, capsys)
    st = state.load_state(run)
    st["stopped"] = {
        "code": "E-ITER-OVERWRITE-REFUSED",
        "reason": "installed file changed during a worker wave: x",
    }
    state.save_state(run, st)
    code, out = status(capsys, run.path)
    body = check_block(out[out.index("```yaml") :])
    assert (
        code == 0
        and body["outcome"] == "stopped"
        and body["stop"] == "E-ITER-OVERWRITE-REFUSED"
        and body["escalations"] == []
        and "reinstall" in body["next"]
    )


def test_a_stop_named_on_the_command_line_prints_its_block_with_or_without_a_run(
    world, engine, tmp_path, capsys
):  # noqa: F811
    code = iterplan.main(["status", "--stop", "E-ITER-CONFIG-MISSING"])
    out = capsys.readouterr().out
    body = check_block(out[out.index("```yaml") :])
    assert (
        code == 0
        and body["run"] is None
        and body["outcome"] == "stopped"
        and body["stop"] == "E-ITER-CONFIG-MISSING"
    )
    run = made_run(world, engine, tmp_path, capsys)
    code, out = status(capsys, run.path, "--stop", "E-ITER-GH-AUTH")
    assert (
        check_block(out[out.index("```yaml") :])["stop"] == "E-ITER-GH-AUTH"
        and check_block(out[out.index("```yaml") :])["run"] == run.id
    )


def test_a_usage_stop_and_a_session_that_is_not_a_person_print_no_block(
    world, engine, tmp_path, capsys
):  # noqa: F811
    for argv in (
        ["status"],
        ["status", "--bogus"],
        ["status", "--final"],
        ["status", "--stop", "E-ITER-NOT-A-PERSON-SESSION"],
        ["status", "--run", "/nowhere/at/all", "--stop", "E-ITER-NOT-A-PERSON-SESSION"],
    ):
        code = iterplan.main(argv)
        out = capsys.readouterr().out
        assert code == 2 and "iteration_plan_return" not in out and "```" not in out, (
            argv
        )
    assert (
        closeout.prints_block("E-ITER-CONFIG-MISSING")
        and not closeout.prints_block("E-ITER-USAGE")
        and not closeout.prints_block("E-ITER-NOT-A-PERSON-SESSION")
    )


@pytest.mark.parametrize("code_word", ["E-ITER-REVIEW-CAP", "E-ITER-ROLE-UNRESOLVED"])
def test_a_wait_prints_no_block_and_ends_with_one_decision_needed_line(
    code_word, world, engine, tmp_path, capsys
):  # noqa: F811
    run = made_run(world, engine, tmp_path, capsys)
    for argv in (
        ["status", "--stop", code_word],
        ["status", "--run", str(run.path), "--stop", code_word, "--session", "s1"],
    ):
        code = iterplan.main(argv)
        out = capsys.readouterr().out
        lines = out.rstrip().splitlines()
        assert code == 5 and "iteration_plan_return" not in out and "```" not in out, (
            argv
        )
        assert (
            lines[0].startswith("ITERPLAN status wait ")
            and lines[-1].startswith("DECISION NEEDED:")
            and code_word in lines[-1]
        )
        assert sum(ln.startswith("DECISION NEEDED:") for ln in lines) == 1
    assert closeout.WAIT_CODES == (
        "E-ITER-ROLE-UNRESOLVED",
        "E-ITER-REVIEW-CAP",
    ) and not closeout.prints_block("E-ITER-REVIEW-CAP")
    assert closeout.prints_block(
        "E-ITER-GH-AUTH"
    )  # a stop that is not a wait still prints its block


def test_final_closes_the_run_writes_the_result_and_prints_the_block_last(
    world, engine, tmp_path, capsys
):  # noqa: F811
    run = made_run(world, engine, tmp_path, capsys)
    code, out = status(capsys, run.path, "--final")
    assert (
        code == 0
        and out.rstrip().endswith("```")
        and out.count("iteration_plan_return:") == 1
    )
    body = check_block(out[out.index("```yaml") :])
    assert body["outcome"] == "partial"
    record = run.p("record.md").read_text(encoding="utf-8")
    assert (
        record.split("\n", 1)[0] == "Status: complete"
        and record.count("ClickUp: not called (not built in this version)") == 1
    )
    assert not run.p("run.lock").exists() and state.ENDS[13](run)
    assert check_block(run.p("result.md").read_text(encoding="utf-8")) == body
    code, again = status(capsys, run.path, "--final")  # closing twice changes nothing
    assert code == 0 and check_block(again[again.index("```yaml") :]) == body
    assert (
        run.p("record.md").read_text(encoding="utf-8").count("ClickUp: not called") == 1
    )


@pytest.mark.parametrize(
    "name,edit",
    [
        ("none", lambda raw: raw.update(clickup_skill="none")),
        (
            "an uninstalled skill",
            lambda raw: raw.update(clickup_skill="iteration-clickup-never-installed"),
        ),
        ("the default", lambda raw: None),
    ],
)
def test_clickup_skill_none_uninstalled_or_default_leaves_one_not_called_line_and_the_same_outcome(
    name, edit, world, engine, tmp_path, capsys
):  # noqa: F811
    run = made_run(world, engine, tmp_path, capsys, edit=edit)
    before = check_block(status(capsys, run.path)[1])
    code, out = status(capsys, run.path, "--final")
    assert code == 0
    body = check_block(out[out.index("```yaml") :])
    lines = [
        ln
        for ln in run.p("record.md").read_text(encoding="utf-8").split("\n")
        if ln.startswith("ClickUp:")
    ]
    assert len(lines) == 1 and lines[0].startswith("ClickUp: not called")
    assert (
        body["outcome"] == before["outcome"] == "partial"
        and body["escalations"] == before["escalations"]
    )


def test_the_board_counts_only_written_unchanged_closed_restricted_and_mismatches_and_no_left_alone_row(
    world, engine, tmp_path, capsys
):  # noqa: F811
    run = made_run(world, engine, tmp_path, capsys)
    rows = (
        ["verified"] * 3
        + ["already-correct"] * 2
        + ["skipped-closed", "restricted", "drift", "failed"]
        + ["left-alone"] * 4
        + ["intent"]
    )
    run.p("apply-journal.tsv").write_text(
        "action id\tstate\tnote\n"
        + "".join(f"a-{i}\t{s}\tn\n" for i, s in enumerate(rows)),
        encoding="utf-8",
    )
    body = check_block(status(capsys, run.path)[1])
    assert body["board"] == {
        "written": 3,
        "unchanged": 2,
        "closed": 1,
        "restricted": 1,
        "mismatches": 2,
    }


def test_complete_is_the_outcome_only_when_nothing_waits_on_a_person():
    assert (
        closeout.outcome_of(None, []) == "complete"
        and closeout.outcome_of(None, [("x: y", "z")]) == "partial"
        and closeout.outcome_of("E-ITER-X", []) == "stopped"
    )
    values = {
        "run": "r",
        "wave": 13,
        "outcome": "complete",
        "plan": "0a1b2c3d4e5f",
        "board": dict.fromkeys(BOARD, 0),
        "published": None,
        "escalations": [],
        "stop": None,
        "next": None,
    }
    assert check_block(closeout.render_block(values))["outcome"] == "complete"


def test_the_block_template_is_a_class_b_template_with_only_its_markers():
    text = (SKILL / "templates" / "build" / "result.md").read_text(encoding="utf-8")
    assert (
        sorted(re.findall(r"\{\{([A-Z]+)\}\}", text)) == sorted(k.upper() for k in KEYS)
        and "@@" not in text
        and "RF_PLACEHOLDER" not in text
    )
