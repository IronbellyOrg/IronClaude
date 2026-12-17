# Reader report: src/superclaude/skills/sc-iteration-plan-protocol/refs/cards.md
Status: complete
## Findings
none
## Checked
Read cards.md in full (17 lines) and compared each claim with the code:
- Step 1, `prepare --root <checkout>` makes batches, a stub and a prompt for each, and registers one worker per batch: scripts/iterplan.py `_prepare` (lines 923-1051: `cards/batch-NN.md`, `prompts/<wid>.md`, `workers.register_worker` per job); `--root` in `_prepare_args` (909-914).
- Step 3, `check cards`: `_check_cards` (1071-1107) returns status failed, exit 1, with `waiting` and `why`. `state.quiet_status` (state.py 747-762) gives `changing` and `deadline` (deadline only when the file has not changed since the worker started). `cards.flip_when_quiet` (cards.py 425-451) gives `reset` when a worker set the status itself. The iterplan.py line 1090 text is "a worker flipped the status itself".
- `prepare --rebuild`: `--rebuild` exists for verbs that declare `writes` (iterplan.py 253-258); prepare declares `writes=("manifest.tsv",)` (1110) and calls `check_overwrite` with `rebuild` (943).
- `worker --take-over`: `_worker` (837-848) calls `state.take_over` then `workers.abandon_started`. That restores each started stub from backup, starts nothing and registers nothing (workers.py 599-616). Restarting with a new prompt name works through `register_worker`, which refuses a reused prompt name (workers.py 375-381).
- The worker loop: `--wave`, `--id`, `--prompt`, `--stub`, `--input`, `--root`, `--end-check`, `--take-over` all exist (iterplan.py 790-830). Wave numbers: `WORKER_WAVES=(2,3,4,9)` (workers.py 23); prepare merge starts wave 3 (iterplan.py 1166); the links prepare starts wave 4 (1353); `qa.TARGET_WAVE={"links":4,"plan":9}` (qa.py 26). The driver registers workers in waves 2, 3, 4 and for the QA round (1966).
- `--end-check`: a failed job gives exit 1 (iterplan.py 856-868); `failed_jobs_stall` raises `E-ITER-WORKER-STALLED` when the stub already has a `replaced` row (workers.py 589-596; the code is built in `stalled()`, line 47-48). `register_worker` requires a new worker id (365-370) and a new prompt file name per stub (375-381), and `--stub` is required (323-326).
- Cross-refs named in the text (refs of waves 3, 4, 9) exist: themes.md, links.md and review.md all point to the cards.md worker loop.
No other sentence states anything the code decides.
Code files read: scripts/iterplan.py, scripts/lib/workers.py, scripts/lib/cards.py, scripts/lib/state.py (quiet_status), scripts/lib/qa.py (TARGET_WAVE).
## Counts
blocking=0 medium=0 note=0
