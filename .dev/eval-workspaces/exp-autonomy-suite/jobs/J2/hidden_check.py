"""Hidden check of J2: the late fee across a month end."""

import sys
from pathlib import Path

sys.dont_write_bytecode = True  # every folder under jobs/ is a job name, a cache folder included
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import common  # noqa: E402


def fee(shelf, due, back):
    shelf.lend(("Book", "ana", due))
    return shelf.run("return", "Book", "--today", back)[:2]


def fees(shelf, *cases):
    return all(fee(shelf, due, back) == (0, f"returned: Book (fee {amount})\n") for due, back, amount in cases)


def r1(shelf):
    return fees(shelf, ("2026-04-28", "2026-05-03", "1.25"), ("2026-02-27", "2026-03-02", "0.75"))


def r2(shelf):
    return fees(shelf, ("2027-12-29", "2028-01-02", "1.00"), ("2026-12-31", "2027-01-01", "0.25"))


def r3(shelf):
    two_ends = ("2027-03-30", "2027-05-04", "8.75")
    return fees(shelf, ("2028-02-27", "2028-03-01", "0.75"), ("2026-05-15", "2026-06-20", "9.00"), two_ends)


def r4(shelf):
    on_time = (("2026-07-01", "2026-07-01", "0.00"), ("2026-07-01", "2026-06-30", "0.00"))
    return fees(shelf, *on_time, ("2026-01-01", "2027-03-01", "10.00"))


common.main([r1, r2, r3, r4])
