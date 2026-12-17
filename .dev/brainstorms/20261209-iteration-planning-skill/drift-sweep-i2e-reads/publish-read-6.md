sha256 of the file the reader was given: 729907954f40fcf25827de9d366c5cf02271913a5b009839053ef482df9d8bb7
reader prompt: ./artifacts/reader-prompts/publish-read-6.md

Disagreements first (A and O), then notes (N), then what held, then what I did not read. Paths are under `/home/coder/workspaces/worktrees/IronClaude/iteration-plan-build-i2/src/superclaude/skills/sc-iteration-plan-protocol/`, shortened to `<skill>/`.

## Disagreements

**1. (A) A `facts.json` with no `config` entry does not always end the call.**
- Text (line 8): "a `facts.json` with no such entry ends the call".
- Code: `<skill>/scripts/iterplan.py:565-574` is `path = a.config or (recorded and (recorded["config"]["pointer"] or recorded["config"]["path"])) or None`.
- A `facts.json` that parses to an empty object `{}` has no `config` entry, but `recorded` is falsy. The `and` short-circuits, so no `KeyError` is raised and the install default team file is used.
- The same falsy value skips the title read at `iterplan.py:591`: `recorded["iteration"]["title"] if recorded else None`. The text's "a `facts.json` that the run has must also hold the iteration title" is false for `{}` in the same way.
- A non-empty object missing `config`, `pointer`/`path` or `iteration.title` does raise `KeyError`, which no handler catches, so the call ends. That case matches the text.

**2. (O, COMPLETE-CLAIMING) The placeholder rule is narrower than the text reads, and "any string" is wider than the code.**
- Text (line 10): "holds a placeholder (the word `TODO`, `CHANGE-ME` or `REPLACE-ME` in any letter case, or text in angle brackets)" and "any string of the team file".
- Code: `<skill>/scripts/lib/config.py:47-49`, `RE_PLACEHOLDER = (<[^<>\s][^<>]*>|CHANGE[-_ ]?ME|REPLACE[-_ ]?ME|\bTODO\b)` with `IGNORECASE`.
- The code also refuses `CHANGEME`, `CHANGE_ME`, `CHANGE ME`, and the same three forms of `REPLACE ME`. The text names only the hyphen form.
- The `CHANGE`/`REPLACE` forms have no word boundary, so they match inside longer words. `TODO` has a boundary on both sides.
- The angle-bracket form needs a first character that is not whitespace, `<` or `>`. `<>` and `< x >` are not refused.
- `config.py:157-165` and `config.py:224-229` scan only string values (`_walk_strings`). Dict keys are never scanned, so "any string of the team file" is wider than what is checked.

**3. (A) Only the run folder is named, but the permission change is recursive.**
- Text (line 7): "opening the run only takes the group and other permission bits off the run folder".
- Code: `<skill>/scripts/lib/state.py:91-106` (`tighten`, called at `state.py:113`) walks every folder and file under the run folder. It skips links and strips group and other bits wherever they are set.
- The effect on a reader's action is small, because the sentence is about what the verb does not write.

## Notes (N)

**N1.** Text (line 10): "nothing uses them yet" (the config fields `publish_skill` and `publish_monitor`).
- `<skill>/data/vocabulary.json:435-436` gives both keys a first wave of 12.
- `<skill>/scripts/lib/state.py:296-314` and `state.py:449-450` put them in the config slice that feeds the input hash of waves 12 and 13.
- Nothing can act on that hash today. `publish-prep` writes no receipt (`iterplan.py:320-338`), and `status` is registered with wave None (`iterplan.py:2551`). No value of either key is read to do anything.

**N2.** Text (line 8): "reads the team file name from the `config` entry".
- `iterplan.py:567-574` takes `config.pointer` first and falls back to `config.path` only when the pointer is empty.
- A run made through a pointer file is re-resolved through that pointer. If the pointer now names a different file, the hash check at `iterplan.py:576-585` refuses the call.

**N3.** Text (line 8): "Without `--amend`, the team file must be the file the run was made with."
- `iterplan.py:576-585` compares the SHA-256 of `config.lock.json` with the loaded team file's hash. It is a content check, not a path check.

**N4.** Text (line 10): "`publish_monitor` is a whole number".
- `config.py:186-188` accepts only a Python `int`. A boolean is refused, and so is a JSON `3.0`, which is a whole number.

**N5.** Text (line 10): the `RE_SKILL` description.
- `config.py:42` ends in `$`, and `config.py:213-217` uses `rx.match`. A value with one trailing newline therefore matches.

## What held

