sha256 of the file the reader was given: abf704e558d7ca2d5e6deacef1b5643fe025a2e3c29a0d205fa2d9d01792fd07
reader prompt: ./artifacts/reader-prompts/return-contract-read-6.md

I found no disagreements of type A or O. Every claim in `return-contract.md` that I could trace to code matched. I read `closeout.py`, `state.py` and `iterplan.py` (`_status`, `_main`, `not_built`, `Ctx.config`, and the registrations) in full. I also read `render.py` and `error-codes.json` in full, `vocabulary.json` and `record.md` in full, and `templates/build/result.md`. I read `config.py` only where it governs `clickup_skill`, and `planrecord.py`, `tables.py` and `keys.py` only where `closeout.py` calls them. I also read parts of `review.py`, `journal.py`, `live.py` and `intake.py`, which you did not list but the text's claims depend on.

## Disagreements (A and O)

None.

## Notes (N, wording only)

1. N. Text: "takes the group and other permission bits off its folder". `state.py:91-106` (`tighten`, called from `open_run` at `state.py:113`) walks every folder and file under the run folder, not only the folder itself. The text understates the reach but changes no action a reader would take.
2. N. Text: "`status --stop <E-ITER code>`". `iterplan.py:2504-2523` and `closeout.py:132-137` accept any string for `--stop`. Nothing checks that it is a real E-ITER code. The text never says it is checked, so only the placeholder name implies it.

## What held

Paragraph 1 (the `status --final` and plain `status` rules)
- `--final` refused by another session's lock with `E-ITER-RUN-LOCKED`, exit 4, nothing written, unless the run records a stop. This holds at `closeout.py:463-475` and `iterplan.py:2526-2527`. `check_lock` reads the recorded stop in `state.json`, not `--stop`.
- `open_run` (and its permission tightening) comes before the lock check (`iterplan.py:2525-2527`).
- Only `_status` sets `Result.block` (`iterplan.py:2548`). `emit` prints the ITERPLAN line, then the wait line, then the block (`iterplan.py:221-227`).
- Plain `status` takes no lock, writes a new report each call and prints the block.
- The live-read condition (`closeout.py:380`):
  - Config and facts both come back or both fail (`iterplan.py:2478-2484`).
  - `keys.tsv` must exist.
  - `live.PLAN_FILES` (`live.py:149-158`) is exactly `manifest.tsv`, `plan/selection.tsv`, `plan/assignment.tsv` and `plan/themes.tsv`.
- The "No live read" line and the "The live read failed" line, with the same seven exception types in the same order (`closeout.py:392-401`).
- A readable but invalid `config.lock.json`:
  - `Ctx.config` catches only `ValueError`, and `ConfigError` is a plain `Exception`.
  - `_status_inputs` does not catch it either, so it reaches `KNOWN_ERRORS` and is returned as `E-ITER-CONFIG-INVALID` with exit 2 and no block.
  - `config.validate` is called only from `Ctx.config` (grep over `scripts/`), so nothing before `_write_status` can raise it.
  - With `--final`, `result.md` and `close` therefore run first.
  - `new_status_path` runs only after `_status_inputs`, so no report is written.

Paragraph 2 (`--stop`, missing runs, the result line)
- A stop before any run: `values_for(None, stop)` (`closeout.py:266-277`) gives `run`, `wave` and `plan` null, zero board counts, empty escalations, `outcome` `stopped`, `published` null, `stop` set to the code, and the exact `next` text. `--final` without `--run` raises a usage error (`iterplan.py:2513-2517`).
- A stop with a run: `stop` holds the given code, `outcome` is `stopped`, there is no escalation, and `--final` still closes. A missing run or a missing `state.json` gives `E-ITER-RUN-NOT-FOUND`, exit 2, after the wait and no-block checks.
- The `next` text for a stop (`closeout.py:282-287`), including the `E-ITER-OVERWRITE-REFUSED` exception.
- The result-line keys and their order. The no-run line carries only `outcome` and `stop`. Null `wave`, `plan` and `next` show as `none` (`iterplan.py:2519-2547`).

Paragraph 3 (waits and no-block stops)
- `WAIT_CODES` is built from exit 5 in `error-codes.json` (`closeout.py:65-67`). Only `E-ITER-ROLE-UNRESOLVED` and `E-ITER-REVIEW-CAP` have exit 5.
- A `--stop` naming a wait code, `E-ITER-USAGE` or `E-ITER-NOT-A-PERSON-SESSION` is answered first (`iterplan.py:2503-2512`). Waits exit 5 with the DECISION NEEDED line, and the other two exit 2, with no block. Nothing is closed, even with `--final`.

