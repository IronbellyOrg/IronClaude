# Reader report: src/superclaude/skills/sc-iteration-plan-protocol/refs/cards.md
Status: complete
## Findings
none
## Checked
The file is 17 lines. I compared every sentence with the driver and library code (all paths under src/superclaude/skills/sc-iteration-plan-protocol/):
- Line 5, `prepare --root`: scripts/iterplan.py `_prepare` (923-1051) and `_prepare_args` (909-914). It makes the batches, writes one stub (`cards/batch-NN.md`) and one prompt (`prompts/card-NN.md`) per batch, and calls `register_worker` once per batch. `--root` exists.
- Line 7, `check cards`: `_check_cards` (1071-1107) and `cards.flip_when_quiet` (cards.py 425-450). A file still changing gives `Result("failed", 1, {"waiting": n, "why": ...})`. `emit` (221) prints it as `ITERPLAN check cards failed waiting=<n> ...`, with exit 1. `state.quiet_status` (747) supplies the quiet time.
- Line 9, `prepare --rebuild`: the `--rebuild` flag is added for verbs that have `writes` (`build_parser`, 253-258). `register("prepare", ..., writes=("manifest.tsv",))` and `state.check_overwrite` (state.py 650) cover this. `_prepare` calls `reset_wave(2)`.
- Line 9, `worker --take-over`: `_worker` (837-847) and `workers.abandon_started` (workers.py 599-616). It moves the lock (`state.take_over`) and abandons every worker in state `started`. It removes each pointer, copies the stub back from the backup, and starts nothing. `lock_skip="take_over"` lets it run without holding the lock, and it needs no `--wave`.
- Line 13, wave numbers: `_prepare` uses 2, `_prepare_merge` uses 3, and `_pairs` uses 4. `qa.TARGET_WAVE = {"links": 4, "plan": 9}` (qa.py 26). `WORKER_WAVES = (2, 3, 4, 9)`. `prepare qa` registers the reviewer worker.
- Line 17, step 3: the `worker` flags `--wave`, `--id`, `--prompt`, `--stub`, `--input` (repeatable) and `--root` exist (790-830). `register_worker` (workers.py 304-431) refuses an id already in the run, refuses a prompt file name already used for that stub, and allows one replacement. `failed_jobs_stall` (589-596), called from the `--end-check` branch of `_worker`, raises `E-ITER-WORKER-STALLED` (exit 4) when a stub already has a `replaced` row. That code exists in data/error-codes.json (line 137).
- Line 16, step 2: `--end-check` with `--wave` and `--root` is `_worker` 851-874. A failed job gives exit 1 with `failed`.
- Verbs `prepare`, `check cards` and `worker` are in `ALL_VERBS` (74-108).
The file names no refs, data files or templates, so there was nothing else to check. The remaining sentences (lines 1, 3 and 11) are general and true.
Code files read: scripts/iterplan.py, scripts/lib/workers.py, scripts/lib/cards.py (250-450), scripts/lib/state.py (150-230, 640-810), scripts/lib/qa.py (TARGET_WAVE), data/error-codes.json (the WORKER-STALLED entry).
## Counts
blocking=0 medium=0 note=0
