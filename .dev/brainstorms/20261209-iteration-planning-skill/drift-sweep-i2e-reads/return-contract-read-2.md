sha256 of the file the reader was given: 11de2a7cc8cc0fc31f0f35122a6058ac7e2a056b96d16e9fa7f57785f1bab37b
reader prompt: ./artifacts/reader-prompts/return-contract-read-2.md

I found two omissions (O1, O2) and no statements the code contradicts (A). I read the text line by line against the code. Quotes cite lines of `return-contract.md`. Code paths are under `/home/coder/workspaces/worktrees/IronClaude/iteration-plan-build-i2/src/superclaude/skills/sc-iteration-plan-protocol/scripts/`, shortened below to `lib/...` and `iterplan.py`.

## Disagreements (A and O)

**O1. COMPLETE-CLAIMING. A saved config that no longer validates makes `status` fail instead of writing a report.**
- Text line 3: "The report holds one live read of GitHub only when the run's config and facts can be read, ... Otherwise it says that no live read was made". Line 3 also says `--final` "closes the run and prints the result block last, once".
- Code:
  - `iterplan.py:2478-2484` (`_status_inputs`) catches only `StateError, OSError, ValueError, KeyError`.
  - `iterplan.py:190-204` (`Ctx.config`) turns only a `ValueError` into `StateError`. `config.validate` runs on the saved copy.
  - `lib/config.py:90` defines `ConfigError(Exception)`, which is not a `ValueError`. `lib/config.py:101-102` (`_bad`) raises it with `E-ITER-CONFIG-INVALID`.
  - `iterplan.py:61-71` lists it in `KNOWN_ERRORS`. `iterplan.py:406-407` turns it into an error result with exit 2.
- What is wrong: a `config.lock.json` that is readable JSON but fails validation does not get the "no live read" report text.
  - `_write_status` (`iterplan.py:2487-2496`) raises before the status report is written, and the block is never emitted.
  - With `--final`, `closeout.close` and the second `result.md` write (`iterplan.py:2526-2536`) have already run. The run is closed, the lock is released and `result.md` exists, but the call exits 2 and prints no block.
  - `data/error-codes.json` says `E-ITER-CONFIG-INVALID` covers this case ("when any verb after intake reads it"). The text omits it.

**O2. The review-row sentence does not say it reads only the current loop, and only when `qa/` exists.**
- Text line 11: "one sentence naming every unresolved `safety`, `data-loss`, `missing-requirement` or unreadable review row of the plan or links review".
- Code:
  - `lib/closeout.py:239` reads `review.blocking_rows(run) if run.p("qa").is_dir() else []`.
  - `lib/review.py:390-396` loops over `TARGETS` and calls `loop_state`.
  - `lib/review.py:299-309` (`loop_state`) reads `loop_ledger`, which is the ledger for the current loop hash (`lib/review.py:271-273`).
- What is wrong: an unresolved row in a ledger of an older loop (a different loop hash) is not named. The text reads as every such row of the review.
- Also verified: a row counts as unresolved when its status is anything but `resolved`, which includes `deferred` (`lib/review.py:308`). Rows whose category is `unreadable`, or one the strictness table does not know, also count (`lib/review.py:259-268`).

## Notes (N)

- **Rewrite rule for `#<n>` and `PR <n>` (line 31).**
  - `clean` (`lib/closeout.py:334-338`) rewrites `#<n>` only when it is not glued to a preceding letter, digit, `.`, `_`, `/` or `-`. It rewrites `PR <n>` only when the preceding character is not `/`.
  - Anything left is refused by `render.check_text` (`lib/render.py:111-134`), which raises `RenderError`. `RenderError` is not in `KNOWN_ERRORS` (`iterplan.py:61-71`).
  - A reader would not act differently. A glued reference such as `owner/repo#7` in a sentence would stop the block rather than be rewritten.