Close, steps 1 to 3
- `--final` checks no wave. `escalations()` (`closeout.py:222-257`) lists the first stale or unended wave from `next_wave`, skips waves 8 and 12, and words wave 10 as the approval wait.
- Order of entries:
  - Wave entry.
  - Review-row sentence.
  - Journal entries (failed, `intent`, drift, restricted).
  - Watcher-skipped stories.
  - Board counts, only when `closed`, `restricted` or `mismatches` is non-zero.
  - Unbuilt-wave sentences last.
- Review rows:
  - Listed only when `qa/` exists.
  - They come from the current loop's ledger, via `review.loop_state` (`review.py:294-320`) and `blocking_rows` (`review.py:390-396`).
  - Status is not `resolved`, so deferred rows are included.
  - A row counts when its strictest member category is not `other`.
  - A member is `unreadable` when its round or reviewer is missing from the ledger, its report is missing or its hash changed, the finding is absent, or the category is outside `CATEGORIES` (`review.py:233-256`).
  - A row with no members uses its own category.
- `outcome_of`: `stopped` if there is a stop, `partial` if any entry exists, otherwise `complete`. A stop lists no entry (`closeout.py:280`).
- File order for `--final` (`iterplan.py:2526-2537`, `closeout.py:478-490`):
  - Lock check.
  - `result.md` written from the first block.
  - `close`: no lock means a return with no flip and no ClickUp line; otherwise the ClickUp line (once), the `Status: complete` flip, then the lock release.
  - Block rebuilt, `result.md` rewritten, then the report.
- `intake --run` and the other verbs call `state.hold`. `status` has `needs_run=False`. `worker --take-over` needs an existing lock (`state.py:195-201`), and a closed run has none.
- ClickUp:
  - `RE_SKILL` is `^[a-z][a-z0-9-]{0,63}$`.
  - Allowed values are `none` or that pattern; anything else raises `E-ITER-CONFIG-INVALID`.
  - The default is `iteration-clickup`.
  - `close()` never looks for a skill file. The line is exactly `ClickUp: not called (not built in this version)`.

The block
- The template has one root key `iteration_plan_return` and nine keys in the text's order (`result.md` template, `BLOCK_KEYS`).
- `wave`: the last wave of an unbroken run of held end checks from 0, or null (`closeout.py:92-99`).
- `plan`: the 12-hex code, or null until `plan/map.json` exists.
- `board`: the `JOURNAL_COUNT` mapping matches the text exactly. The journal's eight states are all accounted for, and `left-alone` and `intent` count nowhere (`journal.py:3-5`).
- `published`: `publish/<first sorted sub-folder>` or null. Nothing else under `scripts/` references `publish/`.
- `next`: the first non-unbuilt entry's action, falling back to the first entry, otherwise null.
- The unbuilt-wave sentence starts `wave <n> is not built`. The record lines for waves 8 and 12 are written by `record_stub` and `ensure_unbuilt_lines`, so a run that is not stopped ends `partial`.
- `clean()` (`closeout.py:334-338`) matches the text's rewrite rules and exceptions. Only em and en dashes are replaced.
- `check_text` refuses `name#12`. `RenderError` is not in `KNOWN_ERRORS`, so it escapes the driver with no E-ITER code and no block. Nothing in `check_text` looks for agent or model names.
- The block is printed last as a fenced yaml block.

## Not verified

- The "design is that a later version calls it with the `Skill` tool" sentence and the two command-file lookup paths are design statements with no code to compare.
- I did not read `refs/apply.md`. It exists, but I did not check its wave 11 content.
- `RE_SKILL` ends in `$`, which in Python also matches before a trailing newline. I did not read `_str` or `_walk_strings` to see whether a trailing newline is refused earlier. The text's wording ("matches `RE_SKILL`") is correct either way.
- I did not read `qa.py` (`loop_hash`, `read_ledger`, `ledger_rel`), `workers.py`, `live.read`, `live.drift` or `planrecord.finish` in full. I took their behaviour only from how the named code calls them.
- I did not run anything and did not open `.dev/` or `tests/`.

Files read, under `/home/coder/workspaces/worktrees/IronClaude/iteration-plan-build-i2/src/superclaude/skills/sc-iteration-plan-protocol/`:
- `refs/return-contract.md`
- `scripts/iterplan.py`
- `scripts/lib/closeout.py`
- `scripts/lib/state.py`
- `scripts/lib/render.py`
- `scripts/lib/config.py` (partial)
- `scripts/lib/review.py` (partial)
- `scripts/lib/journal.py` (partial)
- `scripts/lib/live.py` (partial)
- `scripts/lib/intake.py` (partial)
- `scripts/lib/planrecord.py` (partial)
- `data/error-codes.json`
- `data/vocabulary.json`
- `templates/record.md`
- `templates/build/result.md`
