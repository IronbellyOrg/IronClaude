sha256 of the file the reader was given: 282fbdbc395802d1c82bf7ab4da6ff0d2ff8acd15f888bf58fd228dc89f7a12b (SKILL.md); 26c81b2c38c8350dbcb109024bece7136ce592c548652de2e4120ab40db178f6 (data/error-codes.json)
reader prompt: ./artifacts/reader-prompts/skill-C-read-2.md

I found no A (text states something wrong) disagreements. I found two O (text omits a condition) disagreements and five N (wording only) notes.

## Disagreements

**O1. Wave 3, "Ends when" cell, COMPLETE-CLAIMING.**
- Text: "every issue in one theme, every theme in one feature and within `link_slice_size` of `data/thresholds.json`, every dependency edge with its evidence (a `partial` edge with its scope, a `conditional` edge with its condition), no cycle, and the buckets file quiet and flipped to `Status: complete`".
- The cell reads as the whole rule. `check_text` (themes.py:205-305) enforces more, and `ends_3` (state.py:799-806) only passes after `check buckets` is ok.
- Omitted theme rules:
  - Every theme needs exactly one `feature` line and one `feature_reason` line (themes.py:221-242).
  - The reason must be `listed`, `meaning` or `none` (themes.py:243-247). `approver-choice` is refused from a worker.
  - A theme named in a feature's `themes` list must use that feature with the reason `listed`, and `listed` is refused for a theme no feature lists (themes.py:253-262).
  - The reason `meaning` needs an `evidence` line (themes.py:263-266).
  - A theme is in `other` exactly when its reason is `none` (themes.py:267-270).
  - All parts `<name>/<n>` of one theme must carry the same feature and reason (themes.py:271-275).
  - A theme row must be a key of this run's cards (themes.py:228-230).
- Omitted edge rules:
  - Both ends of an edge must be keys of this run (themes.py:287-289).
  - A story cannot wait for itself (themes.py:290-291).
  - An `after-state` edge needs a condition, a resolver and evidence, and an unparseable dependency line is a problem (themes.py:139-151, 279-282).
- Only edges of kinds hard, partial, completion and planned-order count toward the "no cycle" test (themes.py:34-39, 174-201). "No cycle" does not say that.

**O2. Rule on `ruling approve` (line 49) and wave 9 cell: the cap case.**
- Text: "a plan review that has not passed (`E-ITER-REVIEW-STALE`; a review that ended at its cap passes when the line names every open Decision row with `accept-findings`)".
- Read literally, it also passes a review that ended at its cap with zero open Decision rows.
- The code needs at least one open Decision row. It requires `info["state"] == "escalate" and open_decisions and open_decisions <= named` (iterplan.py:2300-2303). `brief` has the same rule: `escalate` plus `review.open_decision_rows` non-empty (iterplan.py:2148-2151).
- With zero open rows, `ruling approve` and `brief` both refuse with `E-ITER-REVIEW-STALE`. The error table row states this, but this sentence does not.

## Notes (N)

- **`<run-id>` term, "the `apply --approved` line uses `run=` for a count of rows".** This is true only for a line that reached the rows (iterplan.py:2394-2400). A refused `apply --approved` carries `run=<id>`. `_refusal` has no `run` key, and `main` then sets `run=` to the id (iterplan.py:413). So does `apply` with no `apply-plan.tsv` (iterplan.py:2372-2378). The text warns toward the safe side.
- **`<run dir>` term, "a path with a space, a quote or an equals sign is printed in double quotes".** `fmt_value` also quotes an empty value and any whitespace character, not only a space (iterplan.py:208-212). The `message=` values of unbuilt verbs always contain spaces, so they are always quoted. The parenthesis fits `dir=` better than `message=`.
- **Sentence above the error table, "2 usage or config error".** Exit 2 is also used for run-folder errors, unbuilt verbs and flags, `E-ITER-NO-REVIEW-ENGINE`, `E-ITER-PROJECT-FIELD`, `E-ITER-NO-ITERATION` and `E-ITER-RULING-INVALID` (iterplan.py:373-384, error-codes.json). Line 44 of the text already lists "run-folder error, or a verb or flag that is not built".
- **Sentence above the error table, "'none' means the command stops and prints no result block".** In `error-codes.json` only `E-ITER-NOT-A-PERSON-SESSION` has `exit: null`. The driver has no exit code for it because no driver code raises it. The sentence is true of its effect, not of an exit value.
- **Files table, "Every file of the first build".** The folder listing also holds `__pycache__/*.cpython-310.pyc` files under `scripts/` and `scripts/lib/`. They are not named in the table. They look like local byte-code caches, and I could not check how the comparison test treats them.

