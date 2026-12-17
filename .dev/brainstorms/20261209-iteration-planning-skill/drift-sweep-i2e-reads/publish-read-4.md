sha256 of the file the reader was given: 498e3ad8e0bb4ccd1f94513ba5987b64164fda2072c5f7a22b74b6c1283edc35
reader prompt: ./artifacts/reader-prompts/publish-read-4.md

**Disagreements (A and O)**

A1. Order of the facts.json steps.
- Text line 8: "The `facts.json` of the run, when it has one, must parse as JSON and hold what the call reads back from it. The team file must load." This is followed by "Those steps come in this order."
- Code: `iterplan.py:565-566` parses `facts.json`. `iterplan.py:567-574` reads `recorded["config"]["pointer"]` and `["path"]` before the load, but only when `--config` is absent. `iterplan.py:575` loads the team file. `iterplan.py:576-585` runs the unchanged-file check, and `iterplan.py:586-590` runs the amend change check. Only after those, at `iterplan.py:591`, does the call read `recorded["iteration"]["title"]`, and only when `--iteration` is absent.
- What is wrong: the parse and the config read-back come before the team-file load, as the text says. The iteration-title read-back comes after the team-file load, the unchanged-file check and the amend change check. The text puts all of "hold what the call reads back" ahead of the team-file load.
- Effect: a `facts.json` that parses but lacks `iteration.title` is reported only after the team file has loaded and the later checks have passed. Either way the call ends before the line is added, so only the order of the refusals changes.

I found no O (omission) disagreements.

**Notes (N)**

N1. Line 7: "opening the run only takes the group and other permission bits off the run folder".
- `state.py:91-106` (`tighten`) does this for the run folder and every folder and file under it. Links are skipped, and the owner's bits stay.
- `state.py:109-116` (`open_run`) is the caller.
- The text could be read as the top folder only.

N2. Line 8: "Without `--amend`, the team file must be the file the run was made with."
- `iterplan.py:576-585` compares the SHA-256 of `config.lock.json` with the SHA-256 of the loaded team file. This is a content-bytes comparison, not a path or identity check.
- An identical copy at another path passes. A missing `config.lock.json` hashes as "absent" and is refused.

N3. Line 8: "With `--amend`, the changes must be ones a run can take in, and `config.lock.json` and the team file must parse as JSON."
- `iterplan.py:586-590` parses both files first, as arguments to `config_diff`. The change check comes second. The text lists them in the reverse order.

N4. Line 10: "the config fields of this wave ... nothing uses them yet".
- `data/vocabulary.json:435-436` gives `publish_skill` and `publish_monitor` a first wave of 12.
- `state.py:296-314` (`config_slice`) and `state.py:449` (`WAVE_INPUTS[12]`) put them into the wave 12 and wave 13 input hash.
- `state.py:317-336` leaves them out of the plan hash.
- No verb records a wave 12 receipt, so nothing acts on that hash. No publish step reads the values.

**What held**

Line 6 and the not-built path:
- `publish-prep` is in `ALL_VERBS` but never registered (`iterplan.py:103`, `iterplan.py:382-384`).
- It maps to wave 12 (`iterplan.py:113`).
- It prints one line with status `not-built` and the message `wave 12 not built in this version`, then returns 2 (`iterplan.py:320-338`).
- That string matches `vocabulary.json:303`.

Line 7, `publish-prep` writes nothing else:
- The call opens the run with `open_run`, which tightens permissions (`state.py:109-116`).
- It then holds the lock (`iterplan.py:330-334`; `state.py:179-192`).
- It appends the line only when `has_unbuilt_line` is false (`state.py:618-619`).
- A stopped run, a run held by another session and a missing run all raise errors that are swallowed (`iterplan.py:335-336`). No line is written in those cases, and no receipt or record line is written either (`_finish` is not reached).

