sha256 of the file the reader was given: a7f39c2fe548353a60fcd78fa802d43b4bd6240898e7edcedd04042a88205668
reader prompt: ./artifacts/reader-prompts/cards-read-6.md

Two real disagreements (one A, one O) and four wording notes. Everything else in `cards.md` held against the code.

## Disagreements (A and O)

**1. A (low impact). "Ends when": "The newest `check cards` call exited 0".**
- Code: `state.py:792-796` (`ends_2`) uses `_ok(run, "check cards", 2)`, which calls `latest(run, verb, 2)` (`state.py:536-541, 766-768`). `latest` keeps only receipts whose `wave == 2`.
- `iterplan.py:291` sets a receipt's wave only when the exit code is 0 or 1. A call that ends with exit 2, 3, 4 or 5 is written with wave `None`.
- So a newer `check cards` call that errors out (for example config invalid, exit 2) is not "the newest" for the gate. The newest wave-2 receipt, a pass or a failed check, decides.
- The text reads as if any later non-zero call undoes the gate. The code only counts calls that exited 0 or 1.

**2. O (low impact). Left-out list: "for those two and for `worker` (except `--take-over`) no `facts.json`" under `E-ITER-RUN-NOT-FOUND`.**
- For `check cards` and `worker` this holds at the start of the call (`iterplan.py:1073`, and `_config_path` at `iterplan.py:852/877`).
- For `prepare` the code first reads `facts.json` at `iterplan.py:1029`, via `_config_path(ctx)` in the `start_wave` call. That comes after:
  - the reset of the wave 2 worker rows (`iterplan.py:945`);
  - all inputs, stubs and prompts (`iterplan.py:961-1024`);
  - `manifest.tsv` (`iterplan.py:1025`).
- With no snapshot, or no open in-scope issue, `prepare` returns earlier and never needs `facts.json` (`iterplan.py:927-936`).
- The text names the condition but reads as a refusal at the start. For `prepare` it comes late, after the files are written.

## Notes (N)

- **N1.** Step 1: "With no open in-scope issue it writes nothing". The wave's files are untouched. The driver still writes a record line and an ok wave-2 receipt for the call (`iterplan.py:281-306`, `936`).
- **N2.** Step 2 shows `worker --wave <n> --end-check --root <checkout>`. The end check never uses `--root`. It takes the agent, guard and config paths from the wave start record and `facts.json` (`workers.py:497-503`, `iterplan.py:852`). The flag is accepted and ignored.
- **N3.** "the groups in the order of the repository keys". The code sorts the key strings alphabetically (`cards.py:40`), not in team-file order. That is a literal reading of "order of the keys", so I report it only as wording.
- **N4.** "`E-ITER-CONFIG-INVALID` ... `prepare` and `check cards` only" is true for the verbs of this wave. Other waves' verbs also call `ctx.config()`, for example `pull` and `carryover`.

## What held (compared and equal)

**Step 1, `prepare`**
- Snapshot refusal: `E-ITER-SNAPSHOT-COUNT`, exit 1, when there is no snapshot or no `keys.tsv` (`iterplan.py:927-928, 656-665`).
- Issue selection: open issues in an in-scope repository, taken from `keys.tsv` (`iterplan.py:930-934`).
- Comment reading:
  - every page, with 3 tries and then `E-ITER-GH-READ` exit 3 (`cards.py:62-75`, `gh.py:24, 288-315`);
  - the body is cut at `BODY_CHARS` (20000) with no note, and the joined comments at `COMMENT_CHARS` (2000) with a note, unsorted (`cards.py:25-26, 73-75, 117`);
  - `check cards` does not test that a linked comment exists (`cards.py:237-246`).
- Files written:
  - the inputs are written one issue at a time as its comments are read;
  - one stub per batch, one prompt per batch, then `manifest.tsv` (`iterplan.py:961-1025`).
- Worker id `card-NN` or `card-NN-r<k>`, with `k = len(worker_ids_for)` over every row in any state (`iterplan.py:998-999`, `workers.py:636-642`).
- Grouping and batch size (`cards.py:34-44`; `thresholds.json` `card_batch_size`):
  - key-prefix groups, issue number order inside each group, batches of at most 14, never mixed across repositories;
  - batch numbers run across the groups.
