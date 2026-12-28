## Run state

index_state: not checked for this plan; lookups use Grep and Read (graph:absent): the plan adds two new files under .dev/eval-workspaces/.

## Resolved symbols

- score.load, score.judge, score.counts, score.LINES: .dev/eval-workspaces/exp-autonomy-suite/score.py
- freeze.verify, freeze.manifest_hash: .dev/eval-workspaces/exp-autonomy-suite/freeze.py
- record fields questions, tokens, seconds, parallel, reasons, outcome: .dev/eval-workspaces/exp-autonomy-suite/runs/results.jsonl

## Dependents

None: report.py is new and nothing imports it.

## Pre-check

All named files and symbols exist; report.py and tests/test_report.py do not exist yet.
