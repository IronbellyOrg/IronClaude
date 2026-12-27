"""The usage page names every subcommand that ``superclaude dev-archive --help`` lists."""

from __future__ import annotations

from pathlib import Path

from click.testing import CliRunner

from superclaude.cli.main import main

ROOT = Path(__file__).resolve().parents[2]
PAGE = ROOT / "docs/developer-guide/dev-archive.md"
INDEX = ROOT / "docs/developer-guide/documentation-index.md"


def subcommands() -> list[str]:
    out = CliRunner().invoke(main, ["dev-archive", "--help"]).output
    rows = out.split("Commands:\n", 1)[1].splitlines()
    return [row.split()[0] for row in rows if row.startswith("  ")]


def missing(page: str) -> list[str]:
    """The subcommands that the page never names as ``superclaude dev-archive <name>``."""
    return [n for n in subcommands() if f"`superclaude dev-archive {n}`" not in page]


def test_the_page_documents_every_subcommand():
    assert sorted(subcommands()) == [
        "clean",
        "list",
        "pack",
        "plan",
        "read",
        "restore",
        "search",
    ]
    assert missing(PAGE.read_text(encoding="utf-8")) == []


def test_a_subcommand_removed_from_the_page_is_reported():
    page = PAGE.read_text(encoding="utf-8")
    for name in subcommands():
        assert missing(page.replace(f"`superclaude dev-archive {name}`", "")) == [name]


def test_the_documentation_index_lists_the_page():
    assert "(dev-archive.md)" in INDEX.read_text(encoding="utf-8")
