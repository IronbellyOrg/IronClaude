sha256 of the file the reader was given: ff04b9737cdd92a90127a40848b63c0a7a911d8e1874b28031fa96a727ae946a
reader prompt: ./artifacts/reader-prompts/apply-read-13.md

# Read of `refs/apply.md` against the apply code

I found three disagreements (A or O) and five wording notes (N). Everything else I checked matched. All paths below sit under `/home/coder/workspaces/worktrees/IronClaude/iteration-plan-build-i2/src/superclaude/`. The skill base is `skills/sc-iteration-plan-protocol/`, shortened to `<skill>/` here. I read the text as of today's files.

## Disagreements (A and O)

**1. A, COMPLETE-CLAIMING. Step 3, "no unresolved blocking review row (`E-ITER-REVIEW-CAP`, exit 5)".**
- The refusal does not look at whether a row is "blocking". It is decided by the row's category and status.
- Evidence:
  - `<skill>/scripts/lib/review.py:399-411` (`refuse_while_blocking`) calls `blocking_rows` (390-396), which reads `loop_state(...)["blocking"]` (305-309).
  - A row counts when `is_strict(strictest(...))` is true and its status is not `resolved`.
  - `is_strict` (267-268) is true for every category except `other`. The strict categories are `safety`, `data-loss`, `missing-requirement` and `unreadable` (review.py:19-30).
  - Status `deferred`, `open` and `regressed` all count as unresolved.
  - `TARGETS` is `("links", "plan")` (34), so both review loops are checked, not only the plan loop.
- The ledger's own `blocking` flag (`src/superclaude/cli/review/ledger.py:207, 217`) is never consulted.
- So a blocking row in category `other` (a Decision row) does not refuse `apply`. A row with a strict category and `blocking` false does refuse.
- A reader following the text would predict the opposite for both cases.

**2. O, COMPLETE-CLAIMING. Step 2, "After the flags, `apply` opens the run like every verb and refuses: ..." and "a `config.lock.json` that is missing or unreadable (`E-ITER-RUN-NOT-FOUND`, exit 2)".**
- The list leaves out `E-ITER-CONFIG-INVALID` (exit 2) for a `config.lock.json` that parses but no longer passes the config rules.
- Evidence:
  - `<skill>/scripts/iterplan.py:199-204` catches only `ValueError` from `config.validate`.
  - `ConfigError` (`<skill>/scripts/lib/config.py:90-98`, `exit_code = 2`) is not a `ValueError`.
  - It passes through `KNOWN_ERRORS` (iterplan.py:61-71, 406) and prints `E-ITER-CONFIG-INVALID`.
  - `<skill>/data/error-codes.json:32-37` also lists this case.
- This check runs before the `apply-plan.tsv` check (iterplan.py:2370-2372), so it sits inside the ordering the text describes.

**3. A. Constraints, bullet "A row an earlier run journaled `verified` or...": "Besides the checks every row meets (a closed issue, the required rows, an issue approved since planning)".**
- Not every row meets the "approved since planning" check.
- Evidence: `<skill>/scripts/lib/apply.py:702-719` (`approved_since_planning`) returns "" at 706-707 unless the kind is in `WATCHER_PIECES` (287-291: `trigger-label`, `pipeline`, `status`).
- The `approved` row has its own earlier check (`_approve`, apply.py:489-499).
- `board-add`, `iteration`, `assignee-remove` and `assignee-add` rows never meet this check.
- Step 4 states the scope correctly ("for a watcher piece and for the `approved` row"). The constraint bullet contradicts it.

## Notes (N)

- **Step 1, "`apply-plan.tsv` unchanged since that read".**
  - Taken literally this is not what the code tests, and it clashes with the order the text gives.
  - `qa.plan_stale` (`<skill>/scripts/lib/qa.py:62-81`) compares the file with what the last ok `plan-writes` wrote, and `plan-writes` rewrites the file after the live read.
  - The next sentence of the text states the real condition.
- **Constraints, bullet "A row an earlier run journaled `verified` or...": the first sentence says an earlier `verified` or `already-correct` row is "never written again".**
  - The last sentence of the same bullet gives the exception for the `approved` row that was `already-correct` (apply.py:477-486, 509-545).
  - The text is consistent with itself, but the first sentence is broader than the code.
- **Journal states, "A last row of `intent` is an interrupted write: the next run reads the issue and its value".**
  - `resume` runs only over the rows this run runs (apply.py:647-651, 1081).
  - A row whose kind was dropped stays `intent`, and the verdict counts it as failed (apply.py:1040).
  - The exit-code section states this correctly.
- **Journal states, "(for `assignee-add` the read-back alone then counts)".**
  - This holds only when the call's answer has no assignee list (apply.py:822-829).
  - A timeout-worded error that still came with a list is checked against that list.
- **Constraints, "keep their text with each run of whitespace folded to one space".**
  - `snapshot.cell` (`<skill>/scripts/lib/snapshot.py:57-59`) also trims both ends. No condition changes.

## What held (compared and equal)

