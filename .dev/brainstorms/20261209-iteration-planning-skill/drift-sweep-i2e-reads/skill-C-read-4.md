sha256 of the file the reader was given: 37ea8290124afb2a40e415be57a84291d0585958b3e3fd0435ffdcf3cf6b83ba (SKILL.md); 34b0a64d046624ba3bfea4b13ed50ee544291b5c0593018d5bde0d1bc05b8d27 (data/error-codes.json)
reader prompt: ./artifacts/reader-prompts/skill-C-read-4.md

**Result:** I found no A or O disagreement in the region. I found three wording-only notes (N). Two of them have code evidence; the third is not verified.

## Disagreements (A and O)

None. I read every sentence, bullet and table outside the 38-row error table against the code. Each place where the text restates a rule, number, order, wave, exit code, file or set matched the code.

## Notes (N, wording only)

1. **N. "the status report (every `status` call with a run, at any wave)"** (file table, `templates/build/status.md` row).
   - `_status` returns before `_write_status` when `--stop` is a wait code (`E-ITER-ROLE-UNRESOLVED`, `E-ITER-REVIEW-CAP`) or a no-block code (`E-ITER-USAGE`, `E-ITER-NOT-A-PERSON-SESSION`). That happens even when `--run` is given (`iterplan.py:2503-2512`).
   - Only `--stop` calls with those four codes write no report; every other `status` call with a run does.
   - It changes no condition a reader would act on.

2. **N. "each of which fills one stub file with a judgment (a card, …)"** (opening paragraph).
   - A card worker fills one batch stub, `cards/batch-NN.md`, holding up to `card_batch_size` 14 cards (`iterplan.py:941-996`, `thresholds.json`).
   - The text reads as one card per stub.

3. **N. "Five actors … `iterplan-worker` agents … review report; one fresh reviewer on the shared review engine"** (opening paragraph).
   - In code the reviewer is itself an `iterplan-worker`. The `prepare qa` stage registers it as a worker (`iterplan.py:1966-1975`), and `brief.REVIEWER_LINE` says reviewers run on the worker agent's model.
   - The text already lists the review report as something workers fill, so it lists the reviewer twice. That is only a counting choice.

I did not report the sentence "Run every step as … `--run <run dir>` …" (Rules). `intake` has no `--run` for a new run, and `status --stop` can leave it out (`iterplan.py:2513-2523`). The text does not read as covering those two calls, so I found no disagreement to report.

## What held (compared and equal)

- **File table:** I checked it against the folder listing in both directions.
  - It names all 16 refs, 29 `scripts/lib` files, 6 data files, 5 class A templates, 4 prompts, 2 check lists, 6 `build/` templates and `team.example.json`. There are no extras or gaps.
  - The only on-disk items it does not name are `__pycache__/*.pyc` caches.
  - `error-codes.json` holds exactly 38 codes.
  - `journal.py` is the only writer of `apply-journal.tsv` (`journal.py:1-43`; the other `apply-journal.tsv` mentions are reads or output lists).
  - The wave 11 run files each have the writer verb the text names.
  - `team.example.json` is full of `<…>` placeholders, which `config.validate` refuses.
- **Terms and inputs:**
  - `DEFAULT_RUN_ROOT` is `~/.local/state/superclaude/iteration-plan/runs`, and the pointer folder is `~/.local/state/superclaude/iteration-plan/pointers`.
  - `Run` expands `~` and resolves the path. The `dir=` and `run=` rules match `_main`, including `apply --approved` using `run=` for a row count and carrying the run name on a refused call.
  - The five verbs with no handler print only `message=`, and `fmt_value` does the quoting the text describes.
  - The not-built forms (`pull --refresh`, `pairs --new`, `prepare qa` and `check qa` with `--target handoffs` or `refresh`) print `run=` and `dir=` after it.
  - `--session` falls back to `ITERPLAN_SESSION`, then to `session`.
  - `--root` defaults to `.`, and the project agent copy must equal the user copy or the shipped copy. The guard is always under the user's home.
  - `worker --take-over` moves the lock, then restores stubs from the backup. With no `HOME` it stops with `E-ITER-WORKER-STALLED` after the lock has moved.
  - `intake --run … --amend`, and the `--config` default and `--iteration` form, match.
- **Rules:**
  - Exit codes, the `ITERPLAN <verb> <status>` line, the wait line, the `status` block and the `ruling list` rows match.
  - The replacement-worker stall matches both paths and the "neither marks the run stopped" claim.
    - The `worker --end-check` path stalls on a `replaced` row (`workers.py:589-596`, `register_worker` at `:371`).
    - The `check qa` path stalls when two worker ids have held the stub (`iterplan.py:2055-2060`).
  - `ruling approve` takes all four required flags plus optional `--relayed-by`. Every refusal listed in the text exists with the code named:
    - the not-approver, relay and `--relayed-by` checks (`iterplan.py:2245-2260`);
    - the `datetime.fromisoformat` check with `Z` replaced;
    - the exact-line, other-run, `accept-findings` and old-plan-code checks;
    - the stale live read, the blocking-row wait, the review-not-passed check and the missing or old brief.
  - A time with no UTC offset becomes an uncaught `TypeError` in `apply.check_approved` (`apply.py:74-79`), because the live read time has an offset. Nothing catches it, so no `ITERPLAN` line is printed.
  - Stubs start with `Status: incomplete`, and only the checkers and `close()` flip them.
  - The Orca refusal and the `Approved` guard order (account, writer role, approval) match, as does the rule that a value already set is never overwritten.
    - The exceptions are exactly the `move` Iteration and the `assignee-remove` login.
    - `Backlog` is writable only for Status (`writeplan.py:409`).
  - The `clickup_skill` and `publish_skill` defaults live in `config.py`.
  - The resume sentence matches `state.py`: which waves record receipts, how waves 8, 9, 12 and 13 end, and that `status` takes no lock.
