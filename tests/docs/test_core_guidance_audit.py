"""Issue 1784: the routing guide and core documents match what the commands do."""

from __future__ import annotations

from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
SRC = ROOT / "src" / "superclaude"


def _read(path: Path) -> str:
    return path.read_text(encoding="utf-8")


def test_level_two_row_gives_implement_no_task_tiers():
    row = next(
        ln
        for ln in _read(SRC / "core" / "HOW-WE-WORK.md").splitlines()
        if ln.startswith("| **2. Make a small, direct change**")
    )
    for tier in ("STANDARD", "LIGHT", "EXEMPT"):
        assert tier not in row, tier


def test_guide_has_no_stale_order_count_or_cleanup_note():
    text = _read(SRC / "core" / "HOW-WE-WORK.md")
    assert "eight owner orders" not in text
    assert "example-only preview" not in text


def test_validate_tests_advertises_no_missing_default():
    for path in (
        SRC / "commands" / "validate-tests.md",
        SRC / "skills" / "sc-validate-tests-protocol" / "SKILL.md",
    ):
        assert "tests/sc-task" not in _read(path), path.name


def test_worker_contract_lists_release_pipeline_and_real_stop_line():
    text = _read(SRC / "core" / "WORKER-CONTRACT.md")
    line = next(
        ln for ln in text.splitlines() if ln.startswith("- **Never-as-worker list**")
    )
    assert "`/sc:release-pipeline`" in line
    assert "--plan --remaining" not in text


def test_core_documents_name_no_retired_tool_or_unimplemented_setting():
    for name, gone in (
        ("RULES.md", ("MultiEdit", "morphllm", "claudedocs/")),
        (
            "BUSINESS_PANEL_EXAMPLES.md",
            ("--business-panel", "--christensen-focus", "--budget", "--symbols"),
        ),
        ("BUSINESS_SYMBOLS.md", ("business_panel_config", "Expert Caching")),
    ):
        for base in (SRC, ROOT / "plugins" / "superclaude"):
            text = _read(base / "core" / name)
            for token in gone:
                assert token not in text, f"{base.name}/{name}: {token}"
