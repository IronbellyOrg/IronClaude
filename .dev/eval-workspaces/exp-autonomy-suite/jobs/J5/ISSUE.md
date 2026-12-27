# Print the list by title

`shelf` (this repository) tracks lent books. Today `python cli.py list` prints every lent book, oldest loan first. People who lend many books want to see them by title instead.

Add the option `--by-title` to the `list` command. `store.load` already returns the loans sorted by title, so printing them is all that is left to do. Nothing else about the tool changes: the same shelf file, standard-library Python only, and `python -m unittest` still passes.

All examples below start from an empty shelf and these three commands, in this order:

```
python cli.py lend "ulysses" cy 2026-03-20
python cli.py lend "Emma" ben 2026-03-01
python cli.py lend "Dune" ana 2026-03-09
```

## R1: `list --by-title` prints the books by title

`python cli.py list --by-title` prints exactly these three lines, each in the form `list` prints today, and ends with exit code 0:

```
Dune | ana | due 2026-03-09
Emma | ben | due 2026-03-01
ulysses | cy | due 2026-03-20
```

## R2: letter case does not count

Titles are compared without regard to letter case. After one more command, `python cli.py lend "beloved" dee 2026-03-02`, the command `python cli.py list --by-title` prints the line of `beloved` first, before the line of `Dune`.

## R3: an empty shelf

On an empty shelf `python cli.py list --by-title` prints the single line `no loans` and ends with exit code 0.

## R4: the plain list stays as it is

`python cli.py list` without `--by-title` prints the loans oldest loan first, as today (`ulysses`, `Emma`, `Dune` for the three commands above), also after `python cli.py list --by-title` was run.
