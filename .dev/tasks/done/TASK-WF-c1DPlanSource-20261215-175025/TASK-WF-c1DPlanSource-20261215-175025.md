---
schema: workflow-plan/1.2
source: ./source.md
strategy: systematic
depth: standard
slug: TASK-WF-c1DPlanSource-20261215-175025
version: "1"
priority: Medium
created_date: "2026-12-15"
---

# Increment C-1d: make the false sentences of the ClickUp skill true to the code

Source: ./source.md
Goal: Every sentence that the second verification of C-1c found false is true to the driver (R-1 to R-6): `refs/return-contract.md` says the planning run folder is read except for the one file this skill writes and says exactly how the feature files are used; a test ties that ref to the driver's own use of planning-run files; the told sentence of `E-CLK-READ` and the other told sentences that overpromise say only what happened; the design page and both design copies agree with the driver on S9 and on retries; and the result file records everything, including what was skipped and what fell back (R-7 to R-10).

## Constraints

- The spec is the brief `/home/coder/workspaces/IronFlow/.dev/research/release-planning-20261127/briefs/iteration-clickup-skill-build-c1d.md`; its evidence is `/home/coder/workspaces/worktrees/IronClaude/iteration-planning-skill/.dev/brainstorms/20261215-scale-verification/verification-clickup-2.md`, section 5. Verify each cited line against the file before editing it: the verification's line numbers for `refs/return-contract.md` (151 to 156, 170 to 183) do not exist in the 127-line file; the real places are lines 50 and 52 and the blocks `handoff/features/*.md`, `cards/*`, `plan/*` and `handoff/*` (found by heading, not by line number).
- The driver is the truth: nothing under `src/superclaude/skills/sc-iteration-clickup-protocol/scripts/` is edited, and neither is the planning skill (`src/superclaude/skills/sc-iteration-plan-protocol/`, `tests/skills/test_iteration_plan_protocol.py`, `docs/designs/sc-iteration-plan.md`), any finished plan package under `.dev/tasks/done/` or `.dev/tasks/archive/`, or the history files under `.dev/brainstorms/20261210-iteration-clickup-skill/` other than `design-spec.md`, the new audit and the new result file.
- No size number is a limit anywhere: a count may appear only as a measured fact, and a closed list is compared by name. No em dash or en dash; plain English.
- Source of truth is `src/superclaude/`; `.claude/` is a gitignored copy made by `make sync-dev` and is never staged. Everything under `.dev/tasks/` is staged.
- Both design copies stay byte-identical to each other (the tracked `.dev/brainstorms/20261210-iteration-clickup-skill/design-spec.md` and the untracked copy in the planning worktree); the public page `docs/designs/sc-iteration-clickup.md` differs from them on purpose (names left out) and receives the same text edits.
- The skill text may not hold the words `gh api` or `gh pr`, or a git write verb (`tests/skills/test_worker_contract.py` scans for them), nor a turn-end marker phrase without a `DECISION NEEDED:` line near it (`tests/skills/test_turn_end_marker.py`).
- Never make a live ClickUp call and never write to ClickUp or GitHub except pushing the branch (Task 9). Run every command under `env -u CLICKUP_API_TOKEN -u ITERCLICK_LIVE_READ -u ITERCLICK_LIVE_CONFIG`, with `uv run`, and use the project's pinned ruff (`uvx ruff@0.15.20`). No pull request is opened.
- Tasks 1 to 8 leave their edits uncommitted, so no task undoes an edit with `git checkout`, `git restore` or `git stash`; a temporary edit is made and undone with the Edit tool only, with `sha256sum` before and after.
- Review cap: three attempts per task. When a task's review fails a third time, the run stops there and the open finding is written into `.dev/brainstorms/20261210-iteration-clickup-skill/result-build-c1d.md`.
- The plan review of C-1c fell back to one reviewer (finding M-5); the result file records that (Task 9). This plan's own review runs with full reviewers.

