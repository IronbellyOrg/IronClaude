import shutil

import pytest

from acceptance.estimate.inputs import evidence_root
from superclaude.cli.estimate import table as tb

ESTIMATION = evidence_root()
STORED_SNAPSHOT = ESTIMATION / "dataset" / "941292874988"


def test_the_promoted_table_rebuilds_the_stored_snapshot_files_byte_for_byte(tmp_path):
    if not (STORED_SNAPSHOT / "dataset.jsonl").is_file():
        pytest.fail(
            "INCOMPLETE: " + "the snapshot 941292874988 is not in this checkout"
        )
    root = tmp_path / "estimation"
    folder = root / "dataset" / STORED_SNAPSHOT.name
    folder.mkdir(parents=True)
    for name in ("policy.json", "policy-hash.txt", "subsystems.json"):
        shutil.copy(ESTIMATION / name, root / name)
    for name in ("manifest.json", "dataset.jsonl"):
        shutil.copy(STORED_SNAPSHOT / name, folder / name)
    tb.run(folder)
    for name in ("table.json", "table-report.md"):
        assert (folder / name).read_bytes() == (STORED_SNAPSHOT / name).read_bytes(), (
            name
        )
