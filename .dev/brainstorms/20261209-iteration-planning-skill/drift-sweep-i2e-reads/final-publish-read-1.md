sha256 of the file the reader was given: 5fdd9b63bc42488ae8de94eb8535e41d27dfcded74c42f63c8f1fbd81734a5e9
reader prompt: ./artifacts/reader-prompts/final-publish-read-1.md

(The "what held" list is shortened; disagreements, notes and not-verified are verbatim.)

**Disagreements (A and O)**

I found none. Every sentence of `publish.md` that names behaviour matched the code. The few places where the wording is loose are listed below as notes.

**Notes (N)**

1. Line 8: "A `facts.json` that has content but lacks the `config` entry, its `pointer` key or, when the pointer is empty, its `path` key ends the call."
   - It sits right after "Without `--config`", but the scope is not repeated.
   - In `iterplan.py:567-574` the read of `recorded["config"]["pointer"]` and `["path"]` is skipped when `--config` is given, because `a.config or ...` short-circuits.
   - So with `--config`, a `facts.json` lacking the `config` entry does not end the call at that step.
   - The next sentence ("the install default team file is used") has the same implicit scope. With `--config`, the named file is loaded instead (`iterplan.py:575`, `config.py:128`).
   - Read in context, both sentences are correct.

2. Line 8: "`config.lock.json` and the team file must parse as JSON", under `--amend`.
   - The code reads `config.lock.json` with a bare `json.loads(read_text())` at `iterplan.py:587-589`.
   - A missing lock file ends the call with an uncaught file error, not a parse failure. The text's closing "Any other error in these steps ... also ends the call" covers it.
   - `config.load` already refuses an unparseable team file earlier, at `config.py:114-117`.

3. Line 7: "takes the group and other permission bits off the run folder and everything in it".
   - `state.tighten` (`state.py:91-106`) skips symlinks and only changes entries that have a group or other bit set.
   - "Everything" is loose by that much. It does not change what a reader would do.

4. Line 10: "text in angle brackets".
   - `RE_PLACEHOLDER` (`config.py:47-49`) matches `<` followed by a non-space, non-bracket character, then anything without brackets, then `>`.
   - `< x>` (a space after `<`) does not match. The text gives no pattern, so nothing it states is wrong.

5. Line 10: "nothing uses them yet".
   - `vocabulary.json:435-436` maps `publish_skill` and `publish_monitor` to wave 12. `state.py:449-450` gives waves 12 and 13 the config slice that holds them, and `state.py:317` leaves them out of the plan hash.
   - They feed only the stale-wave hash. Staleness only compares waves that have receipts, and nothing in this version writes a wave 12 or 13 receipt. `not_built` writes none (`iterplan.py:320-338`), and `status` has wave `None` (`iterplan.py:2551`).
   - The text stands. I mention this only so the claim is not read as covering the hash.

**What held (compared and equal), shortened**

Line 7 (`publish-prep`: not-built line, exit 2, no receipt or record log line, the wave 12 line appended only for a held, not stopped run, `tighten` in `open_run`); line 8 (the line text, `ends_12`, `record_stub`, `ensure_unbuilt_lines` as the last step after `write_facts`, the order of the eleven steps of `intake --run`, the same-bytes hash check with an absent lock file refused, `config_diff`, the title read after the team file checks, `load_rulings`, `gather`, `amend`, branch role waits added after the line); line 9 (`closeout.published`, nothing creates `publish/`, the fourth wait per `SKILL.md:110-117`); line 10 (`RE_SKILL`, `publish_skill` default and refusal, `RE_TOKEN` and `RE_PLACEHOLDER` over every string value, `publish_monitor` through `_int` 0 to 3 default 3); line 11 (approval line order `without`, `no-publish`, `accept-findings`; `no_publish` column `yes` or `no`; nothing reads it); line 12 (`escalations`, `outcome_of`, `values_for` with a stop, `_status` for wait codes and no-block codes).

**Not verified**

- Line 11: "The design is that ... calls, with the `Skill` tool, only the skill that `publish_skill` names", "With `publish_skill` set to `none` it calls nothing", and "What gates that call is not stated". These describe a future design, and no code exists to read them against. I only confirmed that no code calls any skill for publishing.
- Line 3 and line 14 ("so that the wave table ... stay complete", "Do not open, push or publish anything") are intent statements with no code to check.
- I did not open `refs/approve.md`, `return-contract.md` or other refs. I did not read `prepare qa`, `check qa` or `worker --take-over`, because `publish.md` does not name them.
- I read `SKILL.md:105-124` only to resolve what "the fourth wait" refers to. It is a skill text, not code, so the "fourth wait" count rests on it and on the two exit-5 codes in `error-codes.json`.
