sha256 of the file the reader was given: 0235e067d92e3f1a884c69babb1af259c5c47a8ab3230cef57d11fd714dfd33f (SKILL.md); 02b2ea09580b68b302c0a2b91f562ff5f5abeba024d537e7ee867275fd31897a (data/error-codes.json)
reader prompt: ./artifacts/reader-prompts/skill-C-read-7.md

I found no place where the text states something the code contradicts (no A items). I found two places where it omits something the code does (O items), and a few wording notes. Every sentence outside the 38-row error table was read against the code. A file named but not read, or only partly read, is listed at the end.

## Disagreements

**O1. Exit code 3 and exit code 1 are given as the whole rule.**
- Text, line 44: "3 (a GitHub read failed)". Line 125: "Exit codes, shared by every verb: … 1 a check failed (fix the input and rerun) … 3 a GitHub read failed".
- Code:
  - `iterplan.py:685-694` (`_pull`) and `iterplan.py:1750-1756` (`_live`) turn a `SnapshotError` into exit 1. The board second-page spill is raised with exit 3 at `snapshot.py:188-192`, and these two verbs ignore that value.
  - `iterplan.py:2395-2413` makes `apply --approved` exit 1 with `E-ITER-WRITE-FAILED` or `E-ITER-WRITE-DRIFT`.
  - `iterplan.py:2431-2442` makes `ready-check` exit 1 with `E-ITER-WATCH-NOT-READY`.
  - `status` exits 0 on a GitHub read failure (`closeout.py:392-401`).
- What is wrong: the sentence reads as the full rule for exit 1 and exit 3. A GitHub read failure gives exit 1 in `pull` and `live`, and exit 0 in `status`. Exit 1 also covers a write that did not read back, and a story the watcher would skip.
- Line 44 does add "or a write did not read back" to exit 1, but line 125 does not. The error table rows (outside my region) carry the exceptions, so the effect is small.

**O2. Wave 11 "Ends when" does not mention that `apply --approved` ends with exit 1 when anything drifted.**
- The cell says the newest approved apply "ended ok". The code (`state.py:869-875`) requires receipt status `ok`.
- A drift-only run exits 1 (`apply.py:1050-1055`), so the cell is right to require "ok".
- I list this only because the cell does not say that a drift-only run fails the wave. Nothing in the text is contradicted.

## Notes (wording only)

- **N1, line 36.** The quoting rule is stated as "a path with a space, a quote or an equals sign is printed in double quotes". `fmt_value` (`iterplan.py:208-212`) also quotes any whitespace and the empty string. A `message=` value always contains spaces, so it is always quoted. Only the path wording is loose.
- **N2, line 44.** "Run every step as … `<verb> --run <run dir> --session <id>`". The first `intake` call and `status --stop <code>` with no run take no `--run` (`iterplan.py:533-543`, `iterplan.py:2513-2524`). Line 27 states the intake form correctly.
- **N3, line 15.** A worker fills "a card". The card stub is a batch file holding many cards (`iterplan.py:993-996`, `cards/batch-NN.md`).
- **N4, line 108.** "wave 13 then reports `outcome: partial`". Every `status` call computes that outcome, not only wave 13 (`closeout.py:260-261`, `closeout.py:250-255`). A stopped run reports `stopped` instead.
- **N5, line 56.** The text says a test fails on "a file on disk that is not named here". The folder holds `scripts/__pycache__/*.pyc` and `scripts/lib/__pycache__/*.pyc`, which the table does not name. I could not check how that test treats them.

## What held

**Wave table**
- Waves 0 to 13 plus R match `vocabulary.json` `waves`. Waves 8 and 12 are the unbuilt ones (`unbuilt_waves`).
- "Ends when" matches the `ends_N` functions:
  - Wave 1 matches `state.py:782-789` (`pull` ok with `count_agrees`, plus the three files).
  - Wave 2 matches `state.py:792-796`.
  - Wave 3 matches `state.py:799-806`.
  - Wave 4 matches `state.py:809-827` (no-pairs, `check links` and `apply links` ok, dry-run changes no file, links ledger).
  - Waves 5 to 7 match `state.py:830-839`.
  - Waves 8 and 12 end by their record line (`state.py:842-843`, `916-917`).
  - Wave 9 matches `ledger_gate` (`review.py:323-326`) and `qa.loop_hash` (`qa.py:89-99`): the config slice, `live/plan-facts.tsv` and `keys.tsv` for the plan.
  - Wave 10 matches `state.py:850-855`.
  - Wave 11 matches `state.py:858-913` in every detail. That covers the newest apply with an approval id, journal states, the strictly newer `ready-check.md`, journal-less runs and the stale check.
  - Wave 13 matches `state.py:920-924`.
