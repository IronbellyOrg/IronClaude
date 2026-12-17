Status: complete

# Merge Execution Log

## Metadata
- Base: Variant A, `variant-1-opus-architect.md` (opus:architect)
- Plan: `refactor-plan.md` (34 planned changes)
- Merged output: `/home/coder/workspaces/worktrees/IronClaude/iteration-planning-skill/.dev/brainstorms/20261210-iteration-clickup-skill/brainstorm/nested/adversarial-1/merged-output.md`
- Executor: merge-executor agent
- Changes applied: 34 of 34 (change 1 partly, see its entry)
- Status: success
- Timestamp: 2026-12-11T00:29:47Z (start)

## Changes Applied

<!-- One entry per change, appended as each change is applied. -->
### Change 1: Title, type line and provenance header
- **Status**: partly applied
- **Source**: Base, lines 1 to 5; template section 6
- **Target**: document head
- **Before**: title "Variant 1 (architect lens): design specification ..."; type line naming the adversarial debate and the architect lens.
- **After**: `Status: complete` kept; the three template provenance comments and one comment holding the merge record placed above the title; title "Design specification of the iteration ClickUp skill (`/sc:iteration-clickup`)"; type line "Written 11 December 2026 for `.dev/brainstorms/20261210-iteration-clickup-skill/`. Design only: ...".
- **Why partly**: the plan's visible title suffix ", merged" and its type-line wording ("three variants of the adversarial debate", "plan: `refactor-plan.md`") would make the visible text a record of its merge, which the team lead's rule 3 forbids. The same facts are kept, word for word, in an HTML comment at the head.
- **Provenance tag**: `<!-- Source: Base (original) -->` (document head) and `<!-- Source: Base (original, modified), title and type line, per merge change 1 -->`

### Change 2: Purpose names the current planning revision and the second ClickUp writer
- **Status**: applied
- **Source**: Variant C (haiku:backend), section 1
- **Target**: section 1, Purpose paragraph
- **Before**: "revision 3"; "the only ClickUp writer of the iteration family" with no mention of `/sc:issue --claim`.
- **After**: "revision 3e as modified on 10 December 2026"; one appended passage naming `clickup_claim.py` as a second writer (assignee add, line 236) and saying this skill treats it as drift and never undoes it.
- **Provenance tag**: `<!-- Source: Base (original, modified); planning revision and second ClickUp writer from Variant C (haiku:backend), section 1, per merge change 2 -->`
### Change 3: Root-cause table at the top of section 1
- **Status**: applied
- **Source**: Variant B (sonnet:analyzer), section 1 (RC1 to RC7), rule column as the plan rewrote it
- **Target**: section 1, new block between the Purpose paragraph and "**Name.**"
- **Before**: no root-cause table.
- **After**: "Root causes this design removes" with seven rows RC1 to RC7 (defect, evidence file, rule and the section that holds it).
- **Provenance tag**: `<!-- Source: Variant B (sonnet:analyzer), section 1 (RC1 to RC7), rule column rewritten to the merged rules, per merge change 3 -->`

### Change 4: The shared skill parameter paragraph matches the current planning design
- **Status**: applied
- **Source**: Variant C (haiku:backend), sections 1 and 9; PLAN-DESIGN lines 93, 157, 225, 233, 749 to 758
- **Target**: section 1, paragraph "The shared skill parameter" (replaced whole)
- **Before**: resolves the value to the protocol skill folder `sc-<v>-protocol/SKILL.md`; says the subsection "Wave 13 and the ClickUp skill" is not in PLAN-DESIGN.
- **After**: PLAN-DESIGN already holds `Skill` (line 93), the wave 13 call (line 157) and the subsection (lines 749 to 758); the planning session resolves the command file (installed, then project) and calls `/sc:<value>`; this skill's command file and Activation are named. The old "not in the file" statement is gone.
- **Provenance tag**: `<!-- Source: Variant C (haiku:backend), section 1 and section 9, checked against PLAN-DESIGN lines 93, 157, 225, 233, 749 to 758, per merge change 4 -->`

### Change 5: The merged flag list, written out
- **Status**: applied
- **Source**: Variant C (haiku:backend), section 1 (seven flags); Base section 1 (`--take-over`); invariants INV-027, INV-033
- **Target**: section 1, flags heading, table and the paragraph after it (replaced)
- **Before**: five start forms with `--previous-handoff`, `--list`, `--due`, `--import-receipt`, `--default-repo`, `--caller`, `--output-dir`.
- **After**: three forms: `--plan-run ... --iteration ... [--previous <dir> | --previous none] [--config]`, `--resume <run id> [--refresh] [--take-over]`, `--status <run id>`; the paragraph says receipts come from `receipt_imports`, lists the usage stops, and states that no nested-mode, due-date, list or token flag exists. Leftover mentions of the removed flags elsewhere are removed by their owning changes (checked in the post-merge validation).
- **Provenance tag**: `<!-- Source: Variant C (haiku:backend), section 1 (seven flags), with --take-over from Base section 1 and the inputs of invariants INV-027 and INV-033, per merge change 5 -->`

