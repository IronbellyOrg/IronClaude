# Grounding (part 09)

## Run state

- index_state: not used. graph:absent for this folder's lookups; Grep and Read used.

## Resolved symbols

- `fix_removed/check.py`: `location` (line 67), `detail` (the `classify` call, line 262).
- `items.py`: `MEANING` (line 16), `locations` (line 98), `controls` (line 106), `_shown`.
- `proof.py`: `run_cases`, `read_flags`, `_judge`, `main` (line 192).
- `score.py`: `_lines` needs the figures `plants_caught` and `median_added_seconds`.
- `common.py`: `SHARED_FILES` (holds `items.py`, `live.py`), `freeze`, `verify`, `write_row`.

## Dependents

- `location`: one caller, `detail`.
- `items.MEANING`: read by `items.locations` and `items.controls`, both reached from `proof.read_flags`.
- `flags[0]["where"]`: `items._shown`; tests at `tests/test_fix_removed.py` lines 134 and 210 to 218.