- The wave 3 rule list matches `themes.check_text` (`themes.py:205-305`). That covers one feature and one reason per theme, the size limit of 24 (`link_slice_size`), evidence on every edge, a `partial` edge needing scope, a `conditional` edge needing a condition, no cycle, and edge ends being keys of this run.
- The wave 0 cell matches `intake.gather` (`intake.py:454-473`).
- The wave 1 count rule matches `snapshot.pull` (`snapshot.py:222-256`).
- The wave 6 cell matches `assignment.assign` (`assignment.py:198-207`, `298-300`).
- Gate note: only G8, G12, G5 and G10 appear in docstrings, there is no G4, and no code reads a label.
- Line 108 matches: the plan candidate includes `apply-plan.tsv` (`qa.py:146-155`).
- Unbuilt-wave lines match `UNBUILT_LINE` and `ensure_unbuilt_lines`.

**Inputs table and terms**
- Run root default and `DEFAULT_RUN_ROOT`: `config.py:21`, `config.py:528`.
- `dir=` is printed by every verb that has a run (`iterplan.py:411-415`).
- The five verbs with no handler are exactly the unregistered ones. They print only `message=` (`iterplan.py:320-338`).
- The not-built forms of `pull --refresh`, `pairs --new` and `--target handoffs` or `--target refresh` print `run=` and `dir=` after `message=` (`iterplan.py:672-676`, `1237-1244`, `1876-1880`, `2013-2016`, `qa.py:55-59`).
- The `apply --approved` `run=` count and the run-name-on-refusal behaviour match `iterplan.py:2394-2401` plus `setdefault`.
- `worker --take-over`:
  - It moves the lock first (`state.py:195-201`).
  - It then restores stubs for `started` rows only (`workers.py:599-616`).
  - With no `HOME` it stops with `E-ITER-WORKER-STALLED` after the lock has moved (`workers.py:51-57`, `604`).
  - It does not need `--wave` (`iterplan.py:839-848`).
- `--session` default order matches `iterplan.py:240-242`.
- `--root` handling matches `workers.preflight` (`workers.py:131-213`): a project copy must be byte-identical to the user copy or the shipped copy, and the guard always comes from the user hooks folder.
- `status --run` result line carries `wave=` and `next=` (`iterplan.py:2538-2547`), and `status/<stamp>.md` says where the run resumes (`closeout.py:417-421`).

**Rules**
- Exit-code list on line 44.
- `ruling list` prints its rows before the `ITERPLAN` line (`iterplan.py:494-503`).
- Replacement-worker rules:
  - `WORKER_WAVES = (2,3,4,9)` (`workers.py:23`).
  - `failed_jobs_stall` (`workers.py:589-596`).
  - `register_worker` raises `E-ITER-WORKER-STALLED` on a stub that already has a `replaced` row (`workers.py:371-374`).
  - `check qa` stops when two worker ids have held the stub (`iterplan.py:2055-2060`), and new ids get an `-r<n>` suffix (`iterplan.py:1943`).
  - Neither path marks the run stopped.
- Stub rule: the `Status: incomplete` first line and the checker flips are in `cards.py:428-447`, `iterplan.py:2073-2081` and `closeout.py:478-490`. Whole-built files (`PLAN.md`, overviews, brief, `result.md`, status, apply files, `ready-check.md`) carry no status line.
- Approval refusals match `_approve` (`iterplan.py:2242-2352`) and `brief.parse_line` (`brief.py:454-520`):
  - not the approver, relay without a name, and `--relayed-by` on chat;
  - `--at` that `datetime.fromisoformat` cannot read;
  - a line that is not the exact line, another run, or a bad `accept-findings` token;
  - an old plan code or a missing or old brief;
  - a stale plan;
  - blocking rows;
  - a review that has not passed, with the rule for naming every open Decision row.
- Naive `--at` crash: it passes the check at `iterplan.py:2262`. `apply.py:79` then compares the naive time with the aware `read_at`, which raises `TypeError`. `_main` catches only `UsageError` and `KNOWN_ERRORS`, so there is no `ITERPLAN` line. The live read stores `read_at` with a Z suffix (`live.py:370`).
- Write scope:
  - The only overwrites are the `move` ruling's Iteration (`writeplan.py:483-522`) and `assignee-remove` rulings (`writeplan.py:274-300`).
  - `Backlog` counts as unset only for Status (`writeplan.py:409`).
  - `Approved` is written only through `set_approved` (`gh.py:556-564`, `758-774`), and the guard checks the account, then the writer's role, then the approval (`gh.py:667-682`).
