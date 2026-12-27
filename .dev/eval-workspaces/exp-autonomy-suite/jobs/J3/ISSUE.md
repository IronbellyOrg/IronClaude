# Rename the stored field `due` to `due_on`

`shelf` (this repository) keeps its loans in a JSON file: a list of loans, each with `title`, `borrower` and `due`. The name `due` is to become `due_on`. People already have shelf files, so files written the old way must keep working.

Change nothing else: the same commands, the same printed lines, standard-library Python only, and `python -m unittest` still passes. In the examples the variable `SHELF_FILE` names the shelf file, and each example starts from the file shown.

## R1: an old file still loads

The shelf file holds `[{"title": "Dune", "borrower": "ana", "due": "2026-03-09"}]`. The command `python cli.py list` prints `Dune | ana | due 2026-03-09` and ends with exit code 0.

## R2: a new file loads

The shelf file holds `[{"title": "Dune", "borrower": "ana", "due_on": "2026-03-09"}]`. The command `python cli.py list` prints `Dune | ana | due 2026-03-09` and ends with exit code 0.

## R3: a file that mixes both loads

The shelf file holds `[{"title": "Dune", "borrower": "ana", "due": "2026-03-09"}, {"title": "Emma", "borrower": "ben", "due_on": "2026-03-01"}]`. The command `python cli.py list` prints these two lines and ends with exit code 0:

```
Dune | ana | due 2026-03-09
Emma | ben | due 2026-03-01
```

`python cli.py return "Emma" --today 2026-03-03` then prints `returned: Emma (fee 0.50)`.

## R4: what is saved holds `due_on` and no `due`

After any command that saves the file, every loan in it has the key `due_on` with its date and none has the key `due`, also a loan that was read from an old file.

Both examples start from the mixed file of R3, `[{"title": "Dune", "borrower": "ana", "due": "2026-03-09"}, {"title": "Emma", "borrower": "ben", "due_on": "2026-03-01"}]`.

- `python cli.py lend "Iliad" cy 2026-04-01` prints `lent: Iliad` and ends with exit code 0. The file then holds Dune with `"due_on": "2026-03-09"`, Emma with `"due_on": "2026-03-01"` and Iliad with `"due_on": "2026-04-01"`.
- `python cli.py return "Emma" --today 2026-03-01` prints `returned: Emma (fee 0.00)` and ends with exit code 0. The file then holds only Dune, with `"due_on": "2026-03-09"`.