## What held (compared and found equal)

- **Folder against file table.**
  - All 16 refs, 29 `scripts/lib` files, `scripts/iterplan.py`, 6 data files, 5 class A templates, 4 prompts, 2 qa-check lists, 6 `templates/build` files and `team.example.json` match the table in both directions (ignoring the `.pyc` caches).
  - `error-codes.json` holds exactly 38 codes.
  - `team.example.json` holds `<...>` placeholders, which `config.validate` refuses (config.py:47-49, 227-229).
- **Actors and writes (lines 15, 50, 51, 181-186).**
  - Writes outside the run folder happen only in `apply`. Pointer files go under `~/.local/state/superclaude/iteration-plan/pointers` (workers.py:60-68).
  - The overwrite exceptions are the `move` ruling's Iteration, an `assignee-remove` login, and a Status of `Backlog` counting as not set (writeplan.py:247-272, 277-300, 399-410, 483-522).
  - `Approved` is written only by `set_approved`, and only when the account is the writer and the writer's role is approver (gh.py:556-564, 661-672, 758-774).
  - gh refuses any "orca" call (gh.py:122), and `publish_skill` and `clickup_skill` have defaults in config (config.py:23-25, 535-547).
- **Verbs and `not_built`.**
  - `prepare place`, `build handoffs`, `check handoffs`, `publish-prep` and `prs` have no handler and print only `message=` (iterplan.py:320-338).
  - `pull --refresh`, `pairs --new`, and `--target handoffs` or `refresh` of `prepare qa` and `check qa` print `run=` and `dir=` after the message (iterplan.py:672-676, 1237-1244, 1876-1880, 2013-2016).
  - Every built verb with a run prints `dir=` (iterplan.py:411-415).
  - A wait adds its `DECISION NEEDED:` line, `status` adds the block, and `ruling list` prints one row per ruling first (iterplan.py:221-227, 494-503).
- **Inputs table.**
  - `intake`, `status --run`, `worker --take-over` and `intake --run ... --amend` are the first calls, and their flags exist.
  - `--take-over` moves the lock and then stops with `E-ITER-WORKER-STALLED` when `HOME` is unset (state.py:195-201; workers.py:51-57, 599-616).
  - The status result line carries `wave=` and `next=`, and the report is `status/<stamp>.md` with "Resume at wave N" (iterplan.py:2538-2548; closeout.py:417-421).
  - The default run root and `DEFAULT_RUN_ROOT` match (config.py:21).
- **`<checkout>` and `--session`.**
  - `--root` defaults to ".".
  - A project agent copy is used only if byte-identical to the user copy or the shipped copy (workers.py:183-192). Any other project copy stops the wave (workers.py:189-191). The guard is the one in the user's hooks folder (workers.py:147).
  - `--session` falls back from the value to `ITERPLAN_SESSION` to "session" (iterplan.py:240-242).
- **Worker rules (lines 44-48).**
  - Exit codes 0 to 5 are as stated.
  - The second-failure stall by two tests, each exit 4 and neither marking the run stopped, matches workers.py:371-374, 589-596 and iterplan.py:2055-2060 (two worker ids, any state).
  - The worker prompt is `prompts/<worker id>.md`.
  - The stub first line is `Status: incomplete`. `check qa` flips report stubs and `check cards`/`check buckets`/`check links` flip theirs. `status --final` flips `record.md` (closeout.py:488-489).
  - Only the templates for cards, buckets, links, qa and record carry a `Status` line. Plan record, overviews, approval brief, result and status templates do not.
- **`ruling approve` refusals.**
  - NOT-APPROVER, relay without a name, `--relayed-by` on chat, a non-ISO `--at` (trailing `Z` handled), another run, an old plan code, a missing or old brief, `LIVE-STALE`, and `REVIEW-CAP` via `refuse_while_blocking` all match (iterplan.py:2242-2308).
  - The `apply --approved` crash on an offset-less `--at` is real. `_time` returns a naive datetime that is compared with an aware one (apply.py:41-42, 74-79), and the resulting `TypeError` is outside `KNOWN_ERRORS`.
