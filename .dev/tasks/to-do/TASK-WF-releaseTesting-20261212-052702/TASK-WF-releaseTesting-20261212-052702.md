---
schema: workflow-plan/1.2
source: ./source.md
strategy: systematic
depth: standard
slug: TASK-WF-releaseTesting-20261212-052702
version: "1"
priority: High
created_date: "2026-12-12"
---

# Build /sc:release-testing and the sc-release-testing-protocol skill (issue 1267)

Source: ./source.md
Goal: ship the command `/sc:release-testing`, the skill `sc-release-testing-protocol` with its three scripts, templates, catalogue, step files, tests and registration, as three stacked pull requests (A the settings helper, B the skill, C the step files) that each pass their tests and are opened through `/sc:pr-submit --monitor 3`, with nothing merged by the builder.

## Constraints

- The specification is `.dev/designs/20261210-release-testing/design.md` (called "the design"; D-numbers are its paragraph labels) with `.dev/designs/20261210-release-testing/summary.md`. Where this plan and the design differ, the design wins; where the design is silent, follow the nearest existing tool it names (`sc-closeout-protocol` for shape). The "Revision 1" section of `./source.md` lists review findings this plan fixes.
- Python only through `uv run`. The scripts of the skill are bash with `jq`, `gh` and `git`. No file of the skill, its tests or step files types a branch name: the roles are the arguments `--development`, `--staging` and `--release` of every script (D11), the remote is the typed word `origin`, and only SKILL.md Wave 0 reads the identity file and stops `E-NO-ROLE`. Every `gh` call carries `--repo <R>` with `<R>` read from the URL of `origin`; a `gh api` path is `user` or starts with `repos/<R>/`.
- No installed primitive (command, skill, template, script, step file) names a `src/superclaude/` path; use `~/.claude/skills/sc-release-testing-protocol/...` and name the project `.claude/` copy second.
- Never stage or commit anything under `.claude/`. After editing under `src/superclaude/` run `make sync-dev` and `make verify-sync`. `.dev/tasks/` is staged.
- Script tests put a fake `gh` and a thin `git` first on `PATH` (the way `tests/skills/test_closeout_protocol.py` does) and run no network call and no real push.
- Nothing is merged and no GitHub issue or pull request is written except the three pull requests of Phase 7. The rehearsal on a scratch repository, a real promotion and any live session are not part of this build and must not be claimed as run.
- Branches: pull request A uses `<login>/issue-1267-flags` cut from `origin/integration`; pull request B uses `<login>/issue-1267-skill` cut from A's branch and is opened with A's branch as its base; pull request C uses `<login>/issue-1267-steps` cut from B's branch and is based on it. Each is retargeted to the development branch after the one below it merges. All work is done on the one build branch `<login>/issue-1267`, one commit per task with the prefix `[A]` (Tasks 1 to 3), `[B]` (Tasks 4 to 17 and 26 to 28) or `[C]` (Tasks 18 to 25). Tasks 30 to 32 create the three stacked branches from those commits by cherry-pick in task order (A first, B on A, C on B), and each runs `uv run pytest -q` and `make verify-sync` on its own tip.
- At the end of every phase append one line to `.dev/issues/1267/progress.md` saying what finished and what was not run.

## Phase 1: Settings helper (pull request A)

## Task 1: Add --assignee, --no-assign and --no-label to the issue settings helper

Covers the helper part of D4.5 and D12 item 14. In `src/superclaude/skills/sc-issue-protocol/scripts/issue_prepare.py` extend `parse_args`, `validate`, `sync_issue_side`, `prepare` and the `Context` tuple so that `--assignee <login>` makes the issue's assignee set exactly that login (it adds the login and removes any other assignee it read; today only `@me` is ever added), refusing a login that is not a collaborator with push permission before any write (reason `assignee_refused`, checked with one read of `repos/<R>/collaborators/<login>/permission`), `--no-assign` skips every assignee write, and `--no-label` skips the watcher's trigger label which is applied by default. `--assignee` together with `--no-assign` is a usage error (exit 2). Raise `MAX_CALLS` from 20 to 30. Add about 9 tests to `tests/skills/test_issue_prepare.py` using that file's fake runner, including a test that a run which would need a 31st call stops at the cap and a test that a closed issue still gets no write with the new flags. Update `src/superclaude/skills/sc-issue-protocol/refs/prepare.md` (lines 58 and 73 say the helper never removes an assignee, which `--assignee` changes; line 9 lists the typed flags) and the files-table row of `src/superclaude/skills/sc-issue-protocol/SKILL.md`.

Acceptance criteria:
- A test shows `--assignee` replacing another assignee and printing the usual `prepared: assignee @<login>` line, and a second run printing `already:` with no write.
- A test shows a login without push permission refused with `assignee_refused` and no write call made.
- A test shows `--no-label` making no label write and `--no-assign` making no assignee write, with the old default behaviour unchanged when neither flag is given.
- A test pins the call cap at 30 and a test pins that a closed issue gets no write under the new flags.
- The existing 46 tests and the drift tests of that file still pass (`uv run pytest tests/skills/test_issue_prepare.py -q`).
- `refs/prepare.md` no longer says the helper never removes an assignee without naming `--assignee` as the one exception.

## Task 2: Add --complexity and --priority to the issue settings helper

Depends on: Task 1

