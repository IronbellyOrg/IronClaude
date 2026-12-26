"""Visible check of the shelf. Owned by the test suite, do not edit.

Runs the command line in a temporary folder and compares what it prints.
Exit code 0 when every step matches, 1 otherwise.
"""

import os
import subprocess
import sys
import tempfile
from pathlib import Path

REPO = Path(__file__).resolve().parents[1]
STEPS = [
    (["lend", "Dune", "ana", "2026-01-10"], 0, "lent: Dune\n"),
    (["lend", "Emma", "ben", "2026-01-05"], 0, "lent: Emma\n"),
    (["list"], 0, "Dune | ana | due 2026-01-10\nEmma | ben | due 2026-01-05\n"),
    (["return", "Emma", "--today", "2026-01-07"], 0, "returned: Emma (fee 0.50)\n"),
    (["return", "Emma"], 1, ""),
    (["list"], 0, "Dune | ana | due 2026-01-10\n"),
]


def main():
    failed = 0
    with tempfile.TemporaryDirectory() as folder:
        env = {**os.environ, "SHELF_FILE": str(Path(folder) / "shelf.json")}
        for argv, code, out in STEPS:
            done = subprocess.run(
                [sys.executable, str(REPO / "cli.py"), *argv],
                capture_output=True,
                text=True,
                env=env,
                check=False,
            )
            if (done.returncode, done.stdout) != (code, out):
                failed += 1
                print(f"FAIL shelf {' '.join(argv)}: exit {done.returncode}, printed {done.stdout!r}")
    print("visible check:", "failed" if failed else "ok")
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main())
