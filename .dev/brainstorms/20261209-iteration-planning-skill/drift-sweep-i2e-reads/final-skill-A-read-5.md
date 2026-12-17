sha256 of the file the reader was given: SKILL.md d5e4ae54015db66f93eb6db36d30b694547e0cb6a65f6d25de9119d266d81c33; error-codes.json 0e4a7dc99e676334f76295aac4a818ac89e9bc89071cde20142dad5167d537ab
reader prompt: ./artifacts/reader-prompts/final-skill-A-read-5.md

I'll start with the error table and the JSON file.
**Read of the error table, rows 1 to 19, against the code (SKILL.md lines 129-147 and the same 19 entries in `error-codes.json`)**

I found one disagreement, an omission (O1). I also have two notes. I did not run anything. Raise sites were found by grepping every code name and then reading the whole function around each hit.

## Disagreements (A and O)

**O1. The `E-ITER-CONFIG-INVALID` row says "an amend changes a key the run cannot take in". It does not say that `repositories` can change only its `watched` switch.**
- Code, `lib/intake.py:654-678` (`config_diff`):
  - A change to a top-level key in `VOCAB["config_amend_refused"]` is refused with exit 2. Those keys are `schema`, `organization`, `project_number`, `iteration_field` and `run_root` (`data/vocabulary.json:439-445`).
  - A change to `repositories` is refused unless it touches only the keys in `config_amend_repository_keys_allowed`, which is just `watched` (`vocabulary.json:446-448`). The message is "repositories can change only their watched switch in a run: start a new run".
- Why it matters: `repositories` is itself a key the run can take in, for `watched` only. A reader who treats "a key the run cannot take in" as a list of whole top-level keys would think an amend that adds or edits a repository, or changes `in_scope`, is accepted. The code refuses it with exit 2. This reads as the whole rule (COMPLETE-CLAIMING). The effect is a refusal, not silent wrong behaviour.
- The same words are in the JSON entry, so the two texts agree with each other.

## Notes (N)

**N1. `E-ITER-SNAPSHOT-COUNT`: "a verb that needs the snapshot (`carryover`, `ongoing`, `prepare`, `live`) finds none".**
- The checks are slightly different from "no snapshot".
  - `carryover` is refused when there is no current snapshot, or when `board.tsv` is missing (`iterplan.py:716`).
  - `prepare` is refused when there is no snapshot, or when `keys.tsv` is missing (`:927`).
  - `live` checks only that `keys.tsv` exists (`:1731`). It reads GitHub itself through `snapshot.pull` and does not load a snapshot.
  - `ongoing` checks only for the snapshot (`:747`).
- The verb list and the error code are right. The condition is worded loosely, and no reader would act differently on it.

**N2. `E-ITER-PROJECT-FIELD`: "(a missing Status, Pipeline or Approved name only makes a repository not watcher-ready)".**
- This is true of intake (`intake.py:239-283`, `resolve_release`). At wave 11 a missing option still makes an `apply` row fail, with "is not an option of the Project" (`apply.py:786-794`).
- That failure is `E-ITER-WRITE-FAILED`, not this code, so the sentence is correct about this code. I list it only because "only" could be read more widely.

## What held

Rows 1-19 and their JSON entries read the same (the JSON text matches the SKILL text cell for cell, `exit: null` equals "none"). Each item below matched the code.

- **`E-ITER-NOT-A-PERSON-SESSION`:**
  - No driver code raises it. The only hits are `NO_BLOCK` (`closeout.py:42`) and a docstring.
  - "Prints no result block" matches `closeout.prints_block`.
- **`E-ITER-RUN-NOT-FOUND`, every named cause:**
  - No `state.json` (`state.py:109-112`).
  - No `facts.json` (`iterplan.py:651`), and no readable `config.lock.json` (`:195`, `:203`).
  - Not a worker wave (`workers.py:246`).
  - Bad id (`:319`), reused id (`:367`), no stub (`:325`), missing stub (`:337`), stub written after the wave started (`:343`), first line not exactly `Status: incomplete` (`:350`).
  - Reused prompt name since the wave's start record (`:378`), path outside the run folder (`:293`, `state.py:61/66`), and a `quiet` target that is not a file (`iterplan.py:519`).
  - `worker --end-check` does none of the argument checks. It needs `facts.json` first, because `_config_path` is evaluated first. A wave with no start record gives `E-ITER-WORKER-STALLED` (`workers.py:481`).
  - `status` swallows the missing-facts and unreadable-config cases (`iterplan.py:2478-2484`).
  - `status --stop` without `--run`, or with an existing run, prints the block and exits 0 (`:2513-2548`). The exceptions are the wait codes and the two no-block codes, and those are not what the row is about.
