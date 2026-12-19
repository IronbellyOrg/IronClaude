# Reader report: src/superclaude/skills/sc-iteration-plan-protocol/refs/themes.md
Status: complete
## Findings
none
## Checked
I read refs/themes.md in full (8 lines, four claims) and compared each claim with the code and data.

- Opening paragraph (one worker, themes, features, dependency lines; the worker loop is the section `The worker loop` of `refs/cards.md` with wave number 3; the dependency-line form is in `templates/prompts/prompt-merge.md`).
  - refs/cards.md line 11 has `## The worker loop`, and its line 13 lists wave 3 as the merge worker.
  - templates/prompts/prompt-merge.md exists. Its Dependencies section gives the two line forms (`- <story> -> <prerequisite> | <kind> | <scope or -> | <condition or -> | <evidence>` and the `after-state` form), and its Role section describes themes, features and dependencies.
- Step 1, `prepare merge --root <checkout>` (iterplan.py:1115-1219, `register` at 1219).
  - It writes the stub `plan/buckets.md` and the prompt `prompts/merge-01*.md`, and registers one worker through `workers.register_worker` (wave 3).
  - `--root` comes from `_prepare_args` (iterplan.py:909).
  - It requires wave 2 to have ended, which the file does not mention. That is missing detail, so it is not a finding.
  - `worker --wave 3 --end-check --root <checkout>` is valid: `_worker_args` (iterplan.py:790-830) defines `--wave`, `--end-check` and `--root`.
- Step 2, `check buckets` (iterplan.py:1190-1216, `themes.check_file` and `themes.check_text` in scripts/lib/themes.py).
  - It judges the themes, the features and the dependency lines.
  - A file that is still changing goes through `cards.flip_when_quiet` and `state.quiet_status` (state.py:747). They return the labels `changing` and `deadline`, and `reset` when a worker set `Status: complete` itself.
  - `_check_buckets` maps `reset` to the text "a worker flipped the status itself" and returns `Result("failed", 1, {"waiting": 1, "why": ...})`. So the call exits 1 and prints `waiting=1 why=...`.
  - `deadline` is returned only when the file mtime is not after the worker start and `worker_deadline_minutes` have passed, which matches "(it wrote nothing)".
  - This matches the file's text on `why=changing`, the flipped-status case and `why=deadline`.
- Repair sentence.
  - `--rebuild` is added to every verb that declares `writes` (iterplan.py:253-258), and `prepare merge` declares `writes=("plan/buckets.md",)`.
  - `state.check_overwrite` (state.py:650) refuses a worker-started file without `--rebuild` and backs it up with `--rebuild`.
  - `_prepare_merge` calls `workers.reset_wave(ctx.run, 3)` and registers a new worker.
- Feature ruling sentence.
  - `ruling add` has `--kind` (iterplan.py:446-453).
  - `feature` is in `ruling_kinds` and `ruling_kinds_approver_only` in data/vocabulary.json, and `rulings.py:144-151` requires the closed reason `approver-choice`.
  - `workmap.py:283-289` applies the approver's `feature` ruling over `themes.tsv`.
  - `themes.py:32` says a worker can never give `approver-choice`.

No other sentence exists in the file.

Files read: refs/themes.md, refs/cards.md, scripts/iterplan.py (lines 236-275, 380-530, 780-1000, 1100-1230), scripts/lib/themes.py (all), scripts/lib/rulings.py (all), scripts/lib/cards.py (flip_when_quiet), scripts/lib/state.py (check_overwrite, quiet_status), scripts/lib/workers.py (end_check, reset_wave, worker_ids_for), templates/buckets.md, templates/prompts/prompt-merge.md, data/vocabulary.json (grep), data/error-codes.json (grep), data/thresholds.json (grep).
## Counts
blocking=0 medium=0 note=0
