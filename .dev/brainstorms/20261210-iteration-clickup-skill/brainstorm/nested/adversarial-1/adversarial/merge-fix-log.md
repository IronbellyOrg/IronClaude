Status: complete

# Merge fix log: repairs to the merged design after the independent re-scan

Document repaired: `.dev/brainstorms/20261210-iteration-clickup-skill/brainstorm/nested/adversarial-1/merged-output.md`.
Findings applied: `adversarial/merge-rescan.md`, R-1 to R-25.
Backup of the document before any repair: `adversarial/merged-output-before-fix.md` (byte copy, made first).
Writer: merge-fixer. Date: 11 December 2026.

## Entries, one per finding

Anchors were found again by their quoted words, because line numbers moved as the edits went in. "As given" means the fix text of `merge-rescan.md` was used word for word or with only grammar changes.

### R-1 (blocking): the iteration-key wait had no command to carry its ruling, and S0 made the run folder before it knew the key

Applied with changes.
- S0 cell of the step table: reordered as given (state folder and iteration key checked first, "only then" the run folder, lock, `GET /user` and `GET /list/{id}`), and added "recording first an `iteration-key` ruling given with the start". S0's output cell now says `iterations.jsonl` gets "new lines only: a new iteration, a ruling, an imported iteration", because a ruling and a receipt import also append there.
- Flag table, `--plan-run` row: the sentence of the fix text appended as given.
- Section 2, "The iteration key is assigned once": the `next` sentence added as given, plus "the wait makes no run folder, because the run id holds the key", so the reason for the order is stated where the rule is.
- Contract outcome table, `stopped` row: `E-CLK-ITERATION-KEY` moved out of the `--resume` case as given. Changed from the fix text: the words "under `--resume` only, `blocked` with `blocked_question` ... (`E-CLK-AMBIGUOUS`)" were not kept, because R-10's fix makes a `--resume` never write the contract, so `blocked` could never reach a contract. The `--resume` ruling wait is now stated in the sentence under the table (R-10): it prints the ruling to give in `escalations` and the resume command in `next`. The YAML comments of `worker_status` and `blocked_question` now say this skill never writes `blocked`.
- Propagation: failure row "A second key for one iteration" now also tells the person to send the same `--plan-run` command again with the ruling; section 7's rulings paragraph says the `iteration-key` ruling is given with a `--plan-run` start and recorded by S0, not by `ruling add`; files table rows `writer.lock` (run id may be null while S0 has not fixed the key, since the ruling is recorded before any run id exists) and `iterations.jsonl` (writer is `intake`, for a new iteration, an `iteration-key` ruling and a receipt import's iteration); section 9 "How the person resumes later" says to add the ruling line to the fresh `--plan-run` start after this stop; the contract's `report_path` may now be null when the run stopped before its run folder existed (WC-4 defines `report_path` as "the main human-readable deliverable, if any", `~/.claude/WORKER-CONTRACT.md` line 34, and the reorder moves two more stops before the folder exists); `test_state_root.py` now checks that the wait makes no run folder and no index line and that the same `--plan-run` start sent again with the ruling binds the key.

### R-2 (blocking): an unreadable previous `mapping.json` had two codes

