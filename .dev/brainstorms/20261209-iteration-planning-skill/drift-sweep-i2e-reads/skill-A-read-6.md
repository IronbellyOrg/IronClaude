sha256 of the file the reader was given: 6d6aa8164a26ca93b01267bacd38163b996ff889e7a057fefeae4eb42270e1a7 (SKILL.md); d43190ef026a37a292321580e926424779d9943f3e286924472f9124af4b9875 (data/error-codes.json)
reader prompt: ./artifacts/reader-prompts/skill-A-read-6.md

I found no A (text states something wrong) or O (text omits a condition) disagreements in the 19 rows. All 19 rows in `SKILL.md` lines 129-147 match the same 19 entries in `error-codes.json` lines 3-135, cell for cell. I did not read `journal.py`, `brief.py`, `review.py`, `cards.py` or the other `lib` modules in full. For those I used a grep of every literal raise site of these 19 codes, plus dynamic ones (`stop["code"]`, `Unresolved.code`, `approved_refusals`).

## Disagreements (A and O)

None.

## Notes (N, wording only)

1. **E-ITER-RUN-NOT-FOUND** ("`worker --end-check` makes none of these checks").
   - `worker --end-check` still hits the missing-`facts.json` condition. `_worker` evaluates `_config_path(ctx)` as an argument to `workers.end_check` (`iterplan.py:851-852`, `833-834`), and that calls `_facts`, which raises `E-ITER-RUN-NOT-FOUND` (`iterplan.py:647-653`).
   - "these checks" can be read as the argument checks of a worker start, which is true. A reader who takes it as every `E-ITER-RUN-NOT-FOUND` condition in the row would be wrong.
2. **E-ITER-OVERWRITE-REFUSED** ("a stop for this cause, at either place, marks the run stopped").
   - This is true only for the installed-file-hash cause (`state.py:687-705`, which sets `stopped`).
   - The end-check stop for changed or new run files (`workers.py:522-536`) writes a record line and raises, but does not set `stopped`. The stop for overwriting a started stub (`state.py:650-659`) does not either.
   - The parenthesis scopes "this cause" correctly, so this is only a reading risk.
3. **E-ITER-SNAPSHOT-COUNT** ("a verb that needs the snapshot (...) finds none").
   - `carryover` tests `snapshot/current` or `board.tsv` (`iterplan.py:716`).
   - `prepare` tests `snapshot/current` or `keys.tsv` (`iterplan.py:927`).
   - `live` tests only `keys.tsv` (`iterplan.py:1731`).
   - `ongoing` tests only `snapshot/current` (`iterplan.py:747`).
4. **E-ITER-REPO-REFUSED** ("a missing or doubled `--repo`").
   - `gh repo view <owner/name>` is accepted with a positional repository and no `--repo` (`gh.py:175-184`).
   - The driver never makes that call (grep found no `["repo", ...]` call).
5. **E-ITER-REPO-REFUSED** ("at wave 11 when the configured Project is not the one intake recorded").
   - `project_of` also refuses when intake recorded no project id at all (`apply.py:952`, `not recorded`).
6. **E-ITER-GH-AUTH**.
   - The text says no token scope is checked, which is correct.
   - The code's own message says "or lacks a scope this skill needs" (`intake.py:57`), which contradicts the text. That is the code's wording, not the text's.

## What held

**E-ITER-NOT-A-PERSON-SESSION**
- No driver code raises it (grep of all scripts).
- It is in `closeout.NO_BLOCK`, so no result block (`closeout.py:42`).
- `status --stop` for it returns exit 2 with no block (`iterplan.py:2507-2512`).

**E-ITER-RUN-NOT-FOUND**
- Every raise site matches a clause: `state.py:61, 66, 112`; `workers.py:246, 293, 319, 325, 337, 343, 350, 367, 378`; `iterplan.py:195, 203, 519, 651`.
- `status` swallows the missing `facts.json` and `config.lock.json` cases (`iterplan.py:2478-2484`).
- `--end-check` has no wave-number check and gives `E-ITER-WORKER-STALLED` when the wave has no start record (`workers.py:479-481`).
- `status --stop` prints the block with no `--run` or with an existing run (`iterplan.py:2513-2524`, `2525`).
- Exit 2 matches.

**E-ITER-USAGE**
- The no-verb or leading-dash case, the unknown verb, the missing or unknown flag and the bad flag value are all covered (`iterplan.py:233-237`, `365-381`, `404-405`).
- A `KeysError` or `TablesError` has no `code`, so `_error_result` gives `E-ITER-USAGE` with `exit_code` 1 (`iterplan.py:309-317`, `keys.py:21`, `tables.py:23`).
- No block (`closeout.py:42`).

