# Review 3

Re-review of the cycle 3 `design.md` (209 lines) and `overview.md` (37 lines). Same limits as before: read only, nothing dispatched, rerun, cancelled or written on GitHub. Line numbers of the design below are those of the current `design.md`.

## Verdict

PASS (no blocking finding; four medium findings and four notes below).

## Blocking findings

None.

## Medium findings

### M1. The one signal that lets the scan skip an expired log does not match what `gh` prints for a 404 (3.5 step 2, `design.md:85`; section 6 `:169`; test 8 `:185`)

- Evidence: step 2 skips a non-dispatch run only when the failed read "holds `HTTP 404` or `HTTP 410`". I read the source of `gh run view` (`pkg/cmd/run/view/view.go` on the `trunk` branch of the `cli/cli` repository): when the log download returns a 404 the downloader replaces the error with the text "log not found", so the user sees "failed to get run log: log not found", with no `HTTP 404` in it. A 410 is passed through unchanged (the exact text is not shown in the part I could read). The design marks the exact answer UNVERIFIED and says an unknown answer "fails safe".
- Consequence: it does fail safe, but the 404 half of the rule can never fire with the real `gh`, and the test (which fixes the two codes as the only signal) would pass against a fake that prints a text the real tool does not print. The case the exception exists for (an old scheduled run whose log is gone, which would otherwise block every dispatch while that run is among the newest 20) stays blocked for any expired log that answers 404.
- Correction: name the signal as the text the tool prints: "`log not found`" (404) and "`HTTP 410`", and have the test fixture use those two strings. Keep the UNVERIFIED mark for the 410 text.

### M2. The text still backticks `not_started` alone in the Wave 2 step, against the design's own rule (`design.md:114` against `:80` and `:193`)

- Evidence: `:80` and `:193` say the skill text never backticks `not_started` alone, because `tests/skills/test_release_testing_protocol.py:917-920` rejects a lone backticked snake_case span that is not a refusal token, a result key, a pr-submit status or `not_run`. The reactions row (`:116`), the Wave 1 Ends-when (`:112`) and the error-table row (`:117`) now use the full form. The Wave 2 step (`:114`) still reads "...followed by `done`, `resumed`, `failed`, `timeout`, `not_started` or `uncertain`".
- Consequence: implemented word for word, `:917-920` fails on that span. The sentence in `:193` ("the design's text never backticks `not_started` alone") is false.
- Correction: in `:114` write the full forms ("`TEMPLATE_BUILD done`, `TEMPLATE_BUILD resumed`, ... `TEMPLATE_BUILD not_started` or `TEMPLATE_BUILD uncertain`"), or use plain words for the state names.

### M3. The reactions row states a limit of its own and contradicts the `dispatched` rule (4.1 `:116`)

- Evidence: the row says the live rows wait "for as long as the script's own bounds allow (about 75 minutes in the worst case: the sum of the scan, find and wait bounds; the owner is told this in the one line said before that wait)". Three problems:
  - `:91` says the text states none of the bounds and `tests/skills/test_release_testing_protocol.py:1189-1212` documents the rule that a number in the text is read back from the script. "About 75 minutes" is a derived number with no read-back test (test 10, `:189`, checks only the constants themselves).
  - The sum is not complete. The script can also spend one log read after the wait (step 6) and, at step 2, up to the scan bound before the dispatch; the constants are 600 + 120 + 3600 = 4320 seconds, plus a log read of up to the per-call bound, and the text says "sum of the scan, find and wait bounds" only.
  - The same row says that on `dispatched` the session says nothing yet, but also says the owner "is told this in the one line said before that wait". No line is said before the wait.
- Consequence: the number can drift from the script, and the row gives two orders for the same moment.
- Correction: either drop the number ("up to the bounds the script keeps; its header lists them") or add a test that computes the sum from the header constants and compares it with the number in the text; and say plainly that the one line comes after the ending line, or change the `dispatched` rule to "say once, in one line, that the build was started and may take up to <N>".

### M4. Decision D7 and the overview still say a build starts after every fix merge (`design.md:30`; `overview.md:13`, `:19`)

- Evidence: D7: "The build is started in the background right after `PROMOTED` (and after each fix merge)". Overview line 19: "after `promote.sh merge`, the same build is started for the merge commit." The operative text (Wave 3 step `:115`, the `refs/run.md` row `:122`, section 6 `:167`, test 8) says once per fix cycle, for the last `commit=`, after an earlier session-started build has ended.
- Consequence: a reader or the plan that follows D7 starts a build per merge, which is the double-start (`dispatch_in_flight` on the second merge) that the once-per-cycle rule was written to remove.
- Correction: change D7 to "after `PROMOTED`, and once per fix cycle for the last merge commit", and the two overview sentences in the same way.

## Notes

