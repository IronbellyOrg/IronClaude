sha256 of the file the reader was given: cf4d0bf3bdf106c4b9f375921f5c190170f902d073ce08317e0753a2590bb2e7
reader prompt: ./artifacts/reader-prompts/final-design-spec-read-2.md

**Disagreements**

A (text states something the code does not do): none found.

O (omits a condition the code enforces), COMPLETE-CLAIMING:

1. Text: "every later verb of that run refuses until the person reinstalls the skill and starts a new run."
   - The code lets `status` run on a stopped run. `status` is registered with `needs_run=False` (`iterplan.py:2551`), so the shared run opening skips `state.hold`, which is where `refuse_if_stopped` is called (`state.py:179-192`).
   - `_status` calls `state.open_run` (`iterplan.py:2525`) and never calls `refuse_if_stopped`. `status --final` goes through `closeout.check_lock`, which skips the other-session lock refusal when the run is stopped (`closeout.py:463-475`). A stopped run can therefore be reported on and closed.
   - Every other registered verb, `intake --run` and `worker --take-over` included, does refuse. `intake` calls `state.hold` at `iterplan.py:563`. `worker` has `lock_skip="take_over"`, and the shared run opening calls `refuse_if_stopped` for that flag at `iterplan.py:394-397`.
   - `data/error-codes.json:132` says the same: "`status` does not".
   - The sentence reads as the whole rule.

**Notes (wording only)**

- N1. Text: "`--amend-config`". The driver flag is `intake --run <dir> --amend` (`iterplan.py:542-543`, `558-559`). The string `--amend-config` appears in the code only in the docstring at `state.py:709`. I did not read `SKILL.md`, which I was not assigned. A grep of it shows the same name as a skill-level flag mapped to `intake --run <run dir> --amend`. I did not check whether the design spec defines that mapping.
- N2. Text: "the config file the run was started with". The config hashed is `facts.json` `config.path` (`iterplan.py:833-834`). `intake --amend` rewrites that value from the newly loaded file (`intake.py:555-559`, `iterplan.py:608`). After an amend with a different `--config`, it is the amended file, not the one the run started with.
- N3. Text: "takes in at least one changed key". `config_diff` can refuse a changed key instead of taking it in: a key in `config_amend_refused`, or a change to anything but the watched switch inside `repositories`. That raises `E-ITER-CONFIG-INVALID` with exit 2 and moves no baseline (`intake.py:654-678`). The sentence does not claim every key is taken in.

**What held (compared and equal)**

- Baseline reset: `state.reset_config_baseline` (`state.py:708-713`) moves only `baseline["config"]`, and only when `state.get("install")` is set, meaning a worker wave has recorded one. That matches "a worker wave has already recorded one" and "resets the config file's baseline".
- "at least one changed key": `intake.amend` returns `[]` before `reset_config_baseline` when `config_diff` is empty (`intake.py:687-689`). A no-value edit therefore moves no baseline, and `config.lock.json` is not rewritten.
- Reset value: `reset_config_baseline` is called with `new_loaded["sha256"]` (`intake.py:704`). That is the SHA-256 of the same bytes `install_hashes` hashes for the config file (`config.py:147`, `state.py:677`).
- "Once a worker wave has recorded one, the edited file no longer matches it": after a no-value edit, the file hash differs from the baseline.
- "the start of a later worker wave ... stops the run": `start_wave` calls `check_install` before `record_install` for a wave with no snapshot yet (`workers.py:254-263`). A wave already snapshotted returns early.
- "the end check of a wave already started, stops the run": `end_check` calls `check_install` with `snap["agent"]`, `snap["guard"]` and the config path (`workers.py:497-509`).
- "Before any worker wave has recorded one, this hash check stops nothing": `check_install` returns when `state.get("install")` is empty (`state.py:690-691`).
- "the first worker wave records the edited file as the baseline": `record_install` writes the current hashes (`state.py:681-684`).
- The set of hashes: `scripts/`, `data/`, `templates/`, the agent copy, the guard script and the config file (`state.py:671-678`). The agent and guard come from the preflight (`workers.py:207-213`, `258`).
- Recording at wave start and recomputing at the end check: worker waves are 2, 3, 4 and 9 (`workers.py:23`).
- Stop behaviour: error code `E-ITER-OVERWRITE-REFUSED` with exit 4, the stop recorded in `state.json` and as a `STOP` line in `record.md` (`state.py:695-705`), and the message "reinstall the skill and start a new run" (`state.py:716-723`). `data/error-codes.json:130-134` agrees on code, effect `stop` and exit 4.
- Test-list bullet `test_state.py`, the `--amend-config` clause: "takes in a changed key resets the config baseline once a worker wave has recorded one" matches `intake.amend` plus `reset_config_baseline`. The same N1 flag-name note applies.

**Not read or not verified**

- I did not read the rest of the paragraph's final sentence (section 18 and what an injected driver edit can hide), which no code in my scope can confirm.
- I did not read the other clauses of the `test_state.py` bullet, as instructed. Its "every later verb refuses" clause has the same wording as defect 1, but I did not grade it.
- I did not read `SKILL.md`, `refs/intake.md`, `.dev/`, `tests/`, or the `VOCAB` data behind `config_amend_refused` and `config_amend_repository_keys_allowed`. I know those keys exist but not their contents.
- I did not trace `workers.preflight` beyond its return value.

Files read, all under `/home/coder/workspaces/worktrees/IronClaude/iteration-plan-build-i2/src/superclaude/skills/sc-iteration-plan-protocol/`:
- `scripts/lib/state.py`
- `scripts/lib/workers.py`
- `scripts/lib/intake.py`
- `scripts/lib/config.py`
- `scripts/lib/closeout.py` (the `check_lock` part only)
- `scripts/iterplan.py`
- `data/error-codes.json`

| Status | Result |
|---|---|
| DONE | Read the paragraph against the code. Found 1 omission (O, complete-claiming: `status` still runs on a stopped run) and 3 wording notes. |
| NEXT | None. |

I skipped writing wording fixes, as asked, and did not run anything.
