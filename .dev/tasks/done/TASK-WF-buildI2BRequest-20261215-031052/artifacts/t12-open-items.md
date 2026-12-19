# Open items found by Task 12 (for the design owner, copied into the result file by Task 18)

- `E-ITER-USAGE` is printed by the driver on every usage error (`scripts/iterplan.py`, the usage branch of the verb runner) and is in neither the error table of `SKILL.md` nor `data/error-codes.json`. The table was moved unchanged.
- `E-ITER-ROUTE-MISSING` is in the table and in `data/error-codes.json`, and `refs/map.md` lists it among the stops, but no script raises it (a search of `scripts/` finds no raise). The table was moved unchanged.
- A run started with a team file whose `run_root` differs from the default team file's has no stated way to be found from its run id (the Term table of `SKILL.md` says so plainly).
