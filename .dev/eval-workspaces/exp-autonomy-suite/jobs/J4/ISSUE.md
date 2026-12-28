# Lend known books only, and lend for a number of days

`shelf` (this repository) tracks lent books. Today `python cli.py lend` accepts any title and needs the due date written out. People want to refuse titles they do not own, and to say for how many days a book is lent.

Add both to the `lend` command. Nothing else about the tool changes: the same shelf file, standard-library Python only, and `python -m unittest` still passes. In every example the shelf is empty at the start.

## R1: a list of known books

The file `books.txt` in the current folder, one title per line, lists the known books. The current folder is the one the command is run from, which need not be the folder of the shelf file. With a `books.txt` that holds the lines `Dune` and `Emma`, the command `python cli.py lend "Ulysses" ana 2026-01-10` prints nothing on standard output, prints `error: unknown book: Ulysses` on standard error, ends with exit code 2 and saves nothing. A title that is not listed is refused this way in both forms of `lend`, with a due date and with `--days` (R2). Without a `books.txt` every title is accepted. A title is listed only when a whole line of the file is exactly the title: nothing is trimmed from a line, neither spaces nor a byte order mark.

## R2: lend for a number of days

`python cli.py lend <title> <borrower> --days N --today YYYY-MM-DD` is a second form of the command: the book is due N days after that day. When `--today` is left out, or given as an empty string, the current date of the machine is used. `--today` counts only together with `--days`; with a due date it is ignored. After `python cli.py lend "Dune" ana --days 7 --today 2026-03-10`, the command `python cli.py list` prints `Dune | ana | due 2026-03-17`.

A number below 1, as in `python cli.py lend "Emma" ben --days 0 --today 2026-03-10`, prints nothing on standard output, prints `error: days must be at least 1` on standard error, ends with exit code 2 and saves nothing. A number below 1 is reported this way also for a title that is not listed.

## R3: one form at a time

`python cli.py lend "Dune" ana` (neither a due date nor `--days`) and `python cli.py lend "Dune" ana 2026-01-10 --days 3` (both) end with exit code 2 and save nothing. `python cli.py lend "Dune" ana 2026-01-10` prints `lent: Dune` and ends with exit code 0.

## R4: say when the book is due

A successful `python cli.py lend "Dune" ana --days 7 --today 2026-03-10` prints exactly these two lines and ends with exit code 0:

```
lent: Dune
due 2026-03-17
```
