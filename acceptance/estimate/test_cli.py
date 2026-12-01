import shutil
from pathlib import Path

import pytest
from click.testing import CliRunner

from acceptance.estimate.inputs import evidence_root
from superclaude.cli.main import main

ESTIMATION = evidence_root()
SNAPSHOT = ESTIMATION / "dataset" / "4ee616f7a807"


def test_estimate_table_is_repeatable_and_matches_stored(tmp_path: Path) -> None:
    # Inspect historical evidence only when this acceptance test actually runs.
    if not SNAPSHOT.is_dir():
        pytest.fail("INCOMPLETE: " + "snapshot folder is absent")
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
