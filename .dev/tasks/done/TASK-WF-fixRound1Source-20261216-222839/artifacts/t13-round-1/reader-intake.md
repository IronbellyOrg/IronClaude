# Reader report: src/superclaude/skills/sc-iteration-plan-protocol/refs/intake.md
Status: complete
## Findings
none
## Checked
Read refs/intake.md in full (14 lines, 7 statements) and compared each with the code and data:
- Verb and flags: `intake [--config] [--iteration] [--session-model]` and `--amend`, with `--run` (iterplan.py:533-549, 245-261, `_intake` 552-640). `--resume` is not a driver flag; it is a flag of the slash command (commands/iteration-plan.md:9,24,34), and the driver takes `--run <run dir>`. Matches the sentence.
- "Reads the team file and live GitHub, makes the run folder, records the facts": intake.gather, write_new_run, write_facts (lib/intake.py:454-583, 625-640).
- "With --run and no --config the team file is the one recorded in the run": `path = a.config or recorded config pointer/path` (iterplan.py:567-575).
- Result line contents: kv iteration, repositories, watcher_ready, approver_rule (watched repositories only), review_engine, plus run= and dir= added by the driver (iterplan.py:614-627, 405-412).
- Wait: unresolved role gives Result "wait" exit 5 with `intake.wait_text`, which ends in exactly one `DECISION NEEDED:` line naming every `<repo>:<role>` (lib/intake.py:586-592; lib/branches.py:45-54 gives the per-role lines without that prefix). Code E-ITER-ROLE-UNRESOLVED is a wait, exit 5 (data/error-codes.json:88-93).
- Ruling command: `ruling add` has `--kind --key --value --reason --source` and `--run` (iterplan.py:476-527). `branch-role` is a valid kind, approver-only, needs a quoted source, key `<repository key>:<daily|staging|release>`, value is the branch (lib/rulings.py:177-185, 250-254; data/vocabulary.json ruling_kinds, ruling_kinds_approver_only, branch_roles). Rerunning `intake --run` reads rulings (iterplan.py:592) and branches.resolve uses them (lib/branches.py:102-111).
- Amend: `intake --run --amend` writes one `config-change` ruling per changed key (lib/intake.py:681-705); a changed file without --amend is refused with E-ITER-CONFIG-INVALID (iterplan.py:576-585; error-codes.json:32-37); keys the run cannot take in are refused (`config_amend_refused`, repositories other than `watched`; lib/intake.py:654-678); staleness is the first wave whose input hash differs and every later wave with a record (lib/state.py:578-593, WAVE_INPUTS 392-451, reset_config_baseline 708).
- Run folder: `<run_root>/<slug>-<timestamp>`, `Run.id` is the folder name, run_root from the team file with a default (lib/state.py:78-82, 119-151; lib/config.py:21, 528). Another session's run is refused with "resume with --take-over" (lib/state.py:179-192); `worker --take-over --run` moves the lock (iterplan.py:825-848, 902).
No sentence names a file, ref, verb, flag, key, code or path that is absent, and none gives an exit code the code does not give.
Files read: scripts/iterplan.py, scripts/lib/intake.py, branches.py, rulings.py, state.py (parts), config.py (grep), data/vocabulary.json, data/error-codes.json, commands/iteration-plan.md (grep), SKILL.md (grep).
## Counts
blocking=0 medium=0 note=0
