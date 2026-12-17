# Reader report: src/superclaude/skills/sc-iteration-plan-protocol/refs/themes.md
Status: complete
## Findings
none
## Checked
Read refs/themes.md in full (8 lines of prose, 2 numbered steps, 1 repair paragraph) and compared each claim with the code and data:
- "One worker groups all the issues into themes, places each theme in a feature and writes the dependency lines": templates/prompts/prompt-merge.md (role, Themes and Dependencies sections); scripts/iterplan.py `_prepare_merge` registers exactly one worker (`merge-01`).
- "The worker loop is the section `The worker loop` of `refs/cards.md`, with wave number 3": refs/cards.md:11 is `## The worker loop`; line 13 lists 3 as the merge worker wave.
- "The form of a dependency line is in the worker prompt, `templates/prompts/prompt-merge.md`": file exists; its Dependencies section gives the `- <story> -> <prerequisite> | <kind> | ...` form.
- Step 1 `prepare merge --root <checkout>`: iterplan.py:1115-1187 and 1219 (`register("prepare merge", ..., _prepare_args)`; `--root` in `_prepare_args` at 909) writes stub `plan/buckets.md`, the prompt `prompts/merge-01.md`, and registers one worker. `worker --wave 3 --end-check --root <checkout>`: `_worker_args` at 790-830 has `--wave`, `--end-check`, `--root`.
- Step 2 `check buckets`: iterplan.py:1190-1220 and scripts/lib/themes.py `check_text`/`check_file` judge themes, features and dependency lines. Quiet wait: cards.flip_when_quiet and state.quiet_status (state.py:747) give exit 1 label `changing`/`deadline`; `_check_buckets` returns status failed, exit 1, kv `waiting=1`, which `emit` prints as `waiting=1`.
- "Repair ... by `prepare merge --rebuild`": build_parser adds `--rebuild` to any verb with `writes`; `prepare merge` declares `writes=("plan/buckets.md",)`; `_prepare_merge` resets the wave 3 workers and rewrites the stub and prompt.
- "A feature decision the config cannot make is the approver's `feature` ruling (`ruling add --kind feature`)": rulings.py:144-151 (kind `feature`; key a theme, value a configured feature id or `other`, reason `approver-choice`); data/vocabulary.json lists `feature` in `ruling_kinds` and `ruling_kinds_approver_only`; `ruling add --kind` exists (iterplan.py:446-447). themes.py:32 says approver-choice comes only from a `feature` ruling.
Code and data files read: scripts/iterplan.py (parts: 215-262, 380-530, 780-1225), scripts/lib/themes.py (all), scripts/lib/rulings.py (1-290), scripts/lib/cards.py (flip_when_quiet), scripts/lib/state.py (quiet_status), data/vocabulary.json (ruling kind lists), data/thresholds.json, data/error-codes.json (grep), templates/prompts/prompt-merge.md, refs/cards.md. No sentence names a missing file, verb, flag or code, or gives a wrong exit.
## Counts
blocking=0 medium=0 note=0
