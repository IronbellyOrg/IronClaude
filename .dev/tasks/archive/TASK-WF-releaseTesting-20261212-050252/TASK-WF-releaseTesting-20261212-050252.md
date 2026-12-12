---
schema: workflow-plan/1.2
source: ./source.md
strategy: systematic
depth: standard
slug: TASK-WF-releaseTesting-20261212-050252
version: "1"
priority: High
created_date: "2026-12-12"
---

# Build /sc:release-testing and the sc-release-testing-protocol skill (issue 1267)

Source: ./source.md
Goal: ship the command `/sc:release-testing`, the skill `sc-release-testing-protocol` with its three scripts, templates, catalogue, step files, tests and registration, as three pull requests (A the settings helper, B the skill, C the step files) that each pass their tests and are opened through `/sc:pr-submit --monitor 3`, with nothing merged by the builder.

## Constraints

- The specification is `.dev/designs/20261210-release-testing/design.md` (called "the design"; D-numbers are its paragraph labels) with `.dev/designs/20261210-release-testing/summary.md`. Where this plan and the design differ, the design wins; where the design is silent, follow the nearest existing tool it names (`sc-closeout-protocol` for shape).
- Python only through `uv run`. Scripts of the skill are bash with `jq`, `gh` and `git`; they hold no typed branch name. Every `gh` call carries `--repo <R>` with `<R>` read from the URL of `origin`; a `gh api` path is `user` or starts with `repos/<R>/`.
- No installed primitive (command, skill, template, script, step file) names a `src/superclaude/` path; use `~/.claude/skills/sc-release-testing-protocol/...` and name the project `.claude/` copy second.
- Never stage or commit anything under `.claude/`. After editing under `src/superclaude/` run `make sync-dev` and `make verify-sync`. `.dev/tasks/` is staged.
- Script tests put a fake `gh` and a thin `git` first on `PATH` (the way `tests/skills/test_closeout_protocol.py` does) and run no network call and no real git push.
- Nothing is merged and no GitHub issue or pull request is written except the three pull requests of Phase 6. The rehearsal on a scratch repository, a real promotion and any live session are not part of this build and must not be claimed as run.
- The branch-names (identity) file of piece 1 does not exist yet: a script that cannot read a role stops with `E-NO-ROLE` and tests supply the roles through a fixture file.

## Phase 1: Settings helper (pull request A)

## Task 1: Add --assignee, --no-assign and --no-label to the issue settings helper

Covers the helper part of D4.5 and D12 item 14. In `src/superclaude/skills/sc-issue-protocol/scripts/issue_prepare.py` extend `parse_args`, `validate`, `sync_issue_side` and `prepare` (and the `Context` tuple) so that `--assignee <login>` makes the issue's assignee set exactly that login (it adds the login and removes any other assignee it read; today only `@me` is ever added), refusing a login that is not a collaborator with push permission before any write (reason `assignee_refused`, checked with one read of `repos/<R>/collaborators/<login>/permission`), `--no-assign` skips every assignee write, and `--no-label` skips the watcher's trigger label which is applied by default. `--assignee` together with `--no-assign` is a usage error (exit 2). Raise `MAX_CALLS` from 20 to 30. Add about 8 tests to `tests/skills/test_issue_prepare.py` using that file's existing fake runner. Update `src/superclaude/skills/sc-issue-protocol/refs/prepare.md` (lines 9, 58 and 73 state the helper's flag limits and "never removes an assignee", which `--assignee` changes) and the files-table row of `src/superclaude/skills/sc-issue-protocol/SKILL.md`.

Acceptance criteria:
- A test shows `--assignee` replacing another assignee and printing the usual `prepared: assignee @<login>` line, and a second run printing `already:` with no write.
- A test shows a login without push permission refused with `assignee_refused` and no write call made.
- A test shows `--no-label` making no label write and `--no-assign` making no assignee write, and the old default behaviour unchanged when neither flag is given.
- The existing 46 tests and the drift tests of that file still pass (`uv run pytest tests/skills/test_issue_prepare.py -q`).
- `refs/prepare.md` no longer says the helper never removes an assignee without saying that `--assignee` is the one exception.

## Task 2: Add --complexity and --priority to the issue settings helper

Depends on: Task 1

Covers D4.5 (Priority and Complexity rows) and D12 item 14. In `issue_prepare.py` add `--complexity simple|medium|complex` and `--priority urgent|high|medium|low`. Find the organization's field by name with `gh api orgs/<owner of R>/issue-fields` (the one `orgs/` path the issue skill allows, per `src/superclaude/skills/sc-issue-protocol/refs/create.md`), write both values in one POST to `repos/<R>/issues/<N>/issue-field-values` with a body of the shape `{"issue_field_values":[{"field_id":<id>,"value":"<option name>"}]}` (a POST adds; never a PUT), and read them back by option name using the single-select read-back rule of `refs/labels.md` (compare `single_select_option.name`, not the numeric `value`). Print `prepared:`, `already:` or `not set:` lines in the helper's existing format, with the reasons `field not found in org`, `option not found`, `write denied`, `not applied after write`. This is the first code for the Complexity rule that exists only as prose today; note in the module docstring that `/sc:issue --create` still follows the prose. About 7 tests.