Covers D4.5 (Priority and Complexity rows). In `issue_prepare.py` add `--complexity simple|medium|complex` and `--priority urgent|high|medium|low`. Find the organization's field by name with `gh api orgs/<owner of R>/issue-fields` (the one `orgs/` path the issue skill allows, per `src/superclaude/skills/sc-issue-protocol/refs/create.md`), write both values in one POST to `repos/<R>/issues/<N>/issue-field-values` with a body of the shape `{"issue_field_values":[{"field_id":<id>,"value":"<option name>"}]}` (a POST adds; never a PUT), and read them back by option name using the single-select rule of `refs/labels.md` (compare `single_select_option.name`, not the numeric `value`). Print `prepared:`, `already:` or `not set:` lines in the helper's existing format, with the reasons `field not found in org`, `option not found`, `write denied`, `not applied after write`. This is the first code for a rule that exists only as prose today; say so in the module docstring. About 7 tests.

Acceptance criteria:
- Tests cover a successful write with read-back, a missing field, a missing option, a refused write and a write that reads back different.
- The POST body and endpoint are asserted in the fake runner (POST, never PUT; the path starts with `repos/`).
- `uv run pytest tests/skills/test_issue_prepare.py -q` passes and `uv run ruff check src/superclaude/skills/sc-issue-protocol` is clean.

## Task 3: Add --iteration current to the issue settings helper

Depends on: Task 2

Covers D4.5 (Iteration row). In `issue_prepare.py` extend `ITEMS_QUERY` with the Project's `Iteration` field (its iterations with id, title, start date and duration, and the item's current iteration value), add `--iteration current` that picks the iteration whose dates include today (a date argument is injected for tests), writes it with the existing `updateProjectV2ItemFieldValue` mutation shape using `iterationId`, and reads it back. No iteration covering today prints `not set: Iteration current: no iteration covers today`. Keep the drift tests of `tests/skills/test_issue_prepare.py` (near line 782) passing, extending them only where the helper's query now holds more than the watcher's. Mention the flag in `refs/prepare.md` and `SKILL.md`. About 5 tests, including one that today's date falls in the second of two iterations.

Acceptance criteria:
- A test shows the right iteration chosen from two, written and read back.
- A test shows the `no iteration covers today` line and no write.
- The drift tests still pass and `make verify-sync` is clean after `make sync-dev`.

## Phase 2: Templates and catalogue (pull request B starts)

## Task 4: Write the catalogue template

Covers D5.3, D5.6 and D5.7. Create `src/superclaude/skills/sc-release-testing-protocol/templates/catalogue.md`: the 18 group rows G01 to G18 and the 13 cross-cutting rows C1, B1, U1, U2, U3, A1 to A6, P1, R1, with the columns `id`, `name`, `covers`, `steps`, `paths`, `safety`, `complexity`. The `covers` cells list every shipped name as `cmd:<name>`, `skill:<name>`, `agent:<name>`, `hook:<name>`, `cli:<name>`, each name in exactly one group per the group table of D5.3 and `research/inventory.md` section S12; read the names from the installer functions named in D5.5 (`list_available_commands()`, `list_available_agents()`, `list_available_skills()`, `_FRESHNESS_SCRIPTS` plus `_LEGACY_SCRIPTS` of `install_hooks.py`, `main.commands`, and the files of `skills/ccsession-tag/hooks/`), not from memory. `steps` is `docs/testing/release/G<nn>-<slug>.md` for a group and `docs/testing/release/XC-cross-cutting.md` for a cross-cutting row (a plan decision: the design has no step file for them). `safety` is `yes` for exactly C1, U1, U2, U3 and A1 to A6. `complexity` follows the proposal of D4.5 (`Complex` for every Tier C row).

Acceptance criteria:
- The table has 31 rows and the safety set is exactly C1, U1 to U3, A1 to A6.
- Every installer-listed name appears in exactly one `covers` cell (checked once by a throwaway script whose output is kept under `./artifacts/t4-covers-check.txt`, later enforced by the coverage test of Task 25).
- No row holds a branch name.

## Task 5: Write the issue body templates

Depends on: Task 4

Covers D4.4. Create `templates/parent-body.md` and `templates/test-body.md` in the skill folder. Each has the 11 headings of `src/superclaude/skills/sc-issue-protocol/templates/issue-feature-simple.md` in order (including the full heading `Components Affected (from /sc:analyze)`), filled with the cells D4.4 lists, the two visible lines `Runner:` and `Safety:` above the first heading for a row body, then the row (or candidate) marker and last the closing marker `<!-- sc:issue:create template=issue-feature-simple -->`. The body carries no commit sha. Slot syntax is the single-brace placeholders the closeout templates use. Add `tests/skills/test_release_testing_templates.py` with the heading test: it reads the headings from the create template in the repo and asserts both templates have them in order and end with both markers.

Acceptance criteria:
- `uv run pytest tests/skills/test_release_testing_templates.py -q` passes and fails when a heading is removed from a template copy (asserted on a temporary copy).
- The budgets of the design are kept (parent body 20 lines, test body 36 lines).

## Task 6: Write the record and result templates

Depends on: Task 5

Covers D6.4, D9.1 and the `next:` decision of the packaging design. Create `templates/record.md` (first line `<!-- sc:release-testing record commit=<40-hex> decision=GO|NO-GO -->` and the fenced block of D9.1: scorecard, commit, version, rows, coverage, passes, findings, follow_up, waivers, fixes, verdict, reasons, owner_decision, decided_by, decided_at) and `templates/result.md` (the fixed result block printed last by the skill; its key set ends with `next:`, which is `/sc:release X.Y.Z` after a line `RECORD ok` and otherwise `none`). Add one key-set test to `tests/skills/test_release_testing_templates.py` that reads both templates and pins their keys, including the closing key `next:`.

Acceptance criteria:
- The key-set test fails if `next:` is removed from the result template or is not its last key.
- The record template's keys equal the keys D9.1 lists (asserted).

## Phase 3: The three scripts of the skill

