sha256 of the file the reader was given: aed16f51ad88a1f13b964fe4e514fb4710ed7e6067f67911258e0a00d4d4b0d1
reader prompt: ./artifacts/reader-prompts/apply-read-9.md

I found two disagreements and four wording notes. The text is otherwise accurate.

## Disagreements (A and O)

**1. O (and partly A), the `assignee-add` sentence in "Journal states" (`refs/apply.md` line 25).** The words are: "An `assignee-add` row ends `failed` when ... whoever else is; it never ends `drift`."
- The sentence sits in the paragraph about what happens after a call, and it is unqualified. Two code paths do end an `assignee-add` row as `drift`.
  - Before any write, `Reader.current` returns the joined login list when someone other than the owner is now assigned (`apply.py:190-196`). `decide` sees neither the planned value nor the plan-time value (the empty string) and returns `drift` (`apply.py:208-216`). `_execute` journals it as `drift` (`apply.py:459-466`).
  - When an interrupted write is settled by `resume`, a third value gives `drift` (`apply.py:671-678`). The text's own later sentence in the same paragraph says "a third value as `drift`".
- Only the post-call judge `_landed` never returns `drift` for `assignee-add` (`apply.py:821-838`).
- COMPLETE-CLAIMING: it reads as the whole rule. A reader who sees an `assignee-add` row journaled `drift` would think something is broken.

**2. O, the exit-code rules (lines 19 and 30, set against line 21).**
- The text says "Exit 0: every row ended well", "Exit 1: `E-ITER-WRITE-FAILED` (a failed or unsettled row ...) or `E-ITER-WRITE-DRIFT` (only drift ...)", and "`apply` exits 1 when a row ends `failed`".
- `verdict` reads `journal.last_states(run)` for the whole journal (`apply.py:1039-1056`). It does not limit itself to the rows this run ran or to the current plan.
- A row that an earlier run journaled `failed`, `drift` or `intent` still makes `apply` exit 1, even when this run's approval dropped its kind or the config switched it off. The approval line cannot clear it.
- Wave 11 end treats that same row differently. `ends_11` drops rows of dropped or switched-off kinds before it looks for `failed`, `drift` or `intent` (`state.py:895-902`). So a wave can count as ended while `apply` exits 1.
- COMPLETE-CLAIMING. Line 21 states the wave-end set, and lines 19 and 30 give no such limit for the exit code.

## Notes (N, wording only)

1. **Line 10.** The quoted detail is "an earlier run settled this row and the value has changed since". The code's detail continues "; it is not written again" (`apply.py:447`). The quote is a true prefix.
2. **Line 12.** The text names "the observed and desired values" as the machine columns. The journal has three: `observed before`, `desired` and `observed after`, all through `_v` (`apply.py:368-370`). `snapshot.cell` also strips leading and trailing whitespace (`snapshot.py:57-59`), which "each run folded to one space" does not say.
3. **Line 25.** "Each row ends in one state" lists seven states and leaves out `intent`. `intent` is described a few sentences later.
4. **Line 18.** The failed-account-read clause (`E-ITER-GH-READ`) is attached to the Project comparison step. The account read actually happens earlier, at the writer step (`apply.py:86`, before the blocked-by check at `apply.py:87-94`). The parenthetical's "before that comparison" is still true.

## What I compared and found equal

- **Line 7:** the eight kinds (`EXECUTED`, `apply.py:292-294`), the blocked-by refusal (`apply.py:88-94`), and the writes going only through `Gh.write`.
- **Line 8:**
  - The staleness refusal (`apply.py:69-84`), `live.stale_reason` (`live.py:416-428`), and the dry run making no such check (`iterplan.py:2381-2389`).
  - The per-row fresh issue read (`apply.py:405`).
  - A repeat needing no new `live`.