- N1. A dispatch run is never skipped (step 2), so a successful dispatch run with an expired log that is still among the newest 20 runs blocks every later build with `uncertain run_unreadable`. Log retention is a repository setting (as low as 1 day), and a repository with few runs keeps old runs in the window. It fails safe and is reported in one line, but needs a person; say so in section 6 or give the owner a way out in words (no printed command), for example "a person deletes that run".
- N2. A rerun after a `cancelled` dispatch while the scheduled run that cancelled it is still running starts one more build for the same commit, queued behind it (the tick is not a dispatch, so it is not "in flight" for step 2). The design says this is the intended retry; it costs at most one more inactive version.
- N3. `src/superclaude/core/HOW-WE-WORK.md:239` and `:308` both list the two old options. The routing-table test (`tests/core/test_how_we_work_routing_table.py`, the notes-flag check near `:230`) reads the flags of a notes cell against the steps of the same row, so the step cell and the notes cell of `:239` must be edited together. Section 5 (`:151`) says `:239` is edited and `:308` "only if it holds the same list"; it does hold the options in prose, so decide now (edit it as well).
- N4. The `docs/user-guide/commands.md:853` wording edit is now listed (`:150`); keep the sentence "It does not build the identity file ..." from becoming a false statement for the template, as `:150` plans.

## Status of earlier findings (review 2)

| Id | Status | Check against the text |
|---|---|---|
| B1 (skip of unreadable log breaks D8) | Fixed, with the weakness M1 | Step 2 (`:85`): a log that cannot be read ends the call with `uncertain why=run_unreadable run=<id>`, no dispatch; the only skip is a non-dispatch run with the two codes; a timeout or any other failed read is never skipped; a dispatch run is never skipped. Section 6 rows `:169-170` and test 8 (`:185`) agree with it, including the case "a fresh dispatch run whose log read fails once". D8 (`:31`) holds. |
| M1 (cancelled rescan almost empty) | Fixed | The rescan is gone; step 6 (`:89`), section 6 (`:166`) and test 8 say a cancelled dispatch is `failed conclusion=cancelled` and that a later call finds the tick's build (`resumed`). I checked that step 2 reads list (a) for success runs of any event, so a finished tick with a D-07 line for the commit is a proof. |
| M2 (`timeout` unguarded) | Fixed | `:91` uses `timeout` only when `command -v timeout` finds it, with the pattern of `probe-merge.sh:51` (I read that file); test 8b (`:186`) hides `timeout` from `PATH`. |
| M3 (`not_started` backticked alone) | Mostly fixed | `:112`, `:116`, `:117` use full forms; `:114` was missed (new M2). |
| M4 (`run.md` row per merge) | Fixed | `:122` now says to note `<M2>` and start once for the last `commit=` of the cycle and adds a text test that both files carry the same rule. D7 and the overview are stale (new M4). |
| N1 (user guide `:853`) | Fixed | `:150`. |
| N2 (`look_first`) | Fixed | The function is gone; the rescan it served is dropped. |
| N3 (75 minute wait) | Handled, with a new weakness | The wait is now stated and told to the owner; see M3. |
| N4 (overview rerun sentence) | Fixed | `overview.md:29`. |
| N5 (HOW-WE-WORK) | Fixed | `:151` decides to edit `:239` with the two copies; see N3 here. |

## What I checked

1. Read the whole current `design.md` and the changed part of `overview.md`; compared each changed rule with the existing files and tests I read in reviews 1 and 2.
2. Step 2 and the in-flight rule: order is proof first, then in-flight; unreadable log of any dispatch run, any timeout, any non-404/410 failure ends with `uncertain` and no dispatch; list (a) and list (b) are separate reads and each failure is `uncertain`; the baseline is list (b), the same query as step 4. I found no path that dispatches while a possibly matching dispatch is unprovable, except the 404 mismatch of M1 (which fails safe).
3. Cancelled run: step 6, section 6 and test 8 are consistent with each other and with F3 (the tick has not finished when the cancel is seen, so no scan is done).
4. Bounds: the per-call timeout, the scan bound, find bound, wait bound and the sum; `timeout` guard; test 8b. The text-side statement of the sum is M3.
5. `CODER_REF` exemption (`:27`) and the reworded Will Not bullet against `tests/skills/test_release_testing_protocol.py:623-627` and the parity test `tests/commands/test_release_testing_command.py:173`; searched tests and docs for pins on the old bullet (none in tests; `docs/user-guide/commands.md:853` is prose and is now edited). The `:91` pin of the command test holds if the opening sentence of `SKILL.md:15` is extended.
6. The upstream slug in the command STOP rule (`:136`): searched the tests for a ban on that slug in command files; the bans I found (`tests/estimate/conftest.py:30`, `tests/skills/test_closeout_protocol.py:939`, and others) concern other files.
7. `gh` behaviour for an expired log: read the `gh` source for `run view` (the 404 text "log not found"); `gh workflow run --help` and `gh run list --help` were read in review 1.
8. Section 7 against the existing test lines named there (`:106-118`, `:248`, `:797`, `:805-835`, `:848`, `:899`, `:917-920`, `:1012-1019`, `:1298-1302`); consistent apart from M2.
