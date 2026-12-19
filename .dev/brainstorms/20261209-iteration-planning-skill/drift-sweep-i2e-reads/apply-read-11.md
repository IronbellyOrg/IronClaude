sha256 of the file the reader was given: 930ae0a0a2a6d0628772ee8d4ab3433be76af690d5936b2e8b15b5a9d1182ad5
reader prompt: ./artifacts/reader-prompts/apply-read-11.md

I found no place where the text states something the code contradicts. I found one omission in the order of the refusals and four wording points. The numbered text lines are lines of `refs/apply.md`.

## Disagreements (A and O)

**O-1. Order 2 and Order 3 read as if the missing-plan stop and the approval checks come first. Several refusals come earlier.**
- Text, line 17: "Before the dry run and before any check of `apply --approved`, `apply` stops with exit 1, status `failed` and no error code when `apply-plan.tsv` does not exist". Line 18 then lists what `apply --approved` "checks, in order".
- Code, in the order they run:
  - `iterplan.py:393-399` calls `state.open_run` and then `state.hold`. `state.hold` (`state.py:179-192`) raises `E-ITER-RUN-LOCKED` (exit 4) when the run has no lock or another session holds it. It also calls `refuse_if_stopped`, which refuses a stopped run.
  - `iterplan.py:401-402` calls `state.check_overwrite` for `apply-dry.md`, `apply-journal.tsv`, `apply-log.md` and `restricted-writes.md`. It refuses with `E-ITER-OVERWRITE-REFUSED` (exit 4, `state.py:650-659`) only when a worker started one of those files and `--rebuild` is absent.
  - `iterplan.py:2370` calls `ctx.config()`, which raises `E-ITER-RUN-NOT-FOUND` (exit 2) when `config.lock.json` is missing or unreadable (`iterplan.py:190-204`).
  - Only then does `iterplan.py:2372` check that `apply-plan.tsv` exists.
- So a run with no lock still gets exit 4 with a code, not the exit 1 "run plan-writes first" stop. The text names only the checks that follow its own list. It does not say these earlier refusals exist anywhere. The file-overwrite refusal is practically unreachable, because no worker starts those apply files.
- After the Order 3 checks pass, `_facts(ctx)` (`iterplan.py:2391`) can also raise `E-ITER-RUN-NOT-FOUND` if `facts.json` is missing. This is the same kind of omission.

## Notes (N)

- **N-1, line 10, first sentence.** "A row an earlier run journaled `verified` or `already-correct` is never written again." This is absolute. `_approve` (`apply.py:477-499`) gives an `approved` row whose earlier state was `already-correct` no read-only branch, so it can be written again. The text says so itself later in the same bullet ("The one row that can still be written again..."), so the first sentence is only loose.
- **N-2, line 10, list of earlier states.** "any other state (`failed`, `restricted`, `skipped-closed`, `drift` or `left-alone`)" leaves out `intent`. An earlier `intent` that `resume` does not settle is judged like a new row: `prior` is `intent`, which is not in the verified/already-correct test at `apply.py:434-441`. Line 25 covers `intent` separately.
- **N-3, line 12, whitespace folding.** "each run of whitespace folded to one space". `snapshot.cell` (`snapshot.py:57-59`, used as `_v` at `apply.py:318-320`) also strips leading and trailing whitespace, so those runs are removed, not folded.
- **N-4, line 25, "the issue is not on the board".** It is listed as a case that ends `failed` before any call. In `_build` (`apply.py:768-772`) it applies only to `iteration`, `pipeline` and `status` rows. `board-add`, `assignee-*` and `trigger-label` return earlier in `_build` (`apply.py:745-767`). For a `board-add` row, "not on the board" is the normal state.
- **N-5, line 9, "any other value that is not the planned one is `drift`".** For an `assignee-remove` row, `Reader.current` (`apply.py:187-189`) returns only the planned value or the login to remove. It can never return a third value before the write. The `drift` outcome for that kind exists only after the write (`apply.py:843`).

## What I compared and found equal

I read the whole function behind each of these sentences.

