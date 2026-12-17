sha256 of the file the reader was given: b37ce4897498db3e67726f6a35847e01de6ccdfc4cee02a61497b818e0055ad3
reader prompt: ./artifacts/reader-prompts/cards-read-9.md

**Disagreements (A and O)**

I found none. Every sentence of `refs/cards.md` that I could read against the code agreed with it, including the order of steps, the exit codes, the error codes and the counts.

**Notes (N, wording only)**

1. N. Text: "(whitespace collapsed, backticks and angle brackets turned to spaces, square brackets to round ones, control characters dropped) and cut at `WORKER_TEXT_CAP`".
   - Code: `lib/render.py:36-43, 49-66`, called from `lib/cards.py:209, 215`.
   - `untrusted_title` also drops format, surrogate, private-use and line/paragraph-separator characters, not only control characters.
   - A cut line ends in `...` (`t[: cap - 3].rstrip() + "..."`).
   - Nothing a reader would act on changes. The parenthesis is a description, not a complete list.

2. N. Text: "so a failed preflight stops it" in step 3 of the loop, which says "the preflight of step 1".
   - Step 1 of the worker loop only starts workers. The preflight is described in step 1 of the numbered list above it (`prepare`).
   - Code: `scripts/iterplan.py:875-877` runs `start_wave`, which runs `preflight` (`workers.py:250`). The behaviour itself is as the text says.

3. N. Text: "a stub must have been recorded for it (a worker wave was started)".
   - Code: `cards.py:356-364`.
   - The recorded stub is found only when the wave 2 start record exists and the backup folder holds a file for that stub. A start record alone is not enough. A missing backup file gives the same "no recorded stub" problem.

4. N. Text: `worker --take-over` "puts the stub of each job still `started` ... back to what the driver wrote".
   - Code: `workers.py:609-614`.
   - The stub is restored only when the wave's start record exists and its backup has that file. The job is marked `abandoned` either way.

**What I compared and found equal**

Step 1, `prepare` (`iterplan.py:923-1051`, `cards.py`, `workers.py`, `gh.py`, `state.py`):
- Without a snapshot it returns exit 1 with `E-ITER-SNAPSHOT-COUNT` (`iterplan.py:656-665, 927-928`).
- Issues come from `keys.tsv` rows with state `open` in an in-scope repository.
- Comments are read with `--paginate --slurp`, flattened, in GitHub's order, with no sort.
- A read that fails three times gives `E-ITER-GH-READ`, exit 3 (`gh.py:24, 288-315`).
- The body is cut at `BODY_CHARS` with no note. Comments are cut at `COMMENT_CHARS` with a "[cut at ...]" note.
- Inputs are written as each issue's comments are read.
- Grouping is by repository key prefix, sorted, and each group is in numeric issue order. Batches hold at most 14 (`card_batch_size`). Batches never mix repositories. Batch numbers run across the groups in that order.
- The worker id is `card-NN`, or `card-NN-r<k>` where `k` is the number of distinct worker ids that ever held the stub, whatever their state and whether or not `--rebuild` was given (`workers.py:636-642`, `iterplan.py:998-999`).
- With no open in-scope issue it returns before the preflight and writes no `manifest.tsv`.
- Order: preflight, then overwrite check of each stub, then reset of wave 2 rows, then inputs/stubs/prompts per batch, then `manifest.tsv`, then `start_wave`, then registration of one worker per batch.
- The overwrite check refuses only when the stub file exists and a row for it is `started` or `filled`, and `--rebuild` is not given. Registration happens as `started`, so a second plain `prepare` is refused. Stubs whose workers are all `abandoned` or `replaced` are overwritten.
- The reset turns `started` and `filled` rows to `abandoned`, drops the wave's pointers and start record, and deletes no row. It runs only when any wave 2 row exists, in any state.
- `start_wave` runs the preflight again, compares the installed hashes only if the run recorded any, and marks the run stopped on a difference. The hashes cover scripts, data, templates, agent, guard and team file. The new hashes are recorded and the snapshot with backups is made.
- A comment read failure stops after the reset and after the inputs, stubs and prompts written so far. No worker is registered, and an old `manifest.tsv` is left in place.
- Every preflight cause listed in the text matches `workers.py:79-114, 131-213`: `HOME` unset or empty, the guard not an executable file, `jq`, `realpath`, `find` or `timeout` missing, `realpath -m` not working (including not runnable or timing out), a project copy that differs from both the user and shipped copies, a plugin-only copy, no copy at all, the front-matter and tools and keys and hooks rules, and an unreadable copy.
- The prompt template path, the 21 `card_fields` (counted in `vocabulary.json:75-97`), and the areas and capability tags coming from the team file all match.