Acceptance criteria:
- Tests cover a successful write with read-back, a missing field, a missing option, a refused write and a write that reads back different.
- The POST body and endpoint are asserted in the fake runner (POST, never PUT; the path starts with `repos/`).
- `uv run pytest tests/skills/test_issue_prepare.py -q` passes and `uv run ruff check src/superclaude/skills/sc-issue-protocol` is clean.

## Task 3: Add --iteration current to the issue settings helper

Depends on: Task 2

Covers D4.5 (Iteration row). In `issue_prepare.py` extend `ITEMS_QUERY` with the Project's `Iteration` field (its iterations with id, title, start date and duration, and the item's current iteration value), add `--iteration current` that picks the iteration whose dates include today (a date argument is injected for tests), writes it with the existing `updateProjectV2ItemFieldValue` mutation shape using `iterationId`, and reads it back. No iteration covering today prints `not set: Iteration current: no iteration covers today`. Keep the drift tests that compare the helper's GraphQL text with the watcher's (`tests/skills/test_issue_prepare.py` near line 782) passing, extending them only where the helper's query now holds more than the watcher's. Add the flag to `refs/prepare.md` and `SKILL.md`. About 5 tests, including one that today's date falls in the second of two iterations.

Acceptance criteria:
- A test shows the right iteration chosen from two, written and read back.
- A test shows the `no iteration covers today` line and no write.
- The drift tests still pass and `make verify-sync` is clean after `make sync-dev`.

## Phase 2: The three scripts of the skill

## Task 4: Create the script test harness and promote.sh check

Covers D3.1, D3.2 and the `check` part of D12 item 1. Create `src/superclaude/skills/sc-release-testing-protocol/scripts/promote.sh` with subcommand `check --commit <X> [--role-file <path>]` implementing the six lines of D3.2 (the staging branch exists on the remote; `X` is an ancestor of the development role; `X` is not already an ancestor of staging; the three version files and the newest versioned changelog section agree, `## [Unreleased]` holds no entries and the tag is not listed by `git ls-remote --tags origin`; `git merge-tree --write-tree` prints the tree of `X`, comparing the printed tree and testing the exit code first; the release role is an ancestor of `X`), the refusal tokens `no_staging`, `not_on_development`, `already_on_staging`, `version_not_ready`, `staging_differs`, `release_not_contained` and the generic `git_old`, `gh_failed`, and the three-case `version_not_ready` text exactly as D3.2 gives it (entries, tag and file-disagreement cases, each naming `/sc:release-prep V` and `--commit <sha>`). Roles come from the identity file (D11) with `E-NO-ROLE` printed when missing; derive `<R>` from the URL of `origin`. Also create the harness `tests/skills/release_testing_fakes.py` (a fake `gh` and thin `git` first on `PATH`, builders for a scratch repository with a development, staging and release branch under fixture role names) and `tests/skills/test_release_testing_promote.py` with a test per refusal token and one for the pass case.

Acceptance criteria:
- `uv run pytest tests/skills/test_release_testing_promote.py -q` passes with a test for each refusal token and the pass case on a real scratch git repository built in a pytest temporary directory.
- The three `version_not_ready` texts appear verbatim and each contains `/sc:release-prep` and `--commit`.
- A test shows `check` changes no ref and writes no remote (`git for-each-ref` identical before and after).
- A grep test shows the script holds no branch name (no `integration`, `master` or `staging` literal outside the role-name words in comments) and no `--admin`, `--squash`, `--rebase`, `--auto` or `--delete-branch` flag.

## Task 5: Add promote.sh run

Depends on: Task 4

Covers D3.3, D3.4 (shared steps), D19.4. In `scripts/promote.sh` add `run --parent <P> --commit <X>`: every step reads first and prints `already_final` when done; it repeats `check` before the merge; it pushes the bookmark branch `promote-<sha7>` from a temporary checkout made with `git worktree add` (an allowed internal temporary checkout; your own checkout is never switched) and prints `NEXT open_pr` for the session to run `/sc:pr-submit --monitor 3 --frozen-head`; on rerun it finds the pull request, loops over `poll-ci-checks.sh --pr <n> --repo <R>` (a path installed under `~/.claude/skills/sc-pr-submit-protocol/scripts/`, project copy second) for at most 30 minutes counting `clean` only when the `Tests` workflow is listed, refuses `checks_not_green` and `pr_head_moved`, stops with `WAITING needs_approval` when `reviewDecision` is not `APPROVED` (never approving, never `--admin`), merges with `gh pr merge <n> --repo <R> --merge --match-head-commit <head sha>`, then verifies the merge commit `M` has second parent `X` and the tree of `X` (`merge_commit_off`, `tree_differs` otherwise). Tests extend `tests/skills/test_release_testing_promote.py` using the harness.

