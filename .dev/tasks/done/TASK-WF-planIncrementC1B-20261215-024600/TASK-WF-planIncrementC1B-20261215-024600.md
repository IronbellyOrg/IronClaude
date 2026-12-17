---
schema: workflow-plan/1.2
source: ./source.md
strategy: systematic
depth: standard
slug: TASK-WF-planIncrementC1B-20261215-024600
version: "1"
priority: Medium
created_date: "2026-12-15"
---

# Increment C-1b: take the invented size caps out of the ClickUp skill and align it with the SC skills

Source: ./source.md
Goal: The skill `sc-iteration-clickup-protocol`, its command, its two static tests, its design text, its published design page and its developer guide entry hold no size limit and no replacement number; `SKILL.md` holds a Files table and an Error handling matrix, `refs/errors.md` shows each told sentence, the command has `## Examples`, and the tests check structure instead of length.

## Constraints

- Inputs are snapshots in this package: ./artifacts/inputs/audit-result.md (section 4 is the change list), ./artifacts/inputs/revised-design.md (the governing wording; sections 3, 4 and 5), ./artifacts/inputs/merged-requirements.md (sections 4.2 to 4.4 hold the eleven matrix rows and the check list) and ./artifacts/inputs/evidence.md. Where revised-design.md and merged-requirements.md differ, revised-design.md wins (its section 2 lists the differences). Verify each line number against the live files before acting; line numbers were read on 15 December 2026 at the head of this branch.
- No replacement number: a count may appear only as a measured fact, never as a limit or a rule. Closed lists (the 32 codes, the 14 templates) are compared by name. The runtime guards of the scripts (the team file 64 KB bound, the page limit `max_pages` with `E-CLK-PAGE-CAP`) stay.
- Source of truth is `src/superclaude/`; `.claude/` is a gitignored copy made by `make sync-dev` and is never staged. Everything under `.dev/tasks/` is staged.
- Do not edit the finished C-1 package under `.dev/tasks/done/`, `tests/skills/test_iteration_plan_protocol.py`, any script under `src/superclaude/skills/sc-iteration-clickup-protocol/scripts/`, any template, or the four data files other than the five `told` sentences of `data/error-codes.json`. The ClickUp tests import nine names from the planning test module (`DENY_BRANCHES`, `DENY_NAMES`, `_files`, `_frontmatter`, `_rel`, `_section`, `_table_rows` in the protocol test; `DENY_BRANCHES`, `DENY_NAMES` in the command test); `_section(text, start, end)` raises `ValueError` when a heading is missing because it uses `text.index`.
- The skill text may not hold the words `gh api` or `gh pr` (the write-verb scan of `tests/skills/test_worker_contract.py`), nor a turn-end marker phrase such as "approve the plan" (`tests/skills/test_turn_end_marker.py` lines 30 to 41, which scans `.md` files only) without a `DECISION NEEDED:` line near it. No em dash or en dash anywhere; plain English.
- Never make a live ClickUp call or a GitHub write. Run every command under `env -u CLICKUP_API_TOKEN -u ITERCLICK_LIVE_READ -u ITERCLICK_LIVE_CONFIG`, with `uv run`, and use the ruff version pinned by the project. Never print the token.
- Review cap: three review attempts per task. When a task's review fails a third time, the run stops there and the open finding is written into the result file `.dev/brainstorms/20261210-iteration-clickup-skill/result-build-c1b.md`; the executor's later attempts (A4 and A5 of its retry ladder) are not used.
- The per-kind and per-count asserts of `tests/skills/iteration_clickup/test_data_files.py` (`KIND_COUNTS` and the `len(codes)` check) are not edited: the request names only the two static tests. The result file records this as a known gap.
- The skill text and the command are also scanned for git and GitHub write verbs by `tests/skills/test_worker_contract.py` (`git add`, `commit`, `push`, `merge`, `stash`, `update-ref`, `worktree add` and `remove`, as well as `gh api` and `gh pr`); the new text avoids all of them.
- The second copy of the design in the planning-skill worktree is another worktree's file and is not touched.
- C-1's plan criterion that a ref may not be over-long is superseded by this increment: no test limits the length of a skill text file.

