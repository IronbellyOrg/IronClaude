# Reader report: src/superclaude/skills/sc-iteration-plan-protocol/refs/themes.md
Status: complete
## Findings
none
## Checked
I read all 8 lines of refs/themes.md and compared each sentence with the code and data below.

- Line 3 (the worker loop section in refs/cards.md, wave number 3, and the dependency-line form in templates/prompts/prompt-merge.md):
  - refs/cards.md has "## The worker loop", and its text names wave 3 as the merge worker.
  - templates/prompts/prompt-merge.md exists and holds the dependency line form at line 44.
- Line 5, `prepare merge --root <checkout>`:
  - iterplan.py `_prepare_merge` (1115-1187) refuses with exit 1 when `state.ends_2` is false ("wave 2 has not ended").
  - It writes plan/buckets.md and prompts/merge-01.md, and registers one worker via `register_worker`.
  - `_prepare_args` (909) gives it `--root`.
  - `worker --wave --end-check --root` exists (`_worker_args` 790-823).
- Line 6, `check buckets` (`_check_buckets` 1190-1216, `themes.check_file` and `check_text`):
  - It judges themes, features and dependencies.
  - It calls `cards.flip_when_quiet`, so the flip to `Status: complete` happens only when the file passes and is quiet.
  - A failure returns `{"problems": n, "first": ...}` with `errors=problems`, and `Result.errors` is carried into the receipt (iterplan.py 304).
- Line 8, the repair paragraph:
  - `--rebuild` is added to every verb with `writes`, and `prepare merge` declares `writes=("plan/buckets.md",)` (1219).
  - `state.check_overwrite` (state.py 650) refuses without `--rebuild` once a worker has started the file.
  - E-ITER-THEME-TOO-LARGE is raised in `themes.check_text` when a theme or part holds more than `THEME_SIZE_LIMIT`, which is `link_slice_size` (24, thresholds.json).
  - E-ITER-CYCLE is raised by `find_cycle`, which follows only the kinds hard, partial, completion and planned-order. This matches data/error-codes.json 144-155.
  - The `feature` ruling: rulings.py 144-151 takes `--kind feature` with the reason `approver-choice`, and vocabulary.json lists `feature` under `ruling_kinds_approver_only`. The `check buckets` code accepts that reason only through a ruling (themes.py WORKER_REASONS).

Code and data files read: scripts/iterplan.py (1060-1260 plus greps), scripts/lib/themes.py (all), scripts/lib/rulings.py (135-160), scripts/lib/state.py (455-481, 650-660), data/error-codes.json (141-156), data/thresholds.json, data/vocabulary.json (15-45, 382-402), templates/prompts/prompt-merge.md (greps), refs/cards.md (worker loop).

No sentence names a missing file, verb, flag, code or exit.
## Counts
blocking=0 medium=0 note=0
