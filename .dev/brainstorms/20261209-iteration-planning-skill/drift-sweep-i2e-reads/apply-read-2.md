sha256 of the file the reader was given: 8b753bd7f37d2d47de2a937d32f0d590f3fa3ad0e50e202a120da2f596d7d7b3
reader prompt: ./artifacts/reader-prompts/apply-read-2.md

I found no condition the text states that the code contradicts. I found three omissions and a handful of wording-only differences. I did not edit or run anything. Each finding cites the code and says what the text leaves out or gets loose.

## Disagreements (A and O)

**O1. The stale-plan refusal is described with fewer conditions than the code enforces. COMPLETE-CLAIMING; low impact.**
- Text, line 8: "`apply` refuses with `E-ITER-LIVE-STALE` unless the newest live read is later than the approval and the write plan is current."
- Text, line 16: "the newest live read must be later than the approval, and `apply-plan.tsv` unchanged since that read (`E-ITER-LIVE-STALE`, exit 4)".
- Code: `apply.py:69-72` raises `E-ITER-LIVE-STALE` (exit 4) when `live.stale_reason(run)` or `qa.plan_stale(run)` is non-empty. Neither line names these conditions:
  - There is no live read at all (`live.py:418-420`).
  - `plan/map.json` or `rulings.tsv` changed after the newest live read (`live.py:349-355`, `422-427`). That digest hashes the raw `rulings.tsv`, including `config-change` rows. The plan hash drops those rows (`state.py:320-331`). A config-change row added after the live read therefore gives `E-ITER-LIVE-STALE`, not `E-ITER-APPROVAL-STALE`.
  - The last ok `plan-writes` receipt is missing, or any file it read has changed (`qa.py:66-73`).
  - The newest live read is not one of the files `plan-writes` read (`qa.py:74-76`).
  - `apply-plan.tsv`'s hash differs from the receipt's recorded output (`qa.py:77-80`).
- The text names only the live-versus-approval time check and "plan current". It does not say what "current" covers.

**O2. The "approved is written only when" list leaves out three conditions that stop the write.**
- Text, line 11: "`approved` is written only by the guarded function, only from the writer's account, last for its story, and only when every earlier row of the story is ... (...)", followed by the guard's list.
- Code: three other things stop the `approved` write before or beside the guard:
  - A closed issue gives `skipped-closed` and no write (`apply.py:407-415`).
  - A required row that ended `restricted` or `skipped-closed` makes the `approved` row take that state (`apply.py:500-501`, `384-393`).
  - A plan row with `restricted == "yes"` gives `restricted` and no write (`apply.py:502-508`).
- Other lines partly cover these: line 19 covers the closed issue and the inherited states, and line 25 covers `restricted` in general. Line 11 itself reads as the whole rule for when `approved` is written.

**O3. An interrupted `approved` write whose Approved value cannot be read is settled as `drift`, not left open.**
- Text, line 25: "A closed issue, or a value that cannot be read, leaves the row open to be decided in its own order".
- Code: `Applier.resume` (`apply.py:647-681`) only leaves a row open when the read raises `GhError` or `SnapshotError` (`662-663`). For kind `approved`, `Reader.current` returns `live.approved_value(...)` (`apply.py:197-200`). That function returns the string `"unknown"` when the payload has no field list (`live.py:211-213`) and does not raise.
- Back in `resume`, `"unknown"` is not the planned option, and `_set_rule` is false for `approved` (`691`). `decide` then sees a value that is neither the plan-time one nor the planned one and returns `drift` (`208-216`). The row is journaled `drift` with "settled after an interrupted run" (`671-678`).
- For the other kinds the text is right, because an unreadable value there is an exception.

## Notes (N, wording only)

