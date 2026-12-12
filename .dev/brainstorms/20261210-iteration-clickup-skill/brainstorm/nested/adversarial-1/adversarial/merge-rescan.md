Status: complete

# Independent re-scan of the merged design of the iteration ClickUp skill

Document under review: `.dev/brainstorms/20261210-iteration-clickup-skill/brainstorm/nested/adversarial-1/merged-output.md` (725 lines).
Reviewer: merge-rescan (did not write the variants, did not run the merge). Date: 11 December 2026.

## Verdict

**FAIL (4 blocking).** 4 blocking, 8 medium, 13 notes.

- R-1 (Missing, Decision): the iteration-key wait has no command that can carry its ruling, and S0 makes the run folder, whose path holds the key, before it checks the key.
- R-2 (Decision): an unreadable previous `mapping.json` is `E-CLK-PREVIOUS-MISSING` (whole run stops) in sections 2 and 8 but `E-CLK-STATE-INVALID` (that iteration only) in section 2's state rule and in `test_state_root.py`.
- R-3 (Decision, writes outside the declared yes): increment C-0 logs time and removes an assignee, which the "no time-entry path, by construction" rule and `test_no_delete_no_time.py` forbid and the owner's C-0 yes does not name.
- R-4 (Decision, R-INV-001 not consistent): a task made twice can never be mapped or closed through the skill, so the R-INV-001 pre-create search refuses every later push of the team.

R-INV-001 is present in config, intake, push steps, failure table, increments and tests; R-1 and R-4 sit inside the parts the gate names, so the amendment is not yet consistent and, by `invariant-resolution.md`, the design is not accepted until they are fixed. Every fact checked against the real files holds (28 statements; two wrong citations on true statements). The eight questions of the owner's brief are answered; the text reads as one design with no em or en dashes.

Follow-up candidates (Medium, no fix pass required): R-5 to R-12.

## What was checked

- The whole merged document, lines 1 to 725, read in four parts.
- The task text: `adversarial/variant-brief.md`, the owner's brief `seed-brief.md`, and `adversarial/invariant-resolution.md` (amendment R-INV-001). `merge-log.md` was read for its change list and its own post-merge validation, so this re-scan could test the claims it makes ("0 contradictions", "31 codes", "R-INV-001 present").
- The planning design `.dev/brainstorms/20261209-iteration-planning-skill/design-spec.md`: lines 18 to 24, 52, 90 to 100, 150 to 166, 218 to 236, 365 to 372, 395, 441, 456, 471, 486, 581, 698 to 714, 744 to 760, 783 to 784, 812, 860 to 876, its heading list, and greps for `clickup_skill`, `wave 13`, `R16`, `R17`, `R20`, `MAP-25`, `test_gh.py`, `lib/rulings.py`, `rebuild`.
- Real files (check 5): both push receipts and the Iteration 4 preview JSON in `/home/coder/workspaces/IronFlow/.dev/onboarding-doc-20260831/clickup/`, the folder listing there, `/tmp/it4-clickup-build.py`, `/tmp/it4-clickup-push.py`, both `stories.json` files and both `stories/` folders under `.dev/iterations/`, `iteration-3/epics/E4B-swill-ib.md`, `iteration-4/README.md`, `src/superclaude/skills/sc-issue-protocol/scripts/clickup_claim.py` (lines 29, 73 to 76, 88 to 94, 104 to 242), `sc-issue-protocol/SKILL.md` lines 100 to 104, `~/.claude/WORKER-CONTRACT.md` lines 1 to 70, and the three repository tests named in section 13. `date -u -d @1797760800` was run. No GitHub or ClickUp call was made, so the dated GitHub states of section 5 were not re-read.
- Mechanical greps over the merged file: every `E-CLK-*` code, every `--` flag, every `test_*.py` name, every "section N", em and en dashes, and leftover merge words with HTML comments removed.

## Findings

Line numbers are those of `merged-output.md` as read on 11 December 2026.

### R-1. BLOCKING (Missing, Decision): the iteration-key wait cannot be answered, and S0 makes the run folder before it knows the folder's path

Quotes:
- line 187 (S0): "makes the run folder and lock; `GET /user` and `GET /list/{id}`; checks the state folder and the iteration key (section 2)"
- line 128: "`runs/<run id>/` run id = icu-<iteration key>-<yyyymmdd-hhmm>" (the run folder sits inside `<state_root>/<iteration key>/`)
- line 500 (failure row): "`E-CLK-ITERATION-KEY` (wait, exit 5) ... creates no folder and no index line"
- line 141: "the approver answers with the ruling `iteration-key <iteration id> <key>` (section 7), which is appended to `iterations.jsonl`"
- line 78: a `--plan-run` start "never resumes an earlier run"; line 79: only `--resume <run id>` records "an approval line or ruling given in the same message"
- line 555: "under `--resume` only, `blocked` with `blocked_question` when the stop waits for a ruling (`E-CLK-AMBIGUOUS`, `E-CLK-ITERATION-KEY`)"

