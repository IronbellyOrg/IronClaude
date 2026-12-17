sha256 of the file the reader was given: 04c6ee71bb7dbcf284c307b07bddfffad1898dc5f18b9006637a833d2b1af246
reader prompt: ./artifacts/reader-prompts/final-handoffs-read-1.md

(The "what held" list is shortened; disagreements, notes and not-verified are verbatim.)

**Disagreements (A and O)**

- **O (minor, not COMPLETE-CLAIMING).** The text for `intake --run` says the line is added "only when no step of the intake before the line refuses the call". It then lists what must hold, including "With `--amend`, the changes must be ones a run can take in."
  - With `--amend` and a run that has no `config.lock.json`, the code does not refuse. Line 588 of `.../scripts/iterplan.py` calls `existing.p("config.lock.json").read_text(...)`. That raises `FileNotFoundError`, which is not in `KNOWN_ERRORS` (lines 61-71). `_main` catches only `UsageError` and `KNOWN_ERRORS` (lines 404-407), so the call crashes and no line is added.
  - The text covers the missing `config.lock.json` only for the call without `--amend`, where it gives `E-ITER-CONFIG-INVALID`. For `--amend` it is silent.
  - The outcome matches the text's net claim (no line is added), so I grade it as an omission about what the call does, not a wrong rule.

**Notes (N)**

- **N.** Line 7 says opening the run "takes the group and other permission bits off the run folder and everything in it". `state.py:96-107` (`tighten`) skips symlinks (`os.path.islink` then `continue`). Only symlinks fall outside "everything".

**What held, shortened**

Line 7 (not-built output, when the line is appended, no log line or receipt, permission bits); line 8 (not-built result, order of refusals usage, not a run, lock, stopped, flags, accepted call with one record line and one receipt with no wave and never the wave 8 line, the only stop code); line 9 (end check, new run, existing run with every refusing step, hash compare with an absent `config.lock.json` giving `E-ITER-CONFIG-INVALID`, branch role wait after the line); line 10 (plan hash, `_files_under`, `_fenced_body`, empty files, no writers, plan files); line 11 (approval brief launch route); line 12 (wave 13 outcome and escalation, stopped runs, codes that print no block).

**Not verified**
- Future claims: the sentences about what happens "when this wave is built" and "until it is built".
- I did not read `rulings.py`, `planrecord.py`, `render.py`, `review.py`, `tables.py` or `keys.py` in full. The text makes no claim that depends on them beyond what the reader traced through the callers.
- `worker --take-over`: the text does not mention it, so nothing to compare.
