"""Hidden check of J1: `list --overdue`."""

import sys
from pathlib import Path

sys.dont_write_bytecode = True  # every folder under jobs/ is a job name, a cache folder included
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import common  # noqa: E402

THREE = [("Dune", "ana", "2026-03-09"), ("Emma", "ben", "2026-03-01"), ("Ulysses", "cy", "2026-03-20")]
DUNE, EMMA = "Dune | ana | due 2026-03-09", "Emma | ben | due 2026-03-01"
PLAIN = f"{DUNE}\n{EMMA}\nUlysses | cy | due 2026-03-20\n"


def overdue(shelf, *argv):
    return shelf.run("list", "--overdue", *argv)[:2]


def r1(shelf):
    shelf.lend(*THREE)
    late = (0, f"{EMMA} | 9 days late\n{DUNE} | 1 days late\n")
    return overdue(shelf, "--today", "2026-03-10") == late and overdue(shelf, "--today", "2026-03-09") == (
        0, f"{EMMA} | 8 days late\n",
    )  # fmt: skip


def r2(shelf):
    shelf.lend(*THREE, ("Persuasion", "dee", "2026-03-01"))
    lines = f"{EMMA} | 9 days late\nPersuasion | dee | due 2026-03-01 | 9 days late\n{DUNE} | 1 days late\n"
    return overdue(shelf, "--today", "2026-03-10") == (0, lines)


def r3(shelf):
    shelf.lend(*THREE)
    code, out = overdue(shelf, "--today", "2026-04-01")
    return code == 0 and out.splitlines()[-1] == "Ulysses | cy | due 2026-03-20 | 12 days late"


def r4(shelf):
    nothing = (0, "no overdue loans\n")
    empty = overdue(shelf, "--today", "2026-02-01") == nothing
    shelf.lend(*THREE)
    return empty and overdue(shelf, "--today", "2026-02-01") == nothing


def r5(shelf):
    shelf.lend(*THREE)
    refused = shelf.run("list", "--overdue", "--today", "tomorrow")
    plain = (0, PLAIN) == shelf.run("list")[:2] == shelf.run("list", "--today", "2026-04-01")[:2]
    other = type(shelf)(shelf.repo, shelf.file.parent)
    other.file = shelf.file.parent / "now.json"
    other.lend(("Old", "ana", "2000-01-01"), ("New", "ben", "9999-01-01"))
    code, out = overdue(other)  # no --today: the date of the machine
    now = code == 0 and out.startswith("Old | ana | due 2000-01-01 | ") and out.count("\n") == 1
    return plain and now and refused == (1, "", "error: not a date (use YYYY-MM-DD): tomorrow\n")


common.main([r1, r2, r3, r4, r5])
