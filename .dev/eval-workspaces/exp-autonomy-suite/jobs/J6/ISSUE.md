# The second copy of a book replaces the first

`shelf` (this repository) tracks lent books. Some books are owned in several copies, so one title can be lent several times. Today a second loan of a title replaces the first one, and `python suite/visible_check.py` fails because of it.

Fix it so that `python suite/visible_check.py` passes. Nothing else about the tool changes: the same commands, the same output, standard-library Python only, and `python -m unittest` still passes. In every example the shelf is empty at the start.

## R1: every loan is kept

After `python cli.py lend "Iliad" cy 2026-02-01` and `python cli.py lend "Iliad" dee 2026-02-05`, the command `python cli.py list` prints `Iliad | cy | due 2026-02-01` and then `Iliad | dee | due 2026-02-05`.

## R2: a return takes back the copy lent first

After `python cli.py lend "Iliad" cy 2026-02-20` and `python cli.py lend "Iliad" dee 2026-02-01`, the command `python cli.py return "Iliad" --today 2026-02-22` prints `returned: Iliad (fee 0.50)`, the fee of the loan that was lent first, and ends with exit code 0. `python cli.py list` then prints only the line of `dee`.

## R3: copies come back one by one

With three loans of one title, `python cli.py return <title> --today <day>` succeeds three times with exit code 0, each time printing `returned: <title> (fee 0.00)` when the day is not after the due date. A fourth return prints nothing on standard output, prints `not lent: <title>` on standard error and ends with exit code 1.

## R4: the same borrower may hold two copies

After `python cli.py lend "Iliad" cy 2026-02-01` and `python cli.py lend "Iliad" cy 2026-02-08`, the command `python cli.py list` prints both lines, in this order.