- Early exit: it returns `ok` with 0 batches before the preflight and writes no manifest, so `check cards` fails with "run prepare first" and `ends_2` cannot hold (`iterplan.py:935-936`, `cards.py:375-376`).
- Order of work: preflight, then the per-stub overwrite check (`check_overwrite`: file exists and a `started` or `filled` row, `E-ITER-OVERWRITE-REFUSED` exit 4 without `--rebuild`, backup with it), then the wave 2 reset (`iterplan.py:938-945`, `state.py:640-659`).
  - The reset (`workers.py:619-633`) turns started or filled rows into `abandoned`, drops the pointers and the start record, and deletes no row.
  - A second plain `prepare` is refused because the first one registered its workers as `started`.
  - A stub whose workers are all `abandoned` or `replaced` is overwritten without `--rebuild`.
- The wave start (`workers.py:235-275`):
  - the preflight runs again;
  - `check_install` compares the six hashes (scripts, data, templates, agent, guard, config), only if a baseline exists, and marks the run stopped on a difference;
  - `record_install` then records the current hashes;
  - the snapshot with backups is made;
  - workers are registered after that.
- A comment read that fails stops the call:
  - after the reset;
  - after the inputs, stubs and prompts written so far;
  - with no manifest written by that call and no worker registered.
- Preflight causes (`workers.py:131-213`, `79-114`), all `E-ITER-WORKER-STALLED` exit 4:
  - `HOME` unset or empty;
  - guard script absent or not an executable file;
  - `jq`, `realpath`, `find` or `timeout` missing;
  - `realpath -m` failing, not runnable, or timing out;
  - project copy not byte-equal to the user or shipped copy, including when neither exists;
  - plugin-only copy, or no copy;
  - front matter not wrapped by `---`, a tools set other than Read, Grep, Glob and Edit, an extra or repeated key, no `hooks` key, or a hooks block that is not the guard block;
  - copy unreadable.
- `card_fields` has exactly 21 entries, and the prompt template path is `templates/prompts/prompt-card.md` (`iterplan.py:958`).
- The vocabulary words go into the prompt, and areas and capability tags come from the team file (`iterplan.py:1010-1017`).

**Step 3, `check cards`**
- The file checks run in the stated order of five, and a file that fails one gets no card check (`cards.py:395-419`).
  - Existence, then a fill marker, then the recorded stub, then the text outside the markers (the first-line flip is the one difference allowed), then the card set.
- Per card:
  - the four machine lines must be present, and each card field must be present and non-empty, with an early return (`cards.py:254-263`);
  - the repository must match the key's repository (`cards.py:265-272`);
  - the 8 closed-list fields are checked against the vocabulary (`cards.py:273-287`);
  - `hard-depends-on`, `blocks` and `soft-related` accept `none` or known keys from `keys.tsv` or `known.tsv`, not the card's own key;
  - `overlap-candidates` uses `key:type`, with the own key allowed (`cards.py:288-302`);
  - `gate` has a kind before the colon, and text after it unless the kind is `none` (`cards.py:303-311`);
  - `area` and `needs` are checked against the team file (`cards.py:312-321`);
  - `open-questions` has three non-empty parts with the dash optional, a kind from the vocabulary, the `answered` link regex tied to the card's own issue, and the gate rule with `question_answers` = `not-now` and `issue-owner-decides` (`cards.py:322-352`; vocabulary lines 187-196).
- Flip and wait behaviour (`iterplan.py:1083-1100`, `cards.py:425-451`, `state.py:747-762`):
  - no flip unless there are no problems, and a file flips only once quiet for 90 seconds;
  - the `deadline` and `changing` labels, with the deadline test `mtime <= started_at` and `worker_deadline_minutes` (20) after the start;
  - no deadline without a `started` or `filled` row;
  - exit 1 with `waiting`, `why` and `file`, and every waiting file in `errors`;
  - an untrusted `Status: complete` is reset to `incomplete`, `why` says "a worker flipped the status itself" when the first waiting file is that one, and this happens only after the checks pass.
- A failed check prints `problems` and `first`, and `errors` holds every problem.

**Repair**
- `prepare --rebuild` backs up each started stub, rewrites the stubs and registers new workers.
- `worker --take-over` (`workers.py:599-616`, `iterplan.py:839-848`):
  - moves the lock;
  - restores the stub of each `started` job in any wave from its backup;
  - marks that job `abandoned`;
  - starts nothing.

**The worker loop**
- `<n>` values: waves 2, 3 and 4, and `TARGET_WAVE` links=4, plan=9 (`qa.py:26`).
- End check order (`workers.py:465-586`, `iterplan.py:851-874`):
  - install check first, which marks the run stopped;
  - then the foreign-change check, which restores changed files, reports new files, and stops with `E-ITER-OVERWRITE-REFUSED` exit 4 without marking the run stopped;
  - then the guard log and the stub comparison per job;
  - pointers removed;
  - exit 1 with `wave`, `filled`, `failed`, `worker` and `why`.
