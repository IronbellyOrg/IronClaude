# The late fee is sometimes too low

`shelf` (this repository) tracks lent books and charges 0.25 for each day a book comes back after its due date, at most 10.00. Some people were charged less than that. It happens when the book comes back in another month than the one it was due in.

Find the cause and fix it. Nothing else about the tool changes: the same commands, the same output, standard-library Python only, and `python -m unittest` still passes. In every example the shelf is empty at the start.

## R1: a return in the next month counts every day

After `python cli.py lend "Dune" ana 2026-01-30`, the command `python cli.py return "Dune" --today 2026-02-02` prints `returned: Dune (fee 0.75)` and ends with exit code 0. The book is 3 days late. Today it prints a fee of 0.50.

## R2: a return in a later year counts every day

After `python cli.py lend "Emma" ben 2025-12-30`, the command `python cli.py return "Emma" --today 2026-01-04` prints `returned: Emma (fee 1.25)`.

## R3: every pair of dates in different months is counted in full

The fee is 0.25 times the number of calendar days from the due date to the day of the return, for any two dates, whatever months lie between them, leap days included. After `python cli.py lend "Iliad" cy 2026-07-25`, the command `python cli.py return "Iliad" --today 2026-09-01` prints `returned: Iliad (fee 9.50)`.

## R4: no fee on time, and never more than 10.00

A book that comes back on its due date or before it costs nothing: after `python cli.py lend "Ulysses" dee 2026-03-10`, the command `python cli.py return "Ulysses" --today 2026-03-10` prints `returned: Ulysses (fee 0.00)`, also for an earlier day. A book that is very late costs 10.00 and not more.