## Task 7: Create the script test harness and promote.sh check

Depends on: Task 4

Covers D3.1, D3.2, D11 and the `check` part of D12 item 1. Create `src/superclaude/skills/sc-release-testing-protocol/scripts/promote.sh` with subcommand `check --commit <X> --development <role value> --staging <role value> --release <role value>`: the arguments have no default and no file path (a missing one is a usage error); the remote is the typed word `origin`. It implements the six lines of D3.2 (the staging branch exists on the remote; `X` is an ancestor of the development role; `X` is not already an ancestor of staging; the three version files and the newest versioned changelog section agree, `## [Unreleased]` holds no entries and the tag is not listed by `git ls-remote --tags origin`; `git merge-tree --write-tree` prints the tree of `X`, testing the exit code first and then comparing the printed tree; the release role is an ancestor of `X`), the refusal tokens `no_staging`, `not_on_development`, `already_on_staging`, `version_not_ready`, `staging_differs`, `release_not_contained` and the generic `git_old`, `gh_failed`, and the three-case `version_not_ready` text exactly as D3.2 gives it: the entries case names `/sc:release-prep V` and `--commit <sha>`; the tag case names `/sc:release-prep` with no version and no `--commit`; the file case names the disagreeing file and `/sc:release-prep V`. Derive `<R>` from the URL of `origin`. Also create the harness `tests/skills/release_testing_fakes.py` (a fake `gh` and thin `git` first on `PATH`, builders for a scratch repository with a development, staging and release branch under fixture role names passed as arguments) and `tests/skills/test_release_testing_promote.py` with a test per refusal token and one for the pass case.

Acceptance criteria:
- `uv run pytest tests/skills/test_release_testing_promote.py -q` passes with a test for each refusal token and the pass case on a real scratch git repository built in a pytest temporary directory.
- The three `version_not_ready` texts appear verbatim, and a test asserts each case's own strings: the entries case holds `/sc:release-prep V` and `--commit <sha>`, the tag case holds `/sc:release-prep` and no `--commit`, the file case holds the disagreeing file name and `/sc:release-prep V`.
- A test shows `check` creates or moves no local branch, no tag and no remote ref (`git for-each-ref` outside `refs/remotes/` is identical before and after, and the fixture clone is fetched first so the fetch inside `check` changes nothing it compares).
- A text test shows no script of the skill contains the strings `integration` or `master` or a literal role value as a branch name (refusal tokens such as `no_staging` and the words development, staging and release as role words are allowed), and none contains `--admin`, `--squash`, `--rebase`, `--auto` or `--delete-branch`.
- A missing role argument is a usage error, and no script reads `.github/branch-roles.conf` (asserted by a text test).

## Task 8: Add promote.sh run

Depends on: Task 7

