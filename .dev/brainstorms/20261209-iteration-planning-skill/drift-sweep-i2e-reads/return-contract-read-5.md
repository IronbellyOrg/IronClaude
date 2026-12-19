sha256 of the file the reader was given: 2e57aa612b97fad61ec6a0a3bc10e9c87b156add76bf04588a97a96c5ffcebdf
reader prompt: ./artifacts/reader-prompts/return-contract-read-5.md

I found two omissions and four wording-only (N) points in the text. Everything else I checked agrees with the code. Line numbers are in the files under `/home/coder/workspaces/worktrees/IronClaude/iteration-plan-build-i2/src/superclaude/skills/sc-iteration-plan-protocol/`.

## Disagreements (A and O)

No A items: I found no sentence that states something wrong.

**O1. Which members count as `unreadable` (COMPLETE-CLAIMING).**
- Text: "a member whose report cannot be read back (it is missing, it changed since the review, or it has no such finding) counts as `unreadable`".
- Code: `scripts/lib/review.py:233-256`, `member_category`, called through `blocking_rows` (`review.py:390`, `loop_state` at `:305-309`) from `closeout.py:239-241`. Two further cases give `unreadable`:
  - The finding is found but its `category` is not one of `safety`, `data-loss`, `missing-requirement` or `other` (`review.py:255`, using `CATEGORIES` at `:19`).
  - The round or reviewer entry is not in the ledger, so there is no report path to read (`review.py:235-251`, then `:251`).
- The parenthesis reads as the whole list. The first case is not "cannot be read back", because the report reads fine.
- Effect: such a row is named in `escalations` as strict, and the text gives no reason.
- `review.py` is not in your list of code files. I read it because `closeout.py` calls it.

**O2. A `--run` that names no run.**
- Text, paragraph 2: "When `--run` is given, the block of `--stop <code>` has that code in `stop`, `outcome` `stopped` and no escalation".
- Code: `iterplan.py:2525` calls `state.open_run(a.run)` for every `--run`, and `state.py:109-112` raises `E-ITER-RUN-NOT-FOUND` (exit 2) when the folder or its `state.json` is missing. `_main` turns that into an error line with no block.
- The text omits that a `--run` that names no run gives no block, even with `--stop`. `data/error-codes.json` (the `E-ITER-RUN-NOT-FOUND` row) does state it.
- The omission covers a missing `--run`, a missing run folder and a missing `state.json`.

## Notes (N, wording only)

- **N1.** "takes the group and other permission bits off its folder". `state.tighten` (`state.py:91-106`, called at `:113`) does this for every folder and every file under the run folder, not just the folder.
- **N2.** "`--final` checks no wave". `values_for` runs every wave's end check through `held_waves` (`closeout.py:81-89`, used at `:278`). It does this to fill `wave` and pick the first unended wave. `--final` refuses nothing because of a wave, so the claim holds in that sense.
- **N3.** "The lock is gone after this." The lock is already released inside `closeout.close` (`closeout.py:490`), before the block is rebuilt and the report written (`iterplan.py:2532-2537`). The sentence is true, but the order it implies is looser than the code.
- **N4.** `status --stop <E-ITER code>`. The code does not check that the string is a known code (`iterplan.py:2503-2523`, `closeout.py:70-72`). Any string outside the wait, usage and not-a-person codes prints a block with that string in `stop`.

## What held (compared and equal)

**Paragraph 1**
- The `--final` lock refusal:
  - `E-ITER-RUN-LOCKED` with exit 4.
  - Only another session's lock refuses, and only when the run has no recorded stop (`closeout.py:463-475`).
  - Nothing is written. The refusal comes before `result.md`, and `_finish` skips because `run` is `None` for `status`.
  - A `--stop` given on the command line does not lift the refusal.
- `open_run` comes before the lock check (`iterplan.py:2525-2527`).
- Only `status` sets `block`. Other verbs print the `ITERPLAN` line, plus a `DECISION NEEDED:` line for a wait (`iterplan.py:221-227`).
- Without `--final`, no lock is needed (`needs_run=False`), a new `status/<stamp>.md` is written (`:2537`) and the same block is printed.
- The live-read condition (`closeout.py:378-381`, `live.py:149-158`):
  - Config and facts readable, `keys.tsv` present, and none of `manifest.tsv`, `plan/selection.tsv`, `plan/assignment.tsv` or `plan/themes.tsv` missing.
  - Otherwise `No live read: the plan files it compares with are not built yet`.
  - That line also stands when config or facts cannot be read (`iterplan.py:2478-2484`).
- The `The live read failed` error list matches exactly: `GhError`, `SnapshotError`, `TablesError`, `KeysError`, `OSError`, `KeyError`, `ValueError` (`closeout.py:392-401`). It gives `message` or the error text.
- The config-invalid case:
  - `ConfigError` is not a `ValueError` (`config.py:90`), has exit code 2 and code `E-ITER-CONFIG-INVALID`.
  - It passes through `Ctx.config` (`iterplan.py:199-204`) and `_status_inputs`.
  - `_write_status` calls `_status_inputs` first, so no report is written and no block is printed.
  - With `--final` it is raised after `close` and the first `result.md` write.

