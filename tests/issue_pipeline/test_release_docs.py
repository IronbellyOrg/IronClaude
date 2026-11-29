"""The FU-1 design states the release and approver limits (issue 698)."""

from __future__ import annotations

from pathlib import Path

FU1 = Path(__file__).resolve().parents[2] / "docs" / "designs" / "issue-pipeline-fu1.md"
SEATBELT = "RELEASE-SEATBELT: the launch-level guard is a text match, not a control"
APPROVER_RULE = "APPROVER-RULE: approvers file only"


def test_fu1_states_the_release_and_approver_limits() -> None:
    text = FU1.read_text(encoding="utf-8")
    lines = [line.strip() for line in text.splitlines()]
    assert SEATBELT in lines
    assert APPROVER_RULE in lines
    assert "same login" in text