**E-ITER-CONFIG-MISSING**
- Raised for a missing team file or pointer target, wave 0, exit 2 (`config.py:108-109`, `90-98`).

**E-ITER-CONFIG-INVALID**
- The generic rule break matches (`config.py:101-102`).
- The changed-team-file case without `--amend` matches (`iterplan.py:576-585`).
- The refused amend keys and repository changes match (`intake.py:654-678`).
- The identity-file and `branches` conflict and the malformed identity file match (`branches.py:57-68`, `87-91`), and only in-scope repositories reach them (`intake.py:355-357`, `478-481`).
- A saved `config.lock.json` that is readable but breaks a rule raises `ConfigError`, not `ValueError`, so `Ctx.config` lets it through (`iterplan.py:199-204`, `config.py:90`). `status` does not catch it either (`iterplan.py:2483`), so "any verb after intake" holds.
- The two internal guards match (`gh.py:107-108`, `branches.py:85-86`).
- Exit 2 matches.

**E-ITER-GH-AUTH**
- `auth_status` turns any `GhError` from three tries into False (`gh.py:353-358`).
- Missing `gh` (rc 127) and timeout (rc 124) both fail (`gh.py:66-82`).
- Wave 0, exit 4.

**E-ITER-WRITER**
- Wave 0 login check is `intake.py:62-69`.
- The wave 11 verb stop is `apply.py:86` (exit 4).
- The in-row journaling as `failed`, with the verb exiting 1 as `E-ITER-WRITE-FAILED`, is `apply.py:509-513`, `518-524` and `1037-1049`.
- `approved_refusals` sets the writer-login and writer-role conditions (`gh.py:667-672`).
- No verb stop for the approver case, since the role comes from a validated config.

**E-ITER-REPO-REFUSED**
- Each listed refusal has a site in `gh.py`:
  - placeholder, `://`, `--hostname`/`GH_HOST` and `orca` (`gh.py:110-127`);
  - the command allow-list (`gh.py:128-164`);
  - exactly one configured `--repo` (`gh.py:175-194`);
  - the Project owner and number (`gh.py:196-214`);
  - API method, `--input`, field flags and GraphQL mutation (`gh.py:241-268`);
  - API path (`gh.py:269-285`);
  - write-input file in `tmp/` (`gh.py:432-437`);
  - item-edit for another Project (`gh.py:471-472`);
  - label and `Approved` body (`gh.py:569-605`);
  - `Approved` write not made by `set_approved()` (`gh.py:559-564`).
- The ownership check (case-insensitive), the fork-parent check and the wave 11 Project check are in `intake.py:95-101`, `131-138` and `apply.py:948-959`.
- Exit 4.

**E-ITER-REPO-UNREADABLE**
- Raised when a configured repository cannot be read, wave 0, exit 3 (`intake.py:88-94`).

**E-ITER-REPO-RENAMED**
- The order is owner, then full name (case-insensitive), then node id (only when the run recorded one) (`intake.py:95-115`).
- Exit 4.

**E-ITER-PROJECT-FIELD**
- Raised when the Project does not resolve or the Iteration field is missing or the wrong type (`intake.py:152-193`).
- It is also reached at wave 11 through `project_of`.
- A missing Status, Pipeline or Approved name only goes into `problems` (`intake.py:239-283`).
- Exit 2.

**E-ITER-NO-ITERATION**
- The title is not on the board, or nothing starts after today (`intake.py:212-224`), wave 0, exit 2.

**E-ITER-ROLE-UNRESOLVED**
- Roles needed are `daily` for in-scope repositories, plus `pr_role` and `read_role` for the handoff home (`intake.py:355-363`, `vocabulary.json` `roles_needed_in_scope`).
- Resolution order is identity file, then `branches` (only when there is no identity file), then a `branch-role` ruling (`branches.py:76-112`).
- It is a returned wait with exit 5 (`iterplan.py:631-639`, `branches.py:43`).

**E-ITER-NO-REVIEW-ENGINE**
- Command from `vocabulary.json:458-472` (`superclaude`, `--version`, `review --help`, subcommands `merge`, `ledger`, `fixcheck`).
- Exit 2 on missing command, non-running command, non-zero version, non-zero help or a missing subcommand (`intake.py:287-325`).
- Raised at wave 0 only.
- `merge_cmd.py`, `ledger_cmd.py` and `fixcheck_cmd.py` exist under `cli/review`. I did not read `ledger.py`.

