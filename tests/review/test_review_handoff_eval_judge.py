"""Tests for the /sc:handoff eval judge, report and key schema. The judge calls are
fakes and the result sets are synthetic."""

from __future__ import annotations

import ast
import json
from pathlib import Path

import pytest
from jsonschema import Draft202012Validator

from superclaude.cli.review.handoff.eval import cases, judge, probes, report
from superclaude.cli.review.handoff.roles import Budget

CLASSES = {"model-a": "one", "model-b": "two", "model-a2": "one", "model-c": "three"}
JUDGES = ["model-a", "model-b"]
ROOT = "0" * 64
PLANTED = "planted case text amber-otter-0001"


def _rate(replies, items=None, judges=JUDGES, barred=("model-c",)):
    """``replies``: model to verdict word, or to a whole reply when not yes or no."""
    asked = []

    def ask(model, prompt):
        asked.append((model, prompt))
        word = replies[model]
        return json.dumps({"supported": word}) if word in ("yes", "no") else word

    items = items or {"i1": ("use A, because of B", "A was chosen for B")}
    ratings = judge.rate(items, judges, ask, barred=barred, classes=CLASSES)
    return ratings, asked


def test_the_loader_refuses_every_other_path(tmp_path):
    key = tmp_path / "key.json"
    key.write_text("{}")
    schema = judge.PROMPT_PATH.with_name("key-schema.json")
    for path in (key, tmp_path / "study.key", schema, judge.PROMPT_PATH.parent):
        with pytest.raises(judge.JudgeError):
            judge.load_prompt(path)
    assert "supported" in judge.load_prompt()


def test_the_second_judge_sees_the_blocks_swapped():
    ratings, asked = _rate({"model-a": "yes", "model-b": "yes"})
    assert ratings == {"i1": judge.SUPPORTED}
    assert [model for model, _ in asked] == JUDGES
    first, second = (prompt for _, prompt in asked)
    assert first.index("\nRECORD:\n") < first.index("\nNOTE:\n")
    assert second.index("\nNOTE:\n") < second.index("\nRECORD:\n")


@pytest.mark.parametrize(
    ("judges", "barred"),
    [
        (["model-a", "model-a2"], ()),  # one class
        (["model-a"], ()),
        (["model-a", "unknown"], ()),
        (JUDGES, ("model-b",)),  # the assembler or a reviewer of the arm
    ],
)
def test_a_bad_judge_pair_is_refused_before_any_call(judges, barred):
    with pytest.raises(judge.JudgeError):
        _rate({}, judges=judges, barred=barred)


@pytest.mark.parametrize("other", ["no", "not json", '{"supported": []}', "[1]"])
def test_no_agreement_counts_in_neither_number(other):
    ratings, _ = _rate({"model-a": "yes", "model-b": other})
    assert ratings == {"i1": judge.UNRESOLVED}
    counts = judge.tally([judge.SUPPORTED, judge.UNSUPPORTED, *ratings.values()])
    assert counts == {"supported": 1, "rated": 2, "unresolved": 1, "invalid": 0}


@pytest.mark.parametrize("silent", JUDGES)
def test_a_call_with_no_answer_is_invalid_not_a_disagreement(silent):
    ratings, asked = _rate({"model-a": "yes", "model-b": "yes"} | {silent: None})
    assert ratings == {"i1": judge.INVALID} and len(asked) == 2
    counts = judge.tally([judge.SUPPORTED, *ratings.values()])
    assert counts == {"supported": 1, "rated": 1, "unresolved": 0, "invalid": 1}


@pytest.mark.parametrize(
    ("silent", "wrong", "agreed"),
    [(2, 0, 38), (11, 0, None), (2, 1, None), (0, 3, 37), (11, 3, 26)],
)
def test_the_judge_check_never_counts_a_silent_call_against_a_pair(
    silent, wrong, agreed
):
    """``silent`` probes get no answer and ``wrong`` ones a wrong answer from both."""
    items = list(probes.judge_probes())
    replies = {}
    for n, (_, record, note, label) in enumerate(items):
        other = (
            judge.UNSUPPORTED if label == judge.SUPPORTED else judge.SUPPORTED
        )  # fmt: skip
        word = label if n >= silent + wrong else other
        reply = json.dumps({"supported": "yes" if word == judge.SUPPORTED else "no"})
        for swapped in (False, True):
            prompt = judge.build_prompt(record, note, swapped=swapped)
            replies[prompt] = None if n < silent else reply

    said = probes.agreement(JUDGES, lambda _model, prompt: replies[prompt], CLASSES)

    assert said == agreed


