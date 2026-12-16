sha256 of the file the reader was given: 7ecbba1a51e97bf0a4ff5eeebc759380d7b04fc127da907108aecbb5538717aa
reader prompt: ./artifacts/reader-prompts/apply-read-12.md

**Reader's report on `refs/apply.md`: two real disagreements, five wording notes**

I read every sentence of the text against the code. I found one A and one O, both low in impact, and five N notes.

## Disagreements (A and O)

**A-1. Line 10 ("so one whose value is still the plan-time one is written")**
- The text says a row an earlier run left in `failed`, `restricted`, `skipped-closed`, `drift` or `left-alone` is judged again like a new row, so one still at the plan-time value is written.
- That is wrong for two kinds of row:
  - A `left-alone` row is never written. `decide` returns `left-alone` whenever `blocks approved` is non-empty, before it compares any value (`apply.py:208-210`, called at `apply.py:424-431`). The text's own "Journal states" paragraph says the same.
  - A row the plan marks `restricted == yes` is never written. `_write` ends it `restricted` with no call (`apply.py:855-861`).
- A reader who takes the sentence at face value would expect a write for a prior `left-alone` row. The code does not do that.
- Grade: Medium. Nothing named rests on it.

**O-1. Line 17, the shared run opening, is COMPLETE-CLAIMING**
- The text lists what `apply` refuses before step 3. The list reads as complete, but it leaves out the usage refusal.
- `--run` missing, or an unparsable flag, gives `E-ITER-USAGE` exit 2 (`iterplan.py:391-392` and `iterplan.py:404-405`). That check runs before the run is opened.
- Grade: Medium or Note. No acceptance check depends on it.

## Notes (N)

- **N-1, line 12.** "each run of whitespace folded to one space" is also stripped at both ends (`snapshot.py:59`, `re.sub(r"\s+", " ", ...).strip()`). The text does not mention the strip.
- **N-2, line 10.** The quoted detail "an earlier run settled this row and the value has changed since" is only the start of the code's string (`apply.py:447`). The code continues "; it is not written again".
- **N-3, line 11 ("every earlier row of the story").** The guard checks every other row of the story in the whole plan, not only earlier ones (`apply.py:615-623`, `gh.py:683-694`). The set is the same, because `approved` is order 8, the last (`writeplan.py:36`).
- **N-4, line 21.** The code also requires the apply receipt to be wave 11 (`state.py:872`). A refusal or error receipt never carries a wave or an approval id, so the result is the same.
- **N-5, line 25 ("`i/o timeout`").** The list names it separately, but the generic pattern `time[sd]? ?out` already matches it (`apply.py:298-301`). No effect.

## What held (compared and equal)

**Constraints**
- **Line 7.**
  - The eight executed kinds and their set are the same (`apply.py:284-294`).
  - The two blocked-by kinds are refused with `E-ITER-KIND-NOT-APPROVED`, whatever `without` says (`apply.py:35`, `apply.py:87-94`).
- **Line 8.**
  - `live.stale_reason` or `qa.plan_stale`, then newest live read later than the approval, gives `E-ITER-LIVE-STALE` exit 4 (`apply.py:69-84`).
  - The dry run makes no such check (`iterplan.py:2381-2389`).
  - Each row's issue is read fresh before its write (`apply.py:405`, `apply.py:423`).
  - A repeat needs no new `live`: nothing `apply` writes feeds the digest or the plan receipt.
- **Line 9.**
  - The `decide` rules match: `already-correct`, `write`, or `drift` (`apply.py:208-216`).
  - The Status values `""` and `Backlog` and the move and `assignee-remove` exceptions match (`writeplan.py:149-217`, `writeplan.py:399-410`, `writeplan.py:483-522`).