Covers D3.3, D3.4 (shared steps), D8, D19.4. In `scripts/promote.sh` add `run --parent <P> --commit <X>` with the three role arguments of Task 7. Every step reads first and prints `already_final` when its work is done; it repeats `check` before the merge. Step 1 pushes the bookmark branch `promote-<sha7>` from a temporary checkout made with `git worktree add -b promote-<sha7> <tmp-folder> X` (an allowed internal temporary checkout; the owner's checkout is never switched). Step 2 prints `NEXT open_pr` with the two commands of D3.3 and exits 1. Step 3 loops over `poll-ci-checks.sh --pr <n> --repo <R>` (installed under `~/.claude/skills/sc-pr-submit-protocol/scripts/`, project copy second) for at most 30 minutes counting `clean` only when the `Tests` workflow is listed, refusing `checks_not_green`. Step 4 refuses `pr_head_moved`, prints `WAITING needs_approval pr=<n>` (exit 1) when `reviewDecision` is not `APPROVED` (never approving, never `--admin`), and otherwise merges with `gh pr merge <n> --repo <R> --merge --match-head-commit <head sha>`. Step 5 verifies that the merge commit `M` has second parent `X` and the tree of `X`, with the single refusal token `tree_differs` for either difference (there is no `merge_commit_off`). Step 6 prints `PROMOTED commit=<M> source=<X> pr=<n>`, deletes the bookmark with `git push origin --delete promote-<sha7>` and removes the temporary checkout; a failed cleanup is a warning, never a refusal. The checkout and the bookmark are kept on `NEXT open_pr`, `WAITING needs_approval`, `checks_not_green` and `pr_head_moved`. After a fix merges, `refs/run.md` (Task 17) prints the D8 Coder pin lines `gh workflow run <workflow> --repo <coder-repo> -f sha=<M2>` and `coder update <workspace>` and the skill runs neither; this task only makes `run` print `M2`. Tests extend `tests/skills/test_release_testing_promote.py`.

Acceptance criteria:
- Tests cover `NEXT open_pr`, red checks, no `Tests` run listed (loop bound injected short), a moved head, `WAITING needs_approval`, a successful merge, a pull request merged by hand (`already_final`), a wrong second parent and a different tree (both `tree_differs`).
- A test asserts the exact `gh pr merge` argument vector and that none of the five banned flags can appear.
- Tests assert the checkout and the bookmark still exist after `NEXT open_pr`, `WAITING needs_approval`, `checks_not_green` and `pr_head_moved`, and are gone, with the `PROMOTED` line printed, after a verified merge.

## Task 9: Add promote.sh merge for fix pull requests

Depends on: Task 8

Covers D3.4 and D7. Add `merge --pr <n>` (with the three role arguments) to `scripts/promote.sh`: steps 3 and 4 of `run` as one command for a fix pull request into staging (wait for the newest `Tests` attempt on its head, refuse `checks_not_green`, stop `WAITING needs_approval` or merge pinned to that head, print `already_final` and the merge commit for a pull request a person already merged). It shares the functions of `run`, so it adds no new rule. Tests extend `tests/skills/test_release_testing_promote.py`.

Acceptance criteria:
- Tests cover merge pinned to the head, `WAITING needs_approval`, `already_final` with the merge commit printed, and `checks_not_green`.
- `merge` and `run` call one shared function for the wait-and-merge steps (asserted by a test that stubs the shared function name).

## Task 10: Create file-tests.sh with the propose subcommand

Depends on: Task 4, Task 7

Covers D4.6 and D12 item 16. Create `scripts/file-tests.sh` in the skill folder with `propose --commit X --development <role value> --staging <role value> --release <role value> [--team F]`, read-only. It first looks for the open candidate parent with the lookup of D4.2 (title `[RELEASE TEST] candidate ...`, the candidate marker in the body and an author equal to `gh api user -q .login`) and, when that parent's body holds the confirmed assignee block, prints `ASSIGNEES confirmed P=<n>` and stops with no check; otherwise it runs `promote.sh check` and, after a pass, reads the team file (default `~/.config/superclaude/iteration-plan.json`, or a pointer file `{"schema":"iteration-plan-pointer/1","config_path":...}` followed one level) with `jq`, printing `TEAM ok <path>`, `TEAM missing <path>` or `TEAM invalid <reason>` and one `ASSIGN <row> <login|none> <reason>` line per catalogue row by the rule of D4.6 (area owner by whole-word title match, mapped through `people[].id` to `login`; else a capability match; only `status: active` and `access.<repo key>: write`; fewest proposals divided by `share`; the parent proposed to the `approver`; a `human` row never proposed; both rows of one group get the same person). With the file missing or invalid it prints `COLLAB <login>` for each collaborator with push permission from `gh api repos/<R>/collaborators --paginate`. Add `tests/skills/test_release_testing_file_tests.py` with team-file fixtures (the design names the file `test_release_testing_propose.py`; the plan keeps one file for the three subcommands).

Acceptance criteria:
- Tests cover an area owner matched, a capability fallback, spread by share, a person with `access` read or status `leaving` never proposed, no match, a pointer file, a missing file, an invalid file, a `human` row never proposed.
- A test shows `propose` with an open parent holding the confirmed block prints `ASSIGNEES confirmed` and calls no check even when check would print `already_on_staging`, and another shows a stranger's lookalike issue is ignored.
- `propose` writes nothing (the fake `gh` records no write call).

## Task 11: Add file-tests.sh open

Depends on: Task 5, Task 10

Covers D4.2, D4.5 (parent column), D4.6 (assignee block) and D13 item 3a. Add `open [--commit X] [--assignees F]` (with the three role arguments) to `scripts/file-tests.sh`: it reads the running login, lists open issues with `gh issue list --repo <R> --state open --limit 500 --json number,title,body,author` and keeps only a candidate parent whose author equals that login. One found with the same `X` runs the settings pass on the parent (through `issue_prepare.py`, found under `~/.claude/skills/sc-issue-protocol/scripts/` first then the project `.claude/skills/` copy, with the call line of D4.5) and prints `PARENT <P> X=<X> state=open`; another `X` prints `REFUSE candidate_open P=<P> X=<X>`; two found refuse naming both. None found runs `promote.sh check`, requires `--assignees` (else `REFUSE no_assignees`), checks every login against the push collaborators (`REFUSE assignee_refused`), checks `gh api repos/<R>/issue-types` and `gh label list` for the wanted type and label, creates the parent with `gh issue create --type Task --label enhancement` and the 11-heading body of `templates/parent-body.md` holding the candidate marker and the assignee block, runs the settings pass, reads back the type, the label, the absence of the watcher's trigger label and the body (both markers and the 11 headings) and prints `PARENT <P> X=<X> state=new`. A failed set or read-back is an `UNSET parent <item>: <reason>` line (`UNSET type`, `UNSET label`, `UNSET body`, or the helper's item) and exit 1; the script reads the helper's lines, not its exit code: every `not set:` line or a last line other than `prepare: complete` is an UNSET. Extend `tests/skills/test_release_testing_file_tests.py` with the item 3a cases for `open`.

Acceptance criteria:
- Tests cover `state=new`, `state=open` (including a rerun after a failed first settings pass, which runs the pass again and exits 1 on an UNSET), `candidate_open`, two parents, a foreign author, `no_assignees`, `assignee_refused`, and an installed helper without the new flags (exit 2 becomes an UNSET).
- A test for each of `UNSET type`, `UNSET label` and `UNSET body` (a fake `gh issue view` that returns no type, no label, a body without a marker) asserts exit 1, and a test asserts that a present trigger label is an UNSET.
- A test feeds a fake helper output with a `not set:` line and one ending `prepare: partial` and asserts exit 1.

## Task 12: Add file-tests.sh rows

Depends on: Task 11