**Constraints (lines 7-12)**
- The eight kinds: `EXECUTED` at `apply.py:292-294` has exactly these eight. A plan with a blocked-by kind is refused with `E-ITER-KIND-NOT-APPROVED` (`apply.py:88-94`). The unfiltered `plan_rows` check means `without` does not lift it.
- Line 8: `apply` does not run `live`. The dry run makes no `check_approved` call (`iterplan.py:2381-2389`). `E-ITER-LIVE-STALE` is raised from `live.stale_reason`, `qa.plan_stale` and the `read_at > approval time` test (`apply.py:69-84`). A repeat run changes none of the inputs to these checks.
- Line 9:
  - `decide` (`apply.py:208-216`) and `writeplan.piece` / `make_row` (`writeplan.py:200-217`, `149-190`) give the exact-value rule.
  - `status` has `writable=("", "Backlog")` (`writeplan.py:409`).
  - `assignee-remove` has observed = login (`writeplan.py:284-294`).
  - The only rows that write over a set value are the `move` ruling's `iteration` row (`move_rows`, `writeplan.py:483-522`) and the `assignee-remove` ruling.
- Line 10:
  - The prior-state rules match `apply.py:434-448` and `_approve` at `apply.py:477-499`.
  - The quoted drift detail matches `apply.py:447` ("an earlier run settled this row and the value has changed since").
  - The `approved_here` rule matches `apply.py:693-700` and `702-719`. It uses only the rows this run runs (`approved_ids` is built from `rows`, i.e. `keep`, at `apply.py:356-358`).
  - Any Approved value, `unknown` included, gives `drift` before the piece's own value is compared.
  - The third-and-later repeat trace gives `drift` for the three watcher pieces and the `approved` row, then `E-ITER-WRITE-DRIFT` (`apply.py:1050-1055`) and wave 11 not ended (`state.py:901-902`).
- Line 11, the guard:
  - Every condition in the sentence matches `approved_refusals` (`gh.py:661-755`), including the (b) whole-second rule (`gh.py:695-707`).
  - The wait before the guard matches `_clock_after` (`apply.py:569-581`, 6 tries of 0.5 s).
  - A refusal journals `failed` with `refusals[0]` (`apply.py:509-513`).
  - The pre-guard order closed, drift, required row, restricted matches `_execute` and `_approve`.
- Line 12:
  - The journal `detail` goes through `untrusted_title` at `journal.py:39`.
  - The apply log goes through `untrusted_title` at `apply.py:380`.
  - `apply-dry.md` does the same at `apply.py:257-263`.
  - `restricted-writes.md` does the same at `apply.py:943`.
  - `ready-check.md` does the same at `readycheck.py:383`.
  - The machine columns are folded at `apply.py:368-370`.
  - The approver's line in the apply log goes through `render.fenced`, which calls `untrusted_title` (`render.py:73-81`). It is not GitHub text.

**Order (lines 16-21)**
- Line 16: the stale causes match `live._digest` and `stale_reason` (`live.py:349-355`, `416-428`) and `qa.plan_stale` (`qa.py:62-81`). `rulings.tsv` is hashed whole.
- Line 17: the dry run (`apply.py:231-271`) reads each kept row's issue, then the value for open issues. It writes only `apply-dry.md`. The missing-plan stop matches `iterplan.py:2372-2378`.
- Line 18:
  - The check order matches `apply.py:60-95` followed by `project_of` (`apply.py:948-959`).
  - The codes and exits match: REVIEW-CAP exit 5 (`review.py:406-411`), WRITER exit 4 (`intake.py:62-77`), PROJECT-FIELD exit 2 (`intake.py:153-193`), GH-READ exit 3 (`gh.py:311-315`), REPO-REFUSED exit 4.
  - Nothing is logged before `project_of` (`apply.py:1066-1067`).
- Line 19:
  - The `without` and config-off listing matches `apply.py:1072-1073`.
  - The `requires` order and states match `apply.py:384-393`.
  - The two checks before it match `_execute` (`apply.py:404-422`).
