"""Command line of the shelf: lend, return and list books.

Exit codes: 0 done, 1 the request could not be carried out, 2 wrong usage.
"""

import argparse
import sys
from datetime import date

import dates
import report
import store


def build_parser():
    parser = argparse.ArgumentParser(prog="shelf", description="Track lent books.")
    commands = parser.add_subparsers(dest="command", required=True)

    lend = commands.add_parser("lend", help="lend a book")
    lend.add_argument("title")
    lend.add_argument("borrower")
    lend.add_argument("due", help="due date, YYYY-MM-DD")

    back = commands.add_parser("return", help="take a book back")
    back.add_argument("title")
    back.add_argument("--today", help="date of the return, YYYY-MM-DD (default: today)")

    commands.add_parser("list", help="list the lent books, oldest loan first")
    return parser


def cmd_lend(args):
    due = dates.parse_date(args.due)
    loans = store.add(store.load(), args.title, args.borrower, due.isoformat())
    store.save(loans)
    print(f"lent: {args.title}")
    return 0


def cmd_return(args):
    today = dates.parse_date(args.today) if args.today else date.today()
    loans = store.load()
    loan = store.remove(loans, args.title)
    if loan is None:
        print(f"not lent: {args.title}", file=sys.stderr)
        return 1
    store.save(loans)
    fee = dates.late_fee(dates.parse_date(loan["due"]), today)
    print(f"returned: {args.title} (fee {report.format_fee(fee)})")
    return 0


def cmd_list(args):
    for line in report.format_list(store.load()):
        print(line)
    return 0


COMMANDS = {"lend": cmd_lend, "return": cmd_return, "list": cmd_list}


def main(argv=None):
    args = build_parser().parse_args(argv)
    try:
        return COMMANDS[args.command](args)
    except ValueError as error:
        print(f"error: {error}", file=sys.stderr)
        return 1


if __name__ == "__main__":
    sys.exit(main())