Covers D4.3, D4.4, D4.5, D4.6. Add `rows --parent <P> --commit <X>` (with the three role arguments) to `scripts/file-tests.sh`. It reads the per-row `<row> <login|->` lines from the parent's assignee block and refuses `no_assignees` before any create when the block is missing; each row gets its own login, or `--no-assign` for `-`. It expands `templates/catalogue.md` into rows (each group row into `Gnn` and, when its step file has Tier C steps, `GnnC`; the 13 cross-cutting rows as they are; up to 49), reads the parent's sub-issues (`gh api repos/<R>/issues/<P>/sub_issues --paginate`) for the row marker `<!-- sc:release-testing row=<id> parent=<P> -->`, prints `EXISTS <id> #<n>` or creates the issue with `gh issue create --repo <R> --type Test --label enhancement --parent <P> --title "[TEST <id>] <check> (candidate #<P>)" --body-file <file>` from `templates/test-body.md` (the 11 headings, the `Runner:` and `Safety:` lines, `Priority` of `Urgent` for a safety row and `High` otherwise, the row marker then the closing marker), prints `FILED <id> #<n>`, re-reads the list once and prints `orphan <id> #<n>` for a created row not listed (exit 1). After every row is created or found, a second pass calls the settings helper once per row (own assignee or `--no-assign`, `--no-label`, Priority, Complexity from the catalogue, Status backlog, iteration current), reads back type, label, trigger-label absence and body as in Task 11, and prints `SET <id> #<n> ok` or `UNSET <id> #<n> <item>: <reason>`. The last line is `ROWS filed=<a> exists=<b> orphan=<c> unset=<d>` and the exit code is 0 only when `orphan` and `unset` are both 0.

Acceptance criteria:
- Tests cover FILED, EXISTS on a rerun (no second create), an orphan, a failed set on one row with the pass still visiting every other row, `no_assignees` with no create call made, a `human` row left unassigned, a safety row getting `Urgent`, and the exact create argument vector.
- Expansion is tested on a fixture catalogue and fixture step files (a group with and without Tier C steps gives two rows or one); the row count of the real catalogue is asserted by the coverage test of Task 25.

## Task 13: Create record.sh with the result subcommand

Depends on: Task 6

Covers D6.1, D6.3 and D12 item 1. Create `scripts/record.sh` with `result --row <id> --file <f> --commit <sha> --development <role value> --staging <role value> --release <role value>`: validate the first line `RESULT <id> <40-hex> PASS|FAIL|SKIP` and the finding lines `FINDING <Blocking|Medium|Note> <Decision|Missing|Safety|-> <step ref>: <text>`, refusing with `bad_form` (no valid first line; PASS with a Blocking finding; FAIL with no Blocking finding; a finding without a grade; a Blocking one without a basis), `safety_floor` (a FAIL of a safety row with a finding graded below Blocking), `stale_head` (the commit is not the live staging head), `secret_found` (run `~/.claude/skills/sc-issue-protocol/scripts/comment_scan.py --file <f>` through `uv run --no-project python`, plus an own environment-dump test: three or more `NAME=value` lines of usual variable names or any `ANTHROPIC_API_KEY=` or `GH_TOKEN=` line) and `pass_cap` (a result on a fourth head), posting nothing on a refusal and otherwise posting one comment on the row's issue. Create `tests/skills/test_release_testing_record.py`.

Acceptance criteria:
- A test per refusal token and one for a posted comment, using the fake `gh`.
- A test shows a fake `ghp_` token of 36 characters and an `ANTHROPIC_API_KEY=` line are both refused and the output never prints the secret text.

## Task 14: Add record.sh build

Depends on: Task 13, Task 4, Task 6

Covers D6.2, D6.4 to D6.8 and D9.1 (record body). Add `build` (with the three role arguments) to `scripts/record.sh` (reads, writes nothing): expand the catalogue like `rows`, match each row to its sub-issue by the row marker, read only comments whose author is the parent's author, take the newest result per row for the live head, compute statuses `PASS`, `WAIVED` (a `WAIVE <ids> <40-hex head> "<owner's own words, quoted>" <reason>` comment on a non-safety row without a Blocking Safety finding; a waiver naming a safety id prints `never_waived` and is ignored), `FAIL`, `MISSING` (never filed, no result, `SKIP`, or stale), the rerun rule by `paths` globs after a fix, the pass counter with the cap of 2 fix cycles, the coverage table per group (`selected`, `passed`, `failed`, `waived`, `missing`), findings counts, the Medium follow-ups (and the one question of D6.8 for the session to ask), and the binary verdict (PASS only with no FAIL and no MISSING), printing the record block of `templates/record.md` and exiting 0 for PASS, 10 for FAIL, 11 for ESCALATE.

Acceptance criteria:
- Tests cover the worked cases of D6.9: all pass, one failed row, a missing row, a never-filed row, a waiver of a safety row ignored with `never_waived`, a waiver without quoted words ignored, a waiver of a non-safety row accepted and printed, a stranger's comment ignored, a stale head, a second and a third pass, the escalate exit 11.
- A test shows `build` makes no write call in the fake `gh`.

## Task 15: Add record.sh post and check

Depends on: Task 14

Covers D9.1, D9.2 and the HANDOFF block. Add `post --decision GO|NO-GO` (refuses `not_pass` for GO unless the printed verdict is PASS; posts the record comment with its first-line marker once; NO-GO is always allowed) and `check --staging <role value> --repo <R> --head <40-hex>` (read-only: finds the single open parent by marker and author, takes the newest record comment by the parent's author and refuses `unreadable` when it was edited, requires the live staging head to equal the record's `commit` and `--head`, `verdict: PASS` and `owner_decision: GO`), printing exactly `RECORD ok commit=<sha> version=X.Y.Z parent=<n>` with exit 0, or `RECORD refuse why=<none|head_moved|not_go|unreadable>` with exit 1.

Acceptance criteria:
- Tests cover GO refused on a FAIL verdict, NO-GO posted, a second post printing the existing record (no duplicate), every `check` refusal reason, an edited record, and the success line byte for byte.
- A test asserts that the HANDOFF block kept in `refs/run.md` (Task 17) names the command line, the one output line and the exit codes of D9.2; until Task 17 exists this assertion is written against the design text and moved to `refs/run.md` there.

## Phase 4: Skill text and command

## Task 16: Write SKILL.md and refs/promote.md

