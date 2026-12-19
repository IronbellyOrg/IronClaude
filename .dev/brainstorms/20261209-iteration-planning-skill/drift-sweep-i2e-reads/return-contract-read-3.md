sha256 of the file the reader was given: 4d64dadb2876cae1b5eadcc7945e718961e54c65f19a8b0f5d5d6d4f35f7c4ca
reader prompt: ./artifacts/reader-prompts/return-contract-read-3.md

I found no wrong statement (A) and one omission (O) in return-contract.md. I also have four wording notes (N) and the list of what held. Paths are under `/home/coder/workspaces/worktrees/IronClaude/iteration-plan-build-i2/src/superclaude/skills/sc-iteration-plan-protocol/`, shortened to `…/`. Quoted text is from `refs/return-contract.md`.

## Disagreements (A and O)

**O-1. Block-cleaning sentence reads as the whole rule (COMPLETE-CLAIMING).**
- Text: "No bare issue number or pull request number and no dash wider than a hyphen appears in the block (the writer rewrites `#<n>` as `number <n>`, `PR <n>` as `pull request <n>` and a wide dash as a hyphen)."
- Code: `…/scripts/lib/closeout.py:334-338` (`clean`) rewrites `#<n>` only when the character before it is not one of `[A-Za-z0-9._/-]`. It rewrites `PR <n>` only when the character before it is not `/`. So `repo#12`, `owner/name#12` and `x/PR 5` are not rewritten.
- After `clean`, `render_block` calls `render.check_text` (`closeout.py:331`). That function raises `RenderError` for a remaining bare `#<n>` or `PR <n>` (`…/scripts/lib/render.py:101-134`).
- `RenderError` is not in `KNOWN_ERRORS` (`…/scripts/iterplan.py:61-71`). For such text the block is not printed with the number rewritten. The driver fails with an uncaught exception.
- The text names rewriting as the only mechanism. It omits the unrewritable cases and the refusal. A block sentence that carries GitHub-sourced text (`detail` goes through `untrusted_title`, `closeout.py:163`) with `name#12` in it can trigger this.
- Medium. Nothing named in the text rests on it.

## Notes (N)

- **N-1.** "Opening the run … takes the group and other permission bits off its folder." `state.tighten` (`…/scripts/lib/state.py:91-106`, called from `open_run` at `:113`) walks every folder and file under the run folder and skips links. The text says only "its folder". It already says this is not counted as a write.
- **N-2.** "Otherwise it says that no live read was made, and it says so when the read fails…". On a failed read the report says "The live read failed: <message>" (`closeout.py:401`). It does not say "no live read". The "No live read: the plan files it compares with are not built yet." line is used only when `cfg` is None, `keys.tsv` is missing or a plan file is missing (`closeout.py:380-381`). That one line covers all three causes.
- **N-3.** "`status --stop <E-ITER code>`". The code does not check that the value is a known E-ITER code. Any string is accepted and put in `stop` (`iterplan.py:2518-2523`, `closeout.py:276`).
- **N-4.** "the config loader accepts `clickup_skill` only as `none` or a skill name that matches `RE_SKILL`… and refuses anything else". Two small gaps in the matching rule:
  - `RE_SKILL` is applied with `re.match` and a trailing `$` (`config.py:42`, `:215`). A value with a trailing newline therefore matches, although the gloss says only lower-case letters, digits and hyphens.
  - `validate` runs the placeholder and token checks on every string first (`config.py:224-229`, `RE_PLACEHOLDER` at `:47-49`). A name that matches `RE_SKILL` but reads as a placeholder (for example `todo`, `change-me`, `replace-me`) is refused with the same `E-ITER-CONFIG-INVALID`.
  - "only … refuses anything else" stays true, since the text states only a necessary condition. A reader could still take every matching name as accepted.

## What held (compared and equal)

**Opening paragraph (line 3)**
- `--final` is refused for another session's lock only when the run has no recorded stop (`closeout.py:463-475`), with `E-ITER-RUN-LOCKED`, exit 4. A `--stop` given on the command line does not count. Nothing is written except the permission tightening, because `check_lock` runs right after `open_run` (`iterplan.py:2525-2527`).
- `--final` writes `result.md` and the status report. Without `--final`, `status` takes no lock, writes a new `status/<stamp>.md` and prints the same block.
- Only `status` sets `Result.block` and only `emit` prints it, last (`iterplan.py:221-227`). Other stopping verbs print their `ITERPLAN` line, plus the wait line for a wait.
- The live-read gate:
  - It needs config and facts readable, `keys.tsv` present, and none of the four files missing (`closeout.py:380`; `live.py:149-158`: `manifest.tsv`, `plan/selection.tsv`, `plan/assignment.tsv`, `plan/themes.tsv`).
  - The caught error classes cover GitHub, snapshot, table, key, file and value errors (`closeout.py:392-400`).
- Invalid saved config:
  - A readable but invalid `config.lock.json` raises `ConfigError`. It is not a `ValueError`, so `Ctx.config` lets it through (`iterplan.py:199-204`), and `_status_inputs` does not catch it (`:2483`).
  - `_status` ends with `E-ITER-CONFIG-INVALID`, exit 2, and no block. `_write_status` fails before `new_status_path` creates a report or the `status/` folder.
  - With `--final` this happens after `closeout.close` and both `result.md` writes (`iterplan.py:2526-2537`).

