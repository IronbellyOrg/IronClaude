"""Offline tests of the winner rule and scorer of issue 1731: small made fixtures."""

from __future__ import annotations

import hashlib
import importlib.util
import json
import sys
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parents[2]
RESEARCH = ROOT / ".dev/issues/1731/research"


def _load(name: str, path: Path):
    if name in sys.modules:
        return sys.modules[name]
    spec = importlib.util.spec_from_file_location(name, path)
    module = importlib.util.module_from_spec(spec)
    sys.modules[name] = module
    spec.loader.exec_module(module)
    return module


jevscore = _load("jev1731_score", RESEARCH / "jevscore.py")

M = 1_000_000


def write(path: Path, value) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(value), encoding="utf-8")


def add_pair(data, set_name, new, existing, numbers, scores, rulings, tokens=1000):
    """One saved pair: its case, its present-form record and its saved rulings."""
    name = f"p{new}-{existing}"
    case = data / "cases" / set_name / name
    write(case / "case.json", {"new": new, "existing": existing, "numbers": numbers})
    (case / "description.md").write_text("Add a dark theme.\n", encoding="utf-8")
    probabilities = {str(n): [0.01, scores.get(n, 0.01), 0.01, 0.01] for n in numbers}
    attempts = {
        "jev": {
            "status": "ok",
            "jev_probabilities": probabilities,
            "jev_tokens": {"input": tokens},
            "seconds": {"screen": 2.0},
        },
        "baseline": {
            "status": "ok",
            "rulings": {str(n): r for n, r in rulings.items()},
        },
    }
    for arm, attempt in attempts.items():
        write(
            data / "records" / "F1" / arm / set_name / f"{name}.json",
            {"existing": existing, "new": new, "attempts": [attempt]},
        )


def study_data(
    tmp_path: Path, numbers=range(1, 101), bodies=None, second=False
) -> Path:
    """One check of two pairs (existing 2 and 10), and on request a second check."""
    data = tmp_path / "data"
    numbers = list(numbers)
    pool = [
        {"number": n, "state": "OPEN", "title": f"Title {n}", "body": "Some body."}
        for n in numbers
    ]
    for record in pool:
        record["body"] = (bodies or {}).get(record["number"], record["body"])
    write(data / "pools" / "s0.json", pool)
    write(data / "pools" / "today.json", pool)
    for name in ("s0", "holdout"):
        (data / "cases" / name).mkdir(parents=True)
    # p500-10 sorts before p500-2 by name, so "lowest existing number" is not file order
    add_pair(
        data,
        "s0",
        500,
        2,
        numbers,
        {2: 0.9, 3: 0.5, 10: 0.05, 6: 0.3, 7: 0.3},  # 6 and 7: kept, not marked
        {2: "Overlap", 3: "Duplicate", 4: "Related"},
        tokens=1111,
    )
    add_pair(
        data,
        "s0",
        500,
        10,
        numbers,
        {10: 0.4, 5: 0.1},
        {10: "Duplicate", 5: "Overlap"},
        tokens=9999,
    )
    if second:
        add_pair(data, "holdout", 600, 1, numbers[:20], {1: 0.8}, {}, tokens=500)
    return data


def answers(numbers, form="B", stage_two=(), scores=None, other=0.01) -> dict:
    names = jevscore.forms.question_names(form)
    out = {}
    for n in numbers:
        value = (scores or {}).get(n, other)
        out[str(n)] = dict.fromkeys(names, value)
        if form == "D" and n in stage_two:
            out[str(n)] |= dict.fromkeys(jevscore.forms.question_names("D", 2), value)
    return out


def result(numbers, form="B", tokens_per_issue=10, scores=None, freeze="f", **kwargs):
    passed = [n for n in numbers if (scores or {}).get(n, 0.01) >= jevscore.forms.GATE]
    passes = [{"issues": len(numbers), "tokens": tokens_per_issue * len(numbers)}]
    if form == "D" and passed:
        passes.append({"issues": len(passed), "tokens": 6 * len(passed)})
    return {
        "freeze": freeze,
        "answers": answers(numbers, form, stage_two=passed, scores=scores, **kwargs),
        "passes": passes,
        "seconds": 1.5,
    }