- **Line 10.**
  - The prior-`verified` / `already-correct` rule matches: read again, `already-correct` at the planned value, `drift` at any other value, never written (`apply.py:441-448`).
  - The `approved` row read-again matches (`apply.py:477-488`).
  - The watcher-piece exception matches. It applies only while the `approved` row is in the kept rows and journaled `verified`, and it reads and never writes (`apply.py:356-358`, `apply.py:693-719`, `apply.py:449-458`).
  - When that exception is off, the row is `drift` for any Approved value (`apply.py:710-719`).
  - The third-run walk-through is right. An `already-correct` `approved` row is not `verified`, so the pieces and the `approved` row are `drift`. The exit is `E-ITER-WRITE-DRIFT`, and wave 11 does not end (`apply.py:489-499`, `state.py:901`).
  - The `approved` row with prior `already-correct` and a cleared field reaches the guarded write (`apply.py:477-514`).
- **Line 11.**
  - The guard conditions all match (`gh.py:661-755`):
    - writer role and approval current, with `approved` not dropped
    - (a) required rows verified or non-blocking left-alone
    - (b) the whole-second rule
    - (c) not already approved and readable
    - (d) approver rule `yes` and owner not the writer
    - (e) the `approved` kind on
    - (f) no open blocker or hard prerequisite, and the blocker read worked
    - (g) assignees exactly the owner
  - The wait is 6 tries (`apply.py:312-315`, `apply.py:569-581`).
  - The first refusal is journaled `failed` (`apply.py:509-513`).
  - Only `set_approved` may write (`gh.py:556-564`).
  - The pre-guard ordering matches: closed, prior verified, drift on a set or unknown value, required row, restricted (`apply.py:407-417`, `apply.py:473-508`).
- **Line 12.**
  - Each file named routes GitHub text through `render.untrusted_title`:
    - journal detail: `journal.py:39`
    - apply log: `apply.py:377-381`
    - dry run: `apply.py:258-261`
    - `restricted-writes.md`: `apply.py:943`
    - `ready-check.md`: `readycheck.py:383`
  - The `approved_run` log header uses `render.fenced` for the approver's own typed line, which is not GitHub text.
  - The machine columns pass through `_v`.

**Order**
- **Line 16.**
  - The no-live-read case, the digest of the whole `map.json` and `rulings.tsv`, and the four `plan_stale` branches all match (`live.py:349-355`, `live.py:416-428`, `qa.py:62-81`).
- **Line 17.**
  - The order of refusals and their codes and exits match: open run, lock, stopped, worker-started overwrite, config, then the missing `apply-plan.tsv` giving exit 1 `failed` with no code (`state.py:109-192`, `state.py:650-658`, `iterplan.py:2372-2378`).
  - The four files in `writes` match.
  - `_facts` raises `E-ITER-RUN-NOT-FOUND` exit 2, placed after `check_approved` and before `project_of` (`iterplan.py:2390-2391`, `iterplan.py:647-653`).
  - The dry run reads each row's issue and, for open issues, its value, and writes nothing to GitHub or the journal (`apply.py:231-271`).
- **Line 18.**
  - The check order matches, with `E-ITER-REVIEW-CAP` exit 5 (`apply.py:60-95`, `review.py:399-411`).
  - `E-ITER-PROJECT-FIELD` exit 2 comes before the Project comparison, and `E-ITER-GH-READ` exit 3 uses `TRIES` (`intake.py:147-193`, `apply.py:948-959`, `gh.py:24`, `gh.py:311-315`).
  - A refusal writes no log or journal.
- **Line 19.**
  - The log-and-skip handling of dropped and switched-off rows matches (`apply.py:1072-1073`).
  - The required-row state inheritance matches: `restricted` and `skipped-closed` inherit, anything else gives `failed`, and journal states from earlier runs count (`apply.py:384-393`, `apply.py:295-296`).
  - The two checks before it match, including the exact "the approval cannot be read, so the issue counts as approved" detail (`apply.py:404-422`, `apply.py:702-719`).