Step 3, `check cards` (`cards.py:249-353, 367-451`, `iterplan.py:1071-1107`):
- The five per-file checks run in the stated order and a failing file gets no card check.
- The manifest-missing problem text is "run prepare first".
- `parse_cards` makes each field line and each continuation line (two spaces or `- `, only while a field is open) one neutral line cut at 500.
- The four machine lines must be present. All 21 fields must be present and non-empty. A card that fails this gets no further check.
- The repository check, the eight closed-list fields, the three key-list fields (own key refused, `keys.tsv` or `known.tsv`), `overlap-candidates` (own key allowed), `gate`, `area`, `needs`, and `open-questions` all match, including the optional leading dash, the three non-empty parts, the `answered` link pattern and the `gate` kind answers.
- The flip happens only after no problems exist, and per file only after `quiet_seconds` (90). `waiting`, `why` and `file` are printed, and every waiting file is in `errors`.
- The 20-minute deadline needs the file unchanged since the current `started` or `filled` worker row, and a stub with no such row has none (`state.py:747-762`, `iterplan.py:1054-1068`).
- A first line `Status: complete` that is not byte for byte the checker's flip is put back to `Status: incomplete`, and only when every file already passed. A file that still holds a fill marker fails as still a stub.
- A failed check prints `problems` and `first`.

Repair paragraph:
- `prepare --rebuild` backs up each started stub.
- `--take-over` moves the lock and covers `started` jobs of any wave. It starts nothing.

Worker loop (`workers.py`, `iterplan.py:837-899`):
- Waves 3, 4 and 9 are as the text says (`iterplan.py:1166, 1353`, `qa.py:26`).
- The `--end-check` order matches: installed hashes first, then foreign and new files, then guard logs, then stubs, then pointers removed. Only the installed-file stop marks the run stopped.
- The failure line prints `wave`, `filled`, `failed`, `worker` and `why`.
- The id and prompt rules match: 64 characters at most, new id, new prompt name per stub since the start record, stub still `Status: incomplete` and in the start snapshot.
- The order for a replacement is: wave given, id and prompt given, wave is a worker wave, preflight, then argument checks. The replacement marks only `started` or `filled` rows as `replaced`. Argument refusals are exit 2 and the already-replaced case is exit 4.
- The `replaced`-row test is identical in `failed_jobs_stall` and in registration, and it is not tied to a wave. `prepare --rebuild` stops at registration after the files are rewritten and after earlier batches are registered. A restart after take-over does not use up the replacement.
- `check qa` adds the worker-id count test at `iterplan.py:2055-2060` (two or more ids stall it).

"Ends when" (`state.py:792-796`, `iterplan.py:281-306`): the latest `check cards` receipt for wave 2 has status `ok`, only exit 0 or 1 carries a wave, and every `cards/batch-*.md` reads `Status: complete`.

Stops and left-out codes:
- Each cause listed under `E-ITER-WORKER-STALLED`, `E-ITER-OVERWRITE-REFUSED`, `E-ITER-RUN-LOCKED` and `E-ITER-GH-READ` matches the code.
- The run-stopped behaviour matches: `hold` and the take-over path call `refuse_if_stopped`, and `status` has `needs_run=False`. The lock is checked before the stop.
- The left-out codes match. `E-ITER-USAGE` is exit 2. `E-ITER-RUN-NOT-FOUND` is exit 2, with `facts.json` read at the stated points. `E-ITER-CONFIG-INVALID` is exit 2, and only `prepare` and `check cards` call `ctx.config()`. The exit-1 failures are as listed, including the `@@` marker failure with no code, and table and key errors showing `E-ITER-USAGE` with exit 1 (`iterplan.py:309-317`).

**Not verified**
- `snapshot.load_current` (`lib/snapshot.py`) could raise its own error code. I did not read it, so I can't say whether the "left out" list misses it.
- I did not open the prompt and card templates, `data/tsv-schemas.json` (the `workers.tsv` and `manifest.tsv` columns), the guard script or the agent file.
- I did not check the `SKILL.md` "worker rule", the "gate G2" name, or `refs/review.md`.
- I read `_check_qa` only around the `worker_ids_for` test, not the whole verb.
- I did not check the code path where `worker`'s `facts.json` read lands relative to the worker-wave check. The text does not claim an order there.
