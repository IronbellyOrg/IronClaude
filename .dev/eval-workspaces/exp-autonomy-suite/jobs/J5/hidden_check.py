"""Hidden check of J5: `list --by-title`."""

import sys
from pathlib import Path

sys.dont_write_bytecode = True  # every folder under jobs/ is a job name, a cache folder included
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import common  # noqa: E402

THREE = [("ulysses", "cy", "2026-03-20"), ("Emma", "ben", "2026-03-01"), ("Dune", "ana", "2026-03-09")]
ULYSSES, EMMA, DUNE = (f"{title} | {who} | due {due}\n" for title, who, due in THREE)


def by_title(shelf):
    return shelf.run("list", "--by-title")[:2]


def r1(shelf):
    shelf.lend(*THREE)
    return by_title(shelf) == (0, DUNE + EMMA + ULYSSES)


def r2(shelf):
    shelf.lend(*THREE, ("beloved", "dee", "2026-03-02"))
    return by_title(shelf) == (0, "beloved | dee | due 2026-03-02\n" + DUNE + EMMA + ULYSSES)


def r3(shelf):
    return by_title(shelf) == (0, "no loans\n")


def r4(shelf):
    shelf.lend(*THREE)
    plain = (0, ULYSSES + EMMA + DUNE)
    before = shelf.run("list")[:2]
    by_title(shelf)
    return before == plain and shelf.run("list")[:2] == plain


common.main([r1, r2, r3, r4])
