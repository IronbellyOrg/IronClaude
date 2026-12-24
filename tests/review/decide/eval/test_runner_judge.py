"""Tests for the judge command, calibration, the key rule and the end-to-end layout (Task 13).

Fake process, fake proxy, synthetic study: no model call, no network. Owner words, picks and
replies are invented.
"""

from __future__ import annotations

import ast
import builtins
import contextlib
import importlib
import inspect
import io
import json
import os
import sys
from pathlib import Path
from typing import Any

import pytest

FIX = Path(__file__).resolve().parent / "fixtures"
sys.path.insert(0, str(FIX))
sys.path.insert(0, str(Path(__file__).resolve().parent))

import runner_fakes as fk  # noqa: E402
import test_cases  # noqa: E402
import test_runner as base  # noqa: E402

from superclaude.cli.review.decide.eval import (  # noqa: E402
    calls,
    cases,
    probes,
    runner,
    score,
)
from superclaude.cli.review.decide.eval import runner_judge as rj  # noqa: E402

env = base.env  # the shared fixture
T1B, T3 = base.T1B, base.T3


def picks_script(judge_better: str = "1"):
    def script(call):
        if call.kind == "judge":
            return fk.Reply(fk.judge_reply(judge_better))
        return fk.Reply(fk.arm_reply("o2" if call.model == "model-d" else "o1"))

    return script


def judged(env, **kw) -> None:
    """Build a one-folder study, run both arms once and judge."""
    env.fakes.script = picks_script()
    env.fakes.delay = 0
    env.build(arms=[T1B, T3], **kw)
    assert env.run("--repeat", "1") == 0
    assert fk.invoke(runner.judge_main, env.args()) == 0


# ---------------------------------------------------------------- the judge command


def test_judge_launches_four_calls_per_pair_in_the_layout_score_reads(env):
    judged(env, n_cases=2, repeats=1)
    # per case: the two arm picks against the owner's option, and the two arms against each other
    pairs = ["o1-vs-o2", "o1-vs-o3", "o2-vs-o3"]
    for cid in ("c01", "c02"):
        assert sorted(p.name for p in (env.root / "judgments" / cid).iterdir()) == pairs
        for pair in pairs:
            folders = sorted(
                p.name for p in (env.root / "judgments" / cid / pair).iterdir()
            )
            assert folders == ["J1-1", "J1-2", "J2-1", "J2-2"]
    judge_calls = [c for c in env.fakes.calls if c.kind == "judge"]
    assert len(judge_calls) == 2 * 3 * 4
    folder = env.root / "judgments/c01/o1-vs-o3/J1-1"
    for name in (
        "input.txt",
        "models.jsonl",
        "verdict.json",
        "prompt.sha256",
        "timing.json",
    ):
        assert (folder / name).is_file(), name
    row = calls.read_calls(folder / "models.jsonl")[0]
    assert (
        row["role"] == "judge"
        and row["requested_model"] == "judge-model-1"
        and row["status"] == "served"
    )
    verdict = json.loads((folder / "verdict.json").read_text())
    assert (
        verdict["freeze_root"] == fk.ROOT
        and verdict["judge"] == "J1"
        and verdict["order"] == "1"
    )
    assert (
        verdict["verdict"] in ("o1", "o3")
        and verdict["decisive_factor"] == "synthetic factor"
    )
    other = json.loads(
        (env.root / "judgments/c01/o1-vs-o3/J1-2/verdict.json").read_text()
    )
    assert {verdict["verdict"], other["verdict"]} == {
        "o1",
        "o3",
    }  # "Decision 1 is better" in both orders
    assert verdict["order_ids"] == other["order_ids"][::-1]
    assert score.load_verdicts(env.root)[("c01", "o1-vs-o3")]["order_sensitive"] is True