Consequence: the run folder and the run id both contain the iteration key, so S0 cannot make the folder before the key check, and line 500 says no folder is made. When the wait fires there is therefore no run id: `--resume <run id>` cannot carry the ruling, and a `--plan-run` start accepts no ruling. A resumed run always has its key, so the `--resume` case of line 555 can never happen. No command records `iteration-key`, yet `test_state_root.py` (line 680, "the `iteration-key` ruling binds it") and case (4) of `test_inv001_fresh_state_root.py` (line 668) rest on it. This is the iteration-identity rule that `invariant-resolution.md` row 2 ties to R-INV-001; a person who meets the wait is stuck.

Fix text:
- Line 187, S0 cell: replace "the planning run; makes the run folder and lock; `GET /user` and `GET /list/{id}`; checks the state folder and the iteration key (section 2);" with "the planning run; checks the state folder and the iteration key (section 2); only then makes the run folder and lock; `GET /user` and `GET /list/{id}`;".
- Line 78, `--plan-run` row, append: "The one ruling a `--plan-run` start accepts is `iteration-key <iteration id> <key>`, given in the same message by a channel of section 7; S0 records it in `iterations.jsonl` under `writer.lock`, with the quoted words, before it computes the key."
- Line 141, after "binds the new id to the existing key.": add "The wait's `next` is the same `--plan-run` command, to be sent again with that ruling line."
- Line 555: replace "(`E-CLK-AMBIGUOUS`, `E-CLK-ITERATION-KEY`)" with "(`E-CLK-AMBIGUOUS`). `E-CLK-ITERATION-KEY` occurs only at S0 of a `--plan-run` start: `failed` with that reason, and `next` is the `--plan-run` command with the ruling line".

### R-2. BLOCKING (Decision): an unreadable previous mapping gets two different codes and two different behaviours

Quotes:
- line 101: "or the previous entry's `mapping.json` is missing or unreadable: stop `E-CLK-PREVIOUS-MISSING`"
- line 499: "or the previous iteration's `mapping.json` is missing or unreadable" ... "stops at S0, before any listing" ... "`E-CLK-PREVIOUS-MISSING` (stop, exit 2)"
- line 139: "When one iteration's `mapping.json` or `journal.jsonl` cannot be read ... every write for that iteration stops with `E-CLK-STATE-INVALID`; other iterations are not affected"
- line 501: "an unreadable `mapping.json` or `journal.jsonl`" ... "no write for that iteration; other iterations go on" ... "(stop, exit 4)"
- line 680 (`test_state_root.py`): "a missing previous mapping gives `E-CLK-PREVIOUS-MISSING`; an unreadable mapping gives `E-CLK-STATE-INVALID` for that iteration only"

Consequence: one rule says the whole run stops at S0 with exit 2; the other says only the previous iteration's writes stop, with exit 4, and the current iteration's push goes on. The acceptance test pins the second; sections 2 and 8 state the first. An implementer builds one and fails the other.

Fix text:
- Line 101: replace "or the previous entry's `mapping.json` is missing or unreadable: stop `E-CLK-PREVIOUS-MISSING`" with "or the previous entry's `mapping.json` is missing: stop `E-CLK-PREVIOUS-MISSING` (an unreadable one is `E-CLK-STATE-INVALID` for that iteration only, below)".
- Line 499, Detection cell: replace "is missing or unreadable" with "is missing (an unreadable one is the `E-CLK-STATE-INVALID` row below)".

### R-3. BLOCKING (Decision, writes outside the declared yes): C-0 logs time and removes an assignee, while the transport has no time-entry path and the owner's yes names only create, comment and close

Quotes:
- line 638, C-0 "Builds": "tried with `assignees.rem`, and tried for logging time after the close and with a timer running"; "Accepted when": "the scratch task's logged time reads unchanged after the close"; "Writes to ClickUp": "one scratch task: create, comment, close, only after the owner's separate yes"
- line 87: "Delete a ClickUp task, comment, list or time entry (the transport has no DELETE method and no time-entry path, section 10)"
- line 578: "it has no `DELETE` and no time-entry path, so 'never delete a task' and 'logged time survives' hold by construction"
- line 61: `lib/clickup_api.py` is "the only code that sends an HTTP request to ClickUp"
- line 665 (`test_no_delete_no_time.py`): "a scan of the skill folder finds no `DELETE` method and no time-entry path"
- line 705 (risk 10): "C-0 tries logging after a close and with a timer running"

Consequence: logging time and running a timer are time-entry writes. If the C-0 code does them, it needs a time-entry path in `lib/clickup_api.py`, which breaks the by-construction rule of section 10 and fails `test_no_delete_no_time.py`; if a person does them, the text never says so. The owner's separate yes is given against a writes cell that leaves out the `assignees.rem` write, the status write and the time entries, so C-0 as written writes more than the owner agreed to. Check 6 ("no time entry written") fails as written.

Fix text:
- Line 638, "Builds" cell: replace "tried with `assignees.rem`, and tried for logging time after the close and with a timer running" with "tried with `assignees.rem`; a person then logs time on it by hand in the ClickUp app after the close and with a timer running, and the probe reads the task back (the field that shows logged time is UNVERIFIED and is recorded here); the transport never gets a time-entry path".
- Line 638, "Writes to ClickUp" cell: replace "one scratch task: create, comment, close, only after the owner's separate yes" with "one scratch task: create, comment, status change to closed and one `assignees.rem` try, only after the owner's separate yes; any time on it is logged by a person by hand".
- Line 705: replace "C-0 tries logging after a close and with a timer running" with "in C-0 a person tries logging time by hand after a close and with a timer running".