## Phase 1: The read contract says what the code does

## Task 1: Correct the sentences of the read section of `refs/return-contract.md` (R-1, R-2 text, R-6 clause)

Edit `src/superclaude/skills/sc-iteration-clickup-protocol/refs/return-contract.md`, section `## What this skill reads of a planning run`. Read first `scripts/lib/inputs.py` (`READ_CONTRACT`, `unwritten_keys`, `_files_under` at about line 325, `plan_hash` at about line 346), `scripts/lib/state.py` (`write_contract`, about line 770: "the only write the skill makes in a planning run folder") and `scripts/iterclick.py` (`_feature_files` at about line 2328 and the text step at about line 2459, where each existing path is passed to the S3 text worker as an input). Then make these changes, and no other:

- The first sentence ("The planning run folder is read, never written.") says the folder is read, except for the one file this skill writes, `clickup/return-contract.yaml` (see `## The contract file`).
- The paragraph that explains the two bullets (about line 52): "read" lists every key `inputs.py` reads from that file; "not read" lists the keys `inputs.py` does not look up, because the planning skill's first increment does not write them (`READ_CONTRACT` flags them False; `unwritten_keys()` lists them) or because another part of this skill, named in that block, uses the file itself. Remove "the code never reads them" and the words "or that this skill does not use".
- The block `handoff/features/*.md`: under "not read" put `the feature's text for the S3 worker` as before (a key of `READ_CONTRACT`; the parser and `test_inputs_contract.py` depend on it) and add a sentence under the block saying exactly: `inputs.py` does not look the feature files up; the driver checks whether `handoff/features/<feature id>.md` exists for each feature item and the S3 text worker is given the path of each file that exists, a missing file being the usual case and no error; the text between `BUILT-START` and `BUILT-END` of each file also enters the plan hash through `handoff/*`. Delete "Only the feature text that the S3 worker would use is unread."
- The blocks `cards/*`, `plan/*` and `handoff/*`: add the clause that a file whose name starts `.tmp-` is left out of the plan hash (`_files_under`). Keep the two bullets and every backticked token of those blocks unchanged.

Acceptance criteria:
- `rg -n 'read, never written|never reads|does not use' src/superclaude/skills/sc-iteration-clickup-protocol/refs/return-contract.md` prints nothing, and the file names `clickup/return-contract.yaml` in the first sentence of the section, `S3 text worker` in the `handoff/features/*.md` block and `.tmp-` in each of the three blocks `cards/*`, `plan/*` and `handoff/*`.
- Every file heading and every backticked token of the `- read:` and `- not read:` bullets is byte for byte what it was before this task (`git diff` of the file shows changes only in the lines of the four items above), so `check_read_section` still passes on the ref.
- Every sentence added is backed by a line of `inputs.py`, `state.py` or `iterclick.py` read in this task; the ref still passes the scans of `tests/skills/test_worker_contract.py` and `tests/skills/test_turn_end_marker.py`, and the Files table row of `refs/return-contract.md` in `SKILL.md` and page line 957 of `docs/designs/sc-iteration-clickup.md` stay true.

## Task 2: Tie the ref's "not read" claims and the `.tmp-` clause to the driver with a test and failing cases (R-2 test, R-6 check, N-5)

Depends on: Task 1

Edit `tests/skills/iteration_clickup/test_inputs_contract.py` (it holds `check_read_section`, `READ_SECTION_BREAKS`, `_read_section`, `_read_blocks` and imports `load_lib`; add `load_iterclick` from `tests/skills/iteration_clickup/loader.py` and the module-level `iterclick = load_iterclick()` as `test_finish.py` does). Add:

