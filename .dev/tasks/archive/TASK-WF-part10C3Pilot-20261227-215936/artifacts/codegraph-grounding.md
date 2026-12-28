## Run state

index_state: unknown (no readiness tool result relied on); access: floor; graph:stale. Grep and Read were used.

## Resolved symbols

`F/ftd/run.py`: `load_cases`, `load_texts`, `refuse_lost_calls`, `keep_settings`, `results_folder`, `private_folder`, `write`, `run`, `main`.
`F/ftd/rows.py`: `Case`, `Study`, `review_row`, `disprove_row`. `F/ftd/calls.py`: `run_call`, `call_deps`.
`F/ftd/robustness.py`: `_tokens`. `F/ftd/freeze.py`: `_refuse_used` (refuses a study name that has a launch record), `study_name`, `MARKERS`.
`F/ftd/formats.py`: case `use` values `scored`, `pilot`, `spare-pilot`.

## Dependents

`load_cases`: `run.run`, `F/tests/test_run.py`. `run.main`: `F/run_study.py`, `F/tests/test_run.py` (`command`).
`refuse_lost_calls`: `run.run`, tests.

## Pre-check

Pre-check: files and symbols named in tasks 1 to 4 exist; new files: ftd/pilot.py, run_pilot.py, tests/test_pilot.py. 0 missing.