- **Eight kinds.** `EXECUTED` is the eight kinds named. A plan with `blocked-by` or `blocked-by-remove` is refused with `E-ITER-KIND-NOT-APPROVED`, exit 4, whatever `without` says (apply.py:88-94).
- **Step 3 order.** The order in `check_approved` is: approval row, plan hash, live/plan stale, newest live read later than the approval, review, writer, blocked-by kinds. Facts load (`_facts`) comes before the Project check (iterplan.py:2391). The Project errors and exit codes match: `E-ITER-PROJECT-FIELD` exit 2, `E-ITER-GH-READ` exit 3 with `TRIES = 3`, `E-ITER-REPO-REFUSED` exit 4. A refusal writes nothing to GitHub, the journal or the apply log.
- **Step 1 stale causes.** The causes match `live.stale_reason` (live.py:416-428) and `qa.plan_stale`. The map and rulings digests use the whole `rulings.tsv`. A repeat run needs no new `live`.
- **Step 2.** The dry run's reads, `apply-dry.md` and the no-writes rule match. A missing `apply-plan.tsv` gives exit 1, status `failed` and no code (iterplan.py:2372-2378). Flag errors give `E-ITER-USAGE`. The run-opening refusals match, and the four overwrite-guarded files match the `register` call (iterplan.py:2450-2461).
- **Decision rule.** `decide`, the write-only-over-the-plan-time-value rule, and the Status `Backlog` and `assignee-remove` login exceptions match the code and `writeplan.py`. The `move` ruling is the other exception.
- **Repeat runs.** The rules for earlier-run states match the code: the drift detail for the plan-time value, the watcher-piece exception, and the "approved row among the rows this run runs" condition. The third-run drift, exit 1 `E-ITER-WRITE-DRIFT`, and the `approved`/`already-correct` re-write all match.
- **Guard.** Every guard condition listed in the `approved` bullet matches `approved_refusals` (gh.py:661-755) and `set_approved`. That covers the first-refusal journaling, the closed, required-row and `restricted` handling before the guard, and the wait for the next whole second (6 tries of 0.5 s). Only `set_approved` may write `approved` (gh.py:557-564).
- **Untrusted text.** The `untrusted_title` routing for the apply log, `apply-dry.md`, the journal `detail`, `restricted-writes.md` and `ready-check.md` holds. The journal machine columns are folded by `_v` / `snapshot.cell`, and `tables._cell` refuses tabs and line breaks.
- **Step 4.** Rows run in plan order, and required rows are looked at in plan order, with the first one that did not end well deciding. `INHERIT_REQUIRES` is `restricted` and `skipped-closed`, and a never-run, `intent` or other state gives `failed`. The two checks before required rows match, including the `unknown` detail text and the verified-`approved` exception.
- **Step 5.** `ready-check` is read-only. The skip words are the watcher's, and `blocked` is the last check. Only a `verified` `approved` row is judged. The reason strings match exactly: "its approved row is already-correct, so this run did not approve it", "the approval line left out approved", "the plan has no approved row for it". The `plan-writes` reasons are used when present.
- **Step 6.** All of `ends_11` (state.py:858-913) matches: the approval for the current plan hash, the newest `apply` receipt with an approval id being `ok`, journal states, `ready-check` `ok`, the file being strictly newer than the journal, and the write plan not stale. `status --final` does not require it and reports unfinished work as an escalation with outcome `partial` (closeout.py:222-261).
- **Journal states.** The state list equals the schema (`tsv-schemas.json:627-636`, with `intent` as the interim). The 403/404 and timeout rules match `REFUSED` and `TIMEOUT`, which cover all twelve phrases, with exits 124 and 125 as timeouts (gh.py:81, 616). The four pre-call `failed` cases match `_build`. The wrapper-refusal behaviour (`execute`'s `GhError` catch) matches, as do the after-call outcomes, the assignee-set rules and the `resume` rules.
- **Count rule.** Target selection (`selection.iteration_moves`, `rulings.read_effective`) and the five subtractions match `count_rule`, including that each is listed in the log.
- **Exit codes.** Exit 0 and exit 1 (`WRITE-FAILED` wins over `WRITE-DRIFT`, the message counts drifted rows, last journal state of every action) match `verdict`. `ready-check` exit 1 with `E-ITER-WATCH-NOT-READY` and its message form match (iterplan.py:2431-2442).
- **Restricted writes.** `restricted-writes.md` content, the two outside-row board reads, exit 3 with `E-ITER-GH-READ` for a failed read or a page spill (`SnapshotError`, exit 3, snapshot.py:185-192), and the count-rule-after-rows order match. A per-row board read failure is caught and the row ends `failed`.
- **Not built.** The unbuilt list matches `NOT_BUILT_WAVE`, `pull --refresh`, `pairs --new`, and `review_targets_unbuilt` (`handoffs`, `refresh`). Each exits 2.

## Not verified or not read

- **Watcher parity.** I did not check that `readycheck.judge` reproduces the real watcher's checks. I read only that its skip words come from `release-pieces.json` and that `blocked` is last.
- **Real GitHub behaviour.** This covers wording such as "403 or 404" refusals and the `Date` header. I read only how the code reacts.
- **`keys.py` and `planrecord.py`.** No sentence in the text ties to them, so I did not read them in detail.
- **`ready-check` run opening.** `ready-check` also holds the lock and is overwrite-guarded for `ready-check.md` (iterplan.py:2448). The text makes no claim about it, so I did not report it.
- **Dry-run read failures.** A failed read in the dry run exits 3 through the main handler. The text is silent on it, so I did not report it.
- **Outside the code list.** I opened `qa.py`, `review.py`, `intake.py`, `selection.py`, `snapshot.py`, `closeout.py`, `render.py`, `config.py` and `tsv-schemas.json` only for the specific functions the text names. I did not open `.dev/`, `tests/` or any design document.
