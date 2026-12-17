sha256 of the file the reader was given: 80e0f7fc9e99eea06b053198dda10383da3f360ebd70e23efb2bca2746134204
reader prompt: ./artifacts/reader-prompts/final-design-spec-read-1.md

**Disagreements**

**A1. COMPLETE-CLAIMING: "every later verb of that run refuses until the person reinstalls the skill and starts a new run"**
- Code: `scripts/iterplan.py:2525-2548` (`_status`), registered at `scripts/iterplan.py:2551` with `needs_run=False`.
- Every verb that needs a run goes through `state.hold`, which calls `refuse_if_stopped` (`scripts/lib/state.py:179-192`). `intake --run` also calls `state.hold` (`scripts/iterplan.py:563`), and `worker --take-over` calls `refuse_if_stopped` directly (`scripts/iterplan.py:394-397`). All of those refuse a stopped run with exit 4.
- `status` is the exception. It never calls `hold` or `refuse_if_stopped`. It opens the run at `scripts/iterplan.py:2525` and writes a status report. With `--final` it closes the run. `check_lock` and `values_for` deliberately handle a stopped run: `check_lock` skips the lock check when `stopped` is set (`scripts/lib/closeout.py:463-475`), and the next-step text for a stopped run reads "reinstall the skill ... then start a new run with intake" (`scripts/lib/closeout.py:278-287`).
- What is wrong: the sentence reads as the whole rule, but `status` and `status --final` still run on a stopped run.

**O1. "before any worker wave has recorded one, nothing stops"**
- Code: `scripts/iterplan.py:576-585`, `scripts/lib/intake.py:688-689`.
- When an `--amend-config` edit changes no value, `amend` returns `[]` before rewriting `config.lock.json` (`scripts/lib/intake.py:688-689`). The lock file then no longer matches the edited file.
- A later `intake --run` without `--amend` compares the lock hash with the loaded file hash and stops with `E-ITER-CONFIG-INVALID` ("the team file changed since the run was made: use intake --amend"), exit 2 (`scripts/iterplan.py:576-585`).
- This is not the install-hash stop and it sets no `stopped` state. The sentence is about the install-hash baseline, so a reader could take it narrowly. It says "nothing stops", though, and in this no-value-edit case something does stop.
- Because the lock is never rewritten for a no-change amend, the same `intake` stop recurs.

**Notes (N)**

**N1. "the config file the run was started with"**
- Code: `scripts/iterplan.py:833-834`, `scripts/lib/intake.py:555-559`.
- The config hash is taken from `facts["config"]["path"]`. That is the resolved team file, which is the pointer's target if a pointer was used. `write_facts` rewrites it on every `intake --run`, including an amend (`scripts/iterplan.py:608`).
- If an amend passes a different `--config`, the hashed file is that one, not the file the run started with.
- Both the wave-start check and the end check use this path (`scripts/iterplan.py:852, 877`). I rate it wording only, because it changes nothing for the normal single-file case.

**What held (read against the code, no disagreement)**
- **Hash record at wave start:** the driver records the SHA-256 of the skill folder's `scripts/`, `data/` and `templates/`, the agent copy, the guard script and the config file (`scripts/lib/state.py:663-678`).
  - The agent and guard come from the preflight's choice (`scripts/lib/workers.py:256-262`, `scripts/lib/workers.py:207-213`).
  - The record is made once per wave: `start_wave` returns early when the wave already has a snapshot (`scripts/lib/workers.py:254-255`).
- **End check:** it recomputes the same set (`scripts/lib/workers.py:497-509`).
- **Stop on a difference:** the stop code is `E-ITER-OVERWRITE-REFUSED` with exit 4 (`scripts/lib/state.py:705`, `data/error-codes.json:130-134`). The stop is written to `state.json` and `record.md` (`scripts/lib/state.py:696-704`).
- **Amend resets the baseline only when a changed key is taken in and a baseline exists:**
  - `amend` returns early with no change when no key differs (`scripts/lib/intake.py:688-689`).
  - Otherwise it rewrites the lock and calls `reset_config_baseline` (`scripts/lib/intake.py:703-704`).
  - That function does nothing unless `state["install"]` exists, which only a worker wave start records (`scripts/lib/state.py:708-713`, `scripts/lib/state.py:681-684`).
- **A no-value edit moves no baseline:**
  - The baseline is a hash of the file bytes (`scripts/lib/state.py:677`), so any byte change makes the file no longer match it.
  - The mismatch stops the run at the first-time start of a later worker wave (`scripts/lib/workers.py:256-259`) and at the end check of a started wave (`scripts/lib/workers.py:500-509`).
  - A wave already started does not re-check at start (`scripts/lib/workers.py:254-255`), which is why the sentence names only the end check for it.
- **No baseline recorded yet:** `check_install` returns when `state["install"]` is empty. The first wave start then records the current hashes, including the edited file (`scripts/lib/state.py:690-691`, `scripts/lib/workers.py:260-263`).
- **Test bullet:** "an `--amend-config` that takes in a changed key resets the config baseline once a worker wave has recorded one" agrees with `scripts/lib/state.py:708-713` and `scripts/lib/intake.py:704`.

**Not verified / not read**
- The flag is spelled `--amend-config` in the text. In the code it is `intake --amend` with a required `--run` (`scripts/iterplan.py:542-543, 558-559, 586`). I did not read `coordinator.md`, so I could not check how that layer maps one to the other. I do not report it as a disagreement.
- I did not read `tree_hash` or the preflight internals beyond what picks `agent` and `guard`.
- The test bullet also says "and every later verb refuses". It sits outside the sentence I was told to read, but it carries the same claim as A1.
