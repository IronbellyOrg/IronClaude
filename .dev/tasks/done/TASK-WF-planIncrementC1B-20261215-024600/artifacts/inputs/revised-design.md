# Revised design: the /sc:iteration-clickup skill without an invented size limit

Grounding: index_state: fresh; checked_at 2026-12-15T02:40:04Z; worktree_root `/home/coder/workspaces/worktrees/IronClaude/iteration-clickup-build-c1`; codegraph tools used: `codegraph_status`, `codegraph_node` (file outline of the protocol test), `codegraph_callers` (`check_sizes`, `check_error_codes`); every cited line was read in a file.

Status: DESIGN ONLY (written 15 Dec 2026 by `/sc:design --unattended`). Nothing is built, no build worktree, branch or ledger was touched. Input: `brainstorm/merged-requirements.md` (the analysis, the evidence and the full reasoning; read it for the why). Original design this revises: `.dev/brainstorms/20261210-iteration-clickup-skill/design-spec.md` (called DESIGN; 1,441 lines; the copy tracked on the C-1 branch is byte-identical).

Which file governs: for the wording of the changes, THIS file. `merged-requirements.md` section 5 holds the same blocks with the same numbering; where the two differ (section 2 of this file lists the differences), this file wins.

## 1. What this design changes and what it keeps

The owner's order (15 Dec 2026): the size caps in the iteration skills are made up; remove them; follow the SuperClaude guidelines and the exemplar skills; invent no replacement limit.

| Part of DESIGN | Decision |
|---|---|
| D2 (line 67) | replaced (section 3.1): no size; `SKILL.md` holds the protocol sections, one ref per step group holds the how |
| R7 (line 1306), R9 (1308), R12 (1311) | replaced (3.2 to 3.4) |
| Section 3, command row (line 132) | `## Examples` added, size removed (3.5) |
| Section 4: layout (191, 193, 194), "Size limits" paragraph (216), router paragraph (227) | replaced (3.6 to 3.8) |
| Section 4: ref table rows (244, 245) | `refs/errors.md` row keeps its job and gains "read at any stop"; `refs/files.md` row says run and state files only (3.9) |
| Section 11 (line 792), R20 (1319) | "codes live in three places" now means the Error handling matrix in `SKILL.md`, `refs/errors.md` and the data file; the Codes column of the matrix is what is compared (3.9) |
| Section 16: the two size rows (1248, 1249) and one new rule | replaced and added (3.10, 3.11) |
| Section 2: revision entry DV-R9 | added (3.12) |
| Lines 1325 and 1414, section 18 | edited and one row added (3.13) |
| Every other D-number and R-number, section 5 to 15 | unchanged |

The three tables the cap pushed out of `SKILL.md` come back (the Files table, the Error handling matrix, the told sentences in `refs/errors.md`), the command gains Examples, and the tests check structure instead of size. Scripts, templates and the other ten refs stay as built; the data file changes in five told sentences (section 4.4).

## 2. Differences from merged-requirements.md (this file governs)

1. `refs/rollover.md` is read at S2 and S4 (and S7 when C-3 builds it): the Steps table row for S4 gains `refs/rollover.md`. The merged spec left the choice open ("decide from what each verb's output needs"); the file's own line 3 says "Read at S2 ... and again at S4", and the `preview` verb writes the run's `rollover.md`, so the S4 reading is real. `refs/handmade.md` stays at S2 only (its line 3 says so).
2. Five told sentences are reworded, not four: the merged spec's four (`E-CLK-PLAN-NOT-READY`, `E-CLK-RATE-LIMITED`, `E-CLK-UNMAPPED-MATCH`, `E-CLK-DUPLICATE-FOUND`) plus `E-CLK-AMBIGUOUS` (`data/error-codes.json:177`: "say which one to keep with an adopt answer"), because `SKILL.md:58` already says an adopt answer cannot be recorded in this version, and the Told column would copy the promise word for word.
3. `check_error_codes` exists in three modules (`tests/skills/test_iteration_clickup_protocol.py:211`, `tests/skills/iteration_clickup/test_data_files.py:123`, `tests/skills/test_iteration_plan_protocol.py:254`). The extended check keeps its name in the protocol test only; the other two are not touched by C-1b.
4. `check_sizes` has four callers and all four are tests that are deleted (`test_iteration_clickup_protocol.py:474, 582, 588, 598`), so nothing else depends on it.

