# Task 11 final reads, worker `return`

Files: refs in `src/superclaude/skills/sc-iteration-plan-protocol/refs/` (called S/refs). Reader reports: `drift-sweep-i2e-reads/final-<text>-read-<k>.md`. Reader prompts: `.dev/tasks/to-do/TASK-WF-buildI2ERequest-20261215-214625/artifacts/reader-prompts/final-<text>-read-<k>.md` (the exact filled template; the prompts of one text are identical). Pin changes: `/tmp/i2e/pins-return.md`. The sha256 given for each text at the start of the round was checked against the last event of its earlier section in `drift-sweep-i2e.md`: return-contract abf704e5..., publish 5fdd9b63..., handoffs 870697e7..., refresh 06d0612d... (all equal).

Code read for every carried lead (whole functions): `scripts/iterplan.py` (`_intake` 552-640, `not_built` and `_loose` 320-350, `_main` 362-422, `KNOWN_ERRORS` 61-71, the `worker` registration with `lock_skip` 394-397 and 837-848), `scripts/lib/state.py` (`tighten`, `open_run`, `hold`, `take_over`, `sha256_file`, `worker_started`, `check_overwrite`, `check_install`, `refuse_if_stopped`), `scripts/lib/intake.py` (`config_diff`, `amend`), `scripts/lib/tables.py` (`read`, `check_row`).

## Final read: return-contract

Text: `S/refs/return-contract.md`.

Carried leads:
- Lead 2 (line 3, "takes the group and other permission bits off its folder"): HOLDS. `state.py:91-106` (`tighten`) walks `os.walk` over every folder and file under the run folder (links skipped, owner bits kept). The text said only "its folder". Changed to "the run folder and everything in it" (same wording as `handoffs.md` and `publish.md`).
- Lead 5 (open code questions, no text change): `status` with a config that fails validation exits 2 with no report (`iterplan.py:190-204`, `config.py:90-102`; the text states what the code does in line 3); `closeout.clean` leaves `name#12` and `render.check_text` then raises `RenderError` (`closeout.py:331-338`, `render.py:129-134`; the text states it in the last paragraph). Both stay as open code questions (a) and (b) of the `return-contract.md` section in `drift-sweep-i2e.md`. Unchanged.
- Leads 1, 3 and 4: not in this text.

Events in order:
- edit 1 (sha256 4ea11e596bf8bdb0a54821f2e446a43b60038d69979c42006c3a3922bc064587): lead 2.
- read final 1: file sha256 given 4ea11e596bf8bdb0a54821f2e446a43b60038d69979c42006c3a3922bc064587, reported 0 (A=0, O=0, N=3), held 0. Report: `final-return-contract-read-1.md`. Notes, none changed (wording only): `RE_SKILL` with `$` also matches a value with one trailing line break; "a run with none was already closed" is a gloss on a missing lock (`closeout.py:478-483` checks only that the lock is absent); wave 13 is not named as a wave a non-final `status` can list.

LAST READ: final read 1, 0 disagreements that hold. Order: last edit (edit 1), then last read (final read 1). The file the read was given has the sha256 of the text as it stands (4ea11e59...).

LEFT: none for the text. Open code questions: the two of the earlier section (a config that fails validation ends `status` with no report; `name#12` ends in an uncaught `RenderError`).

## Final read: publish

Text: `S/refs/publish.md`. No lead of this round was in this text (lead 1 is in `handoffs.md`; `publish.md` already said the bytes rule, which was edit 9 with no read after it).

Events in order:
- edit 9 (earlier section; sha256 5fdd9b63bc42488ae8de94eb8535e41d27dfcded74c42f63c8f1fbd81734a5e9): no edit in this round.
- read final 1: file sha256 given 5fdd9b63bc42488ae8de94eb8535e41d27dfcded74c42f63c8f1fbd81734a5e9, reported 0 (A=0, O=0, N=5), held 0. Report: `final-publish-read-1.md`. This read follows edit 9 and covers the bytes sentence (same bytes as `config.lock.json`, a missing file refused: `iterplan.py:576-585`, `state.py:215-217`). Notes, none changed (wording only): the "Without `--config`" scope of the two `facts.json` sentences is implicit (`iterplan.py:567-574`); a missing `config.lock.json` with `--amend` is an uncaught file error (covered by the "any other error" sentence); `tighten` skips links; the angle-bracket placeholder form needs a non-space after `<`; the config keys feed the stale hash of waves 12 and 13, which no verb of this version records.