- **Waves table, "Ends when" cells.**
  - Waves 0, 1, 2, 4, 5, 6, 7, 8, 9, 10, 11, 12 and 13 match the `ends_*` functions (state.py:775-924).
  - Wave 9 matches `loop_state` and `ledger_gate`. Its loop hash covers the config slice, `live/plan-facts.tsv` and `keys.tsv` (qa.py:89-99; review.py:294-326).
  - Wave 11 matches `ends_11`. Receipt waves are 0 to 7, 10 and 11 only (waves 9, 13 and the unbuilt ones have no verb with that wave).
  - The note under the waves table about gate labels matches the code: no `G4`, and only docstrings mention G5, G8, G10 and G12.
  - The line that an unbuilt wave ends on its record line and that wave 13 then reports `partial` matches the code (state.py:618-619; closeout.py:250-257, 261).
- **The four waits.**
  - The branch-role wait prints one explanation line per role and then one `DECISION NEEDED:` line (intake.py:586-592; branches.py:45-54).
  - The review-cap wait fires at the round cap (default 3, `cap_reviews` overrides) or on ESCALATE (qa.py:120-140).
  - `brief`, `ruling approve` and `apply --approved` wait on a strict unresolved row (review.py:399-411; apply.py:85).
  - The approval wait line matches (iterplan.py:2203).
  - Only two codes have exit 5.
- **Return contract.**
  - The block has nine keys in the stated order, under the root `iteration_plan_return` (closeout.py:30-40; result.md).
  - The outcomes are `complete`, `partial` and `stopped`.
  - USAGE, NOT-A-PERSON-SESSION and the two wait codes print no block (closeout.py:42-72).
  - The "once, last" printing for `status` matches (iterplan.py:2499-2548).
- **Will Do and Will Not Do.**
  - The `apply --approved` refusals match: an approval id with no row, a blocked-by write kind, a changed plan, a strict review row as a wait, a non-writer account, a foreign Project (apply.py:60-95, 948-959).
  - A live read later than the approval is required (apply.py:73-84).
  - `ready-check` reads only (readycheck.py:93-99).
- **Wave 11 run files and writers.**
  - `apply-dry.md`, `apply-log.md` and `restricted-writes.md` have the stated writers (apply.py:36-37, 231-271, 915-945, 1059-1104).
  - `journal.py` is the only writer of `apply-journal.tsv` (grep).
  - `ready-check.md` is the file `ready-check` writes.
- **Resume rules.** `status --final` releases the lock, the plan verbs need it, `status` does not, and a closed run cannot be resumed (state.py:179-192, 204-207; closeout.py:478-490; iterplan.py:2551).

## Not read or not verified

- **Tests:** the claimed tests (file table in both directions, error table against `error-codes.json` in both directions) were not read, by instruction.
- **Worker guard:** the claim that the worker guard refuses any path starting with `~` was not checked. The guard hook script was not in the list. `state.Run` does expand `~` (state.py:79-82).
- **Files not read, or only grepped:**
  - `/home/coder/workspaces/worktrees/IronClaude/iteration-plan-build-i2/src/superclaude/cli/review/ledger.py`
  - `data/tsv-schemas.json`
  - `scripts/lib/cards.py`
  - `scripts/lib/snapshot.py` (grepped only)
  - `scripts/lib/selection.py`
  - `scripts/lib/workmap.py`
  - `scripts/lib/mapcheck.py`
  - `scripts/lib/planrecord.py`
  - `scripts/lib/live.py`
  - `scripts/lib/tables.py`
  - `scripts/lib/keys.py`
  - `scripts/lib/render.py`
  - `scripts/lib/links.py` (head only)
  - `scripts/lib/assignment.py` (grepped only)
  - `scripts/lib/brief.py` (approval-line parser only)
- **Wave 2, 5, 6 and 7 cells:** these rest on `ends_*` plus the verb result codes in iterplan.py, not on the internals of those modules.
- **Wave 4 gate:** whether the links review ledger passing needs `ledger_gate` to be non-None was not checked beyond state.py:825-826.
- **Refs:** the `refs/*.md` files, which several rows point to, were not read.