### R-4. BLOCKING (Decision; R-INV-001 not consistent): a task made twice can never be settled, and it refuses every later push of the whole team

Quotes:
- line 290 (reconcile step 3): "the others are listed in the next preview as items made twice, offered for closing with a comment under the next approval, never deleted"
- line 295 (R-INV-001 part 2): "a task that carries a recovery line with this team's slug (any iteration key) ... whose id is in no mapping under `state_root` and in no imported receipt ... In `apply --push` any match refuses the whole push step with `E-CLK-UNMAPPED-MATCH`"
- line 239: `items[].item_key` is "unique per file"
- line 427: "a task carrying this team's recovery line is an unmapped match, never a hand-made task"
- line 504: "close one of them with a comment, by a hand-made line in the next run or by hand"
- line 672 (`test_handmade.py`): "a task carrying this team's recovery line is an unmapped match, not hand-made"
- line 286: the search scope includes closed tasks

Consequence: after `adopt <item key> <task id>` picks one of two tasks, the other still carries the team's recovery line and can be in no mapping, because an item key maps to one task. The pre-create search then finds it on every later run, open or closed, for any iteration key, and refuses every push of the team. The ways out the text offers do not exist: no approval line covers "items made twice" (they are neither in `changes.json` nor hand-made), and line 504's "hand-made line" contradicts section 6 and `test_handmade.py`. Closing it does not help, because the search lists closed tasks. `invariant-resolution.md` says the design is not accepted unless R-INV-001 is present and consistent.

Fix text:
- Mapping table, after line 249, add the row: "| `items[].duplicates` | ids of other tasks carrying this item's recovery line that the approver did not adopt, each with the ruling that recorded it; the pre-create search counts them as mapped |".
- Journal table, after line 271, add the row: "| `duplicate` | the reconcile, after an `adopt` ruling, for each other task carrying the same recovery line | `clickup_id`, the ruling's quoted words |".
- Line 290: replace "offered for closing with a comment under the next approval, never deleted" with "journaled `duplicate` (so the pre-create search no longer counts them) and offered in the next preview as `close-duplicate` rows of `changes.json` under the rollover line: comment first, then the closed status, never deleted".
- Line 504: replace "by a hand-made line in the next run or by hand" with "by the `close-duplicate` row of the next run's rollover line, or by hand".
- Line 667, `test_reconcile_resume.py`, append: "after an `adopt` ruling the other task is journaled `duplicate`, the next push is not refused, and its `close-duplicate` row sends one comment and then one status write".

### R-5. MEDIUM: three lines say the approval digest covers `config.lock.json`, `facts.json` and the per-run flags; the recipe does not include them

Quotes: line 155 "`config.lock.json`, `facts.json` ... covered by the preview digest"; line 590 "S0 copies the file to `config.lock.json`, which the preview digest covers"; line 626 "each is recorded in `facts.json` and covered by the preview digest"; against line 448, the recipe: "the canonical JSON ... of the line's kind, the run id, the bound machine file (`preview.json`, `changes.json` or `handmade.json`), and the SHA-256 of each owner file".
Consequence: two statements of what an approval binds, the defect type invariant-resolution row 3 asked the merge to settle. Behaviour is the same in practice, because both files are written once per preview generation and their values that matter are inside `preview.json`; a hand edit of `config.lock.json` after approval would not void it, although lines 155 and 590 say it would.
Fix text: line 155, replace "covered by the preview digest" with "their values reach the approval through `preview.json` (section 7)"; line 590, replace "which the preview digest covers" with "whose values reach the approval through `preview.json`"; line 626, replace "and covered by the preview digest" with "and reaches the approval through `preview.json`".

### R-6. MEDIUM: the helper's retry of a write after a 429 is stated two ways

Quotes: line 203 "a 429 on a `POST` or `PUT` is returned as `rate_limited` at once and never retried by the helper"; line 662 (`test_clickup_api.py`) "a 429 on a `POST` or `PUT` makes one call and returns `rate_limited`"; against line 485 "a 429 on a create or comment is an uncertain send (section 4) until the API-facts gate records that a 429 there had no effect, after which the helper's one retry applies to it too", and line 703 "a write is not retried on a 429 until the API-facts gate shows the 429 had no effect".
Consequence: after the gate records the fact, one rule retries inside the helper and the other never does. No duplicate follows either way (the retry needs the recorded fact), so nothing named rests on it.
Fix text: line 485, replace "after which the helper's one retry applies to it too" with "after which it is recorded `failed` with reason `rate_limited` and the resume sends it once more under the same approval; the helper never retries a write"; line 703, replace "a write is not retried on a 429 until the API-facts gate shows the 429 had no effect" with "the helper never retries a write; a create or comment that got a 429 is resent by the resume only after the API-facts gate shows the 429 had no effect".

### R-7. MEDIUM: the files table names the wrong writers of `journal.jsonl` and `writer.lock`