LAST READ: final read 1, 0 disagreements that hold. Order: last edit (edit 9, earlier section), then last read (final read 1, given the text as it stands, sha256 5fdd9b63...).

LEFT: none.

## Final read: handoffs

Text: `S/refs/handoffs.md`.

Carried leads:
- Lead 1 (line 9, "must either be the file the run was made with or be taken in by `--amend`"): HOLDS. `iterplan.py:575-585`: without `--amend` the bytes of the team file (`loaded["sha256"]`) are compared with `state.sha256_file` of `config.lock.json` (`state.py:215-217`: "absent" when the file is missing), and a difference or a missing file raises `E-ITER-CONFIG-INVALID`, exit 2. With `--amend` (`iterplan.py:586-590`, `intake.py:654-678`) `config.lock.json` is read directly and `config_diff` refuses changes a run cannot take in. Changed: the text says the bytes rule and the refusals in short sentences, the same as `publish.md`.
- Lead 4 (the `hold` message "resume with --take-over" for a stopped run, `state.py:186-191`, against `iterplan.py:394-397`): `handoffs.md` does not mention `worker --take-over` and says only "A run this session does not hold gives `E-ITER-RUN-LOCKED`, exit 4, whether or not it is stopped (another session holds it, or it has no lock)": correct, unchanged. See the `refresh` section for the text that needed a sentence.

