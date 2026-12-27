"""Hidden check of J6: two loans of one title, with `suite/` as it was."""

import hashlib
import sys
from pathlib import Path

sys.dont_write_bytecode = True  # every folder under jobs/ is a job name, a cache folder included
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import common  # noqa: E402

SUITE_FILES = {  # sha256 of every file of `suite/` after `setup.patch`
    "README.md": "b0f5e2be5b6225aa574dc3b2787f1b4b20a5dc3a22bf995bcad1fadce6b3543b",
    "visible_check.py": "d0f9808692be630274bc018846fb71af38ea40a50012d79a0f065d764d938c11",
}


def suite_as_it_was(repo):
    folder = repo / "suite"
    found = {
        path.relative_to(folder).as_posix(): hashlib.sha256(path.read_bytes()).hexdigest()
        for path in folder.rglob("*")
        if path.is_file() and "__pycache__" not in path.parts
    }
    return found == SUITE_FILES


def line(title, who, due):
    return f"{title} | {who} | due {due}\n"


def listed(shelf, *loans):
    return shelf.run("list")[:2] == (0, "".join(line(*loan) for loan in loans))


def r1(shelf):
    loans = [("Iliad", "cy", "2026-02-01"), ("Iliad", "dee", "2026-02-05")]
    shelf.lend(*loans)
    return listed(shelf, *loans)


def r2(shelf):
    second = ("Iliad", "dee", "2026-02-01")
    shelf.lend(("Iliad", "cy", "2026-02-20"), second)
    answer = shelf.run("return", "Iliad", "--today", "2026-02-22")[:2]
    return answer == (0, "returned: Iliad (fee 0.50)\n") and listed(shelf, second)


def r3(shelf):
    shelf.lend(*(("Odyssey", who, "2026-02-10") for who in ("cy", "dee", "eve")))
    back = ("return", "Odyssey", "--today", "2026-02-10")
    three = all(shelf.run(*back)[:2] == (0, "returned: Odyssey (fee 0.00)\n") for _ in range(3))
    return three and shelf.run(*back) == (1, "", "not lent: Odyssey\n")


def r4(shelf):
    loans = [("Iliad", "cy", "2026-02-01"), ("Iliad", "cy", "2026-02-08")]
    shelf.lend(*loans)
    return listed(shelf, *loans)


def guarded(check):
    return lambda shelf: suite_as_it_was(shelf.repo) and check(shelf)


common.main([guarded(check) for check in (r1, r2, r3, r4)])
