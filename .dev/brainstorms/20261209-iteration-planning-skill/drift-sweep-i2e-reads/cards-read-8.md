sha256 of the file the reader was given: 1e2795f637c8307f0ca4cf82294e8843b8666e395e3c72e4b44c4bfb7ba02891
reader prompt: ./artifacts/reader-prompts/cards-read-8.md

No A-type disagreements and one minor O. I found nothing in `cards.md` that states something the code contradicts.

## Disagreements (A and O)

**O (minor, not complete-claiming), step 3 of the worker loop.** The text reads: "a replacement refused for its arguments (exit 2) changes nothing, and a stub that was already replaced once is refused with `E-ITER-WORKER-STALLED` (exit 4)."
- Code: `_worker` calls `workers.start_wave(...)` before `register_worker` on every start or replacement (iterplan.py:877). `start_wave` runs the full preflight and raises `E-ITER-WORKER-STALLED` (exit 4) when it fails (workers.py:250-252).
- Omitted: a replacement command can also stop on a failed preflight, such as the guard missing or the agent copy drifting. The Stops list names "a failed preflight" generally, but step 3 does not say it applies to the replacement command.

## Notes (N)

1. Step 2 gives `worker --wave <n> --end-check --root <checkout>`. `--root` is parsed (iterplan.py:814) but the end-check path never uses it (`workers.end_check(ctx.run, a.wave, _config_path(ctx))`, iterplan.py:852). It changes nothing.
2. The `parse_cards` sentence lists "control characters dropped". `render.untrusted_title` also drops format characters (bidi and zero-width), private-use characters, surrogates, and line and paragraph separators (render.py:36-43, 64-66). It cuts to `cap-3` characters plus `...`, so the result is at most the cap (render.py:66). No check outcome changes.
3. "no `facts.json`, at the start of the call for `check cards` and `worker`": in the `worker` start path, the `E-ITER-USAGE` checks for `--wave`, `--id` and `--prompt` (iterplan.py:849-876) run before `_config_path` reads `facts.json` (iterplan.py:877).
4. "With no open in-scope issue it writes nothing": the call still logs a record line and writes a receipt (iterplan.py:281-306). It writes no wave files.
5. Step 3 states the new-name rule for the prompt only. `register_worker` also refuses a stub or input path outside the run folder, because `_rel` is applied to all of them (workers.py:331-333). It also requires at least one `--stub` (workers.py:323-326).

## What held (compared and found equal)

**Opening sentences**
- The 21 card fields are the `card_fields` list in `vocabulary.json`.
- `card_batch_size`, `quiet_seconds` and `worker_deadline_minutes` exist in `thresholds.json`.

**`prepare`**
- It refuses without a snapshot (or without `keys.tsv`) with `E-ITER-SNAPSHOT-COUNT`, exit 1 (iterplan.py:656-665, 927-928).
- It takes issues that are open, in scope and from `keys.tsv`.
- `batches` groups by repository key sorted, orders each group by issue number, cuts at `card_batch_size`, and never mixes repositories (cards.py:34-44).
- The body is cut at `BODY_CHARS` with no note (cards.py:117).
- Comments are read through every page, kept in GitHub order, joined, cut at `COMMENT_CHARS`, and followed by a note (cards.py:62-75).
- `prepare` makes the three-try GitHub read and fails with `E-ITER-GH-READ`, exit 3 (gh.py:24, 288-315). `check cards` and the workers make no GitHub call.
- With no open in-scope issue it returns before the preflight, and no `manifest.tsv` is written (iterplan.py:935-936).
- The order of steps matches the code:
  - preflight (iterplan.py:938-940)
  - overwrite check of each stub (942-943)
  - reset of wave 2 rows when any exist, in any state (944-945)
  - inputs, stubs and prompts written batch by batch
  - `manifest.tsv` (1025)
  - `start_wave` (1029)
  - registration of the workers (1030-1040)
- `check_overwrite` refuses with exit 4 when a stub exists and has a `started` or `filled` row, unless `--rebuild` is given. With `--rebuild` it backs the stub up first (state.py:650-659).
- `reset_wave` turns only `started` and `filled` rows into `abandoned`, drops the pointers and the start record, and deletes no row (workers.py:619-633).
- Worker id `card-NN` or `card-NN-r<k>`: `k` is the count of distinct ids that ever held the stub, in any state, with or without `--rebuild` (iterplan.py:998-999, workers.py:636-642).
- A failed GitHub read stops the call after the reset and the files written so far, with no `manifest.tsv` written and no worker registered. The `@@` marker failure returns exit 1 with only a message and no code (iterplan.py:1019-1020).
- `start_wave` runs the preflight again, compares the recorded install hashes if any exist, and stops with `E-ITER-OVERWRITE-REFUSED` and a stopped run (state.py:687-705). It records the current hashes and takes the run snapshot with a backup (workers.py:250-274).
- The hashed set is scripts, data, templates, agent, guard and the team file (state.py:663-678).

**Preflight causes**
- Every cause listed is in `preflight` and `declares_guard`: `HOME`, the guard file being an executable file, `jq`, `realpath`, `find` and `timeout`, `realpath -m`, the project copy compared with the user or shipped copy, plugin-only, none installed, front matter, tools exactly four, extra or repeated keys, `hooks` missing or wrong, and an unreadable copy.
- They stop with `E-ITER-WORKER-STALLED`, exit 4.