- **"nothing is written" (line 3).** `state.open_run` (`lib/state.py:109-116`) calls `tighten`, which can `chmod` files under the run before the lock check. This changes permission bits only.
- **`worker --take-over` "need[s] the run lock" (line 12).** It runs without holding the lock (`iterplan.py:394-397`). It needs a lock file to exist, or it fails with `E-ITER-RUN-LOCKED` (`lib/state.py:195-198`). It also refuses a stopped run (`lib/state.py:716-723`).
- **"When no stop is recorded" (line 11).** `values_for` also skips the escalation list when a stop is given with `--stop` (`lib/closeout.py:279-280`). The last sentence of step 1 covers this.
- **RE_SKILL gloss (line 13).** `^[a-z][a-z0-9-]{0,63}$` (`lib/config.py:42`) is used with `re.match`. `$` also matches before a trailing newline, so a name ending in `\n` passes. `_str` (`lib/config.py:180-183`) only checks for a non-empty string. No effect, because the skill is never called.

## What held (compared and equal)

- **Line 3, run lock refusal.** `check_lock` (`lib/closeout.py:463-475`) raises `E-ITER-RUN-LOCKED` with exit 4 when another session holds the lock and no stop is recorded in `state.json`. It is called before `result.md` is written (`iterplan.py:2526-2532`). `status` never holds the lock (`needs_run=False`, so `held` stays False and `_finish` returns early, `iterplan.py:288`).
- **Line 3, who prints the block.** Only `_status` sets `block=`. Other verbs print their `ITERPLAN` line, plus a `DECISION NEEDED:` line for a wait (`emit`, `iterplan.py:221-227`).
- **Line 3, without `--final`.** `status --run` takes no lock, writes a new report (`new_status_path`, `lib/closeout.py:450-459`) and prints the same block.
- **Line 3, the live-read condition.** The condition matches `live_text` (`lib/closeout.py:378-381`). `live.PLAN_FILES` is `manifest.tsv`, `plan/selection.tsv`, `plan/assignment.tsv`, `plan/themes.tsv` (`lib/live.py:149-158`). A failed read prints "The live read failed" for the exceptions that function catches.
- **Line 5, `--stop` with no run.**
  - Requires `--stop` and no `--final` (`iterplan.py:2513-2517`).
  - The values are `run`, `wave` and `plan` null, `outcome: stopped`, `published` null, board zeros, no escalation and `stop` set (`values_for(None, ...)`, `lib/closeout.py:266-277`). The `next` text matches.
  - It exits 0.
- **Line 5, `--stop` with a run.** `stop` is the given code and `outcome` is `stopped`. There is no escalation, also with `--final`. The `next` text is the resume text, except `E-ITER-OVERWRITE-REFUSED` (`lib/closeout.py:278-287`).
- **Line 5, result line.** The keys are `run, dir, outcome, wave, plan, report, final, next`, in that order (`iterplan.py:2538-2547`). Null `wave`, `plan` and `next` show as `none`. With no run the line carries only `outcome` and `stop`.
- **Line 7, waits and usage stops.**
  - `WAIT_CODES` is every code with exit 5, which is `E-ITER-ROLE-UNRESOLVED` and `E-ITER-REVIEW-CAP` in `data/error-codes.json`.
  - Waits get one `DECISION NEEDED:` line, no block, and exit 5.
  - `NO_BLOCK` is `E-ITER-NOT-A-PERSON-SESSION` and `E-ITER-USAGE`, and `status --stop` then exits 2.
  - Both checks run before anything else in `_status` (`iterplan.py:2503-2512`), so nothing is closed.
