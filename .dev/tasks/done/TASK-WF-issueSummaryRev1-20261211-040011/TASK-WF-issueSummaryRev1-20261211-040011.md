---
schema: workflow-plan/1.2
source: ./source.md
strategy: systematic
depth: standard
slug: TASK-WF-issueSummaryRev1-20261211-040011
version: "1"
priority: Medium
created_date: "2026-12-11"
---

# Closeout settles two items: remove the work report entry step

Source: ./source.md
Goal: `/sc:closeout` settles only the issue and the worker's Orca task. The `entry` step, `--entry-key`, `--issue-open` and the entry field of the result block are gone from the script, the skill, the command, the docs and the tests, in `src/superclaude/` and in the byte-identical `plugins/superclaude/` mirror, and a clean run on a merged pull request ends `status: complete` with no entry line.

## Constraints

- Scope is the removal of the entry step that the owner dropped on 2026-12-02. Do not add a replacement report surface, a new flag or a new item.
- Edit only `src/superclaude/`, `plugins/superclaude/`, `docs/`, `CHANGELOG.md` and `tests/`. The dev mirror folder that `make sync-dev` produces is never edited by hand and never staged.
- Every file under `src/superclaude/skills/sc-closeout-protocol/`, `src/superclaude/commands/closeout.md` and `src/superclaude/core/HOW-WE-WORK.md` has a byte copy under `plugins/superclaude/`. After each edit, copy the file to its twin with `cp -p` (this keeps the executable bit of the scripts) and confirm with `cmp`. The twin paths are `plugins/superclaude/skills/sc-closeout-protocol/<same relative path>`, `plugins/superclaude/commands/closeout.md` and `plugins/superclaude/skills/sc-recommend/refs/HOW-WE-WORK.md`.
- Line numbers in this plan were read at HEAD 8ba750f63 of the planning checkout, which is behind `origin/integration` (where the accuracy check was made). Search for the quoted text before each edit; the numbers are only a guide.
- Open issue 1053 edits the same design document (section 5.4, the `--match` paragraph) and the sentence "before any other read or write of the step" in `refs/settle.md`, `SKILL.md`, the `settle.sh` header and the design document. Leave that sentence and section 5.4 as they are. Change only entry-related text, so the two changes merge without a conflict.
- Keep numbered section ids of `docs/designs/sc-closeout.md` stable (leave section 5.3 as a short removal note rather than renumbering), because other documents cite sections 5.4 and 5.6.
- The coordinator's own `superclaude coordinator report-entry` text (in `src/superclaude/skills/sc-coordinator-protocol/`) is a different verb and stays untouched. A `report-entry` hit under a coordinator protocol copy is not a leftover of this change.
- Plain English, no em dashes or en dashes in any text the closeout scripts or tests scan (`tests/skills/test_closeout_protocol.py` checks the skill files for them).
- The word `entry` also has unrelated uses that stay: "escalations entry" in `refs/result.md` (lines near 27 and 29), "the never-as-worker entry" on the scope line of `PROVENANCE.md` (line near 84, both copies), and, in `tests/skills/test_closeout_protocol.py`, the permission fake (lines near 293 to 308), a scanner docstring (line near 2223) and `test_root_notice_has_entry_2` (lines near 4096 to 4102). Acceptance checks below name these as allowed.
- An acceptance check that runs tests names test files or exact test names. It never uses a bare `entry` selector, because `-k` also matches parametrize ids.

## Phase 1: Remove the entry step from the settle script

## Task 1: Delete `cmd_entry`, the `entry` dispatch and `--issue-open` from settle.sh

Covers: REQ-1088001

