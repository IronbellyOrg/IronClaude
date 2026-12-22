"""The PR template keeps the reviewer-first headings, in this order (issue 1436)."""

from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
TEMPLATE = (ROOT / ".github" / "PULL_REQUEST_TEMPLATE.md").read_text(encoding="utf-8")
WANTED = [
    "Scope in one line",
    "Look at first",
    "Changed areas",
    "Verification",
    "How this meets the acceptance criteria",
    "Related Issues",
    "Changes",
]


def test_reviewer_first_headings_appear_in_order() -> None:
    headings = [x[3:].strip() for x in TEMPLATE.splitlines() if x.startswith("## ")]
    assert headings[:4] == WANTED[:4], headings
    found = iter(headings)  # `in` on an iterator consumes it, so this checks order
    assert all(heading in found for heading in WANTED), headings