Applied as given, plus one clarification.
- Section 2 inputs table, previous-iteration row: replaced as given ("is missing: stop `E-CLK-PREVIOUS-MISSING` (an unreadable one is `E-CLK-STATE-INVALID` for that iteration only, below)").
- Section 8, "The previous iteration cannot be read" row, Detection cell: replaced as given.
- Propagation: the `E-CLK-STATE-INVALID` row said "(stop, exit 4)" next to "other iterations go on", which would have made a builder stop the whole run for the previous iteration's unreadable mapping. Its person-told cell now adds: when only another iteration's records fail (for example the previous iteration's unreadable `mapping.json`), the run's own iteration goes on and that iteration's part is listed as not built, with this code. Sections 12 to 14 checked: `test_state_root.py` already said "an unreadable mapping gives `E-CLK-STATE-INVALID` for that iteration only", and case (5) of `test_inv001_fresh_state_root.py` is about a missing mapping, so both already agree; no risk or increment states the old rule.

### R-3 (blocking): C-0 logged time and removed an assignee outside the owner's yes and outside the transport's allowed paths

Applied as given, plus one propagation.
- C-0 "Builds" cell: replaced as given (a person logs time by hand in the ClickUp app; the probe reads the task back; the field that shows logged time is UNVERIFIED and is recorded; the transport never gets a time-entry path).
- C-0 "Writes to ClickUp" cell: replaced as given (create, comment, status change to closed and one `assignees.rem` try, after the owner's separate yes; any time logged by a person by hand).
- Risk 10: replaced as given ("in C-0 a person tries logging time by hand ...").
- Propagation: "What I could not verify", ClickUp bullet, now also lists "which task field shows logged time", because that list says every UNVERIFIED item is listed there. Sections 10 and 13 already state "no time-entry path" (`test_no_delete_no_time.py`), which now holds; no other statement needed a change.

### R-4 (blocking): a task made twice could never be settled and refused every later push

Applied with changes.
- Mapping table: `items[].duplicates` row added. Changed from the fix text: it also holds the close time after the `close-duplicate` action, and it says the hand-made test (not only the pre-create search) counts these ids as mapped, because section 6 decides "hand-made" by "in no mapping".
- Journal table: `duplicate` row added. Changed from the fix text: its field is `duplicate_id` instead of `clickup_id`, and a new sentence under the table says an event with a `duplicate_id` (the `duplicate` event and every event of a `close-duplicate` action) is about the other task, and `items[].state` and the reconcile read only the item's events without it. Without this, the close of the other task would journal `intent` and `verified` under the item's key and the derived state of the adopted item would follow the other task (an `intent` as last event would even make the reconcile treat the item as a pending create). The `items[].state` row now says "derived from the last event without a `duplicate_id`". The "Written" cell also covers an `adopt` that names the task the item already maps, so a copy found next to an already verified item can be settled.
- Reconcile step 3: replaced as given, with these additions: "once it is given" (the journaling follows the ruling, not the stop); the rollover line is offered for these rows even when the rollover review itself is not built (no previous iteration); the close follows section 5's "How a close is written"; the comment's wording is stated ("This task was made twice; the work is tracked on <link of the adopted task>.", then "Time logged on this task stays here." and the marker), so no new template file is needed; and the same holds when an `adopt` settles an unmapped match that has copies.
- Failure row "An item made twice": changed from the fix text. "by the `close-duplicate` row of the next run's rollover line, or by hand" alone would not work, because the pre-create search lists closed tasks too, so a copy closed by hand would still refuse every push. The cell now says: give `adopt <item key> <task id>` naming the one to keep; the other is then recorded as made twice and the next run's rollover line offers its `close-duplicate` row, or a person closes it by hand. Its Detection cell and S9's cell now leave out a task already recorded in an item's `duplicates`, so S9 does not report the same copy on every run.
- `test_reconcile_resume.py`: the case of the fix text appended as given, plus "and leaves the item's own state unchanged".
- Propagation: pre-create search ("an id held in an item's `duplicates` counts as mapped", and a sentence that a copy of an already mapped item is settled by `adopt` naming the task to keep); files table `changes.json` row (the action is an old item's action of section 5 or `close-duplicate`); section 7 approval table, Rollover row ("What the owner reads" lists every task made twice with its `close-duplicate` row and full comment; "Binds" names `close-duplicate`); the rollover answer sentence ("and comments on and closes each task made twice"); S9 step cell; `test_finish.py` (a task already recorded in `duplicates` is not reported again). Checked and left: the intent `op` list (the sentence under the journal table now says a `close-duplicate` action's `intent` has `op: close`, with a `duplicate_id`, so no new op), the comment marker (kind `close`, keyed by the other task's id), the rulings kinds (no new ruling kind: `adopt` drives it), the write allow-list (rollover writes are allowed on the task ids of `changes.json`, which now include these rows), and the contract `counts` keys. No text counts the event kinds, journal kinds or row kinds, so no count changed (searched for a number before "events", "kinds", "rows", "actions").

### R-5 (medium): three lines said the approval digest covers `config.lock.json`, `facts.json` and the per-run flags

Applied with changes. The fix text said the values reach the approval "through `preview.json`". That is true for the push, but the rollover and hand-made approvals bind `changes.json` and `handmade.json` (section 7), and `--previous` and the team file's closed status word reach the approval through `changes.json`. So the three places now say the values reach the approvals only through the bound machine files: the files table row of `config.lock.json` and `facts.json` names `preview.json`, `changes.json` and `handmade.json` (section 7); section 11's team-file paragraph and its "Per run" line say "through the bound machine files (section 7)" and "through the bound machine files it shapes (section 7)". No other "digest covers" or "covered by the preview" text remains (searched).

### R-6 (medium): the helper's retry of a write after a 429 was stated two ways

Applied with changes.
- Section 8 rate-limit row, "The run does" cell: replaced as given (recorded `failed` with reason `rate_limited`, the resume sends it once more under the same approval; the helper never retries a write).
- Risk 8: replaced as given.
- Propagation needed for the fix to hold: the journal's `failed` row excluded every 429 and the reconcile resent only `failed` with `not-sent`, so "recorded `failed` with reason `rate_limited` and the resume sends it once more" had no path. The `failed` row now includes a 429 on a create or comment once the API-facts gate has recorded that a 429 there has no effect (`reason: rate_limited`); the reconcile handles `failed` with `not-sent` or `rate_limited`, and step 1 creates such an item once more under the same approval; the create row of the idempotency table says the same and that the helper itself never retries a write; the rate-limit row's "Recorded" cell, which said a create or comment "keeps its open `intent`" while the journal table records `unknown`, now says `unknown`, or `failed` with `rate_limited` once the gate has recorded the fact. `test_reconcile_resume.py` gained the case: a create that got a 429 is `unknown` without the API-facts fact, and with it is `failed` with `rate_limited` and sent once more on resume. Section 3's helper paragraph and `test_clickup_api.py` already said a 429 on a `POST` or `PUT` is never retried by the helper, and stay as they were.

### R-7 (medium): the files table named the wrong writers of `journal.jsonl` and `writer.lock`

Applied with changes.
- `writer.lock` row: the writer list replaced as given ("`intake` for the index and receipt imports, `derive` for the reconcile, `apply`, `import`, `ruling add`"), and "a rulings file" added to what such a verb writes. The run-id note of R-1 is in the same row.
- `journal.jsonl` row: replaced with "`apply`, `import` (run by `intake` for `receipt_imports`) and the reconcile run by `derive`". Changed from the fix text only by naming who runs `import` at S0 (section 4 says S0 imports the receipts).
- Propagation: section 2's "One writer at a time" sentence now also names a rulings file, to match the row; S2's stop cell gained `E-CLK-RUN-LOCKED`, because `derive` now takes `writer.lock` (see R-24).

### R-8 (medium): a run started with `--config <path>` could never be resumed

Applied with changes. The flag table forms are as given: `--resume <run id> [--config <path>] [--refresh] [--take-over]` and `--status <run id> [--config <path>]`. The added sentence was changed: the fix text said "another file is `E-CLK-RUN-NOT-FOUND`", which would refuse a legitimate edit of the same team file. The sentence now says `--config` on those forms must name the team file the run started with when that was not the default; those forms read only its `state_root` to find the run folder and then use the run's own `config.lock.json`; S0 records the team file's path and SHA-256 in `facts.json`; a team file whose `state_root` holds no run folder of that id gives `E-CLK-RUN-NOT-FOUND`. Propagation: section 9 "How the person resumes later" now says to add `--config <path>` when the run started with a team file other than the default. The usage-stop list needed no change (it never forbade `--config` with `--resume` in words; the table now allows it), and `test_iteration_clickup_command.py` checks "the flag table of section 1 exactly", which follows the table.

### R-9 (medium): two library modules had no test file

Applied as given, with one addition. Two rows added to the section 13 table after `test_request_parity.py`: `test_gh_read.py` as given, and `test_config.py` as given plus "or relative" for `state_root` (the field must be absolute, section 11) and "each refusal is `E-CLK-CONFIG-INVALID` with the key path" (section 11's loader rule). Every library module now has its file: `clickup_api` (`test_clickup_api.py`), `gh_read` (`test_gh_read.py`), `inputs` (`test_inputs_contract.py`), `journal` (`test_mapping_journal.py`), `rollover` (`test_rollover_rules.py`), `texts` (`test_texts.py`), `approvals` (`test_approvals.py`), `config` (`test_config.py`), `state` (`test_state_root.py`). Propagation: section 1's layout line for `tests/skills/iteration_clickup/` now reads "one test file per library module, plus the cross-cutting tests (section 13)", because the folder holds more than one file per module. No text counts the test files or tests (searched), so no count changed; the section 13 table went from 23 to 25 rows.

### R-10 (medium): the contract table described `--resume` endings that the writer rules never write

Applied as given, merged with R-1. The files table's contract row and section 9's "What it reads back" now say the contract is written by every `--plan-run` start, including a stop of such a start after S0 has read the planning run path, and that a `--resume` never writes it and prints the same keys in its result block (the files table row names the writer as "`finish` ..., or the verb that stops such a start", since a stop is not written by `finish`). The sentence under the outcome table was added as given, extended with how a `--resume` ruling wait (`E-CLK-AMBIGUOUS`) shows in the printed block (see R-1). Propagation: `test_iteration_clickup_return_contract.py` now also checks that a `--resume` never writes the contract.

### R-11 (medium): the worker's pointer file was in no files table and in no step's outputs

Applied with changes. A files table row was added after `prompts/clickup-text.md`, `texts.md`, and S3's output cell now lists "the worker's pointer file". Changed from the fix text: the fix text placed the file "in the folder the guard reads (set by the planning build, UNVERIFIED)". The planning design fixes that folder: PLAN-DESIGN section 8 (its line 469) says the pointer files sit in one fixed folder outside every checkout, `~/.local/state/superclaude/iteration-plan/pointers/`, and "Pointer files and bindings" (its line 471) names them `<run id>-<worker id>.json`. The row now gives that folder, cites section 8, and keeps UNVERIFIED only for "until the guard is built". Not added (outside this finding, recorded as a follow-up): who removes this skill's pointer and the guard's `.binding` file after S3 or before a replacement worker; the planning skill's `iterplan worker` and wave end check do that for its own workers (PLAN-DESIGN line 471).

### R-12 (medium): the contract outcome was not defined when the preview's only lines are rulings

Applied as given (`awaiting-approval`: "the preview holds at least one approval line or ruling line to give (an `adopt` line for an unmapped match counts)"). Propagation: the `complete` row now reads "nothing to create or change, and no ruling to give", so the two rows cannot both fit.

### R-13 (note): "a rebuild that resets the home folder (PLAN-DESIGN section 18)"

Applied with changes. The citation now reads "(PLAN-DESIGN DV8 and section 6, "Where the team file lives")", the two places that state the reset (PLAN-DESIGN lines 67 and 231). One correction to the finding: PLAN-DESIGN section 18 is not silent on rebuilds; its line 1128 lists "Whether `~/.local/state/superclaude/iteration-plan/runs` survives a workspace rebuild" as unverified. It is about run folders, not the home-folder reset, so DV8 and section 6 remain the better source.

### R-14 (note): the `max_pages` default cited the wrong lines

Applied as given: "as `clickup_claim.py` line 74; its page-cap stop is lines 203 to 206". Line 74 was read again: `DEFAULT_MAX_PAGES = 20`.

### R-15 (note): "the read probe of C-1"

Applied as given: `test_live_smoke.py` now says "the read probe of C-0".

### R-16 (note): "the old item is `leave` (below)"

Applied as given: "(above)", since the `leave` rule is in the action table above it.

### R-17 (note): "[REQ 8.2]" in section 9

Applied as given: "(PLAN-DESIGN line 751)".

### R-18 (note): "named after invariant INV-001"

Applied with changes. The fix text dropped the id, but amendment R-INV-001 part 3 (`invariant-resolution.md`) requires "a test named after INV-001", and the file name `test_inv001_fresh_state_root.py` carries it, so the id must stay readable. The row now reads "named after the rule it guards, numbered INV-001: duplicate safety must not rest on a state folder that may be empty", which keeps the id as the rule's number without the debate word "invariant".

### R-19 (note): two codes had no stated trigger

Applied as given in the "Other codes" list: `E-CLK-RUN-NOT-FOUND` (`--resume` or `--status` names a run id with no run folder under `state_root`) and `E-CLK-NOT-APPROVED` (an `apply` step with no recorded line for its part). `E-CLK-RUN-LOCKED` also got its trigger there, "(a held `run.lock` or `writer.lock`)", as part of R-24.

### R-20 (note): "a `check_no_literals` test"

Applied as given in both places (the root-cause table row RC3 in section 1 and the last paragraph of section 11): "the no-literal case of `test_iteration_clickup_protocol.py`". No `check_no_literals` text remains.

### R-21 (note): `rulings.tsv` had no writing module

Applied as given in section 7 ("written through `lib/state.py` in the pattern of PLAN-DESIGN's `lib/rulings.py`"). Propagation: the layers table row for `lib/state.py` now names "the rulings file" beside the run folder, lock and hashes, so the module table and section 7 agree.

### R-22 (note): hand-made close order

Applied as given: "`h-<nn> close` (a comment saying why, then the closed status)".

### R-23 (note): Q2 "No" said `recreate` is never available

Applied as given: "`recreate` is never available for an unknown create" (a `missing` item can still be recreated by ruling, section 8).

### R-24 (note): a held `writer.lock` had no code, and S7 lacked `E-CLK-RUN-LOCKED`

Applied as given, plus propagation. Section 2's "One writer at a time" now says "a held `writer.lock` gives `E-CLK-RUN-LOCKED`"; the S7 stop cell gained the code (S8 is "as S7"). Added beyond the fix text: S2's stop cell gained the code, because the reconcile run by `derive` takes `writer.lock` (R-7); `test_state_root.py` now says the held lock refuses a second writer "with `E-CLK-RUN-LOCKED`"; the "Other codes" list states the trigger.

### R-25 (note): the planning skill's wait wording did not cover `hand-made approval`

Applied as given, written as one phrase: "(`push`, `rollover` or `hand-made` in place of `preview` for those waits)".

## Follow-up candidates found while repairing (not fixed: outside the findings)

- Who removes this skill's worker pointer file and the guard's `.binding` file after S3, and before a replacement worker (see R-11).
- A `writer.lock` left during an S0 `iteration-key` ruling holds a null run id, so `--resume <run id> --take-over` cannot name its run; the text does not say how such a lock is taken over.
- The previous iteration's items are listed as hand-made while its `mapping.json` is unreadable (the R-2 path), because hand-made is decided by "in no mapping"; nothing is written to them without a named `h-<nn>` line, but the list is misleading until the mapping is readable.

## Mechanical re-verification after the last fix

Run with `grep`, `awk` and `comm` over the repaired file after the last edit. The document went from 724 to 733 lines and differs from the backup.

| Check | Before | After | Result |
|---|---|---|---|
| `E-CLK-*` codes used in the text against section 8 (failure table plus "Other codes" list) | 31 used, 31 in section 8 | 31 used, 31 in section 8 (18 in the table's person-told column, 13 in the "Other codes" list, no overlap) | every code used is in the error table and every code there is used; the "31 codes" statements (section 8 and the protocol test row) stay true; no code was added or removed |
| Flags | | the eight flags of `/sc:iteration-clickup` (`--plan-run`, `--iteration`, `--previous`, `--config`, `--resume`, `--refresh`, `--take-over`, `--status`) are all in the flag table; `--config` now appears on all three forms | every other `--` word is a driver verb argument (`--push`, `--rollover`, `--handmade`, `--prepare`, `--check`, `--run`, `--kind`, `--source`, `--message`, `--at`, `--by`, `--channel`, `--relayed-by`), another command's flag (`--claim`, `--final`, `--amend-config`, `--monitor`, `--no-project`), a `gh` flag the skill refuses (`--method`, `--input`), `--unattended` (stated as absent), or a removed flag named only in the command test's usage-stop row (`--import-receipt`, `--default-repo`, `--due`, `--list`, `--caller`, `--output-dir`) |
| `test_*.py` names against the section 13 table | 27 named, 23 table rows | 29 named, 25 table rows | the 4 names not in the table are the three repository tests to edit and PLAN-DESIGN's `test_gh.py`, the same 4 as before; both new files are in the table |
| Files named against the layout, the state tree and the files table | pointer file missing | pointer file row added | every file this skill writes is in the tree, the files table or the layout; the other names found are inputs, real files read, other skills' or the planning design's files, and the return-contract test's fixtures |
| Em dash (U+2014) and en dash (U+2013) | 0 | 0 | pass |
| Merge narration outside HTML comments ("Variant", "round 2", "refactor plan", "Change N", "the debate", "merge change", "settled rule") | none | none | pass; the only visible process id left is INV-001 as the named rule's number (R-18) |
| Iteration 4 numbers | present | "5 features, 12 tasks" (C-1), "17 preview items" (C-1), "5 feature items and 12 task items" (`test_preview_iteration4.py`) | pass |
| Iteration 3 ids | present | `1dfj1yrxh1d` 5 times, `1dfj1yrxh1e` 14 times, `1dfj1yrxh1f` 4 times | pass |
| Amendment R-INV-001 | present, not consistent (R-1, R-4) | part 1 (`state_root` required, no default) unchanged; part 2 (pre-create search, `E-CLK-UNMAPPED-MATCH`, resolve by import or `adopt`) now has a way out for a task made twice (R-4); part 3 (`test_inv001_fresh_state_root.py`) present; the iteration-key companion has an answer path (R-1) and the previous-iteration companion one code per case (R-2) | present and, by this repair, consistent; acceptance still rests on the independent review that `invariant-resolution.md` names |

No file other than `merged-output.md`, its backup and this log was written.
