sha256 of the file the reader was given: f5424d89d119058a3caafe3d7047fe3fe8bb3a5821ac4a777045ffa67fcb7f6e
reader prompt: ./artifacts/reader-prompts/apply-read-3.md

# Read of `refs/apply.md` against the code

I found no place where the text states something the code does not do (label A). I found four omissions (O) and four wording-only points (N). The omissions are in the left-alone state, the required-row rule, the failed-before-call list and the list of files that carry GitHub text.

## Disagreements (A and O)

**O1. "`left-alone` (set to another value; never written)", in the journal states paragraph. Reads as the whole rule.**
- The code decides `left-alone` from the plan row alone. In `decide`, the first test is `if row["blocks approved"]: return "left-alone"` (`apply.py:208-211`).
- That test runs before the current value is compared with the planned value. `_execute` journals it at `apply.py:425-431`.
- A row the plan marked left-alone stays `left-alone` even if the issue now holds the planned value, or has been cleared. It is not journaled `already-correct`, and it is not written.
- The text defines the state by the live value ("set to another value"). A reader would expect `already-correct` in the first case.
- The dry run behaves the same way: `apply.py:243-245` and the `WORDS` table at `apply.py:220-228`.

**O2. Which required row decides the state of a row, in Constraints bullet 5 ("a required row that ended `restricted` or `skipped-closed` gives it that state (any other required state gives `failed`)") and in Order item 4.**
- `requires` walks the row's `requires` list in order and returns on the first required row that is not `verified`, `already-correct` or `left-alone` (`apply.py:384-393`).
- With two bad required rows, the first in plan order wins. A row requiring `[failed, restricted]` ends `failed`. A row requiring `[restricted, failed]` ends `restricted`.
- The text gives each rule as if it held on its own and never says the first one wins. The `approved` row requires every earlier row of its story (`writeplan.py:475`), so mixed cases are real.

**O3. "four cases end `failed` before any call", in the journal states paragraph. Reads as the whole list.**
- A fifth path exists. `Applier.execute` catches every `ghmod.GhError`, not only read failures (`apply.py:395-402`).
- That includes the refusals `Gh.write` and `validate_write` raise for a call outside the closed set, with code `E-ITER-REPO-REFUSED` (`gh.py:549-612`, called from `apply.py:871`). Such a row is journaled `failed` after its `intent` row and before the transport call.
- `error-codes.json:55` says this outright ("inside an `apply` row it is journaled `failed`").
- The text only names "a failed read" and "a guard refusal".

**O4. "Text from GitHub reaches the apply log, the `detail` column of the journal, `restricted-writes.md` and `ready-check.md` only through `render.untrusted_title`." The list of files is short.**
- `apply-dry.md` also carries GitHub text (observed and current values) through `render.untrusted_title` (`apply.py:258-261`).
- The claim holds for the four named files, but the list leaves out a fifth file that gets the same treatment.

## Notes (N)

- **N1.** Constraints bullet 2 says "`apply` refuses with `E-ITER-LIVE-STALE` unless the newest live read is later than the approval and the write plan is current." Only `apply --approved` runs this check (`apply.py:60-84`, `iterplan.py:2381-2390`). The plain dry run makes no staleness check. The words "than the approval" imply `--approved`, so no action changes.
- **N2.** Constraints bullet 4 gives the detail "an earlier run settled this row and the value has changed since" for "any other value, the plan-time one included". That detail is only used for the plan-time value (`apply.py:434-448`). A third value gets the detail "X was ... when planned and is now ..." (`apply.py:459-466`). Both end `drift` and neither is written.
- **N3.** Order item 2 says `apply` stops with exit 1 and no code when `apply-plan.tsv` is missing, "before any check". `ctx.config()` runs first (`iterplan.py:2370`). A missing `config.lock.json` gives `E-ITER-RUN-NOT-FOUND`, exit 2 (`iterplan.py:194-198`).
- **N4.** The journal states paragraph defines `already-correct` as "the re-read row found the planned value". `decide` returns it for any row whose current value equals the planned value (`apply.py:212-213`), not only rows the plan marked as re-reads.

## What held (compared and equal)