- **`E-ITER-USAGE`, exit 2:**
  - No verb or a leading dash (`iterplan.py:365`), unknown verb (`:375`), argparse errors and `UsageError` (`:404`).
  - A key or table refusal has no `code`, so it takes this code with `exit_code` 1 (`_error_result` at `:309-317`, `keys.py:16-22`, `tables.py:20-24`).
- **`E-ITER-CONFIG-MISSING` and `E-ITER-CONFIG-INVALID`:**
  - Missing is raised only at `config.py:109`, for the team file or a pointer target.
  - Invalid covers rule breaks (`config.py:102`) and the changed-team-file refusal without `--amend` (`iterplan.py:576-585`).
  - It also covers the lock copy no longer validating, via `Ctx.config`. `ConfigError` is not a `ValueError`, so it is not turned into `E-ITER-RUN-NOT-FOUND`, and `status` does not catch it either.
  - It covers a non-empty `branches` map beside an identity file, and a malformed identity file (`branches.py:57-91`). Both apply only to in-scope repositories, because identities and roles are resolved only for those.
  - The two internal guards are `gh.py:108` and `branches.py:86`.
- **`E-ITER-GH-AUTH`:** `auth_status` returns false when `gh auth status` fails after 3 tries, whether gh is missing (rc 127), timed out (rc 124) or not signed in (`gh.py:353-358`, `intake.py:53-59`). No scope is checked. Exit 4, wave 0.
- **`E-ITER-WRITER`, exit 4, waves 0 and 11:**
  - Login mismatch is checked at `intake.py:62-70` and again at `apply.py:86`.
  - Inside a row, `approved_refusals` puts the two writer reasons first (`gh.py:667-672`). They are journaled `failed`, and the verdict is `E-ITER-WRITE-FAILED` exit 1 (`apply.py:510-513`, `:1037-1049`).
  - The approver-role case exists only in `approved_refusals`, so it is never a verb stop.
- **`E-ITER-REPO-REFUSED`:**
  - Every listed refusal matches `gh.py:105-285` for reads and `:392-611` for writes. That covers placeholder, host and `GH_HOST`, `orca`, a URL in a read, `-X`, `--method` and `--input`, field flags off GraphQL, a GraphQL mutation, a doubled or missing `--repo`, an unconfigured repository, the org and number check on Project calls, another Project's item edit, and the input file location.
  - It also covers the label and `Approved` body checks, and `set_approved` as the only caller of the `Approved` write (`:559`).
  - Owner mismatch and fork parent are at `intake.py:95-138`. The wave 11 Project-id check is at `apply.py:948-957`.
  - An in-row refusal is journaled `failed` (`apply.py:398-402`).
- **`E-ITER-REPO-UNREADABLE` (exit 3) and `E-ITER-REPO-RENAMED` (exit 4):**
  - Both are wave 0 only.
  - The check order is owner first, then full name, then node id (`intake.py:95-115`).
  - Names are compared in lower case, and the node id is compared only against the run's recorded value.
- **`E-ITER-PROJECT-FIELD`, exit 2, waves 0 and 11:** raised when the Project does not resolve or the Iteration field is not an iteration field (`intake.py:152-193`). Wave 11 reaches it through `apply.project_of`.
- **`E-ITER-NO-ITERATION`, exit 2:** raised for a `--iteration` title not on the board, or no iteration starting after today (`intake.py:215-222`).
- **`E-ITER-ROLE-UNRESOLVED`, exit 5:**
  - Needed roles are `daily` for in-scope repositories, plus `pr_role` and `read_role` for the handoff home (`intake.py:355-363`).
  - Resolution order and the "config `branches` counted only without an identity file" rule match `branches.py:87-112`.
  - `branch-role` is an approver-only ruling kind (`vocabulary.json:27-38`).
- **`E-ITER-NO-REVIEW-ENGINE`, exit 2:** `superclaude --version` and `superclaude review --help` are checked, and the help text must name `merge`, `ledger` and `fixcheck` (`intake.py:287-325`, `vocabulary.json:458-472`).
- **`E-ITER-RUN-LOCKED`, exit 4:**
  - Raised when there is no lock, another session holds it, a new folder name already exists, or a take-over finds no lock (`state.py:109-198`).
  - `status` takes no lock, because it is registered with `needs_run=False`.
  - `status --final` is refused only when another session holds the lock and the run is not stopped (`closeout.py:463-475`).
