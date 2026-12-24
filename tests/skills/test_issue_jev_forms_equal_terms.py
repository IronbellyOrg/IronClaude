"""Offline test of the same-terms comparison of issue 1731: made-up scores, by hand."""

from __future__ import annotations

import hashlib
import importlib.util
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
RESEARCH = ROOT / ".dev/issues/1731/research"


def _load(name: str, path: Path):
    spec = importlib.util.spec_from_file_location(name, path)
    module = importlib.util.module_from_spec(spec)
    sys.modules[name] = module
    spec.loader.exec_module(module)
    return module


def _spread(numbers, value) -> dict:
    return dict.fromkeys(numbers, value)


# One check of 30 issues: 1 is the target, 2 to 22 are saved matches, 23 to 30 neither.
# The present form scores 22 under 0.23, so 1 to 21 are protected. Every list is under
# 60 others, so the sample is the whole list.
NUMBERS = range(1, 31)
A = (
    {1: 0.30, 2: 0.40, 20: 0.95, 21: 0.95, 22: 0.10, 23: 0.25, 24: 0.25, 30: 0.02}
    | _spread(range(3, 20), 0.50)
    | _spread(range(25, 30), 0.01)
)
B = (
    {1: 0.20, 2: 0.60, 20: 0.70, 21: 0.70, 22: 0.05, 23: 0.45, 24: 0.15}
    | _spread(range(3, 20), 0.55)
    | _spread(range(25, 31), 0.02)
)
C = B | {1: 0.10}  # its limit with the margin would be 0.02: the floor 0.05 holds
D = (
    {1: 0.24, 2: 0.30, 3: 0.35, 22: 0.50, 23: 0.33}
    | _spread(range(4, 22), 0.60)
    | _spread(range(24, 31), 0.01)
)

# Worked out by hand from the four tables above.
EXPECTED = """\
sample issues=30 protected=21
same margin for all six: 0.08
  A limit=0.22 list_total=23 protected_lost=0 targets=1/1 marked=20/21
  B limit=0.12 list_total=23 protected_lost=0 targets=1/1 marked=20/21
  C limit=0.05 list_total=24 protected_lost=0 targets=1/1 marked=21/21
  D limit=0.16 list_total=23 protected_lost=0 targets=1/1 marked=21/21
  E limit=0.12 list_total=23 protected_lost=0 targets=1/1 marked=20/21
  F limit=0.12 list_total=23 protected_lost=0 targets=1/1 marked=20/21
same margin for all six: 0.00
  A limit=0.30 list_total=21 protected_lost=0 targets=1/1 marked=20/21
  B limit=0.20 list_total=22 protected_lost=0 targets=1/1 marked=20/21
  C limit=0.10 list_total=23 protected_lost=0 targets=1/1 marked=20/21
  D limit=0.24 list_total=23 protected_lost=0 targets=1/1 marked=21/21
  E limit=0.20 list_total=22 protected_lost=0 targets=1/1 marked=20/21
  F limit=0.20 list_total=22 protected_lost=0 targets=1/1 marked=20/21
form D when the weakest protected issues may be lost
  may_lose=1 limit=0.30 list_total=22 protected_lost=1 targets=0/1 marked=21/21
  may_lose=2 limit=0.35 list_total=20 protected_lost=2 targets=0/1 marked=20/21
  may_lose=3 limit=0.60 list_total=18 protected_lost=3 targets=0/1 marked=18/21
at the present limit 0.23
  A limit=0.23 list_total=23 protected_lost=0 targets=1/1 marked=20/21
  B limit=0.23 list_total=21 protected_lost=1 targets=0/1 marked=20/21
  C limit=0.23 list_total=21 protected_lost=1 targets=0/1 marked=20/21
  D limit=0.23 list_total=23 protected_lost=0 targets=1/1 marked=21/21
  E limit=0.23 list_total=21 protected_lost=1 targets=0/1 marked=20/21
  F limit=0.23 list_total=21 protected_lost=1 targets=0/1 marked=20/21
A minus B, the 20 weakest targets or saved matches: issues=20 A_higher=2 B_higher=18 median=-0.05
A minus B, all targets or saved matches: issues=22 A_higher=4 B_higher=18 median=-0.05
A minus B, all other sample issues: issues=8 A_higher=1 B_higher=6 median=-0.01
"""


def answers(form: str, scores: dict) -> dict:
    """One question carries each score, so the scorer has to take the highest."""
    out = {}
    for n, score in scores.items():
        if form == "D" and score < 0.05:  # not asked again in pass two
            out[str(n)] = {"shared_work": score}
        else:
            out[str(n)] = {
                "shared_work": 0.05,
                "same_code": score,
                "needs_existing": 0.0,
                "needed_by_existing": 0.0,
            }
            if form == "C":
                del out[str(n)]["needs_existing"]
            if score < 0.05:
                out[str(n)]["shared_work"] = score
    return out


def test_the_comparison_prints_the_figures_worked_out_by_hand(
    tmp_path, monkeypatch, capsys
):
    # the script loads its own copy of the scorer: give the other tests theirs back
    monkeypatch.setitem(sys.modules, "jev1731_score", sys.modules.get("jev1731_score"))
    monkeypatch.setattr(sys, "dont_write_bytecode", True)
    terms = _load("jev1731_equal_terms", RESEARCH / "equal_terms.py")
    made = _load(
        "jev1731_equal_terms_fixtures",
        Path(__file__).with_name("test_issue_jev_forms_score.py"),
    )

    data = tmp_path / "data"
    pool = [
        {"number": n, "state": "OPEN", "title": f"Title {n}", "body": "Some body."}
        for n in NUMBERS
    ]
    made.write(data / "pools/s0.json", pool)
    made.write(data / "pools/today.json", pool)
    for name in ("s0", "holdout"):
        (data / "cases" / name).mkdir(parents=True)
    rulings = dict.fromkeys(range(2, 23), "Overlap")
    made.add_pair(data, "s0", 500, 1, list(NUMBERS), A, rulings)

    research = tmp_path / "research"
    made.write(research / "freeze.json", {"number": 1, "files": {}})
    freeze = hashlib.sha256((research / "freeze.json").read_bytes()).hexdigest()
    for form, scores in {"B": B, "C": C, "D": D, "E": B, "F": B}.items():
        made.write(
            research / "data/results" / form / "sample/s0-500.json",
            {"freeze": freeze, "answers": answers(form, scores)},
        )
    monkeypatch.setattr(terms, "HERE", research)

    terms.main(data)
    assert capsys.readouterr().out == EXPECTED
