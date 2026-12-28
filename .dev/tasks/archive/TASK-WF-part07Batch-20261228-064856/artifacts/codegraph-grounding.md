## Run state

index_state: fresh; checked_at: 2026-12-28T06:48:29Z; projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-1671; access: mcp. Lookups used Read and Grep.

## Resolved symbols

Under `.dev/eval-workspaces/exp-find-then-disprove/`: `review_packet.py` (`build`), `ftd/draw.py` (`assign`), `ftd/casecheck.py`, `ftd/candidates.py` (`diff_text`), `ftd/trim.py`, `ftd/formats.py`, `tests/test_pilot_cases.py` (`compile_planted`, packet test). Slots c01 to c10: c03, c05, c07, c09, c10 planted (c03 and c07 security), five clean; untrimmed diffs total 795 lines; all snapshots present; c04's plan file is packed away.

## Dependents

`review_packet.build` is used by `tests/test_pilot_cases.py`; the pilot packet test counts every defects line and needs the pilot-id limit. `tests/test_run_step.py` gets the new test file name.

## Pre-check

Named files exist; `tests/test_batch_cases.py` and `cases/scored/` are new.
