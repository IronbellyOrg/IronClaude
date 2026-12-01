"""Authentic private-name check, explicit external evidence only."""

import re
from pathlib import Path

import pytest

from acceptance.estimate.inputs import evidence_root

ROOT = Path(__file__).resolve().parents[2]
PAGE = ROOT / "docs/developer-guide/branch-protection-multi-repo.md"
SUMMARY = evidence_root() / "evidence/issue-838-summary.md"


def private_repo_names():
    if not SUMMARY.is_file():
        pytest.fail("INCOMPLETE: issue 838 summary is required")
    text = SUMMARY.read_text(encoding="utf-8")
    start = text.index("Clay's answer for this story")
    found = re.search(r"all with Clay admin: (.+?)\. That list", text[start:])
    return [name.strip() for name in found.group(1).split(",")]


def test_no_real_private_repo_name_is_written_in_a_tracked_file():
    names = private_repo_names()
    assert len(names) == 17
    files = [PAGE, ROOT / "scripts" / "apply_org_rulesets.py"]
    files += sorted(
        p for p in (ROOT / "tests" / "org_rulesets").iterdir() if p.is_file()
    )
    for path in files:
        text = path.read_text(encoding="utf-8", errors="ignore").lower()
        for name in names:
            assert name.lower() not in text, f"{name} in {path.name}"
