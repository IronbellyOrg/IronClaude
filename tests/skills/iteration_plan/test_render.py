"""render.py: owner-facing names and times; a bare issue number and an em dash are rejected."""

import sys
from pathlib import Path

import pytest

SKILL = (
    Path(__file__).resolve().parents[3]
    / "src"
    / "superclaude"
    / "skills"
    / "sc-iteration-plan-protocol"
)
sys.path.insert(0, str(SKILL / "scripts"))
from lib import render  # noqa: E402

GOOD_ISSUE = "sample-org/web #5 (Fix the login)"
GOOD_PR = "sample-org/web PR 9 (Add the login)"


def test_proper_references_pass_and_are_built_by_the_helpers():
    assert render.issue_ref("sample-org/web", 5, "Fix  the\nlogin") == GOOD_ISSUE
    assert render.pr_ref("sample-org/web", 9, "Add the login") == GOOD_PR
    assert (
        render.check_text(f"See {GOOD_ISSUE} and {GOOD_PR}.")
        == f"See {GOOD_ISSUE} and {GOOD_PR}."
    )


@pytest.mark.parametrize(
    "text",
    [
        "#5",
        "issue #5 is open",
        "by #7 (the fix)",
        f"{GOOD_ISSUE} is blocked by #7",  # a good reference in the same line does not excuse the bare one
        f"#7 comes before {GOOD_ISSUE}",
        f"{GOOD_PR} follows PR 3",
        "PR 3",
        "web #5 (no owner in the repository name)",
    ],
)
def test_a_bare_number_is_rejected_even_beside_a_good_reference(text):
    with pytest.raises(render.RenderError):
        render.check_text(text)


@pytest.mark.parametrize("dash", [render.EM_DASH, render.EN_DASH])
def test_a_wide_dash_is_rejected(dash):
    with pytest.raises(render.RenderError, match="dash"):
        render.check_text(f"left{dash}right")
    assert render.check_text("left-right") == "left-right"


def test_time_is_shown_in_the_configured_zone_with_its_label():
    assert (
        render.time_label("2026-07-01T12:00:00Z", "Europe/Lisbon")
        == "2026-07-01 13:00 WEST (Europe/Lisbon)"
    )
    assert (
        render.time_label("2026-12-12T12:00:00Z", "Europe/Lisbon")
        == "2026-12-12 12:00 WET (Europe/Lisbon)"
    )