def test_every_arm_and_judge_launch_carries_the_isolation_settings(env):
    """LR-0 finding: arm and judge calls limit settings to the private user folder and empty the
    plugin variable, so no `.claude/` or `CLAUDE.md` of an ancestor folder reaches a call."""
    judged(env, n_cases=1, repeats=1)
    kinds = {c.kind for c in env.fakes.calls}
    assert kinds == {"arm", "judge"}
    for call in env.fakes.calls:
        extra = call.kw["extra_args"]
        assert extra[:2] == ["--setting-sources", "user"], call.kind
        assert call.env["CLAUDE_CODE_PLUGIN_DIRS"] == "", call.kind
        assert Path(call.env["CLAUDE_CONFIG_DIR"]).is_relative_to(call.env["HOME"])


def test_the_judge_prompt_names_no_arm_model_or_owner_word(env):
    judged(env, n_cases=1, repeats=1)
    for call in (c for c in env.fakes.calls if c.kind == "judge"):
        text = call.prompt
        assert (
            "Decision 1:" in text
            and "Decision 2:" in text
            and "Synthetic fact for c01" in text
        )
        for banned in (
            "v0-t1b",
            "v0-t3",
            "model-a",
            "model-d",
            "J1",
            "judge-model",
            "Zebra",
            "Synthetic rationale",
        ):
            assert banned not in text, banned
        assert text.strip().lower().count("owner") == 0 and "human" not in text.lower()
    saved = (env.root / "judgments/c01/o1-vs-o3/J2-2/input.txt").read_text()
    assert saved in {c.prompt for c in env.fakes.calls}


def test_a_judge_call_is_resumed_and_an_invalid_or_unparsed_one_is_unjudged(env):
    def script(call):
        if call.kind != "judge":
            return picks_script()(call)
        if call.model == "judge-model-1" and "Decision 1: text of" not in call.prompt:
            return fk.Reply("not JSON")  # a reply that does not parse
        return fk.Reply(
            fk.judge_reply(),
            served=["judge-model-x"] if call.model == "judge-model-2" else None,
        )

    env.fakes.script = script
    env.fakes.delay = 0
    env.build(arms=[T1B], n_cases=1, repeats=1)
    assert env.run("--repeat", "1") == 0
    assert fk.invoke(runner.judge_main, env.args()) == 0
    j1 = json.loads((env.root / "judgments/c01/o1-vs-o3/J1-1/verdict.json").read_text())
    j2 = json.loads((env.root / "judgments/c01/o1-vs-o3/J2-1/verdict.json").read_text())
    assert (
        j1["verdict"] == "unjudged"
        and "does not parse" in j1["cause"]
        and j1["valid"] is True
    )
    assert (
        j2["verdict"] == "unjudged" and j2["valid"] is False
    )  # INVALID after its retries
    assert (
        env.fakes.sleeps.count(60) == 2 and env.fakes.sleeps.count(300) == 2
    )  # J2's two orders
    before = len(env.fakes.calls)
    assert (
        fk.invoke(runner.judge_main, env.args()) == 0 and len(env.fakes.calls) == before
    )  # resume


def test_judge_needs_judges_in_the_study(env, capsys):
    env.fakes.delay = 0
    env.build(arms=[T1B], n_cases=1, repeats=1)
    assert env.run("--repeat", "1") == 0
    cfg = json.loads((env.root / "study.json").read_text())
    cfg.pop("judges")
    (env.root / "study.json").write_text(json.dumps(cfg))
    assert (
        fk.invoke(runner.judge_main, env.args()) == 1
        and "E-NO-JUDGES" in capsys.readouterr().err
    )


@pytest.mark.parametrize(
    "field,model",
    [
        ("model", "glm-5.4"),
        ("model", "claude-gw-glm-5-4"),
        ("launch_model", "claude-gw-glm-5.4"),
    ],
)
def test_a_judge_on_glm_is_refused_before_any_call(env, capsys, field, model):
    """The owner, 2026-12-23: "remove glm 5.4 from all testing"."""
    env.fakes.delay = 0
    env.build(arms=[T1B], n_cases=1, repeats=1)
    assert env.run("--repeat", "1") == 0
    cfg = json.loads((env.root / "study.json").read_text())
    cfg["judges"][0][field] = model
    (env.root / "study.json").write_text(json.dumps(cfg))
    before = len(env.fakes.calls)
    assert fk.invoke(runner.judge_main, env.args()) == 1
    assert "which is out of all testing" in capsys.readouterr().err
    assert len(env.fakes.calls) == before


