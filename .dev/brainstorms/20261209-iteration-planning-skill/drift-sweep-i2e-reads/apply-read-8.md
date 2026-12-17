sha256 of the file the reader was given: 2fe7c5026c6520c93cb25254bcb758a52e6ee66c91ea870778c79f9dbac944e3
reader prompt: ./artifacts/reader-prompts/apply-read-8.md

I found no place where the text states something the code contradicts (no A items). I found one omission (O) and four wording-only notes (N). Everything else I compared held.

## Disagreements

**O1 (low). Wave 11 end rule is stated more loosely than the code, and reads as the whole rule.**
- Text, line 21: "Wave 11 counts as ended only after a clean `apply`, a clean `ready-check` whose file is newer than the journal and an unchanged plan."
- Code: `state.py:858-913` (`ends_11`).
- The `apply` that counts is only the newest `apply` whose receipt records an approval id (`state.py:869-875`, `r["extra"].get("approval")`). A clean dry run records none, so it does not count.
- That approval's `plan_hash` must also equal the current plan hash (`state.py:884`). This is separate from the stale-plan check at `state.py:913`.
- The code also needs a journal state for every row that was not taken out of the run, and none may be `intent`, `failed` or `drift` (`state.py:900-902`).
- A journal file must exist unless the approval took every row out of the run (`state.py:907-910`).
- Line 17 of the text defines the no-flag `apply` as the dry run, so "a clean `apply`" in item 6 can be read as including it.

## Notes (wording only)

**N1. Line 12, "each run of whitespace folded to one space".**
- `snapshot.cell` (`snapshot.py:57-59`) also strips leading and trailing whitespace. A leading or trailing run is removed, not folded.
- The "no tab or line break" claim holds (`tables.py:37-38`).

**N2. Line 19, "Each other row runs in plan order: read the value, journal `intent`, make one write, read it back, journal the result."**
- Only a row that reaches a write gets an `intent` row (`apply.py:870`, `apply.py:514` for `approved`). Rows ending `already-correct`, `drift`, `left-alone`, `failed`, `restricted` or `skipped-closed` get none.
- `resume` (`apply.py:1081`) settles open-intent rows before the loop, so those rows are not run in plan order.
- The Journal states paragraph (line 25) covers `resume`.

**N3. Line 19, "an issue approved since planning gives `drift` for ... the `approved` row".**
- For an `approved` row that an earlier run journaled `verified`, `_approve` returns `already-correct` when the field still holds the option (`apply.py:477-481`). This comes before the drift branch at `apply.py:489-499`.
- Line 10 states this correctly. Only the unconditional wording in line 19 is loose.

**N4. Line 31, "A board read that fails after three tries in one of those two is not caught: `apply` exits 3 with `E-ITER-GH-READ`."**
- `snapshot.board_rows` raises `SnapshotError("E-ITER-GH-READ", ..., 3)` when a board item's field values are cut off after the first page (`snapshot.py:188-192`). That error is also not caught by `_apply` and also exits 3.
- The exit code and error code are the same as the text states. Only the stated trigger is narrower than the code's.

## What held

All items below were compared against the code and found equal.

**Constraints (lines 7-12)**
- Line 7: the eight executed kinds match `EXECUTED` (`apply.py:292-294`).
- Line 7: the blocked-by refusal matches (`apply.py:88-94`).
- Line 8: the stale-live refusal and its conditions, and the dry run making no such check (`apply.py:69-84`, `apply.py:231`).
- Line 8: each row is read fresh just before its write (`apply.py:405`, `apply.py:423`).
- Line 9: the `decide` rule, the `Backlog` exception, and the `move` and `assignee-remove` exceptions (`apply.py:208-216`, `writeplan.py:409`, `writeplan.py:509-521`).
- Line 10: the whole repeat-run mechanism.
  - The prior `verified` / `already-correct` re-read, with its detail text.
  - The `approved` row's re-read.
  - The `approved_here` exception and its two off conditions.
  - The third-run `drift` cascade, with exit 1 and `E-ITER-WRITE-DRIFT`.
  - The `approved`-after-`already-correct` row being the one that can still be written (`apply.py:434-458`, `apply.py:473-499`, `apply.py:693-719`).
