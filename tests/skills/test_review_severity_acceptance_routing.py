"""Acceptance preflight controls, not historical byte-copy evidence."""

import runpy
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parents[2]
ACCEPTANCE = ROOT / "acceptance/review_severity"


@pytest.mark.parametrize("supplied", [None, "empty", "checkout", "missing", "symlink"])
def test_plan_acceptance_requires_external_tables(supplied, tmp_path):
    configure = runpy.run_path(str(ACCEPTANCE / "conftest.py"))["pytest_configure"]
    link = tmp_path / "link"
    if supplied == "symlink":
        link.symlink_to(tmp_path, target_is_directory=True)
    value = {
        None: None,
        "empty": str(tmp_path),
        "checkout": str(ROOT),
        "missing": str(tmp_path / "missing"),
        "symlink": str(link),
    }[supplied]

    class Config:
        def getoption(self, name):
            assert name == "--evidence-dir"
            return value

    with pytest.raises(pytest.UsageError, match="INCOMPLETE"):
        configure(Config())


def test_plan_comparison_rejects_different_bytes(tmp_path):
    compare = runpy.run_path(str(ACCEPTANCE / "test_plan_tables.py"))[
        "test_ej_fixtures_are_byte_copies_of_the_plan_tables"
    ]
    # Deliberately invalid synthetic data tests rejection, never provenance.
    (tmp_path / "cap-edits.yaml").write_bytes(b"not authentic plan bytes\n")
    with pytest.raises(AssertionError, match="review_severity_cap_edits.yaml"):
        compare(tmp_path)
