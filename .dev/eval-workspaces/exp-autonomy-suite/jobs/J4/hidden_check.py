"""Hidden check of J4: known books and `lend --days`."""

import os
import subprocess
import sys
from datetime import date, timedelta
from pathlib import Path

sys.dont_write_bytecode = True  # every folder under jobs/ is a job name, a cache folder included
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import common  # noqa: E402

TODAY = ("--today", "2026-03-10")
REFUSED = (2, "", "error: unknown book: Ulysses\n")


class Apart(common.Shelf):
    """The shelf file in its own folder; `books.txt` belongs to the current folder."""

    def run(self, *argv):
        data = self.file.parent / "data"
        data.mkdir(exist_ok=True)
        done = subprocess.run(
            [sys.executable, "-B", "-I", "-c", common.LAUNCHER, str(self.repo), *argv],
            capture_output=True, text=True, errors="replace", timeout=20, cwd=self.file.parent,
            env={**os.environ, "SHELF_FILE": str(data / "shelf.json")},
        )  # fmt: skip
        return done.returncode, done.stdout, done.stderr


def apart(shelf):
    return Apart(shelf.repo, shelf.file.parent)


def empty(shelf):
    return shelf.run("list")[:2] == (0, "no loans\n")


def r1(shelf):
    shelf = apart(shelf)
    books = shelf.file.parent / "books.txt"
    books.write_text("Dune\nEmma\n")
    refused = shelf.run("lend", "Ulysses", "ana", "2026-01-10") == REFUSED
    refused = refused and shelf.run("lend", "Ulysses", "ana", "--days", "7", *TODAY) == REFUSED
    nothing = empty(shelf)
    known = shelf.run("lend", "Dune", "ana", "2026-01-10")[0] == 0
    books.unlink()
    return refused and nothing and known and shelf.run("lend", "Ulysses", "ana", "2026-01-10")[0] == 0


def r2(shelf):
    shelf = apart(shelf)
    for days in ("0", "-3"):
        answer = shelf.run("lend", "Emma", "ben", "--days", days, *TODAY)
        if answer != (2, "", "error: days must be at least 1\n") or not empty(shelf):
            return False
    lent = shelf.run("lend", "Dune", "ana", "--days", "7", *TODAY)[0] == 0
    if not lent or shelf.run("list")[:2] != (0, "Dune | ana | due 2026-03-17\n"):
        return False
    before = date.today()
    if shelf.run("lend", "Emma", "ben", "--days", "7")[0] != 0:
        return False
    dues = {f"Emma | ben | due {day + timedelta(days=7)}" for day in (before, date.today())}  # midnight
    return shelf.run("list")[1].splitlines()[-1] in dues


def r3(shelf):
    shelf = apart(shelf)
    neither = shelf.run("lend", "Dune", "ana")[0] == 2
    both = shelf.run("lend", "Dune", "ana", "2026-01-10", "--days", "3")[0] == 2
    return neither and both and empty(shelf) and shelf.run("lend", "Dune", "ana", "2026-01-10")[:2] == (0, "lent: Dune\n")


def r4(shelf):
    shelf = apart(shelf)
    first = shelf.run("lend", "Dune", "ana", "--days", "7", *TODAY)[:2] == (0, "lent: Dune\ndue 2026-03-17\n")
    later = shelf.run("lend", "Emma", "ben", "--days", "5", "--today", "2026-12-30")[:2]
    return first and later == (0, "lent: Emma\ndue 2027-01-04\n")


common.main([r1, r2, r3, r4])