**Constraints**
- The eight executed kinds and their count match `EXECUTED` (`apply.py:292-294`).
- A plan with a blocked-by kind is refused with `E-ITER-KIND-NOT-APPROVED`, exit 4, even if the approval dropped the kind (`apply.py:88-94`).
- "A repeat of `apply --approved` needs no new `live`" holds. Nothing `apply` writes feeds `plan_stale`, `stale_reason` or `plan_hash` (`state.py:334-368`).
- The write row rule matches `decide`, including the Status writable set `("", "Backlog")` (`writeplan.py:409`).
- The two exceptions to "not set" match: the `move` ruling's iteration row (`writeplan.py:483-522`) and the `assignee-remove` ruling (`writeplan.py:284-300`).
- First repeat, third repeat and later all match the code (`apply.py:477-488`, `apply.py:489-499`, `apply.py:693-719`):
  - `verified` rows are re-read and become `already-correct`.
  - `already-correct` rows at a third value become `drift`.
  - Watcher pieces of a story whose own `approved` row is `verified` are re-read and never written.
  - From the third run on, `approved_since_planning` and the `approved` branch give `drift`.
  - The exit is 1 with `E-ITER-WRITE-DRIFT` (`apply.py:1050-1055`), and `ends_11` fails on `mine[-1]["status"]` (`state.py:874`).
  - The `approved` row with earlier state `already-correct` is the one that can be written again when the field is cleared.
- The guard conditions (a) to (g) match, including the account and approver checks (`gh.py:661-755`):
  - every earlier row `verified`, `already-correct`, or left-alone with `blocks approved` "no";
  - a whole second by the integer-second difference;
  - both times must be known;
  - the wait is 6 tries of 0.5 s (`apply.py:312-315`, `apply.py:569-581`);
  - approver rule `yes`, owner not the writer, kind on, no open blocker or hard prerequisite, blocker read ok;
  - assignees exactly the owner.
- A guard refusal journals `failed` with the first refusal (`apply.py:510-513`).
- Order before the guard in `_approve`: closed issue, then already approved or unreadable (`drift`), then required row, then plan-marked restricted (`apply.py:407-415`, `apply.py:489-508`).
- The machine columns are folded by `snapshot.cell` (`snapshot.py:57-59`), and `tables.py:37-38` refuses a tab or line break.
- The `detail` column goes through `render.untrusted_title`, cap 300 (`journal.py:39`), and so do the apply log, `restricted-writes.md` and `ready-check.md`.

**Order**
- Item 1, every stale case:
  - no live read;
  - the whole `rulings.tsv` and `map.json` digests (`live.py:349-355`, `live.py:416-428`);
  - the five `plan_stale` cases (`qa.py:62-81`);
  - the live read later than the approval.
  All give `E-ITER-LIVE-STALE`, exit 4.
- Item 2: the dry run reads the issue for each non-off row and the value only for open issues. It writes `apply-dry.md` and nothing else. The missing-plan failure is exit 1, status `failed`, no code, with the message "run plan-writes first".
- Item 3, the check order and the codes and exits:
  - `E-ITER-NOT-APPROVED`, then `E-ITER-APPROVAL-STALE`;
  - the live checks;
  - `E-ITER-REVIEW-CAP` exit 5 (`review.py:399-411`);
  - `E-ITER-WRITER` (`intake.py:62-77`);
  - `E-ITER-KIND-NOT-APPROVED`;
  - `E-ITER-REPO-REFUSED` (`apply.py:948-959`);
  - `E-ITER-PROJECT-FIELD` exit 2 (`intake.py:147-193`);
  - `E-ITER-GH-READ` exit 3 after 3 tries (`gh.py:24`, `gh.py:288-315`).
  - A refusal writes nothing to GitHub, the journal or the apply log. `project_of` runs before the first `log` call (`apply.py:1066-1067`).
- Item 4:
  - Rows the approval dropped or the config switched off are listed in the apply log as "not run" (`apply.py:1072-1073`).
  - Rows run in plan order, with intent, one write and a read-back.
  - A required row that ended `restricted` or `skipped-closed` passes its state on. Any other non-good state, including `intent` or no state, gives `failed`.
  - `apply` exits 1 when a row ends `failed`.
  - A closed issue and an issue approved since planning are checked before the required-row check (`apply.py:404-422`).
- Item 5, ready-check:
  - A story is judged only when its `approved` row last ended `verified` (`readycheck.py:350`).
  - The three "left to a person" reasons are exact: "its approved row is {state}, so this run did not approve it", "the approval line left out approved", and "the plan has no approved row for it" (`readycheck.py:346-357`).
  - `blocked` is the own word and the last check (`readycheck.py:192-193`, `release-pieces.json:70`).
  - The `blocked` story is listed in the same skipped list.
- Item 6: `ends_11` matches (`state.py:858-913`).
  - The newest `apply` that records an approval id is ok.
  - No row is `intent`, `failed` or `drift`.
  - The ready-check is ok and its file is newer than the journal.
  - The plan is not stale.
  - `status --final` does not check it. `closeout.close` and `check_lock` only check the lock (`closeout.py:463-490`).
  - Unfinished work becomes an escalation and outcome `partial` (`closeout.py:222-261`).

