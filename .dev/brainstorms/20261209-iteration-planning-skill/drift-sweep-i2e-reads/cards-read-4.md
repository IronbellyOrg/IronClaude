sha256 of the file the reader was given: a565b4ff22f085d7b2c6efb7f0323290734fa39afab8aab4415666fb5ad89c39
reader prompt: ./artifacts/reader-prompts/cards-read-4.md

**Result: no statement in the text is wrong (no A rows). I found one omission (O) and three wording notes (N).** I read the whole of every function the text names, and I did not edit or run anything.

## Disagreements

**O1. The wave start inside `prepare` is not described (low impact; the text does not claim completeness).**
- Text, step 1: "writes the inputs, stubs and prompts batch by batch and registers one worker per batch after all of them are written."
- Code: `iterplan.py:1025-1040` writes `manifest.tsv` and records the stubs in state. It then calls `workers.start_wave` (`iterplan.py:1029`) before any `register_worker`.
- `start_wave` (`workers.py:235-275`) does four things the text does not mention at this step:
  - It runs the preflight a second time.
  - It calls `state.check_install` against the recorded install hashes.
  - It records the install hashes.
  - It makes the wave snapshot and a backup copy of the run files.
- `check_install` (`state.py:687-705`) can raise `E-ITER-OVERWRITE-REFUSED` (exit 4) and mark the run stopped. In `prepare` that happens after the inputs, stubs, prompts and `manifest.tsv` are written and before any worker is registered.
- The Stops paragraph does list "installed ... differ from what the run recorded" as a cause. Step 1 never ties it to `prepare`, though it describes the other `prepare` failures in detail.

## Notes (N)

- **N1.** "The newest `check cards` call exited 0" (Ends when) is slightly off.
  - `ends_2` (`state.py:792-796`) uses `latest(run, "check cards", 2)` (`state.py:536-541`), which looks only at receipts that carry wave 2.
  - `_finish` (`iterplan.py:291`) gives a receipt a wave only for exit 0 or 1. A newer call that ended with exit 2 or 4 has no wave, so it is not "the newest" for this test.
  - A later refused call therefore does not undo the end of the wave.
- **N2.** "for `worker` no `--wave`" (Left out, `E-ITER-USAGE`) has an exception.
  - `--take-over` returns at `iterplan.py:839-848`, before the `--wave` check at `iterplan.py:849-850`.
  - The Repair paragraph also shows `worker --take-over` with no wave.
- **N3.** "`E-ITER-RUN-NOT-FOUND` (... no run folder ...)" also covers a folder with no `state.json` (`state.py:111-112`).

## What held (compared, no disagreement)

**Step 1, `prepare`**
- A missing snapshot or missing `keys.tsv` gives `E-ITER-SNAPSHOT-COUNT`, status `failed`, exit 1 (`iterplan.py:926-928`, `656-665`).
- Issues are taken from `keys.tsv` rows that are open and in scope (`iterplan.py:929-934`).
- Comments are read with all pages and three tries, ending in `E-ITER-GH-READ` with exit 3 (`cards.py:62-75`, `gh.py:24`, `288-315`).
- The body is cut at `BODY_CHARS` with no note (`cards.py:117`).
- The comments are joined in GitHub's order and cut at `COMMENT_CHARS` with a note (`cards.py:69-75`).
- `check cards` has no existence check for a linked comment (`cards.py:237-246`).
- File names and the worker id rule:
  - Inputs are `inputs/<key>.md`, stubs `cards/batch-NN.md`, prompts `prompts/<id>.md`.
  - The worker id is `card-NN`, or `card-NN-r<k>` with `k` the count of ids that ever held the stub, whatever the row state and with or without `--rebuild` (`iterplan.py:998-1000`, `workers.py:636-642`).
- Grouping is by key prefix in sorted order, then issue number, cut at `card_batch_size` (14), and a batch never mixes repositories (`cards.py:34-44`).
- With no open in-scope issue, `prepare` writes no `manifest.tsv` and returns before the preflight (`iterplan.py:935-938`). `check cards` then reports "manifest.tsv is missing or empty: run prepare first" (`cards.py:375-376`). The wave never ends, because `ends_2` needs an ok `check cards`.
- Order inside `prepare`: preflight, overwrite check per stub, reset of wave 2 rows when any exist, then writes batch by batch, then registration (`iterplan.py:938-1040`).
- Overwrite check (`state.py:640-659`):
  - A stub that exists and has a `started` or `filled` row refuses with exit 4 unless `--rebuild`.
  - Stubs whose rows are all `abandoned` or `replaced` are overwritten without `--rebuild`.
  - A second plain `prepare` is refused because every worker is registered as `started`.
- `reset_wave` (`workers.py:619-633`):
  - It abandons `started` and `filled` rows of wave 2.
  - It drops the pointer files and the start record, and deletes no row.
- A comment read failing mid-loop leaves the earlier files written, writes no manifest this call, and registers no worker. A leftover manifest from an earlier call stays.
- The preflight causes (`workers.py:131-213`, `79-114`):
  - `HOME` unset or empty, the guard script absent or not an executable file, and `jq`, `realpath`, `find` or `timeout` missing.
  - `realpath -m` not accepted, not runnable, or timed out.
  - A project copy of the agent that matches neither the user-level copy nor the shipped copy, including when neither exists.
  - A plugin-only copy, or no copy at all.
  - Front matter not wrapped by `---` lines, tools not exactly Read, Grep, Glob and Edit, an extra or repeated key, no `hooks` key, a hooks block that is not the guard hook, or a copy that cannot be read.
