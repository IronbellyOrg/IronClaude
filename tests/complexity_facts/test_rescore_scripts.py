"""Pin the figures printed by the two kept re-score comparison scripts.

`.dev/issues/923/rescore/compare.py` and `compare-all12.py` are plain scripts: they
read the Labelled set table of `docs/reference/complexity-framework.md`, tally the
re-scores and print the figures that `docs/reference/complexity-rescore-evidence.md`
quotes. Nothing imports them, so without this test a change to the table parser, to
`band()` or to a Labelled set row could change the quoted figures silently.

Each script runs in a subprocess from the repository root, the way the evidence page
tells a reader to run it, so nothing leaks into this test process.
"""

import json
import os
import subprocess
import sys
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parents[2]
RESCORE = ROOT / ".dev" / "issues" / "923" / "rescore"

COMPARE_TAIL = [
    "blind=script 4 / 5",
    "blind=reference 2 / 5",
    "script=reference 3 / 5",
    "blind within1 of reference 5 / 5",
    "blind within1 of script 5 / 5",
    "factors exact 27 / 35  within1 34 / 35",
]

ALL12_BLOCK = [
    "== all 12 (n=12)",
    " new=script strict 11  trivial=simple 11  within1 12",
    " new=label strict 7  trivial=simple 7  within1 12",
    " script=label 6  within1 12",
    " factors equal 58 / 84  within1 80 / 84",
    "  Size: differs 2 of 12; by 2+: 0; new higher 2, lower 0",
    "  Breadth: differs 4 of 12; by 2+: 2; new higher 0, lower 4",
    "  Unknowns: differs 6 of 12; by 2+: 1; new higher 5, lower 1",
    "  Consequence: differs 3 of 12; by 2+: 0; new higher 2, lower 1",
    "  Coupling: differs 1 of 12; by 2+: 1; new higher 1, lower 0",
    "  Authority: differs 5 of 12; by 2+: 0; new higher 3, lower 2",
    "  Options: differs 5 of 12; by 2+: 0; new higher 1, lower 4",
    "per reference band (all 12): ref -> new band counts",
    "  Simple 3 {'Trivial': 0, 'Simple': 0, 'Medium': 3, 'Complex': 0} "
    "script: {'Trivial': 0, 'Simple': 0, 'Medium': 3, 'Complex': 0}",
    "  Medium 5 {'Trivial': 0, 'Simple': 0, 'Medium': 5, 'Complex': 0} "
    "script: {'Trivial': 0, 'Simple': 1, 'Medium': 4, 'Complex': 0}",
    "  Complex 4 {'Trivial': 0, 'Simple': 0, 'Medium': 2, 'Complex': 2} "
    "script: {'Trivial': 0, 'Simple': 0, 'Medium': 2, 'Complex': 2}",
    "new band distribution all 12: "
    "{'Trivial': 0, 'Simple': 0, 'Medium': 10, 'Complex': 2}",
    "ref distribution all 12: {'Trivial': 0, 'Simple': 3, 'Medium': 5, 'Complex': 4}",
    "sums new [9, 10, 10, 10, 11, 11, 12, 13, 13, 13, 15, 18]",
]

CHANGED = (
    "The figures printed by {name} changed. "
    "docs/reference/complexity-rescore-evidence.md quotes them. If you edited a "
    "Labelled set row of docs/reference/complexity-framework.md or band() on "
    "purpose, re-run the script, update the evidence page and the expected lines "
    "in this test together; otherwise the table parser or the tallies broke."
)


def _run(name: str) -> subprocess.CompletedProcess:
    return subprocess.run(
        [sys.executable, str(RESCORE / name)],
        cwd=str(ROOT),
        capture_output=True,
        text=True,
        check=False,
        env={**os.environ, "PYTHONDONTWRITEBYTECODE": "1"},
    )


@pytest.mark.parametrize("name", ["compare.py", "compare-all12.py"])
def test_script_runs_clean(name):
    """Exit 0 and no stderr; this also trips the asserts inside the scripts."""
    result = _run(name)
    assert result.returncode == 0, result.stderr
    assert result.stderr == ""


def test_compare_prints_the_quoted_blind_figures():
    result = _run("compare.py")
    assert result.stdout.splitlines()[-len(COMPARE_TAIL) :] == COMPARE_TAIL, (
        CHANGED.format(name="compare.py")
    )
    items, _ = json.JSONDecoder().raw_decode(result.stdout)
    assert {o["item"] for o in items} == {"323", "545", "826", "463", "703"}


def test_compare_all12_prints_the_quoted_holdout_figures():
    lines = _run("compare-all12.py").stdout.splitlines()
    assert ALL12_BLOCK[0] in lines, CHANGED.format(name="compare-all12.py")
    start = lines.index(ALL12_BLOCK[0])
    assert lines[start:] == ALL12_BLOCK, CHANGED.format(name="compare-all12.py")
