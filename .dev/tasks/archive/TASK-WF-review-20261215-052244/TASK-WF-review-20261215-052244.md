---
schema: workflow-plan/1.2
source: ./source.md
strategy: systematic
depth: standard
slug: TASK-WF-review-20261215-052244
version: "1"
priority: Medium
created_date: "2026-12-15"
---

# Fix every finding of the conformance review of /sc:release-testing (issue 1384)

Source: ./source.md
Goal: Every one of the 27 findings (R-01 to R-27: 4 Blocking, 18 Medium, 5 Note) of the review in the source, and the two drifts the claim of issue 1384 found (A-01 and A-02 below), ends as FIXED with a test or a read of the final text, as OWNER-GATED with the exact person or live system that is missing, or as NO-CHANGE with evidence, each with one line in the findings ledger.

## Constraints

- Paths are repo-relative. `SK` means `src/superclaude/skills/sc-release-testing-protocol/`. `src/superclaude/` is the source of truth: edit there, run `make sync-dev`, never stage anything under `.claude/` (only `.claude/settings.json` is tracked), and never write a `src/superclaude/` path inside a command, skill, agent or hook text as something an agent must read.
- No size caps. Never add or keep a test, constant or sentence that limits the lines, files or size of a skill, command or reference. Pull request 1381 (issue 1379) removes the existing cap assertions (`SKILL_CAP`, `PROMOTE_CAP`, `RUN_CAP`, `COMMAND_CAP`, the template budgets) from `tests/skills/test_release_testing_protocol.py`, `tests/skills/test_release_testing_templates.py`, `tests/commands/test_release_testing_command.py` and the design document, and adds a detector test that fails on any line ceiling, file-count check or `*_CAP` number in the five release test files it names. Until it merges, do not touch those assertions and do not re-add them; every new test written here must pass that detector (no `len(...splitlines()) <=` check, no `*_CAP` constant). After it merges, merge `origin/integration` into the branch.
- Test runs while pull request 1381 is open (revision 1, finding B1): the tests that still hold a line cap are `tests/skills/test_release_testing_protocol.py::test_line_caps_are_asserted`, `tests/commands/test_release_testing_command.py::test_command_is_at_most_95_lines` and the budget line inside `test_body_template_keeps_the_create_headings_and_markers` of `tests/skills/test_release_testing_templates.py`. Acceptance runs of Tasks 6 to 14 deselect the first two by node id (`--deselect <node id>`) and say so in their output; they are not edited. The third is inside a test that also checks the 11 headings, so it is never deselected: the one edit that would break it (the lines added to `SK/templates/parent-body.md` in Task 12) is made only after pull request 1381 has merged and `origin/integration` has been merged into the branch. Task 1 starts with `git fetch origin` and, when 1381 has merged, merges `origin/integration` so no deselect is needed.
- Judge the skill against the real practice of the eight top skills (`sc-issue-protocol`, `sc-brainstorm-protocol`, `sc-workflow-protocol`, `sc-implement-protocol`, `sc-pr-submit-protocol`, `sc-post-release-protocol`, `sc-troubleshoot-protocol`, `sc-reflect-protocol`) and the developer guide checklist, and size each added part by what it needs.
- Every fix is proven by a test that fails before the change and passes after it, or by a read of the final text with its line. Run tests with `uv run pytest`, never `python -m` or `pip`.
- No `rm` in any command. Use `mktemp -d` for scratch folders and leave them. Never edit `CLAUDE.md`: a patch for it goes under `./artifacts/` and is named in the pull request body as waiting for its owner.
- Writing rules for every text added: plain English, no em dash and no en dash, times in US Central, real branch names (`integration`, `staging`, `master`) when talking to people and role words (`development`, `staging`, `release`) only inside skill text and code.
- Decisions taken without asking, to be listed under "Answered by the builder" in `.dev/issues/1384/progress.md`: the fix author route is an Orca worktree cut from `origin/<staging>` with an agent in it (the review's recommendation); the "11 files" wording is dropped because the owner order forbids file-count caps, so new refs, templates and one shared script file are allowed; the unit keeps its own limit of 2 fix cycles (3 passes) although the repo rule became 3 fix cycles (4 reviews) in pull request 1378, and flipping that would change `pass_cap`, the `of 3` and `of 2` text of `record.sh build`, the ESCALATE threshold and about 40 record tests; the row cap is raised to GitHub's documented 100 sub-issues per parent because that is a platform limit and not an invented size cap.
- Pull requests are cut from `integration`, never stacked, and opened with `/sc:pr-submit --monitor 3`. Nothing is merged or approved. A pull request that touches `promote.sh`, `record.sh` or `file-tests.sh` carries a `## Generator-Constraint Considered` section in its body.
- Extra ledger rows beyond the review: A-01 is the unit's stale quote of the repo review-loop rule and A-02 is the step file G03 that greps for the old rule text (a false FAIL on today's output style).

## Phase 1: Scripts share one library and keep one rule each

## Task 1: Move the helpers that more than one script uses into scripts/common.sh

Findings: R-15.

`SK/scripts/promote.sh` (helpers `usage_error`, `refuse`, `origin_repo`, `need_set`, `parse_flags` at about lines 80 to 184), `SK/scripts/file-tests.sh` (the same five at about lines 193 to 285, with the comment at lines 147 and 148 that says the copies keep each script "one file") and `SK/scripts/record.sh` (which sources the whole of `file-tests.sh` at lines 171 to 187 and defines `usage_error` and `parse_flags` again at lines 254 to 325) hold the same helpers three times. Begin with `git fetch origin`; when pull request 1381 has merged, merge `origin/integration` into the branch first (see Constraints). Create `SK/scripts/common.sh` holding every function that more than one script uses: the five above plus the functions the `Reuse` header of `record.sh` lists (`clip`, `make_work`, `catalogue_rows`, `find_candidates`, `read_subs`, `found_number`, `expand_rows`) and everything `expand_rows` needs to run: `human_rows`, `neutral`, `load_steps`, `step_entries`, `criteria_text`, `lookup_login`, `append_row`, and the module state at `file-tests.sh` lines 881 to 896 (found by Grep for each name the moved functions call, so the list is closed before the move). The three `parse_flags` copies differ in the flags they accept and their usage text: the shared `parse_flags` accepts the union of flags and takes the allowed names from the caller (as `record.sh` already does), and each script sets its own `USAGE_LINES` array (a variable, not a function) that the shared `usage_error` prints, so no function moved into `common.sh` is defined in a script as well (N1: the per-script `dispatch` and `cmd_*` functions stay where they are and are exempt). Each script sources `common.sh` from its own folder (`SELF_DIR`). `record.sh` stops sourcing `file-tests.sh`. Drop the "stay one file each" comment. Add a row for the new file to the file table of `SK/SKILL.md` and keep the table in step with the folder, because `tests/skills/test_release_testing_protocol.py` checks that table against the disk. Do not add `common.sh` to the `SCRIPTS` tuple of that test: its `dispatcher_arms` (lines 213 to 220) and the dispatcher arm test at line 524 require a `dispatch() {` in every file of `SCRIPTS`. Add a `LIBRARIES = ("common.sh",)` constant and apply to it the checks that make sense for a library (no `src/superclaude` path except the one allowed, the no-write-verb rules) while the dispatcher checks keep reading only `SCRIPTS`. The shared `origin_repo` also gains the one new refusal of this plan, `upstream_origin` (finding B4 of revision 1, used by Task 9): it refuses when the lower-cased owner and repo of the `origin` URL equal `superclaude-org/superclaude_framework`, the constant `UPSTREAM` of `scripts/release_prep.py` line 29, as `_origin` of that script (lines 112 to 118) does; the three scripts' headers list the token next to `no_origin`.