## 3. The revised wording, block by block

All line numbers are DESIGN line numbers. No block names a path outside this repository: the coordinator's correction is cited by its date and meaning only. No block sets a size rule; the numbers that appear are the closed lists (32 codes, 14 templates), the 64 KB input bound of section 13.6 and line references.

### 3.1 D2 (line 67), replace the whole row

> | D2 | One thin command and one protocol skill: a `SKILL.md` that holds the protocol (what a session needs on every run, in the sections the model skills share), one ref per step group that holds the how of that step and is read only when the step starts, one standard-library driver `scripts/iterclick.py` with modules in `scripts/lib/`, run as `uv run --no-project python "<skill base>/scripts/iterclick.py" <verb> --run <run dir>` (installed copy first, project copy second) | The pattern of PLAN-DESIGN D13 without its size numbers, of `sc-issue-protocol` (`SKILL.md` line 102, read), `sc-closeout-protocol` and `sc-coordinator-protocol`, and the refs pattern of the developer guide (`docs/developer-guide/SuperClaude-Developer-Guide-Commands-Skills-Agents.md` lines 682 to 688: refs loaded on demand per wave, `SKILL.md` says when to load each). No size is set: the guide's figures are guidance and no repository-wide test applies them to a skill | seed brief question 1 |

### 3.2 R7 (line 1306), replace the row

> | R7 the command owns the interface, no protocol logic, `## Activation` | fixed sections in the order of section 3, with `## Examples`, and no protocol logic | command test |

### 3.3 R9 (line 1308), replace the row

> | R9 size is guidance, not a test | the design sets no size limit for the command, `SKILL.md` or a ref; the developer guide's figures (`docs/developer-guide/SuperClaude-Developer-Guide-Commands-Skills-Agents.md` lines 53, 54, 686, 703, 1211 and 1212) are read as guidance; the one repository-wide check, `make lint-architecture`, covers command files only and applies to this command as to every command | `make lint-architecture` in CI; the structure checks of the protocol and command tests (section 16) |

### 3.4 R12 (line 1311), replace the row

> | R12 refs hold the HOW, one per step group, loaded lazily; `SKILL.md` declares when each is read | one ref per step group (section 4), each as long as its step needs and read only at its step; the Steps table of `SKILL.md` names the ref of each step; its Files table names every file of the folder, both ways against the folder, with the step that loads each ref, and for a ref read outside the step table its load rule (`refs/errors.md` at any stop; `refs/files.md` at S0 and `--status`; `refs/return-contract.md` also at every stop of a `--plan-run` start; `refs/import.md` at S0 only when a receipt is waiting); the two tables name the same steps | protocol test |

### 3.5 Section 3, the "Command file" row (line 132)

Remove ", at most 100 lines," and, from the last column, "the size and text rules of `tests/commands/test_coordinator_command.py` lines 93 to 98". Add `## Examples` after `## Usage`. New row:

> | Command file | `src/superclaude/commands/iteration-clickup.md`, no protocol logic. Parts in order: frontmatter (the file opens with `---`), a title line `# /sc:iteration-clickup: Build and settle an iteration's ClickUp items`, two sentences saying what it does and that it is for a person or a coordinator on the person's recorded authorization and never a worker, `## Triggers`, `## Usage` (the three start forms and the flags table below), `## Examples` (start forms the built version accepts, with placeholder values; the first is the call the planning skill's wave 13 makes), `## Outputs`, `## Boundaries` (Will and Will Not), `## Activation`, `## STOP rules (checked after Activation)`, `## Related Commands` | the order of `src/superclaude/commands/coordinator.md` (75 lines, read) plus a Usage flags table as `sweep.md` has and an Examples section as `closeout.md` lines 44 to 50 has; `tests/commands/test_frontmatter_delimiters.py` (every command opens with `---`); the text rules of `tests/commands/test_coordinator_command.py` lines 95 to 98, not its line count at line 94, which is that command's own |

The new command section (text for the build to use):

````text
## Examples

