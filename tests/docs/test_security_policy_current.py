"""SECURITY.md must describe this project and its own reporting channel (issue 1788)."""

import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
TEXT = (ROOT / "SECURITY.md").read_text(encoding="utf-8")


def test_names_this_project_and_one_reporting_channel():
    assert "ironclaude" in TEXT.lower()
    assert "https://github.com/IronbellyOrg/IronClaude/security/advisories/new" in TEXT


def test_sends_nobody_elsewhere():
    assert "SuperClaude-Org" not in TEXT
    assert not re.search(r"[\w.+-]+@[\w-]+\.[a-z]{2,}", TEXT)


def test_relative_links_resolve():
    for target in re.findall(r"\]\((?!https?://|#)([^)]+)\)", TEXT):
        assert (ROOT / target.split("#")[0]).exists(), target


def test_package_links_point_at_this_repository():
    urls = (ROOT / "pyproject.toml").read_text(encoding="utf-8")
    urls = urls.split("[project.urls]")[1].split("\n[")[0]
    assert urls.count("github.com/IronbellyOrg/IronClaude") == 4
    assert "SuperClaude-Org" not in urls
