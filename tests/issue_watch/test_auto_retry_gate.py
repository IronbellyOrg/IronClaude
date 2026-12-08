"""Coupling test for the retry gate ``launch.AUTO_RETRY_ALLOWED`` (W11).

Modelled on the test that guards ``launch.GOVERNED_LEVELS_ALLOWED``
(``tests/hooks/test_launch_level_observations.py``). The gate may be True only when
``docs/designs/issue-watcher-live-test.md`` exists and records a PASS for each of U1, U2
and U9 (the live-test steps of the design). While the gate is False nothing is required.
That file does not exist yet, so a commit that flips the gate fails this test.
"""

from __future__ import annotations

import re
from pathlib import Path

import pytest

from superclaude.cli.issue_watch import launch

LIVE_TEST_DOC = (
    Path(__file__).resolve().parents[2]
    / "docs"
    / "designs"
    / "issue-watcher-live-test.md"
)
REQUIRED_STEPS = ("U1", "U2", "U9")


def _records_pass(line: str, step: str) -> bool:
    """A recorded result: the step id, then PASS or PASSED right after it (list marks,
    bold marks, ``:``, ``-`` and ``|`` may sit between). A line such as
    ``U1: FAIL (expected PASS)`` mentions PASS but records a FAIL, so it does not count."""
    return bool(re.match(rf"^[\s>*_`|-]*{step}\b[\s:|*_`-]*PASS(?:ED)?\b", line))


def _missing_results(doc: Path) -> list[str]:
    """Steps of ``REQUIRED_STEPS`` with no line that records a PASS for the step."""
    if not doc.is_file():
        return list(REQUIRED_STEPS)
    lines = doc.read_text(encoding="utf-8").splitlines()
    return [
        step
        for step in REQUIRED_STEPS
        if not any(_records_pass(line, step) for line in lines)
    ]


def _assert_gate_coupling(gate: bool, doc: Path) -> None:
    """The retry gate may be True only when the live-test file records U1, U2 and U9."""
    if not gate:
        return
    missing = _missing_results(doc)
    assert not missing, (
        f"AUTO_RETRY_ALLOWED is True but {doc.name} lacks a recorded PASS for {missing}"
    )


def test_gate_stays_closed_and_the_rule_holds():
    assert launch.AUTO_RETRY_ALLOWED is False
    _assert_gate_coupling(launch.AUTO_RETRY_ALLOWED, LIVE_TEST_DOC)


def test_gate_true_without_the_live_test_file_fails_as_designed(monkeypatch, tmp_path):
    """The failure is the design: this is what a commit flipping the gate would hit.

    It uses a path that does not exist, not the repository's live-test file, so it
    keeps passing once that file is written and records U1, U2 and U9.
    """
    monkeypatch.setattr(launch, "AUTO_RETRY_ALLOWED", True)
    missing = tmp_path / "issue-watcher-live-test.md"
    assert not missing.exists()
    with pytest.raises(AssertionError, match="U1.*U2.*U9"):
        _assert_gate_coupling(launch.AUTO_RETRY_ALLOWED, missing)


def test_gate_true_passes_only_with_a_pass_for_each_step(tmp_path):
    doc = tmp_path / "live-test.md"
    doc.write_text("U1: PASS\nU2: PASS\n", encoding="utf-8")
    with pytest.raises(AssertionError, match="U9"):
        _assert_gate_coupling(True, doc)
    doc.write_text("U1: PASS\nU2: PASS\nU9: FAIL\n", encoding="utf-8")
    with pytest.raises(AssertionError, match="U9"):
        _assert_gate_coupling(True, doc)
    doc.write_text("U1: PASS\nU2: PASS\nU9: PASS\n", encoding="utf-8")
    _assert_gate_coupling(True, doc)


@pytest.mark.parametrize(
    ("line", "records_pass"),
    [
        ("U1: PASS", True),
        ("- U1: PASSED", True),
        ("| U1 | PASS |", True),
        ("**U1**: PASS", True),
        ("U1: FAIL (expected PASS)", False),
        ("U1: FAILED, not PASS", False),
        ("expected U1 to PASS", False),
        ("U10: PASS", False),
    ],
)
def test_only_a_line_that_records_a_pass_for_the_step_counts(line, records_pass):
    assert _records_pass(line, "U1") is records_pass