- **Line 9:**
  - `decide` (`apply.py:208-216`).
  - The three exceptions to "not set" (Status `Backlog`, a `move` ruling's `iteration` row, an `assignee-remove` ruling), from `writeplan.py:409`, `:483-522` and `:282-300`.
- **Line 10:**
  - The prior `verified` or `already-correct` row giving `already-correct` or `drift` (`apply.py:432-447`).
  - The `approved` row read again (`apply.py:477-488`).
  - `approved_here` and its three conditions (`apply.py:693-700`, `:356-358`).
  - Drift for a watcher piece whenever Approved holds any value when `approved_here` is false (`apply.py:702-719`).
  - The third-run result: all four rows `drift`, exit 1 with `E-ITER-WRITE-DRIFT`, and `ends_11` false.
  - The `approved` row with prior `already-correct` having no read-only branch (`apply.py:489-516`).
- **Line 11:**
  - Every guard condition in `approved_refusals` (`gh.py:661-755`): account, writer is approver, approval current and not dropping `approved`, (a) to (g), the first refusal named.
  - The pre-guard order in `_approve`: closed issue, prior verified, already approved or unreadable gives `drift`, required-row state, restricted.
  - The `_clock_after` wait (`apply.py:569-581`).
  - Only `set_approved` may make the write (`gh.py:556-564`).
- **Line 12:** `untrusted_title` and `fenced` use at `apply.py:377-381`, `:258-260`, `:943`, `journal.py:39`, and `readycheck.py:383`.
- **Line 16:** `stale_reason` and `plan_stale` (`qa.py:62-81`), the whole-file hash of `rulings.tsv` (`live.py:349-355`), the newest read being later than the approval (`apply.py:79`), and exit 4.
- **Line 17:** the missing `apply-plan.tsv` stop (exit 1, `failed`, no code, `iterplan.py:2372-2378`) and the dry run's scope (`apply.py:231-271`).
- **Line 18:**
  - The check order in `check_approved`: approval row, plan hash, live, review, writer, blocked-by, then `project_of`.
  - `E-ITER-PROJECT-FIELD` exit 2 (`intake.py:152-154`, `:186-192`) and `E-ITER-GH-READ` exit 3.
  - Nothing is journaled or logged before `project_of` and the first `log`.
- **Line 19:**
  - Plan order, and `requires` looked at in listed order.
  - `GOOD_REQUIRES` and `INHERIT_REQUIRES`, and `failed` with "(not run)" or "(state)".
  - Journal-wide last states.
  - The two checks that come first.
  - The exit 1 when a row ends `failed`.
- **Line 20:** `judge` order and the skip words, with `blocked` as the last check (`readycheck.py:146-194`, `own_skip_word` = `blocked`).
  - The three left-to-a-person reasons (`readycheck.py:345-357`, `:301-318`).
  - `E-ITER-WATCH-NOT-READY` and its message (`iterplan.py:2431-2442`).
- **Line 21:** `ends_11` (`state.py:858-913`) matches every item in the list.
- **Line 25:**
  - `TIMEOUT` regex, `REFUSED`, and rc 124 and 125.
  - The four before-call `failed` cases (`apply.py:762-795`).
  - A gh-wrapper refusal ending `failed` (`apply.py:398-402`, `gh.py`).
  - `_landed` for the value kinds and for `assignee-remove`.
  - The `approved` post-call outcomes (`apply.py:540-558`).
  - `resume` (`apply.py:647-681`), including `unknown` as a third value that settles to `drift`.
- **Line 29:**
  - `count_rule` (`apply.py:972-1034`).
  - The `move` target through `selection.iteration_moves` (`selection.py:80-89`).
  - Each subtraction listed in `apply-log.md`.
  - A story left out that is at its target not being flagged.
- **Line 30:** `E-ITER-WRITE-FAILED` winning over drift, and its message counting the drifted rows (`apply.py:1042-1049`).
- **Line 31:**
  - Where `restricted-writes.md` is written (`apply.py:1092-1093`), and the two uncaught board reads.
  - `E-ITER-GH-READ` exit 3 for the cut-off item (`snapshot.py:187-192`).
  - The in-row board re-read being caught (`apply.py:148-151`, `:395-402`).
- **Line 35:** `NOT_BUILT_WAVE` and `not_built` (`iterplan.py:110-116`, `:320-338`), `pull --refresh` and `pairs --new`, and `review_targets_unbuilt` of `handoffs` and `refresh` (`vocabulary.json:373-376`).

## Not verified, or only partly

- Line 21, "`status --final` ... reports anything unfinished as an escalation with outcome `partial`". I read only `closeout.escalations` and `outcome_of` (`closeout.py:222-261`), which agree. I did not trace the `status --final` path through `iterplan.py` into `closeout.write_items` or `unbuilt_waves`.
- Line 30, "closed and restricted rows are escalations, not failures". I saw a related `closeout.py` line (215) but not `write_items` in full.
- I did not read `tables.py`, `keys.py`, `rulings.py` or `planrecord.py` in full, because no sentence in the text rests on them beyond the calls already checked.
- `codegraph_search` returned names of tests under `tests/` for `ends_11`. I opened no test file, and I opened nothing under `.dev/`.