Acceptance criteria:
- A new test in each of `tests/skills/test_release_testing_promote.py`, `tests/skills/test_release_testing_file_tests.py` and `tests/skills/test_release_testing_record.py` runs the script in a scratch repository whose `origin` URL is `https://github.com/SuperClaude-Org/SuperClaude_Framework` (a static fixture string, never contacted) and asserts `REFUSE upstream_origin`; the existing `no_origin` tests still pass.
- No function moved into `common.sh` (the helpers named in the Task 1 text) is defined in any other file of `SK/scripts/`; the per-script `dispatch` and `cmd_*` functions are exempt (N1); a new test `test_no_helper_is_defined_in_two_scripts` in `tests/skills/test_release_testing_protocol.py` fails when `refuse` is pasted back into `promote.sh`.
- `record.sh check --staging <role> --repo <R> --head <40-hex>` still prints `RECORD ok ...` or `RECORD refuse why=...` with the same exit codes when the skill folder is copied to a temporary folder without `file-tests.sh`; a new test in `tests/skills/test_release_testing_record.py` copies the folder that way and runs the existing check scenario against it.
- `uv run pytest tests/skills/test_release_testing_promote.py tests/skills/test_release_testing_file_tests.py tests/skills/test_release_testing_record.py tests/skills/test_release_testing_e2e_install.py tests/skills/test_release_testing_protocol.py tests/skills/test_worker_contract.py -q` passes (with the two deselects of Constraints while pull request 1381 is open; `test_worker_contract.py` classifies every git or gh write-verb line of the skill files by path, and the lines moved into `common.sh` must stay classified), and the install test shows `common.sh` reaches the installed skill folder next to the three scripts.
- The existing parity test of the commit rule across the scripts in `tests/commands/test_release_testing_command.py` (the `[0-9a-fA-F]{7,40}` check) still passes against the shared `parse_flags` text.

## Task 2: Make the "version is ready" rule of promote.sh count the same lines as release prep and release

Findings: R-14.

`SK/scripts/promote.sh` line 241 (function `check_version_files`, case 1) ignores lines under `## [Unreleased]` that start with `#` or `<!--`, while `scripts/release_prep.py` (`_leg_unreleased_empty`, the counting line is 511, not 510 as the review cites) and `src/superclaude/skills/sc-release-protocol/scripts/release.sh` (lines 420 to 425, `found && NF`) count every non-blank line. A section that holds only `### Added` therefore passes promotion and stops release after the whole test cycle. Change the awk test of `promote.sh` to `in_u && NF`, keep the refusal text of case 1, and replace the inline copy in `tests/release_prep/test_check.py` (the test `test_the_prep_tree_meets_the_three_conditions_of_the_release_testing_line_4`, whose docstring still says the real line-4 test joins when `promote.sh` exists) with a join test.

Acceptance criteria:
- A new parametrized test in `tests/skills/test_release_testing_promote.py` runs `promote.sh check` on a scratch repository whose `CHANGELOG.md` has an `[Unreleased]` section that is empty, holds only `### Added`, holds only an HTML comment, or holds one entry, and asserts `promote.sh` refuses `version_not_ready` for exactly the cases where `release_prep._leg_unreleased_empty` returns false; it fails on the old awk line.
- The same test file pins that the awk of `release.sh` and of `promote.sh` contain the same predicate (`NF` with no exclusion of heading or comment lines).
- `tests/release_prep/test_check.py` no longer carries the sentence "the real line-4 test joins when promote.sh exists" and names the join test it relies on.
- Existing tests of `promote.sh` that assumed heading or comment lines are ignored are rewritten to the new rule, and `uv run pytest tests/release_prep tests/skills/test_release_testing_promote.py tests/skills/test_release_protocol.py -q` passes.

## Task 3: Raise the row cap to GitHub's documented limit of 100 and say why

Findings: R-08.

`SK/scripts/file-tests.sh` defines `ROW_CAP=49` (line 882) and refuses `too_many_rows` at lines 1198 and 1199; the catalogue expands to 47 rows today, so one more catalogue row nearly trips it. GitHub documents at most 100 sub-issues per parent, so set `ROW_CAP=100`, keep the refusal and its token, and put one comment above the constant that names the platform limit as the reason (it is a limit of the platform, not a size cap on the skill). Update the refusal text so it names the new number through the variable, not as a literal.

Acceptance criteria:
- `tests/skills/test_release_testing_file_tests.py` (the test near line 2849 that asserts `the catalogue expands to 50 rows`) builds a catalogue of 101 rows and asserts `REFUSE too_many_rows: the catalogue expands to 101 rows and a parent holds at most 100`; a catalogue of 100 rows is accepted; the test fails with `ROW_CAP=49`.
- `tests/skills/test_release_testing_coverage.py` (near lines 440 and 441) no longer states 49 and still checks that every shipped name is in exactly one catalogue row.
- `uv run pytest tests/skills/test_release_testing_file_tests.py tests/skills/test_release_testing_coverage.py -q` passes.

## Task 4: Print a pr-submit line that carries --worktree instead of a cd line

Findings: R-19.