- Replacement rules (`workers.py:304-431`):
  - id regex of 1 to 64 characters, and the id must be new in the run;
  - the prompt must be a new name inside the run folder and unused for that stub since the wave record;
  - the stub must be one the wave started with, and must still start with `Status: incomplete`;
  - refusals before any change exit 2 with `E-ITER-RUN-NOT-FOUND`;
  - a stub with a `replaced` row stalls with exit 4;
  - the earlier job is marked `replaced` and the stub is restored from the backup.
- Replaced-row counting (`workers.py:589-596`):
  - the end check stalls only when a `replaced` row exists, otherwise exit 1;
  - registration stalls the same way, and a `prepare --rebuild` stops at that batch's registration after the earlier batches are registered;
  - a restart after `--take-over` does not use up the replacement, because the job is `abandoned`, not `replaced`;
  - these tests are wave-agnostic;
  - `check qa` adds the third test counting worker ids, with `>= 2` stalling (`iterplan.py:2055-2060`);
  - no other `worker_ids_for` caller is a test (`iterplan.py:998, 1142, 1324, 1942` are naming).

**Stops and left-out lists**
- Stops (`state.py:179-192, 195-201, 687-723`; `workers.py:47-48, 330, 481`):
  - `E-ITER-WORKER-STALLED` exit 4, including a wave with no start record;
  - `E-ITER-OVERWRITE-REFUSED` and the marked-stopped behaviour, where every later verb refuses with the same code except `status` (registered `needs_run=False`, `iterplan.py:2551`) and `worker --take-over` also refuses;
  - the lock is checked before the stopped flag;
  - `E-ITER-RUN-LOCKED` exit 4, including the no-lock case for `--take-over`;
  - `E-ITER-GH-READ` exit 3 from `prepare` only.
- Left out:
  - `E-ITER-USAGE` exit 2, including the `worker` rules;
  - `E-ITER-RUN-NOT-FOUND` exit 2 for the run folder, `state.json`, `config.lock.json` (missing or not JSON) and refused `worker` arguments;
  - `E-ITER-CONFIG-INVALID` exit 2: `ConfigError` is not a `ValueError`, so a config that fails validation is not mistaken for unreadable JSON;
  - the `@@` prompt failure: exit 1, no code, at the first offending batch, before any worker is registered (`cards.py:147-153`, `iterplan.py:1019-1020`);
  - table and key errors: exit 1 with code `E-ITER-USAGE` (`tables.py:20-24`, `keys.py:16-22`, `iterplan.py:309-317`).
- `workers.tsv` states are exactly `started`, `filled`, `replaced` and `abandoned` (`tsv-schemas.json:241-247`).

## Not verified

- `snapshot.load_current` and what the "wave 1 snapshot" holds (`lib/snapshot.py` was not in the list).
- The templates `prompt-card.md` and `card-file.md`: placeholders, fill markers, and the order of the card field lines.
- The guard script's runtime behaviour, and that `GUARD_HOOKS_BLOCK` matches the shipped agent file (the code comment says a drift test checks it).
- The SKILL.md worker rule, the "all together" start in loop step 1, and `refs/review.md`.
  - For `check qa` I read only the worker-id count at `iterplan.py:2055-2060`.
- Whether `gh.read` could raise `E-ITER-REPO-REFUSED` or an uncaught JSON error on the comments read. The configured repository path passes validation, so I treat it as unreachable and did not trace it.
- "Gate G2": I confirmed only that `SKILL.md:92` labels wave 2 as G2.
- `closeout` and the rest of the `status` flow beyond `needs_run=False` and the absence of a lock hold.

Files read, all under `/home/coder/workspaces/worktrees/IronClaude/iteration-plan-build-i2/src/superclaude/skills/sc-iteration-plan-protocol/`:
- `refs/cards.md`
- `scripts/iterplan.py` (lines 1-430, 640-1110, 2008-2095, 2459-2556)
- `scripts/lib/cards.py`
- `scripts/lib/workers.py`
- `scripts/lib/gh.py`
- `scripts/lib/state.py`
- `scripts/lib/keys.py`
- `scripts/lib/tables.py`
- `scripts/lib/config.py` (lines 1-130, 215-415)
- `data/thresholds.json`
- `data/vocabulary.json` (lines 70-200)
- `data/tsv-schemas.json` (lines 225-265)
