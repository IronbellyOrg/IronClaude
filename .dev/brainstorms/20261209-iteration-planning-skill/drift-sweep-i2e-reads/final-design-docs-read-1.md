sha256 of the file the reader was given: 03ac149cd6afd1bad9218a9511f65061222838d144580827e0291442d6d2c628
reader prompt: ./artifacts/reader-prompts/final-design-docs-read-1.md

**Disagreements (A and O)**

**A1. "every later verb of that run refuses" (install-folder paragraph).**
- Code: `state.check_install` writes `stopped` into state.json (`state.py:695-705`). `refuse_if_stopped` is called only from `state.hold` (`state.py:192`) and from the `lock_skip` branch in `iterplan.py:395`.
- `status` is registered with `needs_run=False` (`iterplan.py:2551`). `_status` never calls `hold` or `refuse_if_stopped` (`iterplan.py:2499-2548`).
- `status --final` goes through `closeout.check_lock`, which skips the other-session refusal when `stopped` is set (`closeout.py:466-470`). `closeout.close` then closes the run.
- Result: after the stop, `status` and `status --final` still run on that run and exit 0. The other verbs refuse with exit 4. The sentence reads as the whole rule (COMPLETE-CLAIMING), and the `status` exception is not stated.
- Not verified: `data/error-codes.json` line 104 says "`status` takes no lock". I did not read that row's full text for `stopped`.

**A2. "the config file the run was started with" (install-folder paragraph).**
- Code: the path hashed is not fixed at the start of the run. Every caller passes `_config_path(ctx)`, which is `facts["config"]["path"]` (`iterplan.py:833-834`, `:852`, `:877`).
- `intake` rewrites `facts["config"]["path"]` from the loaded file on every call, including `--amend` (`intake.py:555-558`; `iterplan.py:608`).
- `end_check` uses `snap["config"]` only when `config_path is None` (`workers.py:497-498`). The driver always passes a path.
- Result: after an `--amend` run with `--config` naming a different file, the hashed file is the new one. The text is true only when no such amend happened.

**Omissions (O):** none that I could verify beyond A1.

**Notes (N)**
- N1. The text and the test bullet say `--amend-config`. The driver flag is `intake --amend` (`iterplan.py:543`). The string `--amend-config` does not appear in `scripts/`. Only `SKILL.md` and `commands/iteration-plan.md` contain it, and I did not read those.
- N2. "the start of a later worker wave ... stops the run": `start_wave` runs the preflight first (`workers.py:250-252`). A preflight refusal raises E-ITER-WORKER-STALLED and the install check is never reached. The check also runs only on the first start of a wave: `if str(wave) in _snapshots(st): return pre` comes before it (`workers.py:254-255`). The text does not claim otherwise.

**What held**
- "records the SHA-256 of the installed skill folder's `scripts/`, `data/` and `templates/`, of the agent copy ..., of the guard script and of the config file": equal (`state.py:663-678`; `workers.py:256-263`). The agent copy and guard come from the preflight.
- "At the start of each worker wave" and "the wave's end check recomputes them": equal (`workers.py:256-263`, `:496-505`).
- "A difference stops the run with `E-ITER-OVERWRITE-REFUSED` (exit 4)": equal (`state.py:705`; `error-codes.json:130-134`).
- "the driver records the stop in `state.json` and `record.md`": equal (`state.py:696-704`).
- "`--amend-config` resets the config file's baseline when it takes in at least one changed key": equal.
  - `intake.amend` returns `[]` early when `config_diff` finds no changed key (`intake.py:688-689`).
  - Otherwise it calls `state.reset_config_baseline(run, new_loaded["sha256"])` (`intake.py:704`).
  - A refused key raises `E-ITER-CONFIG-INVALID` before anything moves (`intake.py:661-676`).
- "and a worker wave has already recorded one": equal. `reset_config_baseline` acts only `if state.get("install")` (`state.py:711`). `install` starts as `None` (`state.py:147`) and `record_install` sets it (`state.py:683`).
- "an edit that changes no value moves no baseline": equal. `config_diff` compares parsed JSON values (`intake.py:654-678`), so a whitespace or key-order edit gives no changed key.
- "once a worker wave has recorded one, the edited file no longer matches it ... stops the run" (at the next wave start or at the end check of a started wave): equal. The baseline keeps the old hash and the live file hash differs (`state.py:692-705`; `workers.py:256`, `:500`).
- "before any worker wave has recorded one, nothing stops": equal. `check_install` returns when `state.get("install")` is falsy (`state.py:690-691`).
- "the first worker wave records the edited file as the baseline": equal. `start_wave` records hashes of the current file (`workers.py:260-263`).
- Test bullet, `--amend-config` sentence: "takes in a changed key resets the config baseline once a worker wave has recorded one" agrees with `state.py:708-713` and `intake.py:704`. The `E-ITER-OVERWRITE-REFUSED` part of the same bullet agrees with `state.py:687-705`.

**Not read:** the rest of the design doc, `SKILL.md`, `commands/iteration-plan.md`, `tests/`, `.dev/`, and the full text of the long `error-codes.json` rows (omitted from my grep output).

| Status | Result |
|---|---|
| DONE | Read the paragraph and the test bullet against `state.py`, `workers.py`, `intake.py`, `config.py`, `iterplan.py` and `error-codes.json`. Found one A (A1, stop refusal), one A on wording (A2, config path) and two N. |
| NEXT | None from me. |