In `src/superclaude/skills/sc-closeout-protocol/scripts/settle.sh`, delete the whole `# entry (section 5.3)` block with `cmd_entry()` (the section comment near line 1129 through the closing brace near line 1200). That removes the only `--issue-open` parse, the `gh pr view ... mergedAt` probe for the entry (the line near 1161 that begins `epj=$(gh pr view`), and both `superclaude orchestrator report-entry` calls. Delete the `entry) cmd_entry "$@" ;;` line of the final `case` and drop `entry` from the usage string `usage: settle.sh issue|audit|evidence|entry|task|check`. In the header comment, rewrite the purpose paragraph (lines 6-7) to say two items (the issue and the worker's Orca task), delete the `settle.sh entry --key <key> [--issue-open] ...` usage line, and change the `check` usage text from "reads three lines" to "reads two lines". Do not touch the sentence about every step refusing an unmerged pull request (issue 1053 owns it). A call `settle.sh entry ...` then falls to the existing `*) setfail usage "unknown step $sub"` branch and prints `SETTLE_FAIL usage` with exit 2.

Acceptance criteria:
- `bash -n src/superclaude/skills/sc-closeout-protocol/scripts/settle.sh` succeeds, and a search of that file for `cmd_entry`, `report-entry`, `issue-open`, `superclaude` and `epj=` finds nothing; the only `ENTRY` left is inside `cmd_check`, which Task 2 changes.
- Running the script with the step `entry` prints `SETTLE_FAIL usage` and exits 2; the steps `issue`, `audit`, `evidence` and `task` keep their output and exit codes (the shared helpers `once`, `need_value`, `parse_pr`, `set_match` and `resolve_repo` stay because those steps still call them).
- The header comment names two items and no `entry` step.

## Task 2: Make `settle.sh check` read two item lines

Depends on: Task 1

Covers: REQ-1088002

In `cmd_check` of the same file, change the loop `for item in ISSUE ENTRY TASK` to `for item in ISSUE TASK`. Change the `known` pattern that reads the reason table of `refs/settle.md` from `^\| (issue|entry|task|all three|any) \| ...` to `^\| (issue|task|both|any) \| ...` (the table label `all three` becomes `both` in Task 3; until then the two disagree, which is harmless because no check runs between the tasks), and keep the `sed` that strips the label. Keep every other rule of `check` as it is: a missing line prints `CHECK_FAIL <item>` with exit 2, an unknown status or an `escalated` line with no known `why` token does the same, and a good input prints `CHECK ok`. Then copy the file to `plugins/superclaude/skills/sc-closeout-protocol/scripts/settle.sh` with `cp -p`.

Acceptance criteria:
- Feeding `ISSUE settled n=12 links=closing how=closed_now note=posted` and `TASK none_found` to `settle.sh check` prints `CHECK ok`; dropping either line prints `CHECK_FAIL ISSUE` or `CHECK_FAIL TASK` with exit 2; an `ENTRY` line in the input is ignored.
- The `known` pattern and the table labels in `refs/settle.md` agree after Task 3 (the reason-token tests in Task 15 prove it).
- `cmp` of the `src` and `plugins` copies of `scripts/settle.sh` prints nothing, and the plugin copy is executable.

## Phase 2: Update the skill text, references and templates

## Task 3: Remove the entry rows, tokens and sentences from refs/settle.md

Depends on: Task 2

Covers: REQ-1088001, REQ-1088002

Edit `src/superclaude/skills/sc-closeout-protocol/refs/settle.md`. Delete the `ENTRY` row of the line-shape table (near line 23). In the closed `how` token set (near line 30) remove the `entry moved, already_closed, issue_open;` part, and in the `why` token set (near line 32) remove `entry surface_absent, entry_command_failed;` and change "for all three `merge_differs` and `not_merged`" to say both items. In the `--match differs` paragraph (near line 36) remove only the entry-specific words: the `--issue-open` mention in "also when ... `--issue-open` is passed", the token `entry_command_failed` in the list of lookup tokens, and the closing sentence "`--issue-open` means the issue item did not end closed; the entry step then prints ...". Leave the "before any other read or write of the step" wording alone. In the escalation table delete the two `entry` rows (`surface_absent`, `entry_command_failed`) and rename the `all three` label of the `merge_differs` row to `both`. In the hand-back section change "it checks the three item lines" to "two item lines". In the UNVERIFIED section delete U1 (the `report-entry` first-word contract) and keep U3. Copy the file to `plugins/superclaude/skills/sc-closeout-protocol/refs/settle.md`.

Acceptance criteria:
- The table rows whose first cell is `issue`, `task`, `both` or `any` number 16 (the 18 of today minus the two entry rows), and every one still matches the `known` pattern of Task 2.
- A search of the file for `entry`, `ENTRY`, `issue-open`, `report-entry` and `three item` finds nothing, and no em dash or en dash was added.
- `cmp` of the `src` and `plugins` copies prints nothing.

## Task 4: Remove the entry field from the result reference and the result template

Depends on: Task 3

Covers: REQ-1088002, REQ-1088004

In `src/superclaude/skills/sc-closeout-protocol/refs/result.md`: delete the `closeout.entry` row of the field table (near line 20); in the `stopped` paragraph change "the three items print `null`" to say the two items; in "The check" paragraph change the three item lines (`ISSUE`, `ENTRY`, `TASK`) to the two item lines (`ISSUE`, `TASK`); delete the `--issue-open` sentence of the "Two rules apply to every item step" paragraph, keeping the `--match differs` rule (say "One rule" if only one is left); delete the `settle.sh entry --key <key> [--issue-open] ...` row of the direct-call list and change the `check` row to "reads the two lines on standard input". Leave lines 27 and 29 as they are: they use "escalations entry" for the escalations list, and line 27 keeps the phrase "never changes the `ISSUE` line" that the tests pin. In `src/superclaude/skills/sc-closeout-protocol/templates/result.md` delete the `entry:` block (the `entry:`, `key`, `status` and `detail` lines near lines 22-25). Copy both files to their `plugins/superclaude/skills/sc-closeout-protocol/` twins.

Acceptance criteria:
- The fenced yaml block of `templates/result.md` still parses and its `closeout` mapping holds `pr`, `status`, `verdict`, `merged_by`, `merge_commit`, `match`, `pr_links_issue`, `audit`, `issue`, `task`, `escalations` and `stop`, with no `entry` key.
- A search of `templates/result.md` for `entry` finds nothing. A search of `refs/result.md` for `entry` finds only the two "escalations entry" uses (lines near 27 and 29), and a search of both files for `ENTRY`, `issue-open` and `three item` finds nothing.
- `status: complete` is still defined as "no item is `escalated`", so a run whose issue and task lines are not escalated reports `complete` with no entry line anywhere.
- `cmp` of both `src` and `plugins` pairs prints nothing.

## Task 5: Rewrite SKILL.md for two items

Depends on: Task 4

Covers: REQ-1088001, REQ-1088004, REQ-1088005

Edit `src/superclaude/skills/sc-closeout-protocol/SKILL.md`. Description (line 3): "settle its two items, the issue and the worker's Orca task". Intro (line 18): drop `--entry-key <key>` from the optional arguments and say "settles two items". Delete the item "The work report entry" from the item list and renumber the task item as the second. In the files table, change the `scripts/settle.sh` row to "the issue, audit, evidence, task and check steps". In wave 2 change step (c) to "Task": run only `settle.sh task <PR> [--issue <N>] [--issue-done] [--dispatch <id>] --match <M>`; remove the `<key>` rule, the `--issue-open` rule and every entry sentence, and keep the text about `--dispatch`, `--issue-done` and the title lookup. Where the text covers "no issue number exists", say the task item is not reached unless `--dispatch` was given and that the skill then sets it to `escalated why=not_reached` itself. In wave 2 step (d) (near line 67) change "never changes the `ISSUE` line, the issue, the entry or the task" to "never changes the `ISSUE` line, the issue or the task": keep the phrase "never changes the `ISSUE` line" word for word, because the tests pin it. In wave 3 change "the three item lines (`ISSUE`, `ENTRY`, `TASK`)" to "the two item lines (`ISSUE`, `TASK`)". In "Return contract" (near line 72) change "`null` in the three item fields" to "`null` in the two item fields". In the error table: remove "entry and" from the `no_issue_named` row and the `--entry-key` clause; remove "the entry gets `--issue-open`" from the `not_done`, `unclear`/`no_verdict` and `reopened` rows; change "all three items" in the `merge_differs` row to "both items"; change "the other two items still run" in the `note_failed` row (near line 91) to "the task item still runs"; delete the `surface_absent` / `entry_command_failed` row. In "Will Do" replace "Settle the entry and the task by read-then-write, or escalate with the reason." with "Settle the task by read-then-write, or escalate with the reason." Leave the sentence about every step refusing an unmerged pull request as it is (issue 1053). Copy to `plugins/superclaude/skills/sc-closeout-protocol/SKILL.md`.

Acceptance criteria:
- A search of `SKILL.md` for `entry`, `ENTRY`, `issue-open`, `report-entry`, `three item`, `all three` and `other two items` finds nothing, and the text says closeout settles two items.
- Step (d) still contains the exact phrase "never changes the `ISSUE` line", and wave 3 names the two lines `ISSUE` and `TASK` for `settle.sh check`, and the result block it prints has no entry field.
- The "Will Do" bullet list differs from the command file's `**Will:**` list only until Task 7 makes the two match again (`tests/commands/test_closeout_command.py` compares them).
- `cmp` of the `src` and `plugins` copies prints nothing.

## Task 6: Update PROVENANCE.md for the two-item flow

Depends on: Task 5

Covers: REQ-1088005

Edit `src/superclaude/skills/sc-closeout-protocol/PROVENANCE.md`. Row for lines 1-4 of the adopted file (near line 40): the description names two items, not three. Row for lines 6-8 (near line 41): the end of work is the issue, the worker's task and the pull request that links the issue (drop "the work report entry"). Row for the adopted `## 5. Apple Notes` section (near line 56): keep it as `dropped`, say that nothing replaces it, and say the owner dropped the entry step in issue 1088 on 2026-12-02 (the entry was never built, issues 795 and 720 were closed as not planned). Scope line near line 84: "the two settle steps (the issue and the task), the evidence read and the check"; keep "the never-as-worker entry" on that line (it is an unrelated use of the word). Change only the description cells: `test_provenance_has_one_labelled_row_for_each_row_of_the_adoption_tables` compares the first column (the line-range labels) of these rows with the rows of sections 2.1 and 2.2 of `docs/designs/sc-closeout.md`, so no label may change. Copy to `plugins/superclaude/skills/sc-closeout-protocol/PROVENANCE.md`.

Acceptance criteria:
- A search of the file for `report entry`, `three items` and `report-entry` finds nothing, and the only `entry` hits are the one sentence that records the owner's decision to drop the step and the unrelated "never-as-worker entry" on the scope line (the same in the plugin copy).
- The Apple Notes row still has the status word `dropped`, so every adopted-file row keeps one of `kept as is`, `changed` or `dropped` (a test in `tests/skills/test_closeout_protocol.py` counts them).
- `cmp` of the `src` and `plugins` copies prints nothing.

## Phase 3: Update the command and the user-facing documentation

## Task 7: Remove `--entry-key` from the command file

Depends on: Task 6

Covers: REQ-1088001, REQ-1088003

Edit `src/superclaude/commands/closeout.md`. Front matter: remove "the work report entry and" from the `description` and change `argument-hint` to `"<PR> [--issue <N>] [--dispatch <id>]"`. Opening paragraph: "settles two items". Replace the entry-and-task bullet with a single bullet for the worker's Orca task (set to completed, settled or escalated when Orca or its Run is missing). Usage line: drop `[--entry-key <key>]`. Delete the `--entry-key <key>` row of the options table. In the STOP rules paragraph delete the clause about an `--entry-key` that holds characters other than letters, digits, `_`, `.` and `-` (an unknown flag, which now includes `--entry-key`, already prints the usage block and stops with no write). Change the last example to `/sc:closeout 661 --dispatch <id>`. In `**Will:**` replace the entry-and-task bullet with "Settle the task by read-then-write, or escalate with the reason." (it must equal the `Will Do` bullet written in Task 5). Update the outputs paragraph that lists "the status of the issue, the entry and the task". Copy to `plugins/superclaude/commands/closeout.md`.

Acceptance criteria:
- The options table lists `<PR>`, `--issue` and `--dispatch` only, and a search of the file for `entry` and `--entry-key` finds nothing.
- The file stays at most 100 lines and keeps the usage-block STOP rule for "an unknown flag", so `/sc:closeout 661 --entry-key k` prints the usage block and writes nothing.
- The `**Will:**` and `**Will Not:**` bullets equal the `Will Do` and `Will Not Do` bullets of `SKILL.md`.
- `cmp` of `src/superclaude/commands/closeout.md` and `plugins/superclaude/commands/closeout.md` prints nothing.

## Task 8: Update the routing guide row for `/sc:closeout`

Depends on: Task 7

Covers: REQ-1088003, REQ-1088005

In `src/superclaude/core/HOW-WE-WORK.md` (the `/sc:closeout` row near line 297), change "with optional `--issue`, `--dispatch` and `--entry-key`" to "with optional `--issue` and `--dispatch`" and change "then settles the work report entry and the worker's Orca task" to "then settles the worker's Orca task". Then copy the file byte for byte to `plugins/superclaude/skills/sc-recommend/refs/HOW-WE-WORK.md`. The level table copied into `src/superclaude/core/CLAUDE.md` does not hold this row and is not touched.

Acceptance criteria:
- The two HOW-WE-WORK files are byte-identical (`cmp` prints nothing) and neither names `--entry-key` or the work report entry.
- `uv run pytest tests/core/test_how_we_work_routing_table.py tests/commands/test_routing_plugin_parity.py tests/cli/test_how_we_work_install.py` passes.

## Task 9: Update the two user guides

Depends on: Task 8

Covers: REQ-1088003, REQ-1088005

In `docs/user-guide/commands.md`: the table row near line 103 (settle the issue, then the Orca task; "updates the task" instead of "the entry and the task"); the "When to use" paragraph near line 383 ("settles two items: the issue and the worker's Orca task"); the syntax line near line 388 and the example near line 419 (drop `--entry-key`); delete the `--entry-key <key>` row of the options table near line 398; step 3 of "What it does" near line 406 (the task only, set to completed after a read, escalated when the Orca Run is missing); "What it writes" near line 408 (drop the work report entry); "The result" paragraph near line 410 (the status of the issue and the task). In `docs/user-guide/orchestrator-mode.md`: the table row near line 15, the example near line 84, the `--entry-key` row near line 92, step 3 near line 98 and the result sentence near line 100, with the same rewording.

Acceptance criteria:
- A search of both closeout sections for `--entry-key`, `work report entry` and `entry` finds nothing, and both say closeout settles two items.
- The documented option list equals the command file's: `<PR>`, `--issue`, `--dispatch`.
- No em dash or en dash was added.

## Task 10: Correct the closeout line of the changelog

Depends on: Task 9

Covers: REQ-1088005

In `CHANGELOG.md`, the line under `## [Unreleased]` that begins "`/sc:closeout <PR>` settles a merged pull request" (near line 66) says "the work report entry and the worker's Orca task are settled or escalated with a reason". Change it to name only the worker's Orca task. The entry is in the unreleased section, so correct the sentence in place and add no new entry. Leave every released section (6.1.0 and older) unchanged.

Acceptance criteria:
- The changelog line names two things the closeout settles (the issue and the worker's Orca task) and no longer names the work report entry.
- `git diff` on `CHANGELOG.md` shows that one line changed and nothing below the `[Unreleased]` section.

## Phase 4: Update the design document

## Task 11: Update the design document: items, decisions, usage and flow

Depends on: Task 10

Covers: REQ-1088005

In `docs/designs/sc-closeout.md` change only entry-related text, as the constraints say. Items list (near lines 37-41): delete item 3 (work report entry) and say "Each of the two items (issue, task)". Decision rows: mark D10 (entry only through `report-entry`) as dropped, with the reason "the owner dropped the entry step in issue 1088 on 2026-12-02" and keep the row so the numbering holds; fix D15 and D17 (near lines 71-73) so that `merge_differs` escalates "both items" and the dispatch text names the task only. Usage and options (near lines 145-168): remove `--entry-key` from the usage line and delete the options row and the "entry key" input row. Script listing and flow (near lines 173-241): delete the `settle.sh entry --key ...` line, delete the `entry:` line of the result block shape near line 207, change "the three items print `null`" to two, change "reads the three lines on stdin" (near line 182) and "reads the three item lines" (near line 219) to two, change "the other two items" (near lines 237-238) so that it names the other item only, and edit the error rows near lines 231-239 so that none mentions the entry or `--issue-open`. Also fix the adoption-table rows of section 2.1 that repeat the PROVENANCE wording (near lines 88, 89 and 104: "names our three items", "the work report entry" and "The work report entry takes its place"): change the description cells in the same way as Task 6 and leave the first column (the line-range labels, for example `1-4`, `6-8`, `60-62`) as it is, because the provenance test compares those labels with the rows of `PROVENANCE.md`. Do not change the sentence that issue 1053 owns.

Acceptance criteria:
- A search of sections 1 to 4 (the lines before section 5) for `--entry-key`, `--issue-open` and `settle.sh entry` finds nothing (R2-1: the whole-file search belongs to Task 12), and "three items", "three lines", "three item lines" and "other two items" no longer appear there.
- The shape of the result block in the design matches `templates/result.md` after Task 4 (no `entry` key).
- Section numbers and the section 5.4 text are unchanged.

## Task 12: Update the design document: section 5, tests table, risks and traceability

Depends on: Task 11

Covers: REQ-1088005

In `docs/designs/sc-closeout.md`: retitle section 5 "Settling the two items" and fix its opening paragraph (near lines 307-309: steps `issue` and `task` plus `evidence` and `check`; lines `ISSUE` and `TASK`). In section 5.1 remove the clause about "no report command". Replace section 5.3 (near lines 360-375, the `report-entry` table and the first-word contract) with a short note under the same heading "5.3 The work report entry (removed)": the owner decided on 2026-12-02 to drop the step because the report surface (issues 795 and 720, closed as not planned) will not be built; closeout settles the issue and the task. In the section 5.6 sentence table delete the two `entry` rows (near lines 407-408) and rename the `all three` label to `both`; change "it checks the three item lines" near line 417 to two. Then fix the later mentions: section 6 row about "an entry already closed answers `already_closed`" (near line 427) and the orchestrator wave 8 sentence (near line 430); the file listing line for `settle.sh` (near line 485); the line near 500 that says `settle.sh check` reads "the three lines"; the tests table and the unverified-items table (U1 near line 631, which is deleted or marked dropped); the risk row "The work report entry surface is not in IronClaude yet" (near line 656); and the traceability rows near lines 681-750 that say "three items" or name `--entry-key` or the entry (rewrite each to the two-item flow, or mark it as superseded by issue 1088 where it records a past ruling). Finish with a search of the file for `entry|three item|three lines|other two items|all three|report-entry|issue-open` and justify every remaining hit as history, the 5.3 removal note, or an unrelated English use of the word (a log entry or a table entry).

Acceptance criteria:
- The design says closeout settles two items (the text "Settling the two items" appears) and the text "three items" appears nowhere in the file.
- The 5.6 table has the same 16 `why` rows as `refs/settle.md`, and no entry row.
- Every remaining hit of the closing search is the 5.3 removal note, a record of the owner's 2026-12-02 decision, or an unrelated English use of the word entry.

## Phase 5: Update the tests

## Task 13: Update the command-file tests

Depends on: Task 12

Covers: REQ-1088003, REQ-1088005

In `tests/commands/test_closeout_command.py`: change `OPTION_ROWS` to `["<PR>", "--issue", "--dispatch"]` and rename `test_options_table_lists_exactly_the_four_arguments` to say three; change the expected `argument-hint` in `test_frontmatter_fields` to `"<PR> [--issue <N>] [--dispatch <id>]"`; remove the `--entry-key` rule string from the `test_stop_rules_come_before_activation` tuple; add `test_entry_key_option_is_gone` asserting that `--entry-key` and `--issue-open` appear in neither the command file, `SKILL.md`, nor their `plugins/superclaude/` twins, and that the STOP rules paragraph still lists "an unknown flag", which covers `--entry-key`. Keep the byte-mirror test as it is.

Acceptance criteria:
- `uv run pytest tests/commands/test_closeout_command.py` passes.
- The new test fails if `--entry-key` is put back in the option table or the argument-hint.

## Task 14: Delete the stale write-verb classification key from the worker-contract test

Depends on: Task 13

Covers: REQ-1088001, REQ-1088005

In `tests/skills/test_worker_contract.py`, `WRITE_VERB_CLASSIFICATION` (near lines 4236-4313) lists every `gh pr` and `gh api` line of the closeout scripts. Task 1 deleted the line `epj=$(gh pr view "$PR" --repo "$GH_REPO" --json mergedAt </dev/null 2>/dev/null) || epj=""` from `settle.sh`, so delete its key (the entry with `_CLOSEOUT_SETTLE`, `"gh pr"` and that text, near lines 4308-4312), because `test_classification_table_has_no_stale_entries` (near line 4320) fails on a key with no live line. Check that every other closeout key (near lines 4239-4307) still matches a live line of `settle.sh` or `branch-landed.sh`; the `tpj=` key stays because `cmd_task` keeps its line. Add nothing else to this file.

Acceptance criteria:
- `uv run pytest tests/skills/test_worker_contract.py` passes, including `test_every_write_verb_hit_is_classified` and `test_classification_table_has_no_stale_entries`.
- A search of the file for `epj=` finds nothing.

## Task 15: Update the protocol tests: fixtures, check, entry tests, result template and the not-merged matrix

Depends on: Task 14

Covers: REQ-1088001, REQ-1088002, REQ-1088005

In `tests/skills/test_closeout_protocol.py`: rewrite `FAKE_SUPERCLAUDE` (near line 406) into a trap that appends its arguments to `$FAKE_SC_LOG` and exits 2 for every call (no `report-entry` branch, no `FAKE_ENTRY_WORD` or `FAKE_ENTRY_RC`), and keep `install_superclaude` and `sc_log`, so a test can prove the script never calls `superclaude`. Change `GOOD_LINES` (near line 3194) to the two lines `ISSUE ...` and `TASK none_found`, rename `test_check_accepts_three_good_lines` to say two, drop the `ENTRY` case from the parametrized `test_check_fails_an_item_with_no_status_or_an_unknown_why`, and update the ISSUE case that slices `GOOD_LINES.split("\n", 1)[1]` so that it still removes the first line. Change the regex to `^\| (?:issue|task|both|any) \| ...` in `test_check_knows_every_why_token_of_the_reference` (near line 3246) and in `_settle_why_tokens` (near line 3743; the helper holds a regex and no count). Change the pinned count 18 to 16 in both places: `test_check_knows_every_why_token_of_the_reference` (near line 3248) and `test_every_stop_code_and_why_token_is_in_the_error_table_and_the_reverse` (near line 3835). Delete the entry section (near lines 3259-3301: `test_entry_with_a_fake_report_command`, `test_entry_without_the_report_command_is_surface_absent`, `test_entry_with_the_issue_open_runs_no_command`). Remove the `"entry": ("key", "status", "detail")` item from the `nested` mapping of `test_result_template_holds_every_field_and_parses`. In the not-merged section (near lines 4547-4711) remove the `entry` and `entry_issue_open` items of `NOT_MERGED_REFUSAL`, the `entry` item of `UNREADABLE_PULL_REQUEST` and of `NOT_MERGED_PRECEDENCE`, and delete `test_not_merged_entry_without_a_pull_request_is_a_usage_error`. Add `test_entry_step_and_issue_open_are_removed`: `settle.sh entry --key k --pr 34` prints `SETTLE_FAIL usage` with exit 2 and the trap log stays empty; `settle.sh task 34 --issue 12 --issue-open` also prints `SETTLE_FAIL usage`. Add `test_no_entry_step_text_remains`: for every file under the `src` and `plugins` skill folders and for both command files, assert that none contains `report-entry`, `orchestrator report`, `--entry-key`, `--issue-open` or `settle.sh entry`.

Acceptance criteria:
- `uv run pytest tests/skills/test_closeout_protocol.py -k "check_accepts or check_fails or check_knows or result_template or why_token or not_merged or entry_step_and_issue_open or no_entry_step_text"` passes. The selector has no bare `entry` term; the hand-run, secret and write-count tests still call the removed step and are fixed by Task 16, so they are not run here.
- `test_no_entry_step_text_remains` fails if `report-entry` is put back into `settle.sh` or `refs/settle.md`.
- The check tests prove that two lines give `CHECK ok` and that a missing `ISSUE` or `TASK` line gives `CHECK_FAIL`.

## Task 16: Update the protocol tests: hand runs, secret and write tests, and the clean-run test

Depends on: Task 15

Covers: REQ-1088001, REQ-1088004, REQ-1088005

Continue in `tests/skills/test_closeout_protocol.py`. `test_hand_run_with_no_orchestrator_and_no_orca` (near line 3490): drop the `entry` run and its assertion, and run `_run_check` on the `ISSUE` and `TASK` lines. `test_hand_run_without_a_verdict_leaves_the_issue_alone` (near line 3516): remove the `entry` lines. `test_match_differs_stops_every_step_and_writes_nothing`: remove the `entry` result and its tuple name, keep the empty-log assertions. In the `test_bad_arguments_print_settle_fail` list replace the two `entry` argv entries with `["entry", "--key", "k", "--pr", "34"]`. `test_scripts_never_print_or_write_a_secret` and `test_a_full_run_writes_and_prints_no_secret`: remove the `entry` runs. `test_the_only_writes_of_a_full_run_are_one_note_one_close_and_one_task_update` (near line 4179): remove the `entry` run and assert `scratch.sc_log` is empty, so no `superclaude` call ever happens. Add `test_a_clean_run_on_a_merged_pull_request_ends_complete_without_an_entry_line`: with `make_world`, an Orca task and a done verdict, run `issue` (expect `ISSUE settled ... how=closed_now`) and `task --issue-done` (expect `TASK settled ... how=completed`), assert that no stdout line of either starts with `ENTRY`, and that `_run_check` on the two lines prints `CHECK ok`. Add `test_skill_and_design_say_two_items`: `SKILL.md` has "two items" and names "(`ISSUE`, `TASK`)" for `settle.sh check`, and `docs/designs/sc-closeout.md` contains "Settling the two items" and does not contain "three items".

Acceptance criteria:
- `uv run pytest tests/skills/test_closeout_protocol.py tests/commands/test_closeout_command.py` passes.
- A search of both test files for `ENTRY`, `FAKE_ENTRY`, `report-entry`, `--issue-open` and the argv item `"entry"` finds only the tests that assert the step is gone. Other uses of the word entry stay and are allowed: the permission fake (lines near 293 to 308), the scanner docstring (line near 2223), `test_root_notice_has_entry_2` (lines near 4096 to 4102); the test `test_issue_open_with_a_done_verdict_comments_then_closes` uses `issue_open` with an underscore, is not a hit and stays.
- `uv run ruff check tests/skills/test_closeout_protocol.py tests/commands/test_closeout_command.py tests/skills/test_worker_contract.py` prints no error.

## Phase 6: Sweep the rest of the tree

## Task 17: Update any remaining current-behaviour mention of the entry step and run the full gate

Depends on: Task 16

Covers: REQ-1088001, REQ-1088003, REQ-1088005

Search the tracked tree (excluding `.dev/`, released changelog sections and `docs/testing/` run records) for `--entry-key`, `settle.sh entry`, the closeout meaning of `--issue-open`, `superclaude orchestrator report-entry` and "work report entry". The accuracy check, which ran on `origin/integration`, names `docs/user-guide/flags.md` (a `--entry-key` row near line 257), `docs/architecture/SUPERVISED-ORCHESTRATION-TECHNICAL-REFERENCE.md` (near line 216) and `docs/testing/master-51f0c9a1/sysop/E10-coordinator-worker-contract-closeout.md`. In the planning checkout the first two files exist but hold no closeout or `--entry-key` text, and the third file is absent; on the real base they may hold it. For each hit that describes current closeout behaviour, rewrite it to the two-item flow; for a hit in a dated test record or in history, leave it. Do not touch `superclaude coordinator report-entry` text. Write the list of hits and the decision for each (edited, or left with the reason) to `./artifacts/t17-leftovers.md` (a path relative to this plan package). Then run the full gate for this change: `uv run pytest tests/skills/test_closeout_protocol.py tests/commands/test_closeout_command.py tests/skills/test_worker_contract.py tests/core tests/commands/test_routing_plugin_parity.py`, the full suite `make test`, `uv run ruff check`, `make sync-dev` followed by `make verify-sync`, and `diff -r src/superclaude/skills/sc-closeout-protocol plugins/superclaude/skills/sc-closeout-protocol`. If the checkout is behind `origin/integration` (the pull request step rebases onto it), run the searches and `make test` again after that rebase and record any new hit in the same artifact.

Acceptance criteria:
- `git grep -n 'report-entry\|orchestrator report' -- src/superclaude/skills/sc-closeout-protocol src/superclaude/commands/closeout.md plugins/superclaude` prints nothing (the coordinator's `report-entry` text sits under `sc-coordinator-protocol`, outside those paths).
- `./artifacts/t17-leftovers.md` lists every remaining hit with its decision, and no hit that describes current closeout behaviour is left.
- The pytest runs (including `tests/skills/test_worker_contract.py`), `make test`, ruff, `make verify-sync` and `diff -r` commands above pass with no difference between the `src` and `plugins` copies.