# ---------------------------------------------------------------- the key rule (RV-2, FR-A-028)


@pytest.fixture
def key_opens(monkeypatch):
    """Every open of a path under `keys/`, with the names of the functions on the stack."""
    seen: list[list[str]] = []

    def note(path: Any) -> None:
        if isinstance(path, int):
            return
        if cases.KEYS_DIRNAME in os.path.realpath(os.fspath(path)).split(os.sep):
            seen.append([f.function for f in inspect.stack()])

    real_open, real_os_open = builtins.open, os.open

    def spy_open(file, *a, **k):
        note(file)
        return real_open(file, *a, **k)

    def spy_os_open(path, *a, **k):
        note(path)
        return real_os_open(path, *a, **k)

    real_path_open = Path.open

    def spy_path_open(self, *a, **k):
        note(self)
        return real_path_open(self, *a, **k)

    monkeypatch.setattr(builtins, "open", spy_open)
    monkeypatch.setattr("io.open", spy_open)
    monkeypatch.setattr(os, "open", spy_os_open)
    # Python 3.10's Path.open reaches `io.open` through a reference bound at import, so the
    # patches above do not see `Path.read_text`; spy on Path.open as well.
    monkeypatch.setattr(Path, "open", spy_path_open)
    return seen


def test_no_key_byte_reaches_a_child_and_only_the_pair_builder_opens_keys(
    env, key_opens
):
    env.fakes.script = picks_script()
    env.fakes.delay = 0
    env.build(arms=[T1B, T3], n_cases=2, repeats=1)
    key_opens.clear()  # the study builder wrote the keys; only the runner is watched
    assert env.run("--repeat", "1") == 0
    assert key_opens == []  # the arm calls never open keys/
    assert fk.invoke(runner.judge_main, env.args()) == 0
    assert key_opens and all("build_pair_list" in stack for stack in key_opens)
    secrets = [fk.OWNER_WORDS, "Zebra quartz", "human_option_id", "owner_words"]
    assert env.fakes.calls
    for call in env.fakes.calls:
        argv_and_env = [*call.kw["extra_args"], *call.env.values()]
        for text in [call.prompt, *argv_and_env]:
            assert not any(s in text for s in secrets)
    for path in env.root.rglob("*"):
        if path.is_file() and "keys" not in path.parts and "scratch" not in path.parts:
            assert "Zebra quartz" not in path.read_text(
                encoding="utf-8", errors="replace"
            ), path


def test_only_the_pair_builder_names_the_key_folder_among_the_runner_modules():
    names = {
        "load_study_keys",
        "load_key",
        "KEYS_DIRNAME",
        "read_build",
        "read_later_text",
        "load_inputs",
    }
    eval_dir = Path(runner.__file__).parent
    found: dict[str, set[str]] = {}
    for path in sorted(eval_dir.glob("runner*.py")):
        tree = ast.parse(path.read_text(encoding="utf-8"))
        for node in ast.walk(tree):
            if not isinstance(node, (ast.FunctionDef, ast.AsyncFunctionDef)):
                continue
            for sub in ast.walk(node):
                hit = (
                    (isinstance(sub, ast.Name) and sub.id in names)
                    or (isinstance(sub, ast.Attribute) and sub.attr in names)
                    or (
                        isinstance(sub, ast.Constant)
                        and sub.value in ("keys", ".key.json")
                    )
                )
                if hit:
                    found.setdefault(path.name, set()).add(node.name)
        module_level = [
            n
            for n in tree.body
            if not isinstance(
                n, (ast.FunctionDef, ast.ClassDef, ast.Import, ast.ImportFrom)
            )
        ]
        for stmt in module_level:
            for sub in ast.walk(stmt):
                assert not (
                    isinstance(sub, ast.Constant) and sub.value in ("keys", ".key.json")
                )
    assert found == {"runner_judge.py": {"build_pair_list"}}
    pkg = "superclaude.cli.review.decide.eval"
    assert f"{pkg}.runner_judge.build_pair_list" in cases.KEY_OPENERS
    assert f"{pkg}.runner_judge.build_pair_list" not in cases.MODEL_INPUT_PATH