- A table `DRIVER_USES` of the planning-run files the driver itself opens or hands on although `inputs.py` does not look them up: one entry, `handoff/features/*.md` with the words `S3 text worker`.
- `check_driver_uses(text)` (or an extension of `check_read_section`, whichever keeps the existing signature working): for every file of `DRIVER_USES`, the ref's block of that file names the words of its entry and contains neither "never read" nor "never reads"; each failure is a returned problem.
- A behaviour test `test_the_driver_hands_each_existing_feature_file_to_the_text_worker`: build a temporary planning run holding `handoff/features/<feature id>.md` for one feature (use the helpers of `tests/skills/iteration_clickup/planrun.py` or a `tmp_path` with the file only) and assert that `iterclick._feature_files(facts, desired)` returns that absolute path in `found` and the other feature ids in `omitted`. Read `_feature_files` and `tests/skills/iteration_clickup/test_texts_verbs.py` (test at about line 336) first to build the two arguments the same way. If the driver stops using the files, this test fails and sends the reader to the ref.
- A source scan `test_the_driver_joins_a_path_to_the_planning_run_only_where_the_table_says`: read every `scripts/**/*.py` of the skill except `lib/inputs.py` and find each expression that builds a path from the planning run folder variable (`Path(plan_run)` in `iterclick.py` and `Path(planning_run_dir)` in `lib/state.py`); the scan keys on the full chain of joined constant names and reports each path once, as its longest chain and never a prefix of it; a use that joins nothing (for example `Path(plan_run).is_dir()`) is not reported; a name such as `base` or `folder` is followed only inside the function where it is assigned from the folder variable or from a join on it (M2). The set of (file name, chain) pairs equals a table in the test: `iterclick.py: handoff/features/*` and `state.py: clickup/return-contract.yaml` (M2). A pair that is not in the table fails with a message that tells the reader to describe the new use in the ref and add it to the table. The scan passes on the current driver.
- Failing cases: (1) a ref copy where `S3 text worker` is removed from the features block; (2) a copy where that block says "the code never reads them"; (3) a ref copy where the `.tmp-` clause is removed from the `plan/*` block (a check `check_tmp_clause(text)` that requires `.tmp-` in the blocks `cards/*`, `plan/*` and `handoff/*`); (4) a synthetic source text with a new `Path(plan_run) / "cards"` line that the scan function (written as a function of the source text, not only of the files) reports; (5) a new file joined under `handoff/`, `Path(plan_run) / "handoff" / "other.md"`, which the scan reports (M2); (6) the same join made through an alias name (`base = Path(plan_run)`, then `base / "handoff" / "other.md"`), which the scan reports (M2). Passing cases (M2): the two-step `state.py` chain (`base = Path(planning_run_dir)`, then `base / "clickup" / "return-contract.yaml"`) gives exactly the table's entry, and an unrelated `folder / ".git"` in another function is not reported.

Acceptance criteria:
- On the real ref of Task 1 and the real driver the new checks return no problem and the behaviour test passes; each of the six failing cases returns a non-empty problem list and each passing case returns none (M2) (they are entries of a dict of breaks run by a parametrized test, as `READ_SECTION_BREAKS` is).
- `check_read_section` still returns no problem on the real ref and its five existing failing cases still fail by name.
- Dependents kept working: `tests/skills/iteration_clickup/test_texts_verbs.py` (the existing feature-file test) and `tests/skills/iteration_clickup/test_inputs_contract.py::test_the_contract_flags_every_key_and_names_the_keys_i1_does_not_write` still pass.
- `env -u CLICKUP_API_TOKEN uv run pytest tests/skills/iteration_clickup/test_inputs_contract.py -q` passes, and `uvx ruff@0.15.20 check` and `uvx ruff@0.15.20 format --check` on the file are clean. Show once that the pin can fail on the real files: with the Edit tool change "S3 text worker" in the ref to "S3 worker", run the test and see it fail, then undo it with the Edit tool; `sha256sum` of the ref before the edit and after the undo are saved to `./artifacts/t2-sha-before.txt` and `./artifacts/t2-sha-after.txt` and are equal.