- **Line 20.**
  - Judged only when `verified`.
  - The `already-correct` reason string, "the approval line left out approved", the `plan-writes` reasons and the fallback match (`readycheck.py:344-363`).
  - `blocked` is the last check and `OWN_WORD` is `blocked` (`readycheck.py:192-193`, `release-pieces.json:70`).
- **Line 21.**
  - Every wave 11 end condition matches (`state.py:858-913`), including the strictly-newer test on `ready-check.md`.
  - `status --final` closes the run and does not require the wave to have ended; unfinished items become escalations with outcome `partial` (`iterplan.py:2526-2548`, `closeout.py:222-261`).

**Journal states**
- **Line 25.**
  - The seven states match.
  - The timeout test (exit 124 or 125 plus the regex) is the same.
  - The four pre-call `failed` cases match (`apply.py:761-795`).
  - A wrapper refusal ends the row `failed` with the code in the detail (`apply.py:398-402`).
  - The post-call rules match, including `failed` for the read-back still at the old value, and `drift` for a third value (`apply.py:844-851`).
  - The `assignee-add` and `assignee-remove` rules match (`apply.py:815-843`).
  - `resume` matches: closed or unreadable leaves the row open, `unknown` gives `drift`, the planned value gives `verified`, and the plan-time value leaves it open (`apply.py:647-681`).

**Counts and exit codes**
- **Line 29.** The count rule matches:
  - the target comes from `selection.iteration_moves` (`selection.py:80-89`)
  - every subtraction matches
  - each subtraction is logged (`apply.py:972-1034`)
- **Line 30.** The exit-code rules match:
  - `verdict` takes the last state of every journaled action (`apply.py:1037-1056`)
  - `E-ITER-WATCH-NOT-READY` is exit 1, names the first skipped story and its word, and a story left to a person never fails (`iterplan.py:2431-2445`)
- **Line 31.**
  - The two whole-board reads, the uncaught exit 3, and the board read inside a row being caught all match (`apply.py:1078-1093`, `apply.py:145-153`, `snapshot.py:104-122`, `snapshot.py:184-192`).
  - `write_restricted` runs after the count rule (`apply.py:1092-1093`).

**Not built**
- **Line 35.**
  - The unbuilt verbs and flags match: `prepare place` and `prs` with no wave, wave 8, wave 12, `pull --refresh` exit 2, `pairs --new`, and the `handoffs` and `refresh` targets of `prepare qa` and `check qa` (`iterplan.py:109-116`, `iterplan.py:320-338`, `iterplan.py:669-676`, `iterplan.py:1237-1244`, `iterplan.py:1876-1880`, `iterplan.py:2013-2017`).
  - The error codes and exits cited by the text agree with `data/error-codes.json`.

## Not verified

I did not read these:
- `cli/review/ledger.py`. I did not check what makes a review row "blocking". The text names no category, so no sentence depends on it.
- `keys.py`, `rulings.py`, `tables.py` and `planrecord.py`, beyond the functions named above.
- Whether `cfg["writes"]` values are always booleans. `apply.filtered` treats a falsy value as off, but `state.ends_11` treats only `False` as off (`state.py:893`). Any difference would affect the wave-end sentence on line 21 only for a non-boolean config value, which I did not check.
- The wording of `state.UNBUILT_LINE`. I did not match the phrase "publication and messages" for wave 12 to anything in the code.

Files read (all under `/home/coder/workspaces/worktrees/IronClaude/iteration-plan-build-i2/src/superclaude/skills/sc-iteration-plan-protocol/`): `refs/apply.md`, `scripts/lib/apply.py`, `journal.py`, `readycheck.py`, `writeplan.py`, `gh.py`, `live.py` (parts), `state.py` (parts), `qa.py` (parts), `snapshot.py` (parts), `intake.py` (parts), `review.py` (parts), `selection.py` (parts), `closeout.py` (parts), `scripts/iterplan.py` (parts), `data/error-codes.json` (matched entries), `data/release-pieces.json`, `data/vocabulary.json` (matched entries).
