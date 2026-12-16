sha256 of the file the reader was given: 2af400f4e235a15c190ea539f21b1145367919e0731a4942d5fe560d8049f6e3 (SKILL.md); c06c5ee31690ad9cf7a573e83ae9b1a0080b94adf603840cc61878122e3e82c3 (data/error-codes.json)
reader prompt: ./artifacts/reader-prompts/skill-A-read-9.md

**Disagreements (A and O): none verified.** I found no sentence in the 19 rows, or in the matching `error-codes.json` entries, that states a condition the code lacks, omits a condition the code enforces, or misstates a value, count, exit code, wave or code name.

**Notes (N, wording only)**

1. `E-ITER-RUN-NOT-FOUND`, "no readable `config.lock.json`".
   - `Ctx.config` (`iterplan.py:190-204`) turns only a `ValueError` (bad JSON or bad UTF-8) into this code. An `OSError` on the read is not caught.
   - `worker --end-check` "makes none of these checks", but it still calls `_config_path` → `_facts` (`iterplan.py:833-852`, `647-653`). That raises this code when `facts.json` is missing, which the row's own `facts.json` clause covers.
2. `E-ITER-REPO-REFUSED`, "any argument that holds `orca`". The code lowercases the space-joined arguments before searching (`gh.py:122`, `407`), so the match is case-insensitive.
3. `E-ITER-REPO-REFUSED`, "at wave 11 when the configured Project is not the one intake recorded". `project_of` (`apply.py:952`) also refuses when intake recorded no Project id at all.
4. `E-ITER-NO-REVIEW-ENGINE`. The code (`intake.py:287-321`) also fails when `superclaude review --help` exits non-zero. It checks that `merge`, `ledger` and `fixcheck` appear in that help text; it does not run them. The row's wording is looser than this.
5. `E-ITER-GH-AUTH`. The text "(no token scope is checked)" matches `Gh.auth_status` (`gh.py:353-358`). The code's own message at `intake.py:57` says "or lacks a scope this skill needs". That is a defect in the message, not in the text.
6. `E-ITER-RUN-LOCKED`. The row does not name `create_lock`'s "the run already has a lock" (`state.py:169`). Only `create_run` reaches it, right after a fresh `mkdir`. The `take_over` "no lock to take over" (`state.py:198`) falls under "the run has no lock".
7. `E-ITER-REPO-UNREADABLE`. Any `GhError` from the `repos/<repo>` read becomes this code (`intake.py:89-94`), including a wrapper refusal. "Cannot be read" covers it.

**What I compared and found equal**

- **All 19 rows against the JSON entries.** Code, wave, When, Effect and Exit read identical, including the long cells (RUN-NOT-FOUND, CONFIG-INVALID, REPO-REFUSED, GH-READ, OVERWRITE-REFUSED).
- **Exit codes.**
  - Equal in every row: RUN-NOT-FOUND 2, USAGE 2, CONFIG-MISSING 2, CONFIG-INVALID 2, GH-AUTH 4, WRITER 4, REPO-REFUSED 4, REPO-UNREADABLE 3, REPO-RENAMED 4, PROJECT-FIELD 2, NO-ITERATION 2, ROLE-UNRESOLVED 5, NO-REVIEW-ENGINE 2, RUN-LOCKED 4, GH-READ 3, RULING-INVALID 2 (4 for a missing approver quote), SNAPSHOT-COUNT 1, OVERWRITE-REFUSED 4.
  - RULING-INVALID's exit 4 is at `rulings.py:254` and `256`.
  - NOT-A-PERSON-SESSION has exit "none": no driver code raises it (only `closeout.py:4`, `42`), and it is in the no-block list.
- **USAGE.** No verb or a dash-first word (`iterplan.py:231-237`, `365-374`), an unknown verb (`375-381`), and argparse errors (`176-180`, `404-405`) all match. `KeysError` and `TablesError` carry no `code` and have `exit_code = 1`, so `_error_result` prints `E-ITER-USAGE` with exit 1 (`iterplan.py:309-317`; `keys.py:21`; `tables.py:23`). No block prints (`closeout.py:42`, `70-72`).
- **RUN-NOT-FOUND.**
  - The folder and `state.json` checks match `state.py:109-112`. The missing `facts.json` and `config.lock.json` cases match `iterplan.py:193-204` and `647-652`. `status` skips both through `_status_inputs` (`iterplan.py:2478-2484`).
  - Every worker-start refusal named matches `workers.py:244-249`, `317-381` and `287-295`. I found no refusal in that path that the row omits.
  - `quiet` matches `iterplan.py:515-522`. `worker --end-check` has no wave check and gives `E-ITER-WORKER-STALLED` (`workers.py:478-481`).
  - The `status --stop` block rule matches `iterplan.py:2503-2524`, `2525-2537` and `closeout.py:70-72`.
- **CONFIG-MISSING and CONFIG-INVALID.**
  - MISSING is raised only at `config.py:109`, for the team file or a pointer target.
  - INVALID: all rule breaks come through `config.py` (`_bad`).
  - The changed-team-file refusal without `--amend` is `iterplan.py:576-585`.
  - The amend refusals are `intake.py:654-678`, with the refused keys from `vocabulary.json`: `schema`, `organization`, `project_number`, `iteration_field`, `run_root`, and any repository key other than `watched`.
  - The identity-file cases are `branches.py:57-68` and `87-91`. They apply only to in-scope repositories (`intake.py:355-357`, `476-486`).
  - The saved-copy rules failure is `Ctx.config` (`iterplan.py:200`).
  - The two internal guards are `gh.py:107-108` and `branches.py:85-86`. I checked that the branch roles come from config-validated or ruling-validated values.