def test_two_pairs_make_one_check_with_the_union_protected(tmp_path):
    (check,) = jevscore.load_checks(study_data(tmp_path))
    assert check.targets == (2, 10)
    assert check.marked == {2, 3, 5, 10}
    assert check.protected == {2, 3, 10}  # 5 is under 0.23 in the present form
    # the record of the pair with the lowest existing number stands for the check
    assert (check.tokens, check.seconds) == (1111, 2.0)
    assert (check.present[2], check.present[10]) == (0.9, 0.05)


def test_secret_like_line_protects_nothing_and_is_counted(tmp_path):
    secretish = "pass" + "word: " + "abcd1234"  # built here so no file holds it
    (check,) = jevscore.load_checks(study_data(tmp_path, bodies={3: secretish}))
    assert check.withheld == {3}
    assert check.protected == {2, 10}
    assert 3 not in check.sendable and 3 not in jevscore.sample(check)


def test_sample_keeps_the_known_issues_and_60_others_in_a_fixed_order(tmp_path):
    (check,) = jevscore.load_checks(study_data(tmp_path))
    members = jevscore.sample(check)
    assert members == jevscore.sample(check)
    ordered = sorted(
        set(range(1, 101)) - {2, 3, 5, 10},
        key=lambda n: hashlib.sha256(f"s0:500:{n}".encode()).hexdigest(),
    )
    assert members == sorted({2, 3, 5, 10, *ordered[:60]})


@pytest.mark.parametrize(
    ("lowest", "limit", "passes"),
    [(0.06, 0.05, True), (0.50, 0.42, True), (0.02, 0.05, False)],
)
def test_limit_and_pass(tmp_path, lowest, limit, passes):
    checks = jevscore.load_checks(study_data(tmp_path))
    record = result(checks[0].sendable, scores={2: 0.9, 3: 0.9, 10: lowest})
    row = jevscore.form_row(checks, {"s0-500": record})
    assert row["limit"] == limit
    assert row["passed"] is passes
    assert row["targets_kept"] == (2 if passes else 1)
    assert row["total"] == (3 if passes else 2)


def test_a_check_without_a_complete_record_fails_the_form(tmp_path):
    checks = jevscore.load_checks(study_data(tmp_path, second=True))
    by_key = {c.key: c for c in checks}
    record = result(by_key["s0-500"].sendable, scores={2: 0.9, 3: 0.9, 10: 0.9})
    assert jevscore.form_row(checks, {"s0-500": record})["passed"] is False


def test_only_complete_records_of_this_freeze_are_read(tmp_path):
    checks = jevscore.load_checks(study_data(tmp_path))
    results = tmp_path / "results"
    path = jevscore.result_path(results, "B", "full", checks[0])
    for record, found in [
        (result(checks[0].sendable), 1),
        (result(checks[0].sendable, freeze="old"), 0),
        (result(checks[0].sendable[1:]), 0),
    ]:
        write(path, record)
        assert len(jevscore.load_results(results, "B", "full", checks, "f")) == found
    short = result([2, 3], "D", scores={2: 0.9})
    assert jevscore.complete("D", short, [2, 3])
    del short["answers"]["2"]["same_code"]  # past the gate, pass two missing
    assert not jevscore.complete("D", short, [2, 3])


PRESENT = (1000, 100)  # list length, tokens


@pytest.mark.parametrize(
    ("entries", "ranked"),
    [
        ({"B": (1001, 1)}, []),  # longer than the present form's: out
        ({"B": (500, 90), "C": (600, 1)}, ["B", "C"]),  # shortest wins
        ({"B": (500, 90), "C": (520, 40)}, ["C", "B"]),  # within 5 percent: tokens
        # ruling 2: within 5 percent of the present form, only fewer tokens wins
        ({"B": (970, 100)}, []),
        ({"B": (970, 101)}, []),
        ({"B": (970, 99)}, ["B"]),
        ({"B": (1000, 99)}, ["B"]),
        ({"B": (900, 500)}, ["B"]),  # more than 5 percent shorter: tokens do not count
    ],
)
def test_order_of_forms(entries, ranked):
    assert jevscore.order(entries, PRESENT) == ranked