- **Step 1, the wave entry.** The first stale or unended wave comes from `state.next_wave` (`lib/state.py:596-604`). Wave 8 or 12 is skipped, and wave 10 becomes the approval wait (`lib/closeout.py:225-238`).
- **Step 1, order.** The order is wave entry, review rows, journal entries, watcher skips, board counts, then unbuilt-wave sentences last (`lib/closeout.py:222-257`).
- **Step 1, journal entries.** One per action whose last state is `failed`, `intent`, `drift` or `restricted` (`lib/closeout.py:155-205`). Watcher stories come from the "Would be skipped by the watcher" section only (`lib/closeout.py:139-152`). Board counts are listed when `closed`, `restricted` or `mismatches` is not zero.
- **Step 1, outcome.** `stopped` when a stop is recorded or given, else `partial` when any entry exists, else `complete` (`lib/closeout.py:260-261`).
- **Step 2, order of writes.**
  - Lock check first.
  - `result.md` written from `templates/build/result.md` before the close.
  - `close` runs only when the lock exists (`lib/closeout.py:478-490`). It adds the ClickUp line, flips the first line of `record.md` to `Status: complete`, then releases the lock.
  - The block is rebuilt and `result.md` rewritten.
  - The status report is written (`iterplan.py:2526-2537`).
- **Step 2, after the close.** Verbs after `intake` hold the lock (`lib/state.py:179-192`), so a closed run cannot be resumed or taken over.
- **Step 3, config.** `RE_SKILL` is applied only when the value is not `none`, with default `iteration-clickup`, and a bad value gives `E-ITER-CONFIG-INVALID` (`lib/config.py:535-547`, `lib/config.py:213-217`).
- **Step 3, the ClickUp line.** The code never looks for a command file (a grep for `commands/sc` under `scripts/` finds nothing). `CLICKUP_LINE` is exactly `ClickUp: not called (not built in this version)` (`lib/closeout.py:59`). It is added once (any line starting `ClickUp:` blocks a second one) and only when the lock exists. No end check reads it.
- **Block, key order.** The nine keys match `BLOCK_KEYS` (`lib/closeout.py:30-40`) and `templates/build/result.md`.
- **Block, `wave`.** `wave` is the last of the unbroken run of held end checks from wave 0 (`lib/closeout.py:92-99`).
- **Block, `plan`.** `plan` is the first 12 hex characters of the plan hash, or null until `plan/map.json` exists (`lib/closeout.py:106-107`, `lib/state.py:375-376`).
- **Block, `board`.** `board` follows `JOURNAL_COUNT` exactly (`lib/closeout.py:45-52`). `left-alone` and `intent` are in no count. The journal's states are exactly `verified`, `already-correct`, `skipped-closed`, `restricted`, `drift`, `failed`, `left-alone` and `intent` (`lib/journal.py:3-4`).
- **Block, `published`.** `published` is `publish/<first sorted sub-folder>` or null. Nothing under `scripts/` creates a `publish/` folder.
- **Block, `next`.** The first entry whose action is not the unbuilt-wave action, else the first entry, else null (`lib/closeout.py:288-289`).
- **Unbuilt waves.** The sentence starts `wave <n> is not built`. `intake` writes both unbuilt lines (waves 8 and 12) into a new run's record (`lib/intake.py:602-616`). It adds them with `ensure_unbuilt_lines` when it continues a run (`lib/intake.py:643-646`, `iterplan.py:609`). A run that is not stopped therefore always ends `partial`.
- **Dashes and printing.** The wide-dash rewrite to a hyphen is in `clean`. The block is printed last, once, as a fenced yaml block (`iterplan.py:225-226`). The code has no check that the block names no agent or model, as the text says.

## Not verified or not read

- **Not read:** `scripts/lib/tables.py`, `scripts/lib/keys.py` and `scripts/lib/planrecord.py` beyond lines 1-120 (`table`, `bullets`, `finish`). Nothing in the text depends on `tables.py` or `keys.py` except as exception types caught in `live_text`.
- **Not read in full:** `config.py` (only `RE_SKILL`, `_str`, `_pat`, `_bad`, `ConfigError` and the `clickup_skill` block) and the bodies of `live.read`, `live.drift` and `intake.write_new_run`. I could not verify which exceptions `live.read` can raise beyond the ones `live_text` catches, so "says so when the read fails" is only confirmed for the listed exception types (`lib/closeout.py:392-401`).
- **Not verified:** the parenthetical "(wave 11: see `refs/apply.md`)". It points to a document I was told not to open.
- **Not verified:** that every `wait` text begins with `DECISION NEEDED:` for verbs other than `status` and `brief`.
