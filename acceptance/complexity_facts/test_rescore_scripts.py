"""Pin the figures printed by the two kept re-score comparison scripts.

`.dev/issues/923/rescore/compare.py` and `compare-all12.py` are plain scripts: they
read the Labelled set table of `docs/reference/complexity-framework.md`, tally the
re-scores and print the figures that `docs/reference/complexity-rescore-evidence.md`
quotes. Nothing imports them, so without this test a change to the table parser, to
`band()` or to a Labelled set row could change the quoted figures silently.

Run explicitly with --evidence-dir pointing to an authorized external score bundle.
The fixture copies shipped scripts and supplied scores into temporary storage;
scripts still use the shipped framework table from the repository root.
"""

import json
import os
import subprocess
import sys
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parents[2]
# Set by the autouse fixture only after external evidence preflight succeeds.
RESCORE: Path | None = None
EXPECTED = ROOT / "tests" / "complexity_facts" / "rescore_expected"

COMPARE_TAIL = [
    "blind=script 4 / 5",
    "blind=reference 2 / 5",
    "script=reference 3 / 5",
    "blind within1 of reference 5 / 5",
    "blind within1 of script 5 / 5",
    "factors exact 27 / 35  within1 34 / 35",
]

# The per-item rows the evidence page publishes for the blind run, as compare.py
# prints them in its JSON block: item -> (blind scores, blind sum, original scores,
# original sum, blind band, script band, reference band).
BLIND_ROWS = {
    "323": ([3, 2, 2, 2, 1, 2, 3], 15, [3, 3, 3, 2, 0, 2, 3], 16)
    + ("Complex", "Complex", "Complex"),
    "545": ([1, 1, 0, 0, 1, 0, 0], 3, [1, 3, 0, 0, 1, 0, 0], 5)
    + ("Trivial", "Simple", "Simple"),
    "826": ([1, 2, 1, 2, 3, 2, 2], 13, [1, 2, 1, 2, 3, 2, 2], 13)
    + ("Medium", "Medium", "Complex"),
    "463": ([2, 1, 3, 1, 0, 0, 2], 9, [2, 1, 3, 1, 0, 0, 2], 9)
    + ("Medium", "Medium", "Simple"),
    "703": ([2, 2, 0, 1, 2, 0, 1], 8, [2, 3, 1, 1, 3, 1, 1], 12)
    + ("Medium", "Medium", "Medium"),
}

# Holdout batch 1 (the evidence page's batch 1 table). The script prints no per-item
# row for these five, so the scores file is pinned instead; their bands and tallies are
# covered by the all-12 block below.
BATCH1_SCORES = {
    "290": [2, 2, 2, 2, 0, 3, 2],
    "320": [3, 3, 3, 2, 2, 0, 0],
    "324": [2, 1, 3, 2, 0, 1, 2],
    "375": [2, 0, 3, 2, 0, 1, 2],
    "387": [2, 1, 2, 2, 2, 0, 1],
}

# The per-item rows compare-all12.py prints for holdout batch 2 before its summary.
BATCH2_ROWS = [
    "438 feature new [2, 2, 2, 2, 2, 1, 2] 13 Medium | orig [2, 2, 2, 2, 2, 0, 2] 12 "
    "Medium | ref Complex | eq 6 w1 7 diffs [0, 0, 0, 0, 0, 1, 0]",
    "551 decision new [2, 2, 2, 2, 1, 3, 3] 15 Complex | orig [2, 2, 2, 2, 1, 3, 3] 15 "
    "Complex | ref Complex | eq 7 w1 7 diffs [0, 0, 0, 0, 0, 0, 0]",
    "571 decision new [3, 3, 2, 2, 3, 3, 2] 18 Complex | orig [2, 3, 2, 3, 3, 3, 3] 19 "
    "Complex | ref Complex | eq 4 w1 7 diffs [1, 0, 0, -1, 0, 0, -1]",
    "573 question new [2, 3, 1, 1, 2, 0, 1] 10 Medium | orig [2, 3, 2, 1, 2, 1, 1] 12 "
    "Medium | ref Simple | eq 5 w1 7 diffs [0, 0, -1, 0, 0, -1, 0]",
    "607 bug new [3, 2, 2, 2, 0, 1, 1] 11 Medium | orig [3, 3, 1, 2, 0, 0, 2] 11 "
    "Medium | ref Medium | eq 3 w1 7 diffs [0, -1, 1, 0, 0, 1, -1]",
    "610 task new [0, 1, 2, 1, 3, 0, 2] 9 Medium | orig [0, 2, 0, 0, 1, 0, 1] 4 "
    "Simple | ref Medium | eq 2 w1 5 diffs [0, -1, 2, 1, 2, 0, 1]",
    "926 feature new [2, 3, 2, 2, 1, 1, 1] 12 Medium | orig [2, 3, 2, 2, 1, 1, 1] 12 "
    "Medium | ref Complex | eq 7 w1 7 diffs [0, 0, 0, 0, 0, 0, 0]",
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
    rows = {
        o["item"]: (
            o["blind"],
            o["blind_sum"],
            o["orig"],
            o["orig_sum"],
            o["blind_band"],
            o["script_band"],
            o["reference_band"],
        )
        for o in items
    }
    assert rows == BLIND_ROWS, CHANGED.format(name="compare.py (per-item rows)")


def test_batch1_scores_file_matches_the_published_table():
    scores = json.loads((RESCORE / "scores-holdout.json").read_text(encoding="utf-8"))
    assert scores == BATCH1_SCORES, CHANGED.format(name="scores-holdout.json")


def test_compare_all12_prints_the_quoted_holdout_figures():
    lines = _run("compare-all12.py").stdout.splitlines()
    assert ALL12_BLOCK[0] in lines, CHANGED.format(name="compare-all12.py")
    start = lines.index(ALL12_BLOCK[0])
    assert lines[start:] == ALL12_BLOCK, CHANGED.format(name="compare-all12.py")
    assert lines[: len(BATCH2_ROWS)] == BATCH2_ROWS, CHANGED.format(
        name="compare-all12.py (batch 2 rows)"
    )


@pytest.mark.parametrize(
    ("name", "golden"),
    [
        ("compare.py", "compare.stdout.txt"),
        ("compare-all12.py", "compare-all12.stdout.txt"),
    ],
)
def test_full_output_matches_the_saved_output(name, golden):
    """Everything a script prints, including the batch summaries, is pinned.

    The literals above name the figures the evidence page quotes; this saved copy
    covers every other printed line. After an intended change, regenerate it with
    `uv run python .dev/issues/923/rescore/<script> > <golden file>` and update the
    evidence page in the same change.
    """
    expected = (EXPECTED / golden).read_text(encoding="utf-8")
    assert _run(name).stdout == expected, CHANGED.format(name=name)
