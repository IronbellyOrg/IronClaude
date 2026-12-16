sha256 of the file the reader was given: 4ea11e596bf8bdb0a54821f2e446a43b60038d69979c42006c3a3922bc064587
reader prompt: ./artifacts/reader-prompts/final-return-contract-read-1.md

(The "what held" list is shortened; disagreements, notes and not-verified are verbatim.)

## Disagreements (A and O)

None found.

## Notes (N)

1. **RE_SKILL wording.** Text: "a skill name that matches `RE_SKILL` of `lib/config.py` (it starts with a lower-case letter and goes on with lower-case letters, digits and hyphens, within the length bound...)". The constant is `^[a-z][a-z0-9-]{0,63}$` (`config.py:42`) and is applied with `rx.match` (`config.py:213-217`). The `$` also lets a value with one trailing newline through. Nobody acts on this, and the text defers to the constant by name.
2. **"a run with none was already closed".** The text is in Close step 2. `closeout.close` (`closeout.py:478-483`) only checks that `run.lock` is absent. It does not check that the run was closed. A run whose lock file is missing for any other reason takes the same path: no flip and no ClickUp line. This is a gloss on the cause, not a condition the code enforces.
3. **Wave 13 is not named as a listable wave.** Close step 1 states the "first wave that is stale or has not ended" rule generically. That is correct, because `state.ENDS[13]` (`state.py:920-924`) needs `Status: complete` and `result.md`. So a non-final `status` on an otherwise finished run lists `wave 13 has not ended (...)` and reports `partial` (`closeout.py:225-238`). Only the block built after the close in `--final` has no such entry. Step 2 does describe the two `result.md` writes, so nothing is wrong, but the text never says that `complete` is only reachable after a close.

## What held (shortened)

Paragraph 1 (lock check, `tighten` before it, the block printed only by `_status`, no lock without `--final`, the live read condition and its seven error classes, the `No live read` line also standing when config or facts are unreadable, `ConfigError` ending `status` with `E-ITER-CONFIG-INVALID`, exit 2, after the close with `--final`); paragraph 2 (`status --stop` with and without `--run`, `E-ITER-RUN-NOT-FOUND`, the two `next` texts, the result line keys and `none`); paragraph 3 (exit-5 codes, wait and no-block stops answered before the run is opened); Close step 1 (order of entries, wave skip rule, journal states, watcher skips, review row rules and the four `unreadable` cases, `outcome_of`); Close step 2 (the order of the `--final` writes, `close`, which verbs need the lock, `take_over` needing a lock); Close step 3 (`clickup_skill` rule, the one ClickUp line, nothing looks for a skill file); the block (nine keys in order, `wave`, `plan`, board mapping, `published`, `next`, the unbuilt-wave sentence, the rewrite rules of `clean`, `RenderError` not turned into a code, nothing checks agent or model names).

## Not verified

- `refs/apply.md` and the "wave 11 end check" cross-reference. The reader read `ends_11` in `state.py` but not `apply.md`.
- The "design" sentence about a later version calling the ClickUp skill from `~/.claude/commands/sc/<value>.md` and then the project `.claude/commands/sc/<value>.md`. This is design intent, with no code to compare.
- Whether `ghmod.Gh(cfg)` or `live.read` can raise exceptions outside the seven listed. They would escape `live_text` uncaught.
- `review.loop_state` and `qa.read_ledger` call `json.loads` on the ledger. A corrupt ledger raises a `ValueError` out of `escalations`, which has no `try` (`closeout.py:239`). The text does not mention this.
- `planrecord.finish`, `templates/build/status.md` and the rest of the status report body. The text makes no claim about them.
- The reader did not read `rulings.py`, `tables.py`, `keys.py`, `workers.py` or `planrecord.py` beyond the names the text uses, and read only the parts of `qa.py` that `closeout.py` and `state.py` reach.