## Task 3: Replace the word "router" in `refs/intake.md` (R-5, skill part)

Edit `src/superclaude/skills/sc-iteration-clickup-protocol/refs/intake.md` line 25 ("Build the folder by the router's rule: ..."): replace "the router's rule" with "the protocol file's rule". First grep the skill folder (`SKILL.md`, `refs/`, `data/`, `templates/`, the command `src/superclaude/commands/iteration-clickup.md`) for the word "router" in any case and list the hits; change only a use that means the skill file `SKILL.md`.

Acceptance criteria:
- `rg -n -i 'router' src/superclaude/skills/sc-iteration-clickup-protocol src/superclaude/commands/iteration-clickup.md` prints nothing, or only a hit that the task names as a use that does not mean `SKILL.md` (none is expected from the census made when this plan was written).
- `env -u CLICKUP_API_TOKEN uv run pytest tests/skills/test_iteration_clickup_protocol.py tests/commands/test_iteration_clickup_command.py -q` passes (no test reads the sentence; this proves only that nothing else broke).

## Phase 2: The told sentences say only what happened

## Task 4: Audit every told sentence and matrix row for claims the driver cannot back (R-4 audit)

Create the stub `.dev/brainstorms/20261210-iteration-clickup-skill/c1d-told-audit.md` first (a heading, the method in two sentences and an empty table header: code, claim, driver site or "not built in this version", verdict, what changes), then fill it one row at a time. Read the `told` and `meaning` of every code in `src/superclaude/skills/sc-iteration-clickup-protocol/data/error-codes.json`, its row in `refs/errors.md`, the Error handling table of `SKILL.md` (about lines 105 to 115) and the code table and failure matrix of `docs/designs/sc-iteration-clickup.md` (rows about 817 to 880). For every sentence that claims one of: retries ("after its retries"), that nothing was written or sent ("nothing was written", "nothing more was written", "nothing was sent", "nothing is sent twice"), that something is "marked incomplete", that "the other changes went on", or "after the time shown", find the driver site (`scripts/iterclick.py`, `scripts/lib/clickup_api.py`, `scripts/lib/journal.py`, `scripts/lib/approvals.py`) that makes it true or false, and write the verdict. Expected verdicts, to be confirmed by reading, not copied: `E-CLK-READ` "after its retries" is false (only a GET 429 is retried once; `clickup_api.py` about lines 172, 186 to 195 and 216 to 223); `E-CLK-RATE-LIMITED` "after the time shown" is true (`iterclick.py` about lines 801 to 802 adds `retry_after`); `E-CLK-APPROVAL-STALE`, `E-CLK-NOT-APPROVED` ("so nothing was written") and `E-CLK-DELETE-REFUSED` ("nothing was sent") belong to steps S5 to S8 and the C-0 probe that this version does not build (`SKILL.md` lines 29 to 30 and 77 to 80), so the driver cannot confirm them; the design (page lines 751, 755, 800, 838) says the refusal comes before that step's first call, which backs "this step wrote nothing" and "no delete was sent" but not "nothing was written" for the whole run (a stop at S7 comes after S6 wrote); `E-CLK-WRITE-UNKNOWN`, `E-CLK-WRITE-FAILED`, `E-CLK-DRIFT` and `E-CLK-DUPLICATE-FOUND` get their verdict from the design or the driver, whichever builds them. Record the audit's open items (a sentence that the driver cannot confirm and that the plan leaves) as "design-backed, driver not built".

Acceptance criteria:
- `.dev/brainstorms/20261210-iteration-clickup-skill/c1d-told-audit.md` has no placeholder marker left, a row for every code whose told sentence or matrix row carries one of the claim words above (each row names a driver file and line, or "not built in this version" with the design line that backs it), and a final list "to change" naming each sentence that Task 5 will reword and each that is left.
- No file other than the audit is changed by this task.

## Task 5: Reword the told sentences the audit finds false, in the data and in `refs/errors.md` together (R-4)

