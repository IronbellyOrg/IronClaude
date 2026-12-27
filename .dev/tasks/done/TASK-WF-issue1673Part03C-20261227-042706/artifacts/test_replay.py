"""The replay counts a saved folder that was not read completely, and only that one."""

import json
import subprocess
import sys
from pathlib import Path


def test_replay_reports_incomplete_folders(tmp_path):
    (tmp_path / "issue-1-timeline").mkdir()  # no end record
    done = tmp_path / "issue-2-timeline"
    done.mkdir()
    end = {"state": "complete", "reason": "ok", "pages": 0, "list": True}
    (done / "end.json").write_text(json.dumps(end), encoding="utf-8")

    script = Path(__file__).with_name("replay.py")
    out = subprocess.run(
        [sys.executable, str(script), str(tmp_path)],
        capture_output=True,
        text=True,
        check=True,
    ).stdout.splitlines()

    assert out[:3] == [
        "issue: folders 2, events 0, refused 0",
        "  folders not read completely 1",
        "  incomplete (no_end_record): 1",
    ]
