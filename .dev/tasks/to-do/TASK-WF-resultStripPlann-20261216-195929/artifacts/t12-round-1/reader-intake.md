# Reader report: src/superclaude/skills/sc-iteration-plan-protocol/refs/intake.md
Status: complete
## Findings
none
## Checked
I read refs/intake.md in full (15 lines) and compared each sentence with the code and data below.

- Line 3 (what the verb does, the stop rule, the wait rule):
  - `_intake` in scripts/iterplan.py:552-640: it gathers first, writes the run only afterwards (`write_new_run`, `write_facts`, `amend`), and sets `run=None` on a stop, so no receipt is written. A stop returns the error code and exit code of the error. A role with no source is returned by `intake.gather` as a wait and ends in exit 5 (`Result("wait", 5, ...)`).
  - The run folder is made under `cfg["run_root"]` in lib/intake.py:633-634. Every `IntakeError` code (E-ITER-GH-AUTH, WRITER, REPO-UNREADABLE, REPO-REFUSED, REPO-RENAMED, PROJECT-FIELD, NO-ITERATION, NO-REVIEW-ENGINE, CONFIG-INVALID) and E-ITER-CONFIG-MISSING, ROLE-UNRESOLVED, RUN-LOCKED, RUN-NOT-FOUND and USAGE is present in data/error-codes.json and in the SKILL.md error table (grep counts of 1 in each).
- Line 5 (default team file and precedence): `config.DEFAULT_CONFIG_PATH` is `~/.config/superclaude/iteration-plan.json` (lib/config.py:20). In iterplan.py:567-575 the path is `a.config`, else the pointer or path recorded in facts.json, else the default. So `--config` wins and the recorded file is the fallback.
- Line 7 (result line keys): iterplan.py:615-629 gives iteration, repositories, watcher_ready, approver_rule (watched repositories only) and review_engine. `_main` (iterplan.py:~410-420) adds run= and dir=.
- Line 11 (branch-role wait and answer):
  - `intake.wait_text` returns one line per open role plus a single `DECISION NEEDED:` line that names every `repo:role`.
  - The `ruling add` flags `--kind`, `--key`, `--value`, `--reason` and `--source` exist (iterplan.py:~455-465), and `--reason` and `--source` are required.
  - `branch-role` is approver-only (data/vocabulary.json `ruling_kinds_approver_only`), and its source needs a quoted phrase of at least 3 characters (lib/rulings.py:29 and 250-254). The key must be `<repository key>:<daily|staging|release>` (rulings.py:177-185, `branch_roles` in vocabulary.json).
  - `intake --run` accepts the ruling on its next call (iterplan.py:592-594).
- Line 12 (`--amend`):
  - Takes in each changed top-level key as one `config-change` ruling (`intake.amend`, lines 681-705).
  - A plain `intake --run` on a changed file is refused with E-ITER-CONFIG-INVALID (iterplan.py:576-585).
  - The refusal of keys the run cannot take in is `config_diff` with `config_amend_refused` and `config_amend_repository_keys_allowed` (vocabulary.json).
  - Stale waves come from `state.stale_waves` and `WAVE_INPUTS`: the first wave whose recorded input hash differs, and every later wave that has a record (state.py:578-593, 392-451).
- Line 13: command file `commands/iteration-plan.md` has the `--resume <run-id>` flag; the driver takes `--run`. `DEFAULT_RUN_ROOT` is `~/.local/state/superclaude/iteration-plan/runs` (config.py:21). `Run.id` is the folder name (state.py:82), so the folder is `<run_root>/<run-id>`. `state.hold` refuses another session's run (state.py:186-191). `worker --take-over` exists and is registered with `lock_skip="take_over"` (iterplan.py:826, 902).
- Line 15: `state.ends_0` requires config.lock.json, facts.json, record.md, state.json and `_ok(run, "intake", 0)`. `_ok` requires the latest wave-0 intake receipt to have status "ok". A wait (exit 5) writes a receipt with no wave, so it cannot count as the end.

Code files read: scripts/iterplan.py (1-410, 400-525, 525-660, 810-905), scripts/lib/intake.py (all), scripts/lib/branches.py (all), scripts/lib/rulings.py (all), scripts/lib/state.py (100-230, 290-630, 700-830, 927-950). Data files: data/vocabulary.json (the keys listed above), data/error-codes.json (code presence, ROLE-UNRESOLVED entry). Also SKILL.md (error table) and commands/iteration-plan.md (flags). No other sentence in the file makes a claim that the code or data decides.
## Counts
blocking=0 medium=0 note=0
