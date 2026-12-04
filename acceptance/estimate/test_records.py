from pathlib import Path

import pytest

from acceptance.estimate.inputs import evidence_root
from superclaude.cli.estimate import acquire, records

ESTIMATION = evidence_root()
FLAG = "complexity-field-not-proven-at-create"


def test_stored_issue_289_is_not_proven_at_create():
    # Historical acceptance must not prevent deterministic tests from collecting.
    raw = sorted((ESTIMATION / "dataset").glob("*/raw/IronbellyOrg__IronClaude"))
    stored = raw[0] if raw else Path("/nonexistent")
    if not (stored / "index").is_dir():
        pytest.fail("INCOMPLETE: " + "the stored raw data is not present")
    if not any((stored / "issues").glob("*.json")) or not any(
        (stored / "timeline").glob("timeline-289-*.json")
    ):
        pytest.fail("INCOMPLETE: issue 289 issue and timeline pages are required")
    issue_289 = next(
        (i for i in acquire.load_pages(stored, "issues") if i.get("number") == 289),
        None,
    )
    if issue_289 is None:
        pytest.fail("INCOMPLETE: issue 289 is absent from supplied raw pages")
    timeline = acquire.load_pages(stored, "timeline", "timeline-289-")
    assert records.create_time_complexity(issue_289, timeline) == (None, FLAG)
