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


def _missing_results(doc: Path) -> list[str]:
    """Steps of ``REQUIRED_STEPS`` with no line that names the step and says PASS."""
    if not doc.is_file():
        return list(REQUIRED_STEPS)
    lines = doc.read_text(encoding="utf-8").splitlines()
    return [
        step
        for step in REQUIRED_STEPS
        if not any(
            re.search(rf"\b{step}\b", line) and re.search(r"\bPASS(ED)?\b", line)
            for line in lines
        )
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


def test_gate_true_without_the_live_test_file_fails_as_designed(monkeypatch):
    """The failure is the design: this is what a commit flipping the gate would hit."""
    monkeypatch.setattr(launch, "AUTO_RETRY_ALLOWED", True)
    assert not LIVE_TEST_DOC.exists()  # this task does not create it
    with pytest.raises(AssertionError, match="U1.*U2.*U9"):
        _assert_gate_coupling(launch.AUTO_RETRY_ALLOWED, LIVE_TEST_DOC)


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