- `templates/prompts/prompt-card.md` is the prompt template.
- The 21 card fields match `vocabulary.json` `card_fields`.
- The areas and capability tags come from the team file (`iterplan.py:1011-1016`).

**Step 3, `check cards`**
- The five file checks run in the stated order, and a file that fails one gets no card check (`cards.py:396-419`).
- The card checks:
  - Machine lines are checked for presence, and card fields for presence and non-empty, with early return (`cards.py:254-263`).
  - The repository comes from the key's repository (`cards.py:264-272`).
  - The 8 closed-list fields match the code (`cards.py:273-287`).
  - The link fields use the `keys.tsv` plus `known.tsv` set, and the card's own key is refused there (`cards.py:223-234`, `387-391`).
  - `overlap-candidates` does not refuse the card's own key (`cards.py:290-302`).
  - The gate kind is checked before the colon and the text after it (`cards.py:303-311`).
  - `area` and `needs` are checked against the team file (`cards.py:312-321`).
  - Open questions have three non-empty parts, a vocabulary kind, the answered-link regex, and the gate-kind rule with `question_answers` equal to `not-now` and `issue-owner-decides` (`cards.py:322-352`, `vocabulary.json`).
- Flip rules:
  - No flip happens if any problem exists (`iterplan.py:1075-1082`).
  - Each file flips only after `quiet_seconds` (90) with no change (`state.py:760-762`).
  - A `deadline` label appears when the file has not changed since the current worker's start and 20 minutes have passed (`state.py:754-759`).
  - A stub with no `started` or `filled` row has no deadline (`iterplan.py:1054-1068`).
  - The waiting result carries `waiting`, `why` and `file` with exit 1 (`iterplan.py:1088-1100`).
  - A worker-set or edited `Status: complete` is reset to `Status: incomplete`, and `why` says "a worker flipped the status itself" (`cards.py:437-443`, `iterplan.py:1089-1093`).
  - The reset only happens on a call with no problems.

**The worker loop and Repair**
- Repair paragraph:
  - `prepare --rebuild` backs up each started stub, rewrites the stubs and registers new workers.
  - `--take-over` moves the lock and abandons `started` rows of any wave.
  - `--take-over` restores their stubs and starts nothing (`workers.py:599-616`, `state.py:195-201`).
- The `worker --end-check` order and result fields:
  - The install check comes first, then the foreign-change check.
  - Either raises exit 4 before any job is judged, and only the install stop marks the run stopped.
  - Then the guard-log and stub checks run.
  - A failed job gives exit 1 with `wave`, `filled`, `failed`, `worker` and `why` (`workers.py:465-586`, `iterplan.py:851-868`).
- Replacement argument rules (`workers.py:304-431`):
  - The id pattern, a new id, and a new prompt name per stub and per wave record.
  - The stub must be in the wave snapshot and start with `Status: incomplete`.
  - Argument refusals are exit 2.
  - A stub with a `replaced` row stalls with exit 4.
  - Only `started` and `filled` rows become `replaced`.
- The `replaced` row is the only count on the cards path (`workers.py:589-596`, `371-374`), and `--rebuild` stalls at that batch's registration.
- A restart after `--take-over` does not use up the replacement.
- The two `replaced` tests are generic across waves 3, 4 and 9.
- The extra id-count test in `check qa` (`iterplan.py:2055-2060`, two or more ids stall).
- A second failure after the replacement ends with exit 4.

**Stops and Left out**
- The worker-stalled causes (`workers.py:47-48`, `330`, `481`, `594`).
- The `E-ITER-OVERWRITE-REFUSED` causes and the stopped-run rules (`state.py:179-192`, `716-723`, `iterplan.py:394-400`). `status` has `needs_run=False`, so it is not refused (`iterplan.py:2551`).
- `E-ITER-RUN-LOCKED` and `E-ITER-GH-READ`.
- A `config.lock.json` that is not readable JSON gives `E-ITER-RUN-NOT-FOUND` (`iterplan.py:199-204`).
- A `ConfigError` is not a `ValueError`, so a config that does not validate gives `E-ITER-CONFIG-INVALID` with exit 2 (`config.py:90-102`).
- Table and key errors have no `code` and `exit_code` 1, so their line shows `E-ITER-USAGE` with exit 1 (`tables.py:20-24`, `keys.py:16-22`, `iterplan.py:309-317`).
- The `@@` marker failure is `failed` with exit 1 and no code, after the first batch's inputs and stub are written and before any registration (`iterplan.py:1019-1020`).

## Not verified

- The claim that the refs of waves 3, 4 and 9 point to this loop, and the "worker rule of `SKILL.md`".
- "gate G2".
- That wave 4 and 9 map to the links and plan reviewer targets (the `_qa_round` code was not in the assigned set).
- `snapshot.load_current`, which I did not read.
- The contents of `templates/card-file.md` and `templates/prompts/prompt-card.md`.
