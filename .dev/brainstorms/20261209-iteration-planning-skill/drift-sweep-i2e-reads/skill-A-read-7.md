sha256 of the file the reader was given: 0235e067d92e3f1a884c69babb1af259c5c47a8ab3230cef57d11fd714dfd33f (SKILL.md); 02b2ea09580b68b302c0a2b91f562ff5f5abeba024d537e7ee867275fd31897a (data/error-codes.json)
reader prompt: ./artifacts/reader-prompts/skill-A-read-7.md

I found one omission and four wording-only points in the 19 rows. I found no place where the text states something the code contradicts. The SKILL.md rows and the matching `error-codes.json` entries have the same text, wave and exit for all 19 codes.

## Disagreements (A and O)

**O-1. E-ITER-OVERWRITE-REFUSED, the installed-file clause. COMPLETE-CLAIMING (weak).**
- Text: "the hash of an installed file changed (… the team file, compared with the hashes recorded at the last wave start …)".
- Code: `state.reset_config_baseline` (`state.py:708-713`) replaces the recorded team-file hash. It is called by `intake.amend` (`intake.py:704`) after an `intake --amend` takes in an edited team file.
- What is wrong: the text reads as the whole rule for the team-file hash. In fact an accepted amend moves the recorded hash, so an amended team file does not trip this stop. This applies only when a wave has already recorded its install baseline, because `reset_config_baseline` does nothing when `state["install"]` is empty (`state.py:711`).

## Notes (N)

- **N-1. E-ITER-OVERWRITE-REFUSED, "a stop for this cause, at either place, marks the run stopped".**
  - This is true for the installed-hash cause, where `check_install` sets `state["stopped"]` (`state.py:696-705`).
  - The other cause, a foreign or new run file found at `worker --end-check`, does not mark the run stopped (`workers.py:522-536`). It writes a `STOP` line to the record, restores the changed files from backup (`workers.py:518-521`) and removes the wave's pointers.
  - A reader could take "this cause" to cover the whole cell. The text also says nothing about the restore.
- **N-2. E-ITER-RUN-NOT-FOUND, effect cell, "a `status --stop` call that leaves out `--run` … still prints the result block".**
  - This holds only without `--final`. With `--final` and no `--run`, `iterplan.py:2513-2517` raises a usage error.
  - A stop code that is a wait code or a no-block code is handled earlier (`iterplan.py:2504-2512`). Neither applies to RUN-NOT-FOUND.
- **N-3. E-ITER-SNAPSHOT-COUNT, "a verb that needs the snapshot (`carryover`, `ongoing`, `prepare`, `live`) finds none".**
  - `ongoing` tests only `snapshot/current` (`iterplan.py:747`).
  - `carryover` also needs `board.tsv` (`iterplan.py:716`).
  - `prepare` also needs `keys.tsv` (`iterplan.py:927`).
  - `live` tests only that `keys.tsv` exists, not `snapshot/current` (`iterplan.py:1731`).
- **N-4. E-ITER-NO-REVIEW-ENGINE.** The code (`intake.py:287-325`) also fails when `superclaude` is not on the PATH, when a call times out at 60 seconds, or when `superclaude review --help` exits non-zero even if the three names appear. "Is not available" is a substring test of the help output for `merge`, `ledger` and `fixcheck`.
- **N-5. E-ITER-RUN-LOCKED.** `state.create_lock` (`state.py:169`) raises "the run already has a lock". It is called only by `create_run` right after a fresh `mkdir`, so a user cannot reach it.

## What held

- **NOT-A-PERSON-SESSION:** the only code mention is `closeout.NO_BLOCK` (`closeout.py:42`), so no driver code raises it. The exit is null.
- **RUN-NOT-FOUND:**
  - **Raise sites:** `open_run` (`state.py:112`), `Ctx.config` and `_facts` (`iterplan.py:195,203,651`), `_quiet` (`:519`), `start_wave` (`workers.py:245`), `register_worker` (`:319-380`), `_rel` (`:293`) and `safe_join` (`state.py:61,66`).
  - **Conditions:** every argument refusal in the list matches the code.
  - **`worker --end-check`:** it has no wave-number check and gives WORKER-STALLED when the wave has no start record (`workers.py:480-481`).
  - **`status`:** it writes its report without `facts.json` or an unreadable `config.lock.json` (`_status_inputs`, `iterplan.py:2478-2484`).
  - **Exit:** 2.
- **USAGE:**
  - **Usage paths:** no verb or a first word starting with a dash (`iterplan.py:233`), an unknown verb, argparse errors, and `UsageError`. All exit 2.
  - **Key and table refusals:** `KeysError` and `TablesError` carry no code and have exit 1, so they print this code with exit 1 (`_error_result`, `iterplan.py:309-317`).
  - **No result block:** USAGE is in `NO_BLOCK`.
- **CONFIG-MISSING** (`config.py:109`) and **CONFIG-INVALID:**
  - **Raise sites:** the only ones are `config.py:102`, `iterplan.py:582`, `intake.py:663,673`, `branches.py:66,86,89` and `gh.py:108`. All match the cell.
  - **Amend refusal:** the keys it refuses come from `config_amend_refused` plus any `repositories` change other than `watched`.
  - **In-scope only:** the identity-file refusals apply only to in-scope repositories, because identity reads and `needed_roles` skip out-of-scope ones.
  - **Valid JSON, rules broken:** `ConfigError` is not a `ValueError`, so a `config.lock.json` that parses but breaks the rules gives CONFIG-INVALID, not RUN-NOT-FOUND.
