"""Synthetic routing controls, never historical acceptance.

The original published-figure checks live in acceptance/complexity_facts and
require an explicit authorized external bundle. No checkout .dev inputs here.
"""

import os
import subprocess
import sys
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parents[2]
ACCEPTANCE = ROOT / "acceptance/complexity_facts"


def _acceptance(*args):
    return subprocess.run(
        [sys.executable, "-m", "pytest", str(ACCEPTANCE), *map(str, args), "-q"],
        cwd=ROOT,
        env=os.environ.copy(),
        capture_output=True,
        text=True,
        check=False,
    )


@pytest.mark.parametrize(
    "kind", ["unspecified", "missing", "empty", "checkout", "ancestor", "symlink"]
)
def test_historical_acceptance_requires_external_evidence(tmp_path, kind):
    args = []
    if kind != "unspecified":
        directory = tmp_path / "evidence"
        if kind in {"empty", "symlink"}:
            directory.mkdir()
        if kind == "symlink":
            (directory / "linked").symlink_to(ROOT, target_is_directory=True)
        if kind == "checkout":
            directory = ROOT
        if kind == "ancestor":
            directory = ROOT.parent
        args = ["--evidence-dir", directory]
    result = _acceptance(*args)
    assert result.returncode == 4
    assert "INCOMPLETE:" in result.stdout + result.stderr
    assert "passed" not in result.stdout


def test_synthetic_layout_collects_but_does_not_certify_history(tmp_path):
    for name in ("scores-blind.json", "scores-holdout.json", "scores-holdout-b.json"):
        (tmp_path / name).write_text("SYNTHETIC NOT HISTORICAL EVIDENCE")
    result = _acceptance("--evidence-dir", tmp_path, "--collect-only")
    assert result.returncode == 0, result.stdout + result.stderr
    assert "test_batch1_scores_file_matches_the_published_table" in result.stdout
    assert "test_full_output_matches_the_saved_output" in result.stdout
    assert "7 tests collected" in result.stdout
    assert "passed" not in result.stdout