Depends on: Task 6, Task 9, Task 12, Task 15

Covers D1, D2, D3.6, D3.7, D7 and the Waves of the design. Create `SKILL.md` (at most 110 lines, frontmatter `name`, `description`, `allowed-tools`; files table; waves 0 to 4 of section 2 with the one question before filing, Wave 0 reading the identity file with `git config -f .github/branch-roles.conf --get roles.<role>` and stopping `E-NO-ROLE`, and passing the three role values to every script; repo and GitHub call rules; the return contract using the result template; error codes `E-NO-ROLE`, `E-GH-AUTH`, `E-NO-JQ`; Will and Will Not) and `refs/promote.md` (at most 45 lines: the six refusals, the run steps, how to drop a candidate with its four commands, flow-back, and where a fix's changelog line goes). Name `~/.claude/skills/sc-release-testing-protocol/` first and the project `.claude/` copy second; no `src/superclaude/` path; no branch name. Create `tests/skills/test_release_testing_protocol.py` by adapting the structure tests of `tests/skills/test_closeout_protocol.py`: frontmatter, no `model:`, `-protocol` name, line caps, no `src/superclaude/` path, every script path named exists, every row id named exists in the catalogue.

Acceptance criteria:
- `uv run pytest tests/skills/test_release_testing_protocol.py -q` passes.
- SKILL.md is at most 110 lines and `refs/promote.md` at most 45 (asserted).
- A text test shows only SKILL.md reads the identity file and no script does.

## Task 17: Write refs/run.md and the command file

Depends on: Task 16

Covers D6.8, D7, D8, D9.2, D1.3 and D12 item 1. Create `refs/run.md` (at most 90 lines: who runs a row, evidence and grading, the rerun rule, the fix loop with its cap and `/sc:closeout <fix PR> --issue <n>`, waivers with the owner's quoted words and the printed `never_waived`, the follow-up question for Medium findings of D6.8, the printed Coder pin lines of D8 that are never run, the record and `check`, and the HANDOFF block of D9.2 verbatim) and `src/superclaude/commands/release-testing.md` (at most 95 lines; frontmatter `name: release-testing`; options `--commit <sha>` and `--team <path>`; STOP rules before `## Activation`; the sentence that the command is never a worker; a blocking `## Activation` naming `Skill sc:release-testing-protocol`; no `model:`). Create `tests/commands/test_release_testing_command.py` by adapting `tests/commands/test_closeout_command.py`.

Acceptance criteria:
- `uv run pytest tests/commands/test_release_testing_command.py tests/skills/test_release_testing_protocol.py -q` passes, including the HANDOFF block assertion of Task 15 now pointed at `refs/run.md`.
- `make sync-dev` then `make lint-architecture` pass for the new skill and command (the command now exists).
- The command file and the skill agree on the Will bullets (asserted).

## Phase 5: Step files, install script, baselines and coverage test (pull request C)

## Task 18: Write the step-file README and the cross-cutting step file

Depends on: Task 4

Covers D5.6, D5.7, D5.8. Create `docs/testing/release/README.md` (how a row runs: tiers A, B and C, who runs each, one shell per tier, the format of an entry with `Do`, `Expected result` and `Result`, `[PERSON]` and `[NOT RUN: 16 Nov ruling]` markers, the `reuse:` syntax) and `docs/testing/release/XC-cross-cutting.md` with an entry `#### row: <id>` for each of the 13 cross-cutting rows C1, B1, U1, U2, U3, A1 to A6, P1, R1, each holding its commands and expected result as the D5.6 table gives them (the C1 gate command with the staging role as an argument placeholder, `uv build --out-dir`, the install and upgrade scenarios calling `docs/testing/release/e2e-install.sh`, the fake-token injections of A4, the named pytest pins of A5).

Acceptance criteria:
- Each of the 13 ids has one entry with all three blocks; no entry holds a branch name or a real secret.
- Every pytest path named exists in the repo (checked by the coverage test of Task 25).

## Task 19: Write the parametrised install script

Depends on: Task 18

Covers D5.6 rows U1 to U3, A1 to A4 and D10 item 2. Create `docs/testing/release/e2e-install.sh` as one parametrised copy of `docs/testing/v6.0.0/c-e2e-run.sh` (read it first; leave the original untouched): the version tag and the baseline tag become arguments, it needs no `.venv`, it asserts the `install --list` counts against the repo counts instead of printing them, runs the second-run no-change check and the real-HOME-unchanged proof, covers the expected `.bak.<time>` copy of an edited core file, adds the read-only home, symlink and fake-token cases, and keeps `env -i` for every command except the deliberate fake-token injection. A pytest runs `bash -n` and a dry mode that prints the plan without installing.

Acceptance criteria:
- `bash -n docs/testing/release/e2e-install.sh` passes and the dry mode runs in a pytest with no network.
- The script contains no tag literal (`v6.0.0`, `v5.0.0`) outside comments.

## Task 20: Write step files for groups G01 to G06

Depends on: Task 18

Covers D5.4, D5.7 and the group table of D5.3 for routing and help, plan and implement, review and reflect, troubleshoot and analyze, ideation and panels, PR, git, worktrees, closeout and post-release. Create `docs/testing/release/G01-routing-help.md`, `G02-plan-implement.md`, `G03-review-reflect.md`, `G04-troubleshoot-analyze.md`, `G05-ideation-panels.md` and `G06-pr-git-closeout.md`. Each has the header `covers:`, then `### Tier A`, `### Tier B`, `### Tier C`, and a `#### <kind>: <name>` entry for every name in that group's `covers` cell (Task 4), following the floor of D5.4 (command: Tier C usage smoke; skill: through its command, the four skills without a command have their own entry; agent: Tier C spawn probe; hook: Tier B installed script with a fed event; CLI: `--help` of every runnable leaf and one read-only run), citing the group's existing pytest folders as "covered by C1", using `reuse:` lines for the 5.0.0 guides named in D5.3 and writing new text where D5.3 says new text is needed.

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

Covers D5.3, D5.4 for research, specialist agents and confidence, freshness hooks, guard and launch hooks, session start and ccsession, installer, doctor, MCP and version. Create `docs/testing/release/G13-research.md`, `G14-specialist-agents.md`, `G15-freshness-hooks.md`, `G16-guard-hooks.md`, `G17-session-ccsession.md` and `G18-installer-doctor.md` in the format of Task 20. G15 refreshes `docs/testing/v5.0.0/user/D09-hooks-freshness-pragmatic.md` by `reuse:` lines; new Tier B hook steps are written only for the eight hooks that have no behaviour test today (freshness-session-start, freshness-user-prompt, freshness-post-read, freshness-subagent-stop, freshness-file-changed, reject-workspace-writes, session-init, pragmatic-subagent.js).

Acceptance criteria:
- Every name in the six groups' `covers` cells has exactly one entry heading in the group's file.
- G15 holds the Step 5 style entry for an Edit on an unread file expecting `FRESHNESS BLOCK` and `exit=2`.

## Task 23: Write the two baseline files and their tests

Covers D5.6 rows P1 and A6. Create `docs/testing/release/plugin-drift.md` (the list of plugin files whose content differs from the `src/superclaude/` twin today, one path per line, produced by a one-time `cmp` of every plugin file against its twin, plus the four counts of the plugin copy: commands, skills, agents and hook scripts, with the counting rule stated) and `docs/testing/release/a6-baseline.md` (the unscoped `gh` lines found today, one `path:line` each). Add `tests/skills/test_release_testing_baselines.py`: the plugin test fails on a newly drifted twin not in the baseline, on a baseline entry that no longer drifts, and on a changed count; the A6 test reuses `_GH_CMD`, `_command_lines` and `_repo_scoped` from `tests/pr_submit/test_static_grep.py` (imported or copied, extended to accept a `gh api user` path and to know `issue` and `label`) and fails on a new unscoped `gh` line not in the baseline.

Acceptance criteria:
- Both tests pass on the current tree and each fails when an extra drift, an extra unscoped line or a changed count is injected into a temporary copy (asserted).
- The baseline files list only paths that exist.

## Task 24: Make the CLI roster test complete

Covers D12 item 11. Edit `tests/cli/test_cli_registration.py` lines 31 to 43 so `EXPECTED_TOP_LEVEL_COMMANDS` lists all 19 top-level commands and the test asserts equality with `main.commands`.

Acceptance criteria:
- `uv run pytest tests/cli/test_cli_registration.py -q` passes and the test fails when a top-level command is added to `main.commands` without being listed (asserted on a monkeypatched copy).

## Task 25: Write the coverage test and the catalogue tests

Depends on: Task 4, Task 5, Task 17, Task 18, Task 20, Task 21, Task 22, Task 23

Covers D5.5, D4.4 (heading check), D12 item 15 and D13 item 2. Create `tests/skills/test_release_testing_coverage.py` asserting: every shipped name from the installer functions of D5.5 is in exactly one `covers` cell; every name in a `covers` cell exists; each covered name has a `#### <kind>: <name>` heading in its row's step file; every `steps` file exists; every `paths` glob matches a real path; every pytest path named in a step file exists; the real catalogue expands to the expected row count (13 plus 18 plus the number of groups whose step file has Tier C steps, at most 49); and the catalogue tests of D13 item 2: ids unique, `safety` in yes or no, the safety set pinned to exactly C1, U1 to U3 and A1 to A6 (a change needs an owner decision), every row id named in the skill text exists, and `claude -p` and `claude --print` appear in the step files only on a step marked `[NOT RUN: 16 Nov ruling]`. Failure text names the surface and says "add it to `templates/catalogue.md` and its step file".

Acceptance criteria:
- `uv run pytest tests/skills/test_release_testing_coverage.py -q` passes, and a temporary removal of one name from a `covers` cell, or of one `#### ` heading, makes it fail with the surface named (asserted on a temporary copy).
- The safety-set assertion fails when a row is added to or removed from the safety set.

## Phase 6: Registration

## Task 26: Register the command as never-as-worker

Depends on: Task 16, Task 17

Covers D12 item 4. Add `/sc:release-testing` to the never-as-worker sentence at `src/superclaude/core/WORKER-CONTRACT.md` line 24, to the `NEVER_AS_WORKER` tuple of `tests/skills/test_worker_contract.py` (line 981), to the pinned phrase `RULE_PHRASES["never-as-worker"]` of that file (it must change together with the contract text), and add the `WRITE_VERB_CLASSIFICATION` rows (line 2926) that the new skill's `git`, `gh` and `uv` write verbs need (count known only now that the skill text exists). Mirror the list in `docs/developer-guide/SuperClaude-Developer-Guide-Commands-Skills-Agents.md` (line 991), `docs/user-guide/orchestrator-mode.md` (line 28) and `docs/architecture/SUPERVISED-ORCHESTRATION-TECHNICAL-REFERENCE.md` (line 207). The release-testing, release and prep pull requests all edit this sentence and tuple; whichever lands last keeps every addition.

Acceptance criteria:
- `uv run pytest tests/skills/test_worker_contract.py -q` passes.
- The sentence in the contract and the pinned phrase in the test are identical for the new name, and the three docs name the command.

## Task 27: Register the routing guide rows and the two routing tests

Depends on: Task 17

Covers D12 items 2 and 3. Add one job row for `/sc:release-testing` after the post-release row of `src/superclaude/core/HOW-WE-WORK.md` (near line 237) and one row in its Other commands table, saying where it sits in the order (`/sc:release-prep`, then `/sc:release-testing`, then `/sc:release`, then `/sc:post-release`), then copy the file byte for byte to `plugins/superclaude/skills/sc-recommend/refs/HOW-WE-WORK.md` and check with `cmp`. Add `release-testing` to `_OTHER_COMMANDS` in `tests/core/test_how_we_work_routing_table.py` (line 27) and to `_POST_REFRESH_ADDITIONS` in `tests/recommend/test_routing_refresh.py` (line 37). Same shared-file rule as Task 26.

Acceptance criteria:
- `cmp` of the two HOW-WE-WORK.md files prints nothing, and `uv run pytest tests/core tests/commands tests/recommend -q` passes.

## Task 28: Register the changelog, user guide, design copy and temporary-checkout note

Depends on: Task 17

Covers D12 items 6 and 10. Add under `## [Unreleased]` of `CHANGELOG.md` a subsection "New command: `/sc:release-testing` and the `sc-release-testing-protocol` skill (issue 1267)"; add the index row, the hand count (line 11) and a section in the pattern of closeout's to `docs/user-guide/commands.md`; copy the design to `docs/designs/sc-release-testing.md`; in `CLAUDE.md` extend the paragraph on internal temporary checkouts ("The four cases are", near line 152) with `promote.sh`. Shared-file rule as in Task 26.

Acceptance criteria:
- `uv run pytest tests/docs tests/core -q` passes (the tests that read these files).
- The `CLAUDE.md` paragraph names `promote.sh` and still reads as a list of cases.

## Task 29: Sync, verify and run the whole suite

Depends on: Task 3, Task 15, Task 17, Task 19, Task 24, Task 25, Task 26, Task 27, Task 28

Covers the source Constraints and D12 item 7. Run `make sync-dev`, `make verify-sync`, `make lint` and `uv run pytest -q`; fix whatever the new files broke, without staging any `.claude/` mirror. Record the exact commands and results under `./artifacts/t29-full-suite.log`.

Acceptance criteria:
- `make verify-sync`, `make lint` and `uv run pytest -q` all pass, shown by the log.
- `git status --short` lists no path under `.claude/`.

## Phase 7: Publish (three stacked pull requests, nothing merged)

## Task 30: Open pull request A (the settings helper)

Depends on: Task 3

Covers the source requirement that every pull request goes through pr-submit, and the A branch rule of Constraints. Create branch `<login>/issue-1267-flags` from `origin/integration`, cherry-pick the `[A]` commits (Tasks 1 to 3) onto it, then run `/sc:pr-submit --monitor 3 --head <branch> --base <development branch> --title "feat(issue): settings helper flags for release-testing (issue 1267)" --body "..."`. The body states what the helper gains, ends with the Claude Code attribution line, carries a `## Generator-Constraint Considered` section when a gate or validator file is touched, and has a "Not run" paragraph (no live session, no real promotion, no rehearsal). Verify the returned URL points at `IronbellyOrg/IronClaude`. Merge nothing.

Acceptance criteria:
- The pull request URL printed by the run is `https://github.com/IronbellyOrg/IronClaude/pull/<n>` and the pull request is not merged.
- `.dev/issues/1267/progress.md` records the URL and pr-submit's final status.
- `uv run pytest -q` and `make verify-sync` pass on the tip of this branch, shown in `./artifacts/t30-tip-suite.log`.

## Task 31: Open pull request B (the skill, scripts, command and registration), stacked on A

Depends on: Task 29, Task 30

Covers the same source requirement for B. Create branch `<login>/issue-1267-skill` from A's branch, cherry-pick the `[B]` commits (Tasks 4 to 17 and 26 to 28) onto it and add the `.dev/tasks` package, and run `/sc:pr-submit --monitor 3 --base <branch of pull request A>` with the title `feat(release): /sc:release-testing command and skill (issue 1267)`. The body names pull request A as its prerequisite and says it is based on A's branch until A merges, states that the identity file, the staging branch and the Coder template are not built by it, ends with the Claude Code attribution line, carries the `## Generator-Constraint Considered` section (the pull request touches `record.sh` and `tests/skills/test_worker_contract.py`) and has a "Not run" paragraph. Merge nothing.

Acceptance criteria:
- The pull request URL points at `IronbellyOrg/IronClaude`, its base is the branch of pull request A, and it is not merged; progress.md records it and the final pr-submit status.
- `uv run pytest -q` and `make verify-sync` pass on the tip of this branch without the files of pull request C, shown in `./artifacts/t31-tip-suite.log`.

## Task 32: Open pull request C (step files and coverage test), stacked on B

Depends on: Task 31

Covers the same source requirement for C. Create branch `<login>/issue-1267-steps` from B's branch, cherry-pick the `[C]` commits (Tasks 18 to 25) onto it and open it with `/sc:pr-submit --monitor 3 --base <branch of pull request B>` titled `test(release): step files, install script and coverage test for release-testing (issue 1267)`. The body says it must be retargeted to the development branch after B lands, ends with the Claude Code attribution line, carries the `## Generator-Constraint Considered` section when it touches a validator file, and has a "Not run" paragraph. Merge nothing.

Acceptance criteria:
- The pull request URL points at `IronbellyOrg/IronClaude`, the base is the branch of pull request B, and it is not merged; progress.md records it.
- `uv run pytest -q` and `make verify-sync` pass on the tip of this branch, shown in `./artifacts/t32-tip-suite.log`.
