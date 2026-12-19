sha256 of the file the reader was given: 7cb4c78b5d8b0edf4959253c6ba876fec728e57b462629e5f63e6fdb720219ac
reader prompt: ./artifacts/reader-prompts/cards-read-11.md

I found no place where the text states something the code contradicts, and one place where a list reads as complete but leaves out a rule the code enforces.

## Disagreements (A and O)

**O (low impact, reads as the whole rule): step 3 of the worker loop, the argument rules for a replacement.** The text says: "The id must be new in the run, start with a letter or a digit, use only letters, digits, dot, underscore and hyphen and be no longer than `register_worker` ... allows; the prompt must be a new file name inside the run folder ...; the stub must still start with `Status: incomplete` (it must also be one the wave started with)." That reads as the full list of argument refusals (exit 2). The code also enforces these:
- At least one `--stub` is required, or the call is refused with exit 2 (`lib/workers.py:323-326`).
- Every `--stub` path and every `--input` path must resolve inside the run folder, or it is refused with exit 2 (`lib/workers.py:287-295`, applied at `332-333`). The text only says this about the prompt.
- Every stub must already exist as a file (`lib/workers.py:334-340`). The text only implies this through "must still start with".

I rate this low because a stub in the run folder always satisfies all three.

## Notes (N)

- **"With no open in-scope issue it writes nothing"** (step 1). `_prepare` returns before any stub, input, prompt or manifest is written (`iterplan.py:935-936`). The driver still logs a record line and writes a receipt carrying wave 2 with status ok, because every call that holds the lock does (`iterplan.py:281-306`, `_finish`). The wave does not end, as the text says.
- **"control characters dropped"** (the `parse_cards` description). `untrusted_title` also drops format characters (bidirectional, zero width), surrogates, private-use characters and line or paragraph separators (`lib/render.py:36-43`, `58-66`). Whitespace collapsing, the backtick and angle-bracket swap, and the square-bracket swap all match (`render.py:44-46`).
- **"the preflight of step 1"** (loop step 3). Step 1 of the loop is "Start the registered workers" and mentions no preflight. The preflight and its causes are described in item 1 of the numbered list above. The earlier phrase "step 3 of the loop" names the loop explicitly, so this one is ambiguous.
- **`worker --wave <n> --end-check --root <checkout>`.** The end-check branch never reads `--root` (`iterplan.py:851-868`). The option is accepted (`iterplan.py:814-818`), so passing it does no harm.
- **"whose tools are not exactly Read, Grep, Glob and Edit".** The check compares sets, so order and duplicates in the tools line do not matter (`lib/workers.py:102-108`).
- **"a stub must have been recorded for it (a worker wave was started)".** The code needs a wave 2 snapshot and also a backup copy of that exact stub file in the snapshot's backup folder (`lib/cards.py:356-364`).
- **"an answer that starts with `answered`".** The code uses a plain `startswith("answered")`, so `answeredxyz` is judged as an attempted answered link and fails (`lib/cards.py:338-343`).
- **"no `facts.json`, at the start of the call for `check cards` and `worker`".** For `worker`, `_config_path(ctx)` is evaluated only after the `--wave`, `--id` and `--prompt` usage checks. In the start branch it is also evaluated before `start_wave` runs its wave check and preflight (`iterplan.py:849-852`, `875-877`).

## What held (compared and found equal)

**Step 1, `prepare`:**
- **Snapshot refusal:** `E-ITER-SNAPSHOT-COUNT`, exit 1, when there is no current snapshot or no `keys.tsv` (`iterplan.py:926-928`, `656-665`).
- **Issue selection and comments:** open in-scope issues come from `keys.tsv`. Comments are read with every page, and a failed read ends with `E-ITER-GH-READ`, exit 3, after `TRIES` = 3 tries (`gh.py:24`, `288-315`, `334-342`).
- **Caps:** the body is cut at `BODY_CHARS` = 20000 with no note. Comments stay in GitHub's order and are cut at `COMMENT_CHARS` = 2000 with a "[cut at 2000 characters]" note (`cards.py:25-26`, `62-75`, `117`).
- **Files written:** `inputs/<key>.md` is written right after each issue's comments are read. Stubs, prompts and `manifest.tsv` are written as described. The worker id is `card-NN`, or `card-NN-r<k>` with `k` the count of distinct worker ids that held the stub (`iterplan.py:961-1025`, `workers.py:636-642`).
- **Batching:** groups are sorted by repository key and each group by issue number. Batches hold at most 14, `card_batch_size` in `thresholds.json`, and are numbered across groups without mixing repositories (`cards.py:34-44`).
- **Order of steps:**
  - The no-issue case ends before the preflight.
  - The order is preflight, then the overwrite check of every stub, then the wave 2 reset when any wave 2 row exists, then the writes, then `manifest.tsv`, then `start_wave`, then registration.
  - The reset abandons `started` and `filled` rows, drops the pointers and the start record, and deletes no row (`iterplan.py:935-1040`, `workers.py:619-633`).
- **Overwrite refusal:** a stub that exists with a `started` or `filled` row is refused with `E-ITER-OVERWRITE-REFUSED`, exit 4, unless `--rebuild`. A stub with only `abandoned` or `replaced` rows is overwritten freely (`state.py:640-659`).
- **`start_wave`:**
  - It runs the preflight again.
  - It compares install hashes (scripts, data, templates, agent, guard, config) only if the run recorded any.
  - A difference marks the run stopped and exits 4.
  - It then records the current hashes, makes the backup snapshot, and registers one worker per batch (`workers.py:235-275`, `state.py:662-705`).