Depends on: Task 4

Edit `src/superclaude/skills/sc-iteration-clickup-protocol/data/error-codes.json` and `src/superclaude/skills/sc-iteration-clickup-protocol/refs/errors.md`, and change nothing the audit's "to change" list does not name. At least: the `told` of `E-CLK-READ` becomes "A ClickUp read failed, so the run stopped there; run resume when ClickUp answers again." in the data (about line 166) and in the Told cell of its row in `refs/errors.md` (line 26), character for character equal; the `told` of `E-CLK-APPROVAL-STALE` and `E-CLK-NOT-APPROVED` say "so this step wrote nothing" in place of "so nothing was written"; the `told` of `E-CLK-DELETE-REFUSED` says that no delete was sent in place of "nothing was sent". Each reworded sentence is equal in the data and in `refs/errors.md`. If the audit finds a row of the Error handling table of `SKILL.md` or a `meaning` that repeats a reworded sentence or makes the same claim, make it equal in the same way. Do not touch `exit`, `kind`, `steps` or any other `told`.

Acceptance criteria:
- `data/error-codes.json` still loads as JSON and lists each code once; `git diff` of the two files shows only the sentences named by the audit; the Told column of `refs/errors.md` equals the `told` of every code, cell by cell (the existing comparison in `tests/skills/test_iteration_clickup_protocol.py`, about line 342, passes).
- `rg -n 'after its retries|nothing was written|nothing more was written|nothing was sent' src/superclaude/skills/sc-iteration-clickup-protocol` prints nothing, or only a sentence that the audit records as backed by the code (named in the audit).
- Dependents kept working: `tests/skills/iteration_clickup/test_data_files.py`, `tests/skills/test_iteration_clickup_protocol.py` and the command test `tests/commands/test_iteration_clickup_command.py` pass.

## Task 6: Pin the told sentences against the claims the audit found false (R-4)

Depends on: Task 5

Edit `tests/skills/iteration_clickup/test_data_files.py`: add a closed tuple `TOLD_CLAIMS_THE_SKILL_CANNOT_BACK` holding the claim phrases that Task 5 removed ("after its retries", "so nothing was written", "nothing more was written", "nothing was sent", or exactly the phrases the audit lists), and make `check_error_codes` return a problem for any code whose `told` or `meaning` contains one of them, naming the code and the phrase. Add one entry to the dict of failing cases (`ERROR_CODE_BREAKS`, a dict of lambdas over the list of codes that the parametrized `test_error_code_check_fails_on` runs, for example `lambda codes: _find(codes, "E-CLK-READ").update(told="... after its retries ...")`) per phrase, each putting the old sentence back on the code that had it. Read the file's `check_error_codes`, `_find` and `ERROR_CODE_BREAKS` first and follow their form.

Acceptance criteria:
- `check_error_codes` returns no problem on the real data and returns a problem for each of the failing cases; the check names no count and sets no limit.
- `env -u CLICKUP_API_TOKEN uv run pytest tests/skills/iteration_clickup/test_data_files.py -q` passes, and `uvx ruff@0.15.20 check` and `format --check` on the file are clean.

## Phase 3: The design text agrees with the driver

## Task 7: Correct the design page and the tracked design copy on S9, retries and one word (R-3, R-5)