- **GH-AUTH:** `auth_status` returns false on any failed read and checks no scope. Exit 4.
- **WRITER:**
  - **Wave 0:** the login compare is case-insensitive.
  - **Wave 11:** the `apply --approved` verb stop comes from `read_writer` (`apply.py:86`). The row-level cases come from `approved_refusals` (`gh.py:667-672`) and are journaled `failed`, giving WRITE-FAILED with exit 1.
- **REPO-REFUSED:** every listed refusal is in `gh.py`. The owner and fork-parent checks are in `intake.py:97,134`, and the wave-11 Project check is in `apply.py:948-957`.
- **REPO-UNREADABLE:** `intake.py:88-94`. Exit 3.
- **REPO-RENAMED:** the owner is checked before the name and the node id (`intake.py:95-115`). The name compare ignores letter case. Exit 4.
- **PROJECT-FIELD:** `intake.py:154,189`, reached at wave 11 through `project_of`. A missing Status, Pipeline or Approved name only adds watcher-ready reasons for watched repositories (`resolve_release`, `intake.py:514`).
- **NO-ITERATION:** both causes match (`intake.py:215,221`).
- **ROLE-UNRESOLVED:**
  - **Needed roles:** `daily` for each in-scope repository (`roles_needed_in_scope`) plus the handoff `pr_role` and `read_role` for the handoff home.
  - **Resolution order:** identity file, then the config `branches` map only when there is no identity file, then a `branch-role` ruling.
  - **Result:** returned as a wait with exit 5, and `branch-role` is approver-only.
- **RULING-INVALID:** a single `RulingError` class with exit 2, or exit 4 for a missing approver quote (`rulings.py:254,258`).
- **SNAPSHOT-COUNT:**
  - **Raise sites:** the second live count and board total after one re-pull (`snapshot.py:222-256`), the no-snapshot case, an incomplete board read in `carryover`, and the `ongoing` row-count mismatch.
  - **`live` and `status`:** `live` goes through `snapshot.pull`, and `status` catches the error and exits 0.
- **GH-READ:**
  - **Raise sites:** three tries (`gh.py:311`), no Date header (`:382`) and the board field-value spill (`snapshot.py:189`, exit 3).
  - **Converted to `unknown`:** people access, approver list files, blocked-by reads, and the trigger label time in `live` and `apply`.
  - **Not caught:** the approver folder listing, the `prepare qa --target plan` access read and the `ready-check` events read.
  - **Per verb:** `pull` and `live` return exit 1, `status` exits 0, `apply` journals `failed` inside a row, and outside a row `apply` exits 3.
- **OVERWRITE-REFUSED:**
  - **Stubs:** the check against overwriting a worker-started stub is in `state.py:650-659`.
  - **Install hashes:** the six hashed items are `scripts`, `data`, `templates`, agent, guard and config (`state.py:671-678`).
  - **Check points:** the hashes are checked at the first worker of a wave or after a rebuild (`start_wave`), and again at `worker --end-check`.
  - **Stopped runs:** `hold` and `worker --take-over` refuse a stopped run, and `status` does not.
- **RUN-LOCKED:** the no-lock, other-session, existing-folder and take-over-without-lock cases are the ones in the code. `check_lock` refuses `status --final` only for another session's lock and an unstopped run.

## Not verified or not read

- **NOT-A-PERSON-SESSION:** I did not read the command file, so I did not check the claim that it stops the session.
- **`ledger.py`:** I read none of `cli/review/ledger.py`, and used `cli/review` only to confirm `merge`, `ledger` and `fixcheck` exist as `superclaude review` subcommands.
- **`lib/` modules not opened:** `brief.py`, `review.py`, `selection.py`, `workmap.py`, `mapcheck.py`, `writeplan.py`, `render.py`, `themes.py`, `assignment.py`, `planrecord.py`, `links.py`, `cards.py` (except `read_comments`), `journal.py`. I grepped them for raise and catch sites only, and none are tied to these 19 codes.
- **`apply.py`:** I read only the ranges that touch these codes.
- **Other `lib/` files:** `qa.py`, `readycheck.py` and `closeout.py` were read only in the ranges above.
- **Data files:** I read `vocabulary.json` only for the keys these rows use. `release-pieces.json` is unread. For `qa-reads.json` I confirmed only that `access-of-each-planned-owner` is a plan-target live read.

Files read:
- `/home/coder/workspaces/worktrees/IronClaude/iteration-plan-build-i2/src/superclaude/skills/sc-iteration-plan-protocol/SKILL.md`
- `/home/coder/workspaces/worktrees/IronClaude/iteration-plan-build-i2/src/superclaude/skills/sc-iteration-plan-protocol/data/error-codes.json`
- `/home/coder/workspaces/worktrees/IronClaude/iteration-plan-build-i2/src/superclaude/skills/sc-iteration-plan-protocol/scripts/iterplan.py`