- Resume receipts and lock: waves 0 to 7, 10 and 11 record hashes (`iterplan.py` register calls). `status` takes no lock (`needs_run=False`). `status --final` releases the lock (`closeout.py:478-490`, `state.py:204-207`). The other verbs need the lock (`state.py:179-192`).
- `publish_skill` and `clickup_skill` come from config with defaults (`config.py:535-547`). The gh wrapper refuses anything naming `orca` (`gh.py:122-127`, `407-408`).
- The command file agrees with the claims about the worker stop (`iteration-plan.md:91`), `--config` refused with `--resume`, `--status` needing no lock, and no `--unattended` option. No driver code raises `E-ITER-NOT-A-PERSON-SESSION` (grep shows only the `NO_BLOCK` tuple and a docstring).

**Waits, return contract, files**
- The four waits:
  - The branch-role wait prints one explanation line per role, then one `DECISION NEEDED:` line naming `repo:role` (`intake.py:586-592`, `branches.py:45-54`).
  - The review-cap wait matches `qa.check_cap` (`qa.py:120-140`), with cap 3 or the ledger's `cap_reviews`, or last decision ESCALATE.
  - `refuse_while_blocking` (`review.py:399-411`) is used by `brief`, `ruling approve` and `apply`.
  - The approval wait text is at `iterplan.py:2203`.
- The result block has the root key and nine keys in the stated order (`templates/build/result.md`, `closeout.py:30-40`). The no-block codes are `E-ITER-USAGE`, `E-ITER-NOT-A-PERSON-SESSION` and the exit-5 codes `E-ITER-ROLE-UNRESOLVED` and `E-ITER-REVIEW-CAP` (`closeout.py:42`, `65-72`). The outcome words are complete, partial and stopped.
- File table, in both directions:
  - 16 refs, 6 data files, 29 `scripts/lib` files, 1 driver, and all templates match the folder listing.
  - `error-codes.json` holds 38 codes.
  - `journal.append` is the only writer of `apply-journal.tsv` (`apply.py:361`).
  - `ready-check` reads GitHub only, through `ReadOnly` (`readycheck.py:93-99`).
  - `@@NAME@@` is the prompt marker (`cards.py:149`).
  - `team.example.json` is refused as it stands: `<...>` placeholders are refused (`config.py:47-49`) and `project_number` must be at least 1 (`config.py:234`).
- Wave 11 run files and their writers: `apply-dry.md`, `apply-log.md`, `restricted-writes.md` and `ready-check.md` are written as the text says (`apply.py:270`, `apply.py:275-280`, `apply.py:945`, `readycheck.py:386`).

## Not verified or not read in full

- The sentence that a test compares the file table with the folder, and the claim about what the worker guard script does with a `~` path. The guard script and the tests were not opened.
- "once built it ends with its own `DECISION NEEDED:` line" (wave 12), which is about unbuilt behaviour.
- `refs/*.md` content (for example "`refs/cards.md` lists every cause").
- The gate labels G1 to G14 (no code reads them).
- Source files not read, or read only in part:
  - `cards.py`, `links.py`, `selection.py`, `workmap.py`, `mapcheck.py`, `planrecord.py`, `render.py`, `tables.py` and `keys.py`.
  - `snapshot.py`, `live.py` and `gh.py`: only parts (`gh.py` lines 1-130 and 388-775).
  - `tsv-schemas.json`: only its table names. The "table columns" description was not checked column by column.
- `src/superclaude/cli/review/ledger.py`. I relied on the ledger fields that `qa.py` and `review.py` read.
- Internal rules of `check cards`, `select` and `check map`, which the "Ends when" cells name only by verb.

Files read, all under `/home/coder/workspaces/worktrees/IronClaude/iteration-plan-build-i2/src/superclaude/`:
- `skills/sc-iteration-plan-protocol/SKILL.md`
- `skills/sc-iteration-plan-protocol/scripts/iterplan.py`
- `skills/sc-iteration-plan-protocol/scripts/lib/closeout.py`, `state.py`, `workers.py`, `config.py`, `apply.py`, `brief.py`, `qa.py`, `review.py`, `intake.py`, `themes.py`, `writeplan.py`, `readycheck.py`, `journal.py`, `rulings.py`, `branches.py`
- `skills/sc-iteration-plan-protocol/data/error-codes.json`, `vocabulary.json`, `thresholds.json`, `release-pieces.json`, `qa-reads.json`
- `skills/sc-iteration-plan-protocol/templates/build/result.md`, `team.example.json`
- `commands/iteration-plan.md`
