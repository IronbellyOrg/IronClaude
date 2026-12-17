sha256 of the file the reader was given: 314402f0508822baacdf5bccfb61ea1dc76a917c6feb0f6cc1cd2b79ba29e01e
reader prompt: ./artifacts/reader-prompts/design-docs-read-1.md

**Disagreements (A and O)**

**A1: "every later verb of that run refuses until the person reinstalls the skill and starts a new run"**
- `status` does not refuse a stopped run. It is registered with `needs_run=False` (`iterplan.py:2551`), and `_status` (`iterplan.py:2499-2548`) never calls `state.hold` or `state.refuse_if_stopped`.
- The refusal lives only in `state.hold` (`state.py:179-192`) and in the `worker --take-over` branch (`iterplan.py:394-397`).
- `status --final` also works on a stopped run. `closeout.check_lock` (`closeout.py:463-475`) skips the other-session lock refusal when `state.json` holds a `stopped` entry, and `closeout.py:284-285` has status text for exactly this stop.
- Verbs that are not built also do not refuse. `not_built` (`iterplan.py:328-338`) catches the `hold` error with `except KNOWN_ERRORS: pass` and prints not-built with exit 2.
- The text reads as the whole rule, so this is COMPLETE-CLAIMING. `data/error-codes.json:132` says "`status` does not" refuse.

**A2: "the config file the run was started with"**
- The file hashed is `facts.json` `config.path` (`iterplan.py:833-834`), which is the resolved team file after following a pointer (`config.py:123-153`).
- `intake --amend --config <other path>` rewrites `facts.json` through `intake.gather` and `write_facts` (`intake.py:552-559`, `iterplan.py:567-575, 593-608`), even when no key changed. After that, later wave starts and end checks hash the other file.
- So the file is the one `facts.json` currently names, not always the one the run started with.

**O1: first two sentences ("records the SHA-256 ... and the wave's end check recomputes them")**
- At a wave start the driver compares before it records. `start_wave` (`workers.py:254-263`) calls `check_install` against the baseline from the previous wave start, and only then calls `record_install`.
- A change made between waves, or between a wave and its rebuild, stops the run at the next wave start. A rebuild drops the start record (`workers.py:632`).
- Only the later `--amend-config` sentence mentions a wave-start stop, and only for the config file.
- Within one wave the compare is skipped. If that wave already has a start record, `start_wave` returns early (`workers.py:254-255`). For that wave only the end check compares.

**O2: "SHA-256 of the installed skill folder's `scripts/`, `data/` and `templates/`"**
- `tree_hash` (`state.py:227-235`) skips anything with `__pycache__` in its path and any `.pyc` file. A change to those is not seen.
- It also hashes the three folders as one combined digest each, with relative paths and bytes. The text does not say this, but the digest does cover every other file under them.

**Notes (N)**
- None.

**What held (compared and found equal)**
- The six hashed items match `install_hashes` (`state.py:663-678`): `scripts/`, `data/`, `templates/`, the agent copy, the guard script and the config file.
- The agent copy and guard script are the `agent` and `guard` the preflight returned (`workers.py:207-213`, used at `workers.py:256-263`). The end check uses the paths saved at wave start (`workers.py:497-505`).
- `<skill base>` is the folder that holds `scripts/` (`state.py:24`).
- Recording happens once per worker wave. The early return at `workers.py:254` means a second worker in the same wave records nothing.
- A difference raises `E-ITER-OVERWRITE-REFUSED` with exit 4 (`state.py:705`, `data/error-codes.json:130-135`).
- The stop is written to `state.json` as `stopped` and to `record.md` as a `STOP E-ITER-OVERWRITE-REFUSED` line (`state.py:696-704`).
- `state.hold` refuses a stopped run (`state.py:192`), and the message says to reinstall the skill and start a new run (`state.py:719-723`). No code clears `stopped`.
- `--amend-config` is the command-level flag for the driver's `intake --run <dir> --amend` (`SKILL.md:30`). The driver resets only the config baseline (`intake.py:681-705`, `state.py:708-713`).
- The baseline is reset only when `config_diff` returns at least one changed key (`intake.py:688-689`). It is reset only if `state["install"]` already exists (`state.py:711`), meaning a wave has recorded a baseline.
- An edit that changes no value but changes the file's bytes moves no baseline. The next `start_wave` for a new wave, or the `end_check` of a started wave, then stops the run (`workers.py:254-263, 500`).

**Not checkable (no driver code)**
- "This is the control for the window the preflight cannot close."
- "they cannot prove that a driver changed by an injected edit did not hide one (section 18)". The hashes are computed by the driver, which sits in `scripts/` (`state.py:663-678`). The design-level claim and the section 18 reference are not checkable against code.

**Not read**
- I did not read these code files in full. I read only the parts that touch hashing, the stop, `hold`, `status`, `intake --amend` and the config path, using targeted reads and greps. The files are `state.py` (lines 120-260 and 540-740), `workers.py` (lines 100-665), `iterplan.py` (lines 300-470, 520-700, 800-910 and 2455-2553), `intake.py` (lines 600-730), `config.py` (`load`) and `closeout.py` (`check_lock`, plus a grep). I also read `data/error-codes.json` lines 120-145 and grepped `SKILL.md`.
- I did not read `review.py`, `qa.py`, `apply.py`, `readycheck.py`, `gh.py`, `rulings.py`, `live.py`, `brief.py`, `render.py`, `tables.py`, `keys.py`, `data/vocabulary.json` or `cli/review/ledger.py`. Nothing in this paragraph names them.
- I did not open `.dev/`, `tests/` or any design document other than the one paragraph and a grep of the flag name.
