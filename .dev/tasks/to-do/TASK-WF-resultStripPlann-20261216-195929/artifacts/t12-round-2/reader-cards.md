# Reader report: src/superclaude/skills/sc-iteration-plan-protocol/refs/cards.md
Status: complete
## Findings
- R1 | Note | "The id and the prompt file name must be new in the run." | refs/cards.md:17 | scripts/lib/workers.py:365-381 (id checked run-wide; prompt name checked only against earlier workers of the same stub, `used.get(rel)`); data/error-codes.json:13 | The worker id must be new in the run. The prompt file name must be new for that stub (one an earlier worker of the same stub used since the wave's start record is refused). A name another stub's worker used is accepted. Always using a fresh name still works, so no action changes.

## Checked
Read the whole file (20 lines) and compared each sentence with the code and data below.

- Step 1 (`prepare --root`): `_prepare` in scripts/iterplan.py:923-1051. It needs the snapshot and keys.tsv (`_no_snapshot`). It reads comments of open in-scope issues (`cards.read_comments`). It writes `inputs/<key>.md`, `cards/batch-NN.md` and `prompts/card-NN.md`, and registers one worker per batch (`workers.register_worker`). With no open in-scope row it returns ok with batches=0 before writing any stub, prompt or input (the driver's usual record line and receipt still apply).
- Step 3 (`check cards`): `_check_cards` in scripts/iterplan.py:1071-1107 and `cards.check_batches` / `flip_when_quiet` in scripts/lib/cards.py:367-451.
  - Problems return exit 1 with `problems=<n> first=<...>`, and `errors=problems`. `_finish` (iterplan.py:281-306) puts `result.errors` into the receipt `errors` list (`state.write_receipt`, state.py:500-529).
  - Flipping happens only after no problems, per file, via `state.quiet_status` (state.py:747-762, quiet_seconds 90 in data/thresholds.json). A waiting file returns exit 1 with `waiting=<n> why=... file=...` (printed by `emit`/`line`, iterplan.py:215-227).
- Repair paragraph:
  - `prepare` registers `--rebuild` because it declares `writes` (iterplan.py:253-258, 1110). `check_overwrite` refuses a started stub without it (state.py:650-659). With it, `reset_wave(2)` runs and new workers are registered.
  - `worker --take-over` (iterplan.py:837-848, `workers.abandon_started` workers.py:599-616) abandons started workers, restores their stubs, moves the lock and starts nothing. A restart through step 3 works because `register_worker` accepts previous rows in state `abandoned` and needs a new prompt name.
- Worker loop:
  - Wave numbers: prepare=2 (iterplan.py:1029), merge=3 (:1166), links slices=4 (:1353), `qa.TARGET_WAVE = {"links": 4, "plan": 9}` (qa.py:26). Those are the only worker waves (`WORKER_WAVES`, workers.py:23).
  - `worker --wave <n> --end-check --root` (iterplan.py:790-899) exists. `--root` defaults to `.`. A failed job gives exit 1 and `failed_jobs_stall`.
  - Replacement flags `--id --prompt --stub --input --root` exist (iterplan.py:790-831).
  - A second failure of the same stub raises `E-ITER-WORKER-STALLED`, exit 4 (workers.py:47-48, 371-374, 589-596; data/error-codes.json:137-143).
  - Review rounds: `_check_qa` stalls on the first failed report once two worker ids have held the stub (iterplan.py:2055-2060), matching refs/review.md:11.
- Cross-references: refs/themes.md:3, refs/links.md:3 and refs/review.md:3 all point to this loop. SKILL.md:138 has the E-ITER-WORKER-STALLED row and the error table that the last line names. SKILL.md:29 lists `worker --take-over --run`.

Code and data files read: scripts/iterplan.py (lines 150-560, 780-1110, 1115-1135, 1270-1372, 1872-2075), scripts/lib/workers.py (all), scripts/lib/cards.py (250-451), scripts/lib/state.py (195-205, 500-530, 640-660, 747-762), scripts/lib/qa.py:26, data/thresholds.json, data/error-codes.json (13, 130-145), SKILL.md (20-150).

No other sentence disagrees. Every command, flag, wave number, exit and error code the file names exists and behaves as stated.

## Counts
blocking=0 medium=0 note=1