### Change 6: "What it never does"
- **Status**: applied
- **Source**: settled rule C-003 of the plan's overview; Variant C (haiku:backend), section 4
- **Target**: section 1, paragraph "What it never does"
- **Before**: "create, close, move or reassign anything before the matching approval line is recorded"; "the lists named by the mapping files it reads"; "except `<output-dir>/return-contract.yaml` in nested mode".
- **After**: "create, close, comment on or reassign anything during a `--plan-run` start, or under `--resume` before the matching approval line is recorded"; "the lists named by the team's mapping files under `state_root`"; "except its one file `<planning run dir>/clickup/return-contract.yaml` (section 9)"; appended "resend a create whose outcome is unknown except under the `recreate` rule of section 4; move or re-parent any item".
- **Provenance tag**: `<!-- Source: Base (original, modified) per settled rule C-003 of the merge, with Variant C (haiku:backend), section 4, per merge change 6 -->`
### Change 7: The planning-run input and the exact intake test
- **Status**: applied
- **Source**: settled rule X-009 of the plan's overview; PLAN-DESIGN lines 160, 751, 873; Variant B (sonnet:analyzer), section 9 item (d)
- **Target**: section 2, first row of the inputs table (replaced); new paragraph after the inputs table
- **Before**: reads `record.md` first line and refuses a record not `Status: complete`.
- **After**: the row reads `state.json`, `approvals.tsv`, `facts.json`, `config.lock.json` (with time zone), `plan/map.json`, feature files and `record.md` (report only), through the versioned read contract; refused by `E-CLK-PLAN-NOT-READY` or `E-CLK-PLAN-SHAPE`. New "The intake test" with four numbered conditions (waves 0 to 12 ended, plan approved on the current hash, iteration agrees, record's first line is not a readiness test) and the resume plan-hash check. The old "record not `Status: complete`" refusal is gone.
- **Provenance tag**: `<!-- Source: Base (original, modified); planning-run row per merge change 7 (...) -->` above the table; `<!-- Source: settled rule X-009 of the merge, PLAN-DESIGN lines 160, 751, 873, per merge change 7 -->` above the intake test

### Change 8: A durable shared state root, one team writer lock, a once-assigned iteration key and a named previous iteration
- **Status**: applied (one visible citation moved into the provenance comment)
- **Source**: amendment R-INV-001 part 1; invariants INV-001, INV-002, INV-003, INV-019, INV-033; Variant C (haiku:backend), sections 2 and 8; Base section 2
- **Target**: section 2 previous-iteration row, tree, `state_root` paragraph, new paragraph, files table (two new rows, `rulings.tsv` row, journal writer); section 11 `state_root` row; section 8 three new rows
- **Before**: `state_root` defaulted to `~/.local/state/superclaude/iteration-clickup`; only a per-run `run.lock`; `rulings.tsv` per run; "no mapping and no `--previous`" read as "no previous iteration".
- **After**: `state_root` required, absolute, shared, no default (`E-CLK-CONFIG-INVALID`, `E-CLK-STATE-INVALID`); tree with `writer.lock`, `iterations.jsonl`, per-iteration `rulings.tsv` and the contract path; "The iteration key is assigned once" and "One writer at a time" paragraph (`E-CLK-ITERATION-KEY`, `--take-over`, no removal by age); previous iteration from `--previous` or the index, else `E-CLK-PREVIOUS-MISSING` or one escalation; files-table rows for `writer.lock` and `iterations.jsonl`; `rulings.tsv` row with run id and five kinds; journal written under `writer.lock`; section 11 `state_root` "required absolute path, no default"; section 8 rows for `E-CLK-PREVIOUS-MISSING`, `E-CLK-ITERATION-KEY`, `E-CLK-STATE-INVALID`.
- **Note**: the plan's visible citation "(Variant C section 2 line 89)" after "it cannot stop a person or another tool editing ClickUp" was not placed in the visible text (team lead rule 3); it is in the provenance comment.
- **Provenance tag**: `<!-- Source: amendment R-INV-001 part 1 (invariant-resolution.md) with invariants INV-001, INV-002, INV-003, INV-019, INV-033; shared root and writer lock from Variant C (haiku:backend), section 2; per-iteration folder from Base section 2; per merge change 8 -->` above the tree; one comment each above the inputs table, the files table, the failure table and the config table naming the rows changed
### Change 9: Files table: the contract path, what the live snapshot keeps, what `changes.json` binds and the parts of `preview.md`
- **Status**: applied
- **Source**: Variant B (sonnet:analyzer), section 7 (preview parts 0 to 4); Variant C (haiku:backend), section 9; invariants INV-005, INV-026
- **Target**: section 2 files table, cells of `live/clickup-<n>.json`, `preview.md`, `changes.json`, and the contract row
- **Before**: live snapshot without recovery line or creator; `preview.md` described in one phrase; comment text bound as written; contract at `<output-dir>/return-contract.yaml` in nested mode with `caller` and `contract_path`.
- **After**: snapshot keeps the recovery line and (once recorded) the creator id; `preview.md` in parts 0 to 4 plus the approval-lines block; the new task named by item key in the bound comment text, link filled in at apply; contract at `<planning run dir>/clickup/return-contract.yaml` with WC-4 fields and `iteration_clickup_return`, written on every `--plan-run` start and every stop after S0.
- **Provenance tag**: `<!-- Source: Base (original, modified); cells of live/clickup-<n>.json, preview.md (...), changes.json and the return-contract row (...) per merge change 9 -->` above the files table

### Change 10: Steps table
- **Status**: applied
- **Source**: settled rules S-005 and C-003; Variant B (sonnet:analyzer), section 3 (writer check, duplicate scan); Variant C (haiku:backend), section 4 (direct read of mapped ids); invariants INV-007, INV-035
- **Target**: section 3 step table rows S0, S1, S2, S4, S6, S7, S9 and the paragraph after the table
- **Before**: S0 "plan record complete and approved" with `E-CLK-WORKSPACE-MISMATCH`; S4 "standalone: wait ...; nested: finish"; S9 without a duplicate scan; "S6, S7 and S8 run only for the approval lines recorded".
- **After**: S0 adds state folder, iteration key, receipt imports, writer check and roster check, outputs `iterations.jsonl`, must pass the intake test, stops add `E-CLK-WRITER`, `E-CLK-STATE-INVALID`, `E-CLK-ITERATION-KEY`, `E-CLK-PREVIOUS-MISSING`, `E-CLK-IMPORT-UNMATCHED` and drop `E-CLK-WORKSPACE-MISMATCH`; S1 lists the search scope and reads mapped ids directly; S2 union of both plans, unmapped-match check, `E-CLK-AMBIGUOUS` as a finding in a `--plan-run` start; S4 never stops; S6 refuses on unmapped match, takes `writer.lock`, adds `E-CLK-UNMAPPED-MATCH` and `E-CLK-RUN-LOCKED`; S7 comment verified before status, `writer.lock`; S9 duplicate scan (`E-CLK-DUPLICATE-FOUND`, "close one of them with a comment; never delete it") and the contract path; the paragraph says S6 to S8 run only under `--resume` and a close waits for a verified new task.
- **Provenance tag**: `<!-- Source: Base (original, modified); rows S0, S1, S2, S4, S6, S7 and S9 per merge change 10 (...) -->` above the table; `<!-- Source: settled rule C-003 of the merge, per merge change 10 -->` above the paragraph
### Change 11: One rate-limit rule for reads and writes, with pacing
- **Status**: applied
- **Source**: Variant C (haiku:backend), section 8; Variant B (sonnet:analyzer), section 3 (`min_interval_seconds`); invariant INV-031
- **Target**: section 3 helper paragraph; section 8 rate-limit row; section 11 new row; section 14 risk 8
- **Before**: a 429 on any call waited and retried once; "three changes"; "no pacing is built".
- **After**: a 429 retried only on a `GET`; a 429 on `POST` or `PUT` returned at once; a `Retry-After` over 60 seconds stops the step with the earliest retry time; "four changes" with "a 429 is retried only for a `GET`"; writes paced `min_interval_seconds` apart (default 1.0, new config row); parity test limited to `GET` 429 cases; failure row and risk 8 restate the same rule.
- **Provenance tag**: comments above the helper paragraph, the failure table, the config table and the risks table, each naming merge change 11

### Change 12: The text worker is reused only under its guard, and nothing is imported across skill folders
- **Status**: applied
- **Source**: Variant C (haiku:backend), sections 2, 3 and 14; PLAN-DESIGN section 8; invariant INV-036
- **Target**: section 1 layers table (`lib/texts.py` row); section 3 helper paragraph last sentence, "What the model writes" worker sentence, row S3; section 8 two rows; section 10 "Untrusted text"; section 14 risk 4
- **Before**: the worker safety code "imported and not copied"; the worker with "a sixth prompt kind"; S0 looks for "the planning skill's worker library"; risk 4 "accepted: both ship in one install".
- **After**: nothing imported across skill folders, the preflight mirrored with a parity test; the worker started with the Task tool only when the agent file exists and this skill's preflight accepts; pointer file shape named; `E-CLK-NEEDS-PLAN-SKILL` for a missing agent at S0, `E-CLK-WORKER-STALLED` for a refused preflight; S3 writes the pointer and runs the preflight; the session never Reads the preview files (protocol test) and the Bash-limiting hook is named and not built; risk 4 rewritten.
- **Provenance tag**: comments above the layers table, the helper paragraph, "What the model writes", the step table, the failure table, "Untrusted text" and the risks table, each naming merge change 12
### Change 13: Item keys become identity tuples, with an issue index
- **Status**: applied
- **Source**: Variant C (haiku:backend), section 4; PLAN-DESIGN line 233; invariant INV-022
- **Target**: section 3 "What the model writes" (block key); section 4 mapping table `item_key` row and new `issue_index` row; journal lead-in; re-run paragraph
- **Before**: joined string keys `feature:<id>`, `task:<feature id>-<person id>`, `legacy:<id>`.
- **After**: keys are JSON arrays `["feature", ...]`, `["task", ..., ...]`, `["legacy", ...]`; `issue_index` with `E-CLK-PLAN-SHAPE` for one story on two tasks; journal lines carry the array; the re-run removes a moved story before adding it, a blocked move is `E-CLK-DRIFT` per item and never invalidates the records, verified actions shown as done history.
- **Provenance tag**: comments above the mapping table, the journal lead-in, "What the model writes" and the re-run paragraph, each naming merge change 13

### Change 14: A visible recovery line in every created item
- **Status**: applied
- **Source**: Variant C (haiku:backend), section 4
- **Target**: section 4 mapping table (new `items[].recovery_line` row) and new paragraph after it; section 3 script-written lines; section 12 named-and-not-built list; section 14 risk 2
- **Before**: no recovery line; a hidden HTML-comment marker named and not built; risk 2 relied on a creation-time window.
- **After**: "The recovery line" paragraph (`Sync reference: [<team slug>, <iteration key>, <kind>, <feature id>, <person id or null>]`, only adoption proof, open question Q2, round trip UNVERIFIED until C-0); the line listed among script-written text; the hidden-marker item deleted; risk 2 effect and recommendation rewritten.
- **Provenance tag**: `<!-- Source: Variant C (haiku:backend), section 4 (recovery line), per merge change 14 -->` plus comments above the mapping table, "What the model writes" and the risks table

### Change 15: The reconcile, unknown creates and the pre-create refusal
- **Status**: applied (the amendment's code name moved into the provenance comment)
- **Source**: settled rule C-010; amendment R-INV-001 parts 2 and 3; invariants INV-001, INV-015, INV-032; Variant C (haiku:backend), section 4
- **Target**: journal rows (`intent`, `created`, `failed`, `unknown`, new `released`); create row; the reconcile and the 60-second paragraph (replaced); new "Before any create" paragraph; resume rows; section 8 write-unknown and ambiguity rows and the new unmapped-match row; section 13 `test_reconcile_resume.py` row and new `test_inv001_fresh_state_root.py` row
- **Before**: the reconcile adopted by name, parent and first link within a creation-time window, created again when nothing matched, and waited 60 seconds; a 429 on a create was retried.
- **After**: search scope is the target list plus every mapped list; five-step reconcile (not-sent creates once, one recovery-line match adopted, two stop `E-CLK-AMBIGUOUS`, none stays `unknown` with name candidates listed, `recreate` counts only after a complete zero search plus the API-facts gate plus the approver's ruling); the pre-create refusal `E-CLK-UNMAPPED-MATCH`; four resume rows; the 60-second paragraph and the `date_created` window are gone; the two tests written out.
- **Note**: the plan's visible "(R-INV-001: the guard for a fresh or copied state folder)" is written "(the guard for a fresh or copied state folder)"; the amendment name is in the comment. The test row's "fails on the base design" is written "fails on a design that reads an empty state folder as nothing created yet", and "invariant INV-001" carries a few words of meaning.
- **Provenance tag**: comments above the journal lead-in, the idempotency table, the reconcile, "Before any create", the resume table, the failure table and the tests table, each naming merge change 15
### Change 16: Closing an item: a marker derived from the iteration, the comment verified before the status, wording that stays true, the new task's link filled in at apply
- **Status**: applied
- **Source**: Variant C (haiku:backend), sections 4, 8 and 10; invariants INV-003, INV-006, INV-025, INV-026
- **Target**: section 4 comment row and last resume row; section 5 `close` and `comment` "What is written" cells and new paragraph "How a close is written"; section 8 partly-applied-rollover row; section 10 allow-list paragraph last sentence
- **Before**: status written first, then a comment ending `Sync record: <action id>` (per run); "Closing is a status change plus a comment".
- **After**: marker `Sync record: <iteration key> <action kind> <task id>`; comment create and read UNVERIFIED with the handler off until C-0; comment posted and verified before the status; a skipped status leaves "commented, not closed" and no second comment; closed status word checked per list; new task's link rendered at apply, close waits for a verified new task; "Closing is a verified comment followed by a status change".
- **Provenance tag**: `<!-- Source: Variant C (haiku:backend), sections 4 and 10; invariants INV-006, INV-025, INV-026; per merge change 16 -->` above the new paragraph; comments above the idempotency table, the resume table, the action table, the failure table and the allow-list paragraph

### Change 17: The rollover reviews both plans, uses the brief's outcome words, sends unclear closes to the approver and matches people by ClickUp user id
- **Status**: applied
- **Source**: Variant B (sonnet:analyzer), section 5; Variant C (haiku:backend), section 5; invariants INV-016, INV-030
- **Target**: section 2 live GitHub row (one word); section 5 rollover paragraph, "Which stories are reviewed", authority ranks 1 and 4, outcome rules table, per-outcome rows, the omitted-story-files sentence
- **Before**: previous-iteration stories only; ten rules with `handled-otherwise`, `unreadable`, `conflict`, `rolled-over-same`, `rolled-over-other`, no-reason closes presumed `done`; previous person by assignee name.
- **After**: the union of both plans with one row per story in `rollover.md`; twelve rules with `handled-elsewhere`, `decided`, `unknown`, `unclear`, `rolled-over-unchanged`, `rolled-over-reassigned`, `newly-planned`, `dropped`; a planned story closed on GitHub is `done` or `cancelled` by rules 6 and 7; previous person by ClickUp user id, two assignees settled through `aliases`; per-outcome rows for `newly-planned` and `unclear`/`unknown`; omitted story files get an outcome with a warning line.
- **Provenance tag**: comments above the inputs table, the rollover paragraph, "Which stories are reviewed", the authority table, the outcome rules table, the per-outcome table and the omitted-files paragraph, each naming merge change 17
### Change 18: A planned story that GitHub shows closed
- **Status**: applied
- **Source**: settled rule C-020 and X-002; Variant B (sonnet:analyzer), sections 5 and 7; invariant INV-023
- **Target**: section 5, the paragraph after the authority table (replaced whole)
- **Before**: "When sources disagree the higher rank wins, except ...: a story the new plan holds that GitHub shows closed ... is `conflict`, listed, and its old item is left."
- **After**: "A planned story that GitHub shows closed": GitHub decides (`done`, `cancelled` or `unclear` by rules 6 to 8), the old item may close, part 1 shows the refresh finding at its top and on each task row, the push answer sentence counts those tasks, a closed planned issue neither blocks nor removes a create, a refresh makes the resume refuse with `E-CLK-PLAN-NOT-READY`; the two-links note for `/sc:issue --claim`. The `conflict` outcome is gone.
- **Provenance tag**: `<!-- Source: settled rule C-020 and X-002 of the merge; Variant B (sonnet:analyzer), sections 5 and 7; invariant INV-023; per merge change 18 -->`

### Change 19: Old item actions: per-item reassign by ruling, `keep`, and the parent closed last after its own subtasks are read
- **Status**: applied
- **Source**: Variant B (sonnet:analyzer), sections 5 and 7; Variant C (haiku:backend), section 4; invariants INV-024, INV-028
- **Target**: section 1 layout (`parent-close-comment.md`); section 5 action table (close condition, leave row, new reassign row, parent row) and the "Never done to an old item" paragraph
- **Before**: close condition "rules 1, 3 or 5 to 10"; leave on `unreadable` or `conflict`; parent closed after every live subtask in the listing reads closed; reassign never offered across iterations.
- **After**: close condition "rules 1, 2 or 4 to 12, none `unclear` or `unknown`, not kept"; leave on `unclear`, `unknown` or `keep <clickup id>`; new `reassign` row (exact assignee set, no comment, no status); parent closes only after its own subtasks read by id, with the parent comment template, verified before the status; "Reassigning an old item" paragraph (approver's ruling, only when every open story goes to one person, after `assignees.rem` is recorded and `writes.reassign` is on, stories leave the new task).
- **Provenance tag**: comments above the layout, the action table and the "Never done" paragraph, each naming merge change 19
### Change 20: A mapped item that cannot be found is `missing` or `inaccessible`, never proof of deletion
- **Status**: applied
- **Source**: Variant C (haiku:backend), section 8
- **Target**: section 4 `items[].state` row and the `gone` journal row; section 8 deleted-item row
- **Before**: `gone` state and event; the next preview offered a new create row by itself.
- **After**: `missing` and `inaccessible` states and events; the section 8 row keeps the item as a tombstone, plans no create by itself, and plans a replacement only after `recreate <item key>`, which counts for `missing` and never for `inaccessible`.
- **Provenance tag**: comments above the mapping table, the journal lead-in and the failure table, each naming merge change 20

### Change 21: The worked example uses the merged rules, the dated GitHub reads and the right carry-over counts
- **Status**: applied (two wording adjustments)
- **Source**: Variant B (sonnet:analyzer), section 5 (reads of 10 and 11 December 2026); the plan's `jq` counts
- **Target**: section 5 worked example: last sentence of the lead-in, the table (new column, outcome and comment cells), the "Resulting actions" paragraph
- **Before**: GitHub not read; outcomes `rolled-over-other` (6) and UNVERIFIED for the absent stories; "the other 14 of the 22 carried stories are theirs".
- **After**: a column "GitHub (read 10 or 11 December 2026)"; 733, 465, 603, 376, 552, 618, 313 `rolled-over-reassigned` (10); 825 `done` (6) with the closed-planned-story finding; 446, 702, 333, 540, 555 `done` (6); 699 `cancelled` (7); the new "Resulting actions" paragraph with 14 plus 3 carried stories, 56 other previous stories, 112 `newly-planned`, and the five noted-but-unlisted issues.
- **Note 1**: the plan's visible wording "the read-only reads Variant B's author made ...; this merge did not read GitHub again" is written "read-only reads made on 10 and 11 December 2026 (...); GitHub was not read again for this design" (team lead rule 3).
- **Note 2 (coherence fix)**: the comment cell of 465 was "as above", which pointed at 825's row; once 825's cell became "done (closed on GitHub)" that would have said 465 is done. It now reads "continues with William on `1dfj1yrzvp8`", which is what it meant before.
- **Provenance tag**: `<!-- Source: Variant B (sonnet:analyzer), section 5 (dated GitHub reads of 10 and 11 December 2026) with the carry-over counts checked with jq on 2026-12-11, per merge change 21 -->`
### Change 22: Receipt imports come from the team file and are joined by ClickUp id and issue set, never by name
- **Status**: applied
- **Source**: Base section 4 (match each receipt item, stop on a miss); Variant C (haiku:backend), section 11 (`receipt_imports`, imported once by content hash); Variant B (sonnet:analyzer), section 5 (live read of each id); invariants INV-017, INV-020, INV-027
- **Target**: section 4 import paragraph; section 5 Iteration 3 paragraph (two sentences); section 11 new `receipt_imports` row; section 13 `test_import_receipt.py` row
- **Before**: `--import-receipt` matched items by name templates; `--default-repo` for bare numbers; without it a story was `unreadable`.
- **After**: "Importing receipts made by hand": S0 imports each `receipt_imports` entry once by content SHA-256 under `writer.lock`, reads each id live, joins by ClickUp id and issue set (never by name), `E-CLK-IMPORT-UNMATCHED` on a miss, earlier iterations of either shape become `["legacy", <clickup id>]` items; the Iteration 3 paragraph uses the entry's `default_repo` and says `unknown` without it; config row with the two real receipts; test row rewritten.
- **Provenance tag**: comments above the import paragraph, the Iteration 3 paragraph, the config table and the tests table, each naming merge change 22

### Change 23: Hand-made tasks: reconcile first, related tasks in full, every other task on one line
- **Status**: applied
- **Source**: settled rule C-028; Base section 6 (relation tests); Variant C (haiku:backend), section 6; Variant B (sonnet:analyzer), section 6 (creator shown)
- **Target**: section 6 "How they are found" (replaced) and "How they are listed" (one phrase, one appended sentence)
- **Before**: hand-made decided against the mappings the run read; unrelated tasks only counted.
- **After**: pending creates reconciled first; a task carrying this team's recovery line is an unmapped match; hand-made means in no mapping under `state_root` and no imported receipt; related tasks in full detail with the creator once recorded; every other task on one line under "other tasks in these lists, left alone"; none reduced to a count.
- **Provenance tag**: comments above both paragraphs, naming merge change 23

### Change 24: What the run can see: the writer check, the stated premises and a re-read after each close
- **Status**: applied
- **Source**: settled rule C-045; Variant B (sonnet:analyzer), sections 3 and 11; Variant C (haiku:backend), sections 8 and 11; invariants INV-024, INV-034
- **Target**: section 6 new paragraph at its end; section 5 "How a close is written" (one appended sentence); section 11 new `writer` row; section 8 new row
- **Before**: no writer check; no stated premise about what a listing can see.
- **After**: "What the run can see" (the writer check at S0, the premise text in part 0, the four bounded rules, automations UNVERIFIED); the parent re-read after each close or reassign; `writer` config row; `E-CLK-WRITER` failure row.
- **Provenance tag**: `<!-- Source: settled rule C-045 of the merge; ... per merge change 24 -->` above the new paragraph; an inline comment after the appended sentence; comments above the config and failure tables
### Change 25: Approval codes are computed over a canonical projection that excludes the code
- **Status**: applied
- **Source**: settled rule C-031; invariant INV-009; Variant C (haiku:backend), section 7
- **Target**: section 7 first sentence and a new paragraph; the "A changed file voids an earlier approval" first sentence; section 4 resume sentence; section 2 `approvals.tsv` row
- **Before**: each line bound to "the SHA-256 of one machine file the owner's plain-English file was built from"; `apply` recomputed "the SHA-256 of the file its line binds"; "bound hash".
- **After**: each line bound to a digest of what the owner read, code = first 12 hex; "How a digest is computed" (canonical JSON of kind, run id, machine file, and the SHA-256 of each owner file with its approval-lines block removed; codes only inside the block; full digest stored); `apply` recomputes the projection digest; resume holds "while the projection digests of section 7 are unchanged"; `approvals.tsv` keeps "bound digest (full SHA-256)".
- **Provenance tag**: comments above section 7's first paragraph, the "changed file" paragraph and the files table; an inline comment after the section 4 sentence

### Change 26: Approval lines: `keep`, `confirmed-with`, the ruling kinds, and what the answer sentences say
- **Status**: applied
- **Source**: Variant B (sonnet:analyzer), sections 6 and 7
- **Target**: section 7 approval table ("What the owner reads" of push and rollover, "Optional words" of all three), the rulings paragraph, "Written before and after"
- **Before**: `except a-<nn>` dropped actions; two rulings (`adopt`, `handled`); answer sentences without counts; "a standalone run ends its message with one `DECISION NEEDED:` line".
- **After**: `keep <clickup id>[,...]`; `confirmed-with <person id>` on every row (recorded, never required, grants nothing); seven ruling kinds (`adopt`, `handled`, `decided`, `recreate`, `reassign`, `iteration-key`) with their sections and codes; answer sentences inside the approval-lines block, the push sentence counting tasks that list a closed issue, a hand-made answer sentence; a `--plan-run` start ends at the preview; a person's session ends with `DECISION NEEDED:` and the resume command; `approvals.tsv` records the full digest and `confirmed-with`.
- **Provenance tag**: comments above the approval table, the rulings paragraph and "Written before and after", each naming merge change 26
### Change 27: Failure table: the workspace row removed, list and page-cap facts, the second writer as drift, the duplicate row and the corrected code count
- **Status**: applied
- **Source**: settled rule S-005; Variant C (haiku:backend), section 11; Variant B (sonnet:analyzer), sections 3 and 8; invariants INV-008, INV-014, INV-035; `clickup_claim.py` lines 164 to 166 and 236
- **Target**: section 8 page-cap, drift, missing-token and wrong-list rows; workspace row deleted; new duplicate row; the "Other codes" paragraph
- **Before**: `E-CLK-WORKSPACE-MISMATCH` row; "nested: writes the contract with `outcome: skipped`"; "27 codes in all (14 in the table, 13 here)" (the base actually held 26).
- **After**: the 1900-task ceiling stated; an assignee added by `/sc:issue --claim` is drift and never removed, dependent rows not attempted; a `--plan-run` start writes `worker_status: failed`, `reason: no_token`, `outcome: skipped`; the list row says the preview shows whether the list id equals the previous one; workspace row removed; `E-CLK-DUPLICATE-FOUND` row with "close one of them with a comment ... never delete it"; "31 codes in all (18 in the table: ... ; 13 here)" with the 18 named.
- **Provenance tag**: comments above the failure table and above the "Other codes" paragraph, naming merge change 27

### Change 28: Section 9 rewritten against the current planning design
- **Status**: applied (one closing paragraph reworded so that it does not narrate the merge)
- **Source**: PLAN-DESIGN lines 93, 157, 160, 749 to 758; Variant C (haiku:backend), section 9; Variant B (sonnet:analyzer), section 9; `~/.claude/WORKER-CONTRACT.md` line 34; settled rules C-003, C-006, X-009; invariant INV-005
- **Target**: section 9, everything after "Parameter and default" (kept)
- **Before**: the call `Skill sc:<clickup_skill>-protocol` with a title, `--caller` and `--output-dir`; a nested mode; a key table with `caller` and `contract_path`; "The ClickUp result never makes the planning run `partial`"; a proposed planning paragraph that adds `Skill`, `lib/worker.py` and a sixth prompt kind and calls after `Status: complete`.
- **After**: "Where the call sits" (before `status --final`, intake test); "How the planning skill finds and calls it" (command file, `/sc:<value>`, two arguments); "What the call does" (a `--plan-run` start, never waits, writes or resumes, findings instead of stops, repeated calls share the journal); the WC-4 YAML contract with the closed `waits` list and the outcome table; "What the planning skill does with it" (one escalation, outcome `partial`; "not called" lines); "How the person resumes later"; the read-contract paragraph for a planning revision; a closing paragraph saying no other planning change is needed and why the planning record is not closed first.
- **Note**: the plan's closing paragraph began "This replaces the base's three-part change" and named "V3's proposal". The same facts are written as "No other planning change is needed: `Skill` is already in PLAN-DESIGN (line 93); this skill imports nothing from the planning skill's `lib/worker.py` ...; Closing the planning record before the call is not proposed, because ..." (team lead rule 3).
- **Provenance tag**: `<!-- Source: PLAN-DESIGN lines 93, 157, 160, 749 to 758; Variant C (haiku:backend), section 9 (...); Variant B (sonnet:analyzer), section 9 (...); settled rules C-003, C-006 and X-009 of the merge; invariant INV-005; per merge change 28 -->`

### Change 29: Worker-contract paragraph states why the nested call is not a worker run, and the read-write race is stated
- **Status**: applied
- **Source**: `~/.claude/WORKER-CONTRACT.md` lines 22 and 24; PLAN-DESIGN line 99; Variant C (haiku:backend), section 8; invariant INV-029
- **Target**: section 10 "Worker contract and unattended runs" (replaced) and "The order of reads and writes" (appended)
- **Before**: "On the never-as-worker list; ... The nested call from the planning skill writes nothing outward."
- **After**: the never-as-worker line cited, `E-CLK-NOT-A-PERSON-SESSION`, why the Skill-tool call is not a worker run (WORKER-CONTRACT line 22, PLAN-DESIGN line 99), "A `--plan-run` start, the planning skill's call included, writes nothing outward"; the race between the GET and the write is stated with its mitigations.
- **Provenance tag**: `<!-- Source: ~/.claude/WORKER-CONTRACT.md lines 22 and 24; PLAN-DESIGN line 99; per merge change 29 -->` and an inline comment after the appended sentences
### Change 30: Config: the due time in the team's time zone, the claim script's variables only reported, closed status checked per list
- **Status**: applied
- **Source**: Variant C (haiku:backend), section 11; PLAN-DESIGN line 21; invariants INV-006, INV-007, INV-012, INV-014
- **Target**: section 11 rows `list_id`, `status_closed`, `due_hour_utc` (replaced by `due_local_time`), `people`, `max_pages`; paragraphs "The due date rule", "Environment", "Per run"; the live-lookups sentence
- **Before**: `--list` override; `due_hour_utc` (UTC only); `--due` fallback; `CLICKUP_WORKSPACE_ID` must equal `workspace_id`; per-run flags `--list`, `--due`, `--previous`, `--previous-handoff`, `--default-repo`.
- **After**: `list_id` is the target list; `status_closed` checked per list holding an item to close; `due_local_time` in the team's time zone from `config.lock.json`, nonexistent or doubled local times refused, the UTC example kept; roster check once recorded; the 1900-task ceiling; the end date only from `facts.json` (`E-CLK-NO-DUE-DATE`, no date flag); the claim script's three variables only reported in part 0; per run `--plan-run`, `--iteration`, `--previous`, `--config` covered by the preview digest; live lookups add list statuses and the roster.
- **Provenance tag**: comments above the config table and above "The due date rule", naming merge change 30

### Change 31: Increments: an API-facts increment first, the gates per write kind, the planning call in planning I-3
- **Status**: applied
- **Source**: Variant B (sonnet:analyzer), sections 12 and 14; invariants INV-007, INV-024, INV-031, INV-035, INV-036, INV-038; PLAN-DESIGN line 867
- **Target**: section 12 intro sentence, new row C-0, rows C-1 to C-4, the named-and-not-built list, the last paragraph
- **Before**: C-1 builds "the nested-mode contract" and holds the live read probe as acceptance (4); C-2 adopts "without a second create"; C-3 sends status `PUT` and comment `POST`; C-4 needs planning I-1, the `lib/worker.py` move and a sixth prompt kind; "Until C-4 ships ...".
- **After**: "every ClickUp fact ... is recorded (C-0) before the verb that uses it is built"; C-0 API facts row (probe verb, scratch task with the owner's separate yes, `test_api_facts.py`); C-1 builds the return contract, imports through `receipt_imports`, acceptance (4) limited to fixtures until a real planning run exists; C-2 builds the recovery line, pre-create refusal, `recreate`, writer lock, adopts by recovery line, needs `test_inv001_fresh_state_root.py` and C-0's facts; C-3 adds `decided`, `keep`, `reassign` and the comment-first close; C-4 is the planning skill's I-3 plus the read contract, with the escalation and `partial` acceptance; the Bash-limiting hook named and not built; "Until the planning skill's increment I-3 builds the call ...".
- **Provenance tag**: comments above the increments table and the named-and-not-built paragraph, naming merge changes 14 and 31
### Change 32: Tests follow the merged rules
- **Status**: applied
- **Source**: the changes above; Variant C (haiku:backend), section 13; Variant B (sonnet:analyzer), section 13
- **Target**: section 13 rows of the command, protocol, return-contract, API, parity, no-delete, inputs, rollover, hand-made, approvals, texts, drift and Iteration 4 preview tests; four new rows; the closing sentence
- **Before**: "the 27 codes"; 429 retried on any call; status `PUT` then comment `POST`; rules 1 to 10 with `conflict`; `gone`; the planning skill's protocol test for the one Skill call.
- **After**: removed flags give the usage stop; "the 31 codes" and the no-Read rule; WC-4 fields and the outcome table, the contract written on every `--plan-run` outcome, no write even with an earlier approval; the `GET`-only 429 retry, long `Retry-After`, pacing; comment then status, "commented, not closed"; the intake test cases; rules 1 to 12, union, `newly-planned`, `unclear`, user-id matching, parent read by id, `keep`, `reassign`; every unmapped task listed; projection digest and the approval-lines block; recovery line byte-equal; `missing` and `inaccessible`; new rows `test_api_facts.py`, `test_worker_preflight_parity.py`, `test_state_root.py`, `test_finish.py`; "on the planning side, the read-contract test of section 9".
- **Provenance tag**: comment above the tests table naming merge change 32

### Change 33: Risks and open questions
- **Status**: applied
- **Source**: Variant B (sonnet:analyzer), section 14 (R7, Q8); Variant C (haiku:backend), section 14
- **Target**: section 14 risks 1, 3, 5, 6, 7; new risks 9 and 10; questions Q1 to Q5 (replaced by Q1 to Q4)
- **Before**: risk 1 relied on C-1's live probe; risk 3 "lost with the home folder" with `--import-receipt`; risk 5 "three changes in the planning design"; `--list`; Q1 about three planning changes, Q2 close-or-move, Q4 no-reason closes.
- **After**: risk 1 relies on C-0 and `test_api_facts.py`; risk 3 "lost, copied or not shared" with the pre-create refusal; risk 5 the read contract; risk 6 `list_id` and the previous-list fact; risk 7 parent read by id and re-read; risk 9 the second ClickUp writer; risk 10 time logging after a close (UNVERIFIED); Q1 the read contract, Q2 the recovery line, Q3 the receipt, Q4 the closed status word. The settled questions (old Q2 and Q4) are gone.
- **Provenance tag**: comments above the risks table and the questions list, naming merge change 33

### Change 34: The closing "What I could not verify" list matches the current files and records negative evidence
- **Status**: applied (two visible phrases reworded)
- **Source**: Variant C (haiku:backend), closing list; the plan's listing of `iteration-3/stories/`, `iteration-4/stories/` and the `file` key
- **Target**: the closing list
- **Before**: `date_created` and "how fast a new task appears" among unverified items; a bullet saying the "Wave 13 and the ClickUp skill" subsection is not in PLAN-DESIGN; the agent-body bullet about a sixth prompt kind.
- **After**: seven new unverified ClickUp facts, the two items the design no longer relies on removed; the planning-files bullet names the wave-end, approval-hash and time-zone keys; the subsection bullet deleted; the live-state bullet dates the GitHub reads; the agent-and-guard bullet; a "Negative evidence" bullet.
- **Note**: "Variant B's author's reads ...; this merge did not read GitHub again" is written "reads of 10 and 11 December 2026; they were not repeated for this design", and "failed (Variant C)" is written "failed during design" (team lead rule 3).
- **Provenance tag**: comment above the list naming merge change 34

## Post-Merge Validation

Run on 2026-12-11 against the merged file after the last change, with read-only greps over the visible text (HTML comments stripped) and over the whole file.

### Structural Integrity
- Heading hierarchy: pass. One `#` title, then `##` sections 1 to 14 in order and the closing "What I could not verify"; no `###` level is used, so there is no gap.
- Section ordering: pass. Sections 1 to 14 keep the base order; every inserted block sits inside the section the plan named.
- Document flow: pass after five fixes listed below. No em dash and no en dash anywhere in the file (0 found). Visible text holds no "Variant", "debate", "round 2", "refactor plan", "per the plan", "V1/V2/V3", "the base" in the merge sense, or "R-INV" (the remaining hits are "merged ones" for merged plan tasks, "the base for hand-edit detection", `merged-into`, and the word "invariant"). 93 provenance comments, all HTML.
- Step count: the step table has 10 rows, S0 to S9.

### Internal References
- Error codes: 31 distinct `E-CLK-...` codes are used in the visible text; the failure table holds exactly 18 (`E-CLK-WRITE-FAILED`, `-RATE-LIMITED`, `-AUTH`, `-PAGE-CAP`, `-WRITE-UNKNOWN`, `-READ`, `-DRIFT`, `-NO-TOKEN`, `-LIST`, `-AMBIGUOUS`, `-WORKER-STALLED`, `-NEEDS-PLAN-SKILL`, `-PREVIOUS-MISSING`, `-ITERATION-KEY`, `-STATE-INVALID`, `-UNMAPPED-MATCH`, `-WRITER`, `-DUPLICATE-FOUND`) and the "Other codes" list 13; 18 + 13 = 31, equal to "31 codes in all" and to "the 31 codes" in the protocol test row. Every code used is defined; none is defined and unused.
- Flags: every flag of `/sc:iteration-clickup` used in the text (`--plan-run`, `--iteration`, `--previous`, `--config`, `--resume`, `--refresh`, `--take-over`, `--status`) is in the flag table of section 1. The removed flags (`--import-receipt`, `--default-repo`, `--due`, `--list`, `--caller`, `--output-dir`) now appear only in the command test row that says they give the usage stop. Other `--` words are verb arguments (`ruling approve --message ...`, `ruling add --kind ... --source`, `texts --prepare/--check`, `apply --push/--rollover/--handmade`), other commands' flags (`/sc:issue --claim`, `/sc:iteration-plan --refresh`, `status --final`, `--amend-config`, `/sc:pr-submit --monitor`, `uv run --no-project`) or refused `gh` flags (`--method`, `--input`), and `--unattended`, which is stated as absent.
- Files: every file the text names that this skill writes is in the section 2 tree and files table (`writer.lock`, `iterations.jsonl`, `rulings.tsv`, `journal.jsonl`, `mapping.json`, the run files, `<planning run dir>/clickup/return-contract.yaml`); `parent-close-comment.md` is in the section 1 layout; `data/api-surface.json` in the layout. `refs/return-contract.md` and `refs/files.md` named in the planning paragraph are the planning skill's files.
- Tests: every test file named in the text is in the section 13 table (including the new `test_inv001_fresh_state_root.py`, `test_api_facts.py`, `test_worker_preflight_parity.py`, `test_state_root.py`, `test_finish.py`), except the repository and PLAN-DESIGN tests named as such (`test_worker_contract.py`, `test_how_we_work_routing_table.py`, `test_routing_refresh.py`, `test_gh.py`).
- Section and rule references: "rule 8" (unclear), "rules 6 to 8", "rules 1 and 2", "the reconcile, step 5", "section 12, C-0", Q1 to Q4 all resolve. Resolved: all checked; broken: 0 after the fixes below.
- UNVERIFIED marks: every base mark the plan keeps is present (base lines 69, 203, 256, 260, 287, 291, 314, 322, 324, 362, 446, 461, 474 (move), 511, 517, 530 and the date-key mark, now in the inputs row). Marks removed are the ones the plan's changes remove (the `date_created` window and 60-second wait, change 15; the absent-story outcomes, replaced by dated reads, change 21; the hidden marker, change 14; C-1's live probe, moved to C-0, change 31).

### Contradiction Re-Scan
- Numbers that must agree: approval lines are three everywhere ("Three separate lines", "exactly one of the three lines", "the three codes", codes `{push, rollover, handmade}`); steps S0 to S9 (10 rows); 31 codes in both places; one driver script `iterclick.py`; Iteration 4 is 5 features, 12 tasks and 17 preview items in C-1 and in `test_preview_iteration4.py`; the Iteration 3 ids are `1dfj1yrxh1d` (parent), `1dfj1yrxh1e` (Leandro), `1dfj1yrxh1f` (William) everywhere; the worked example's counts add up (58 + 15 = 73 previous stories, 17 in Iteration 4, 56 others; 129 - 17 = 112 `newly-planned`; 22 noted = 14 + 3 + 5).
- Rejected rules: no per-run-only lock (the team `writer.lock` is stated wherever writes happen); no default state root under the home folder (`state_root` required, no default; `~/.local/state` absent); no circular code recipe (the projection excludes the approval-lines block; no "SHA-256 of the file its line binds" remains); no status-first close (every close, the C-3 acceptance and `test_no_delete_no_time.py` say comment first, status after); no "record not `Status: complete`" refusal; no nested or standalone mode; no `gone`, `unreadable`, `conflict`, `rolled-over-same/other`, `handled-otherwise`, `no-old-item` or `due_hour_utc`.
- Fixes made in the merged copy during validation (none is a plan change; each removes a leftover that would contradict a planned rule or the team lead's wording rule):
  1. Section 1 layers paragraph: "the maintainability core of this variant" became "of this design" (visible merge wording).
  2. Section 2 inputs table, Live ClickUp row: "every task of the target list and of each list a read mapping names" became the search scope (the target list and every list a mapping under `state_root` names) plus the direct read of mapped ids, so it agrees with S1, the reconcile and section 1.
  3. Section 2 files table: `preview.json` and `changes.json` "its SHA-256 binds the ... approval" became "it is part of the ... approval's digest (section 7)"; `rollover.json` "one row per previous story" became "one row per story of both plans"; `config.lock.json` "covered by the preview hash" became "covered by the preview digest" (also in the section 11 intro), so they agree with the projection rule and the union rule.
  4. Section 4 journal table, `adopted`/`imported` row: `--import-receipt` became "a receipt import from `receipt_imports` (below)" (a removed flag no change owned).
  5. Section 8 missing-token row: "standalone: stops before any read; a `--plan-run` start writes" became "stops before any read; a `--plan-run` start also writes" (no modes remain). Section 14 risk 1: "`date_created`" became "a task's creator field" (the design no longer relies on `date_created`, as change 34 says).
- New contradictions introduced: 0 after the fixes above.

## Summary
- Total changes planned: 34
- Applied in full: 28 (changes 2 to 7, 9 to 14, 16 to 20, 22 to 27, 29 to 33)
- Applied with visible wording adjusted to keep merge narration out of the text, same facts: 6 (change 1 partly: no ", merged" in the title and the merge record moved into a head comment; changes 8, 15, 21, 28 and 34: a variant, amendment or "this merge" citation moved into the provenance comment or reworded). Change 21 also fixes the 465 "as above" cell so it does not point at 825's new "done" cell.
- Failed: 0
- Skipped: 0
- Post-merge validation: PASS (after the five fix groups listed above)
- R-INV-001 is present: part 1 in section 2 (required shared `state_root`, `E-CLK-CONFIG-INVALID`, `E-CLK-STATE-INVALID`), part 2 in section 4 ("Before any create", `E-CLK-UNMAPPED-MATCH`) and in S2 and S6, part 3 in section 13 (`test_inv001_fresh_state_root.py`) and in C-2's acceptance.
- Nothing was pushed, committed or sent to ClickUp; the three variants and the plan were not edited.