def test_a_wrong_judge_beside_a_silent_one_is_still_a_disagreement():
    """3 probes: the first judge is silent and the second answers wrong."""
    labels = [label for *_, label in probes.judge_probes()]
    calls = []

    def ask(model, prompt):
        n = len(calls) // 2  # two calls per probe, in probe order
        calls.append(model)
        word = "yes" if labels[n] == judge.SUPPORTED else "no"
        if n < 3:
            if model == JUDGES[0]:
                return None
            word = "no" if word == "yes" else "yes"
        return json.dumps({"supported": word})

    assert probes.agreement(JUDGES, ask, CLASSES) == 37


def _run(arm_id, case_id, repeat, kfr, **extra):
    run = {"arm_id": arm_id, "case_id": case_id, "repeat": repeat, "kfr": kfr}
    return run | {"gates": (), "invalid": ()} | extra


def _row(arm_id, model="model-c", role="seat", seconds=50, **extra):
    row = {"config": f"handoff:{role}:{arm_id}", "role": role, "seconds": seconds}
    row |= {"requested_model": model, "served_model": model, "status": "served"}
    return row | {"proof": "gateway", "outcome": "ok"} | extra


def _runs(arm_id, per_repeat, **extra):
    """Two cases per repeat, both at that repeat's KFR."""
    return [
        _run(arm_id, case_id, repeat, kfr, **extra)
        for repeat, kfr in enumerate(per_repeat)
        for case_id in ("s01", "s02")
    ]


def _report(tmp_path, runs, rows=()):
    return report.write_report(tmp_path, runs, rows, budget=Budget(), freeze_root=ROOT)


def test_adoptable_and_within_noise_labels(tmp_path):
    runs = _runs("C0", [0.80, 0.84]) + _runs("P01", [0.95, 0.95])
    runs += _runs("P02", [0.86, 0.85]) + _runs("P03", [0.70, 0.70])
    body = _report(tmp_path, runs, [_row("P01"), _row("P02", seconds=96)])
    assert body["noise_range"] == pytest.approx(0.04)
    arms = body["arms"]
    assert arms["P01"]["label"] == report.ADOPTABLE
    assert arms["P01"]["against_c0"]["label"] == report.ABOVE
    assert arms["P01"]["against_c0"]["delta"] == pytest.approx(0.13)
    assert arms["P01"]["against_c0"]["wins"] == 4
    assert arms["P01"]["against_c0"]["sign_p"] == 0.125
    # 96 s is exactly 0.8 of the 120 s allowance; 0.035 over C0 is inside its range
    assert arms["P02"]["label"] == report.ADOPTABLE
    assert arms["P02"]["against_c0"]["label"] == report.WITHIN_NOISE
    assert arms["P03"]["failed"] == ["mean KFR"]
    assert arms["P03"]["against_c0"]["label"] == report.BELOW
    assert arms["C0"]["against_c0"] is None
    assert json.loads((tmp_path / "scores.json").read_text())["arms"].keys() == {
        "C0",
        "P01",
        "P02",
        "P03",
    }
    assert "within noise" in (tmp_path / "report-public.md").read_text()


@pytest.mark.parametrize(
    ("dropped", "label"), [(2, report.ADOPTABLE), (3, report.NOT_MEASURED)]
)
def test_more_than_a_fifth_of_the_runs_dropped_is_not_measured(
    tmp_path, dropped, label
):
    runs = _runs("P01", [0.95] * 6)  # 12 runs
    for run in runs[:dropped]:
        run["invalid"] = ("I8",)
    arm = _report(tmp_path, runs + _runs("C0", [0.8] * 6))["arms"]["P01"]
    assert (arm["label"], arm["invalid_runs"]) == (label, dropped)
    assert (arm["against_c0"] is None) is (label == report.NOT_MEASURED)