@pytest.mark.parametrize(
    ("projected", "spent", "chosen"),
    [
        ({"B": 20 * M, "C": 15 * M, "D": 5 * M}, 0, ["B", "C"]),  # the second fits
        ({"B": 30 * M, "C": 15 * M, "D": 5 * M}, 0, ["B"]),  # the second does not
        # ruling 1: the first does not fit, so the next that does goes
        ({"B": 39 * M, "C": 15 * M, "D": 5 * M}, 2 * M, ["C", "D"]),
        ({"B": 39 * M, "C": 35 * M, "D": 5 * M}, 2 * M, ["C"]),
        ({"B": 39 * M, "C": 39 * M, "D": 39 * M}, 2 * M, []),
    ],
)
def test_forms_that_go_to_the_full_list(projected, spent, chosen):
    assert jevscore.advance(["B", "C", "D"], projected, spent) == chosen


def test_projection_of_a_one_pass_form(tmp_path):
    checks = jevscore.load_checks(study_data(tmp_path, second=True))
    first = next(c for c in checks if c.key == "s0-500")
    record = result(jevscore.sample(first))
    # the second check has no record: it takes the pooled 10 tokens an issue
    assert jevscore.project("B", checks, {first.key: record}) == {
        "sample": 10 * (len(jevscore.sample(first)) + 20),
        "full": 10 * (100 + 20),
    }


def test_projection_of_the_two_pass_form(tmp_path):
    (check,) = jevscore.load_checks(study_data(tmp_path))
    members = jevscore.sample(check)
    others = [n for n in members if n not in check.known]
    # all four known issues and 15 of the 60 others pass the gate
    scores = dict.fromkeys([*check.known, *others[:15]], 0.9)
    record = result(members, "D", tokens_per_issue=4, scores=scores)
    projected = jevscore.project("D", [check], {check.key: record})
    assert projected == {
        "sample": 4 * 64 + 6 * 19,
        "full": 4 * 100 + round(6 * (4 + 0.25 * 96)),
    }
    none = result(members, "D", tokens_per_issue=4)
    assert jevscore.project("D", [check], {check.key: none})["full"] == 400


def save(results, form, step, checks, **kwargs):
    for check in checks:
        numbers = jevscore.step_numbers(check, step)
        write(
            jevscore.result_path(results, form, step, check),
            result(numbers, form, **kwargs),
        )


def test_score_names_the_form_to_send_and_the_winner(tmp_path):
    data = study_data(tmp_path)
    checks = jevscore.load_checks(data)
    results = tmp_path / "results"
    good = {2: 0.9, 3: 0.9, 10: 0.9}
    save(results, "B", "sample", checks, scores=good, tokens_per_issue=1)
    out = jevscore.score(data, results, "f", 0)
    assert out["advance"] == ["B"] and out["winner"] is None
    save(results, "B", "full", checks, scores=good, tokens_per_issue=1)
    out = jevscore.score(data, results, "f", 0)
    assert out["winner"] == "B"
    assert out["full"]["B"]["total"] == 3
    assert "winner=B" in jevscore.render(out)
    save(results, "B", "full", checks, scores={2: 0.9, 3: 0.9})  # one is lost
    assert jevscore.score(data, results, "f", 0)["winner"] == "A"


def test_the_present_form_wins_when_no_form_advances_from_the_sample(tmp_path):
    data = study_data(tmp_path, second=True)
    first, other = sorted(jevscore.load_checks(data), key=lambda c: c.key != "s0-500")
    results = tmp_path / "results"
    lost = {2: 0.9, 3: 0.9}  # issue 10 is protected and scores low
    save(results, "B", "sample", [first], scores=lost, tokens_per_issue=1)
    assert jevscore.score(data, results, "f", 0)["winner"] is None  # still sampling
    save(results, "B", "sample", [other], scores={1: 0.9}, tokens_per_issue=1)
    out = jevscore.score(data, results, "f", 0)
    assert (out["advance"], out["winner"]) == ([], "A")


def test_present_form_figures(tmp_path):
    checks = jevscore.load_checks(study_data(tmp_path))
    row = jevscore.present_row("full", checks)
    assert (row["targets_kept"], row["targets"]) == (1, 2)
    assert (row["total"], row["limit"], row["tokens"]) == (4, 0.23, 1111)
