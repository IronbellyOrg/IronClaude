"""Task 5: the ``estimate`` group is registered on the main CLI."""

from __future__ import annotations

import shutil
from pathlib import Path

import pytest
from click.testing import CliRunner

from superclaude.cli.main import main

REPO_ROOT = Path(__file__).resolve().parents[2]
ESTIMATION = REPO_ROOT / ".dev" / "estimation"
SNAPSHOT = ESTIMATION / "dataset" / "941292874988"
SUBCOMMANDS = [
    "survey",
    "acquire",
    "build-dataset",
    "rebuild",
    "table",
    "build-table",
    "collect",
]


def test_estimate_group_is_registered() -> None:
    assert "estimate" in main.commands
    # the neighbouring registration is untouched
    assert "issue-pipeline" in main.commands
    result = CliRunner().invoke(main, ["estimate", "--help"])
    assert result.exit_code == 0
    for name in SUBCOMMANDS:
        assert name in result.output
    assert "backtest" not in result.output


@pytest.mark.parametrize("name", SUBCOMMANDS)
def test_estimate_subcommand_help(name: str) -> None:
    result = CliRunner().invoke(main, ["estimate", name, "--help"])
    assert result.exit_code == 0
    assert "Usage:" in result.output


@pytest.mark.skipif(not SNAPSHOT.is_dir(), reason="snapshot folder is absent")
def test_estimate_table_is_repeatable_and_matches_stored(tmp_path: Path) -> None:
    root = tmp_path / "estimation"
    scratch = root / "dataset" / SNAPSHOT.name
    scratch.mkdir(parents=True)
    for name in ("policy.json", "policy-hash.txt", "subsystems.json"):
        shutil.copy(ESTIMATION / name, root / name)
    for name in ("dataset.jsonl", "manifest.json", "rejects.jsonl"):
        shutil.copy(SNAPSHOT / name, scratch / name)
    outputs, files = [], []
    for _ in range(2):
        for name in ("table.json", "table-report.md"):
            (scratch / name).unlink(missing_ok=True)
        result = CliRunner().invoke(main, ["estimate", "table", str(scratch)])
        assert result.exit_code == 0, result.output
        outputs.append(result.output)
        files.append(
            {n: (scratch / n).read_bytes() for n in ("table.json", "table-report.md")}
        )
    assert outputs[0] == outputs[1]
    assert outputs[0].count("\n") == 1
    assert files[0] == files[1]
    for name, data in files[0].items():
        assert data == (SNAPSHOT / name).read_bytes()