**Stop paragraph (line 5)**
- The stop-before-any-run block values and its `next` text match `values_for(None, …)` (`closeout.py:266-277`).
- The `--run` condition matches `iterplan.py:2513-2518`: `--stop` required and `--final` not allowed.
- With a run:
  - `stop` is the forced code, `outcome` is stopped, and there is no escalation (`closeout.py:279-280`).
  - `--final` still closes the run.
  - The two `next` texts, including the `E-ITER-OVERWRITE-REFUSED` exception, match `closeout.py:282-287`.
- The `status` result-line keys and their order match `iterplan.py:2538-2547`. A null value shows as `none`. The no-run line carries only `outcome` and `stop` (`:2522`).

**Wait and no-block paragraph (line 7)**
- Exit 5 appears only for `E-ITER-ROLE-UNRESOLVED` and `E-ITER-REVIEW-CAP` in `data/error-codes.json`, and `WAIT_CODES` is derived from exit 5.
- `NO_BLOCK` is `E-ITER-NOT-A-PERSON-SESSION` and `E-ITER-USAGE`. `status --stop` exits 2 for them.
- Both checks run before `open_run` and before any close (`iterplan.py:2503-2512`).

**Close step 1**
- `--final` checks no wave; `close` calls only `check_lock`.
- The first stale or unended wave comes from `next_wave`. A first wave 8 or 12 is not listed, and wave 10 gives the approval wait (`closeout.py:225-238`).
- The unbuilt-wave sentences come last (`:250-256`).
- The order of the middle items matches `closeout.py:239-249` and `:155-219`:
  - the review sentence;
  - failed, interrupted (`intent`), drifted and restricted journal rows;
  - watcher-skipped stories;
  - board counts when `closed`, `restricted` or `mismatches` is not zero.
- Review-row naming matches `review.blocking_rows` and `loop_state` (`…/scripts/lib/review.py:294-320`, `:390-396`):
  - the row is in the current loop's ledger;
  - the status is not `resolved`, so `deferred` is named;
  - the category is not `other`, so unreadable counts as strict;
  - targets are links and plan; and
  - no `qa/` folder means none (`closeout.py:239`).
- The outcome rule matches `outcome_of`.

**Close step 2 and the ClickUp step**
- The write order matches `iterplan.py:2525-2537` and `closeout.py:478-490`:
  - lock check;
  - `result.md` from the template;
  - ClickUp line, flip of the record's first line, and lock release, all only when the lock exists;
  - block rebuilt, `result.md` rewritten, status report written.
- The lock is gone afterwards. `hold` and `take_over` refuse a run with no lock (`state.py:179-201`), so a closed run cannot be resumed or taken over.
- The ClickUp line text and the "once" rule match `closeout.py:59, 484-485`.
- No code looks for a command file or calls the skill; I found no other `clickup` use in the scripts.
- The `RE_SKILL` shape and length bound match `config.py:42`. The default applies when the field is absent (`config.py:535-539`). A bad value gives `E-ITER-CONFIG-INVALID` through `_bad`.

**The block**
- The nine keys and their order match `BLOCK_KEYS` and `templates/build/result.md`.
- `wave` is the last of the unbroken run of held waves (`last_wave`).
- `plan` is `plan_code` (first 12 hex characters of the plan hash) when `plan/map.json` exists.
- The `board` count mapping matches `JOURNAL_COUNT`. Every state the journal can write is covered, so `left-alone` and `intent` count nowhere (`journal.py:1-6`).
- `published` is the first sorted sub-folder of `publish/`. Only `closeout.py:110-117` touches `publish/`.
- `next` is the first action that is not the unbuilt-wave action, else the first item's action, else null (`closeout.py:288-289`).
- The sentence starting `wave <n> is not built` matches `closeout.py:253` and `vocabulary.json`.
- Intake writes the unbuilt lines for waves 8 and 12 on a new run (`intake.py:602-616`) and calls `ensure_unbuilt_lines` on a continued or amended run (`iterplan.py:609`; `intake.py:643-646`). Such a run that is not stopped therefore ends `partial`.
- `stopped` carries the code and an empty `escalations` list.
- Nothing checks that the driver's sentences name no agent or model. `check_text` tests only dashes and bare numbers (`render.py:111-134`).
- The block is printed last as a fenced yaml block (`result.md` template, `iterplan.py:225-226`).

## Not verified, or not read

- I did not read `templates/build/status.md`, `refs/apply.md`, the internals of `live.read`, `qa.loop_hash` and `qa.read_ledger`, or the body of `review.strictest` and `member_category` beyond the lines above. I did not open `tables.py`, `keys.py` or `planrecord.py` beyond `table`, `bullets` and the start of `finish`. I did not check whether `values_for` or `escalations` can raise other exceptions on a damaged run (for example in `loop_hash`).
- I did not check the "wave 11: see `refs/apply.md`" pointer.
- `data/vocabulary.json` and `data/error-codes.json` were read for the cited fields only.
- I opened nothing under `.dev/` or `tests/`, and ran nothing.
