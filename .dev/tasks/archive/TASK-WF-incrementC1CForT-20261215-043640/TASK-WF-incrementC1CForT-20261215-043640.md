---
schema: workflow-plan/1.2
source: ./source.md
strategy: systematic
depth: standard
slug: TASK-WF-incrementC1CForT-20261215-043640
version: "1"
priority: Medium
created_date: "2026-12-15"
---

# Increment C-1c: fix what the independent verification of C-1b found in the ClickUp skill

Source: ./source.md
Goal: The data file, the tests, the refs and the design text of the ClickUp skill `sc-iteration-clickup-protocol` agree with what the driver really does at S9 and with each other: no exact code count fails a data test, the S9 flags and the told sentence of `E-CLK-STATE-INVALID` say only what the skill can back, `refs/return-contract.md` states what this skill reads of a planning run, the design citations and wording are corrected in both design copies, and the second design copy in the planning worktree is identical to the tracked one.

## Constraints

- The spec is the brief `/home/coder/workspaces/IronFlow/.dev/research/release-planning-20261127/briefs/iteration-clickup-skill-build-c1c.md`; its evidence is the verification file `/home/coder/workspaces/worktrees/IronClaude/iteration-planning-skill/.dev/brainstorms/20261215-scale-verification/verification-clickup.md` (findings F-1 to F-5, N-1, N-2). Verify each cited line before editing it; the lines in the brief were true at commit `1ba4ac196`.
- No replacement size number anywhere: a count may appear only as a measured fact, never as a limit, and a closed list is compared by name.
- Source of truth is `src/superclaude/`; `.claude/` is a gitignored copy made by `make sync-dev` and is never staged. Everything under `.dev/tasks/` is staged.
- Do not edit: any finished plan package under `.dev/tasks/done/` or `.dev/tasks/archive/`, the planning skill or its tests (`tests/skills/test_iteration_plan_protocol.py`, `docs/designs/sc-iteration-plan.md`), anything under `src/superclaude/skills/sc-iteration-clickup-protocol/scripts/` (the driver's behaviour is fixed; the S9 test only documents it), the audit items 9 to 11, or the brainstorm history files under `.dev/brainstorms/20261210-iteration-clickup-skill/` other than `design-spec.md` and the result file.
- Finding F-6 (the C-1b plan review ran as Tier 1 with one reviewer) is not fixed here. It is recorded in the result file only.
- The design rows `E-CLK-RATE-LIMITED` and `E-CLK-READ` of the design page and design copy (section 14 error table, "stop (in S9 a note only)") say what the driver does not do. The brief orders the data to follow the driver, not the design rows. Leave those design rows and the Page cap row of the failure table as they are, and write the conflict as an open question in the result file (what the design says, what the driver does, which one the owner wants).
- The skill text may not hold the words `gh api` or `gh pr`, or a git write verb (`tests/skills/test_worker_contract.py` scans for them), nor a turn-end marker phrase without a `DECISION NEEDED:` line near it (`tests/skills/test_turn_end_marker.py`). No em dash or en dash anywhere; plain English.
- Never make a live ClickUp call and never write to ClickUp or GitHub except pushing the branch. Run every command under `env -u CLICKUP_API_TOKEN -u ITERCLICK_LIVE_READ -u ITERCLICK_LIVE_CONFIG`, with `uv run`, and use the ruff pinned by the project (`uvx ruff@0.15.20`).
- Review cap: three attempts per task. When a task's review fails a third time, the run stops there and the open finding is written into `.dev/brainstorms/20261210-iteration-clickup-skill/result-build-c1c.md`.

## Phase 1: The data file says what the driver does

## Task 1: Correct the S9 flags, the `E-CLK-READ` meaning and the `E-CLK-STATE-INVALID` told sentence in the data file

Edit `src/superclaude/skills/sc-iteration-clickup-protocol/data/error-codes.json`. First read the driver at `src/superclaude/skills/sc-iteration-clickup-protocol/scripts/iterclick.py` (`_as_stop` about lines 785 to 801, the verb wrapper about line 847, `_duplicate_scan` about line 3318 and its caller about lines 3328 to 3340) and confirm that a ClickUp error in the `finish` verb becomes a stop, whereas a listing that hits the page cap is a note (`scan` incomplete).

- Delete the second field `"note_in_s9": true` from `E-CLK-RATE-LIMITED` and from `E-CLK-READ`; keep it on `E-CLK-PAGE-CAP`.
- Reword the `meaning` of `E-CLK-READ` so it no longer says the S9 duplicate scan is marked incomplete (a failed read at S9 stops the run, as at every other step).
- Reword the `told` sentence of `E-CLK-STATE-INVALID` so it makes no promise about what was or was not written (for example "The state folder or one iteration's records cannot be trusted at the path shown."); keep every other key of that object. Make no other change to the file: the other 31 `told` sentences, every `exit` and every `kind` stay byte for byte.

Acceptance criteria:
- `data/error-codes.json` still loads as JSON, still lists each code once, and `git diff` of the file shows only the two removed `note_in_s9` lines, the `E-CLK-READ` meaning and the `E-CLK-STATE-INVALID` told sentence.
- `E-CLK-PAGE-CAP` keeps `note_in_s9`; `E-CLK-RATE-LIMITED` and `E-CLK-READ` have no second field; the text "marked incomplete" no longer appears in the `E-CLK-READ` meaning; the text "nothing was written" appears nowhere in the file.
- Dependents that read this file and must keep working: `tests/skills/iteration_clickup/test_data_files.py` (`check_error_codes`, updated in Tasks 3 and 4), `src/superclaude/skills/sc-iteration-clickup-protocol/scripts/lib/inputs.py` (loads `_CODES` for `exit` only), and the told comparison in `tests/skills/test_iteration_clickup_protocol.py` (satisfied by Task 2).

## Task 2: Make the Told cell of `E-CLK-STATE-INVALID` in `refs/errors.md` equal the data

Depends on: Task 1

Edit `src/superclaude/skills/sc-iteration-clickup-protocol/refs/errors.md` line 20 (the `E-CLK-STATE-INVALID` row): replace the Told cell with the exact new `told` sentence of Task 1, character for character. Leave `SKILL.md` alone unless its matrix row for `E-CLK-STATE-INVALID` (about line 110) or its S9 sentence (about line 111, "At S9 only the page cap is a note in the result ... a rate limit or a failed read there is a stop") now disagrees with the data; both already match the driver and are expected to stay.

Acceptance criteria:
- The Told column of `refs/errors.md` equals the `told` of every code in `data/error-codes.json`, cell by cell, for all 32 codes (the existing comparison in `tests/skills/test_iteration_clickup_protocol.py` passes).
- The text "nothing was written" appears nowhere under `src/superclaude/skills/sc-iteration-clickup-protocol/`.

## Task 3: Turn the exact code counts of `test_data_files.py` into named-list set checks

Depends on: Task 1

Edit `tests/skills/iteration_clickup/test_data_files.py`. Remove `KIND_COUNTS` (line 69) and its loop in `check_error_codes` (about line 168), the `len(codes) != 32` check (line 131) and the `len(EXPECTED_CODES) == 32` assert with its `KIND_COUNTS` comparison in `test_every_expected_code_is_named_once_with_its_exit_and_kind` (lines 342 to 344). The named check that stays is `EXPECTED_CODES`: the set of names in the data equals the set of `EXPECTED_CODES` (the existing "missing from the data file" and "not in the expected table" problems), each code's `(exit, kind)` equals its entry, and every kind is in `KINDS`. Rewrite `test_every_expected_code_is_named_once_with_its_exit_and_kind` to assert that `EXPECTED_CODES` has no duplicate name and that every kind in it is in `KINDS`, without any number. Keep the file's other checks and every other failing case.

Acceptance criteria:
- `rg -n 'KIND_COUNTS|!= 32|== 32|not 32' tests/skills/iteration_clickup/test_data_files.py` prints nothing.
- Adding a valid code to both the data and `EXPECTED_CODES` makes `check_error_codes` return no problem (a new test builds that case from a deep copy of the data and a copy of `EXPECTED_CODES` passed in or patched, and asserts an empty problem list).
- The failing cases still fail by name: the existing `"33rd code"` and `"missing code"` entries of `ERROR_CODE_BREAKS` still make `check_error_codes` return a problem, and a new case "kind of a code changed" (an `EXPECTED_CODES` code given another kind) returns a problem.
- `env -u CLICKUP_API_TOKEN uv run pytest tests/skills/iteration_clickup/test_data_files.py -q` passes.

## Task 4: Pin the S9 second fields of the data file to the driver

Depends on: Task 3

Edit `tests/skills/iteration_clickup/test_data_files.py`: in `SECOND_FIELDS` (lines 63 to 65) keep only `"E-CLK-PAGE-CAP": ("note_in_s9", True)` of the three `note_in_s9` entries. Fix the two failing cases of the second-field block (about lines 328 to 331): "second field missing" pops `note_in_s9` from `E-CLK-PAGE-CAP` instead of `E-CLK-READ`, and "second field on another code" stays on `E-CLK-AUTH`. Add two failing cases, "S9 note on a rate limit" (`E-CLK-RATE-LIMITED` gets `note_in_s9=True`) and "S9 note on a failed read" (`E-CLK-READ` gets `note_in_s9=True`), each of which `check_error_codes` must report.

Acceptance criteria:
- `SECOND_FIELDS` holds no `note_in_s9` entry for `E-CLK-RATE-LIMITED` or `E-CLK-READ`, and `check_error_codes` returns a problem for each of the two new cases (they are entries of `ERROR_CODE_BREAKS`, so the existing parametrized test runs them).
- `env -u CLICKUP_API_TOKEN uv run pytest tests/skills/iteration_clickup/test_data_files.py -q` passes with the corrected data of Task 1.

## Task 5: Add a test that runs the S9 `finish` path against a stubbed 429 and a stubbed failed read

Depends on: Task 1

Edit `tests/skills/iteration_clickup/test_finish.py`, next to `test_a_listing_stopped_by_the_page_cap_is_a_note_in_the_result_and_never_a_stop` (about line 370) and with its `done_world` fixture, `FakeClickUp` forced answers (`http(...)`, `Forced`, `TIMEOUT` of `tests/skills/iteration_clickup/fake_clickup.py`) and the `finish_kit.build` world. No live call: the fake transport is the only transport. Read `src/superclaude/skills/sc-iteration-clickup-protocol/scripts/lib/clickup_api.py` and `tests/skills/iteration_clickup/test_clickup_api.py` first to choose a 429 that the helper's one-wait rule does not absorb (a reset time over the wait limit, or a second 429) and a read failure that survives its retries (a timeout or a 5xx on every try, with the clock stubbed so the test does not sleep).

- Test A: with the fake forced to answer the listing with that unabsorbed 429, `finish` ends with the stop `E-CLK-RATE-LIMITED`, exit 3 (read the exit from `data/error-codes.json` through the file's `exit_of` helper), outcome `stopped`, and no `receipt.json` and no `Status: complete` first line in `record.md`.
- Test B: the same with a failed read: `E-CLK-READ`, exit 3, outcome `stopped`.
- Test C: for each of the two codes, the data file has no `note_in_s9` and kind `stop`, so the data and the driver cannot drift apart again.
- Before writing the expectations, run the verb once against each stub and read what the driver really does; assert that, and if the driver does something other than the stop of Task 1, stop and write the question in the result file instead of changing the driver.

Acceptance criteria:
- The three tests exist in `tests/skills/iteration_clickup/test_finish.py`, make no network call (the fake saw only GET requests, as the file's runner already asserts) and pass.
- Each test fails when the data of `E-CLK-RATE-LIMITED` or `E-CLK-READ` gets `note_in_s9: true` back, or when the expected code is changed (shown once by the builder in the result file by a temporary edit that is undone).
- `env -u CLICKUP_API_TOKEN uv run pytest tests/skills/iteration_clickup/test_finish.py -q` passes.

## Phase 2: The read contract is stated where the design says it is

## Task 6: Restore the paragraph of what this skill reads of a planning run in `refs/return-contract.md`

Edit `src/superclaude/skills/sc-iteration-clickup-protocol/refs/return-contract.md`: add a section `## What this skill reads of a planning run` after `## The contract file`, written only from a census of `src/superclaude/skills/sc-iteration-clickup-protocol/scripts/lib/inputs.py`. Read `READ_CONTRACT` (about lines 54 to 107, schema `iteration-plan-read/1`) and the readers it feeds (`_waves_ended`, `_approved`, `_facts_iteration`, `plan_hash`, `plan_projection`, `previous_projection`) and state, per file of the planning run folder, the keys that are really read (the entries of `READ_CONTRACT` flagged `True`), the files that are read only to compute the plan hash, and, in one sentence, that the entries flagged `False` are not read. Name the schema word `iteration-plan-read/1` and the two refusal codes `E-CLK-PLAN-NOT-READY` and `E-CLK-PLAN-SHAPE`. State nothing from memory: every file and key named comes from the code as read in this task.

Acceptance criteria:
- `refs/return-contract.md` has the new section; every file name and key flagged `True` in `READ_CONTRACT["files"]` appears in it, no key flagged `False` is listed as read, and the section holds no word of the design page that the code does not back.
- The page `docs/designs/sc-iteration-clickup.md` line 957 and the Files table row of `refs/return-contract.md` in `SKILL.md` stay true (the ref's S9 and `--plan-run` load rule is unchanged).
- `refs/return-contract.md` still passes the scans of `tests/skills/test_worker_contract.py` and `tests/skills/test_turn_end_marker.py`.

## Task 7: Pin the new paragraph to `READ_CONTRACT` with a test and a failing case

Depends on: Task 6

Edit `tests/skills/iteration_clickup/test_inputs_contract.py` (it already imports `inputs` and uses `inputs.READ_CONTRACT` at about lines 434 to 478): add a check function `check_read_section(text, contract)` that finds the section `## What this skill reads of a planning run` in the ref text and returns a problem for every file name of `contract["files"]` that is not named in it, for every key flagged `True` that is not named, for a missing schema word, and for a key flagged `False` named as read. Add one test that runs it on the real ref and the real `inputs.READ_CONTRACT`, and failing cases: a section with one file removed, a section with a `True` key removed, a section naming a `False` key as read.

Acceptance criteria:
- The test passes on the ref of Task 6 and each failing case returns a non-empty problem list.
- `env -u CLICKUP_API_TOKEN uv run pytest tests/skills/iteration_clickup/test_inputs_contract.py -q` passes.

## Phase 3: Design text, citations and one word

## Task 8: Correct the design page and the tracked design copy (F-3 row, N-1 citations, N-2 row)

Edit in place, never re-copy, the page `docs/designs/sc-iteration-clickup.md` and the tracked copy `.dev/brainstorms/20261210-iteration-clickup-skill/design-spec.md` (the copy's line numbers run two higher; the page holds scrubbed ids and the copy does not, so the two files are not byte-identical and each is patched by the same text change). First read lines 1211 to 1213 and 1250 to 1251 of `docs/developer-guide/SuperClaude-Developer-Guide-Commands-Skills-Agents.md` and confirm: the thin-command guidance with "examples" is line 1212, the "Keep SKILL.md under 500 lines" line is 1213 and "Skills should define an error handling matrix" is line 1251.

- N-1: in DV-R9 (page line 125) change "(line 1250)" to "(line 1251)" and "(lines 53 and 1211)" to "(lines 53 and 1212)"; in the Size paragraph (page line 226) and in the R9 row (page line 1322) change "1211 and 1212" to "1212 and 1213".
- F-3: in the Files-by-ref table, row `refs/return-contract.md` (page line 255), replace "what the planning skill reads" with "what this skill reads of a planning run (`iteration-plan-read/1`)".
- N-2: in the allowed-tools table (page line 235) replace "the router reads one ref when its step starts" with "the protocol file reads one ref when its step starts". Leave the sentence at page line 239 ("called the router in earlier text") and every historical use of the word as they are.

Acceptance criteria:
- `rg -n '1250|1211' docs/designs/sc-iteration-clickup.md .dev/brainstorms/20261210-iteration-clickup-skill/design-spec.md` prints nothing; the same grep for "what the planning skill reads" and for "the router reads one ref" prints nothing.
- `git diff` of each of the two files shows only the lines of this task, and no real ClickUp id or person's name is added to the page.
- `env -u CLICKUP_API_TOKEN uv run pytest tests/skills/test_iteration_clickup_protocol.py tests/commands/test_iteration_clickup_command.py -q` passes (the tests that read the design page keep passing).

## Task 9: Rename the protocol-file test (N-2)

Edit `tests/skills/test_iteration_clickup_protocol.py` line 585: rename `test_router_name_and_allowed_tools_are_exact` to `test_protocol_file_name_and_allowed_tools_are_exact`. First grep the repository for the old name (tests, docs, Makefile, `.github`) and update any reference found outside `.dev/tasks/` and the brainstorm history.

Acceptance criteria:
- `rg -n 'test_router_name_and_allowed' --glob '!.dev/**'` prints nothing, and the renamed test runs and passes (`uv run pytest tests/skills/test_iteration_clickup_protocol.py -q -k protocol_file_name`).

## Phase 4: The second design copy, sync and the report

## Task 10: Copy the corrected tracked design copy over the planning worktree's copy (F-5)

Depends on: Task 8

Copy `.dev/brainstorms/20261210-iteration-clickup-skill/design-spec.md` of this worktree over `/home/coder/workspaces/worktrees/IronClaude/iteration-planning-skill/.dev/brainstorms/20261210-iteration-clickup-skill/design-spec.md` with one `cp`. This is the one write outside this worktree that is allowed; that file is untracked there, and no other file of that worktree is touched (do not run any git command there).

Acceptance criteria:
- `cmp` of the two files prints nothing and exits 0; `rg -c -i 'at most 127|127 lines' <the planning worktree copy>` finds nothing.
- `git -C /home/coder/workspaces/worktrees/IronClaude/iteration-planning-skill status --short` shows no change that was not there before the copy except that untracked file's content.

## Task 11: Sync, run the checks and write the result file

Depends on: Task 2, Task 4, Task 5, Task 7, Task 9, Task 10

In this worktree run `make sync-dev`, then `make verify-sync`, `make lint-architecture`, `uvx ruff@0.15.20 check` and `uvx ruff@0.15.20 format --check` on the changed Python files, and the tests: `env -u CLICKUP_API_TOKEN -u ITERCLICK_LIVE_READ -u ITERCLICK_LIVE_CONFIG uv run pytest tests/skills/iteration_clickup tests/skills/test_iteration_clickup_protocol.py tests/skills/test_iteration_clickup_return_contract.py tests/commands/test_iteration_clickup_command.py tests/skills/test_worker_contract.py tests/skills/test_turn_end_marker.py -q`. Write the outputs under `./artifacts/` of this package (for example `./artifacts/t11-tests.log`). Then fill the stub `.dev/brainstorms/20261210-iteration-clickup-skill/result-build-c1c.md`: the plan path and the plan review result; what changed per finding F-1 to F-5, N-1, N-2 with the files; the test and lint output; deviations with reasons; F-6 recorded, not fixed; the open question about the design rows of `E-CLK-RATE-LIMITED` and `E-CLK-READ`; and what is not verified (no live ClickUp call; the planning worktree copy written once). Stage `.dev/tasks` and never stage anything under `.claude/`.

Acceptance criteria:
- `make verify-sync` and `make lint-architecture` exit 0, ruff 0.15.20 is clean on the changed Python files, and the test run passes except for failures that also occur on commit `1ba4ac196` (each named in the result file).
- `git status --short` shows no path under `.claude/` as staged, and the result file holds no `{{RF_PLACEHOLDER` marker.
- The result file names the Told-column, data-flag and S9-test changes with the file and line of each.
