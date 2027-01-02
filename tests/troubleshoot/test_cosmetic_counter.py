"""T8 cosmetic counter — R-08 acceptance test. Harness §3 T8."""

from __future__ import annotations

from pathlib import Path

import pytest

from tests.troubleshoot._procedures import cosmetic_counter

FIX = Path(__file__).parent / "fixtures" / "counters" / "cosmetic-log.txt"


def test_cosmetic_counter_fires_exempts_and_resets() -> None:
    """R-08: fires at 5, 14, 19; exempts ls/Write/job-log; resets on source Read."""
    lines = [ln for ln in FIX.read_text().splitlines() if ln.strip()]
    assert cosmetic_counter(lines, "out/") == [5, 14, 19], lines


_FOUR = ["Read out/REPORT.md.draft"] * 4


@pytest.mark.parametrize(
    ("extra", "fired"),
    [
        ("Bash src/a.sh", []),
        ("Bash out/REPORT.md.draft", [6]),
        ("Read out/job-1.md", [6]),
    ],
    ids=["bash-source-read-resets", "bash-output-read-keeps-count", "job-md-exempt"],
)
def test_cosmetic_counter_bash_and_job_md(extra: str, fired: list[int]) -> None:
    assert cosmetic_counter([*_FOUR, extra, _FOUR[0]], "out/") == fired


@pytest.mark.parametrize(
    ("command", "fired"),
    [
        ("cat out/REPORT.md.draft", [6]),
        ("ls out/", [6]),
        ("cat src/a.sh out/x", []),
        ("cat out/x setup.py", []),
    ],
    ids=["cat-output", "ls-output", "source-and-output", "source-without-slash"],
)
def test_cosmetic_counter_reads_bash_commands(command: str, fired: list[int]) -> None:
    assert cosmetic_counter([*_FOUR, f"Bash {command}", _FOUR[0]], "out/") == fired


@pytest.mark.parametrize(
    "command",
    [
        "head -n 5 out/x",
        "grep foo out/x",
        "sed -n 1,5p out/x",
        "stat -c %Y out/x",
        "cat out/x | head -5",
        "cat out/x 2>/dev/null",
        "cat out/x 2>&1",
        "cat out/x > out/y",
        "ls",
        "ls src/",
        "date -u",
    ],
)
def test_cosmetic_counter_keeps_count_without_a_source_read(command: str) -> None:
    assert cosmetic_counter([*_FOUR, f"Bash {command}", _FOUR[0]], "out/") == [6]


@pytest.mark.parametrize("command", ["grep foo src/a.sh", "head -n 5 src/a.sh"])
def test_cosmetic_counter_resets_on_a_source_read_with_options(command: str) -> None:
    assert cosmetic_counter([*_FOUR, f"Bash {command}", _FOUR[0]], "out/") == []