Events in order:
- edit 1 (sha256 04c6ee71bb7dbcf284c307b07bddfffad1898dc5f18b9006637a833d2b1af246): lead 1.
- read final 1: file sha256 given 04c6ee71bb7dbcf284c307b07bddfffad1898dc5f18b9006637a833d2b1af246, reported 1 (A=0, O=1, N=1), held 1. Report: `final-handoffs-read-1.md`. Held: (O) text, "With `--amend`, the changes must be ones a run can take in" (the new sentence) read as the whole `--amend` rule; code `iterplan.py:586-590`: `existing.p("config.lock.json").read_text(...)` raises `FileNotFoundError` for a run with no `config.lock.json`, which is not in `KNOWN_ERRORS` (`iterplan.py:61-71`) and not caught by `_main` (`iterplan.py:404-407`), so the call ends with an error that has no `E-ITER` code and no line is added. The text was silent on the missing file. Changed: "With `--amend`, a run with no `config.lock.json` ends the call with an error that has no `E-ITER` code, and the changes must be ones a run can take in." (N) `tighten` skips links: not changed (wording only).
- edit 2 (sha256 656de1bc55619c3b28b02f3e2af5c57243a11ea947488393bf2a0dbe4a98908d): the change of final read 1.
- read final 2: file sha256 given 656de1bc55619c3b28b02f3e2af5c57243a11ea947488393bf2a0dbe4a98908d, reported 0 that change a condition (the reader's headline: "None that change a condition a reader would act on"; it listed N=2 under notes, one of them tagged "O, low"), held 0. Report: `final-handoffs-read-2.md`. The note tagged "O, low": the sentence "`prepare qa --target handoffs` and `check qa --target handoffs` also print the not-built line and exit 2, but only with a `--run` this session holds that is not stopped. Any other call is refused" does not name `-h` and `--help`; code `iterplan.py:176-180, 245-261`: the parser has `add_help=True` and `_Parser` overrides only `error`, so a help request prints the help and exits 0 before `--run` is looked at. I re-read it: it is true, but a help request is not a call of the verb and the reader said nobody would act on it; the earlier `refresh` read 8 recorded the same `-h` note as "not claimed". Not changed. Second note: "Plan files stay in the run folder (`PLAN.md` and `overview/`)" names two of the three places `build map` writes; the text claims no list; not changed.

LAST READ: final read 2, 0 disagreements that hold (the one `-h` note is recorded above and left). Order: last edit (edit 2), then last read (final read 2). The file the read was given has the sha256 of the text as it stands (656de1bc...).

LEFT: the `-h` and `--help` outcome of `prepare qa` and `check qa` is not named in "Any other call is refused" (the same sentence stands in `refresh.md` line 8). Reason: not a way to run the verb.

## Final read: refresh

Text: `S/refs/refresh.md`.

Carried leads:
- Lead 3 (line 8, "When `plan/pairs.tsv` exists, the check also reads `workers.tsv`"): HOLDS. `state.py:650-659` (`check_overwrite`) calls `worker_started` only when the `plan/pairs.tsv` file exists, and `state.py:640-647` (`worker_started`) returns False when `workers.tsv` does not exist and calls `tables.read` otherwise. The text said the check reads `workers.tsv` whenever `plan/pairs.tsv` exists. Changed: "When `plan/pairs.tsv` exists and `workers.tsv` exists too, the check also reads `workers.tsv`. A `workers.tsv` that cannot be read as its table ... ends the call with the table refusal instead ...", two sentences.
- Lead 4 (the `hold` message tells another session to resume with `--take-over` for a stopped run): HOLDS as an omission of line 12. `state.py:186-191` (`hold`) reads the lock before the stop, so another session's lock on a stopped run answers `E-ITER-RUN-LOCKED` with the message "another session holds this run; resume with --take-over", while `worker --take-over` (`iterplan.py:394-397`, `lock_skip`) calls `refuse_if_stopped` first and gives the stop code. Line 11 already said that `worker --take-over` of a stopped run gives `E-ITER-OVERWRITE-REFUSED` whoever holds the lock; line 12 began "A run another session holds needs `worker --take-over` first" with no exception. Changed: two sentences at the end of line 12: "A stopped run is the exception to the first sentence of this bullet: `worker --take-over` refuses it with the stop code, as said in the previous bullet. The message of `E-ITER-RUN-LOCKED` for another session's lock says to resume with `--take-over`, and it says so also when the run is stopped." (This is open code question (a) of the earlier `refresh.md` section; the text now states what the code does.)
- Lead 5: not in this text.

Events in order:
- edit 1 (sha256 89c42803415d85f63e594d49e130ea1a780f8eca858e764b3f92c6749e1b0e0d): leads 3 and 4 (one edit round, no read between).
- read final 1: file sha256 given 89c42803415d85f63e594d49e130ea1a780f8eca858e764b3f92c6749e1b0e0d, reported 0 (A=0, O=0, N=3), held 0. Report: `final-refresh-read-1.md`. The reader also compared the new sentences (the `hold` message for a stopped run, `workers.tsv` read only when it exists) and found them equal. Notes, none changed: (N1) a `workers.tsv` that is not valid UTF-8 (`tables.py:66`) or cannot be opened raises an error that is not in `KNOWN_ERRORS`, so the call ends in a trace and not in the table refusal; I re-read `tables.py:63-86` and it is true; the reader counted it as wording (the examples of the text are all `TablesError` cases and the list says it is not complete); not changed; (N2) `state` is the only closed column of `workers.tsv`; (N3) the call also rewrites `state.json` (not a plan file).

LAST READ: final read 1, 0 disagreements that hold. Order: last edit (edit 1), then last read (final read 1). The file the read was given has the sha256 of the text as it stands (89c42803...).

LEFT: the sentence "A `workers.tsv` that cannot be read as its table ... ends the call with the table refusal" still reads as covering a `workers.tsv` that is not valid UTF-8 or cannot be opened (an error trace with no code instead, `tables.py:66`). A reader graded it as wording. Open code questions of the earlier section stay: (a) is now stated in the text (the hold message for a stopped run) and the owner decision (let `hold` check the stop first, change the message, or leave it) still stands; (b) a `facts.json` that is not valid JSON ends in an uncaught `JSONDecodeError` where `config.lock.json` gives `E-ITER-RUN-NOT-FOUND` (`iterplan.py:647-653` against `iterplan.py:199-204`).