**Journal states**
- Timeouts: exit 124 or 125, or a transport error matching the `TIMEOUT` regex. The row is re-read and never repeated (`apply.py:298-301`, `apply.py:872`, `apply.py:887-895`).
- `restricted` comes from the plan flag or a 403 or 404 in the error text, and passes to dependent rows through `INHERIT_REQUIRES`.
- The four named failed-before-call cases match `_build` (`apply.py:761-795`).
- After a call, a row ends `failed` for any error other than 403, 404 or a timeout. It also ends `failed` when the read-back shows the old value.
- The `assignee-add` rules match `_landed` (`apply.py:821-838`). It never ends `drift`, and it fails on a missing answer list or a login absent from the answer.
- `assignee-remove` ends `drift` when the assignees changed in a way the plan did not make (`apply.py:839-843`).
- The `approved` row ends `failed` when the read-back shows the issue not approved, and `drift` for another value.
- Interrupted-row settling matches `resume` (`apply.py:647-681`):
  - a closed issue or a failed read leaves the row open;
  - an unreadable Approved field gives `unknown` and is settled `drift`;
  - the set rule gives `verified` for `assignee-add` and `assignee-remove`;
  - a third value gives `drift`;
  - the plan-time value leaves the row open.

**Counts and exit codes**
- The count rule matches `count_rule` (`apply.py:972-1034`):
  - target selection from the latest of `exclude`, `move` and `include` rulings, with a non-person title (`selection.py:80-89`);
  - the subtractions and the log lines.
- Exit 0 and exit 1 with `E-ITER-WRITE-FAILED` or `E-ITER-WRITE-DRIFT`, including the message counting drifted rows and `FAILED` winning, match `verdict` (`apply.py:1037-1056`).
- `ready-check` exits 1 with `E-ITER-WATCH-NOT-READY` for any skipped story, with the message naming the first story and its word (`iterplan.py:2431-2442`). It exits 0 when the skipped list is empty.
- `restricted-writes.md` has the three named parts for each restricted row, and `approved_run` writes it on every run that gets past the refusals (`apply.py:918-945`, `apply.py:1093`).

**Not built**
- The unregistered verbs are `build handoffs`, `check handoffs`, `publish-prep`, `prepare place` and `prs`. Each exits 2 (`iterplan.py:74-116`, `iterplan.py:320-338`).
- `prepare place` and `prs` have no wave.
- `pull --refresh`, `pairs --new` and the `handoffs` and `refresh` targets of `prepare qa` and `check qa` return not-built, exit 2 (`iterplan.py:672-676`, `iterplan.py:1237-1243`, `iterplan.py:1876-1879`, `iterplan.py:2013-2016`, `qa.py:55-59`, `vocabulary.json:373-376`).

## Not verified

- I did not check the name "publication and messages" for wave 12. Only the verb `publish-prep` and the wave number 12 appear in code.
- "the claim would refuse it" for `blocked` rests on the `readycheck.py` docstring and the `EXPLAIN` text. No code in the files I read runs a claim.
- I did not read `rulings.read_effective` (only its use at `apply.py:989-991`) or the approval-line parser. So I did not check how `without <kind>` becomes the `without` column.
- I did not read `closeout.py` `BOARD_KEYS` and `JOURNAL_COUNT`, `state.hold`, or `state.open_run`. The text makes no claim about the run lock.
- I did not read `keys.py` or `planrecord.py` in detail. Nothing in the text turned on them.
- I did not read the full `E-ITER-LIVE-STALE` and `E-ITER-GH-READ` rows in `error-codes.json` (the tool omitted those lines as too long). The exit codes I used for them came from the code.

Files read, all under `/home/coder/workspaces/worktrees/IronClaude/iteration-plan-build-i2/src/superclaude/skills/sc-iteration-plan-protocol/`:
- `refs/apply.md`
- `scripts/iterplan.py`
- `scripts/lib/apply.py`
- `scripts/lib/journal.py`
- `scripts/lib/readycheck.py`
- `scripts/lib/writeplan.py`
- `scripts/lib/gh.py`
- `scripts/lib/live.py`
- `scripts/lib/qa.py` (lines 1-140)
- `scripts/lib/review.py` (lines 380-411)
- `scripts/lib/intake.py` (lines 55-205)
- `scripts/lib/state.py` (parts)
- `scripts/lib/closeout.py` (parts)
- `scripts/lib/selection.py` (lines 50-99)
- `scripts/lib/snapshot.py` (lines 50-75)
- `scripts/lib/render.py` (lines 40-90)
- `scripts/lib/tables.py` (grep)
- `data/error-codes.json` (grep)
- `data/release-pieces.json` (grep)
- `data/vocabulary.json`