- **GH-AUTH, WRITER, REPO-REFUSED, REPO-UNREADABLE, REPO-RENAMED.**
  - Auth: `intake.py:53-59` with `gh.py:353-358` (missing gh gives rc 127, timeout rc 124, both via three tries).
  - Writer: `intake.py:62-77`, `apply.py:86`, `gh.py:667-672`, and the journaling in `apply.py:509-513`, `517-524`.
  - The approver case is never a verb stop. Config requires the writer to be the approver (`config.py:371-372`).
  - Every REPO-REFUSED refusal listed in the row exists in `gh.py:105-285`, `395-438`, `440-474`, `520-611` and `366-376`, along with the owner, fork-parent and wave-11 Project cases (`intake.py:95-101`, `131-138`, `apply.py:948-959`).
  - `E-ITER-REPO-RENAMED` has the order owner, then name, then node id (`intake.py:95-115`).
- **PROJECT-FIELD, NO-ITERATION, ROLE-UNRESOLVED, NO-REVIEW-ENGINE.**
  - Project: `intake.py:147-193`, and wave 11 via `apply.py:950`. A missing Status, Pipeline or Approved name goes only into `problems`, which makes a watched repository not watcher-ready (`intake.py:239-283`, `512-514`).
  - Iteration: `intake.py:204-224`.
  - Roles: `daily` for in-scope repositories (`vocabulary.json:450-452`). The handoff roles are `pr_role` and `read_role` for the handoff-home repository (`intake.py:355-363`). The `branches` map counts only without an identity file (`branches.py:92-100`). The wait exit is 5 (`branches.py:43`).
  - Engine: `intake.py:287-325` with `vocabulary.json:458-472`.
- **RUN-LOCKED.** Another session, no lock, or an existing folder name match `state.py:130-131`, `179-192`, `198`. The `status --final` rule matches `closeout.py:463-475`. `status` takes no lock because it is registered with `needs_run=False`.
- **GH-READ.**
  - Three tries and exit 3 match `gh.py:24`, `288-315`.
  - The people-access and approver-file reads become `unknown` (`intake.py:395`, `437`). The approver-folder listing is not caught (`intake.py:374`).
  - The blocked-by read becomes `unknown` (`snapshot.py:125-134`), and the trigger label time becomes `unknown` (`live.py:188-205`, used by `live` and `apply`).
  - The `prepare qa --target plan` access read and the `ready-check` events read are not caught (`qa.py:477-504`, `qa-reads.json`; `readycheck.py:225-229`, `iterplan.py:2416-2421`).
  - A wave-0 repository read becomes REPO-UNREADABLE (`intake.py:89`). `status` catches it and exits 0 (`closeout.py:392-401`).
  - An `apply` row journals it `failed` (`apply.py:395-402`). The interrupted-run settling skips it (`apply.py:655-663`).
  - The missing Date header exists only in `read_with_date` (`gh.py:382`), reached only from `apply`'s `_clock_after`.
  - The second-page board spill is `snapshot.py:185-192`. `pull` and `live` return exit 1 with this code (`iterplan.py:685-694`, `1750-1756`). `status` catches it. `apply` journals it inside a row (`apply.py:398-402`). Outside a row it stops the verb with exit 3, at `apply.py:1079` and `998`, and in the dry run.
- **SNAPSHOT-COUNT.** All four raise sites match `snapshot.py:250-256` and `iterplan.py:656-665`, `718-727`, `758-768`. The "no snapshot" callers are exactly `carryover`, `ongoing`, `prepare` and `live` (`iterplan.py:717`, `748`, `928`, `1732`). `status` exits 0 (`closeout.py:392-401`). `live` reaches the count check through `live.read` → `snapshot.pull` (`live.py:238`).
- **OVERWRITE-REFUSED.**
  - The stub rule is `state.py:650-659`.
  - The six hashed items are `state.py:663-678`.
  - The hash check at wave start (once per wave, again after a rebuild's `reset_wave`) and at `worker --end-check` is `workers.py:254-263`, `499-509`, and `619-633`. It marks the run stopped (`state.py:696-705`).
  - The changed-file and new-file case is `workers.py:510-536`.
  - A later lock-holding verb and `worker --take-over` get this code (`state.py:192`, `716-723`; `iterplan.py:394-399`). `status` does not, because it takes no lock.
  - An accepted amend moves the team-file hash (`intake.py:704`, `state.py:708-713`).
- **Ledger and other libs.** No raise site for any of the 19 codes in `cli/review/ledger.py` or the other listed libs. Only `iterplan.py` and `lib/{apply,branches,closeout,config,gh,intake,rulings,snapshot,state,workers}.py` raise or name them.

**What I did not verify or read**

- "No verb reaches either guard with user input" (the `gh.py:108` and `branches.py:86` guards in the CONFIG-INVALID row). I checked the branch-role path only. I did not trace every caller of `Gh.read` for argument shape.
- I did not read in full: `brief.py`, `review.py`, `cards.py`, `links.py`, `themes.py`, `assignment.py`, `journal.py`, `planrecord.py`, `workmap.py`, `mapcheck.py`, `writeplan.py`, `render.py`, `selection.py`, and `cli/review/ledger.py`. I grepped them for the 19 codes and found none.
- I did not read the intro sentence above the table (exit-code summary) or rows 20 to 38.
- I compared the SKILL and JSON cells by eye, not with a byte diff.

All paths are under `/home/coder/workspaces/worktrees/IronClaude/iteration-plan-build-i2/src/superclaude/skills/sc-iteration-plan-protocol/`: `SKILL.md`, `data/error-codes.json`, `data/vocabulary.json`, `data/qa-reads.json`, `scripts/iterplan.py`, and `scripts/lib/`.