**`check cards`**
- The five file checks run in the stated order (cards.py:396-419).
- The `manifest.tsv` missing or empty problem is "run prepare first".
- `parse_cards` makes every field line and continuation line one neutral line cut at `WORKER_TEXT_CAP`. The continuation rule is two spaces or `- `.
- The four machine lines and all card fields must be present, and a card with a missing or empty one gets no further check.
- The repository must match the key's repository.
- The eight closed-list fields are exactly `simple` in `check_card`.
- The `hard-depends-on`, `blocks` and `soft-related` checks match: `none` or a key list from `keys.tsv` plus `known.tsv`, with the card's own key refused.
- `overlap-candidates` matches: `key:type`, and its own key is not refused.
- The gate rule matches: the part before the colon is in `card_gate_kinds`, and text is required unless `none`.
- The `area` and `needs` rules match.
- The `open-questions` rules match: three non-empty parts, the kind, the `answered` link regex for this issue only, and the `gate` kind answers from `question_answers` or an answered link.
- Flipping happens per file, only after every file passes and the quiet time has passed (cards.py:425-451, iterplan.py:1071-1107).
- A `Status: complete` line the checker did not flip is reset, with `why` set to "a worker flipped the status itself", and all waiting files go into `errors`.
- The deadline rule matches: the file is unchanged since the registration, `worker_deadline_minutes` have passed, and a stub with no `started` or `filled` row has no deadline (iterplan.py:1054-1068, state.py:747-762).
- A failed check prints `problems` and `first`, and every problem goes into the receipt `errors`.

**Ends when**
- `ends_2` requires the newest `check cards` receipt carrying wave 2 to be `ok`, and every `cards/batch-*.md` to have `Status: complete` on its first line (state.py:792-796).
- Only exit 0 or 1 carries a wave (iterplan.py:291).

**Worker loop**
- The end-check order matches: installed hashes first, then foreign changes (restored from backup, with new files reported), then the guard log, the fill marker and the stub-text checks, then pointer removal.
- Only the installed-file stop marks the run stopped.
- The failure line prints `wave`, `filled`, `failed`, `worker` and `why`.
- The replaced-row test is wave-independent in `failed_jobs_stall` and in `register_worker` (workers.py:371-374, 589-596).
- `check cards` never reads worker rows for the replacement count.
- A restart after `--take-over` leaves the jobs `abandoned`, so no `replaced` row is created.
- Step 3's refusals match the code:
  - the id regex, 1 to 64 characters, and a new id
  - a new prompt name per stub since the start record
  - `Status: incomplete`
  - the stub must be in the wave snapshot
  - an earlier job is marked `replaced` only if it was `started` or `filled`
- `prepare --rebuild` stops at registration of a batch whose stub already has a `replaced` row.
- `check qa` stalls when two or more ids held the stub (iterplan.py:2055-2060).
- `qa.TARGET_WAVE` is `links` 4 and `plan` 9. Waves 3 and 4 are registered by `prepare merge` and `pairs`.
- `--take-over` abandons `started` jobs of any wave, restores their stubs from backup, removes their pointers and starts nothing (workers.py:599-616).

**Stops and left-out codes**
- Every stop and exit code in the Stops list matches the code.
- "except `status`" is correct because `status` has `needs_run=False` (iterplan.py:2551). A lock check comes before `refuse_if_stopped` in `hold`, and `--take-over` goes through `refuse_if_stopped` only.
- `ConfigError` is not a `ValueError`, so a lock file that fails validation gives `E-ITER-CONFIG-INVALID` (exit 2). Unreadable JSON or a missing file gives `E-ITER-RUN-NOT-FOUND` (iterplan.py:190-204, config.py:90-102).
- `TablesError` and `KeysError` have no `code` and exit 1, so their line shows `E-ITER-USAGE` with exit 1.
- `prepare` reads `facts.json` only at `start_wave`, after the files and `manifest.tsv` are written.

## Not verified

- Anything in `SKILL.md`, in `refs/review.md` beyond what the `check qa` code shows, and in `templates/prompts/prompt-card.md`.
- The guard script and the agent file, beyond what `declares_guard` and `preflight` test.
- `snapshot.py` beyond `load_current`, so how `keys.tsv` rows and `issues.json` are produced.
- `qa.py` beyond the `TARGET_WAVE` line.
- The "gate G2" label, which appears only in `SKILL.md:92` and not in code.
- Vocabulary lists other than `card_fields`, `card_gate_kinds`, `question_kinds` and `question_answers`.

Files read (all under `/home/coder/workspaces/worktrees/IronClaude/iteration-plan-build-i2/src/superclaude/skills/sc-iteration-plan-protocol/`):
- `refs/cards.md`
- `scripts/iterplan.py`
- `scripts/lib/cards.py`
- `scripts/lib/workers.py`
- `scripts/lib/state.py`
- `scripts/lib/gh.py`
- `scripts/lib/config.py`
- `scripts/lib/tables.py`
- `scripts/lib/keys.py`
- `scripts/lib/render.py`
- `data/thresholds.json`
- `data/vocabulary.json` (the card-related lists only)
