"""The submodule observation script runs every case and cleans up (issue 1442)."""

from __future__ import annotations

import os
import subprocess
import sys
from pathlib import Path

SCRIPT = Path(__file__).resolve().parents[2] / "scripts" / "dev_submodule_probe.py"


def test_every_case_prints_a_result_and_the_tmpdir_is_gone(tmp_path):
    done = subprocess.run(
        [sys.executable, str(SCRIPT)],
        capture_output=True,
        text=True,
        env={**os.environ, "TMPDIR": str(tmp_path), "PYTHONDONTWRITEBYTECODE": "1"},
        timeout=600,
    )
    assert done.returncode == 0, done.stdout[-2000:] + done.stderr
    blocks = done.stdout.split("\n=== ")
    for number in range(1, 23):
        case = f"C{number:02d}"
        body = [b for b in blocks if b.startswith(f"{case}: ")]
        assert len(body) == 1 and ("\nexit " in body[0] or "\nls " in body[0]), case
        assert f"\n=== {case} done\n" in done.stdout, case
    tmp = Path(done.stdout.split("TMPDIR ", 1)[1].split("\n", 1)[0])
    assert tmp.parent == tmp_path
    assert not tmp.exists()