- **Line 17, "it reads each row's issue, and the value of each row whose kind the config has not switched off...".** The dry run reads an issue only for rows that are kept (`apply.py:234-241`). Rows whose kind is switched off go straight to the "off" bucket and their issue is not read for that row. The clause overstates which issues are read.
- **Line 25, "a deadline" and "an unknown host".** The timeout regex matches `deadline exceeded` and `no such host`, not the bare words (`apply.py:298-301`). The other items in that list match: timeout, connection reset/refused/closed, unexpected EOF, unreachable network, i/o timeout.
- **Line 10, first sentence, "A row an earlier run settled is never written again".** The code only blocks the write for a prior state of `verified` or `already-correct` (`apply.py:434-448`). `journal.py:3-4` uses "settles" for every ending state, including `failed`, `drift`, `restricted`, `skipped-closed` and `left-alone`, and rows in those states can be written again. The next sentence in the text narrows it correctly.
- **Line 10, the quoted drift reason.** The code's detail ends "...the value has changed since; it is not written again" (`apply.py:447`). The text quotes only the first part.
- **Line 25, "`left-alone` (set to another value; never written)".** `decide` returns `left-alone` for any row whose plan `blocks approved` column is non-empty, before it looks at the value read now (`apply.py:208-211`). The state follows the plan row, not a fresh reading. This changes nothing a reader would do.
- **Line 12, the apply log.** The log also holds the approver's line through `render.fenced`, not `render.untrusted_title` (`apply.py:1067-1071`). That line is the approver's own words, not GitHub text, so the sentence is not contradicted.

## What held (compared and equal)

**Header and constraints (lines 3-12)**
- Line 3: `ready-check` judges the stories this run approved (`readycheck.py:342-365`).
- Line 7: the eight kinds are `EXECUTED` (`apply.py:284-294`). Blocked-by kinds are refused with `E-ITER-KIND-NOT-APPROVED` (`apply.py:88-94`).
- Line 8: `apply` does not run `live`. Each row's issue and value are read fresh before its write, so a closed issue gives `skipped-closed` and a changed value gives `drift` (`apply.py:405-423`). A repeat run needs no new `live` because nothing `apply` writes feeds the stale checks.
- Line 9: the write conditions match `decide` (`apply.py:208-216`). The Status `Backlog` exception is `writable=("", "Backlog")` (`writeplan.py:409`). `assignee-remove` has the login as its observed value (`writeplan.py:282-300`). The `move` iteration row is the one iteration write over a set value (`writeplan.py:510-522`).
- Line 10:
  - Prior `verified` or `already-correct` rows are read again, with `already-correct` at the planned value and `drift` otherwise (`apply.py:432-448`).
  - The `approved` row is read again the same way (`apply.py:477-488`).
  - Watcher pieces are never written once their own `approved` row is `verified` (`approved_here`, `693-700`).
  - A third and later run drifts on the pieces and on the `approved` row, because `approved_here` needs state `verified` (`apply.py:489-499`, `702-719`).
  - That run exits 1 with `E-ITER-WRITE-DRIFT` (`1050-1055`) and wave 11 does not end (`state.py:901-902`).
  - The `approved` row journaled `already-correct` has no read-only branch and can reach the guarded write if the field was cleared (`apply.py:477-558`).
- Line 11:
  - The guard conditions (a) to (g) match `gh.py:661-755`: whole second, both times known, not already approved or unreadable, approver rule `yes`, owner is not the writer, kind on, no open blocker or hard prerequisite, blocker read ok, assignees exactly the owner.
  - Also matching: the writer's person must be the approver, and the approval must be current and not drop `approved`.
  - The wait is `WAIT_TRIES=6` at 0.5 s (`apply.py:312-315`, `569-581`).
  - "Already approved or unreadable" gives `drift` before the guard (`apply.py:489-499`).
  - A refusal journals `failed` with the first refusal (`apply.py:509-513`).
- Line 12: journal `detail` goes through `untrusted_title` (`journal.py:39`). The machine columns go through `snapshot.cell`, which folds whitespace runs to one space (`snapshot.py:57-59`, `apply.py:318-320`). `restricted-writes.md` and `ready-check.md` use `untrusted_title` (`apply.py:937-944`, `readycheck.py:383`).

**Order (lines 16-21)**
- Line 17: a missing `apply-plan.tsv` gives status `failed`, exit 1, no code, and the message "run plan-writes first" (`iterplan.py:2372-2378`). It happens before both the dry run and the approved checks. The dry run writes `apply-dry.md` and touches neither GitHub nor the journal.
- Line 18:
  - The order of checks matches `apply.py:60-95`, then `project_of` (`948-959`).
  - `E-ITER-PROJECT-FIELD` exit 2 matches `intake.py:152-193`.
  - `E-ITER-GH-READ` exit 3 after three tries matches `gh.py:24`, `311-315`.
  - `E-ITER-REVIEW-CAP` exit 5 matches `review.py:399-411`, and `E-ITER-WRITER` exit 4 matches `intake.py:62-70`.
  - Refusals happen before any log or journal write (`apply.py:1064-1067`).