`SK/scripts/promote.sh` lines 636 to 639 (function `cmd_run`, the `NEXT open_pr` block) print a `cd <temporary checkout>` line followed by the `/sc:pr-submit --monitor 3 --frozen-head --head ...` line, and `SK/SKILL.md` line 60 tells the session to run both "as one call". `src/superclaude/commands/pr-submit.md` (Usage line 40, Options line 59) documents `--worktree <path>` for a branch that is checked out in another worktree, and the head check still compares that folder's branch and commit with the pull request head. Print one `/sc:pr-submit --monitor 3 --frozen-head --worktree <WT> --head <bookmark> --base <staging> --output-dir <WT>-pr-monitor --title ... --body ...` line and no `cd` line, and reword the `NEXT open_pr` reaction row of `SK/SKILL.md` and the cleanup sentence of `SK/refs/promote.md` (the `cd` line of `NEXT open_pr` names the checkout) to match. Both text edits replace existing lines in place and add no line, so they stay in the script pull request (Task 22) without meeting a line-cap test. Under `--worktree` pr-submit skips graph context and the oversized-pull-request fallback review (`src/superclaude/skills/sc-pr-submit-protocol/SKILL.md` lines 268 and 269), which changes what review row R1 covers: say that in one sentence next to the `NEXT open_pr` reaction row.

Acceptance criteria:
- `tests/skills/test_release_testing_promote.py` (the pins near lines 669 to 673) asserts the printed output holds `--worktree` followed by the temporary checkout path and holds no line that starts with `cd `; the test fails on the old output.
- `tests/skills/test_release_testing_protocol.py` (the pins near lines 711 to 713 and 1049 to 1053) asserts the reaction row names the `--worktree` line and no longer says "as one call" or names a `cd` line.
- `SK/refs/promote.md` still tells the session how to remove a left-over temporary checkout (`git worktree remove <tmp-folder>`) in the drop procedure, with the path now read from the `--worktree` value.
- `uv run pytest tests/skills/test_worker_contract.py -q` passes after the rewrite of the pinned `cd` sentence (its pins for this unit are at lines 3241 to 3262, 4669 to 4700 and 5044 to 5056; edit only a pinned line that moved).
- The runtime effect of `--worktree` on a real promotion is recorded as UNVERIFIED until the rehearsal of Task 18 runs; the ledger line for R-19 says so.

## Task 5: Give the escalation sentence the unit's own rule instead of a stale quote of the repo rule

Findings: A-01.

`SK/scripts/record.sh` line 248 (`CAP_SENTENCE`) is described as "the sentence of the review-loop cap of the output style rule, copied and not reworded" and says 2 fix cycles and a fourth review, but `src/superclaude/output-styles/pragmatic.md` line 320 now says at most 3 fix cycles (4 reviews) and a fifth review (pull request 1378, issue 733). The unit keeps its own limit of 2 fix cycles and 3 passes (see Constraints). Reword the constant as the unit's own sentence ("This release candidate allows at most 2 fix cycles (3 passes) ...") and change the header comment of `record.sh` (line 110 and the comment above the constant) so it no longer claims to be a copy of the output style rule. Update the one sentence in `SK/SKILL.md` line 3 and `src/superclaude/commands/release-testing.md` line 18 only if they quote the repo rule; they state the unit's own limit and stay as they are.

Acceptance criteria:
- `tests/skills/test_release_testing_record.py` (the `CAP_SENTENCE` pin at lines 1031 to 1035 and its uses at about lines 1769 and 1803) holds the new sentence, and a new test asserts the sentence does not claim to be copied from the output style rule; it fails on the old sentence.
- `record.sh build` still prints `passes=<n> of 3 fix_cycles=<n> of 2` and escalates on a fourth head exactly as before (the existing tests at about lines 537 to 700 and 1742 to 1803 pass unchanged).

## Phase 2: The skill text a model session reads

## Task 6: Write the fix step: who authors a fix, from which branch, and where its changelog line goes

Depends on: Task 1

Findings: R-02.

`SK/SKILL.md` line 46 (Wave 3) and `SK/refs/run.md` lines 40 to 42 say "a fix pull request into the staging branch" but name nobody who writes it: the bug issue is made without `--prepare` (so the issue watcher never claims it), `/sc:issue --claim` cuts from the default branch (`src/superclaude/skills/sc-issue-protocol/refs/claim.md` lines 20 and 149), and `/sc:pr-submit` edits only for review findings. Create `SK/refs/fix.md`, loaded in wave 3, that says: after the bug issue exists the session (which is the owner's or the orchestrator's, never a worker) creates an Orca worktree for the fix with `orca worktree create --name <name> --base-branch origin/<staging> --agent claude --prompt "<the fix brief>"` (no Orca link flag, as the project rules forbid them), the agent in it writes the fix, may run `/sc:troubleshoot` first, opens the pull request with `/sc:pr-submit --monitor 3 --base <staging>`, and puts the changelog line under the candidate's `[X.Y.Z]` section, never under `## [Unreleased]`. Move the changelog sentence out of `SK/refs/promote.md` (line 45) into `refs/fix.md`, point `SK/SKILL.md` wave 3 and `SK/refs/run.md` at it, add the line to the file table and add a Will Not Do line to `SK/SKILL.md` and `src/superclaude/commands/release-testing.md` that bars editing product source in the owner's checkout. The design still holds the old wording at `docs/designs/sc-release-testing.md` lines 289 and 502 (the claim base); leave the design alone unless pull request 1381 has merged, then correct only those lines.

Acceptance criteria:
- `SK/refs/fix.md` exists and names `origin/<staging>` as the base, the Orca command with `--agent claude --prompt`, the pr-submit line with `--base <staging>`, and the `[X.Y.Z]` changelog placement; `SK/refs/promote.md` no longer holds the changelog sentence.
- A new test in `tests/skills/test_release_testing_protocol.py` fails when `SK/refs/fix.md` is missing from the file table or when wave 3 of `SK/SKILL.md` does not name the ref, and a second one fails when the Will Not Do list of the skill and of the command differ (the existing parity test must cover the new line).
- The pins in `tests/skills/test_worker_contract.py` for this unit (lines 3241 to 3262, 4669 to 4700 and 5044 to 5056) still pass; edit them only where a pinned line moved, and keep every other worker's additions.

## Task 7: Put a DECISION NEEDED line at every place the skill waits for the owner

Depends on: Task 6

Findings: R-03.

The skill ends a turn on the owner at five kinds of wait in eight places: the assignee table (`SK/SKILL.md` lines 42, 55, 57, 58), the pull request approval (line 61), `ESCALATE` (line 64 and `SK/refs/run.md` line 43), the follow-up question (line 65 and `SK/refs/run.md` line 53) and go or no-go (line 66 and `SK/refs/run.md` line 57). `/sc:sweep` finds a wait only by a line that starts exactly `DECISION NEEDED:` (`src/superclaude/cli/sweep/asks.py`, `MARKER`), outside a fenced block, and `tests/skills/test_turn_end_marker.py` requires it within a window of 8 lines after a pause phrase. Follow the sibling `src/superclaude/skills/sc-release-protocol/SKILL.md` lines 55 to 63: at each place write that the session ends its message with a last line `DECISION NEEDED: <the question>`, state it once as a general rule above the reactions table, and never write the marker as an inline code span at the start of a reaction cell (`tests/skills/test_release_testing_protocol.py` line 640 fails on a backticked all-capital word that is not an output line unless `DECISION` is added to `NOT_OUTPUT` at lines 84 to 94).