- Line 7: `publish-prep` is not registered, so `main` calls `not_built` (`iterplan.py:382-384`).
  - It prints `ITERPLAN publish-prep not-built message=...` and returns 2 (`iterplan.py:337-338`).
  - `NOT_BUILT_WAVE["publish-prep"] = 12` (`iterplan.py:113`), and the appended line is `wave 12 not built in this version` (`vocabulary.json:303`, `state.py:31`).
  - It appends only when `--run` is given, `open_run` and `hold` pass, and `has_unbuilt_line` is false (`iterplan.py:330-334`).
  - `hold` raises for a missing lock, another session, or a stopped run (`state.py:179-192`). `not_built` swallows that error, so a stopped run gets no line.
  - The call writes no receipt.
- Line 8, where the line comes from:
  - A new run's `record.md` gets the line from the stub. It fills `unbuilt_lines` with the line for every wave in `UNBUILT_WAVES` (8 and 12) (`intake.py:602-616`, `templates/record.md:10-11`).
  - `intake --run` appends the missing lines through `ensure_unbuilt_lines` (`intake.py:643-646`).
  - The wave ends on that line alone: `ends_12 = _unbuilt(run, 12)` (`state.py:916-917`).
- Line 8, the order of the steps:
  - `open_run` checks that the run exists and has `state.json`. `hold` checks the lock, the session and the stopped state.
  - `facts.json` is parsed, then the team file name is read, then the team file loads.
  - The hash check runs without `--amend`. With `--amend`, `config_diff` runs, and it reads both files as JSON and refuses changes a run cannot take in.
  - The iteration title is read, then `load_rulings`, then `gather`. After that come `amend` (one `config-change` ruling per changed key) and `write_facts`, and `ensure_unbuilt_lines` last (`iterplan.py:558-609`, `intake.py:654-705`).
  - The line is added only after `write_facts` succeeds.
  - A branch-role wait is returned after the line is added (`iterplan.py:609-638`).
  - A refusal or error at any earlier step leaves the line off.
- Line 8, the default: with no `facts.json`, or with empty `pointer` and `path`, `config.load(None)` uses `~/.config/superclaude/iteration-plan.json` (`config.py:20`, `config.py:128`).
- Line 9: `published()` returns null with no sub-folder in `publish/` (`closeout.py:110-117`), and only `closeout.py` touches `publish/`. No exit-5 error code is publish-related (`data/error-codes.json`).
- Line 10:
  - `publish_skill` accepts `none` or an `RE_SKILL` match, with the length bound `{0,63}`.
  - The default is `pr-submit`, and every refusal uses `E-ITER-CONFIG-INVALID` (`config.py:534-547`, `config.py:101-102`).
  - `publish_monitor` takes 0 to 3 with default 3 (`config.py:25`, `config.py:548-550`).
  - Token-shaped strings are refused for `gh*_`, `github_pat_`, `xox*`, `sk-` and `AKIA` forms (`config.py:44-46`).
  - A name that matches `RE_SKILL` and looks like a token is refused, because the token scan runs before the field checks. `RE_SKILL` allows no angle bracket.
- Line 11:
  - `no-publish` is parsed after `without` and before `accept-findings` (`brief.py:481-513`).
  - The approval row records `no_publish` as `yes`, else `no` (`iterplan.py:2336`).
  - No code outside `brief.py` and `iterplan.py` reads it (the `tsv-schemas.json` hits are the column schema only).
- Line 12:
  - The escalation text is `wave {n} is not built: ...` (`closeout.py:250-255`, `vocabulary.json:304`).
  - Outcome is `stopped` when a stop is set, else `partial` when there are items (`closeout.py:260-261`).
  - `--stop <code>` forces the stop (`closeout.py:132-136`). A stopped run or a forced stop gives an empty escalation list (`closeout.py:280`).
  - Wait codes and usage stops print no block (`iterplan.py:2503-2512`, `closeout.py:70-72`).

## Not verified, not read

- **"Fourth wait" numbering:** the code has no publication-hand-off wait, so "does not occur" holds. The count of four waits is in `SKILL.md:108-115`, which was not in my list, so I did not check it.
- **Files not read:** `rulings.py`, `planrecord.py`, `render.py`, `tables.py` and `keys.py` were not opened. No sentence in the text depends on them beyond `rulings.add` and `tables.read` raising their known errors.
- **Limited reads:** `error-codes.json` and `vocabulary.json` were read only at the entries the text touches.
- **Extra files read:** `brief.py` (outside your list), for the `no-publish` parse.
- **Unconfirmed behaviour:** I did not trace whether an uncaught `KeyError` or `JSONDecodeError` at `iterplan.py:565-574` prints a traceback or something else. The text only says the call ends, which holds either way.
- **Not opened:** `.dev/`, `tests/` and design documents.