- Line 20:
  - Every `ready-check` sentence matches `readycheck.check` (`readycheck.py:321-387`): the `judge` order with `blocked` last (`readycheck.py:146-194`), and the exact reason strings.
  - `OWN_WORD` is `blocked` in `release-pieces.json`.
  - `EXPLAIN` has all nine watcher words plus the own word.
- Line 21: the end rule matches `state.ends_11` (`state.py:858-913`), including the mtime test being strictly newer and the journal-must-exist rule. A dry run records no `approval` in `extra` (`iterplan.py:2383-2389`). `status --final` does not call `ends_11`; it reports `partial` through `closeout.escalations` and `outcome_of` (`closeout.py:222-261`).

**Journal states (line 25)**
- The seven states and the `intent` meaning match `journal.py:1-6`.
- The timeout regex and exit codes 124 and 125 match `apply.py:298-301` and `872`. A 403 or 404 gives `restricted` (`REFUSED`, `apply.py:297`).
- The four pre-call failures match `_build` (`apply.py:762-763`, `768-794`) and the wrapper refusal path (`execute`, `apply.py:395-402`).
- The `_landed` outcomes match `apply.py:800-851` for both assignee kinds and the single-value kinds, and `_approve` at `apply.py:540-558`.
- `resume` matches `apply.py:647-681`, including the `approved` row reading as `unknown` and settling `drift`.

**Counts and exit codes (lines 29-31)**
- Line 29: the count rule matches `count_rule` (`apply.py:972-1034`) and `selection.iteration_moves` (`selection.py:80-89`).
- Line 30: `verdict` (`apply.py:1037-1056`) gives exit 0, `E-ITER-WRITE-FAILED` (wins when both hold) and `E-ITER-WRITE-DRIFT`. It reads the last journal state of every action. `ready-check` gives `E-ITER-WATCH-NOT-READY` with the message at `iterplan.py:2431-2442`.
- Line 31:
  - The two uncaught board reads are `reader.board()` (`apply.py:1079`) and `reader.board(fresh=True)` (`apply.py:998`).
  - The cut-off item raises `SnapshotError` `E-ITER-GH-READ` with exit 3 (`snapshot.py:185-192`), which `_apply` does not catch.
  - `write_restricted` runs after `count_rule` (`apply.py:1092-1093`).
  - A row's own board read is caught (`apply.py:395-402`).

**Not built (line 35)**
- The unbuilt waves are 8 and 12 (`vocabulary.json` `unbuilt_waves`).
- `NOT_BUILT_WAVE` (`iterplan.py:110-116`) matches the text. `prepare place` and `prs` have wave `None` and exit 2 (`iterplan.py:320-338`).
- `pull --refresh` exits 2 (`iterplan.py:673-676`). `pairs --new` exits 2 and names wave R (`iterplan.py:1237-1243`).
- `prepare qa` and `check qa` refuse the `handoffs` and `refresh` targets (`vocabulary.json` `review_targets_unbuilt`, `qa.py:55-59`).
- Exactly five verbs of `ALL_VERBS` are unregistered, so every other verb is built.

## Not read, or not verified

- I did not read `keys.py`, `planrecord.py` or `brief.py` in full. `keys.py` was reached only through `parse_key` calls, and `planrecord.py` has no sentence tied to it in this text.
- I read `rulings.py` only at `read_effective` and `latest`. I did not check how `effective` resolves superseded rulings, which the "latest of its `exclude`, `move` and `include`" wording relies on.
- I did not verify `state.plan_hash` or `state.next_wave`. I took `next_wave` as returning wave 11 when it has not ended, which the `status --final` sentence relies on.
- I did not read `review.loop_state` or `blocking_rows` beyond the docstring. The "blocking review row" wording was checked only against `refuse_while_blocking`.
- I did not read `config.py` beyond the `writes` validation. Booleans are enforced, so `v is False` in `ends_11` and the falsy test in `filtered` agree.
- ITERPLAN lines and `record.md` carry error messages that include `gh` stderr and do not go through `untrusted_title`. Line 12 names only five files, so I did not count this as a disagreement.
