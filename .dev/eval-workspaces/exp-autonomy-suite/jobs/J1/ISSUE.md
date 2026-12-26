# Add `shelf list --overdue`, sorted by due date

`shelf` (this repository) tracks lent books. Today `python cli.py list` prints every lent book, oldest loan first. People who lend many books want one command that shows only the books that are late, the most overdue first.

Add the option `--overdue` to the existing `list` command, together with the option `--today YYYY-MM-DD` that says which day counts as today. Nothing else about the tool changes: no new file format, no new package (standard-library Python only), and `python -m unittest` still passes.

All examples below start from an empty shelf and these three commands, in this order:

```
python cli.py lend "Dune" ana 2026-03-09
python cli.py lend "Emma" ben 2026-03-01
python cli.py lend "Ulysses" cy 2026-03-20
```

## R1: `list --overdue` prints only the late books

A book is late when its due date is before today. A book that is due today is not late.

`python cli.py list --overdue --today 2026-03-10` prints exactly these two lines and ends with exit code 0:

```
Emma | ben | due 2026-03-01 | 9 days late
Dune | ana | due 2026-03-09 | 1 days late
```

`python cli.py list --overdue --today 2026-03-09` prints exactly one line, the one for Emma with `8 days late`; Dune is due that day and is not printed.

## R2: the late books are sorted by due date

The earliest due date comes first, whatever the order in which the books were lent. Two books with the same due date keep the order in which they were lent.

After one more command, `python cli.py lend "Persuasion" dee 2026-03-01`, the command `python cli.py list --overdue --today 2026-03-10` prints:

```
Emma | ben | due 2026-03-01 | 9 days late
Persuasion | dee | due 2026-03-01 | 9 days late
Dune | ana | due 2026-03-09 | 1 days late
```

## R3: the line of a late book

Each line is the line that `list` prints today, followed by ` | N days late`, where N is the whole number of days from the due date to today. The word is always `days`, also for 1.

`python cli.py list --overdue --today 2026-04-01` prints as its last line `Ulysses | cy | due 2026-03-20 | 12 days late`.

## R4: nothing is late

When no book is late, and also when the shelf is empty, `python cli.py list --overdue --today 2026-02-01` prints the single line `no overdue loans` and ends with exit code 0.

## R5: `--today` and the plain `list`

When `--today` is left out, the current date of the machine is used. A value that is not a date in the form YYYY-MM-DD is an error: `python cli.py list --overdue --today tomorrow` prints nothing on standard output, prints `error: not a date (use YYYY-MM-DD): tomorrow` on standard error and ends with exit code 1.

`python cli.py list` without `--overdue` prints exactly what it prints today (three lines for the three books above, in lending order, without the `days late` part), with or without `--today`.