## Phase 1: Skill text, the three tables come back

## Task 1: Rewrite `SKILL.md` with the Files table and the Error handling matrix

Edit `src/superclaude/skills/sc-iteration-clickup-protocol/SKILL.md` (98 lines; keep `## Result block`, `## Will Do`, `## Will Not Do` and the frontmatter word for word). Follow revised-design.md sections 3.8, 3.9, 4.1 and 4.3 and merged-requirements.md section 4.3.

- Line 9 ("This file is a router: it holds the rules, the step table, the waits, the error code names and the result block pointer..."): rewrite it to name the sections the file now holds, so it stays true.
- Add `## Files of this skill` after the opening paragraphs: a table with columns Path and Loaded or used, one row per file or group of files of the folder except `SKILL.md`: the 13 refs (`intake.md` S0; `import.md` "S0, only when a receipt is waiting"; `read.md` S1; `derive.md` S2; `rollover.md` "S2 and S4"; `handmade.md` S2; `texts.md` S3; `preview.md` S4; `approve.md` S5, not built; `apply.md` S6 to S8, not built; `return-contract.md` "S9 and every stop of a `--plan-run` start"; `errors.md` "any stop"; `files.md` "S0 and `--status`"), `scripts/iterclick.py`, the `scripts/lib/` modules (the row for `lib/gh_read.py` says "reads GitHub"), the 14 templates and the 4 data files. Path cells hold paths only; any row that names `preview.md`, `rollover.md` or `handmade.md` carries the `refs/` or `templates/build/` prefix, so `check_no_session_read_of_owner_files` (protocol test line 390) still passes.
- Line 20 ("Read a ref only when its step starts."): add "and `refs/errors.md` at any stop". Keep line 21 (the five never-Read names) word for word.
- Line 27 ("Every file of the skill and of a run is listed in `refs/files.md`."): replace it with a pointer to the Files table for the skill folder and to `refs/files.md` for the run and state files only.
- Steps table, S4 row (line 45): the Ref cell names `refs/preview.md` and `refs/rollover.md`.
- Replace `## Error codes` (lines 62 to 73, names only) with `## Error handling`: first the rule for a stop (revised-design.md section 4.3: for a block whose `stop` is a code of kind `stop` and whose `waits` list is empty, read `refs/errors.md`, print the code's told sentence as one line, add the detail the `ITERCLICK` line gave for it, relay the block unchanged and last; a block with a non-empty `waits` list follows the wait rule of `## The three waits`; a null `stop` (the line says `reason=unexpected`) is reported as an unexpected end and the block relayed; an unreadable `refs/errors.md` is said and the block relayed; a usage stop and `E-CLK-NOT-A-PERSON-SESSION` print no block and a code of kind `finding` does not stop the run); then a table with columns Scenario, Codes, What the session does and the eleven rows of merged-requirements.md section 4.3 (the eleven rows hold 1, 0, 2, 7, 4, 1, 4, 2, 2, 6 and 3 codes in the order listed there, 32 in all: the usage-stop row names none). The "what the session does" cells are written from the refs and the driver lines the section cites, and each sentence is checked against them. Where a code's kind differs on a `--plan-run` start, at S2 or at S9, the row says so (`E-CLK-AMBIGUOUS` is a finding on a `--plan-run` start; `E-CLK-UNMAPPED-MATCH` is a finding at S2; `E-CLK-PAGE-CAP`, `E-CLK-RATE-LIMITED` and `E-CLK-READ` are notes at S9; `E-CLK-CONFIG-MISSING` and `E-CLK-NO-TOKEN` mark the contract skipped).
- The headings end up in this order, each once: `## Files of this skill`, `## Rules`, `## Steps`, `## The three waits`, `## Result block`, `## Error handling`, `## Will Do`, `## Will Not Do`.

Acceptance criteria:
- `SKILL.md` holds those eight headings once each, in that order, and keeps `name: sc:iteration-clickup-protocol` and the exact `allowed-tools: Read, Bash(uv run --no-project python *), Task, Agent`.
- The path cells of the Files table equal, as sets, the files of the skill folder except `SKILL.md` (ignoring `__pycache__` and `.pyc`), and no Loaded or used cell is empty.
- Each of the 32 codes of `data/error-codes.json` appears exactly once in the Codes column of the Error handling table and no other code appears in that column; the usage-stop row's Codes cell says none.
- Every sentence of the Error handling section that states what a ref or the driver does is traceable to a line of that ref or of `scripts/iterclick.py` (for example `refs/read.md`, `refs/texts.md`, `refs/intake.md`, `refs/return-contract.md`), and no sentence promises a write, an adopt answer or an approval this version does not build.
- No line of `SKILL.md` contains `gh api`, `gh pr`, an em dash or an en dash, and `uv run pytest tests/skills/test_turn_end_marker.py tests/skills/test_worker_contract.py -q` passes on the new text.

## Task 2: Add the Told column to `refs/errors.md` and reword five told sentences in `data/error-codes.json`

Edit `src/superclaude/skills/sc-iteration-clickup-protocol/refs/errors.md` (38 lines; table of Code, Exit, Kind, Steps for the 32 codes) and `src/superclaude/skills/sc-iteration-clickup-protocol/data/error-codes.json`. Follow revised-design.md sections 3.9, 4.2 and 4.4.

- In `data/error-codes.json` change only the `told` string of these five codes, keeping every other field: `E-CLK-PLAN-NOT-READY` (line 61: replace "finish or approve the plan" with wording like "finish the plan and get it approved", which does not match the turn-end marker pattern); `E-CLK-RATE-LIMITED` (line 159: drop "The same approval still holds."); `E-CLK-UNMAPPED-MATCH` (line 234: drop "or give an adopt answer", keep "import its receipt"); `E-CLK-DUPLICATE-FOUND` (line 266: say the person closes the extra task by hand with a comment, keep "Nothing is deleted"); `E-CLK-AMBIGUOUS` (line 177: say the person settles the tasks in ClickUp instead of "say which one to keep with an adopt answer").
- In `refs/errors.md` add a fifth column Told to the table, each cell equal word for word to the code's `told` in the data file after the rewording. Rewrite line 3 so it says the ref now shows the told sentence and that the meaning and the plan-run and S9 variants stay in `data/error-codes.json`; keep the phrase "plan-run and S9 variants" (seven codes carry a second field, pinned by `tests/skills/iteration_clickup/test_data_files.py`). Keep the line that says exit "none" means no block is printed.

Acceptance criteria:
- `refs/errors.md` has five cells in every one of the 32 rows and the Told cell of each row equals `told` of that code in the data file.
- `data/error-codes.json` parses, still holds the same 32 codes in the same order with the same `code`, `exit`, `kind`, `steps`, `meaning` and second fields, and the five reworded sentences contain none of "approve the plan", "same approval still holds" or "adopt answer".
- `uv run pytest tests/skills/iteration_clickup/test_data_files.py -q` passes under the env guard, and `uv run pytest tests/skills/test_turn_end_marker.py -q` (its PAUSE_PATTERNS scan of skill files) passes on `refs/errors.md` and the data file.

## Task 3: Make `refs/files.md` the run and state table only and settle which steps read `refs/rollover.md`

Depends on: Task 1

Edit `src/superclaude/skills/sc-iteration-clickup-protocol/refs/files.md` (50 lines) and, only if it disagrees, line 3 of `src/superclaude/skills/sc-iteration-clickup-protocol/refs/rollover.md`. Follow revised-design.md sections 2 (item 1), 3.9 and 4.1.

- `refs/files.md`: delete the section "The skill folder" (the table of lines 7 to 24 and the sentence "Class B is eleven templates ..." at line 26), since that table now lives in `SKILL.md`; change the intro (line 3, "Two tables ...") to say this is one table, the run and state files a run writes; keep the "Run and state files" table word for word.
- `refs/rollover.md` line 3 already reads "Read at S2 when `derive` has run, and again at S4". Keep it consistent with the Steps table row and the Files row of Task 1 (S2 and S4); change it only if it says otherwise. `refs/handmade.md` stays S2 only.

Acceptance criteria:
- `refs/files.md` holds one table, the run and state files table, unchanged in its rows, and no row about the skill folder.
- `refs/rollover.md` line 3, the S4 row of the Steps table in `SKILL.md` and the `rollover.md` row of the Files table all say S2 and S4 (read at S2 when `derive` has run, again at S4).

## Phase 2: The command

## Task 4: Add `## Examples` to the command

Depends on: Task 1

Edit `src/superclaude/commands/iteration-clickup.md` (87 lines; sections Triggers, Usage, Outputs, Boundaries, Activation, STOP rules, Related Commands). Insert `## Examples` right after `## Usage` (before `## Outputs`, line 41), with the text of revised-design.md section 3.5: a `text` block of four lines, and the sentence "The first line is the call the planning skill's wave 13 makes."

```text
/sc:iteration-clickup --plan-run <absolute planning run dir> --iteration <iteration id>
/sc:iteration-clickup --plan-run <absolute planning run dir> --iteration <iteration id> --previous none
/sc:iteration-clickup --resume <run id> --refresh
/sc:iteration-clickup --status <run id> --config <path>
```

Do not change any other section; `## Boundaries` stays equal to the Will Do and Will Not Do of `SKILL.md` word for word.

Acceptance criteria:
- The command has `## Examples` after `## Usage` and before `## Outputs`, each of the four example lines is exactly one start form of the Usage flag table (exactly one of `--plan-run`, `--resume`, `--status`; only flags of the table; `--iteration` and `--previous` only with `--plan-run`; `--refresh` and `--take-over` only with `--resume`), and the file contains no source-tree path, no literal id and no wide dash.
- `tests/commands/test_frontmatter_delimiters.py` still passes on the command (the file still opens with `---`), and `make lint-architecture` shows no error for it.

## Phase 3: The two static tests check structure, not size

## Task 5: Retarget the protocol test from size to structure

Depends on: Task 1, Task 2, Task 3

Edit `tests/skills/test_iteration_clickup_protocol.py` (1079 lines). Follow revised-design.md sections 3.10, 3.11 and 4.5 and merged-requirements.md section 4.4. Keep the pattern of the file: a `check_*` function, a positive test on `SKILL_DIR`, and a paired failing test on the `copy` fixture (line 557) with `_edit` and `_append`.

- Delete: `MAX_SKILL_LINES`, `MAX_REF_LINES`, `MAX_SCAFFOLD_REF_LINES`, `SCAFFOLD_REFS` (lines 44 to 47); `check_sizes` (line 158) and its four tests (`test_router_at_most_127_lines_and_each_ref_within_its_cap` line 474, `test_a_ref_over_60_lines_fails` line 582, `test_a_scaffold_ref_over_25_lines_fails_and_a_built_ref_of_that_size_does_not` line 588, `test_a_router_over_127_lines_fails` line 598); the helper `_lines` (line 575) once nothing uses it.
- Add `check_headings`: `SKILL.md` has the eight headings of Task 1 exactly once and in order. Failing cases: delete one heading, add a second `## Error handling`, swap two headings.
- Retarget `check_file_table` (line 179) and `check_template_rows` (line 192) to the `## Files of this skill` table of `SKILL.md`, reading the first (path) cell of each row only; keep the existing failing cases (unlisted file, listed file gone, a template row dropped, a fifteenth template, a template gone) repointed at `SKILL.md`, and add one that empties a Loaded or used cell. The run and state table of `refs/files.md` is no longer part of the folder check; keep a test that a file named only there is not a skill file.
- Add `check_steps_refs`: every ref the Steps table names exists and is a row of the Files table with the same step names; for a ref with no step row (`refs/errors.md`, `refs/files.md`) the Files cell holds its load rule; when a ref's first line names steps they equal the Steps table (a range such as `# S6 to S8:` counts as every step in it). Failing cases: point a step at `refs/missing.md`; change the step in one Files row; change the step in one ref's first line; empty the load rule of `refs/errors.md`.
- Extend `check_error_codes` (line 211): read the Codes column of the `## Error handling` rows only (so the lead sentence's mention of `E-CLK-NOT-A-PERSON-SESSION` does not count), each code exactly once, a Codes cell may say none, that set equals the codes of `refs/errors.md` and `data/error-codes.json` as sets, each `refs/errors.md` row has five cells equal to the data (Told included), and the check that no code appears elsewhere in the skill stays. Failing cases that delete a section expect `ValueError`. Add failing cases: drop a code from the matrix, list one code in two rows, change one told sentence in the ref, add a code to the data only.
- Add `check_lead_sentence`: `## Error handling` holds the rule for a stop (found by its opening words, which the test pins), the rule in `## Rules` that begins "Read a ref only when its step starts" also names `refs/errors.md` at any stop (found by that text, not by a line number), and the `refs/errors.md` row of the Files table says "any stop". Failing cases: delete the lead sentence; delete "any stop" from the rule or from the row.
- Add `check_not_built`: `refs/approve.md` and `refs/apply.md` keep their "not built in this version" wording and do not tell the session to run a write. Failing case: remove that wording from one of them.
- Turn count asserts into set checks against the named lists: `CODE_COUNT = 32` (lines 50, 214 to 216, 691, 700), `assert len(TEMPLATES) == 14` (line 72), the class A "exactly two" (lines 268 to 271 and 771 to 774), the class P "exactly one" (line 293), and the "not the fourteen" failing case (lines 641 to 652, which is the same "a fifteenth template" case named above: reword it to "a name not on the list fails"). Keep every protection that exists: stub-first, no literals, no Orca commands, no wide dash or write verb, no source-tree path, owner files never read by the session, standard-library imports, token name only in the client, planning names only where allowed, no ignore rule hiding a file, and the seven imports from `tests/skills/test_iteration_plan_protocol.py`.

Acceptance criteria:
- No constant, function, test or comment of the file limits or measures the length of a skill text file; `git grep -n -E "MAX_SKILL_LINES|MAX_REF_LINES|MAX_SCAFFOLD_REF_LINES|check_sizes|_lines\(" tests/skills/test_iteration_clickup_protocol.py` prints nothing.
- Each new or retargeted `check_*` has a positive test on `SKILL_DIR` and at least one failing test that breaks one thing in a temporary copy and expects the check to fail; `uv run pytest tests/skills/test_iteration_clickup_protocol.py -q` passes under the env guard.
- `tests/skills/test_iteration_plan_protocol.py` is not modified (`git diff --stat` shows no change to it) and `uv run pytest tests/skills/test_iteration_plan_protocol.py -q` still passes.

## Task 6: Retarget the command test from size to structure

Depends on: Task 4

Edit `tests/commands/test_iteration_clickup_command.py` (535 lines). Follow revised-design.md sections 3.10 and 4.5.

- Delete `MAX_LINES = 100` (line 78), the line-count assert in `check_text_rules` (line 223 onward; the other rules stay: no source path, no wide dash, no Unattended section, no literal) and the long-file case `"\n" + "x\n" * 100` (line 502) in `test_an_unattended_section_a_source_path_a_literal_a_dash_or_a_long_file_fails` (defined at line 505).
- Rename `test_size_dashes_worker_rule_and_no_literal` (line 282) and the test at line 505 so no name says "size" or "long_file".
- Add `"Examples"` to `SECTIONS` (line 21) after `"Usage"`; `check_section_order` (line 141) then requires the order Triggers, Usage, Examples, Outputs, Boundaries, Activation, the STOP rules heading, Related Commands. Failing cases: drop `## Examples`; move it after Activation.
- Add `check_examples`: every line of the Examples text block starts `/sc:iteration-clickup` and is one start form (exactly one of `--plan-run`, `--resume`, `--status`; only flags in `USAGE_FLAGS`; no flag in `REMOVED_FLAGS`; `--iteration` and `--previous` only with `--plan-run`; `--refresh` and `--take-over` only with `--resume`), and `check_text_rules` applies to the block too. Failing cases: an example with `--unattended`; one with two start forms; one with `--refresh` beside `--plan-run`.
- Turn the usage block "exactly 3 lines" assert (lines 164 to 165 and the case at 413) into a set check against `TABLE_FORMS`.
- Keep the two imports from `tests/skills/test_iteration_plan_protocol.py` (`DENY_BRANCHES`, `DENY_NAMES`).

Acceptance criteria:
- `git grep -n -E "MAX_LINES|long_file|more than 100 lines" tests/commands/test_iteration_clickup_command.py` prints nothing and no test name says "size".
- `uv run pytest tests/commands/test_iteration_clickup_command.py -q` passes under the env guard, including each new failing case.

## Phase 4: Design text, the published page and the guide entry

## Task 7: Apply the revised design wording to the tracked design copy

Edit `.dev/brainstorms/20261210-iteration-clickup-skill/design-spec.md` (1,441 lines; the copy tracked on this branch). Apply, block by block with the Edit tool, the wording of revised-design.md section 3 (never rewrite the file wholesale):

- Line 67, row D2: replace with the text of 3.1.
- Line 126: after the DV-R8 entry add the DV-R9 entry of 3.12 (section 2, revision entries).
- Line 132, the "Command file" row of section 3: replace with 3.5 (remove ", at most 100 lines," and the coordinator test line-count clause; add `## Examples` after `## Usage`) and add the new command section text of 3.5 where the design lists the command.
- Lines 191, 193, 194 (layout block): replace with 3.6.
- Line 216, the "Size limits" paragraph: replace the whole paragraph with 3.7, retitled "Size", with the "Where text goes" paragraph.
- Line 227, the router paragraph: replace with 3.8, which also drops the "about 84 lines" count.
- Lines 244 and 245 (ref rows of `refs/errors.md` and `refs/files.md`): reword per 3.9.
- Line 792, second sentence, and line 1319 (R20 row): reword per 3.9.
- Lines 1248 and 1249 (the two test rows of section 16): replace per 3.10, and add the rule of 3.11 under the test table.
- Lines 1306 (R7), 1308 (R9) and 1311 (R12): replace per 3.2, 3.3 and 3.4.
- Line 1325 ("What is copied from the model skills"): edit per 3.13 (new coordinator wording; delete ", a 127-line router" from the closeout sentence).
- Section 18, add the C-1b row of 3.13 after the C-1 row (line 1337).
- Line 1414, the UNVERIFIED row of section 19: replace with the row of 3.13.
- Line 237, the `refs/rollover.md` row of the ref table (it reads "S2 (outcomes), S7 (writes)"): make it say S2 and S4 (outcomes and the review file `preview` writes) and S7 (writes, built in a later increment), so it agrees with the S4 row of `SKILL.md`. This line is not in the revised design's blocks; it is added because the design would otherwise contradict the built Steps table. The `refs/handmade.md` row (line 238, S2 and S8) stays as it is: the revised design keeps `handmade.md` at S2 only in the built version, and the line 3 of that ref says so.

Acceptance criteria:
- `git grep -n -E "at most (127|60|100) lines|command 100|127 lines|127-line|200-line|each ref 60|about 84 lines" -- .dev/brainstorms/20261210-iteration-clickup-skill/design-spec.md` prints nothing, and the new text sets no size limit anywhere: the only numbers it holds are the 32 codes, the 14 templates, the 64 KB input bound of section 13.6 and line references.
- `git diff --stat` shows only this file changed in the design folder for this task, only the blocks listed changed, and no path outside this repository is named by the new text (the coordinator's correction is cited by date and meaning only).

## Task 8: Patch the published design page in place

Depends on: Task 7

Edit `docs/designs/sc-iteration-clickup.md` (1,439 lines, the scrubbed copy of the design). Apply the same blocks as Task 7 with the Edit tool, one block at a time, using the page's own line numbers, which are the design's less two (65, 124, 130, 189, 191, 192, 214, 225, 242, 243, 790, 1246, 1247, 1304, 1306, 1309, 1317, 1323, 1335, 1412, and 235 for the `refs/rollover.md` row of Task 7). Never copy `design-spec.md` over the page: the page left out the grounding line and the personal names and replaced the real ClickUp ids with invented values, and a re-copy would put them back. Where the design wording and the page wording differ only by those scrubs (for example "the owner" in place of a personal name), keep the page's form. The new text names no person.

Acceptance criteria:
- `git grep -n -E "MAX_SKILL_LINES|MAX_REF_LINES|MAX_SCAFFOLD_REF_LINES|MAX_LINES|at most (127|60|100) lines|command 100|127 lines|127-line|200-line|each ref 60|about 84 lines" -- docs/designs/sc-iteration-clickup.md` prints nothing.
- `git diff -U0 docs/designs/sc-iteration-clickup.md` shows only the blocks of Task 7, and no real ClickUp, list, field, workspace or user id and no personal name appears in the added lines (the same invented-value rule as the rest of the page).

## Task 9: Delete the cap from the developer guide entry

Edit `docs/developer-guide/SuperClaude-Developer-Guide-Commands-Skills-Agents.md` line 712 (the entry "`sc-iteration-clickup-protocol` skill backs the `/sc:iteration-clickup` command. It is a router `SKILL.md` (at most 127 lines) with one ref per step, ..."): delete the words " (at most 127 lines)" and change nothing else in the file (the guide's own size guidance at lines 53, 54, 686 and 703 stays).

Acceptance criteria:
- `git grep -n "at most 127 lines" -- docs/developer-guide/SuperClaude-Developer-Guide-Commands-Skills-Agents.md` prints nothing, and `git diff -U0` of the file shows exactly that one line changed.

## Phase 5: Sync

## Task 10: Copy the source into `.claude/` and confirm the two trees agree

Depends on: Task 1, Task 2, Task 3, Task 4, Task 5, Task 6, Task 8, Task 9

Run `make sync-dev` so the gitignored copy under `.claude/` matches `src/superclaude/` (skill folder `sc-iteration-clickup-protocol` and the command), then `make verify-sync`, `make lint-architecture` and the ruff check and format check of the project with the pinned version on the two edited test files.

Acceptance criteria:
- `make verify-sync` exits 0 and `make lint-architecture` prints no error; `uv run ruff check` and `uv run ruff format --check` on the two edited test files report nothing to change.
- `git status --short` lists no path under `.claude/` as staged, and `git grep -n -E "MAX_SKILL_LINES|MAX_REF_LINES|MAX_SCAFFOLD_REF_LINES|MAX_LINES|at most (127|60|100) lines" -- tests/skills/test_iteration_clickup_protocol.py tests/commands/test_iteration_clickup_command.py docs/designs/sc-iteration-clickup.md docs/developer-guide/SuperClaude-Developer-Guide-Commands-Skills-Agents.md src/superclaude/skills/sc-iteration-clickup-protocol src/superclaude/commands/iteration-clickup.md` prints nothing.
- Under the env guard, `uv run pytest tests/skills/test_iteration_clickup_protocol.py tests/commands/test_iteration_clickup_command.py tests/skills/iteration_clickup tests/skills/test_iteration_clickup_return_contract.py tests/skills/test_iteration_plan_protocol.py tests/commands/test_iteration_plan_command.py tests/commands/test_frontmatter_delimiters.py tests/skills/test_turn_end_marker.py tests/skills/test_worker_contract.py -q` passes, with its output saved to `./artifacts/t10-tests.log`.