- **Wave table:** every "Ends when" cell matched its `ends_N` function.
  - Wave 0: `intake.gather`, whose wait leaves the receipt without a wave.
  - Wave 1: `pull` with `count_agrees`, the board total, and the three files (`ends_1`).
  - Wave 2: `check cards` ok and every card file flipped to `Status: complete` (`ends_2`).
  - Wave 3: every rule the cell lists is in `themes.check_text`, and the buckets file must be flipped to complete.
  - Wave 4: `no-pairs` with no slices file, or `check links` and `apply links` ok, the dry-run repeat-safe test, and the links ledger gate (`ends_4`).
  - Waves 5, 6 and 7: `select`, `assign` and `check map` ok, plus their output files. An unverified owner access still passes, and `E-ITER-NO-OWNER` is raised only when a story has no candidate.
  - Wave 9: PASS, no unresolved strict row, a current subject, and deferred Decision rows counting as "accepted at the cap". The ledger is named by the config slice, `live/plan-facts.tsv` and `keys.tsv` (`qa.loop_hash`).
  - Wave 10: an approval row carries the current plan hash.
  - Wave 11: the newest `apply` receipt that carries an approval id, plan hash equal, every non-dropped row journaled and none in `intent`/`failed`/`drift`, `ready-check` newer than the journal, and the write plan not stale (`state.py:858-913`).
  - Waves 8 and 12: the "not built in this version" record line; wave 13: `record.md` and `result.md`.
  - The gate note matches: only G8, G12, G5 and G10 appear in docstrings, there is no G4, and no code reads a label.
  - The sentence that `live` and `plan-writes` run before the plan review matches `plan_stale` and the candidate parts.
  - Wave 13 reports `partial` while an unbuilt line is present (`closeout.py:250-255, 260-261`).
- **The four waits and the return contract:**
  - The branch-role wait prints one explanation line per role and one `DECISION NEEDED:` line naming `KEY:role` (`intake.py:586-592`, `branches.py:45-54`).
  - The review-cap wait uses `cap_reviews` (default 3) and `ESCALATE` (`qa.py:120-140`, `ledger.py:63-122`), and the wait line names the blocking rows or says none is open.
  - `brief` ends in the approval wait with the exact line.
  - The block has the root key and nine keys in the stated order (`result.md`, `closeout.BLOCK_KEYS`). The outcomes are `complete`, `partial` and `stopped`. The no-block codes are `E-ITER-USAGE`, `E-ITER-NOT-A-PERSON-SESSION` and the two codes whose exit is 5.
  - The driver never raises `E-ITER-NOT-A-PERSON-SESSION`, and there is no `--unattended`.
- **Will Do and Will Not Do:**
  - The `apply --approved` refusal list matches `check_approved` and `project_of`: no approval row, a blocked-by write kind, a stale plan, an unresolved strict row as a wait, an account that is not the writer, and a Project that differs from the one intake recorded. A live read later than the approval is required.
  - `ready-check` is read-only through `ReadOnly`.
  - The lock sentence matches the code (`state.hold`, `take_over`).
  - The command-file sentences about what the command does match the skill and the code: the options, `--take-over` and `--amend-config` needing `--resume`, and the usage stop.

## Not verified / not read

- I did not open `refs/*`, the `tests/` folder, the worker guard script or agent file, or `tsv-schemas.json`.
- I did not read `cards.py`, `workmap.py`, `mapcheck.py`, `planrecord.py`, `render.py`, `tables.py`, `keys.py`, `links.py` or `selection.py` in full. I grepped them for the specific claims, such as the `@@NAME@@` marker, the repeat-safe test, the accounting check and the owner rule.
- I read `snapshot.py`, `assignment.py` and `branches.py` only in the regions the text names.
- I did not verify that `__pycache__/*.pyc` is ignored by the file-table test. The text says a test compares the table with the folder, and I did not check it.
- The Gate labels G1 to G14 beyond the four docstring mentions, and the claim that the error-code rows match `error-codes.json` in the table itself, are outside this region or cannot be read from code.

All files are under `/home/coder/workspaces/worktrees/IronClaude/iteration-plan-build-i2/src/superclaude/`. The text is `skills/sc-iteration-plan-protocol/SKILL.md`, and the main code is `skills/sc-iteration-plan-protocol/scripts/iterplan.py` and `scripts/lib/*.py`.