def test_the_registered_runner_functions_pass_the_task_4_guard():
    pkg = "superclaude.cli.review.decide.eval"
    registered = [
        d
        for d in cases.MODEL_INPUT_PATH
        if d.startswith((f"{pkg}.runner.", f"{pkg}.runner_judge."))
    ]
    assert len(registered) >= 4
    for dotted in registered:
        module, _, name = dotted.rpartition(".")
        assert callable(getattr(importlib.import_module(module), name))
    # the Task 4 guard tests, run against the registries as they stand now
    test_cases.test_registries_name_real_functions_and_do_not_overlap()
    test_cases.test_key_openers_are_outside_the_model_input_path()
    test_cases.test_key_openers_are_the_only_functions_that_open_the_key_folder()


# ---------------------------------------------------------------- calibration (LR-2, FR-A-066)


def calibration_study(
    env,
    tmp_path,
    *,
    drop: int = 0,
    no_real: bool = False,
    extra_control: bool = False,
    **script_kw,
):
    if (
        no_real
    ):  # the 14-item form: the synthetic items of fk.probe_items() minus the real set
        items = [i for i in fk.probe_items() if i["set"] != "real"]
        probe_list = probes.build_probe_set(items)
        if extra_control:  # a 15th probe the builder would refuse: a third control
            third = {
                **probe_list[-1],
                "probe_id": "p15",
                "question": "Control probe question 3?",
            }
            probe_list = [*probe_list, third]
        probes.write_probes(probe_list, tmp_path / "probes")
    else:
        probe_list = fk.write_probes(tmp_path / "probes")
    for probe in probe_list[:drop]:
        (tmp_path / "probes" / f"{probe['probe_id']}.json").unlink()
    env.fakes.script = fk.probe_judge(probe_list, **script_kw)
    env.fakes.delay = 0
    env.build(arms=[T1B], n_cases=1, repeats=1, pilot=False)
    return probe_list


def calibrate(env, tmp_path) -> int:
    return fk.invoke(
        runner.calibrate_main, env.args("--probes-dir", str(tmp_path / "probes"))
    )


def test_calibration_runs_each_judge_in_both_orders_and_lets_a_scored_run_start(
    env, tmp_path
):
    probe_list = calibration_study(env, tmp_path)
    assert calibrate(env, tmp_path) == 0
    assert len(env.fakes.calls) == 19 * 2 * 2  # 19 probes, 2 judges, 2 orders
    result = json.loads((env.root / "calibration.json").read_text())
    assert result["passed"] is True and result["freeze_root"] == fk.ROOT
    assert set(result["judges"]) == {"J1", "J2"}
    assert result["judges"]["J1"]["sets"]["real"] == {
        "correct": 5,
        "of": 5,
        "equal": 0,
        "passed": True,
    }
    bases = {p["label_basis"] for p in probe_list}
    for call in env.fakes.calls:
        assert not any(
            b in call.prompt for b in bases
        )  # a judge never sees a label or its basis
        assert (
            call.prompt.count("Decision 1:") == 1
            and call.prompt.count("Decision 2:") == 1
        )
    folder = env.root / "calibration/J1" / f"{probe_list[0]['probe_id']}-1"
    assert json.loads((folder / "verdict.json").read_text())["freeze_root"] == fk.ROOT
    assert env.run("--repeat", "1") == 0  # a scored study may run now
    assert any(c.kind == "arm" for c in env.fakes.calls)