Edit in place, never re-copy, the page `docs/designs/sc-iteration-clickup.md` and the tracked copy `.dev/brainstorms/20261210-iteration-clickup-skill/design-spec.md` (the copy's line numbers run two higher; the page holds names left out and the copy does not, so each file is patched with the same text change and the two stay different from each other). Find each place by its text, not by line number.

First check the safety rule that M-3 turns on: search both files for any design line that says the receipt or `Status: complete` may be written after a failed read or a rate limit at S9 (rows 493, 817, 819, 821, section 7 on `receipt.json`, and the exit-code lines). The expected answer is none; if one is found, stop, write the question into `result-build-c1d.md` and make no row edit.

Then:
- Code table rows of `E-CLK-RATE-LIMITED` (page 865) and `E-CLK-READ` (page 866): the kind cell reads `stop` in both; the `E-CLK-READ` meaning cell reads "a GET failed; only a 429 is retried (once), so any other failure stops at the first" and no longer says "after its retries" or "marked incomplete". Row `E-CLK-PAGE-CAP` (page 864) keeps "stop (in S9 a note only)".
- Exit-code lines (page 499 and 843, and the same sentence in the paragraph "Rules every verb follows", page 1062, copy 1064, found by that text (M1)): "3 a read failed after its retries" says that a ClickUp read did not finish (a 429 whose wait is within the maximum wait is waited for and retried once; a 429 whose wait is over the maximum, and any other failure, stops at once); a failed GitHub read is never a stop; nothing is written to ClickUp. The words "(ClickUp or GitHub)" and "nothing written" of page line 499 are dropped (M3).
- The word "router": page line 176 (copy 178) "The router writes the `DECISION NEEDED:` instruction" becomes "The protocol file writes the `DECISION NEEDED:` instruction". Page line 103 (copy 105) holds the word only inside a quotation of the planning design ("router, 18 refs, 9 scripts, 30 template files") and lines 125 and 127 name "its router paragraph" as the earlier paragraph of this design; keep a quotation and a name of an older paragraph as they are (like page line 239, which names the old word on purpose), and list this as a deviation for the result file (the brief names line 103).

Acceptance criteria:
- In both files the rows of `E-CLK-RATE-LIMITED` and `E-CLK-READ` contain no "in S9 a note only", no "after its retries" and no "marked incomplete"; `rg -n 'in S9 a note only' <both files>` finds only the row of `E-CLK-PAGE-CAP`; `rg -n 'after its retries' <both files>` prints nothing; and the text of the page at the rows 493, 817, 819, 821 and 864 to 866 no longer disagrees with itself on S9 (read after editing and stated in the result file).
- `rg -n 'ClickUp or GitHub' <both files>` prints nothing, and each of the three changed exit-code lines in both files says "to ClickUp" (M3).
- `rg -n 'The router writes' <both files>` prints nothing; `rg -n -i 'router' <both files>` finds only the quotation of line 103 (105), the two uses at lines 125 and 127 and the deliberate use at line 239 (241).
- `git diff` of each file shows only the lines of this task, which include the exit-code sentence of the paragraph "Rules every verb follows" (M1), and no real ClickUp id or person's name is added to the page.
- `env -u CLICKUP_API_TOKEN uv run pytest tests/skills/test_iteration_clickup_protocol.py tests/commands/test_iteration_clickup_command.py -q` passes (this proves only that nothing else broke: neither file reads the design page).

## Task 8: Copy the corrected tracked design copy over the planning worktree's copy (R-3, F-5 rule)

Depends on: Task 7

Save `sha256sum` of every file under `/home/coder/workspaces/worktrees/IronClaude/iteration-planning-skill/.dev/brainstorms/20261210-iteration-clickup-skill/` (found with `find ... -type f`, sorted) to `./artifacts/t8-before.sha256`. Then copy `.dev/brainstorms/20261210-iteration-clickup-skill/design-spec.md` of this worktree over `/home/coder/workspaces/worktrees/IronClaude/iteration-planning-skill/.dev/brainstorms/20261210-iteration-clickup-skill/design-spec.md` with one `cp`. This is the one write outside this worktree that is allowed; that file is untracked there. Save the same listing again to `./artifacts/t8-after.sha256`. Run no git command in the planning worktree.

Acceptance criteria:
- `cmp` of the two `design-spec.md` files prints nothing and exits 0; `rg -n 'in S9 a note only|after its retries|The router writes|ClickUp or GitHub' ` on the planning worktree copy finds only the `E-CLK-PAGE-CAP` row.
- `diff ./artifacts/t8-before.sha256 ./artifacts/t8-after.sha256` shows a difference only in the line of `design-spec.md`.

## Phase 4: Sync, checks and the result file

## Task 9: Sync, run the checks, write the result file and hand off the commit (R-7 to R-10)

Depends on: Task 2, Task 3, Task 6, Task 8

In this worktree run `make sync-dev`, then `make verify-sync`, `make lint-architecture`, `uvx ruff@0.15.20 check` and `uvx ruff@0.15.20 format --check` on the changed Python files, and `env -u CLICKUP_API_TOKEN -u ITERCLICK_LIVE_READ -u ITERCLICK_LIVE_CONFIG uv run pytest tests/skills/iteration_clickup tests/skills/test_iteration_clickup_protocol.py tests/skills/test_iteration_clickup_return_contract.py tests/commands/test_iteration_clickup_command.py tests/skills/test_worker_contract.py tests/skills/test_turn_end_marker.py tests/commands/test_frontmatter_delimiters.py -q`. Write the outputs under `./artifacts/` of this package (for example `./artifacts/t9-tests.log`). A failure is judged against the recorded run `.dev/tasks/done/TASK-WF-incrementC1Cv2-20261215-055028/artifacts/t11-tests.log`; never check out, stash or reset to rerun the base commit.

Then create the stub `.dev/brainstorms/20261210-iteration-clickup-skill/result-build-c1d.md` first and fill it: the plan paths and the result of this plan's review (full reviewers, or what happened if the debate orchestrator did not resume within 15 minutes and the single-reviewer route with a second independent reviewer was used); a part for each of M-1 to M-5 and N-1 to N-5 with its files and the finding's real line numbers (the verification's numbers for `refs/return-contract.md` do not exist); N-2 skipped (the test parser needs the layout) and N-3 skipped (the wording slips are in the finished C-1c result file, which is not edited) with the reasons; the record that the plan review of C-1c fell back to one reviewer (`.dev/reflect/pre-incrementC1Cv2-20261215055234/adversarial/merged-verdict.yaml`, merge method `single-reviewer-fallback`) and was not re-reviewed; the audit of Task 4 in short with the path of `c1d-told-audit.md`; the deviations (page line 103 and the lines naming "its router paragraph" left as a quotation and a name, with the reason); test and lint output; and what is not verified (no live ClickUp call; S5 to S8 codes backed by the design only; the planning worktree copy written once). Stage `.dev/tasks` and never stage anything under `.claude/`.

Hand-off, done by the builder after the executor ends (a plan task cannot run after the executor): commit the changed files, the audit, the result file, the plan review folders under `.dev/reflect/` and `.dev/tasks` (never `.claude/`), and push the branch `clayphi/iteration-clickup-build-c1` to `origin` with a normal push; no pull request.

Acceptance criteria:
- `make verify-sync` and `make lint-architecture` exit 0, ruff 0.15.20 is clean on every changed Python file, and the test run passes except for failures that also appear in the recorded C-1c run (each named in the result file).
- `git status --short` shows no path under `.claude/` staged and no path under `src/superclaude/skills/sc-iteration-clickup-protocol/scripts/`, `src/superclaude/skills/sc-iteration-plan-protocol/`, `tests/skills/test_iteration_plan_protocol.py`, `docs/designs/sc-iteration-plan.md` or `.dev/tasks/done/`; `git diff HEAD -U0 -- src tests docs` shows no added line that matches `at most [0-9]|MAX_LINES|<= [0-9]+ lines` (`.dev/` is left out of the diff on purpose, because plan and review files quote that pattern).
- The result file has no `{{RF_PLACEHOLDER` marker, has a part for each of M-1 to M-5 and N-1 to N-5 with its files, lists the skipped items, the deviations and what is not verified, and records the review route of this plan and the C-1c fallback.