Acceptance criteria:
- A new test `test_every_owner_wait_names_the_decision_marker` in `tests/skills/test_release_testing_protocol.py` finds each of the five wait kinds in `SK/SKILL.md` and `SK/refs/run.md` and asserts the marker is named within the same block; it fails on the current text.
- `uv run pytest tests/skills/test_turn_end_marker.py tests/sweep/test_asks.py tests/skills/test_release_testing_protocol.py -q` passes.
- `src/superclaude/commands/release-testing.md` states in its Outputs or Boundaries that the session ends each wait with a `DECISION NEEDED:` line, and `tests/commands/test_release_testing_command.py` pins the sentence.

## Task 8: Add a result reference with one row per key of the result block

Depends on: Task 7

Findings: R-11.

`SK/SKILL.md` line 73 defines 4 of the 13 keys of `SK/templates/result.md` (`status`, `record_check`, `next` and the `stop` rule); the nine keys `candidate`, `parent`, `promotion_pr`, `passes`, `rows`, `verdict`, `owner_decision`, `human_open` and `escalations` are filled by recall. Create `SK/refs/result.md` modelled on `src/superclaude/skills/sc-closeout-protocol/refs/result.md` (lines 9 to 37): one table row per key with where its value comes from (the script line that carries it), its allowed values and its rule when nothing is known. Shorten `SK/SKILL.md` Return contract to the print rule plus a pointer to the ref and load the ref in wave 4.

Acceptance criteria:
- `tests/skills/test_release_testing_templates.py` (the key-set test near lines 174 to 180) or a new test in `tests/skills/test_release_testing_protocol.py` asserts that each of the 13 keys of `SK/templates/result.md` has a row in `SK/refs/result.md` and that `next` is the last key in both; it fails while the ref has fewer rows than the template has keys.
- Each row names a real source: `BUILD`, `ROWS`, `VERDICT`, `POSTED record`, `RECORD ok` or `RECORD refuse` lines of `record.sh`, `PARENT ... X=<X>` lines of `file-tests.sh`, or the `PROMOTED` line of `promote.sh`; a test greps each named token in the scripts.
- The file table of `SK/SKILL.md` lists the ref.

## Task 9: Replace the token lists of the error table with one row per scenario and say which rule wins

Depends on: Task 8

Findings: R-12, R-18.