- Line 11: every guard condition, in `approved_refusals` (`gh.py:661-755`) and `set_approved` (`gh.py:758-774`).
  - The writer and approver checks, and the approval being current and not dropping `approved`.
  - Condition (a) with states from all runs.
  - The one-second wait and its bounded tries.
  - Conditions (c) to (g).
  - The first refusal being named in the `failed` row.
  - The pre-guard order: closed, then required row, then restricted.
- Line 12: `render.untrusted_title` is applied in every named file (`journal.py:39`, `apply.py:377-381`, `apply.py:943`, `readycheck.py:383`).

**Order (lines 16-21)**
- Line 16: all three kinds of `E-ITER-LIVE-STALE` (`live.py:416-428`, `live.py:349-355`, `qa.py:62-81`).
- Line 17: the dry-run scope, the output file, and the missing-plan stop with exit 1, no code and "run plan-writes first" (`iterplan.py:2372-2378`).
- Line 18: the check order and exit codes match `check_approved`, `read_writer` and `project_of` (`apply.py:60-95`, `apply.py:948-959`, `intake.py:62-77`, `intake.py:147-193`, `review.py:399-411`). Nothing is written before the Project refusal, which comes before the first log write.
- Line 19: the `requires` rule (`apply.py:384-393`), the `drift` text for an unreadable approval, and the `approved_here` exception.
- Line 20: the `ready-check` judging, including `blocked` being the last check (`readycheck.py:192-193`, `readycheck.py:342-365`) and the `release-pieces.json` word `blocked`.
- Line 21: `status --final` needs no wave 11 end and reports unfinished work as an escalation with outcome `partial` (`closeout.py:222-261`).

**Journal states (line 25)**
- The seven states match.
- The timeout regex matches the listed phrases, case-insensitive, with exit 124 or 125 (`apply.py:297-301`, `apply.py:872`).
- The four failed-before-call cases and the `E-ITER-REPO-REFUSED` handling in `execute` (`apply.py:395-402`, `apply.py:739-798`).
- The post-call judging for `assignee-add` and `assignee-remove` (`apply.py:800-851`).
- The `approved` read-back (`apply.py:540-558`).
- The `resume` rules (`apply.py:647-681`).

**Counts and exit codes (lines 29-31)**
- Line 29: the target rule and the subtraction list (`apply.py:972-1034`, `selection.py:80-89`).
- Line 30: the verdict, the exit codes, and the `ready-check` failure message (`apply.py:1037-1056`, `iterplan.py:2416-2445`).
- Line 31: the two outside-row board reads and where `restricted-writes.md` is written (`apply.py:1078-1093`). A row-level board read is caught (`apply.py:395-402`).

**Not built (line 35)**
- The `NOT_BUILT_WAVE` verbs (`prepare place` and `prs` with no wave; `build handoffs`, `check handoffs` and `publish-prep` mapped to waves).
- `pull --refresh` exits 2.
- `pairs --new` is not built.
- `vocabulary.json` lists `handoffs` and `refresh` as unbuilt review targets, and `unbuilt_waves` is 8 and 12.

**Error codes**
- Every error code and exit code the text names agrees with `error-codes.json`.

## Not read or not verified

- I did not read `rulings.py`, `keys.py`, `planrecord.py`, or the rest of `tables.py` beyond lines 37-38.
- I read `vocabulary.json` only at the `unbuilt_*` and `review_targets_*` keys, and `release-pieces.json` only at `own_skip_word`.
- I did not read `workmap.load_inputs`, the full `snapshot.py`, or the full `state.py` beyond `plan_hash`, `ends_10` and `ends_11`.
- I did not read `render._MARKUP`, so I did not verify what `untrusted_title` strips.
- I did not run anything, so I did not test the claim that a repeat run's clock and wait behave as the code reads.
