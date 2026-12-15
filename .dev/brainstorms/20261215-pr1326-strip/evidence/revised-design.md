# Revised design: iteration planning skill, scale alignment

Status: complete (design only: no code written, nothing built, nothing committed).
Date: 2026-12-15. Skill: `/sc:iteration-plan` and `sc-iteration-plan-protocol` (Skill A).
Replaces: decision D13 and every size row of `.dev/brainstorms/20261209-iteration-planning-skill/design-spec.md` (`DS`), and the same text in the shipped copy `docs/designs/sc-iteration-plan.md` on the I-2 branch. Every other decision of `DS` stands unless section 5 says otherwise.
Evidence behind it: `result.md` (this folder, sections 1 to 3) and the merged spec `brainstorm-report/merged-requirements.md` (from a 3-variant adversarial debate; its section 4 holds the file-by-file change list with ids S-, C-, T-, DS-, R-, P-). This file does not repeat that evidence; it states what the design now says.

Grounding: `index_state: fresh` (one `codegraph_status` call, 5,324 files, 0 changes since the index, latest file indexed 2026-12-15T02:52:21Z). The graph indexes this checkout, which does not hold the iteration skill (it exists only on the build branches), so no graph lookup was used. The built skill was read with `git show 3a6f88418:<path>` in the I-2 build worktree (read floor); the exemplars were read in this checkout.

## 0. Scope and relation to the 20261209 design

The size caps (`SKILL.md` at most 127 lines, each ref at most 60, an unbuilt ref at most 25, the command at most 100) were never a rule of the owner or the repo. The coordinator wrote them into briefs and corrected that on 14 Dec (`00-SHARED-CONTEXT.md:42`). The real limits are: the developer guide's typical sizes (guidance only), `make lint-architecture` for commands (warn above 200, error above 500, `Makefile:398-411`), and a few per-skill tests of other skills. Nothing measures `SKILL.md` or refs repo-wide. So this design sets no size limit of any kind, and no test counts lines.

What the cap changed in the built skill (I-2 commit `3a6f88418`): of 20 effects traced, 8 trace to the cap or to the "router only" and "one wave per ref" wording that came with it, 3 are unclear, and 9 are not cap effects (the Python volume, the data files, the ref boundaries, the review loop, the worker agent and similar). The effects: the file table and the error table were moved out of `SKILL.md` into two refs no wave reads; `SKILL.md` has no purpose, no inputs and no definitions of its terms; the 16 selection rules, the 26 work-map checks, the write-plan rules and the five sources of hard edges exist only in code; one rule (assign rule 7) is described wrongly; the command has no Options or Examples.

## 1. Replacement text for the design

These are the exact texts that replace the cap text in `DS` and in its shipped copy (copy lines are two lines earlier). Nothing here contains a number that limits a file.

### 1.1 D13 (replaces `DS:45`)

> **D13.** One skill. `SKILL.md` holds what the session must know at every wave (purpose, inputs, rules, the file table, the wave table, the waits, the return contract, the error table, Will Do, Will Not Do); each ref holds how one wave, or one loop shared by waves, runs and is read only when that wave starts; `data/` holds values the scripts read (closed word lists, numbers, schemas, the error records), never a prose rule; one Python driver (`iterplan.py`) with a library of small modules, in the skill folder, run as `uv run --no-project python`. No line limit applies to any of these files; the command is measured only by `make lint-architecture`.

Precedents cell: `sc-issue-protocol` (scripts in the skill folder; file and error tables in `SKILL.md`), `sc-closeout-protocol` (error table in `SKILL.md`). The driver clause stays word for word because `DS:421` ("No shell scripts ... (D13)") cites this row for that decision. After the edit, every `(D13)` citation in the design is checked once more (`DS:421`, `DS:834`).

### 1.2 Two new departures from the requirements file (added after DV13, `DS:77`, and to its table after `DS:95`)

