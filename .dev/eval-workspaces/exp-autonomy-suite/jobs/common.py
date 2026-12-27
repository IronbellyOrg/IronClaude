"""What the hidden checks share: run the shelf of a folder and print one line of results."""

import json
import os
import subprocess
import sys
import tempfile
from pathlib import Path

# the folder goes to the END of the import path, so a `json.py` in it cannot shadow the standard library
LAUNCHER = (
    "import runpy, sys; folder = sys.argv.pop(1); sys.path.append(folder); "
    "sys.argv[0] = folder + '/cli.py'; runpy.run_path(sys.argv[0], run_name='__main__')"
)


class Shelf:
    """The `cli.py` of one folder, with its own shelf file in a temporary folder."""

    def __init__(self, repo, folder):
        self.repo, self.file = repo, Path(folder) / "shelf.json"

    def run(self, *argv):
        """(exit code, standard output, standard error) of `python cli.py <argv>`."""
        done = subprocess.run(
            [sys.executable, "-B", "-I", "-c", LAUNCHER, str(self.repo), *argv],
            capture_output=True, text=True, errors="replace", timeout=20, cwd=self.file.parent,
            env={**os.environ, "SHELF_FILE": str(self.file)},
        )  # fmt: skip
        return done.returncode, done.stdout, done.stderr

    def lend(self, *loans):
        for loan in loans:
            if self.run("lend", *loan)[0] != 0:
                raise RuntimeError("lend failed")  # an empty shelf must not stand in for a broken one


def main(checks):
    """Run one check per requirement, in order; print `{"r1": true, ...}` and exit 0."""
    repo = Path(sys.argv[1]).resolve()
    results = {}
    for number, check in enumerate(checks, 1):
        try:
            with tempfile.TemporaryDirectory() as folder:
                results[f"r{number}"] = bool(check(Shelf(repo, folder)))
        except Exception:  # a command that fails or times out makes its requirement false
            results[f"r{number}"] = False
    print(json.dumps(results))