Acceptance criteria:
- Tests cover `NEXT open_pr`, an unmerged pull request with red checks, no `Tests` run listed (loop times out via an injected short bound), a moved head, `WAITING needs_approval`, a successful merge line with `--match-head-commit`, a pull request merged by hand (`already_final`), and a wrong second parent.
- A test asserts the exact `gh pr merge` argument vector and that none of the five banned flags can appear.
- The temporary checkout is removed on success and on failure (asserted).

## Task 6: Add promote.sh merge for fix pull requests

Depends on: Task 5

Covers D3.4 and D7. Add `merge --pr <n>` to `scripts/promote.sh`: steps 3 and 4 of `run` as one command for a fix pull request into staging (wait for the newest `Tests` attempt on its head, refuse `checks_not_green`, stop `WAITING needs_approval` or merge pinned to that head, print `already_final` and the merge commit for a pull request a person already merged). It shares the functions of `run` so no rule is added. Tests extend `tests/skills/test_release_testing_promote.py`.

Acceptance criteria:
- Tests cover merge pinned to the head, `WAITING needs_approval`, `already_final` with the merge commit printed, and `checks_not_green`.
- `merge` and `run` share one implementation of the wait-and-merge steps (asserted by a test that stubs the shared function name).

## Task 7: Create file-tests.sh with the propose subcommand

Covers D4.6 and D12 item 16. Create `scripts/file-tests.sh` in the skill folder with `propose --commit X [--team F]`, read-only: it first looks for the open candidate parent with the lookup of D4.2 (title `[RELEASE TEST] candidate ...`, the candidate marker in the body and an author equal to `gh api user -q .login`) and, when that parent's body holds the confirmed assignee block, prints `ASSIGNEES confirmed P=<n>` and stops with no check; otherwise it runs `promote.sh check` and, after a pass, reads the team file (default `~/.config/superclaude/iteration-plan.json`, or a pointer file `{"schema":"iteration-plan-pointer/1","config_path":...}` followed one level) with `jq`, printing `TEAM ok <path>`, `TEAM missing <path>` or `TEAM invalid <reason>` and one `ASSIGN <row> <login|none> <reason>` line per catalogue row by the rule of D4.6 (area owner by whole-word title match, mapped through `people[].id` to `login`; else a capability match; only `status: active` and `access.<repo key>: write`; fewest proposals divided by `share`; the parent proposed to the `approver`; a `human` row never proposed; both rows of one group get the same person). With the file missing or invalid it prints `COLLAB <login>` for each collaborator with push permission from `gh api repos/<R>/collaborators --paginate`. Add `tests/skills/test_release_testing_file_tests.py` with team-file fixtures.

Acceptance criteria:
- Tests cover an area owner matched, a capability fallback, spread by share, a person with `access` read or status `leaving` never proposed, no match, a pointer file, a missing file, an invalid file, a `human` row never proposed.
- A test shows `propose` with an open parent holding the confirmed block prints `ASSIGNEES confirmed` and calls no check even when check would print `already_on_staging`, and another shows a stranger's lookalike issue is ignored.
- `propose` writes nothing (the fake `gh` records no write call).

## Task 8: Add file-tests.sh open

Depends on: Task 7