Quotes: line 169 `journal.jsonl` writer: "`apply` and `import`"; line 152 `writer.lock` writer: "(`apply`, `import`, the `iteration-key` ruling)"; against line 286 "The reconcile (`lib/journal.py`, run by `derive` ... under `writer.lock`)", whose steps 2 and 5 append `created`, `verified` and `released`; line 153 (`intake` appends `iterations.jsonl` "under `writer.lock`"); line 168 (`ruling add` "under `writer.lock`").
Consequence: a builder who follows the table gives `derive` no right to append to the journal, so a `--plan-run` start cannot record a lost create it finds; `refs/files.md` (pinned "both ways" by the protocol test) would be wrong.
Fix text: line 152, replace "(`apply`, `import`, the `iteration-key` ruling)" with "(`intake` for the index and receipt imports, `derive` for the reconcile, `apply`, `import`, `ruling add`)"; line 169, replace "`apply` and `import`" with "`apply`, `import` and the reconcile run by `derive`".

### R-8. MEDIUM: a run started with `--config <path>` can never be resumed, so it can never push

Quotes: line 78 (`--config` only on the `--plan-run` form); line 79 "`--resume <run id> [--refresh] [--take-over]`"; line 82 "Any other flag ... prints usage"; line 139 (`state_root` has no default and comes from the team file); line 590 (team file default `~/.config/superclaude/iteration-clickup.json`).
Consequence: `--resume` and `--status` find the run folder only through `state_root`, which only the team file names; with no `--config` on those forms they read the default team file, which is absent or another file. The planning call passes no `--config`, so wave 13 is not affected.
Fix text: line 79, form becomes "`--resume <run id> [--config <path>] [--refresh] [--take-over]`" and line 80 "`--status <run id> [--config <path>]`", with the sentence "`--config` must name the team file the run started with; S0 records its path and SHA-256 in `facts.json`, and another file is `E-CLK-RUN-NOT-FOUND`."

### R-9. MEDIUM: two library modules have no test file, one of them the GitHub no-write guard

Quotes: line 52 "`tests/skills/iteration_clickup/` one test file per library module (section 13)"; line 45 lists `gh_read.py` and `config.py`; line 583 "`lib/gh_read.py` ... refuses `-X`, `--method`, `--input`, `gh issue`, `gh pr` and `gh repo set-default`"; section 13 (lines 657 to 681) has no `test_gh_read.py` and no `test_config.py`.
Consequence: the rule "never writes GitHub" and the config refusals (unknown keys, 64 KB, pointer one level, `due_local_time` that does not exist) have no failing check, though the planning design's own `test_gh.py` and `test_config.py` (its lines 810 and 812) are named as the model.
Fix text: add to the section 13 table: "| `test_gh_read.py` | every call is `gh api` GET with a `repos/<owner>/<name>/` path; `-X`, `--method`, `--input`, `gh issue`, `gh pr` and `gh repo set-default` are refused before anything runs |" and "| `test_config.py` | unknown keys, wrong types, over 64 KB, a token-shaped value (never echoed), a missing `state_root`, a pointer followed one level and a pointer to a pointer refused, a `due_local_time` that does not exist or occurs twice on the end date |".

### R-10. MEDIUM: the contract table describes `--resume` endings that the writer rules never write

Quotes: line 196 S9 "writes the contract on a `--plan-run` start"; lines 174 and 526 "on every `--plan-run` start and on every stop after S0 has read the planning run path"; against line 552 "after a `--resume` that applied one part, the part still waiting" and line 555 "under `--resume` only, `blocked`".
Consequence: a resume that ends `partial` leaves the wave-13 contract (still "preview approval") in place, while a resume that stops overwrites it in the planning run folder. The planning skill reads the file once, at wave 13, so nothing named rests on it.
Fix text: line 174 and line 526, replace "and every stop after S0 has read the planning run path" with "including a stop of such a start after S0 has read the planning run path; a `--resume` never writes it, and prints the same keys in its result block"; after line 555 (below the table), add: "The `worker_status` column applies to the contract of a `--plan-run` start; after a `--resume` only `outcome` and `waits` apply, in the printed result block."

### R-11. MEDIUM: the worker's pointer file is written but is in no files table and in no step's outputs