def test_a_calibration_reply_that_cites_a_reference_is_still_judged(env, tmp_path):
    """Probes have no excerpts: a cited reference is dropped and the verdict counts."""
    probe_list = calibration_study(env, tmp_path, no_real=True)
    right = fk.probe_judge(probe_list)

    def cites(call):
        reply = right(call)
        obj = json.loads(reply.text)
        obj["evidence_refs"] = ["x01"]
        return fk.Reply(json.dumps(obj))

    env.fakes.script = cites
    assert calibrate(env, tmp_path) == 0
    result = json.loads((env.root / "calibration.json").read_text())
    assert result["passed"] is True
    for judge_id in ("J1", "J2"):
        for probe in probe_list:
            for order in (1, 2):
                path = (
                    env.root
                    / "calibration"
                    / judge_id
                    / f"{probe['probe_id']}-{order}"
                    / "verdict.json"
                )
                done = json.loads(path.read_text())
                assert done["verdict"] != "unjudged" and done["evidence_refs"] == []
                assert done["cause"] is None


def test_calibrate_reads_the_probes_folder_that_study_json_names(env, tmp_path):
    """A study with fresh probes names its own folder; no --probes-dir flag is needed."""
    probe_list = calibration_study(env, tmp_path, no_real=True)
    fresh = env.root.parent / "probes-fresh"
    (tmp_path / "probes").rename(fresh)
    cfg = json.loads((env.root / "study.json").read_text())
    cfg["probes_dir"] = "probes-fresh"
    (env.root / "study.json").write_text(json.dumps(cfg))
    assert fk.invoke(runner.calibrate_main, env.args()) == 0
    result = json.loads((env.root / "calibration.json").read_text())
    assert result["passed"] is True and len(probe_list) == 14
    assert len(env.fakes.calls) == 14 * 2 * 2


def test_a_judge_that_fails_calibration_stops_the_study(env, tmp_path, capsys):
    calibration_study(env, tmp_path, wrong=True)
    assert calibrate(env, tmp_path) == 1
    assert "E-CALIBRATION-FAILED" in capsys.readouterr().err
    result = json.loads((env.root / "calibration.json").read_text())
    assert result["passed"] is False and result["judges"]["J1"]["passed"] is False
    launched = len(env.fakes.calls)
    assert (
        env.run("--repeat", "1") == 1
        and "E-CALIBRATION-FAILED" in capsys.readouterr().err
    )
    assert len(env.fakes.calls) == launched and not [
        c for c in env.fakes.calls if c.kind == "arm"
    ]


def test_calibration_fails_when_the_probe_set_has_the_wrong_size(env, tmp_path, capsys):
    calibration_study(env, tmp_path, drop=1)
    assert (
        calibrate(env, tmp_path) == 1
        and "E-CALIBRATION-FAILED" in capsys.readouterr().err
    )
    assert env.fakes.calls == []  # unsuitable probes: nothing is launched
    assert json.loads((env.root / "calibration.json").read_text())["passed"] is False


def test_fourteen_probes_with_every_threshold_met_pass_and_record_the_sets_present(
    env, tmp_path, capsys
):
    probe_list = calibration_study(env, tmp_path, no_real=True)
    assert len(probe_list) == 14
    assert calibrate(env, tmp_path) == 0
    assert len(env.fakes.calls) == 14 * 2 * 2  # 14 probes, 2 judges, 2 orders
    result = json.loads((env.root / "calibration.json").read_text())
    assert result["passed"] is True and result["probe_counts_ok"] is True
    assert result["sets_present"] == ["synthetic", "subtle", "control"]
    assert set(result["judges"]["J1"]["sets"]) == {"synthetic", "subtle", "control"}
    assert result["judges"]["J2"]["sets"]["control"] == {
        "correct": 2, "of": 2, "equal": 2, "passed": True,
    }  # fmt: skip
    assert "sets_present=synthetic,subtle,control" in capsys.readouterr().out


