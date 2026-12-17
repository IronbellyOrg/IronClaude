Status: complete

# Merge Log, Part 3 (base sections 10 to 13, V1 lines 425 to 680)

- Base: `variant-1-opus-architect.md` lines 425 to 680, copied verbatim into `merge/part-3.md` before any edit.
- Plan: `refactor-plan.md` (82 changes). This part applies Changes 44 to 53 (primary targets in sections 10 to 13) and every "Also touches", "Test" or consistency-rule part of other changes that lands in sections 10 to 13, in plan order.
- Variants read for quoted text: `variant-2-sonnet-analyzer.md` lines 290 to 559 (sections 10 to 13), `variant-3-haiku-backend.md` lines 270 to 329 (section 12).
- Method: every sub-section block was rewritten once with the Edit tool, composing all change parts that land in it in plan order (a later change's text wins over an earlier one where both touch the same words). Rows below are grouped by section as they were applied; within each section they follow plan order.
- Quoting: where a plan "Text" block wraps quoted words in single quotes inside its own double quotes, the merged text uses double quotes, as the base does. No other wording of a Text block was changed except sub-section numbers (Change 3, reading key of the plan).
- Provenance for text that comes from the invariant probe or the shared assumptions (no variant) uses the tag form worker 1 uses: `Base (original, modified) - new sub-section per Change #n (invariant probe ...)`.

## Change log

| Change # | Part | Status (applied/adjusted/skipped) | Where in part-3 (section and sub-section) | Provenance tag | Note |
|---|---|---|---|---|---|
| 3 | numbering of section 10 | applied | 10.1 to 10.7, with 10.4a | Base (original, modified) - numbered heading per Change #3 | bold labels became H3 headings exactly as rule 1 lists them; the base label citations "(SB open question 9)" and "(M11)" moved into the first sentence of 10.4 and 10.5 ("Answers ...") so no citation is lost; the run folder path of the old label moved into the first sentence of 10.1 |
| 26 | 10.1 first snapshot row adds `snapshot/current` | applied | 10.1 | Base (original, modified) | Holds cell names it "the one-line pointer to the current complete snapshot" |
| 27 | 10.1 row `receipts/` | applied | 10.1 | Base (original, modified) | plan text word for word |
| 28 | 10.1 row `backup/before-<verb>-<n>/` | applied | 10.1 | Base (original, modified) | plan text word for word |
| 29 | 10.1 `apply-journal.tsv` with writer `apply` | applied | 10.1 | Base (original, modified) | in the `apply` row together with Change 56's split |
| 29 | 10.2 journal named in the proof files | adjusted | 10.2 | Base (original, modified) | not named by the plan for 10.2; "Proof is three files" became "four files" adding `apply-journal.tsv`, so 10.2 agrees with 7.8 and rule 14 |
| 30 | 10.2 Board writes name the six kinds | applied | 10.2 | Base (original, modified) | the five base phrases kept as glosses of the six kind names; `assignee-remove` gloss follows Changes 23 and 60 (exact rows, reasons `reassign` and `left`, rule 14) instead of "a leaving person's assignee" |
| 36 | 10.1 `plan/` drops `map.md`; `PLAN.md` row with writer `build map` | applied | 10.1 | Base (original, modified) | |
| 37 | 10.2 `restricted-writes.md` description | applied | 10.2 | Base (original, modified); Variant 3 (haiku:backend), Section 10 | plan text word for word |
| 41 | 10.2 "the approver's words" in the `apply-log.md` header | adjusted | 10.2 | Base (original, modified) | became "the approver's approval line", the term of 9.6 and of the `apply` row of Change 56 |
| 44 | 10.3 published list replaced | applied | 10.3 | Base (original, modified); Variant 2 (sonnet:analyzer), Section 10.2 | plan text word for word; `RECORD.md` and the published `map.json` are gone |
| 45 | 10.4 steps 1 to 3 replaced by steps 1 to 4 | applied | 10.4 | Variant 2 (sonnet:analyzer), Section 10.3 | plan text word for word, nested single quotes made double |
| 45 | 10.4 lead sentence "makes the rebuild keep it" | adjusted | 10.4 | Base (original, modified) | the plan's "Changes NOT Being Made" table lists V1 lines 451 to 455 as replaced; only the last clause of line 451 contradicted the fence, so it now reads with the words of Change 45's Q9 text (tail kept, an edit inside the fence stops the rebuild until it becomes a ruling or is overwritten on purpose); the evidence sentences of line 451 are kept |
| 45 | 10.1 row `handoff/`; `handoff.prev/` dropped | applied | 10.1 | Base (original, modified) | |
| 46 | 10.5 addendum sentence appended | applied | 10.5 | Base (original, modified); Variant 3 (haiku:backend), Section 7 `move` | plan text word for word |
| 54 | 10.1 live rows (`live/<stamp>.tsv` and `.md`, `live/plan-facts.tsv`) | adjusted | 10.1 | Base (original, modified) | not in the worker 3 overview row; applied because rule 13 makes 10.1 the single list and names both files |
| 55 | 10.1 `rulings.tsv` row and new `approvals.tsv` row | applied | 10.1 | Base (original, modified) | plan text word for word |
| 55 | plan hash file list in 10.1 | adjusted | 10.1, paragraph after the table | Base (original, modified) | rule 17 requires the file list of Change 55 word for word in 9.6 and 10.1; added as one paragraph after the table, the list copied word for word, with "`approvals.tsv` is outside it" from the same change |
| 56 | 10.1 `apply-plan.tsv` writer `plan-writes`; `apply-dry.md`, `apply-journal.tsv`, `apply-log.md`, `restricted-writes.md` writer `apply` | applied | 10.1 | Base (original, modified) | the base row was split in two |
| 57 | 10.1 `qa/` row adds `qa/counts.tsv` | applied | 10.1 | Base (original, modified) | Holds cell adds the per-id review count (section 9.3) |
| 61 | new 10.4a | applied | 10.4a | Base (original, modified) - new sub-section 10.4a per Change #61 | plan text word for word, inserted after the steps of 10.4 |
| 62 | 10.1 `plan/theme-additions/<stamp>.md` | adjusted | 10.1 | Base (original, modified) | not in the worker 3 overview row; listed because rule 13 names it in the `plan/` list |
| 63 | 10.1 row `workers.tsv` | applied | 10.1 | Base (original, modified) | Holds cell taken from Change 63's 7.2 text (stub, worker id, session id; stubs marked abandoned) |
| 66 | 10.1 run folder name `<run_root>/<slug(iteration title)>-<yyyymmdd-hhmm>/` | adjusted | 10.1 | Base (original, modified) | Change 66 targets the `intake` row; the same name appears in 10.1, so it is written the same way here |
| 72 | 10.1 `cards/closed.tsv` | applied | 10.1 | Base (original, modified) | writer `pull` named in the row |
| rule 13 | 10.1 is the single run-folder list | applied | 10.1 | Base (original, modified) | one sentence names the table as the single list with one writer verb per file; every file of rule 13 is in the table and none of its "Gone" files is |
| 3 | numbering of section 11 | applied | 11.1, 11.2 | Base (original, modified) - numbered heading per Change #3 | the bold labels "The 34 Iteration 4 changes the protocol lacks" and "The 13 contradictions between the sources" became the rule 1 headings; every "Where" cell now names the merged sub-section (rule 1) |
| 14 | 11.1 M30 "sections 4 (no names in the config)" | adjusted | 11.1 M30 | Base (original, modified) | not named by the plan; "no names in the config" contradicts Change 14 and rule 19, so the cell names 4.1 and 4.6 (identity file, then the config `branches` map, never the live default), 4.7, 7.4 and Q8 |
| 14 | 11.1 M1 `intake` reads each default branch | adjusted | 11.1 M1 | Base (original, modified) | reworded to "records each default branch as a fact; roles resolve by section 4.6" so M1 does not read as the default branch resolving a role (rule 19) |
| 22 | 11.1 M26 verdict and cell | applied | 11.1 M26 | Base (original, modified); Variant 2 (sonnet:analyzer), Section 11.1 M26 | verdict "non-goal"; cell word for word |
| 22 | 11.2 contradiction 5 | applied | 11.2 row 5 | Base (original, modified) | "whose projection may be shown as labelled information only" became "and this skill shows no projection" |
| 24 | 11.2 contradiction 2 | applied | 11.2 row 2 | Base (original, modified); Variant 2 (sonnet:analyzer), Section 11.2 C2 | Settled as cell word for word |
| 33 | 11.1 "`check map` checks" become MAP ids | applied | 11.1 M4 (MAP-13), M7 (MAP-9 and MAP-10), M13 (MAP-6 and MAP-7), M25 (MAP-18 to MAP-20) | Base (original, modified) | rule 5 |
| 36 | 11.1 M5 adds `PLAN.md` | applied | 11.1 M5 | Base (original, modified) | "section 8.2 (`PLAN.md` section 3)" appended inside the sections list |
| 40 | 11.1 M20 | applied | 11.1 M20 | Base (original, modified) | Verdict cell takes the plan's text; Where cell keeps the base list with 8.2 numbering |
| 41 | 11.2 contradiction 12 | applied | 11.2 row 12 | Base (original, modified); Variant 2 (sonnet:analyzer), Section 11.2 C12 | Settled as word for word; Where adds 9.6, where the approval line grammar lives (rule 17) |
| 42 | 11.1 M19 | applied | 11.1 M19 | Base (original, modified) | plan text with "section 9" narrowed to "sections 9.3 to 9.5a" (sub-section numbers per the plan's reading key) |
| 45 | 11.1 M29 | applied | 11.1 M29 | Base (original, modified) | plan text word for word |
| 47 | lead tally after the reading rule | applied | section 11 opening | Base (original, modified); Variant 2 (sonnet:analyzer), Section 11 lead | plan text word for word |
| 47 | M23 appended sentence | applied | 11.1 M23 | Base (original, modified); Variant 2 (sonnet:analyzer), Section 11.1 M23 | plan text word for word; "section 3" became "section 3.4" (Dropped table) |
| 47 | tally check | applied | 11.1 | n/a | counted after the edit: 31 rows "designed in" (M20 starts "designed in, as a record"), 3 rows "non-goal" (M23, M26, M28); 13 contradiction rows |
| 62 | 11.1 M22 names `prepare place` | adjusted | 11.1 M22 | Base (original, modified) | not named by the plan; the refresh of M22 now places new issues into themes through `prepare place` (Change 62), so the verb is listed |
| 67 | 11.1 M32 count rule | adjusted | 11.1 M32 | Base (original, modified) | not named by the plan; "minus the listed skips" added so M32 states the count rule of Change 67 |
| 76 | 11.2 contradiction 3 append | applied | 11.2 row 3 | Base (original, modified) | appended after Change 82's replacement text (Change 82 replaces the base cell; Change 76's sentence is kept at its end) |
| 82 | 11.2 contradiction 3 Settled as | applied | 11.2 row 3 | Base (original, modified) | plan text word for word; Where "section 7 (Workers)" became "section 7.10 (Workers)" |
| 3 | numbering of section 12 | applied | 12.1 to 12.5 | Base (original, modified) - numbered heading per Change #3 | the parenthetical of the old "Registration checklist" label became the first sentence of 12.5; "section 1" became "section 1.1" (usage stops, waits) and "section 4" became "section 4.4" (`check_no_literals`) |
| 4 | 12.1 `test_iteration_plan_protocol.py` wait clause | applied | 12.1 | Base (original, modified) | "section 1" narrowed to "section 1.1", where the Waits row is |
| 6 | 12.1 `test_keys.py` | applied | 12.1 | Base (original, modified) | |
| 9 | 12.1 `test_checks_cards_buckets_links.py` `no-pairs` case | applied | 12.1 | Base (original, modified) | |
| 10 | 12.1 `test_gh.py` owner case | applied | 12.1 | Base (original, modified) | replaces the `allowed_owners` case |
| 10 | 12.3 `E-ITER-REPO-REFUSED` When cell | applied | 12.3 | Base (original, modified) | |
| 11 | 12.1 `test_assign.py` "push and capability filters" | applied | 12.1 | Base (original, modified) | became "write access and capability filters" ("every other push wording") |
| 12 | 12.1 `test_config.py` writer case; 12.3 `E-ITER-WRITER` row | applied | 12.1, 12.3 | Base (original, modified); Variant 2 (sonnet:analyzer), Section 12.3 | |
| 13 | 12.1 `test_assign.py` exclude tags and ceiling 0 | applied | 12.1 | Base (original, modified) | |
| 14 | 12.1 `test_branches.py` | applied | 12.1 | Base (original, modified) | plan text replaces the chain; the base's "an unresolved role exits 5; no branch name in the module" kept |
| 14 | 12.3 `E-ITER-BRANCH-UNRESOLVED` renamed `E-ITER-ROLE-UNRESOLVED` | applied | 12.3 | Base (original, modified) | |
| 14 | 12.3 `E-ITER-ROLE-UNRESOLVED` When and Effect | adjusted | 12.3 | Base (original, modified) | When names the config `branches` entry and "the live default branch never resolves it (section 4.6)" (rule 19); Effect "wait (G1)" became "wait (the branch-role wait, G1)" (rule 7) |
| 15 | 12.1 `test_config.py` shipped example | applied | 12.1 | Base (original, modified) | the file name `templates/team.example.json` written in front of the plan's words |
| 18 | 12.1 `test_checks_cards_buckets_links.py` evidence and `completion` | applied | 12.1 | Base (original, modified) | |
| 20 | 12.1 `test_select.py` `no-writer` | applied | 12.1 | Base (original, modified) | |
| 20 | 12.3 `E-ITER-NO-OWNER` row | applied | 12.3 | Base (original, modified) | When and Effect from Change 49's changed rows |
| 20 | 12.1 `test_assign.py` `E-ITER-NO-OWNER` | adjusted | 12.1 | Base (original, modified) | "when an input changed after `select`" added so the case matches the narrowed code |
| 21 | 12.1 `test_checks_cards_buckets_links.py` `answered` case | applied | 12.1 | Base (original, modified) | |
| 23 | 12.1 `test_assign.py` leaving person; `test_apply.py` removal rows | applied | 12.1 | Base (original, modified) | the `test_apply.py` text is merged with Change 60's case without repeating "`assignee-keep` drops one row" |
| 24 | 12.1 `test_checks_cards_buckets_links.py` title words | applied | 12.1 | Base (original, modified) | |
| 25 | 12.1 `test_state.py` lock | applied | 12.1 | Base (original, modified) | |
| 26 | 12.1 `test_pull_and_refresh.py` `snapshot/current` | applied | 12.1 | Base (original, modified) | |
| 27 | 12.1 `test_state.py` receipts | applied | 12.1 | Base (original, modified) | |
| 28 | 12.1 `--rebuild` case | applied | 12.1 `test_state.py` | Base (original, modified) | the plan allows either file; `test_state.py` chosen |
| 29 | 12.1 `test_apply.py` journal cases | applied | 12.1 | Base (original, modified) | |
| 29 | 12.3 `E-ITER-WRITE-DRIFT` | applied | 12.3 | Base (original, modified) | |
| 31 | 12.1 `test_rulings.py` `before` and `review-extra` | applied | 12.1 | Base (original, modified) | |
| 32 | 12.1 `test_state.py` TSV column count | applied | 12.1 | Base (original, modified) | |
| 33 | 12.1 `test_map.py` MAP ids; `test_handoffs.py` HND ids | applied | 12.1 | Base (original, modified) | |
| 35 | 12.1 `test_iteration_plan_protocol.py` template classes | applied | 12.1 | Base (original, modified) | |
| 35 | 12.5 item 2 three template folders | applied | 12.5 | Base (original, modified) | |
| 40 | Q11 Recommendation recorded models | adjusted | 13 Q11 | Base (original, modified) | the base sentence named only the session's model; it now names the models Change 40 puts in `record.md` and on the brief's first line, using that change's words |
| 40 | Q11 departure sentence | applied | 13 Q11 | Variant 2 (sonnet:analyzer), Section 13 item 11 | plan text word for word |
| 41 | 12.1 `test_rulings.py` approval line refusals | applied | 12.1 | Base (original, modified) | |
| 42 | 12.1 cap cases | applied | 12.1 `test_review_cap.py` | Base (original, modified) | the plan allows either file; the new `test_review_cap.py` row of Change 48 holds them |
| 44 | Q1 Recommendation `RECORD.md` clause deleted | applied | 13 Q1 | Base (original, modified) | |
| 45 | 12.1 `test_handoffs.py` fence cases | applied | 12.1 | Base (original, modified) | |
| 45 | Q9 Recommendation | applied | 13 Q9 | Base (original, modified); Variant 2 (sonnet:analyzer), Section 13 item 9 | plan text word for word; "Section 10:" became "Sections 10.3 and 10.4:" |
| 48 | 12.1 third column "Paired negative" for every row | adjusted | 12.1 | Variant 2 (sonnet:analyzer), Section 12.1 | rows with a B counterpart take B's negative (command, protocol, return contract with "ninth" made "tenth", config, gh, rulings, checks, map, apply, replay, import); the other rows (keys, state, branches, pull and refresh, ongoing and live, select, assign, handoffs, render and status) carry a negative that breaks one thing the row itself pins, because B has no matching row |
| 48 | 12.1 rows `test_replay_fixture.py`, `test_shared_code_import.py`, `test_review_cap.py`, `test_live_smoke.py` | applied | 12.1 | Variant 2 (sonnet:analyzer), Section 12.1; Variant 3 (haiku:backend), Section 12 | plan text word for word, appended after the base rows |
| 48 | 12.1 `test_apply.py` interruption cases of V3 | adjusted | 12.1 | Variant 3 (haiku:backend), Section 12 | "the journal cut after each mutation boundary resumes safely" repeats Change 29's "a journal cut after each call resumes safely (V3 line 290)", so it is written once; "a timeout after a successful add" and "an assignee removal keeps other assignees" added |
| 48 | new 12.2 defect class table | applied | 12.2 | Variant 2 (sonnet:analyzer), Section 12.2 | plan text as a four-column table; one lead sentence from V2 line 416 |
| 49 | 12.3 Wave column, rename, 13 new rows, changed rows | applied | 12.3 | Base (original, modified); Variant 2 (sonnet:analyzer), Section 12.3 | new and changed rows word for word; rows ordered as consistency rule 4 lists the codes |
| 49 | 12.3 Wave values of the 22 base rows | adjusted | 12.3 | Base (original, modified) | the plan gives waves only for new rows; base row waves are taken from the wave and verb rows that raise each code (V1 lines 271, 284, 305, 306, 311, 313, 318, 319, 321, 324, 326, 358): `before 0` for usage, worker refusal and `--resume`/`--status`; `any` for the lock and GitHub reads |
| 49 | 12.1 `test_iteration_plan_protocol.py` two-way code check | applied | 12.1 | Base (original, modified) | |
| 49 | 12.3 `E-ITER-REVIEW-CAP` Wave and Effect | adjusted | 12.3 | Base (original, modified) | Wave lists 4, 9, R and the refusals at 10 to 12 of section 9.5a (Change 58); Effect names the review-cap wait of section 9.5 (rule 7) |
| 49 | 12.3 `E-ITER-APPROVAL-STALE` When | adjusted | 12.3 | Base (original, modified) | adds the stale plan code of the approval line (Change 41's `ruling approve` checks) |
| 50 | 12.4 YAML and paragraph | applied | 12.4 | Variant 2 (sonnet:analyzer), Section 12.4; Variant 3 (haiku:backend), Section 12 | plan text word for word; the base's run B example sentence was part of the replaced paragraph and is gone |
| 50 | 12.1 `test_iteration_plan_return_contract.py` nine keys | applied | 12.1 | Base (original, modified) | |
| 51 | 12.5 item 4 routing row wording | applied | 12.5 | Base (original, modified) | plan text, nested single quotes made double |
| 51 | 12.5 item 9 developer guide file | applied | 12.5 | Variant 2 (sonnet:analyzer), Section 12.5 | |
| 51 | 12.5 items 12 to 15 | applied | 12.5 | Variant 2 (sonnet:analyzer), Section 12.5 | |
| 52 | 12.1 ref cap clause | applied | 12.1 | Base (original, modified) | |
| 52 | Q12 ref sentences appended | applied | 13 Q12 | Variant 2 (sonnet:analyzer), Section 13 item 12 | |
| 53 | closing decisions list | applied | 13, last sub-section | Variant 2 (sonnet:analyzer), Section 13 closing list | the bold run-in label became the rule 1 heading `### Decisions that belong to the person`; "In order of consequence:" opens the list |
| 54 | 12.1 `test_ongoing_live.py` `updatedAt` case | applied | 12.1 | Base (original, modified) | |
| 55 | 12.1 `test_rulings.py` approval outside the hash | applied | 12.1 | Base (original, modified) | |
| 56 | 12.1 protocol test wave 10 order; `test_apply.py` byte-identical plan | applied | 12.1 | Base (original, modified) | |
| 57 | 12.1 `test_review_cap.py` counts | applied | 12.1 | Base (original, modified) | |
| 58 | 12.1 `test_review_cap.py` acceptance | applied | 12.1 | Base (original, modified) | |
| 59 | 12.1 `test_branches.py` no map entry | applied | 12.1 | Base (original, modified) | |
| 60 | 12.1 `test_assign.py` and `test_apply.py` | applied | 12.1 | Base (original, modified) | see Change 23 row for the merged `test_apply.py` wording |
| 61 | 12.1 `test_handoffs.py` transport cases | applied | 12.1 | Base (original, modified) | |
| 62 | 12.1 `test_pull_and_refresh.py` placement | applied | 12.1 | Base (original, modified) | |
| 63 | 12.1 `test_state.py` take-over; 12.3 `E-ITER-RUN-LOCKED` | applied | 12.1, 12.3 | Base (original, modified) | |
| 63, 64 | 12.3 (usage) row adds `--take-over` or `--amend-config` without `--resume`; Q1 names both flags | adjusted | 12.3, 13 Q1 | Base (original, modified) | not named for this range; added so the usage row and Q1 match the usage stops of section 1.1 (Changes 63 and 64) and the C-002 row of "Changes NOT Being Made" |
| 64 | 12.1 `test_state.py` amend | applied | 12.1 | Base (original, modified) | |
| 65 | 12.1 `test_assign.py` unknown access | applied | 12.1 | Base (original, modified) | |
| 66 | 12.1 `test_state.py` slug | applied | 12.1 | Base (original, modified) | |
| 67 | 12.1 `test_apply.py` count; 12.3 `E-ITER-WRITE-FAILED` | applied | 12.1, 12.3 | Base (original, modified) | |
| 68 | 12.1 theme size cases | applied | 12.1 | Base (original, modified) | |
| 68 | 12.3 `E-ITER-THEME-TOO-LARGE` | applied | 12.3 | Base (original, modified) | |
| 69 | 12.4 `complete` definition; 12.1 `test_select.py` empty plan | applied | 12.4, 12.1 | Base (original, modified) | 12.4 carries it through Change 50's text |
| 70 | 12.1 `test_config.py` and `test_ongoing_live.py`; 12.3 `E-ITER-REPO-RENAMED` | applied | 12.1, 12.3 | Base (original, modified) | |
| 71 | 12.1 `test_apply.py` assignee set | applied | 12.1 | Base (original, modified) | |
| 72 | 12.1 `test_pull_and_refresh.py` closed list; protocol test `cards/` files | applied | 12.1 | Base (original, modified) | |
| 73 | 12.1 `test_map.py` cross-owner lane | applied | 12.1 | Base (original, modified) | "lanes from the topological order" became "lanes per owner from the topological order" (adjusted wording, Change 73) |
| 74 | 12.1 `test_apply.py` blocked-by removal | applied | 12.1 | Base (original, modified) | |
| 75 | 12.3 opening sentence | applied | 12.3 | Base (original, modified) | |
| 75 | 12.1 protocol test router cases | applied | 12.1 | Base (original, modified) | merged into the existing "`SKILL.md` at most 127 lines" clause |
| 75 | Q12 Overview estimate and Recommendation sentence | adjusted | 13 Q12 | Base (original, modified) | the plan gives one Text for two targets; the Overview's estimate sentence is removed and the Text replaces the Recommendation's over-budget sentence, because it states the decision and names the removed estimate as no longer holding |
| 76 | 12.1 `test_state.py` deadline; 12.3 `E-ITER-WORKER-STALLED` | applied | 12.1, 12.3 | Base (original, modified) | the plan allows `test_state.py` or a `test_quiet.py`; `test_state.py` chosen |
| 77 | 12.1 `test_ongoing_live.py` branch match | applied | 12.1 | Base (original, modified) | |
| 78 | 12.1 `test_apply.py` Project write | applied | 12.1 | Base (original, modified) | |
| 79 | 12.1 `test_map.py` unset Priority; issue-fields endpoint | applied | 12.1 | Base (original, modified) | the endpoint case is in `test_ongoing_live.py` (the plan allows it or `test_config.py`; `lib/config.py` runs no command, so `test_config.py` cannot hold a live read) |
| 80 | 12.1 `test_branches.py` identity file read | applied | 12.1 | Base (original, modified) | |
| 81 | 12.1 opening paragraph fixtures; protocol test provenance note | applied | 12.1 | Base (original, modified) | |
| 82 | 12.1 `test_state.py` quiet exit codes | applied | 12.1 | Base (original, modified) | |
| rule 4 | 12.3 lists exactly the 35 codes | applied | 12.3 | Base (original, modified) | see validation |
| rule 12 | 12.5 item 2 data files | adjusted | 12.5 | Base (original, modified) | `data/` lists the four JSON files and `witnesses/` of rule 12 |
| 3 | numbering of section 13 | applied | 13 Q1 to Q12, decisions | Base (original, modified) - numbered heading per Change #3 | bold question labels became `### Q<n>. <title>`; cross references narrowed to sub-sections (Q1 1.1 and 10.1, Q2 5.1 and 5.4, Q3 4.2 and 6.8, Q4 5.2, 7.5, 7.6 and 3.4, Q5 3.3, Q6 7.10, Q7 11.1, Q10 11.2) |
| 9 | Q5 Recommendation | applied | 13 Q5 | Base (original, modified); Variant 2 (sonnet:analyzer), Section 13 item 5 | |
| 11 | Q3 Overview `push` | applied | 13 Q3 | Base (original, modified) | became `access` |
| 14 | Q8 Research and Recommendation | applied | 13 Q8 | Base (original, modified) | both replacements word for word; the citation "(dG 2.4)" of the replaced Research clause is kept after "in the rest" so the run B fact keeps its source |
| 14 | Q8 "No branch name in the config or the skill" | adjusted | 13 Q8 | Base (original, modified) | contradicts the config `branches` map; now "No branch name in the skill; branch names appear only in the external config, in identity files and in generated files (section 4.4)", Change 14's section 4.4 text |
| 21 | Q4 already-answered check | adjusted | 13 Q4 | Base (original, modified); Variant 2 (sonnet:analyzer), Section 13 item 4 | not named by the plan for Q4; one sentence names run A's check that Change 21 keeps, so the recommendation matches the merge |
| 22 | Q3 projection sentence deleted | applied | 13 Q3 | Base (original, modified) | the ask-once to Clay kept |
| 22, 53 | Q3 non-goal sentence | adjusted | 13 Q3 | Base (original, modified) | item 5 of the decisions list points to Q3 for the informational projection; one sentence states it is a non-goal of this version (section 6.8) and the person's decision |
| 24 | Q10 Recommendation | applied | 13 Q10 | Base (original, modified); Variant 2 (sonnet:analyzer), Section 13 item 10 | |
| 30 | Q7 Recommendation append | applied | 13 Q7 | Base (original, modified); Variant 2 (sonnet:analyzer), Section 4 `writes` | plan text word for word |
| 30 | Q7 write list | adjusted | 13 Q7 | Base (original, modified) | the base list (five writes, "the leaving person's assignee removal", "never `partial` or `conditional`") became the six kinds of section 7.8 with exact removal rows and "never `partial`, `conditional` or `completion`" (rule 14, Changes 23, 30, 60, 74) |
| 62 | Q6 merge prompt modes | adjusted | 13 Q6 | Base (original, modified) | "merge" became "merge with modes `merge` and `place`" (rule 21) |

## Validation (run on the finished `part-3.md`)

| Check | Result |
|---|---|
| Heading hierarchy | PASS. `## 10.` to `## 13.` in order; sub-sections exactly as rule 1 lists them: 10.1, 10.2, 10.3, 10.4, 10.4a, 10.5, 10.6, 10.7; 11.1, 11.2; 12.1, 12.2, 12.3, 12.4, 12.5; `### Q1.` to `### Q12.`, then `### Decisions that belong to the person`. No other heading. |
| Leftover removed names | PASS. Grep for `allowed_owners`, `push`, `allow_dependencies`, `allow_shared_scope`, `handoff.prev`, `archive-closed`, `map.md`, `RECORD.md`, `E-ITER-BRANCH-UNRESOLVED`, `QA-OPEN-BLOCKING`, `PLAN-CHANGED`, `READBACK-MISMATCH`, `E-ITER-LOCK`, "`check map` check", "checks 18 to 20", "Notes added after publication", `America/Chicago`, `Central`, "threshold of 6", "scored pair", "live default branch for": no hit in the text. Two hits are inside provenance comments that name what a change removed (`RECORD.md`, `push`); one hit is the intended test case "`review-extra` is an unknown kind" (Change 31). |
| Internal section references | PASS. Every internal reference names a section or sub-section of rule 1 (1.1, 2.1, 2.2, 3.1, 3.3, 3.4, 4.1, 4.2, 4.4, 4.6, 4.7, 5.1 to 5.6, 6.1, 6.6 to 6.9, 7.2, 7.4 to 7.10, 8.2, 8.3, 8.5, 9.2, 9.3, 9.5, 9.5a, 9.6, 10.1 to 10.7 with 10.4a, 11.1, 11.2, 12.1). Bare whole-section references left are "section 1" (the command, 12.5 item 1), "section 4" (the unnumbered amend paragraph, Q1), "end of section 13" (decisions list) and "sections 5 to 10"; all resolve. Other bare numbers are citations of other files (PR, P, IC, ID, dH, sources list, `PLAN.md` section 3). |
| Em or en dash | PASS. None in `part-3.md`. |
| Comment lines and tables | PASS. No provenance comment sits on a line next to a table row; every tag follows a blank line after the block it labels. |
| 12.3 error codes | PASS. 35 distinct `E-ITER-` codes in the table, each once, equal to the list of rule 4 (sorted diff empty). The `(usage)` row is kept from the base and carries no code. |
| 10.1 single run-folder list | PASS. Every file of rule 13 is in the table (with `snapshot/current`, `receipts/`, `workers.tsv`, `PLAN.md`, `live/plan-facts.tsv`, `cards/closed.tsv`, `plan/theme-additions/<stamp>.md`, `approvals.tsv`, `qa/counts.tsv`, `apply-journal.tsv`, `backup/before-<verb>-<n>/`); none of rule 13's "Gone" files is. The plan hash list of Change 55 follows the table word for word (rule 17). |
| Section 11 rows | PASS. 34 M rows (M1 to M34), 31 "designed in", 3 "non-goal" (M23, M26, M28), matching the lead tally; 13 contradiction rows. |
| Result block keys | PASS. Nine keys: `run`, `wave`, `outcome`, `plan`, `board` (`written`, `unchanged`, `closed`, `restricted`, `mismatches`), `published`, `escalations`, `stop`, `next` (rule 18); the return-contract test row says nine. |
| Wait kinds | PASS. Waits in this part use the four kind names of rule 7 (the approval wait, the review-cap wait, the branch-role wait; the publication hand-off is not named here). |

Not changed, outside every change: the section 13 opening sentence still says "what this variant recommends" (base wording; no change names it). Worker 1 owns the document header.

## Summary

- Changes with a part in this range: 70 of 82 (Changes 3, 4, 6, 9 to 15, 18, 20 to 33, 35 to 37, 40 to 42, 44 to 82). Changes 1, 2, 5, 7, 8, 16, 17, 19, 34, 38, 39 and 43 have no part in sections 10 to 13.
- Primary changes of this range: 44 to 53, all 10 applied. Parts of them that were adjusted: Change 45 (the 10.4 lead sentence), Change 48 (the negative column for rows with no B counterpart; the V3 journal case written once), Change 49 (Wave values of the base rows; the `E-ITER-ROLE-UNRESOLVED`, `E-ITER-REVIEW-CAP` and `E-ITER-APPROVAL-STALE` cells).
- Change parts logged: 147 (each named part of a change, plus each consistency-rule application the rules required in this range).
- Applied: 120. Adjusted: 27 (each with its reason above: consistency rules 1, 4, 12, 13, 14, 17, 19 and 21 applied to text no change named, two parts where two changes said the same thing, the Wave values of base error rows, and the one Text block of Change 75 with two targets). Skipped: 0.