Line 8, the wave end and where the line comes from:
- `ends_12` is `has_unbuilt_line` (`state.py:916-917`), which needs an exact line match.
- A new run's `record.md` gets the line from `record_stub` (`intake.py:602-616`; `templates/record.md:10-11`; `UNBUILT_WAVES` is 8 and 12).
- `intake --run` adds the line through `ensure_unbuilt_lines` (`intake.py:643-646`; `iterplan.py:609`). That call is the last statement of the `try`, after `write_facts`.
- Wave 13 reads the line through `unbuilt_waves` (`closeout.py:102-103`, `closeout.py:250-256`).

Line 8, the step list against `iterplan.py:555-609`:
- The run must exist, the session must hold it, and it must not be stopped (`state.open_run`, `state.hold`, `refuse_if_stopped`).
- `facts.json` is parsed when present.
- The team file loads (`config.load`).
- The unchanged-file check applies only without `--amend`.
- `config_diff` runs only with `--amend`.
- `load_rulings` goes through `tables.read`, which raises `TablesError`.
- `gather` makes the live reads, and branch-role waits are returned, not raised (`intake.py:454-583`).
- `amend` writes one ruling per changed key, then the backup, the lock file and the baseline (`intake.py:681-705`).
- `write_facts` comes next, and `ensure_unbuilt_lines` is last.
- A branch-role wait still gets the line, because the result is built after `ensure_unbuilt_lines` (`iterplan.py:631-639`).
- `json.loads` errors and file I/O errors are not in `KNOWN_ERRORS`. They end the call uncaught, which matches the text's "any other error ... also ends the call".

Line 9:
- `closeout.published` (`closeout.py:110-117`) returns null unless `publish/` holds a sub-folder. It looks only at folders, not files.
- No code under `scripts/` creates `publish/`.

Line 10, config values:
- `config.py:534-550` handles `publish_skill`. It defaults to `pr-submit` (`config.py:24`). It accepts `none` or a name matching `RE_SKILL` (`config.py:42`, `^[a-z][a-z0-9-]{0,63}$`). Anything else raises `E-ITER-CONFIG-INVALID` (`config.py:101-102`, `config.py:213-217`).
- `config.py:548-550` handles `publish_monitor`. `_int` refuses bools and non-integers and enforces 0 to 3. The default is 3.
- `error-codes.json:32-36` lists `E-ITER-CONFIG-INVALID` with exit 2.

Line 11:
- `brief.py:481-498` parses `without`, then `no-publish`, then `accept-findings`, in that order.
- `iterplan.py:2336` records `no_publish` as `yes` or `no`.
- No code reads that column. The only other mention is the `ruling approve` output at `iterplan.py:2348`.

Line 12:
- `closeout.py:222-257` (`escalations`) appends `wave {n} is not built: ...`, which starts with `wave 12 is not built` (`vocabulary.json:304`).
- `outcome_of` returns `partial` when items exist and `stopped` when there is a stop (`closeout.py:260-261`).
- `values_for` gives no items when a stop is set (`closeout.py:278-280`). A stop is either the forced `--stop` code or the one in state.
- `iterplan.py:2503-2524` covers the `--stop` branches. Wait codes (exit 5) and the `NO_BLOCK` codes (`E-ITER-NOT-A-PERSON-SESSION`, `E-ITER-USAGE`) print no block. Other codes print the block as `stopped` with no escalations.

**Not verified**

- "The fourth wait (the publication hand-off) does not occur" and "the design is that ... calls, with the `Skill` tool, only the skill that `publish_skill` names": these describe the wait count and the intended design. They are not stated in any of the named code files. The only matching code fact is that no wave 12 wait is emitted anywhere in `scripts/`.
- `closeout.py:70-77` and `iterplan.py:2503-2506` for `status --stop <code>`: I did not check each code in `error-codes.json` for exit 5, beyond confirming that `WAIT_CODES` is built from `exit == 5`.

**Not read**

I did not open `rulings.py`, `planrecord.py`, `render.py`, `tables.py` beyond `read`, `keys.py` or the rest of `iterplan.py`. I read `brief.py` and `vocabulary.json` only where the text's claims reached them.