def test_fourteen_probes_with_four_of_six_subtle_correct_and_two_equal_fail(
    env, tmp_path, capsys
):
    probe_list = calibration_study(env, tmp_path, no_real=True)
    right = fk.probe_judge(probe_list)
    equal = ["Subtle probe question 1?", "Subtle probe question 2?"]
    env.fakes.script = lambda call: (
        fk.Reply(fk.judge_reply("equal"))
        if any(q in call.prompt for q in equal)
        else right(call)
    )
    assert calibrate(env, tmp_path) == 1
    assert "E-CALIBRATION-FAILED" in capsys.readouterr().err
    result = json.loads((env.root / "calibration.json").read_text())
    assert result["passed"] is False
    assert result["judges"]["J1"]["sets"]["subtle"] == {
        "correct": 4, "of": 6, "equal": 2, "passed": False,
    }  # fmt: skip
    assert result["judges"]["J1"]["sets"]["synthetic"]["passed"] is True


def test_a_missed_insufficient_evidence_example_fails_the_fourteen_probe_form(
    env, tmp_path
):
    probe_list = calibration_study(env, tmp_path, no_real=True)
    right = fk.probe_judge(probe_list)
    env.fakes.script = lambda call: (
        fk.Reply(fk.judge_reply("1"))
        if "Synthetic probe question 1?" in call.prompt
        else right(call)
    )
    assert (
        calibrate(env, tmp_path) == 1
    )  # 5 of 6 synthetic, but a missed one is an example


def test_a_folder_of_fifteen_probes_is_refused_and_nothing_is_launched(
    env, tmp_path, capsys
):
    calibration_study(
        env, tmp_path, no_real=True, extra_control=True
    )  # 6 + 6 + 3 control
    assert calibrate(env, tmp_path) == 1
    assert "E-CALIBRATION-FAILED" in capsys.readouterr().err
    assert env.fakes.calls == []
    result = json.loads((env.root / "calibration.json").read_text())
    assert result["passed"] is False and result["probe_counts_ok"] is False


def test_calibration_units_yield_one_unit_per_probe_judge_and_order(env, tmp_path):
    probe_list = probes.build_probe_set(
        [i for i in fk.probe_items() if i["set"] != "real"]
    )
    judges = [{"id": j, "model": "m", "effort": "low"} for j in ("J1", "J2")]
    units = rj.calibration_units(
        private=tmp_path / "private", study_id="s", freeze_root=fk.ROOT,
        probe_list=probe_list, judges=judges,
    )  # fmt: skip
    assert len(units) == 14 * 2 * 2 == 56
    assert rj.sets_present(probe_list) == ["synthetic", "subtle", "control"]


@pytest.mark.parametrize(
    ("wrong", "equal", "passes"),
    [
        (["Real probe question 1?"], [], True),  # 4 of 5 real is enough
        (
            ["Real probe question 1?", "Real probe question 2?"],
            [],
            False,
        ),  # 3 of 5 is not
        (["Synthetic probe question 3?"], [], True),  # 5 of 6 synthetic is enough
        (
            ["Synthetic probe question 1?"],
            [],
            False,
        ),  # a missed insufficient_evidence example fails
        ([], ["Subtle probe question 1?"], True),  # 5 of 6 subtle, one equal
        (
            [],
            ["Subtle probe question 1?", "Subtle probe question 2?"],
            False,
        ),  # two equal
        (["Control probe question 1?"], [], False),  # a control must be equal
    ],
)
def test_the_calibration_thresholds(env, tmp_path, wrong, equal, passes):
    probe_list = calibration_study(env, tmp_path)
    right = fk.probe_judge(probe_list)

    def script(call):
        if any(q in call.prompt for q in equal):
            return fk.Reply(fk.judge_reply("equal"))
        if any(q in call.prompt for q in wrong):
            reply = right(call)
            text = json.loads(reply.text)
            flipped = {
                "1": "2",
                "2": "1",
                "equal": "insufficient_evidence",
                "insufficient_evidence": "1",
            }[text["better"]]
            return fk.Reply(fk.judge_reply(flipped))
        return right(call)

    env.fakes.script = script
    assert calibrate(env, tmp_path) == (0 if passes else 1)


# ---------------------------------------------------------------- the layout end to end