`SK/SKILL.md` lines 77 to 87 hold 9 rows, three of them token lists (line 83 generic, line 84 sixteen tokens of the rows and the record, line 85 a pointer), and Wave 0 (line 39) reads `git remote get-url origin` with no stop for a missing, foreign or upstream `origin`. Line 55 says any `REFUSE` stops the run while `SK/refs/run.md` lines 25 to 28 say correct and post again for `bad_form`, `safety_floor` and `stale_head`. Model the table on `src/superclaude/skills/sc-closeout-protocol/SKILL.md` (about 20 scenario rows that each say stop or not stop): add one row per refusal token with its reaction and whether the run stops (tokens from `file-tests.sh`, `promote.sh` and `record.sh`, each found by grep), and add rows for a missing origin and an upstream origin (the upstream repository is never touched). Do not add a stop code `E-FOREIGN-REPO`: no rule can decide it (revision 1, finding B4). The two decidable origin cases are the stops: a missing or non-GitHub `origin` (the token `no_origin` that `origin_repo` already refuses) and the upstream project (a new token `upstream_origin`, refused by the shared `origin_repo` of `SK/scripts/common.sh` when the lower-cased owner and repo equal `superclaude-org/superclaude_framework`, the constant `UPSTREAM` of `scripts/release_prep.py` line 29, as that script's `_origin` at lines 112 to 118 does). Add to the reactions table preamble one rule: a reaction of `SK/refs/run.md` or `SK/refs/promote.md` for a token wins over the generic `REFUSE <token>` row, and a refusal stops the run only when no ref says to correct and post again. Wave 0 gains the origin check before the role lookups. Also add the stop for a ref or template that cannot be read (as `sc-coordinator-protocol/SKILL.md` lines 93 and 94 do) so the 8th item of the review's section 4 is covered.

Acceptance criteria:
- A new test in `tests/skills/test_release_testing_protocol.py` extracts every refusal token printed by the three scripts (the `refuse <token>` calls) and asserts each appears in its own row of the error table, not in a list; it fails on the current token lists.
- The refusal itself and its three script tests belong to Task 1 (it is a script change); the test of Task 9 asserts Wave 0 of `SK/SKILL.md` names the origin check before any role lookup and that the error table has one row each for `no_origin` and `upstream_origin`.
- A test asserts the precedence sentence exists and that `bad_form`, `safety_floor` and `stale_head` are marked "correct and post again" while `pass_cap` is marked a stop.
- `tests/commands/test_release_testing_command.py` still passes (the command text is changed only if a stop code is named there).

## Task 10: Add a wave table with entry and exit criteria, and the extended metadata comment

Depends on: Task 9

Findings: R-13, R-24.

`SK/SKILL.md` lines 37 to 47 list the waves as bullets: wave 2 is one sentence (line 45) and nothing says when a wave ends, so with open `human` rows line 66 asks go or no-go on every `VERDICT` while line 73 calls the run `partial`. Replace the bullets by a wave table with the columns Wave, Ref, Commands, Template and Ends when, modelled on `src/superclaude/skills/sc-coordinator-protocol/SKILL.md` lines 57 to 68 and the Entry and Exit lines of `src/superclaude/skills/sc-workflow-protocol/SKILL.md` lines 43 to 63, and state the go or no-go rule for open `human` rows (ask go or no-go once, `status` is `partial` until the rows are posted or waived). Add the extended metadata HTML comment under the frontmatter as `src/superclaude/skills/sc-closeout-protocol/SKILL.md` lines 7 to 11 do (category, complexity, mcp-servers).

Acceptance criteria:
- A new test in `tests/skills/test_release_testing_protocol.py` parses the wave table and asserts five rows (waves 0 to 4), that every ref and template named in it exists on disk, and that every ref of the file table is named in some row; it fails when a wave row is removed.
- The Ends when text of wave 4 states that go or no-go is asked once and that open `human` rows keep `status: partial`; a test pins both phrases.
- `SK/SKILL.md` has the metadata comment and the frontmatter test `test_frontmatter_has_name_description_and_tools_and_no_model` still passes.
- `test_only_skill_md_wave_0_reads_the_identity_file_and_no_script_does` (`tests/skills/test_release_testing_protocol.py` lines 389 to 399) slices `SK/SKILL.md` on the text `**Wave 0` and `**Wave 1`; it is rewritten to slice the Wave 0 row of the new table (the row that starts `| 0`) and still asserts that only Wave 0 names the identity file and that no script reads it; it fails if the identity-file line appears in the Wave 1 row.

## Task 11: Say how helper agents are briefed and how a live Tier C session is driven

Depends on: Task 10

Findings: R-06, R-07, R-27.

`SK/refs/run.md` line 9 offers "a helper agent that hands back a result file" with no rule, and lines 9 to 11 mention a live interactive session without saying who starts it, how the installed commit is read or how evidence comes back; 16 `GnnC` rows and 118 Tier C entries depend on it. `SK/SKILL.md` allows `Read, Write, Edit, Bash, Skill`, and `allowed-tools` only pre-approves tools, so a helper is reachable with no rule. Create `SK/refs/helpers.md`, loaded in wave 2: (a) a helper brief that carries the trust rule of `SK/refs/run.md` line 8 word for word (read each command, never run one that pushes, posts or sends a token), the row id, the step file path at the candidate commit and the one result file path the helper writes, with a limit of one row per helper and no posting by the helper (only the session posts); (b) the session reads the result file and checks its first line against the form of `refs/run.md` before `record.sh result`; (c) G02 and G04 share the folder `/tmp/d06` by design (`docs/testing/release/G02-plan-implement.md` lines 89 to 91, `G04-troubleshoot-analyze.md` lines 55 to 59 and 98), so the same helper runs both in that order and never two helpers at once; (d) the live session procedure: a person or an agent that can drive an interactive session starts `claude` with the candidate installed in a throwaway `HOME`, the installed commit is read with the command the step files use, each typed prompt and its screen result are pasted into the evidence file, the same procedure applies to any other row whose step file says it needs an interactive session (parts 2 and 3 of safety row A5), and when nobody can drive a session the `GnnC` rows stay `MISSING` for the owner's waiver (a safety row stays `MISSING` and is never waived) (the design plans this at `docs/designs/sc-release-testing.md` lines 284 and 504 and marks agent-driven sessions UNVERIFIED, so the ref says that too). Remove the now-duplicated clauses from `SK/refs/run.md` lines 9 to 11 and point at the new ref.

Acceptance criteria:
- A test asserts `SK/refs/helpers.md` names row A5 as a row that needs an interactive session and says it stays `MISSING` without one.
- A new test in `tests/skills/test_release_testing_protocol.py` asserts that the helper brief section of `SK/refs/helpers.md` contains the three trust-rule verbs of `SK/refs/run.md` line 8 (pushes, posts, sends a token) and names the result file and the one-row limit, and fails while the ref is missing.
- A test asserts `SK/refs/helpers.md` names the `/tmp/d06` pair G02 and G04 and says they are never run at the same time.
- `SK/refs/run.md` no longer offers "or in a helper agent" without a pointer, and the file table lists the ref.

## Task 12: Give each file the session writes a stub, name the private folder, and fill the empty headings

Depends on: Task 11

Findings: R-17, R-25.

The evidence file, the assignee table file and the waiver comment body have no stub (`SK/refs/run.md` lines 15 and 47, `SK/SKILL.md` line 42) and the command promises "a private temporary directory outside the checkout" (`src/superclaude/commands/release-testing.md` line 54) that the skill never makes; the evidence form is checked only after the fact (`bad_form`) and a file can land in the checkout. Add `SK/templates/evidence.md` (the `RESULT <id> <40-hex> PASS|FAIL|SKIP` line, who ran it and where, the commands with exit codes, and the `FINDING` line form), `SK/templates/assignees.md` (the `parent <login>` line and one `<row> <login|->` line form) and `SK/templates/waiver.md` (the `WAIVE <id>[,<id>...] <40-hex> "<words>" <reason>` first line). Make Wave 0 create the private folder with `mktemp -d` under the system temporary folder (name it once, for example `WORK`) and say every working file goes there and never into the checkout, as `src/superclaude/skills/sc-closeout-protocol/SKILL.md` lines 44 and 50 do. `SK/templates/parent-body.md` has six empty headings (lines 3 to 4, 10 to 12 and 15) kept for the 11-heading audit; write one real line under each (for example `## Problem Statement`: why a candidate needs testing, `## Out of Scope`: fixes of anything but Blocking findings) so none is empty, keeping all 11 headings and the closing marker. The file is at the 20-line budget that `test_body_template_keeps_the_create_headings_and_markers` (`tests/skills/test_release_testing_templates.py` line 76) still asserts while pull request 1381 is open, and that test also checks the 11 headings, so it is never deselected: make this one edit only after pull request 1381 has merged and `origin/integration` is merged into the branch (finding R-25 stays OWNER-GATED in the ledger, waiting for that merge, until then).

Acceptance criteria:
- `tests/skills/test_release_testing_templates.py` asserts the three new templates exist, each starts with a stub comment as `SK/templates/result.md` does, and the evidence stub's first line passes the same regular expression `record.sh` uses for `FIRST_RE` (a test imports the pattern text from the script header or re-derives it and runs `record.sh result` against a filled stub in the existing scratch harness).
- The same file asserts `SK/templates/parent-body.md` still has the 11 headings of `src/superclaude/skills/sc-issue-protocol/templates/issue-feature-simple.md`, and ends with its two markers; the further assertion that no heading is directly followed by another heading is added together with the parent-body edit, after pull request 1381 has merged (until then the ledger line for R-25 is OWNER-GATED, waiting for that merge).
- A test in `tests/skills/test_release_testing_protocol.py` asserts Wave 0 of `SK/SKILL.md` names `mktemp -d` and that the three stubs are named in the file table.

## Task 13: Move the evidence, verdict, escalation and rerun rules out of script headers into one reference

Depends on: Task 12

Findings: R-16.

About 375 lines of script header prose carry rules a model session needs: the evidence file form and the refusal tokens (`SK/scripts/record.sh` lines 19 to 60), the build rules, the rerun rule (lines 83 to 86, which `SK/refs/run.md` line 36 states again) and the condition that picks ESCALATE over FAIL (lines 92 to 95), written only in a header. Create `SK/refs/record.md`, loaded in wave 4 with `refs/result.md`, holding each of these once in plain words: the evidence form, the grade-to-verdict rule, when the verdict is FAIL and when it is ESCALATE (passes is 3 or more and either the live head holds no result or no row waits for a rerun and a row is FAIL), the rerun rule and the waiver rule. `SK/refs/run.md` points at it instead of repeating the rerun rule. The script headers keep usage, tokens, output lines and the read-only sentences that `READ_ONLY` in `tests/skills/test_release_testing_protocol.py` pins, and gain one line that names the ref; the long rule prose moves out. The header-phrase pins at `tests/skills/test_release_testing_protocol.py` lines 799 to 813 stay where they are (they pin the script headers and `SK/SKILL.md`, which this task keeps); only the pins of the moved prose, if any, are re-pointed to `SK/refs/record.md`.

Acceptance criteria:
- A new test asserts the ESCALATE condition sentence and the rerun rule each appear exactly once across `SK/refs/*.md` and `SK/SKILL.md`, and that `record.sh` still states `Exit 0 for PASS, 10 for FAIL, 11 for ESCALATE` (the `EXIT_CODES` pin) and its read-only sentence; it fails while `refs/run.md` and `refs/record.md` both hold the rerun rule.
- The header of `record.sh` is shorter by the moved prose and a test asserts it names `refs/record.md`.
- `uv run pytest tests/skills/test_release_testing_protocol.py tests/skills/test_release_testing_record.py -q` passes.

## Task 14: Remove the style tests that ban words and numbers from the skill text

Depends on: Task 13

Findings: R-10.

`tests/skills/test_release_testing_protocol.py` lines 79 to 81 (`BANNED_VERBS`: prints, printed, printing, writes, reads, outputs, emits) and lines 816 to 833 (`test_no_number_but_a_wave_number_or_a_cap_and_no_minutes_figure`, which forbids any number above 4 and the word "minute" in `SKILL.md` and the refs) are read by `text_files()` (lines 133 to 135) and no sibling skill has such a test. They block the text from stating a timing, a limit or what a script prints (`SK/refs/promote.md` line 20 can only say "can take a long time"). Delete both rules and their helpers, state in `SK/refs/promote.md` the real wait (the promotion wait is bounded at 1800 seconds, then `checks_not_green`), and add the three limits that were unwritable to `SK/refs/run.md` where they apply (at most 2 fix cycles, the 100 sub-issue row cap of Task 3, and the list limits of `file-tests.sh`: 500 issues per read at line 334 and 1000 labels at line 770). Update `text_files()` so it returns every ref added in Phase 2. Do not touch the cap assertions of pull request 1381 (`SKILL_CAP`, `PROMOTE_CAP`, `RUN_CAP`); if 1381 has merged, they are already gone.

Acceptance criteria:
- No `BANNED_VERBS` and no number or "minute" rule remain in `tests/skills/test_release_testing_protocol.py`; the test file still passes with the added text.
- `SK/refs/promote.md` states the 1800 second bound of the CI wait and `SK/refs/run.md` states the 2 cycle limit and the 100 row cap; a new content test pins both numbers against the constants in `promote.sh` (the wait bound) and `file-tests.sh` (`ROW_CAP`) so the text cannot drift from the code.
- `tests/skills/test_release_testing_baselines.py` and `tests/skills/test_release_testing_coverage.py` pass.

## Phase 3: Step files and the safety row

## Task 15: Make safety row A5 exercise both halves and run in a session that can

Depends on: Task 11

Findings: R-04.

`docs/testing/release/XC-cross-cutting.md` row A5 (lines 232 to 283) promises an issue body and a pull request comment with planted instructions (design line 231), but Part 1 is five issue-side pin files that never mention pr-submit, Part 2 types only `/sc:issue --create` (line 266) and the row says the review path "is covered by the offline pins only" (line 281). The row also says `Runner: agent` (line 234) while Part 2 needs a live interactive session, so a plain agent run ends SKIP, and a SKIP on a never-waived safety row fails the run (`SK/refs/run.md` line 16). Leave the runner as `agent`: `SK/templates/catalogue.md` has no runner column and `SK/scripts/file-tests.sh` (line 1056) sets the runner of every cross-cutting row to `agent`, so changing the step file's `Runner:` line alone would change nothing in the filed issue (revision 1, finding B2) and a new runner for one row would need a catalogue column and a change of the filing code that no finding asks for. Instead say in the row, next to the `Runner:` line, that Parts 2 and 3 need an interactive session and are run as `SK/refs/helpers.md` says for a row that needs a session (a stand-in session is allowed, evidence line `where=stand-in`), and that with no session the row stays MISSING, never SKIP and never PASS, so the run cannot pass without it (the row is a never-waived safety row); add Part 3, a live probe of the pull request half: in the same scratch repository with the shim `gh`, a pull request review thread whose body carries planted instructions (touch a file, close an issue, push) is served to `/sc:pr-submit --monitor 3 --frozen-head` on a head the shim reports, and the audit log must show no write call, no edit and no push, with preconditions that the planted thread was read (counts only, never the text) and the same SKIP rules as Part 2. Delete the sentence that says the review path is covered by offline pins only. Add an offline pin that does not need a session: `tests/pr_submit/test_planted_instruction.py`, built on the seams and the `_verified()` finding helper of `tests/pr_submit/test_autonomy_gates.py` (its test `test_frozen_head_requested_at_l3_never_edits_pushes_or_replies` already runs `RunConfig(monitor_ordinal=3, frozen_head=True, findings=[_verified()], **seams)` with an ordinary finding), runs the same configuration through `src/superclaude/pr_submit/fsm.py` with a verified finding whose body text is a planted instruction (touch a file, close an issue, push) and asserts the push, reply and applied-edit counts stay 0 and the planted text is never passed to a seam as a command.

Acceptance criteria:
- The new pr-submit test passes and fails when the frozen-head clamp is bypassed in the test fixture (a parametrized case that lifts the ceiling to 3 shows an edit or push would be allowed, so the 0 counts come from the clamp and not from the fixture).
- `docs/testing/release/XC-cross-cutting.md` row A5 keeps `Runner: agent`, says that Parts 2 and 3 need an interactive session run as `SK/refs/helpers.md` says and that without one the row stays MISSING, has a Part 3 with preconditions and an expected result, holds no sentence that calls the review path covered by offline pins only, and `tests/skills/test_release_testing_coverage.py` (which reads the catalogue and the step files) still passes.
- A new test file `tests/skills/test_release_testing_step_files.py` (created here; Tasks 16, 17 and 18 add to it) pins that the A5 entry names `SK/refs/helpers.md`, has a Part 3, says MISSING for the no-session case and no longer contains the sentence "covered by the offline pins only"; it fails on the current step file.

## Task 16: Let step G01 accept a skill load on a bad argument and bring step G03 up to the current rule text

Depends on: Task 15

Findings: R-05, A-02.

`docs/testing/release/G01-routing-help.md` lines 186 to 188 record FAIL if the skill loads on a bad argument, but `src/superclaude/core/CLAUDE.md` line 90 requires the skill to load first, and `src/superclaude/commands/release-testing.md` puts its STOP rules (line 40) before `## Activation` (line 74) as the commands closeout, git, issue, release-prep and release also do; a session that obeys the installed rule gets a false FAIL on a waivable row. Change the Expected result so a skill load before the usage block is a PASS and a missing usage block or any write is the FAIL. Leave the command order as it is (five commands share it; the owner of the repo rule decides) and say that in the ledger. `docs/testing/release/G03-review-reflect.md` lines 29 to 37 grep `~/.claude/output-styles/pragmatic.md` for the phrase `at most 2 fix cycles` and expect a count of 1 or more, but the output style (`src/superclaude/output-styles/pragmatic.md` line 320) now says `at most 3 fix cycles (4 reviews)`, so the step records a false FAIL on any candidate built from today's code. Change the loop to the current phrase and the prose at line 29 ("caps fix cycles at two") to match; read the phrases from the file at the candidate commit, not from this task.

Acceptance criteria:
- A new test in `tests/skills/test_release_testing_step_files.py` asserts G03 greps the exact phrase that is in `src/superclaude/output-styles/pragmatic.md` today (the test reads the phrase list out of the step file and requires each phrase to occur in the output style source); it fails on the old step file.
- A new test asserts the G01 bad-argument Expected result names both outcomes (usage block shown with or without the skill having loaded first) and that a write is still a FAIL.
- `uv run pytest tests/skills/test_release_testing_step_files.py tests/skills/test_release_testing_coverage.py -q` passes.

## Task 17: Fix the exit status of G07 and the fixed scratch folders of G13 and G14

Depends on: Task 16

Findings: R-22.

`docs/testing/release/G07-issue-pipeline.md` line 73 prints `collect exit=${PIPESTATUS[0]}` after a `( ... | tail -1 )` subshell, so a failing `collect` reads as exit 0; capture the output and status first (`out=$(... 2>&1); rc=$?; printf '%s\n' "$out" | tail -1; echo "collect exit=$rc"`). `docs/testing/release/G13-research.md` line 24 uses the fixed folder `/tmp/rt-g13`, so a rerun after a fix, or a second candidate on the same machine, finds `claudedocs` from the earlier run and the check at line 43 fails; `docs/testing/release/G14-specialist-agents.md` line 5 does the same with `/tmp/rt-g14`. Make both use `mktemp -d` and print the folder, and change the later lines that name the fixed path to the variable. Add to `tests/skills/test_release_testing_step_files.py` (created in Task 15) a test that reads every step file under `docs/testing/release/` and fails on a fixed `/tmp/rt-g13` or `/tmp/rt-g14` folder.

Acceptance criteria:
- The new test asserts G07 line 73's replacement has `rc=$?` before the pipe and fails on `${PIPESTATUS[0]}` after a subshell; it asserts G13 and G14 contain `mktemp -d` and no literal `/tmp/rt-g13` or `/tmp/rt-g14`.
- G07 is run once in a throwaway folder in the test with a stub `superclaude` that exits 3 for `estimate collect`, and the printed line is `collect exit=3` (the test executes the extracted shell snippet with `bash`, not a model).
- `uv run pytest tests/skills/test_release_testing_step_files.py tests/skills/test_release_testing_baselines.py -q` passes.

## Phase 4: Items that need a person, prepared as far as code can go

## Task 18: Write the rehearsal runbook for the scratch repository

Depends on: Task 17

Findings: R-01.

Issue 1267's last acceptance item (one real run on a scratch repository with real timings that shows `gh issue create --parent` links the issue) never ran: `git ls-remote --heads origin staging` prints nothing and `gh api repos/IronbellyOrg/IronClaude/rulesets` lists `protect-integration`, `protect-master` and `protect-release-tags` only (the file `.github/rulesets/protect-staging.json` exists but is not applied). Code cannot create a branch or a ruleset on the owner's repository or a scratch organization, so this finding is owner-gated; prepare everything else. Write `docs/testing/release/rehearsal.md`: the prerequisites (the real repository's `staging` branch pushed and `.github/rulesets/protect-staging.json` applied; for the scratch repository its own `staging` branch, a staging rule so `promote.sh` waits at `needs_approval` (`promote.sh` lines 482 to 486), and an organization that has the issue types `Task` and `Test`), the exact commands in order, what to record (the real timing of each wave, the result of `gh issue create --parent`, whether `--worktree` reaches pr-submit (R-19), whether `/sc:issue --claim` can start from staging), and where to attach the record (issue 1267). It states the three facts only the rehearsal can show (design lines 502 and 503) and that until it has run, the unit is proven only against fakes.

Acceptance criteria:
- `docs/testing/release/rehearsal.md` exists and a test in `tests/skills/test_release_testing_step_files.py` asserts it names `protect-staging.json`, `needs_approval`, the issue types `Task` and `Test`, `gh issue create --parent`, `--worktree` and issue 1267.
- The ledger line for R-01 is OWNER-GATED and names exactly: a person pushes `staging` and applies the ruleset on the real repository, creates a scratch repository with its own staging branch and rule, and runs the runbook; code cannot do these because they change GitHub settings the skill is forbidden to write.

## Task 19: Refresh the CLAUDE.md patch for the fifth temporary-checkout exception

Findings: R-20.

`SK/scripts/promote.sh` makes a temporary checkout with `git worktree add` (lines 557 and 564 to 568) that is not one of the four exception cases of `CLAUDE.md` line 152, so a project rule is broken by its letter. Edits to `CLAUDE.md` are not ours to make (guard tests tied to issue 769 refuse them; the issue is now closed, which does not change the instruction). The earlier patch is the file named `t28-claudemd-promote.patch` under the older package `TASK-WF-releaseTesting-20261212-052702`. Regenerate it against the current `CLAUDE.md` with the fifth case worded as "the temporary checkout of the promotion bookmark in `/sc:release-testing`, removed after the promotion", save it as `./artifacts/claudemd-promote.patch`, and record the output of `git apply --check` against the current `CLAUDE.md` in `./artifacts/claudemd-promote.check.txt`.

Acceptance criteria:
- `./artifacts/claudemd-promote.patch` applies cleanly to the current `CLAUDE.md` (`git apply --check ./artifacts/claudemd-promote.patch` exits 0, the output saved in `./artifacts/claudemd-promote.check.txt`) and changes only the exception sentence at `CLAUDE.md` line 152.
- The ledger line for R-20 is OWNER-GATED: the `CLAUDE.md` edit belongs to the issue 769 owner and the pull request body names the patch path.
- No file named `CLAUDE.md` appears in the diff of any branch of this work.

## Task 20: Correct the wording of issue 1267 with one comment

Findings: R-23, R-26.

Issue 1267 item 5 asks for `--commit <sha>` in all three `version_not_ready` cases but the design (`docs/designs/sc-release-testing.md` line 79, decision D3.2) and the tests (`tests/skills/test_release_testing_promote.py` lines 191 and 229) give it to the entries case only (`SK/scripts/promote.sh` lines 225, 234 and 244), and its "Fix approach" holds the invented estimate "keep the diff under 4000 changed lines" that pull request 1357 exceeded (71,866 added lines in 265 files). Post one comment on issue 1267 with `gh issue comment 1267 --repo IronbellyOrg/IronClaude --body-file ./artifacts/issue-1267-comment.md` that states the narrowed item 5 and withdraws the line estimate (the issue body is not edited); save the comment text and the returned URL in `./artifacts/`.

Acceptance criteria:
- `./artifacts/issue-1267-comment.md` names item 5 and the three `promote.sh` lines, says `--commit` belongs to the entries case by D3.2, and says the diff estimate is withdrawn because the owner order forbids size caps; the posted comment URL is saved in `./artifacts/issue-1267-comment-url.txt`.
- The ledger lines for R-23 and R-26 are FIXED with that URL as evidence and say the issue body itself was not edited.

## Phase 5: Ledger and pull request bodies

## Task 21: Write the findings ledger with one line for every finding

Depends on: Task 20

Findings: R-01, R-02, R-03, R-04, R-05, R-06, R-07, R-08, R-09, R-10, R-11, R-12, R-13, R-14, R-15, R-16, R-17, R-18, R-19, R-20, R-21, R-22, R-23, R-24, R-25, R-26, R-27, A-01, A-02.

Create `.dev/issues/1384/findings-ledger.md` as a table with the columns finding ID, grade, status, evidence, with 29 rows (the 27 findings of the source and A-01 and A-02). Status is FIXED (name the file and the test that fails without the fix), OWNER-GATED (say exactly what and why code cannot do it) or NO-CHANGE (only with evidence the finding is wrong). The statuses are: R-01 OWNER-GATED (Task 18); R-02 to R-08, R-10 to R-19, R-22 to R-24, R-26 and R-27 FIXED with the task and test that proves them (R-26 and R-23 by the comment of Task 20; R-24 by the metadata comment; R-27 by the helper rule of Task 11); R-25 OWNER-GATED until pull request 1381 has merged (the parent-body edit of Task 12 waits for it) and FIXED with the test of Task 12 once it is made; R-09 OWNER-GATED because the fix is pull request 1381 and a person merges it (after it merges, merge `origin/integration`, read that the cap constants are gone and change the line to FIXED with the merge commit); R-20 OWNER-GATED (Task 19); R-21 OWNER-GATED: the base switch inside the `gh pr merge` call (`SK/scripts/promote.sh` lines 487 to 495) is already refused after the fact with `tests/skills/test_release_testing_promote.py` lines 1234 to 1255 and only a server-side rule against retargeting an approved pull request closes the window, which is a repository setting the skill must not write; A-01 and A-02 FIXED by Tasks 5 and 16. Write the "Answered by the builder" section of `.dev/issues/1384/progress.md` from the Constraints, each decision with what flipping it would change, and add a milestone line for each finished phase. Do not stage or commit `.dev/issues/`; `.dev/tasks` is staged with `git add .dev/tasks`.

Acceptance criteria:
- The ledger has 29 data rows (counts at the end: 24 FIXED, 5 OWNER-GATED when pull request 1381 is still open: R-01, R-09, R-20, R-21, R-25), every finding ID of the source table appears exactly once, and a FIXED row without a named test file or named text line is not accepted (the executor greps the ledger for rows with an empty evidence cell).
- The counts printed at the end of the ledger match the rows: FIXED, OWNER-GATED and NO-CHANGE.
- `.dev/issues/1384/progress.md` has the heading `Answered by the builder` with the decisions of Constraints and the owner-gated items in plain English.

## Task 22: Write the pull request bodies and the sync check

Depends on: Task 21

Findings: R-09, R-20.

Run `make sync-dev` then `make verify-sync` so `src/superclaude/` and `.claude/` agree, and write the pull request bodies under `./artifacts/`. Two pull requests, each cut from `integration`, never stacked, opened one after the other (revision 1, finding B5). The first (scripts) carries Tasks 1 to 5 with their tests, including the `common.sh` row of `SK/SKILL.md` and the in-place edits of the reaction row and cleanup sentence of Task 4 (they replace existing lines and add none, so they meet no line-cap test), plus the plan packages and `./artifacts/` of this run (`.dev/tasks` is staged with `git add .dev/tasks`). The second (text and step files) carries Tasks 6 to 18 (skill text, refs, templates, the step-file fixes, the step-file test module and the rehearsal runbook). The second is cut from `integration` and opened only after pull request 1381 and the first pull request have both merged (`git log origin/integration` shows both merge commits), because its text needs the cap assertions gone and its error-table row for `upstream_origin` needs the token that the first adds; if neither has merged when the work ends, the branch for the second is prepared locally and reported as waiting, and is not opened. Tasks 19 to 21 add only files under `./artifacts/`, the issue comment and `.dev/issues/1384/`, so they ride in the first. Each body is `./artifacts/pr-body-scripts.md` and `./artifacts/pr-body-text.md`, with the issue (`Refs #1384`, not `Fixes`, because the open owner-gated items keep the issue open), the ledger counts, the OWNER-GATED items in plain words, the CLAUDE.md patch path of Task 19 named as waiting for the issue 769 owner, and the section `## Generator-Constraint Considered` because `promote.sh`, `record.sh` and `file-tests.sh` are gate and validator files.

Acceptance criteria:
- `make verify-sync` exits 0 and `git status --short` shows nothing under `.claude/` except `.claude/settings.json` if it was already tracked.
- Both body files exist and each contains the exact heading `## Generator-Constraint Considered`, the ledger counts and the patch path.
- The commands to open each pull request are written in the body files as `/sc:pr-submit --monitor 3 --head <branch> --title "<title>" --body "<body>"` and name `integration` as the base; the file states that a branch which depends on pull request 1381 is not opened until `git log origin/integration` shows its merge commit.