```text
/sc:iteration-clickup --plan-run <absolute planning run dir> --iteration <iteration id>
/sc:iteration-clickup --plan-run <absolute planning run dir> --iteration <iteration id> --previous none
/sc:iteration-clickup --resume <run id> --refresh
/sc:iteration-clickup --status <run id> --config <path>
```

The first line is the call the planning skill's wave 13 makes.
````

C-2 adds a `--resume` example carrying the push approval line once S5 exists; C-3 adds the rollover and hand-made lines.

### 3.6 Section 4, layout block (lines 191, 193, 194)

> `src/superclaude/commands/iteration-clickup.md      thin command (section 3)`
> `  SKILL.md                     the protocol: files table, rules, steps, waits, result block, error handling, Will Do, Will Not Do`
> `  refs/                        one ref per step group, read only when its step starts`

### 3.7 Section 4, the "Size limits" paragraph (line 216), replace the whole paragraph, retitled "Size"

> **Size.** This design sets no limit on the length of the command, `SKILL.md` or any ref, and no test of this skill limits the length of a skill text file. Each file is as long as the job it does needs. The developer guide (`docs/developer-guide/SuperClaude-Developer-Guide-Commands-Skills-Agents.md`) gives size figures for a command, a skill, `SKILL.md` and a ref (lines 53, 54, 686, 703, 1211 and 1212); they are guidance, and no test in the repository applies them to every skill. The one repository-wide size check is `make lint-architecture`, which runs in CI and looks at command files only; it applies to this command as to every command, and this skill's tests do not repeat it. Limits that the scripts enforce on their input at run time are not size rules of the skill and stay: the team file's 64 KB bound (section 13.6) and the page limit `max_pages` with `E-CLK-PAGE-CAP`. The alignment with the model skills is about which sections a file holds and where text goes, not about those skills' own test practice: the size caps in the coordinator's and git's tests are theirs. The tests check structure instead (section 16): the headings of `SKILL.md`, its Files table against the folder, its Steps table against its Files table, and its Error handling table, `refs/errors.md` and `data/error-codes.json` against each other.
>
> **Where text goes.** `SKILL.md` holds what a session needs on every run: the files table, the rules, the steps with the ref each one loads, the waits, the result block, the error handling table and the boundaries. A ref holds what only one step needs, and is read when that step starts; `refs/errors.md` is read at any stop. A table that scripts read as data lives in `data/`, and the same table is shown in the ref or the matrix where a reader needs it, with a test that compares the two both ways, so a copy cannot drift.

### 3.8 Section 4, the router paragraph (line 227), replace the whole paragraph

