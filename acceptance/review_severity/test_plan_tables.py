"""Historical provenance only, not satisfied by synthetic tables."""

from pathlib import Path

_FIXTURES = Path(__file__).resolve().parents[2] / "tests/skills/fixtures"


def test_ej_fixtures_are_byte_copies_of_the_plan_tables(plan_root):
    for fixture, source in (
        ("review_severity_cap_edits.yaml", "cap-edits.yaml"),
        ("review_severity_sweep_edits.yaml", "sweep-edits.yaml"),
    ):
        plan_copy = plan_root / source
        assert (_FIXTURES / fixture).read_bytes() == plan_copy.read_bytes(), fixture