- **Failed comment read:** it stops after the reset and after the inputs, stubs and prompts written so far, and leaves any earlier `manifest.tsv` in place.
- **Preflight causes:** every cause listed matches `workers.py:51-57`, `79-114` and `131-213`: `HOME`, the guard script, the four tools, `realpath -m`, the project copy against the user or shipped copy, plugin-only, none installed, the front-matter tests, and an unreadable copy.
- **Card fields:** there are 21 entries in `card_fields` (`vocabulary.json:75-97`).
- **Prompt content:** the prompt carries the allowed words, and the areas and capability tags come from the team file (`iterplan.py:1002-1018`).

**Step 3, `check cards`:**
- **Manifest and per-file order:** the manifest-missing problem and the five-step order for each file match (`cards.py:367-422`). A file that fails one of the five gets no card check.
- **Machine lines and fields:** all four machine lines must be present. Every card field must be present and not empty, and a card missing any gets no further check (`cards.py:254-263`).
- **Repository, closed lists and key lists:** the `Repository` match, the exact eight closed-list fields, and the `hard-depends-on`, `blocks`, `soft-related` rules (including the own-key refusal) all match (`cards.py:264-289`).
- **Overlaps and gates:**
  - `overlap-candidates` matches, including that the own key is allowed.
  - The `gate` rules match: the kind before the colon is checked, and text after a colon is required unless the kind is `none`.
- **Areas, needs and open questions:**
  - `area` and `needs` match.
  - Open questions match on the three non-empty parts, the optional leading dash, the question kind, the exact link pattern, and the `gate`-kind answers (`cards.py:312-352`).
- **Flipping and waiting:**
  - A file is flipped only when no file has problems and the file is quiet.
  - The checks for "still changing" and for "unchanged since the worker started, past `worker_deadline_minutes`" are as described.
  - A stub with no `started` or `filled` row has no deadline.
  - A first line `Status: complete` that is not what the checker wrote is reset to `Status: incomplete`.
  - The `why` text, `errors` and the `problems`/`first` output are as described (`cards.py:425-451`, `iterplan.py:1054-1107`, `state.py:747-762`).
- **Repair:** `prepare --rebuild` and `worker --take-over` behave as described, including that `--take-over` abandons `started` rows of any wave, restores their stubs and starts nothing (`workers.py:599-616`).

**Worker loop:**
- **Order of end-check steps:** the end-check order is install check, then foreign changes, with those stops raised before any job is judged. The excluded names and folders match (`workers.py:42-43`, `217-228`, `465-586`). Only `check_install` marks the run stopped.
- **End-check output:** the guard-log failure, the marker and outside-text failures, and the `wave`, `filled`, `failed`, `worker`, `why` output match (`iterplan.py:851-868`).
- **Replacement argument rules:**
  - The worker id pattern allows at most 64 characters and the id must be new.
  - The prompt name must be unused since the start record, and `prepare` resets that record.
  - The stub's first line and its presence in the wave's start record are checked (`workers.py:317-381`).
- **Replacement effects:** the replacement marks `started` and `filled` rows `replaced` and restores the stub. A stub that already has a `replaced` row is refused with `E-ITER-WORKER-STALLED`, exit 4. Refused arguments exit 2.
- **Replacement counting:** counting by a `replaced` row only, in both `failed_jobs_stall` and registration, matches (`workers.py:371-374`, `589-596`).
  - The same tests apply on every worker wave, since the code is not wave-specific.
  - The `prepare --rebuild` stall point and the `--take-over` behaviour match.

**Ends when:**
- Only exit 0 or 1 carries the wave (`iterplan.py:291`).
- `ends_2` needs the newest wave 2 `check cards` receipt to be ok and every `cards/batch-*.md` to start with `Status: complete` (`state.py:792-796`).

**Stops and Left out:**
- **Stops:**
  - The `E-ITER-WORKER-STALLED`, `E-ITER-OVERWRITE-REFUSED` and `E-ITER-RUN-LOCKED` lists match their sources in `workers.py` and `state.py`.
  - The `status` exception holds: it is registered with `needs_run=False` and does not take the lock (`iterplan.py:2551`).
  - `E-ITER-GH-READ` is from `prepare` only. The text's claim that `check cards` and the worker loop make no GitHub call holds.
- **Left out:**
  - The exit codes for `E-ITER-USAGE` (2), `E-ITER-RUN-NOT-FOUND` (2) and `E-ITER-CONFIG-INVALID` (2) match.
  - The exit-1 cases match: no snapshot, an `@@` marker left in a prompt, a table or key error, `check cards` problems and waits, and `--end-check` with failed jobs.
  - An `@@` marker left in a prompt exits 1 with no code. That call fails at the first batch whose prompt holds one, after its stub is written and before any worker is registered (`iterplan.py:1001-1020`).

## Not verified (not read)

- The step 3 claim that a third test in `check qa` counts worker ids is in `lib/qa.py`, which I was not given.
- The claim that the loop covers reviewers on wave 4 (`links` target) and wave 9 (`plan` target), and that gate G2 is wave 2's gate, are outside the files I was given. I saw only that wave numbers 2, 3, 4 and 9 are the worker waves.
- I did not read the templates (`prompt-card.md`, `card-file.md`) or the agent and guard script files.
- I did not read the `card_sizes` values or any `vocabulary.json` list beyond those shown.
- I did not read `snapshot.py` beyond `load_current`, or the body of the `status` verb.
- The code read was under `/home/coder/workspaces/worktrees/IronClaude/iteration-plan-build-i2/src/superclaude/skills/sc-iteration-plan-protocol/`: `scripts/lib/cards.py`, `workers.py`, `gh.py`, `state.py`, `config.py`, `tables.py`, `keys.py`, `render.py`, `data/thresholds.json`, `data/vocabulary.json`, and `scripts/iterplan.py`.