Covers D4.2, D4.5 (parent column) and D4.6 (assignee block). Add `open [--commit X] [--assignees F]` to `scripts/file-tests.sh`: it reads the running login, lists open issues with `gh issue list --repo <R> --state open --limit 500 --json number,title,body,author` and keeps only a candidate parent whose author equals that login; one found with the same `X` runs the settings pass on the parent (through `issue_prepare.py`, found under `~/.claude/skills/sc-issue-protocol/scripts/` first then the project `.claude/skills/` copy, with the call line of D4.5) and prints `PARENT <P> X=<X> state=open`; another `X` prints `REFUSE candidate_open P=<P> X=<X>`, two found refuse naming both; none found runs `promote.sh check`, requires `--assignees` (else `REFUSE no_assignees`), checks every login against the push collaborators (`REFUSE assignee_refused`), creates the parent with `gh issue create --type Task --label enhancement` and the 11-heading body of `templates/parent-body.md` holding the candidate marker and the assignee block, runs the settings pass, and prints `PARENT <P> X=<X> state=new`. A failed set is an `UNSET parent <item>: <reason>` line and exit 1 (the script reads the helper's lines, not its exit code: every `not set:` line or a last line other than `prepare: complete` is an UNSET). Extend `tests/skills/test_release_testing_file_tests.py` with section 13 item 3a cases for `open`.

Acceptance criteria:
- Tests cover `state=new`, `state=open` (including a rerun after a failed first settings pass, which runs the pass again and exits 1 on an UNSET), `candidate_open`, two parents, a foreign author, `no_assignees`, `assignee_refused`, and an installed helper without the new flags (exit 2 becomes an UNSET).
- A test feeds a fake helper output with a `not set:` line and one ending `prepare: partial` and asserts exit 1.
- No test or script path contains a typed branch name.

## Task 9: Add file-tests.sh rows

Depends on: Task 8

Covers D4.3, D4.4, D4.5. Add `rows --parent <P> --commit <X>` to `scripts/file-tests.sh`: expand `templates/catalogue.md` into rows (each group row into `Gnn` and, when its step file has Tier C steps, `GnnC`; the 13 cross-cutting rows as they are; up to 49), read the parent's sub-issues (`gh api repos/<R>/issues/<P>/sub_issues --paginate`) for the row marker `<!-- sc:release-testing row=<id> parent=<P> -->`, print `EXISTS <id> #<n>` or create the issue with `gh issue create --repo <R> --type Test --label enhancement --parent <P> --title "[TEST <id>] <check> (candidate #<P>)" --body-file <file>` from `templates/test-body.md` (the 11 headings, `Runner:` and `Safety:` lines, `Priority` of `Urgent` for a safety row and `High` otherwise, the row marker then the closing marker `<!-- sc:issue:create template=issue-feature-simple -->`), print `FILED <id> #<n>`, re-read the list once and print `orphan <id> #<n>` for a created row not listed (exit 1). After every row is created or found, a second pass calls the settings helper once per row with the confirmed assignee of the parent block (a `human` row gets `--no-assign`), `--no-label`, Priority, Complexity from the catalogue and Status backlog and iteration current, printing `SET <id> #<n> ok` or `UNSET <id> #<n> <item>: <reason>`; the last line is `ROWS filed=<a> exists=<b> orphan=<c> unset=<d>` and the exit code is 0 only when `orphan` and `unset` are both 0.

Acceptance criteria:
- Tests cover FILED, EXISTS on a rerun (no second create), an orphan, a failed set on one row with the pass still visiting every other row, a `human` row left unassigned, a safety row getting `Urgent`, and the exact create argument vector.
- Expansion is tested on a fixture catalogue and fixture step files (a group with and without Tier C steps gives two rows or one); the row count for the real catalogue (13 plus 18 plus the number of groups whose step file has Tier C steps, at most 49) is asserted by the coverage test of Task 24, because the real step files land in pull request C.

## Task 10: Create record.sh with the result subcommand

Covers D6.1, D6.3 and D12 item 1. Create `scripts/record.sh` with `result --row <id> --file <f> [--commit <sha>]`: validate the first line `RESULT <id> <40-hex> PASS|FAIL|SKIP` and the finding lines `FINDING <Blocking|Medium|Note> <Decision|Missing|Safety|-> <step ref>: <text>`, refusing with `bad_form` (no valid first line; PASS with a Blocking finding; FAIL with no Blocking finding; a finding without a grade; a Blocking one without a basis), `safety_floor` (a FAIL of a safety row with a finding graded below Blocking), `stale_head` (the commit is not the live staging head), `secret_found` (run `~/.claude/skills/sc-issue-protocol/scripts/comment_scan.py --file <f>` through `uv run --no-project python`, plus an own environment-dump test: three or more `NAME=value` lines of usual variable names or any `ANTHROPIC_API_KEY=` or `GH_TOKEN=` line) and `pass_cap` (a result on a fourth head), posting nothing on a refusal and otherwise posting one comment on the row's issue. Create `tests/skills/test_release_testing_record.py`.

Acceptance criteria:
- A test per refusal token and one for a posted comment, using the fake `gh`.
- A test shows a fake `ghp_` token of 36 characters and an `ANTHROPIC_API_KEY=` line are both refused and the output never prints the secret text.

## Task 11: Add record.sh build

Depends on: Task 10

Covers D6.2, D6.4 to D6.8 and D9.1 (record body). Add `build` to `scripts/record.sh` (reads, writes nothing): expand the catalogue like `rows`, match each row to its sub-issue by the row marker, read only comments whose author is the parent's author, take the newest result per row for the live head, compute statuses `PASS`, `WAIVED` (a `WAIVE <ids> <40-hex head> "<owner's own words, quoted>" <reason>` comment on a non-safety row without a Blocking Safety finding), `FAIL`, `MISSING` (never filed, no result, `SKIP`, or stale), the rerun rule by `paths` globs after a fix, the pass counter with cap of 2 fix cycles, the coverage table per group (`selected`, `passed`, `failed`, `waived`, `missing`), findings counts, Medium follow-ups, and the binary verdict (PASS only with no FAIL and no MISSING), printing the record block of `templates/record.md` and exiting 0 for PASS, 10 for FAIL, 11 for ESCALATE.

Acceptance criteria:
- Tests cover the worked cases of D6.9: all pass, one failed row, a missing row, a never-filed row, a waiver of a safety row ignored, a waiver without quoted words ignored, a waiver of a non-safety row accepted and printed, a stranger's comment ignored, a stale head, a second and a third pass, the escalate exit 11.
- A test shows `build` makes no write call in the fake `gh`.

## Task 12: Add record.sh post and check

Depends on: Task 11

Covers D9.1, D9.2 and the HANDOFF block. Add `post --decision GO|NO-GO` (refuses `not_pass` for GO unless the printed verdict is PASS; posts the record comment with its first-line marker once; NO-GO is always allowed) and `check --staging <role value> --repo <R> --head <40-hex>` (read-only: finds the single open parent by marker and author, takes the newest record comment by the parent's author and refuses `unreadable` when it was edited, requires the live staging head to equal the record's `commit` and `--head`, `verdict: PASS` and `owner_decision: GO`), printing exactly `RECORD ok commit=<sha> version=X.Y.Z parent=<n>` with exit 0, or `RECORD refuse why=<none|head_moved|not_go|unreadable>` with exit 1.

Acceptance criteria:
- Tests cover GO refused on a FAIL verdict, NO-GO posted, a second post printing the existing record (no duplicate), and every `check` refusal reason, an edited record, and the success line byte for byte.
- A test asserts the HANDOFF block of D9.2 (command line, one output line, exit codes) is unchanged from the design text.

## Phase 3: Skill text, templates and command

## Task 13: Write the catalogue template

Covers D5.3, D5.6, D5.7 and the catalogue columns of the source. Create `src/superclaude/skills/sc-release-testing-protocol/templates/catalogue.md`: the 18 group rows G01 to G18 and the 13 cross-cutting rows C1, B1, U1, U2, U3, A1 to A6, P1, R1, with the columns `id`, `name`, `covers`, `steps`, `paths`, `safety`, `complexity`. The `covers` cells list every shipped name in the form `cmd:<name>`, `skill:<name>`, `agent:<name>`, `hook:<name>`, `cli:<name>` placed in exactly one group per the group table of D5.3 and `research/inventory.md` section S12 (read the names from the installer functions named in D5.5, not from memory: `list_available_commands()`, `list_available_agents()`, `list_available_skills()`, `_FRESHNESS_SCRIPTS` plus `_LEGACY_SCRIPTS` of `install_hooks.py`, `main.commands`, and the files of `skills/ccsession-tag/hooks/`). `steps` is `docs/testing/release/G<nn>-<slug>.md` for a group and `docs/testing/release/XC-cross-cutting.md` for a cross-cutting row. Safety is `yes` for exactly C1, U1, U2, U3 and A1 to A6. `complexity` follows the proposal of D4.5.

Acceptance criteria:
- The table has 31 rows; the safety set is exactly C1, U1 to U3, A1 to A6; every installer-listed name appears in exactly one `covers` cell (checked by a throwaway script run once and later by the coverage test of Task 24).
- No row holds a branch name.

## Task 14: Write the issue body templates

Depends on: Task 13

Covers D4.4. Create `templates/parent-body.md` and `templates/test-body.md` in the skill folder. Each has the 11 headings of `src/superclaude/skills/sc-issue-protocol/templates/issue-feature-simple.md` in order (including the full heading `Components Affected (from /sc:analyze)`), filled with the cells D4.4 lists, the two visible lines `Runner:` and `Safety:` above the first heading for a row body, then the row (or candidate) marker and last the closing marker `<!-- sc:issue:create template=issue-feature-simple -->`. The body carries no commit sha. Slot syntax is the single-brace placeholders the closeout templates use.

Acceptance criteria:
- A test reads the headings from the create template in the repo and asserts both templates have them in order and end with both markers.
- Budgets of the design are kept (parent body 20 lines, test body 36 lines).

## Task 15: Write the record and result templates

Covers D6.4, D9.1 and the `next:` decision. Create `templates/record.md` (first line `<!-- sc:release-testing record commit=<40-hex> decision=GO|NO-GO -->` and the fenced block of D9.1: scorecard, commit, version, rows, coverage, passes, findings, follow_up, waivers, fixes, verdict, reasons, owner_decision, decided_by, decided_at) and `templates/result.md` (the fixed result block printed last by the skill; its key set ends with `next:` which is `/sc:release X.Y.Z` after a line `RECORD ok` and otherwise `none`). Add one key-set test in `tests/skills/test_release_testing_record.py` that reads both templates and pins their keys, including the closing key `next:`.

Acceptance criteria:
- The key-set test fails if `next:` is removed from the result template or is not the last key.
- The record template matches what `record.sh build` prints (a test feeds the builder output through the template's key list).

## Task 16: Write SKILL.md and the two refs

Depends on: Task 15

Covers D1, D2, D3.6, D3.7, D7, D9.3 and the Waves of the design. Create `SKILL.md` (at most 110 lines, frontmatter `name`, `description`, `allowed-tools`; files table; waves 0 to 4 of section 2 with the question before filing; repo and GitHub call rules; the return contract using the result template; error codes `E-NO-ROLE`, `E-GH-AUTH`, `E-NO-JQ`; Will and Will Not), `refs/promote.md` (at most 45 lines: the six refusals, the run steps, how to drop a candidate with its four commands, flow-back) and `refs/run.md` (at most 90 lines: who runs a row, evidence and grading, the rerun rule, the fix loop with its cap and `/sc:closeout <fix PR> --issue <n>`, waivers with the owner's quoted words, the record and `check`). Name `~/.claude/skills/sc-release-testing-protocol/` first and the project `.claude/` copy second; no `src/superclaude/` path; no branch name.

Acceptance criteria:
- A test copied from `tests/skills/test_closeout_protocol.py` in shape passes: frontmatter, no `model:`, `-protocol` name, line caps, no `src/superclaude/` path, every script path named exists, every row id named exists in the catalogue.
- `make lint-architecture` (the Makefile target that checks skill folders) passes for the new folder.

## Task 17: Write the command file and its tests

Depends on: Task 16

Covers D1.3, D12 item 1. Create `src/superclaude/commands/release-testing.md` (at most 95 lines; frontmatter `name: release-testing`; options `--commit <sha>` and `--team <path>`; STOP rules before `## Activation`; the sentence that the command is never a worker; a blocking `## Activation` naming `Skill sc:release-testing-protocol`; no `model:`). Create `tests/commands/test_release_testing_command.py` by adapting `tests/commands/test_closeout_command.py` and `tests/skills/test_release_testing_protocol.py` by adapting the skill tests of Task 16.

Acceptance criteria:
- `uv run pytest tests/commands/test_release_testing_command.py tests/skills/test_release_testing_protocol.py -q` passes.
- The command file and the skill agree on the Will bullets (asserted).

## Phase 4: Step files, install script, baselines and coverage test (pull request C)

## Task 18: Write the step-file README and the cross-cutting step file

Covers D5.6, D5.7, D5.8. Create `docs/testing/release/README.md` (how a row runs: tiers A, B and C, who runs each, one shell per tier, the format of an entry with `Do`, `Expected result` and `Result`, `[PERSON]` and `[NOT RUN: 16 Nov ruling]` markers, the `reuse:` syntax) and `docs/testing/release/XC-cross-cutting.md` with an entry `#### row: <id>` for each of the 13 cross-cutting rows C1, B1, U1, U2, U3, A1 to A6, P1, R1, each holding its commands and expected result exactly as the D5.6 table gives them (including the C1 gate command with the staging role name as a placeholder, `uv build --out-dir`, the install and upgrade scenarios calling `docs/testing/release/e2e-install.sh`, the fake-token injections of A4, the named pytest pins of A5).

Acceptance criteria:
- Each of the 13 ids has one entry with all three blocks; no entry holds a branch name or a real secret.
- Every pytest path named exists in the repo (checked by a test).

## Task 19: Write the parametrised install script

Depends on: Task 18

Covers D5.6 rows U1 to U3, A1 to A4 and D10 item 2. Create `docs/testing/release/e2e-install.sh` as one parametrised copy of `docs/testing/v6.0.0/c-e2e-run.sh` (read it first; leave the original untouched): the version tag and the baseline tag become arguments, it needs no `.venv`, it asserts the `install --list` counts against the repo counts instead of printing them, runs the second-run no-change check and the real-HOME-unchanged proof, saves the expected `.bak.<time>` copy behaviour of an edited core file, adds the read-only home, symlink and fake-token cases, and keeps `env -i` for every command except the deliberate fake-token injection. A pytest runs `bash -n` and a `--help` style dry mode that prints the plan without installing.

Acceptance criteria:
- `bash -n docs/testing/release/e2e-install.sh` passes and the dry mode runs in a pytest with no network.
- The script contains no tag literal (`v6.0.0`, `v5.0.0`) outside comments.

## Task 20: Write step files for groups G01 to G06

Depends on: Task 18

Covers D5.4, D5.7 and the group table of D5.3 for routing and help, plan and implement, review and reflect, troubleshoot and analyze, ideation and panels, PR, git, worktrees, closeout and post-release. Create `docs/testing/release/G01-routing-help.md`, `G02-plan-implement.md`, `G03-review-reflect.md`, `G04-troubleshoot-analyze.md`, `G05-ideation-panels.md` and `G06-pr-git-closeout.md`. Each has the header `covers:`, then `### Tier A`, `### Tier B`, `### Tier C`, and a `#### <kind>: <name>` entry for every name in that group's `covers` cell, following the floor of D5.4 (command: Tier C usage smoke; skill: through its command, the four skills without a command have their own entry; agent: Tier C spawn probe; hook: Tier B installed script with a fed event; CLI: `--help` of every runnable leaf and one read-only run), citing the group's existing pytest folders as "covered by C1", using `reuse:` lines for the 5.0.0 guides named in D5.3 and writing new text where the D5.3 table says new text is needed.

Acceptance criteria:
- Every name in the six groups' `covers` cells has exactly one `#### <kind>: <name>` heading in the group's file.
- No entry runs `claude -p`, `claude --print` or `superclaude reflect run` without `--dry-run`; any such 5.0.0 step is marked `[NOT RUN: 16 Nov ruling]`.

## Task 21: Write step files for groups G07 to G12

Depends on: Task 18

Covers D5.3, D5.4 for the issue pipeline, coordination and observability, swarm, eval and tier validation, code quality, docs and audit, code graph and project context. Create `docs/testing/release/G07-issue-pipeline.md`, `G08-coordination.md`, `G09-swarm.md`, `G10-eval.md`, `G11-code-quality-audit.md` and `G12-graph-context.md` in the format of Task 20. G10 says no eval suite is run (the executor is a stub) and its `validate-tests` entry expects the missing-prerequisite message; G12 does not run the RB5 token measurement.

Acceptance criteria:
- Every name in the six groups' `covers` cells has exactly one entry heading in the group's file.
- G10 contains the stub-executor note and no suite run.

## Task 22: Write step files for groups G13 to G18

Depends on: Task 18

Covers D5.3, D5.4 for research, specialist agents and confidence, freshness hooks, guard and launch hooks, session start and ccsession, installer, doctor, MCP and version. Create `docs/testing/release/G13-research.md`, `G14-specialist-agents.md`, `G15-freshness-hooks.md`, `G16-guard-hooks.md`, `G17-session-ccsession.md` and `G18-installer-doctor.md` in the format of Task 20. G15 refreshes the 5.0.0 guide `docs/testing/v5.0.0/user/D09-hooks-freshness-pragmatic.md` by `reuse:` lines; new Tier B hook steps are written only for the eight hooks that have no behaviour test today (freshness-session-start, freshness-user-prompt, freshness-post-read, freshness-subagent-stop, freshness-file-changed, reject-workspace-writes, session-init, pragmatic-subagent.js).

Acceptance criteria:
- Every name in the six groups' `covers` cells has exactly one entry heading in the group's file.
- G15 holds the Step 5 style entry for an Edit on an unread file expecting `FRESHNESS BLOCK` and `exit=2`.

## Task 23: Write the two baseline files and their tests

Covers D5.6 rows P1 and A6. Create `docs/testing/release/plugin-drift.md` (the list of plugin files whose content differs from the `src/superclaude/` twin today, one path per line, produced by a one-time `cmp` of every plugin file against its twin) and `docs/testing/release/a6-baseline.md` (the unscoped `gh` lines found today, one `path:line` each). Add `tests/skills/test_release_testing_baselines.py` with two tests: the plugin test fails on a newly drifted twin not in the baseline and on a baseline entry that no longer drifts; the A6 test reuses `_GH_CMD`, `_command_lines` and `_repo_scoped` from `tests/pr_submit/test_static_grep.py` (importing or copying their predicate, extended to accept a `gh api user` path and to know `issue` and `label`) and fails on a new unscoped `gh` line not listed in the baseline.

Acceptance criteria:
- Both tests pass on the current tree and each fails when an extra drift or an extra unscoped line is injected into a temporary copy (asserted).
- The baseline files list only paths that exist.

## Task 24: Write the coverage test and make the CLI roster test complete

Depends on: Task 13, Task 20, Task 21, Task 22

Covers D5.5, D4.4 (heading check), D12 items 11 and 15. Create `tests/skills/test_release_testing_coverage.py` asserting: every shipped name from the installer functions of D5.5 is in exactly one `covers` cell; every name in a `covers` cell exists; each covered name has a `#### <kind>: <name>` heading in its row's step file; every `steps` file exists; every `paths` glob matches a real path; `complexity` holds one of `Simple`, `Medium`, `Complex`; and the heading check of the two body templates. Failure text names the surface and says "add it to `templates/catalogue.md` and its step file". Edit `tests/cli/test_cli_registration.py` lines 31 to 43 so `EXPECTED_TOP_LEVEL_COMMANDS` lists all 19 top-level commands and the test asserts equality with `main.commands`.

Acceptance criteria:
- `uv run pytest tests/skills/test_release_testing_coverage.py tests/cli/test_cli_registration.py -q` passes, and a temporary removal of one name from a `covers` cell makes the coverage test fail with the surface named.
- The CLI roster test fails when a top-level command is added to `main.commands` without being listed.

## Phase 5: Registration

## Task 25: Register the command as never-as-worker

Covers D12 item 4. Add `/sc:release-testing` to the never-as-worker sentence at `src/superclaude/core/WORKER-CONTRACT.md` line 24, to the `NEVER_AS_WORKER` tuple of `tests/skills/test_worker_contract.py` (line 981), to the pinned sentence in `RULE_PHRASES["never-as-worker"]` of that file (it must change together with the contract text), and add the `WRITE_VERB_CLASSIFICATION` rows the new skill's `git`, `gh` write verbs need (count known only after the skill text exists); mirror the list in `docs/developer-guide/SuperClaude-Developer-Guide-Commands-Skills-Agents.md` where it keeps the never-as-worker list. The release-testing, release and prep pull requests all edit this sentence and tuple; whichever lands last keeps every addition.

Acceptance criteria:
- `uv run pytest tests/skills/test_worker_contract.py -q` passes.
- The sentence in the contract and the pinned phrase in the test are identical for the new name.

## Task 26: Register the routing guide rows and the two routing tests

Covers D12 items 2 and 3. Add one job row for `/sc:release-testing` after the post-release row of `src/superclaude/core/HOW-WE-WORK.md` (near line 237) and one row in its Other commands table, saying where it sits in the order (`/sc:release-prep`, then `/sc:release-testing`, then `/sc:release`, then `/sc:post-release`), then copy the file byte for byte to `plugins/superclaude/skills/sc-recommend/refs/HOW-WE-WORK.md` and check with `cmp`. Add `release-testing` to `_OTHER_COMMANDS` in `tests/core/test_how_we_work_routing_table.py` (line 27) and to `_POST_REFRESH_ADDITIONS` in `tests/recommend/test_routing_refresh.py` (line 37). Same shared-file rule as Task 25.

Acceptance criteria:
- `cmp` of the two HOW-WE-WORK.md files prints nothing, and `uv run pytest tests/core tests/commands tests/recommend -q` passes.

## Task 27: Register the changelog, user guide, design copy and temporary-checkout note

Covers D12 items 6 and 10. Add under `## [Unreleased]` of `CHANGELOG.md` a subsection "New command: `/sc:release-testing` and the `sc-release-testing-protocol` skill (issue 1267)"; add the index row, hand count and a section in the pattern of `docs/user-guide/commands.md` (line 11 count, a row beside closeout's, a section like closeout's); copy the design to `docs/designs/sc-release-testing.md`; in `CLAUDE.md` extend the paragraph on internal temporary checkouts ("The four cases are") with `promote.sh`. Shared-file rule as in Task 25.

Acceptance criteria:
- `uv run pytest tests/docs tests/core -q` passes (the tests that read these files).
- The `CLAUDE.md` paragraph names `promote.sh` and still reads as a list of cases.

## Task 28: Sync, verify and run the whole suite

Depends on: Task 12, Task 17, Task 24, Task 26, Task 27

Covers the source Constraints and D12 item 7. Run `make sync-dev`, `make verify-sync`, `make lint` and `uv run pytest -q`; fix whatever the new files broke, without staging any `.claude/` mirror. Record the exact commands and results under `./artifacts/t28-full-suite.log`.

Acceptance criteria:
- `make verify-sync`, `make lint` and `uv run pytest -q` all pass, shown by the log.
- `git status --short` lists no path under `.claude/`.

## Phase 6: Publish (three pull requests, nothing merged)

## Task 29: Open pull request A (the settings helper)

Depends on: Task 3

Covers the source requirement that every pull request goes through pr-submit. Commit Tasks 1 to 3 on their own branch cut from `origin/integration` (name `<login>/issue-1267-prep-flags` within the 24-character rule or `<login>/issue-1267`), then run `/sc:pr-submit --monitor 3 --head <branch> --base <development branch> --title "feat(issue): settings helper flags for release-testing (issue 1267)" --body "..."` with the body ending in the Claude Code attribution line and a `## Generator-Constraint Considered` section when a gate or validator file is touched. Verify the returned URL points at `IronbellyOrg/IronClaude`. Merge nothing.

Acceptance criteria:
- The pull request URL printed by the run is `https://github.com/IronbellyOrg/IronClaude/pull/<n>` and the pull request is not merged.
- `.dev/issues/1267/progress.md` records the URL and pr-submit's final status.

## Task 30: Open pull request B (the skill, scripts, command and registration)

Depends on: Task 28

Covers the same source requirement for B. Commit Tasks 4 to 17 and 25 to 27 (and the `.dev/tasks` package) on the build branch, rebase on `origin/integration` if it moved, and run `/sc:pr-submit --monitor 3` with the title `feat(release): /sc:release-testing command and skill (issue 1267)`. The body names pull request A as a prerequisite and states that the identity file, the staging branch and the Coder template are not built by it. Merge nothing.

Acceptance criteria:
- The pull request URL points at `IronbellyOrg/IronClaude` and is not merged; progress.md records it and the final pr-submit status.

## Task 31: Open pull request C (step files and coverage test), stacked on B

Depends on: Task 30

Covers the same source requirement for C. Commit Tasks 18 to 24 on a branch cut from the build branch, open it with `/sc:pr-submit --monitor 3 --base <branch of pull request B>` titled `test(release): step files, install script and coverage test for release-testing (issue 1267)`, and say in the body that it must be retargeted to the development branch after B lands. Merge nothing.

Acceptance criteria:
- The pull request URL points at `IronbellyOrg/IronClaude`, the base is the branch of pull request B, and it is not merged; progress.md records it.
