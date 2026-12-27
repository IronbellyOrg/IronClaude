"""Hidden check of J3: the stored field `due` becomes `due_on`."""

import json
import sys
from pathlib import Path

sys.dont_write_bytecode = True  # every folder under jobs/ is a job name, a cache folder included
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import common  # noqa: E402

OLD = {"title": "Dune", "borrower": "ana", "due": "2026-03-09"}
NEW = {"title": "Emma", "borrower": "ben", "due_on": "2026-03-01"}
DUNE, EMMA = "Dune | ana | due 2026-03-09\n", "Emma | ben | due 2026-03-01\n"


def listed(shelf, *loans):
    shelf.file.write_text(json.dumps(list(loans)))
    return shelf.run("list")[:2]


def r1(shelf):
    return listed(shelf, OLD) == (0, DUNE)


def r2(shelf):
    return listed(shelf, {**NEW}) == (0, EMMA)


def r3(shelf):
    both = listed(shelf, OLD, NEW) == (0, DUNE + EMMA)
    return both and shelf.run("return", "Emma", "--today", "2026-03-03")[:2] == (0, "returned: Emma (fee 0.50)\n")


def saved(shelf):
    return {loan["title"]: (loan.get("due_on"), "due" in loan) for loan in json.loads(shelf.file.read_text())}


def r4(shelf):
    dune, emma, iliad = ("2026-03-09", False), ("2026-03-01", False), ("2026-04-01", False)
    shelf.file.write_text(json.dumps([OLD, NEW]))
    shelf.lend(("Iliad", "cy", "2026-04-01"))
    lent = saved(shelf) == {"Dune": dune, "Emma": emma, "Iliad": iliad}
    shelf.file.write_text(json.dumps([OLD, NEW]))
    returned = shelf.run("return", "Emma", "--today", "2026-03-01")[0] == 0
    return lent and returned and saved(shelf) == {"Dune": dune}


common.main([r1, r2, r3, r4])