> **The protocol file** (`SKILL.md`, called the router in earlier text) holds, in order: frontmatter (`name: sc:iteration-clickup-protocol`, the description, `allowed-tools` above); the title and a short purpose paragraph; `<skill base>`; `## Files of this skill` (a table of path and "Loaded or used" for every file of the folder except `SKILL.md`, compared with the folder both ways by the protocol test; for each ref it names the step that loads it, and for a ref read outside the step table its load rule); `## Rules` (check first for a worker run and stop with `E-CLK-NOT-A-PERSON-SESSION`; run only driver verbs; read a ref only when its step starts, and `refs/errors.md` at any stop; never Read `preview.md`, `rollover.md`, `handmade.md`, `texts.md` or the prompt file, relay their paths; never print, store or pass the token; start the worker only after `texts --prepare` printed `ok` (the planning skill's preflight passed and the pointer file is written), with the agent name that line prints; every class A file is a stub before any content); `## Steps` (the start forms and the step table S0 to S9: step, verb, ref, one line); `## The three waits`, each with its `DECISION NEEDED:` line in the same block; `## Result block` (the block, the outcomes and the contract file; the form is in `refs/return-contract.md`); `## Error handling` (first the rule for a stop: when the block's `stop` is a code of kind `stop` and its `waits` list is empty, read `refs/errors.md`, print the code's told sentence with the detail the `ITERCLICK` line shows for it, then relay the block unchanged and last; a block whose `waits` list is not empty follows the wait rule; a block whose `stop` is null is reported as an unexpected end; then a table of scenarios: the codes, and what the session does; each of the 32 codes appears once in its Codes column and no other code does; the usage-stop row names none; a row says where a code's kind differs on a `--plan-run` start, at S2 or at S9; the full table with each code's exit, kind, steps and the sentence the person is told is `refs/errors.md`, which also points to the plan-run and S9 variants kept in the data); `## Will Do`; `## Will Not Do`. The file is as long as these sections need. The 32 codes appear in three places, `SKILL.md`, `refs/errors.md` and `data/error-codes.json`, and a test compares them in both directions (PLAN-DESIGN rule R20); the told sentence of each code appears in `refs/errors.md` and in the data file, and the test compares those cell by cell.

Note for whoever writes the text: the skill text may not hold the words `gh api` or `gh pr` (the write-verb scan of `tests/skills/test_worker_contract.py`), so GitHub is described as "read through `lib/gh_read.py`". Nor may it hold the turn-end marker words (`tests/skills/test_turn_end_marker.py:30-41`, for example "approve the plan") without a `DECISION NEEDED:` line near them.

### 3.9 Section 4 ref rows (lines 244 and 245), section 11 (line 792), R20 (line 1319)

- Line 244, `refs/errors.md`: read "at any stop"; holds the table of the 32 codes (code, exit, kind, steps) and a Told column, the sentence the person is told, equal cell by cell to `told` in `data/error-codes.json`; keeps its pointer to the plan-run and S9 variants in the data.
- Line 245, `refs/files.md`: read at S0 and `--status`; holds the run and state files table only. The skill-folder table is in `SKILL.md`.
- Line 792, second sentence: "The codes live in three places, compared both ways by `test_iteration_clickup_protocol.py` (PLAN-DESIGN rule R20): the Codes column of the `## Error handling` table of `SKILL.md`, `refs/errors.md` (code, exit, kind, steps, told), and `data/error-codes.json` (one object per code: `code`, `exit`, `kind`, `steps`, `meaning`, `told`, and for seven codes a second field), whose `exit` and `kind` the scripts read."
- R20 row: "32 codes in the Codes column of the Error handling table of `SKILL.md` (each once), in `refs/errors.md` and in `data/error-codes.json`, both ways; the told sentence of each code in `refs/errors.md` equals the data".
- Steps table (built `SKILL.md:39-50`): the S4 row names `refs/preview.md` and `refs/rollover.md`.

### 3.10 Section 16, the two size rows (lines 1248 and 1249)

Row 1248 (command test): remove "at most 100 lines,"; add "(with `## Examples` after `## Usage`)" after "section order"; add, after "Boundaries equal the skill's Will Do and Will Not Do word for word;", the clause "every line of the Examples block is one start form of the flag table (exactly one of `--plan-run`, `--resume` and `--status`, only flags of the table, no removed flag, `--iteration` and `--previous` only with `--plan-run`, `--refresh` and `--take-over` only with `--resume`);".

Row 1249 (protocol test): replace the text from its start up to "every class B template", and delete the later clause "the 32 codes in `SKILL.md`, `refs/errors.md` and `data/error-codes.json` both ways;". The rest stays word for word, with this new start:

> | `tests/skills/test_iteration_clickup_protocol.py` | `SKILL.md` has the headings `## Files of this skill`, `## Rules`, `## Steps`, `## The three waits`, `## Result block`, `## Error handling`, `## Will Do` and `## Will Not Do`, each once and in that order; `name: sc:iteration-clickup-protocol` and the exact `allowed-tools` of section 4; the path cells of the Files table of `SKILL.md` equal the folder both ways and no Loaded or used cell is empty, its template rows the fourteen named templates of section 4 (among them `item-parent.md`, `item-subtask.md` and `probe-results.md`); every ref the Steps table names exists and is a row of the Files table with the same steps, and every ref without a step row has its load rule there; the 32 codes in the Codes column of the Error handling table of `SKILL.md` (each once), in `refs/errors.md` and in `data/error-codes.json` both ways, and the told sentence of each code in `refs/errors.md` equal to the data; the Error handling section holds the rule for a stop; `refs/approve.md` and `refs/apply.md` keep their "not built" wording; no test limits the length of a skill text file, and the closed lists are compared by name, not counted; every class B template ... (unchanged from here)

### 3.11 Section 16, a rule to add under the test table

> **How the size checks were replaced.** A size check of a skill text file is deleted, not swapped for another number. Its place goes to checks that each part exists, sits in the right place and agrees with the folder and the data: the headings of `SKILL.md` in order, the Files table against the folder, the Steps table against the Files table, the codes of the Error handling table against `refs/errors.md` and `data/error-codes.json` with the told sentences cell by cell, the rule for a stop, the "not built" wording of the two scaffolds, and the Examples block against the flag table. Closed lists (the codes, the templates) are compared by name, not counted. Every check keeps the existing pattern: a function `check_*`, a positive test on the skill, and a paired failing test that breaks one thing in a temporary copy and expects the check to fail.

### 3.12 Section 2, revision entry after DV-R8 (line 126)

> - **DV-R9. No size limit on a skill text file anywhere in this design, and the three tables the limit pushed out of `SKILL.md` come back.** D2, R7, R9, R12, the command row of section 3, the layout of section 4, its paragraph on size, its router paragraph, the two test rows of section 16 and the UNVERIFIED row of section 19 gave a line limit to the command, to `SKILL.md` and to each ref, and the router paragraph put the file table in a ref and listed the error codes by name so the router would fit. This revision removes every one of those limits, puts the Files table and an Error handling table into `SKILL.md`, shows each code's told sentence in `refs/errors.md`, which the session reads at any stop and prints from, adds `## Examples` to the command, and has the tests check structure instead of size. The limits the scripts enforce on their input at run time (the team file's 64 KB bound, the page limit) are not size rules and stay. Why: the limits were the sizes of two other skills; a coordinator brief called them a ceiling, and on 14 December 2026 the coordinator withdrew that: there is no size ceiling, and size is judged by what the job needs. No repository rule requires them. The developer guide gives its size figures as guidance only, asks for an error handling matrix (line 1250) and lists examples as part of a command (lines 53 and 1211). The owner ordered the invented limits removed on 14 December 2026. The brainstorm files that carry the old wording (`brainstorm/merged-requirements.md`, `design-parts/`, the adversarial variants) are the record of how the design was reached and are not edited; this entry supersedes them.

### 3.13 The remaining places

- Line 1325 ("What is copied from the model skills"): from `sc-coordinator-protocol`, write "the `SKILL.md` with its Files table, a step table and an Error handling table" in place of "the router `SKILL.md` with a file table pointer and a step table", and replace "not its Orca table or its 200-line cap" with "not its Orca table". From `sc-closeout-protocol`, delete ", a 127-line router".
- Line 1414 (the UNVERIFIED row of section 19) becomes: `| Whether the installed Claude Code names the worker tool Task or Agent; which line of the developer guide gets the entry | the tool list, registration item 9 | the first build reports each |`
- Section 18, one row after the C-1 row: `| C-1b Scale alignment of C-1 | edits to SKILL.md (Files table, Error handling table with its rule for a stop, lines 9, 20 and 27), refs/errors.md (Told column), five told sentences in data/error-codes.json, refs/files.md, line 3 of refs/rollover.md, the S4 row of the Steps table, the command's Examples, the protocol, command and data tests, the design page and the developer guide entry | C-1's plan run ended (its package in .dev/tasks/done/) | the checks of section 16 pass and no test limits the length of a skill text file; make verify-sync; make lint-architecture | none |`

## 4. The revised shape of the built skill (what C-1b makes)

### 4.1 `SKILL.md`, section by section

1. Frontmatter (unchanged). Opening paragraphs (line 9 is rewritten to name the sections the file now holds).
2. `## Files of this skill`: table Path, Loaded or used; one row per file or group (13 refs, `scripts/iterclick.py`, the `scripts/lib/` modules, 14 templates, 4 data files). Path cells hold paths only. Load cells: intake.md S0; import.md "S0, only when a receipt is waiting"; read.md S1; derive.md S2; rollover.md "S2 and S4"; handmade.md S2; texts.md S3; preview.md S4; approve.md S5 (not built); apply.md S6 to S8 (not built); return-contract.md "S9 and every stop of a `--plan-run` start"; errors.md "any stop"; files.md "S0 and `--status`". Owner-file names (`preview.md`, `rollover.md`, `handmade.md`) carry the `refs/` or `templates/build/` prefix. The `lib/gh_read.py` row says "reads GitHub".
3. `## Rules` (line 20 gains "and `refs/errors.md` at any stop"; line 21 is kept word for word, five never-Read names).
4. `## Steps` (the S4 row gains `refs/rollover.md`).
5. `## The three waits` (unchanged), then `## Result block` (heading unchanged; "return contract" already names the contract file in this skill).
6. `## Error handling`: the rule for a stop (3.8), then the eleven-row matrix (Scenario, Codes, What the session does). Row 1 `E-CLK-NOT-A-PERSON-SESSION`; row 2 usage stops, codes "none"; rows 3 to 11 as in `brainstorm/merged-requirements.md` section 4.3, which lists the codes of every row (1, 0, 2, 7, 4, 1, 4, 2, 2, 6, 3 = 32) and the source line to write each row's "what the session does" from.
7. `## Will Do`, `## Will Not Do` (unchanged).

### 4.2 `refs/errors.md`

Five columns: Code, Exit, Kind, Steps, Told. Intro line 3 says the ref now shows the told sentence and that the meaning and the plan-run and S9 variants stay in the data file (the phrase "plan-run and S9 variants" stays: seven codes carry a second field, `data/error-codes.json:3`, pinned by `test_data_files.py:60-68`).

### 4.3 The lead sentence (the rule for a stop)

No script prints a told sentence: the driver starts every block with an empty `escalations` (`scripts/iterclick.py:908`) and reads only `exit` and `kind` of the data. So the rule is written for the session: for a stop-kind code with empty `waits`, read `refs/errors.md`, print the code's told sentence as one line, add the detail the `ITERCLICK` line gave for it, relay the block unchanged and last; a block with `waits` follows the wait rule (the `DECISION NEEDED:` line ends the message); a null `stop` is reported as an unexpected end; an unreadable ref is said and the block relayed. Usage stops and `E-CLK-NOT-A-PERSON-SESSION` print no block.

### 4.4 Five told sentences to reword (data and Told column)

| Code | Data line | Problem | New words must |
|---|---|---|---|
| `E-CLK-PLAN-NOT-READY` | 61 | "finish or approve the plan" matches the turn-end marker pattern (`tests/skills/test_turn_end_marker.py:34`) | say "finish the plan and get it approved" |
| `E-CLK-RATE-LIMITED` | 159 | "the same approval still holds", but the code fires at S0 and S1 | drop that sentence |
| `E-CLK-UNMAPPED-MATCH` | 234 | promises an adopt answer; this version answers every ruling but the iteration key with "not built" | drop the adopt answer, keep "import its receipt" |
| `E-CLK-DUPLICATE-FOUND` | 266 | says "adopt answer"; the S9 ref says the person closes the extra task by hand with a comment | say that, keep "Nothing is deleted" |
| `E-CLK-AMBIGUOUS` | 177 | says "say which one to keep with an adopt answer"; `SKILL.md:58` says an adopt answer cannot be recorded in this version | say the person settles the tasks in ClickUp |

The data test checks that each sentence exists, not its words (`tests/skills/iteration_clickup/test_data_files.py:58, 161`); the cell compare of the protocol test checks that the column equals the data.

### 4.5 Tests

Deleted: `MAX_SKILL_LINES`, `MAX_REF_LINES`, `MAX_SCAFFOLD_REF_LINES`, `SCAFFOLD_REFS` (protocol test 44 to 47); `check_sizes` (158) and its four tests (474, 582, 588, 598), its only callers; the helper `_lines` (575); in the command test `MAX_LINES` (78), the assert (224) and the long-file case (502). Renamed: the command tests at 282 and 505 so no name says "size" or "long_file". Added or retargeted (each with a paired failing case): `check_headings`, `check_file_table` and `check_template_rows` (read the path cell of the `SKILL.md` Files table), `check_steps_refs` (Steps table, Files table and a ref's first line name the same steps; a ref with no step row has its load rule), `check_error_codes` (reads the Codes column only; five-cell rows; a missing section raises `ValueError`, not `AssertionError`, because the planning module's `_section` uses `text.index`), `check_lead_sentence`, `check_not_built` (the two scaffolds), the command `SECTIONS` list with Examples, and `check_examples` (each example line is one start form of the flag table). Count asserts that fail a valid addition (`len(TEMPLATES) == 14`, `CODE_COUNT`, class A "exactly two", class P "exactly one", the usage block "exactly 3 lines", the per-kind counts of `test_data_files.py:69`) become set checks against the named lists. Protections that stay unchanged: stub-first, the token-never-leaks test, the no-write test, the return-contract tests, the API-fact tests, the 64 KB and `max_pages` guards.

## 5. How to apply it (C-1b)

- The C-1 plan is not revised: the plan executor stops with `E-PLAN-CHANGED` (`sc-implement-protocol/SKILL.md:50`). C-1b is a new small increment with its own plan (more than five edits across more than one source file, so a written plan is mandatory).
- Start signal: the C-1 package sits in `.dev/tasks/done/`. Read on 15 Dec 2026 at 02:40 UTC: it does (`TASK-WF-buildIncrementC1-20261214-150147` under `done/`, ledger ends `FINAL: pass`), the work is committed (a094a4ff2, aa3a0d3c6) and pushed, and no pull request exists yet for `clayphi/iteration-clickup-build-c1` (`gh pr list` returned none).
- Way 1 (recommended): run C-1b on the same branch before the C-1 pull request opens; one pull request through `/sc:pr-submit --monitor 3` carries both. Way 2: if the C-1 pull request opens first, C-1b is its own branch from `integration` after the merge; never a pull request stacked on another's branch.
- C-1b task order: (1) make the two copies of the design identical again, patch `docs/designs/sc-iteration-clickup.md` block by block in place (its lines 65, 130, 189, 191, 192, 214, 225, 1246, 1247, 1304, 1306, 1309, 1323, 1335 and 1412 carry or sit beside the cap words; the page's line is the design's line less two for the blocks above) and delete " (at most 127 lines)" from `docs/developer-guide/SuperClaude-Developer-Guide-Commands-Skills-Agents.md:712`; never re-copy the page, because its real ids were scrubbed; (2) `SKILL.md`, `refs/files.md`, line 3 of `refs/rollover.md`; (3) `refs/errors.md` and the five told sentences; (4) the command's Examples and its test list; (5) the test files; (6) `make sync-dev` and the gates. C-1b's plan records that task 29's "over-long ref" criterion of C-1 is superseded.
- Acceptance (each a command with a result): the ClickUp and planning protocol and command tests, `tests/commands/test_frontmatter_delimiters.py` and `tests/skills/test_turn_end_marker.py` pass together (run the planning tests too, the ClickUp tests import nine names from the planning test module); `make verify-sync` exits 0; `make lint-architecture` shows no error; `git grep -n -E "MAX_SKILL_LINES|MAX_REF_LINES|MAX_SCAFFOLD_REF_LINES|MAX_LINES|at most (127|60|100) lines"` over the two test files, the design page, the developer guide, the skill folder and the command finds nothing; a diff of the design page shows only the blocks above; nothing under `.claude/` is staged and every file under `.dev/tasks/` is staged.
- Ranked risks: (1) the design page and the guide entry carry the caps until C-1b patches them; (2) the planning skill's own alignment changes the shared test module (it must keep `_section(text, start, end)` and the nine names the ClickUp tests import); (3) exact lists becoming accidental ceilings.
- Backlog candidate, not part of C-1b: the driver puts the told sentence in `escalations` on an ordinary stop (`scripts/iterclick.py:908`); the lead sentence and its check are then deleted. Also open for the owner: whether to restore the paragraph on the planning read contract `iteration-plan-read/1` in `refs/return-contract.md` (merged spec, section 7), and whether to keep exact counts beside the named lists.

## 6. What could not be verified

No test was run, and no GitHub write or build-worktree change was made. The 10,528 lines of scripts were not read. The final wording of the matrix rows, the lead sentence and the five reworded sentences must be written from the refs and the driver and checked sentence by sentence. The exemplar `SKILL.md` files were not re-read by the invariant probe. Whether a C-1 pull request exists was checked once (none at 02:40 UTC); the state moves fast. The sibling planning skill is aligned separately; this design assumes it keeps the shared test names.