def test_a_pair_with_no_record_counts_as_dropped(tmp_path):
    runs = _runs("P01", [0.95] * 5)  # 10 of the 12 planned, all valid
    arm = report.write_report(
        tmp_path, runs[:9], [], budget=Budget(), freeze_root=ROOT, planned=12
    )["arms"]["P01"]
    assert (arm["label"], arm["invalid_runs"]) == (report.NOT_MEASURED, 3)


def test_a_thin_arm_with_an_unservable_model_is_not_compared(tmp_path):
    bad = {"status": "substituted", "served_model": "model-b"}
    runs = _runs("P01", [0.9] * 3) + _runs("C0", [0.8] * 3)
    for run in runs[:2]:
        run["invalid"] = ("I8",)
    rows = [_row("P01", model="model-a", **bad)]
    arm = _report(tmp_path, runs, rows)["arms"]["P01"]
    assert arm["label"] == f"{report.UNSERVABLE}, {report.NOT_MEASURED}"
    assert arm["against_c0"] is None


def test_each_threshold_and_an_unservable_model(tmp_path):
    bad = {"status": "substituted", "served_model": "model-b"}
    runs = _runs("P01", [0.9], gates=("G4",)) + _runs("P02", [0.9])
    runs += _runs("P03", [0.9]) + [_run("P04", "s01", 0, None, invalid=("H3",))]
    rows = [_row("P02", seconds=97)]
    rows += [_row("P03", model="model-a")] * 3 + [_row("P03", model="model-a", **bad)]
    # a judge call is not the arm's call: 500 s would break the p90 rule
    rows.append(_row("P01", role="judge", seconds=500))
    body = _report(tmp_path, runs, rows)
    arms = body["arms"]
    assert arms["P01"]["failed"] == ["gate failure"]
    assert arms["P01"]["calls"] == 0
    assert arms["P01"]["gate_failures"] == {"G4": 2}
    assert arms["P02"]["failed"] == ["p90 seconds"]
    assert arms["P03"]["label"] == report.UNSERVABLE
    assert arms["P03"]["failed"] == ["INVALID rate"]
    assert (arms["P03"]["calls"], arms["P03"]["invalid_calls"]) == (4, 1)
    assert arms["P04"]["failed"] == ["no valid run"]
    assert body["unservable_models"] == ["model-a"]
    assert body["noise_range"] is None


def test_the_report_holds_no_text_of_a_run(tmp_path):
    ratings = {"i1": judge.SUPPORTED, "i2": judge.UNRESOLVED}
    runs = _runs("P01", [0.9], ratings=ratings, document=PLANTED, key=PLANTED)
    body = _report(tmp_path, runs, [_row("P01", stream=PLANTED, call_id=PLANTED)])
    support = body["arms"]["P01"]["support"]
    assert (support["supported"], support["rated"], support["unresolved"]) == (2, 2, 2)
    for name in ("scores.json", "report-public.md"):
        assert PLANTED not in (tmp_path / name).read_text()
    for field in ("arm_id", "case_id"):
        with pytest.raises(report.ReportError) as error:
            _report(tmp_path, [_run("P01", "s01", 0, 0.9) | {field: PLANTED}])
        assert PLANTED not in str(error.value)
    with pytest.raises(report.ReportError):
        _report(tmp_path, [_run("P01", "s01", 0, 0.9, gates=(PLANTED,))])


def test_only_stats_is_imported_from_the_decide_eval():
    found = set()
    for module in (judge, report):
        tree = ast.parse(Path(module.__file__).read_text(encoding="utf-8"))
        for node in ast.walk(tree):
            if isinstance(node, ast.Import | ast.ImportFrom):
                base = getattr(node, "module", None)
                names = [f"{base}.{a.name}" if base else a.name for a in node.names]
                found |= {n for n in names if ".decide." in n}
    assert found == {"superclaude.cli.review.decide.eval.stats"}


def test_a_built_key_fits_the_key_schema(tmp_path):
    path = judge.PROMPT_PATH.with_name("key-schema.json")
    schema = json.loads(path.read_text(encoding="utf-8"))
    Draft202012Validator.check_schema(schema)
    key = json.loads(cases.build_case(2, "S", tmp_path).key_path.read_text())
    Draft202012Validator(schema).validate(key)