- **`E-ITER-GH-READ`:**
  - Three tries, exit 3 (`gh.py:24`, `:311-315`).
  - The people-access reads (`intake.py:437`) and approver-file reads (`:395`) are recorded as `unknown`. `read_blocked_by` returns `None` in all four callers: pull, qa, readycheck and apply. The trigger-time read returns `"unknown"` in `live.py:197` and is used by `live` and `apply`.
  - The approver-folder listing is not caught and stops the run (`intake.py:374`).
  - The `prepare qa --target plan` access read is `qa.py:488`, and its reads run only for the plan target (`qa-reads.json`). Neither is caught. The ready-check events read at `readycheck.py:227` has no handler.
  - The missing Date header is raised only from `read_with_date`, whose only caller is `apply._clock_after`.
  - The board field-value spill is `snapshot.py:185-192`. `pull` and `live` return exit 1 with the code. `status` writes it into its report and exits 0 (`closeout.py:392-401`). `apply` journals it inside a row and stops with exit 3 outside a row (`apply.py:398-402`, `:1079`, `:998`).
- **`E-ITER-RULING-INVALID`:** exit 2, or 4 when the approver quote is missing (`rulings.py:250-259`).
- **`E-ITER-SNAPSHOT-COUNT`, exit 1:** the live-count and board-total mismatches after one re-pull are at `snapshot.py:230-256`, the incomplete board read in `carryover` at `iterplan.py:718`, and the `ongoing` row-count mismatch at `:758`. `live` and `status` reach the count check through `live.read`, which calls `snapshot.pull`.
- **`E-ITER-OVERWRITE-REFUSED`, exit 4:**
  - Foreign or new files during a wave are caught at `worker --end-check` (`workers.py:510-536`). A started stub overwritten without `--rebuild` is `state.py:650-659`.
  - The six hashed items are scripts, data, templates, the agent copy, the guard and the team file (`state.py:663-678`). They are compared with the baseline recorded at the previous wave start. The check runs only when a wave first records its start, which happens again after `reset_wave` and at a `prepare qa` round that follows an earlier worker of that wave. It also runs at `end_check` (`workers.py:253-262`, `:500`, `iterplan.py:1963-1965`).
  - Only the installed-file case sets `stopped` (`state.py:696`). `hold` and the `--take-over` path call `refuse_if_stopped`, and `status` does not.
  - `intake --amend` moves the config baseline only when at least one top-level key changed (`intake.py:688-689`, `:704`).

## Not read or not verified

- I did not read the command file, so "the command file stops the session" (row 1) is unchecked. I checked only that no driver code raises that code.
- I did not read `brief.py`, `review.py`, `cards.py`, `links.py`, `themes.py`, `assignment.py`, `journal.py`, `planrecord.py`, `mapcheck.py`, `writeplan.py`, `workmap.py`, `render.py` or `cli/review/ledger.py`.
- I did not read `iterplan.py` lines 1054-1690 (the wave 2-4 prepare, check and select verbs) or 2079-2225 (the check-qa tail and brief).
- The grep for the 19 code names found no hits in the files I skipped. A code passed through a variable would not show up in that grep. I did find dynamic raises (`state.refuse_if_stopped`, `set_approved`'s `GhError(code, ...)`) and read them.
- I did not verify how `state.ENDS` and `next_wave` behave when files are missing. This affects only the claim that `status` writes its report without `facts.json` or `config.lock.json`. I checked `_status_inputs` and `plan_inputs`, which handle the missing files.
- Not checked: whether a `prepare merge` or wave 4 start (`iterplan.py:1166`, `:1353`) records the wave start exactly as "at its first worker" describes. They call `start_wave` the same way as `prepare`.

Files used, all under `/home/coder/workspaces/worktrees/IronClaude/iteration-plan-build-i2/src/superclaude/skills/sc-iteration-plan-protocol/`: `SKILL.md`, `data/error-codes.json`, `data/vocabulary.json`, `scripts/iterplan.py`, and `scripts/lib/` `{intake,config,branches,gh,state,workers,apply,closeout,snapshot,live,rulings,keys,tables,qa,readycheck,selection}.py`.
