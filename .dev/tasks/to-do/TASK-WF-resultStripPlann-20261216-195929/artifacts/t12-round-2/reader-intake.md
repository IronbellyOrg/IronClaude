# Reader report: refs/intake.md
Status: complete
## Findings
none
## Checked
File read in full (15 lines, every sentence and bullet). Compared against the code and data below, line by line.

- Verb and flags (intake.md:3): `_intake_args` and `_intake` in `scripts/iterplan.py:532-643` give `--config`, `--iteration`, `--amend`, `--session-model`; `--run` and `--session` come from `build_parser` (iterplan.py:245-261). The run folder goes under `cfg.run_root` or `config.DEFAULT_RUN_ROOT` (`lib/intake.py` `write_new_run`; `lib/config.py:21`, `:528`). No run folder or file is written before `gather` returns (intake.py `gather`, `write_new_run`). `state.hold` only reads the lock. Every stop code raised in `lib/intake.py`, `lib/branches.py`, `lib/state.py` and `lib/gh.py` is a row of the SKILL.md error table (SKILL.md:119-156). An unresolved role is the `Unresolved` wait (`lib/branches.py`), not a raise.
- `--run` without `--config` (intake.md:5): iterplan.py:565-575 takes the config path or pointer recorded in `facts.json`.
- Result line (intake.md:7): the kv at iterplan.py:615-627 holds iteration, repositories, watcher_ready, approver_rule (watched repositories only), project_write, review_engine. `_main` adds `run=` and `dir=` (iterplan.py `_main`, `kv.setdefault`).
- Wait (intake.md:11): `Result("wait", 5, ...)` at iterplan.py:632. `intake.wait_text` gives one `DECISION NEEDED:` line that names every `repo:role`. `branch-role` is approver-only (`data/vocabulary.json` `ruling_kinds_approver_only`). `lib/rulings.py` `_check_value` gives the key shape `<repository key>:<daily|staging|release>`. `--kind`, `--key`, `--reason` and `--source` are required (iterplan.py:446-453). The source must hold a quoted phrase (`RE_QUOTE`, `rulings.add`). Rerunning `intake --run` takes the ruling in (`branches.resolve`).
- Amend (intake.md:12): `intake.amend` writes one `config-change` ruling per changed top-level key. `config_diff` refuses the `config_amend_refused` keys and any repositories change other than `watched`, as `E-ITER-CONFIG-INVALID` with "start a new run". iterplan.py:576-585 refuses plain `intake --run` on a changed file. `state.stale_waves` marks the first wave whose input hash changed and every later wave that has a record. `config_slice` and `config_first_wave` (vocabulary.json:418) fix the first wave per key.
- Run folder and resume (intake.md:13): the driver has no `--resume`; the command has `--resume` and `--amend-config` (commands/iteration-plan.md:9, :36). SKILL.md:27-34 maps `--resume` to `--run <run dir>`. `Run.id` is the folder name, and `create_run` builds `<run_root>/<slug>-<date>-<time>`. The default run root matches `config.DEFAULT_RUN_ROOT`. `state.hold` refuses another session's run with "resume with --take-over". `worker --take-over` exists (iterplan.py:825-826, :853-855).
- End of wave (intake.md:15): `state.ends_0` needs the four files and an `ok` receipt from `intake` at wave 0. `_finish` and `RECEIPT_STATUS` give `ok` for exit 0 and `wait`, with no wave, for exit 5.

Code files read: scripts/iterplan.py (lines 1-445, 525-660, 786-860), scripts/lib/intake.py (all), scripts/lib/branches.py (all), scripts/lib/rulings.py (all), scripts/lib/state.py (open_run, create_run, lock functions, config slice functions, WAVE_INPUTS, stale_waves, reset_config_baseline, ends_0), scripts/lib/gh.py (GhError and the read-failure code), scripts/lib/config.py (grep of run_root and pointer); data/vocabulary.json; SKILL.md lines 20-40 and 119-156; commands/iteration-plan.md.

No sentence disagrees with the code or data. Edges that are not disagreements: with `--run` and a `facts.json` that is absent, the config falls back to the install default (iterplan.py:565-575), and the file does not claim otherwise. `open_run` tightens the folder mode, which is not a data write.
## Counts
blocking=0 medium=0 note=0