**Paragraphs 2 and 3**
- The no-run block (`closeout.py:266-277`): `run`, `wave` and `plan` null, zero board, no escalation, `published` null, `outcome` stopped, `stop` set, and the `next` text "fix the cause the message names, then run the command again".
- The with-run `next` text and its `E-ITER-OVERWRITE-REFUSED` exception (`closeout.py:282-287`).
- A stop gives an empty `escalations` and outcome `stopped`, also with `--final`, which still closes the run.
- The result line keys and their order: `run`, `dir`, `outcome`, `wave`, `plan`, `report`, `final`, `next` (`iterplan.py:2538-2547`).
- `status --stop` with no run carries only `outcome` and `stop` (`:2522`).
- A null `wave`, `plan` or `next` shows as `none`.
- The wait and no-block codes:
  - The wait codes are exactly the exit-5 rows, `E-ITER-ROLE-UNRESOLVED` and `E-ITER-REVIEW-CAP`.
  - `E-ITER-USAGE` and `E-ITER-NOT-A-PERSON-SESSION` print no block and exit 2.
  - These are answered before any run is opened (`iterplan.py:2503-2512`), so nothing is closed, even with `--final`.

**Close, steps 1 to 3**
- The first stale or unended wave is listed. Waves 8 and 12 are not listed (they are in `UNBUILT_WAVES`). Wave 10 becomes the approval wait (`closeout.py:222-238`).
- The unbuilt-wave sentences come last, and their text starts `wave <n> is not built`.
- The middle order: review sentence, journal entries for failed, `intent`, drift and restricted (`closeout.py:155-219`), watcher skips from "Would be skipped by the watcher", then board counts only when `closed`, `restricted` or `mismatches` is nonzero.
- Review-row selection:
  - A row counts only when it is in the current loop, its status is not `resolved` (`deferred` is named), and its strictest category is not `other`.
  - The targets are `links` and `plan`.
  - A row with no members uses its own category.
  - A run with no `qa/` folder has none.
- The outcome rule (`closeout.py:260-261`).
- The `--final` write order (`iterplan.py:2527-2537`):
  - Lock check, then the first `result.md`.
  - Then `close`, which does nothing when there is no lock, adds the ClickUp line once, sets `Status: complete` and releases the lock.
  - Then the block is rebuilt, `result.md` is rewritten and the report is written.
- Lock rules:
  - Every verb that opens a run holds the lock (`iterplan.py:390-400`), `intake --run` included (`:563`).
  - `worker --take-over` needs a lock to exist (`state.py:195-201`).
  - A closed run has no lock, so it cannot be resumed or taken over.
- The ClickUp line:
  - `RE_SKILL` is `^[a-z][a-z0-9-]{0,63}$`.
  - There is a default when the field is absent, and anything else gives `E-ITER-CONFIG-INVALID` (`config.py:42`, `:213-217`, `:535-547`).
  - The code never looks for a skill file, and the line is the constant `CLICKUP_LINE` (`closeout.py:59`).

**The block**
- The nine keys, in the table's order.
- The `wave` rule (`last_wave`, unbroken run from 0).
- The `plan` rule (12 characters of the plan hash, null until `plan/map.json` exists).
- The `board` mapping, including `left-alone` and `intent` counting nowhere.
- `published`: first sorted sub-folder of `publish/`. Nothing in the scripts creates a `publish/` folder.
- The `next` rule, including the fallback when every entry is an unbuilt wave (`closeout.py:288-289`).
- The record lines for waves 8 and 12 come from `intake.record_stub` and `ensure_unbuilt_lines`, so a run intake made or continued ends `partial` unless stopped.
- The rewrite rules in `clean` match the text:
  - `#<n>` becomes `number <n>` unless a letter, digit, `.`, `_`, `/` or `-` comes right before the `#`.
  - `PR <n>` becomes `pull request <n>` unless `/` comes right before it.
  - Wide dashes become a hyphen.
- `name#12` survives `clean` and `check_text` raises `RenderError` (`render.py:129-134`). `RenderError` is not in `KNOWN_ERRORS` (`iterplan.py:61-71`), so it is not turned into an `E-ITER` code and no block is printed.
- The block is printed last, as a fenced yaml block (`templates/build/result.md`, `iterplan.py:221-227`).
- `refs/apply.md` exists.

## Not verified

- "the installed command file `~/.claude/commands/sc/<value>.md` first, the project `.claude/commands/sc/<value>.md` second": this is a design statement and no code in the listed files looks for either file.
- "names no agent and no model; nothing checks that": I saw no check in `closeout.py` or `render.py`. I did not read the other `lib` modules for one. Journal `detail` text comes from `untrusted_title` and is not driver wording.
- What `refs/apply.md` says about wave 11.
- Not read in full: `planrecord.py`, `tables.py` and `keys.py`. They are reached only through exception names, which `iterplan.py` imports, so they exist. Also not read in full: `vocabulary.json` (I read only `unbuilt_waves` and `unbuilt_wave_line`), the rest of `live.py`, `qa.py`, `intake.py` beyond the cited functions, `apply.py` and `snapshot.py`.
