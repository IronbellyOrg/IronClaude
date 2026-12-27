## Run state

index_state: stale (interrupted index run); graph:stale. Grep and Read used.

## Resolved symbols

- .dev/eval-workspaces/exp-autonomy-suite/run.py: `Lock` (a non-waiting flock on the locks folder), `PROXY_SLOT = 1`, `run_job` (writes attempt 1 and manifest_sha256 None), `run_baseline` (writes runs/baseline-*.json only), `main`
- .dev/eval-workspaces/exp-autonomy-suite/judge.py: `judge`, `main` (appends one line to results.jsonl; `--fault`, `--results`), record fields `arm`, `job`, `fault`, `repeat`, `attempt`, `outcome`, `reasons`, `checks`, `seconds`, `freeze`, `fault_loaded`; BROKEN, VOID, FAIL, PASS
- .dev/eval-workspaces/exp-autonomy-suite/faults/F1..F4/fault.json: job, expected_reasons, F3 failed_checks
- src/superclaude/cli/review/decide/eval/runner_env.py `RETRY_DELAYS = (60, 300)`; proxy.py `start(slot)`: one proxy per slot
- .dev/eval-workspaces/exp-autonomy-suite/.gitignore ignores runs/

## Dependents

- run_job: tests/test_known_good.py, test_limits.py, test_steps.py, test_standin.py, test_faults.py; Lock: tests/test_limits.py, test_baseline.py

## Pre-check

- Files and symbols named by Tasks 1 to 3 exist, apart from the new ones they add.