Quotes: line 190 (S3) "writes the prompt, the stub and the worker's pointer file", outputs "`prompts/clickup-text.md`, `texts.md`"; line 208 "`texts --prepare` writes the worker's pointer file in the shape the guard reads".
Consequence: the file that binds the guard (which confines the worker's `Edit`) has no stated path or writer row, so `refs/files.md` cannot list it and the protocol test "`refs/files.md` equals the folder both ways" cannot be met.
Fix text: add to the files table: "| the worker's pointer file, named `<run id>-<worker id>.json` as the guard requires, in the folder the guard reads (set by the planning build, UNVERIFIED) | `texts --prepare` | JSON, the guard's pointer shape (PLAN-DESIGN section 8, 'Pointer files and bindings') | `~/.claude/hooks/iterplan-worker-guard.sh` |", and add "the worker's pointer file" to the S3 output cell.

### R-12. MEDIUM: the contract outcome is not defined when the preview's only lines are rulings (the fresh state folder case)

Quotes: line 295 "the preview prints no push line while one exists"; line 459 "The preview prints each ruling it offers as a ready-to-copy line"; line 551 "`complete` | nothing to create or change"; line 552 "`awaiting-approval` | the preview holds at least one line to give"; line 559 (the planning skill uses `waits`).
Consequence: in test case (1) of `test_inv001_fresh_state_root.py` reached through the planning call, the preview can hold only `adopt` ruling lines. Read narrowly, neither row fits; a builder who picks `complete` makes the planning record "ClickUp: succeeded" with no escalation, and the owner is not told that an import or `adopt` is needed. The wider reading ("line to give" includes a ruling line) gives the right result, so this is a wording gap.
Fix text: line 552, replace "the preview holds at least one line to give" with "the preview holds at least one approval line or ruling line to give (an `adopt` line for an unmapped match counts)".

### Notes (form only; nothing changes if corrected)

- R-13. Line 139: "a rebuild that resets the home folder (PLAN-DESIGN section 18)". PLAN-DESIGN section 18 (lines 1112 to 1162) has no rebuild text; the rule is DV8 (line 67) and section 6 (line 231). Fix: "(PLAN-DESIGN DV8, section 6)".
- R-14. Line 487: "(`max_pages`, default 20, as `clickup_claim.py` lines 203 to 206)". The default is line 74 (`DEFAULT_MAX_PAGES = 20`); lines 203 to 206 are the page-cap stop. Fix: "as `clickup_claim.py` line 74; its page-cap stop is lines 203 to 206".
- R-15. Line 677: "the read probe of C-1". The probe is built in C-0 (line 638). Fix: "the read probe of C-0".
- R-16. Line 389: "the old item is `leave` (below)". The rule is above, line 368. Fix: "(above)".
- R-17. Line 514: "[REQ 8.2]" is a planning requirements tag not defined in this document. Fix: "(PLAN-DESIGN line 751)".
- R-18. Line 668: "named after invariant INV-001" is a debate id. It is glossed in the same sentence; fix only if the owner wants no debate ids: "named after the rule that duplicate safety must not rest on a state folder that may be empty".
- R-19. Line 507: `E-CLK-NOT-APPROVED` and `E-CLK-RUN-NOT-FOUND` have no stated trigger. Fix: "`E-CLK-RUN-NOT-FOUND` (`--resume` or `--status` names a run id with no run folder under `state_root`)", "`E-CLK-NOT-APPROVED` (an `apply` step with no recorded line for its part)".
- R-20. Lines 27 and 628: "a `check_no_literals` test (sections 11 and 13)"; section 13 has no test of that name, only "no literal names" in `test_iteration_clickup_protocol.py` (line 660). Fix: "the no-literal case of `test_iteration_clickup_protocol.py`".
- R-21. Line 459: "PLAN-DESIGN's `lib/rulings.py` pattern"; this skill's library list (line 45) has no rulings module, so the writer of `rulings.tsv` has no module. Fix: add "`ruling add` writes through `lib/state.py`".
- R-22. Line 436: "`h-<nn> close` (closed status plus a comment saying why)" reads status first; S8 is "as S7" (comment first). Fix: "(a comment saying why, then the closed status)".
- R-23. Line 711, Q2 "No": "`recreate` is never available", while line 492 keeps `recreate` for a `missing` item. Fix: "`recreate` is never available for an unknown create".
- R-24. Line 680 says a held `writer.lock` "refuses a second writer" but no code is named, and the S7 and S8 stop cells (lines 194 and 195) lack `E-CLK-RUN-LOCKED` although both take `writer.lock`. Fix: line 141, add "a held `writer.lock` gives `E-CLK-RUN-LOCKED`"; add the code to the S7 stop cell.
- R-25. Line 543 lists four waits including `hand-made approval`; PLAN-DESIGN line 754 names three, and line 559's wording substitutes only `push` or `rollover`. A `--plan-run` start only ever writes `preview approval`, so the planning skill never meets it. Fix: line 559, after "(`push` or `rollover` in place of `preview` for those waits)" add "(`hand-made` likewise)".

## Check 1: contradictions

Found: R-1 (S0 order against the iteration-key row), R-2 (two codes for an unreadable previous mapping), R-4 (a hand-made line for a task section 6 says is never hand-made), R-5 (two statements of what the digest covers), R-6 (two retry rules for a write after a 429), R-7 (writers of the journal and the team lock), R-10 (contract writer against the outcome table), R-22, R-23, R-25.

Checked and consistent (the named rejected rules are absent):
- Locks: `run.lock` per run and `<state_root>/writer.lock` per team, both taken by `--take-over` (lines 79, 129, 141, 152); no text says the lock is per run only.
- Closing order: comment first, verified, then status, read back, everywhere it is stated (lines 194, 309, 367, 371, 375, 493, 578, 641, 665). Only the hand-made wording of line 436 reads the other way (R-22, a note).
- State root: one rule, required, absolute, shared, no default (lines 121, 139, 615, 668 case 3). No home-folder default for the state root remains; the only home-folder default is the team file (line 590), which is safe because a missing team file stops the run.
- Approval code: one recipe, over a projection with the approval-lines block removed (line 448); no text computes the code over a file that holds it. The `Binds` column (lines 454 to 456) agrees with it. R-5 is the only leftover.
- Approval lines: three everywhere (lines 446, 452 to 456, 461, 467, 541).
- Steps: S0 to S9, ten rows (lines 185 to 196, 524, 538).
- Error codes: 18 in the table plus 13 listed is 31 (line 507), the same 31 as the protocol test (line 660) and as the distinct codes used in the text.
- Driver: one script, `scripts/iterclick.py` (lines 44, 180).
- Increments: C-0 to C-4 (lines 636 to 642), referred to consistently except R-15.
- Stories reviewed: the union of both plans (lines 189, 325, 671); no "ClickUp-tracked only" rule remains.

## Check 2: references that must resolve

- Error codes: all 31 distinct `E-CLK-*` codes used are in the failure table (18) or the "Other codes" list (13). Two have no stated trigger (R-19).
- Flags: every `/sc:iteration-clickup` flag used is in the flag table (lines 76 to 80). The six removed flags occur only in the command test row that says they give the usage stop (line 659). Other `--` words are driver verb arguments, other commands' flags, or `gh` flags the skill refuses.
- Files: every file named is in the tree (lines 120 to 137), the files table (lines 149 to 174) or the layout (lines 38 to 53), except the worker's pointer file (R-11).
- Scripts and tests: one driver; every test file named is in the section 13 table, except the repository tests of line 683 (all three exist on disk) and PLAN-DESIGN's `test_gh.py` (exists at its line 812). `check_no_literals` is not a test name (R-20). Two library modules have no test file (R-9).
- Sections and step ids: sections 1 to 14 exist; every internal "section N" points to a section that holds the cited rule, except "(below)" on line 389 (R-16). PLAN-DESIGN anchors: lines 93, 157, 160, 225, 233, 749 to 758, 751, 752, 753, 867 and 873, sections 4, 6, 7.2, 7.3, 8 ("Exit codes", "Pointer files and bindings", "Why a stub filled with Edit", "Issue and pull request text is untrusted data"), 9, 10 (plan code), 11.3 item 3, 14 (`test_gh.py`), 15, rules R16, R17 and R20, `MAP-25` and `lib/rulings.py` all resolve. "PLAN-DESIGN section 18" for the rebuild does not (R-13).

## Check 3: consistency with the planning design

| Point | Merged text | PLAN-DESIGN | Result |
|---|---|---|---|
| Call happens before the record flips to `Status: complete` | line 514 | line 751 | consistent |
| Intake does not require `Status: complete` | lines 112, 514, 670 (both first lines accepted) | line 751 | consistent |
| `clickup_skill`, default `iteration-clickup`, `none` calls nothing; a change marks wave 13 only | lines 71, 511 | lines 225, 233 | consistent |
| Passes the run dir and the iteration id only | lines 78, 516 to 520 | line 752 | consistent |
| Reads back only `return-contract.yaml` | lines 87, 136, 526 | line 753 | consistent; the path is fixed by this design, as line 753 leaves to it |
| A ClickUp wait is one `escalations` entry and makes the planning outcome `partial` | line 559 | lines 747, 754 | consistent; the fourth wait word `hand-made approval` is not mapped (R-25, never reached from wave 13) |
| Skip path changes nothing else | line 559 | line 755 | consistent |
| Never as a worker, no `--unattended` | lines 84, 581, 683 | lines 99, 783, 784 | consistent; `WORKER-CONTRACT.md` line 22 confirms a Skill-tool call is never guard-checked |
| The planning skill never writes ClickUp | lines 18, 559 | line 52 (D20), line 756 | consistent |
| Call is built in planning increment I-3 | lines 642, 647 | line 867 | consistent |

The contract outcome for a preview that holds only ruling lines (R-12) and the iteration-key stop in a `--plan-run` start (R-1) are the two places where the call's result can reach the planning skill without the escalation the planning design expects.

## Check 4: amendment R-INV-001

| Part | Where | Present | Consistent |
|---|---|---|---|
| (1) `state_root` required, explicit, no per-home default | config row line 615; tree line 121; rule line 139; S0 line 187 (`E-CLK-STATE-INVALID`); failure row line 501; test line 668 case (3) | yes | yes |
| (2) pre-create search of the complete listing for this team's recovery line and the exact planned name under the planned parent; refuse with a named code; resolve by import or adopt | section 4 line 295; S2 line 189; S6 line 193; failure row line 502; section 9 line 524; risk 3 line 698 | yes | no: a task made twice can never be mapped, so the refusal never lifts (R-4) |
| (3) a test named after INV-001 that fails on the old behaviour | line 668 (`test_inv001_fresh_state_root.py`, five cases and a passing pair); C-2 acceptance line 640 | yes | yes |
| Companions INV-002, INV-019, INV-032 (row 2 of the resolution) | iteration key line 141, rows 499 and 500, `recreate` rule line 292 | yes | iteration key: no answer path (R-1); previous iteration: two codes (R-2); `recreate`: consistent |
| C-031 one stated rule (row 3) | line 448 | yes | one leftover claim of wider coverage (R-5) |

Increments: C-2 carries the pre-create refusal and the INV-001 test (line 640); C-1 builds `derive`, which reports matches as findings. Tests: present. Because R-1 and R-4 sit inside parts the gate names, the amendment is present but not yet consistent.

## Check 5: facts against real files

28 statements checked; 26 true, 2 with a wrong citation on a true statement (R-13, R-14).

| # | Statement in the merged design (line) | File read | Result |
|---|---|---|---|
| 1 | Iteration 3 parent `1dfj1yrxh1d`, name "IronClaude iteration 3: Leandro's epic E3 and William's epic E4", no assignee (395) | Iteration 3 receipt lines 7 to 10 | true |
| 2 | `1dfj1yrxh1e` Leandro Machado, 12 stories; `1dfj1yrxh1f` William Surmak, 2 stories (395) | receipt lines 14 to 28 | true (733, 446, 699, 825, 465, 618, 702, 333, 313, 603, 376, 552; and 540, 555) |
| 3 | list `901715162567`, due `2026-12-06`, bare issue numbers (395, RC4, RC6) | receipt lines 2, 19, 28, 32 | true |
| 4 | Iteration 4 receipt: 5 feature items and 12 task items, 17 in all, ids `1dfj1yrzvp2` to `1dfj1yrzvpj`, issues as `Owner/Repo#N` (172, 639, 676) | Iteration 4 receipt | true: vp2, vp6, vp9, vpc, vpg are features; vp3, vp4, vp5, vp7, vp8, vpa, vpb, vpd, vpe, vpf, vph, vpj are tasks |
| 5 | Worked example task ids: 733, 376, 552 on Clay's `1dfj1yrzvp7`; 825, 465, 603 on William's `1dfj1yrzvp8`; 618, 313 on William's `1dfj1yrzvpf` (404 to 411) | Iteration 4 receipt lines 106 to 155, 268 to 288 | true |
| 6 | IronbellyOrg/Coder issue 552 is on Clay's Coordinators and watchers task, a follow-up of coordinator-ensure (395, 409) | receipt line 62 (`1dfj1yrzvp4`); Iteration 4 `stories.json` title "coordinator-ensure: live findings ... (follow-up to #516)" | true |
| 7 | Preview target: workspace `14226392`, folder `90174360968`, list `901715162567` "Sprint 4 (7/13 - 7/31)", Department field and AI option ids (603 to 606) | preview JSON `target`, `defaults` | true |
| 8 | Push script refuses when the receipt exists (line 10), writes it in `finally` (35 to 37), `urlopen` with no timeout (23), body lines 17 to 20, `DUE_MS` line 8 (RC1 to RC3, 224, 280, 606 to 611) | `/tmp/it4-clickup-push.py` | true |
| 9 | Build script: people lines 8 to 12, the "All instructions ..." line 13, hand text lines 19 to 93, theme regex 99 to 104, `clean()` 106 to 108 with the tags listed, tags 133 and 134, names 145 and 151 (RC3, RC7, 208, 602, 610, 614) | `/tmp/it4-clickup-build.py` | true |
| 10 | `1797760800000` ms is 2026-12-20 10:00 UTC (611) | `date -u -d @1797760800` | true |
| 11 | Iteration 3 `stories.json` holds 58 stories; Leandro 12 and William 2 equal the receipt (400) | jq count and owner tally: Ryan 23, Clay 21, Leandro 12, swill-ib 2 | true |
| 12 | Iteration 4 `stories.json` holds 129 stories, 22 with "carried over from Iteration 3" (400) | jq count and grep | true |
| 13 | 14 Iteration 3 stories are in Iteration 4 (Leandro 8, Ryan 5: 706, 725, 753, 774, 777, Clay 1: 611); the other 56 previous stories; 112 `newly-planned`; five noted stories 757, 770, 930, 1102, 1142 in no Iteration 3 file (419) | both `stories.json` files and the Iteration 3 `stories/` listing | true: 23 - 5 = 18, 21 - 1 = 20, 12 - 8 = 4; 18 + 20 + 4 + 2 + 12 = 56; 129 - 14 - 3 = 112; 22 = 14 + 3 + 5 |
| 14 | 15 story files absent from `stories.json`: 354, 721, 761, 867, 877, 878, 879, 901, 915, 922, 926, `coder-544`, `infradocs-26`, `ironops-3`, `ironops-5` (422) | Iteration 3 `stories/` (73 files) against `stories.json` (58) | true |
| 15 | `stories/552.md` exists; other repositories use prefixed names (395) | file listing | true |
| 16 | `epics/E4B-swill-ib.md` covers issues the owner moved into Iteration 3 on 30 November (422) | its header | true (three issues: two IronClaude, one Coder) |
| 17 | Leandro left on 4 December, `iteration-4/README.md` line 3 (395) | README line 3 | true |
| 18 | Iteration 4 rows carry a `file` key, Iteration 3 rows do not; `stories/733.md` exists in both (725) | jq keys of the first row of each; file listing | true |
| 19 | `clickup_claim.py` `request` at lines 104 to 133, token in `Authorization` at line 109, 30-second timeout (203, 571) | lines 76, 104 to 133 | true |
| 20 | `match_rule` lines 148 to 160; `skipped` with `no_token` lines 164 to 166; `GET /user` line 176 (291, 494, 628) | same file | true |
| 21 | page cap stop lines 203 to 206; `ambiguous` lines 212 to 220; `assignees.add` line 236; exceptions caught lines 239 to 242 (18, 340, 487, 571) | same file | true |
| 22 | default `max_pages` 20 "as `clickup_claim.py` lines 203 to 206" (487) | line 74 `DEFAULT_MAX_PAGES = 20` | true value, wrong lines (R-14) |
| 23 | 100 tasks per page, closed tasks left out by default (487, 617, 720) | `clickup_claim.py` line 29; `enrichment/codebase-context.md` line 15 | true |
| 24 | `sc-issue-protocol/SKILL.md` line 102 uses `uv run --no-project python "<skill base>/scripts/..."` (180) | SKILL.md line 102 | true |
| 25 | `WORKER-CONTRACT.md`: never-as-worker list line 24, Skill-tool call never guard-checked line 22, WC-4 fields line 34, confirmation channels lines 60 to 64 (84, 461, 526, 581) | `~/.claude/WORKER-CONTRACT.md` | true; line 35 also confirms that `artifacts` leaves out paths outside the repository (line 533) |
| 26 | The same clickup folder holds `ironclaude-v5-impact-validation-20261104-push-receipt.json` (427) | folder listing | true |
| 27 | PLAN-DESIGN section 7.3: 5 features, 12 tasks, 129 stories (639) | design-spec lines 365 to 367 | true |
| 28 | "a rebuild that resets the home folder (PLAN-DESIGN section 18)" (139) | design-spec headings and grep for "rebuild" | true statement, wrong section (R-13) |

Not re-checked: the GitHub states dated 10 and 11 December 2026 in the worked example (no GitHub call was made); the design already marks them as dated observations.

## Check 6: safety

- No DELETE: the transport's method set is `GET`, `POST`, `PUT`; a `DELETE` raises before a socket opens (lines 87, 203, 283, 578, 662, 665). No text calls DELETE. Pass.
- Token: read only inside `lib/clickup_api.py`, sent only in the `Authorization` header, never in a subprocess, file, prompt, log, journal, exception or result block; the loader refuses a `pk_` value without echoing it; `test_token_never_leaks.py` uses a sentinel (lines 104, 571, 573, 664). The text worker has no shell and the session never Reads the owner files that hold issue titles (line 586). Pass.
- No time entry written: fails as written. C-0 tries "logging time after the close and with a timer running" through a skill whose transport has no time-entry path, and the owner's separate yes is given against a writes cell that omits those writes and the `assignees.rem` write (R-3).
- Nothing created or changed before the owner's line: a `--plan-run` start, the planning call included, never writes ClickUp (lines 78, 87, 199, 524, 581, 661); S6 to S8 run only under `--resume` and only for recorded lines (line 199); hand-made tasks need the named line (line 438); C-0, C-2 and C-3 smoke writes need the owner's separate yes or a list the owner names (lines 638 to 641). Pass, apart from the C-0 scope gap in R-3.
- No duplicate by any path the document describes. Paths traced: a create is never resent after an uncertain send (lines 280, 291, 305); `not-sent` is resent only because the request never left (line 288); a 429 on a create stays `unknown` until the gate records it had no effect (lines 267, 485); `recreate` needs a complete zero search, the recorded round trip and the approver's line (line 292); a `missing` item is recreated only by ruling and an `inaccessible` one never (line 492); two runs of one iteration share one journal and are serialized by `writer.lock` (lines 141, 524); a fresh or copied state folder is caught by the pre-create search (line 295); a receipt item that matches no desired item stops the import (line 317). No path creates a duplicate. The opposite defect exists: once a duplicate exists, the same search blocks every later push of the team (R-4).

## Check 7: owner's eight questions, single voice, dashes

| Owner's question (`seed-brief.md` lines 19 to 26) | Answered in | In substance |
|---|---|---|
| 1. Steps, scripts or model, every file written; workers write files | sections 2 and 3 (tree, files table, step table, "What the model writes", "How scripts check the model's text") | yes |
| 2. No duplicates; the mapping as proof; resuming a half-finished push | section 4 (journal, mapping schema, idempotency per call, reconcile, pre-create search, resume table) | yes |
| 3. Rollover against Iteration 3: the five outcomes, the action per outcome, never delete, close is status plus comment, the person-as-epic shape, William's placeholders | section 5 (evidence order, rules 1 to 12, action table, worked example with the real ids and counts, placeholders UNVERIFIED) | yes; "move under the new feature" is answered as a write kind that stays off |
| 4. Hand-made tasks listed and never changed without a named approval | section 6 | yes |
| 5. Approval points, what the owner reads in plain English | section 7 | yes |
| 6. Failure handling: failed call, rate limit, item changed by hand | section 8 | yes |
| 7. How the planning skill calls it, what it reads back, the skip path | section 9 | yes |
| 8. Increments | section 12 | yes |

Single voice: with HTML comments removed, no "Variant", "round 2", "debate", "merge change", "settled rule", "refactor" or "the plan" in the merge sense remains. Two process ids remain visible: "invariant INV-001" (line 668, glossed in place, R-18) and "[REQ 8.2]" (line 514, R-17). Notes only.

Dashes: no em dash and no en dash anywhere in the file (grep for U+2013 and U+2014 found none).
