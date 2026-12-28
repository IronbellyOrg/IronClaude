# Coordinator review of the part 06 plan: not approved, three blocking faults

## Blocking

C1. A run made with changed files can count. `run.py job` started by hand after the freeze records the manifest hash without verifying the files; only the scheduler, `known-good` and `baseline` verify. Repair: `run.py job` runs `freeze.verify` before any work whenever the manifest file exists, and exits 2 on a difference; one acceptance check.

C2. One run can be judged twice: `judge.py` appends on every call and takes the freeze hash from the run, so two differing records share a `run_id` and line order can decide. Repair: the scorer counts identical copies once and refuses to score (exit 2) when records with the same `run_id` differ; acceptance checks for both.

C3. The ordinary-checks line (pass line 2) can pass when those checks never worked: the baseline record drops the clean copy's exit codes (baseline.py:80-91). Repair: keep both codes in each arm A record; an arm A record counts only when both clean exit codes are 0 and no clean command timed out (like a BROKEN run, so a later baseline can fill the cell), and with none counting for a fault the result is `not finished`; acceptance check.

## Asked for with the approval

C4. Also record the checkout's commit in the manifest, and refuse to freeze while there are uncommitted changes (untracked files included) under `src/`; `verify` does not compare the commit; acceptance check.