> **DV14. No size limit.** The requirements file's line limits for the command and for `SKILL.md` (`merged-requirements.md:35-36`, and its question 12 at `:1132-1136`) are void; the coordinator's correction of 14 Dec 2026 is the source. The requirements file stays as written; the design wins (`DS:79`).
>
> **DV15. Ref tables are written from the code.** Where the requirements file and the code differ, the code is what runs, the ref states the code, and the difference is recorded here and never in a ref: selection rule 4 (the code also leaves the target Iteration alone; the requirements name only the ending one); rule 7 (a compound condition over assignees, authors of pull requests that close or name the issue, and branch-name prefixes); rule 13 (written in the code as the answer `issue-owner-decides`); work-map check 12 (changed when `assignee-keep` was retired by D27); checks 25 and 26 (not in the requirements table); the lane order (`workmap.py:103-113` starts with the card's `priority-proposal`, while the requirements say Priority is read live from the organization field; the builder traces whether the card value is filled from the live field and records the result here). Whether the requirements or the code is what the approver intended is for the design's owner to confirm.

### 1.3 Rows to replace

| Where in `DS` | New text |
|---|---|
| Section 3, command row (`:103`) | Delete "at most 100 lines". Parts, in order: frontmatter (opens with `---`), Triggers, Usage, Options, Examples, Outputs, Boundaries (Will and Will Not), `## Activation`, `## STOP rules (checked after Activation)`, Related Commands. No `## Required Input`: every flag is optional. It holds no protocol logic |
| Section 3, skill row (`:105`) | `SKILL.md` frontmatter `name: sc:iteration-plan-protocol`; sections as in section 2.2 below. Checked-against cell names the exemplar headings, not their line counts. Delete the sentence citing the coordinator test's 200 as precedent |
| Section 4 layout (`:125-129`) | `SKILL.md`: "purpose, inputs, rules, files, waves, waits, return contract, error handling, boundaries". `refs/`: "one ref per wave (two shared loops), read only when the wave starts"; the ref list without `errors.md` and `files.md` (16 refs) |
| Section 4 paragraphs (`:145`, `:147`) | One paragraph: the file table and the error table are in `SKILL.md`, each compared with the folder or with `data/error-codes.json` in both directions; data holds values, a ref holds order, conditions and repair; the 16 selection rules are in `refs/select.md` and the 26 map checks in `refs/map.md`, each tied to the code by a test. Delete "inside its budget", the 87-line estimate, "so it fits the 60-line cap", "so a ref stays at 60 lines" and the sentence about reporting line counts |
| Section 12 (`:776`) | "Each code is a row of the `SKILL.md` Error handling table and a record of `data/error-codes.json`, cell for cell, and the reverse (R20)" |
| Section 13, R7 (`:832`) | "Fixed sections (Options and Examples included), no protocol logic". Where checked: command test; command size by `make lint-architecture` |
| Section 13, R9 (`:834`) | "Command: the repo-wide `make lint-architecture` limit (warning above 200, error above 500). `SKILL.md` and refs: no limit; content placed by the rule of D13 (developer guide 5.6)". Where checked: `make lint-architecture` for the command; for `SKILL.md` and refs, doc only |
| Section 13, R12 and R20 (`:837`, `:845`) | R12: "the `SKILL.md` file table equals the folder". R20: "37 codes in two places: the `SKILL.md` table and `data/error-codes.json`, cell for cell" |
| Section 13, models (`:853`, `:854`) | Delete "its 200-line cap" and "its 127-line `SKILL.md`"; add "its Error handling table in `SKILL.md`" to the closeout line |
| Section 14 (`:863-864`) | Update the two test descriptions to section 4 below |
| Section 17, Q12 (`:1068-1072`) | Question: "how large is the skill". Decision: size follows the job; one skill with refs and a Python driver; the D13 row; no number. Say the 127 was a misread brief, corrected by the coordinator |
| Section 18, risk row (`:1204`) | "A rule table in a ref can drift from the script; the word-parity tests of section 14 catch a reason or check id that differs, not a changed condition" |
| `DS/result.md:33`, `DS:921` | Remove "a router of 127 lines at most ... 60 lines at most each"; "18 refs" becomes "16 refs" |

After editing, compare `DS` and the shipped copy section by section; any difference outside the two-line offset is fixed.

## 2. The aligned shape of the skill, the command and the user guide

### 2.1 The placement rule (replaces every size rule)

The test for "is this text in the right place" is who needs it and when, never how long the file would get.

| Where | What belongs there |
|---|---|
| `SKILL.md` | What the session must know at every wave: purpose, inputs, rules, file table, wave table, waits, return contract, error table (what to do on each code), Will Do, Will Not Do |
| `refs/<wave>.md` | How one wave, or one loop shared by waves, runs: its verbs in order, its rules in order, its checks, its rulings, its end check, its stops |
| `data/*.json` | Values a script reads and a test compares: closed word lists, numbers, column schemas, the error records. Never a prose rule, and never moved there "to keep a ref short" |
| `scripts/` | The executable form of every rule, with each numbered rule marked by its number in a comment so a test can tie a ref's numbered list to the code |
| `templates/` | Stubs, prompts and built pages: unchanged |

A ref may name the words of a data list when the session or a person must use those words; a test then compares the ref's words with the data list in both directions.

### 2.2 `SKILL.md`, in order

1. Frontmatter and metadata comment: unchanged.
2. Title and a purpose paragraph replacing `:15`: what the skill does in one run, the five actors (this session, the driver, `iterplan-worker` agents that judge, a fresh reviewer on the shared review engine, the approver), what a run leaves behind, who may run it (a person, or a coordinator on the person's recorded authorization), what it never does. It keeps the sentence naming the command in both places (`~/.claude/commands/sc/iteration-plan.md` and the project `.claude/commands/sc/iteration-plan.md`), because the protocol test asserts both and the dual-surface rule wants both. The `<skill base>` paragraph stays.
3. `## Inputs` (new): a table of command forms with the first driver call and the ref holding the detail (start, `--resume`, `--take-over`, `--amend-config`, `--status`, `--refresh` not built); then a `Term | Meaning` table for `<run dir>`, `<run-id>`, `--session <id>` and `<checkout>`. It sits outside the file and error sections so their parsers cannot read it.
4. `## Rules`: kept; the worker rule gains the spawn call form (`Task` with `subagent_type: iterplan-worker`, no `model` parameter, the one-line prompt `Read <run dir>/prompts/<worker id>.md`, start a wave's workers together, never fill a stub, never use a reply as a result) and the retry rule (one replacement per rejected job; a second failure stops the run with `E-ITER-WORKER-STALLED`). One copy only: step 2 of `refs/cards.md` is cut.
5. `## Files of this skill`: the table of `refs/files.md`, same grouping (several files to a row stay allowed), `Path (skill-relative) | Loaded or used`; the `SKILL.md` row says "loaded first" and never "router".
6. `## Waves`: unchanged, five columns, no `Verbs` column.
7. `## The four waits`: unchanged.
8. `## Return contract`: renamed from `## Result block`; text unchanged.
9. `## Error handling`: the exit-code legend, the 37-row table (`Code | Wave | When | Effect | Exit`), cell for cell equal to `data/error-codes.json`.
10. `## Will Do`, `## Will Not Do`: unchanged, word for word equal to the command's Boundaries.

### 2.3 Refs

16 refs after the change (18 today, minus `files.md` and `errors.md`). One ref per wave stays; the two shared loops stay (`cards.md` for the worker steps, `review.md` for the review loop); no regrouping.

| Ref | Change |
|---|---|
| `select.md` | The numbered 16-rule table written from `selection.py:151-261`, each rule naming its reason words, Result cells holding only that rule's own words, exceptions in the Condition cell; delete "this ref does not restate the rules" (`:9`) |
| `assign.md` | Rule 7 corrected (it moves rule-6 stories to a light person, whole themes first, smallest first, up to the ceiling; it is not "the lowest ratio"); slugs in backticks; the candidate filter detail, the light profile, the ceiling, the theme-owner proposal basis; the eight split rules in their own table |
| `map.md` | Story order in a lane (`workmap.py:103-113`); a two-column table `MAP check | What it checks` for MAP-1 to MAP-26 written from each `map_<n>` body; no repair-wave column; the stale line "This version writes none of them" (`:12`) corrected |
| `dependencies.md` | The five sources of hard edges (`selection.py:353-383`); the two sentences at `:27-28` corrected (only hard edges put a story out; a `completion` link only adds a note at wave 7) |
| `approve.md` | The write-plan rules (route, Pipeline level, Status word, write or re-read or left-alone, the conditions that keep an `approved` row from being planned), in words only; never the text of the Approved write |
| `apply.md` | The two "Departure from REQ 7.8" bullets reworded to say what `apply` does, with no citation of a file the install lacks |
| `cards.md` | Step 2 (spawn call form) cut; the end-check and replacement steps move under a wave-neutral heading written with `--wave <n>`; one pointer to `templates/prompts/prompt-card.md` for the 21 fields; the overwrite sentence at `:19` reworded to what the install hash really covers (scripts, data, templates, agent copy, guard, team file) |
| `themes.md`, `links.md`, `review.md` | Pointers at `:3` name the new heading of `cards.md` |
| `files.md`, `errors.md` | Deleted (content moved into `SKILL.md`) |
| everything else | Unchanged (the three scaffold refs grow when I-3 builds their waves) |

### 2.4 The command and the user guide

Command sections: Triggers, Usage, Options, Examples, Outputs, Boundaries, Activation, STOP rules (checked after Activation), Related Commands. `## Options` has one row per flag (`--config`, `--iteration`, `--resume`, `--take-over`, `--amend-config`, `--refresh`, `--status`) with `Flag | Takes | Default | Meaning | Needs or refuses`; the prose line that explains the flags today moves into it. `## Examples` shows built forms only, with placeholders and no real names. No text anywhere in the command contains `--wave` or `--unattended`, even to refuse them (a test pins that). Boundaries stay word for word equal to the skill's Will Do and Will Not Do.

The section `/sc:iteration-plan` in `docs/user-guide/commands.md` gains an Options part and an Examples part in the form of the `/sc:issue` and `/sc:closeout` sections, with the same flags and forms.

### 2.5 What the next increment (I-3) does under this shape

A new template, ref or script adds one row to the file table (the both-ways test fails until it does). A newly built wave replaces its scaffold ref's body and drops "not built in this version" from its wave row and from `unbuilt_waves` in the vocabulary data. A new check family (the handoff checks HND-1 to HND-17) gets an id table in its ref and the same id test as the map checks. A new error code is one table row plus one JSON record. No step decides which file has room.

## 3. Mandatory content requirements

These come from the invariant probe and are not optional in review.

1. **`<run dir>` is an absolute path with `~` already expanded.** The `Term` row says so. Reason, all read at `3a6f88418`: the driver prints only the run id (`iterplan.py:412`), `--run` resolves a path without expanding `~` (`state.py:80`) and an unknown folder is `E-ITER-RUN-NOT-FOUND` (`state.py:108-111`), the default run root starts with `~` (`config.py:21`), and the worker guard refuses any path starting with `~` (`iterplan-worker-guard.sh:197-199`, refusal `tilde-path`). A session that copies the default run root into `Read <run dir>/prompts/<worker id>.md` has every worker refused, then one replacement, then `E-ITER-WORKER-STALLED`.
2. **`<run-id>` is the run folder's name** (`state.py:80-81`); `<id>` after `--session` is the session id (`--session`, else `ITERPLAN_SESSION`, else the word `session`, `iterplan.py:240-242`). The two are different things and the Term table says so.
3. **Finding a run started with another team file.** The `--resume` and `--status` rows say how the run folder is found, from a read of `state.py` and `iterplan.py`. The command refuses `--resume` with `--config`, and the run root comes only from the team file, so a run started with `--config <other file>` whose `run_root` differs from the default file's has no stated way to be found. If the code has no rule, the row says so plainly and the gap goes to the design owner (section 7).
4. **Tables are written from the code**, never copied from the requirements file; every difference goes to DV15, never into a ref (the citation check would reject a ref that cites it).
5. **`approve.md` and `apply.md` stay in words** where the approved-write scan, the worker-contract scan and the turn-end scan read them (section 4.4).
6. **One person reads every sentence of the 16 refs against its code once**, during this change. Four drifts are already known (`assign.md:15`, `dependencies.md:27-28`, `cards.md:19`, `map.md:12`); the word-parity tests catch a changed id or word, not a changed condition.

## 4. Test design

No test counts lines, files or tokens. Every check is a function of a folder or text that raises `AssertionError`, as today, and every check has a paired negative made by breaking one thing in a copy (the existing `copy` fixture).

### 4.1 Removed

In `tests/skills/test_iteration_plan_protocol.py`: `MAX_SKILL_LINES`, `MAX_REF_LINES`, `MAX_UNBUILT_REF_LINES` (`:29-31`); the `SKILL.md` and per-ref line asserts inside `check_layout` (`:144-149`; the ref-set, folder, heading and scaffold checks stay); `test_layout_and_size_caps` is renamed `test_layout`; `test_a_ref_over_the_cap_fails`, `test_an_unbuilt_ref_over_its_cap_fails`, `test_a_router_over_127_lines_fails` (`:588-606`). In `tests/commands/test_iteration_plan_command.py`: `MAX_LINES` (`:37`), its assert (`:149`), the long-file negative case (`:304`); `test_size_worker_rule_and_no_literal` is renamed `test_worker_rule_and_no_literal`.

### 4.2 Changed to the exemplar shape

| Check | New shape |
|---|---|
| `check_skill_md` | Required headings, each matched as a whole line: `## Inputs`, `## Rules`, `## Files of this skill`, `## Waves`, `## The four waits`, `## Return contract`, `## Error handling`, `## Will Do`, `## Will Not Do`. Drops `## Error codes` and `## Result block` and the assert that `refs/files.md` is named. Keeps "no Activation heading" and the assert that both command paths are named |
| `check_layout` | The ref list loses `errors` and `files`; asserts that `refs/files.md` and `refs/errors.md` do not exist. The named list follows the package: a completeness check, not a file-count ceiling |
| `check_file_table` | Reads only the `## Files of this skill` section; takes every backticked path of a row's first cell (grouped rows allowed); rejects an empty table, a malformed row, a blank cell, a path listed twice; compares with the folder walk both ways; every `refs/`, `templates/`, `scripts/` or `data/` path named in the running text of `SKILL.md` is a row |
| `check_error_codes` | Reads only the table under `## Error handling`; five cells per row; rejects malformed and duplicate rows before building the dictionary, and duplicate codes in the JSON; compares codes and cells with `data/error-codes.json` both ways (a JSON null exit reads as `none`); keeps the scan that no `E-ITER-` token elsewhere is outside the table. The old negatives change their target from `refs/errors.md` and the router name list to the `SKILL.md` table |
| `check_wave_table`, `check_result_block` | Wave rows keep five cells; the result check reads `## Return contract` |

Both table parsers are scoped to their own section: `_table_rows` returns every pipe row of the text it gets, and an unscoped read would treat `E-ITER-` codes and `<run dir>` as file names.

### 4.3 Added

| Check | Compares |
|---|---|
| `check_select_rules` | Rule numbers in `refs/select.md` are 1 to 16 in order and equal the `# n` markers in `selection.py`, both ways; the backticked words of the Result cells equal `select_reasons_in` plus `select_reasons_out` of the vocabulary data, both ways |
| `check_map_table` | The ids in `refs/map.md` equal `MAP-<n>` for every `def map_<n>(` in `mapcheck.py` and the bound of the range that builds `CHECKS`, both ways; a small helper `_ids_both_ways` is reused for the HND table of I-3 |
| `check_assign_rules`, `check_split_rules` | Seven assign slugs equal `assign_rules`; the split table, parsed alone, equals `split_rules` (six split slugs are also assign slugs, so one scan of backticked words could not tell them apart) |
| `check_no_unshipped_citation` | No `SKILL.md` or ref text matches `REQ [0-9]`, `\bDV[0-9]+\b`, `\bD[0-9]{2}\b` or "design section" |
| `check_loop_pointers` | The pointers of `themes.md`, `links.md` and `review.md` name a heading of `cards.md` that exists |
| `check_terms_defined` | `## Inputs` holds a `Term | Meaning` table with a nonblank row for each of the four terms |
| `check_copied_values` | Only where `approve.md` copies a literal value of `data/release-pieces.json` (route, Pipeline level, Status word): that value is in the JSON. Nothing else is compared |
| Command: `check_options`, `check_examples` | Options flags equal the Usage flags both ways, no flag twice, nonblank Default and Meaning; every example starts with `/sc:iteration-plan`, uses only Usage flags, is not a usage stop, and the set covers a first run, a `--resume` and a `--status` |

Not added: a check that reads the driver's verb list, a blanket agreement check for all six data files, per-wave lists of completion words (none has a source). Behaviour tests do not change: the 16 selection rules, 7 assignment rules and 26 map checks already have them.

### 4.4 Verification run after the edits

`test_iteration_plan_protocol.py`, `test_iteration_plan_command.py`, `test_iteration_plan_return_contract.py`, everything under `tests/skills/iteration_plan/` (it includes the approved-write scan), the two hook tests of the guard, and the two repo-wide scans that read every new line of skill and command prose: `tests/skills/test_worker_contract.py` (fails any git or gh write wording not keyed to its exact path and line) and `tests/skills/test_turn_end_marker.py` (fails pause wording with no `DECISION NEEDED:` line close after it). When one fails, fix the text, never the check. Then `make sync-dev`, `make verify-sync` and `make lint-architecture`. Local housekeeping first: `sync-dev` copies and never deletes, so the two stale local copies `.claude/skills/sc-iteration-plan-protocol/refs/files.md` and `errors.md` are removed before `verify-sync`; those paths are never staged.

## 5. Decisions kept, and why

The cap did not bend any of these, so they stand unchanged:

- One Python driver with small modules in the skill folder, run as `uv run --no-project python`, no shell scripts (the reason is the quoting and shared-`/tmp` defects of the earlier runs, `DS:421`). The 16,071 lines of Python follow the job; at most about 2,700 of them carry rule logic whose readable twin is now written, and nothing in the code is moved or shortened.
- The worker agent `iterplan-worker` with four tools, its guard hook and the preflight (D8); the four waits, each ending with `DECISION NEEDED:` (D3); the shared review engine, its ledgers and the three-round review cap (D16, D23), which is a process limit and not a size limit.
- Approval and board-write safety: `apply --approved` only, never over a set value except the two named rulings, `Approved` only from the guarded function and only from the approver's account, read-back, `ready-check`.
- The 37 error codes and six exit codes, and `data/error-codes.json` as the script's source: only the table's place changes (an open item in section 7 concerns its content).
- The wave table (five columns, gates G1 to G14), stub-first run files and the three template classes, the nine-key result block, Will Do and Will Not Do, `allowed-tools`, the registration rows (routing table, never-as-worker list), no plugin mirror (D19).
- The agent and its guard need no alignment change: neither carries a size cap.

Proposals considered and not taken: a `Verbs` column in the wave table (the wave parser needs five cells); splitting D13 into two rows (one row keeps the driver clause and a citation check covers the rest); a `SKILL.md` below-500 assert as a fallback (the brief forbids a replacement limit); a Required Input section in the command (every flag is optional); a repair-wave column in the map table (`mapcheck.py` names none); separate "Workers" and "Repository and GitHub call rules" sections (the session makes no repository call itself; the spawn form is in Rules); regrouping or adding refs; prose-to-data agreement for all six data files.

## 6. Delivery order and verification

1. Wait for the I-2 builder's final commit and re-read every file at it: all line numbers here are from `3a6f88418`, and the branch has since moved to `a3be2d496` (only `.dev/` paths), so another commit can still arrive.
2. Land the alignment as its own commits, so a reviewer sees it apart from the I-2 diff. Where is the coordinator's choice (section 7): on the I-2 branch by the I-2 build worktree's own agent before the I-2 pull request opens, or on a new branch stacked on it.
3. Order inside the unit: design and shipped copy together; then the tests and the skill files as one coherent patch (never a version that tests the old ref while documenting the new place); then the command and user guide; then the verification run of 4.4.
4. Do not install the aligned skill while any run is open, in any wave: the change deletes two refs that the old `SKILL.md` names, so a session that loaded the old file would try to read them. This is advice, not a stop: `SKILL.md` and refs are not in the install hash, so no automatic stop protects the run. Never reset stored hashes to push a run through.
5. `CHANGELOG.md`: no line if the unit lands on the I-2 branch before its pull request opens (the I-1 and I-2 entries hold no cap wording); one line ("the skill files are brought to the shape of the exemplar skills; no behaviour change") if it lands on a stacked branch.
6. The same alignment question for the ClickUp skill is a separate run.

## 7. Open items for the design owner

These are not cap effects; the design does not decide them here.

1. **The error table against what the driver prints.** The driver prints `E-ITER-USAGE` on every usage error (`iterplan.py:310`, `:370`, `:379`, `:405`) and `closeout.py:42` treats it as a no-block code, yet it is in neither the table nor the JSON. `E-ITER-ROUTE-MISSING` is in both and `refs/map.md:31` lists it, but no script raises it. This change moves the table unchanged. Decide: add one code, retire the other, or record both as they are.
2. **Resuming a run started with another team file** (section 3, item 3): if the code has no rule, decide whether the driver needs one. This change adds no resolver and no driver option.
3. **Requirements versus code** (DV15): the approver confirms which side was intended for selection rules 4, 7 and 13, map checks 12, 25 and 26, and the lane order.
4. **Where the commits land** (section 6, item 2): the I-2 branch is checked out in the I-2 build worktree and its agent owns it; the coordinator chooses.

## 8. What was not verified

- No test or script was run, in this design or in the debate behind it; every statement that a test exists or would pass comes from reading it at `3a6f88418`.
- The I-2 working files (uncommitted edits) were not read, only commits.
- The 26 map check bodies, and the full text of `approve.md`, `dependencies.md` and `review.md` against their code, were not read line by line; `intake.md` and `links.md` were not set against code.
- The invariant probe found one HIGH item (section 3, item 1) that was resolved in the plan, not by a further debate round, and the debate's scoring layer was estimated by reading and not computed by a script; both are stated in `brainstorm-report/nested/adversarial-1/adversarial/base-selection.md` and `debate-transcript.md`.
- The token cost of a longer `SKILL.md` was not measured; no budget is set.
- `tests/core/test_how_we_work_routing_table.py` and `tests/recommend/test_routing_refresh.py` were not read; no cap text was found in the routing rows.