**E-ITER-RUN-LOCKED**
- No lock, another session's lock, and an existing new run folder name all match (`state.py:128-132`, `181-190`).
- `status` takes no lock (`needs_run=False`, `iterplan.py:2551`).
- `status --final` refusal is `closeout.py:463-475`, and only while another session holds the lock and the run is not stopped.
- Exit 4.

**E-ITER-GH-READ**
- Three tries then exit 3 (`gh.py:24`, `288-315`).
- Reads caught as `unknown`: people access (`intake.py:437-438`), approver files (`intake.py:395-396`), blocked-by (`snapshot.py:125-134`) and trigger time (`live.py:188-197`).
- Not caught: the approver listing (`intake.py:374`), the `prepare qa --target plan` access read (`qa.py:477-495`, plan live reads in `qa-reads.json:21-27`) and the `ready-check` events read (`readycheck.py:227-230`).
- The wave 0 repository read is `E-ITER-REPO-UNREADABLE`.
- `status` swallows read failures and exits 0 (`closeout.py:392-401`).
- In an `apply` row the failure is journaled `failed` (`apply.py:395-402`). The interrupted-run settle step skips a failing read (`apply.py:655-663`).
- A failing `gh auth status` read becomes `E-ITER-GH-AUTH`.
- The Date-header failure is raised only in `read_with_date` (`gh.py:382`), which is called only from `_clock_after` inside an `apply` row (`apply.py:569-581`).
- A board item whose field values spill onto a second page raises the error with exit 3 (`snapshot.py:185-192`). `pull` and `live` convert it to exit 1 (`iterplan.py:685-694`, `1750-1756`).
- `apply` outside a row (`reader.board()` and `count_rule`) stops with exit 3 (`apply.py:1079`, `998`).

**E-ITER-RULING-INVALID**
- `RulingError` carries the code (`rulings.py:53-58`).
- Exit 2 by default.
- Exit 4 when the approver's quote is missing (`rulings.py:250-259`).

**E-ITER-SNAPSHOT-COUNT**
- The raise site is `snapshot.py:222-256`: two attempts, the per-repository count and the board total.
- Wave 1 and wave 2 callers are `carryover`, `ongoing`, `prepare`; `live` is wave 10.
- The incomplete-board and `ongoing` row-count mismatches are at `iterplan.py:718-727` and `758-768`.
- `status` swallows it and exits 0.
- Exit 1.

**E-ITER-OVERWRITE-REFUSED**
- The three causes are `state.py:650-660`, `687-705` and `workers.py:511-536`.
- Hash set is `state.py:663-678`.
- A baseline is recorded at each wave start (`workers.py:253-262`).
- A stopped run is refused by `hold` and by `--take-over` (`state.py:179-192`, `716-723`, `iterplan.py:394-396`).
- `status` does not hold the lock.
- Exit 4.

## Not verified

- The dedicated review lines in `brief.py`, `review.py`, `journal.py`, `cards.py`, `links.py` and the other `lib` modules were checked only by grep for these codes, not read in full.
- `cli/review/ledger.py` content was not read. I only confirmed the three `superclaude review` subcommands exist.
- I did not execute anything, so the real `gh` or `superclaude` behaviours (rc 124 and 127 paths, `--version` output) are read from code only.
- The `refs/*.md` and the `commands/iteration-plan.md` text were not compared, since they were outside the assigned region.

Files read (absolute):
- `/home/coder/workspaces/worktrees/IronClaude/iteration-plan-build-i2/src/superclaude/skills/sc-iteration-plan-protocol/SKILL.md`
- `/home/coder/workspaces/worktrees/IronClaude/iteration-plan-build-i2/src/superclaude/skills/sc-iteration-plan-protocol/data/error-codes.json`
- `/home/coder/workspaces/worktrees/IronClaude/iteration-plan-build-i2/src/superclaude/skills/sc-iteration-plan-protocol/scripts/iterplan.py`
- `.../scripts/lib/state.py`, `workers.py`, `gh.py`, `intake.py`, `config.py`, `branches.py`, `apply.py`, `live.py`, `snapshot.py`, `closeout.py`, `rulings.py`, `tables.py` (head), `keys.py` (head)
- Excerpts of `.../scripts/lib/qa.py` and `readycheck.py`
- `.../data/vocabulary.json` (grep) and `.../data/qa-reads.json` (grep)
- Grep of `/home/coder/workspaces/worktrees/IronClaude/iteration-plan-build-i2/src/superclaude/cli/review`