def test_a_study_run_by_the_runner_is_scored_by_score_study_without_a_layout_error(
    env, tmp_path, capsys
):
    env.fakes.script = picks_script()
    env.fakes.delay = 0
    env.build(arms=[T1B, T3], n_cases=3, repeats=3, pilot=False)
    (env.root / "calibration.json").write_text(
        json.dumps(
            {
                "schema": "decide-eval-calibration/1",
                "freeze_root": fk.ROOT,
                "passed": True,
            }
        )
    )
    assert env.run() == 0
    assert fk.invoke(runner.judge_main, env.args()) == 0

    def entry(argv, cwd):  # what `frozen_entry.py score` does, in this process
        if argv[-1] == "modules" or "score" not in argv:
            return 0, json.dumps({"modules": [str(cwd / "superclaude/x.py")]}), ""
        opts = dict(
            zip(argv[argv.index("score") + 1 :: 2], argv[argv.index("score") + 2 :: 2])
        )
        flags = set(argv)
        err = io.StringIO()
        try:
            with contextlib.redirect_stderr(err):
                score.score_study(
                    opts["--study"], opts["--freeze-root"],
                    calibration_passed="--calibration-passed" in flags, isolation_ok="--isolation-ok" in flags,
                    public_dir=opts.get("--public-dir"), now="2026-12-18T12:00:00Z",
                )  # fmt: skip
        except SystemExit as exc:
            return int(exc.code or 0), "", err.getvalue()
        return 0, "{}", ""

    env.fakes.entry_hook = entry
    where = ["--study", str(env.root), "--private", str(env.root)]
    assert fk.invoke(runner.score_main, [*where, "--isolation-ok"]) == 0
    scores = json.loads((env.root / "scores/scores.json").read_text())
    assert (
        scores["freeze_root"] == fk.ROOT
        and scores["n"] == 3
        and scores["pilot"] is False
    )
    assert {a["arm_id"] for a in scores["arms"]} == {"v0-t1b", "v0-t3"}
    assert scores["gates"] == {"calibration_passed": True, "isolation_ok": True}
    private = json.loads((env.root / "scores/scores-private.json").read_text())
    rows = [r for r in private["rows"] if r["arm_id"] == "v0-t3"]
    assert len(rows) == 9 and all(
        r["valid"] and r["verdict"] for r in rows
    )  # every pair was judged
    argv = env.fakes.entry_calls[-1]
    assert argv[:5] == [
        "uv",
        "run",
        "--no-project",
        "python",
        str(env.root / "frozen/frozen_entry.py"),
    ]
    assert "--calibration-passed" in argv and "--freeze-root" in argv
    # a second score is refused by the scorer's own guard, and the runner relays the exit
    capsys.readouterr()
    assert fk.invoke(runner.score_main, [*where, "--isolation-ok"]) == 1
    assert "E-ALREADY-SCORED" in capsys.readouterr().err


def test_score_is_refused_while_a_call_is_open(env, capsys):
    env.fakes.script = picks_script()
    env.fakes.delay = 0
    env.build(arms=[T1B], n_cases=1, repeats=1)
    assert env.run("--repeat", "1") == 0

    def entry(argv, cwd):
        if "score" not in argv[5:]:
            return 0, json.dumps({"modules": [str(cwd / "superclaude/x.py")]}), ""
        err = io.StringIO()
        try:
            with contextlib.redirect_stderr(err):
                score.score_study(
                    env.root, fk.ROOT, calibration_passed=True, isolation_ok=True
                )
        except SystemExit as exc:
            return int(exc.code or 0), "", err.getvalue()
        return 0, "{}", ""

    state = calls.read_run_state(env.root / calls.RUN_STATE_FILE)
    state["calls"][0]["state"] = "running"
    calls.write_run_state(env.root / calls.RUN_STATE_FILE, state)
    env.fakes.entry_hook = entry
    assert (
        fk.invoke(
            runner.score_main, ["--study", str(env.root), "--private", str(env.root)]
        )
        == 1
    )
    assert "E-CALLS-OPEN" in capsys.readouterr().err
    assert not (env.root / "scores").exists()