- Line 19:
  - Dropped and switched-off rows are listed as "not run" (`apply.py:1072-1073`).
  - Rows run in plan order (`1082-1090`).
  - The required-row handling matches `requires` (`apply.py:384-393`).
  - The two earlier checks match `apply.py:407-422`.
  - `intent` is journaled before a write and the read-back after it (`870-895`).
- Line 20:
  - The skipped list uses the watcher's skip words, plus `blocked` last (`readycheck.py:146-194`, `release-pieces.json` `own_skip_word`).
  - Only a `verified` approved row is judged (`readycheck.py:350`).
  - The reason strings match, including "its approved row is already-correct, so this run did not approve it" and "the approval line left out approved" (`readycheck.py:350-357`, `310-318`).
  - The reasons recorded by `plan-writes`, or "the plan has no approved row for it", match (`readycheck.py:345-349`).
- Line 21: `ends_11` needs the newest approval-bearing `apply` to be ok, no row in `intent`, `failed` or `drift`, a newer `ready-check.md` than the journal, and a plan that is not stale (`state.py:858-913`). `status --final` has no such requirement (`closeout.py:478-490`). Outcome `partial` comes from `outcome_of` when any escalation exists (`closeout.py:260-261`).

**Journal states (line 25)**
- `restricted` triggers on the plan flag or a 403/404 in the error (`apply.py:297`, `502-508`, `874-880`). Dependents inherit `restricted` and `skipped-closed` (`382-393`).
- The four cases that fail before any call match `_build` (`apply.py:762-763`, `768-772`, `774-781`, `787-794`).
- The post-call failures and the `assignee-add` and `assignee-remove` special cases match `_landed` (`apply.py:800-851`) and `_write` (`853-895`).
- Timeouts are re-read, never retried, and `assignee-add` then counts on the read-back alone (`apply.py:825-829`, `872-889`).
- The interrupted-`intent` rules otherwise match, except O3 (`apply.py:647-681`, `683-691`).

**Counts and exit codes (lines 29-31)**
- The count rule matches `count_rule` (`apply.py:972-1034`). The move target logic matches `selection.iteration_moves` (`selection.py:80-89`). Each subtraction is logged.
- Exit 0 and exit 1 with `E-ITER-WRITE-FAILED` or `E-ITER-WRITE-DRIFT`, and the "failed wins" rule, match `verdict` (`apply.py:1037-1056`).
- `ready-check` exit 1 with `E-ITER-WATCH-NOT-READY`, the message naming the first story and its word, and exit 0 on an empty skipped list match `iterplan.py:2416-2445`.
- `apply` writes `restricted-writes.md` on every approved run that gets past the refusals (`apply.py:1093`).

**Not built (line 35)**
- `pull --refresh` returns exit 2 (`iterplan.py:672-676`).
- `prepare place` and `prs` are unregistered, exit 2, and map to no wave (`iterplan.py:110-116`, `320-338`).
- Handoff verbs map to wave 8 and `publish-prep` to wave 12 (`iterplan.py:110-116`, `vocabulary.json` `unbuilt_waves` [8, 12]).
- `pairs --new` is not built (`iterplan.py:1237-1243`), and `handoffs` and `refresh` are the unbuilt `prepare qa` and `check qa` targets (`qa.py:55-59`, `vocabulary.json` `review_targets_unbuilt`).
- The two blocked-by kinds are `BLOCKED_BY_KINDS` (`apply.py:35`).

## Not read or not verified

- **"wave 12 (publication and messages)".** I could not verify the wave name. The code says only `publish_skill` and `publish_monitor` map to wave 12 (`vocabulary.json:435-436`), and a search for "publication" or "messages" in the skill's `.py` and `.json` files found nothing.
- **Files I did not read in full.** I read only the parts of `tables.py`, `keys.py`, `planrecord.py` and `rulings.py` that the text's sentences touch, and only the ruling-reading part of `rulings.py`. I did not read the full `state.py`, `live.py`, `qa.py`, `review.py`, `closeout.py`, `intake.py` or `snapshot.py`, and I opened them only at the functions named above.
- **The shared run opening in `iterplan.py`.** The lock and the overwrite check that `main()` runs before `apply` and `ready-check` (`iterplan.py:387-402`) are not described in the text, so I compared nothing against them.
- **Claim 8, "A repeat of `apply --approved` needs no new `live`".** I verified it only by reading what the stale checks cover. I did not trace every writer of the files those checks hash.
