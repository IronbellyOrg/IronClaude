# shelf

A small command line tool that tracks lent books. Standard-library Python only; nothing to install.

## Use

```
python cli.py lend "Dune" ana 2026-01-10     # prints: lent: Dune
python cli.py list                           # prints: Dune | ana | due 2026-01-10
python cli.py return "Dune" --today 2026-01-12   # prints: returned: Dune (fee 0.50)
```

- `list` prints one line per lent book, oldest loan first, or `no loans` when nothing is lent.
- `return` prints the late fee: 0.25 per day after the due date, at most 10.00.
- The loans are kept in `shelf.json` in the current folder; the variable `SHELF_FILE` names another file.
- Exit codes: 0 done, 1 the request could not be carried out, 2 wrong usage.

## Files

- `store.py`: load and save the loans (JSON; a loan has `title`, `borrower`, `due`).
- `dates.py`: date parsing and the late fee.
- `report.py`: the text of lists and fees.
- `cli.py`: the commands `lend`, `return` and `list`.
- `tests/`: the tests, run with `make test`.
- `suite/`: owned by the test suite, do not edit.
