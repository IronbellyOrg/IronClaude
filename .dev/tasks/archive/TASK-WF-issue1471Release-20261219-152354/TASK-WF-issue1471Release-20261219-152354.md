---
schema: workflow-plan/1.2
source: ./source.md
strategy: systematic
depth: standard
slug: TASK-WF-issue1471Release-20261219-152354
version: "1"
priority: Medium
created_date: "2026-12-19"
---

# Release testing runs without stops (issue 1471)

Source: ./source.md
Goal: `/sc:release-testing` files every issue unassigned, checks its start conditions with one script, waits for pull requests instead of asking a person to run it again, files one issue per Medium cause without asking, and posts GO itself on a PASS verdict; the only wait for the owner left is the escalation after two failed fix rounds.

## Constraints

- Build small (issue order of Clay, 18 Dec). Delete first. Reuse `common.sh`, `promote.sh`, `record.sh`, `sc-closeout-protocol/scripts/branch-landed.sh` and the issue settings helper's `--no-assign`; write no new wait script. The only new script is `scripts/preflight.sh`.
- One small test per behaviour the issue names, added to an existing test file; a section that is removed takes its tests with it. No test pins the wording of skill or command prose, no test per error code, no matrix of edge cases. `/sc:iteration-plan` and `/sc:iteration-clickup` are not models for anything here; the models are `sc-closeout-protocol`, `sc-workflow-protocol`, `sc-implement-protocol` and `sc-release-protocol`.
- Skill text says the steps and what to tell the person; it does not restate a script verb by verb, and it adds no new rule about how skills are designed.
- Every changed text is plain English with no em or en dashes. Every heading added under `[Unreleased]` in `CHANGELOG.md` starts with `Breaking:`, `New:`, `Changed:`, `Removed:` or `Fixed:`.
- Edit `src/superclaude/` only, never the gitignored `.claude/` copies. Not changed: `refs/helpers.md` (it names no removed rule), `docs/designs/sc-release-testing.md` and `docs/testing/v6.4.*` (history).
- All skill paths below are relative to `src/superclaude/skills/sc-release-testing-protocol/` and written `<skill>/...`.

## Phase 1: One prep-check helper and the preflight script

## Task 1: Move the prep checkout of `promote.sh` into `common.sh`

Add `prep_at <commit> <release_prep.py arguments...>` to `<skill>/scripts/common.sh`. It makes a private temporary folder under `${TMPDIR:-/tmp}`, adds a detached checkout of the commit there with `git worktree add --detach`, runs `uv run --no-project python scripts/release_prep.py <arguments>` inside it, prints the last output line, removes the checkout (never forced; a checkout that stays is named on stderr) and the folder. It withholds `GH_TOKEN` and `GITHUB_TOKEN` unless `PREP_WITH_GH=1` is set (the `check --at` call reads git only; `propose` and `check --pr` call `gh`). It never runs the working tree's copy of `release_prep.py`.

In `<skill>/scripts/promote.sh`, `check_prep` (the inline checkout at lines 122 to 136) calls `prep_at "$X" check --at "$X"` and keeps its `CHECKED_OK` parse and its `version_not_ready` refusals; the separate message for a failed `mktemp` folds into the existing "printed no result line" message. Nothing else in `promote.sh` changes in this task.

Acceptance criteria:
- `check_prep` holds no `git worktree add`, `mktemp` or `uv run` of its own; the one copy of that code is `prep_at` in `common.sh`.
- The existing `promote.sh check` tests in `tests/skills/test_release_testing_promote.py` for `version_not_ready` and for the candidate commit's own checker still pass; a test that pinned the old `mktemp` failure message is deleted or follows the new message.
- No new test is added for `prep_at` itself; Task 2 covers it through the preflight.

## Task 2: Add `scripts/preflight.sh`

Depends on: Task 1

Create `<skill>/scripts/preflight.sh`, one job: every check of Wave 0 and of step 0 of Wave 1 in `<skill>/SKILL.md`, then one output line. It sources `common.sh`, takes only the optional `--commit <sha>` (through `parse_flags`), and runs from the repository root. In this order it:
- reads `origin` with `origin_repo` (refuses `no_origin` and `upstream_origin`, before any `gh` call);
- reads the three roles with `git config -f .github/branch-roles.conf --get roles.development|staging|release`, each a plain branch name by the rule `parse_flags` applies to `--staging` (refuses `no_role` and names what to add);
- refuses `gh_auth` when `gh auth status` fails, and `no_jq` when `jq` is missing;
- runs `git fetch --no-tags origin`, resolves `--commit` (refuses `not_on_development` when it is not a commit), and reads the version `V` from the `version = "..."` line of `pyproject.toml` at that commit, else at `origin/<development>`;
- finds the merged prep pull request: without `--commit`, runs `propose V` through `prep_at` (with `PREP_WITH_GH=1`) on a checkout of `origin/<development>` and takes `pr=<n>` from `PREP_PR_MERGED`; with `--commit C`, takes `n` from the pull request merged into the development branch whose merge commit is C (`gh api repos/<R>/commits/<C>/pulls`) and runs `propose V --pr <n>` first, as step 0 does today;
- reads the merge commit `M` of that pull request (`gh pr view <n> --repo <R> --json mergeCommit`) and runs `check V --pr <n>` through `prep_at` on `M`, so the checker that runs is the copy in the merged prep commit and never the working tree's (security correction of pull request 1483); only `PREP_MERGED` passes, and its `commit=` is the commit to test unless `--commit` was typed;
- makes the private temporary folder with `mktemp -d` (not removed; the session uses it as `$WORK`).

It prints exactly one stdout line, exit 0: `PREFLIGHT repo=<R> development=<d> staging=<s> release=<r> version=<V> commit=<40 hex> work=<dir>`; or one `REFUSE <token>: <what to do>` line, exit 1 (any other prep result is `REFUSE prep: <the RELEASE_PREP line>`; the line is clipped with `clip`). Usage text goes to stderr, exit 2. The header comment of the script states the usage and the output in the style of `promote.sh`, and no more.

Add two tests to `tests/skills/test_release_testing_promote.py` using the fakes in `tests/skills/release_testing_fakes.py`: one run that prints the `PREFLIGHT` line with the commit and version of a merged prep pull request, and one refusal (the upstream origin). They also show that the checker run is the merge commit's copy, not the working tree's, in the one pass test.

Acceptance criteria:
- `<skill>/scripts/preflight.sh` exists and is executable, sources `common.sh`, calls `prep_at` for both `release_prep.py` calls and never runs `scripts/release_prep.py` from the working tree.
- The pass test prints the `PREFLIGHT` line and the refusal test prints one `REFUSE` line; both are in `tests/skills/test_release_testing_promote.py`; no other preflight test is added.
- Start state: none, reads no runtime id at start: src/superclaude/skills/sc-release-testing-protocol/scripts/promote.sh:122

## Phase 2: Every issue is filed unassigned

## Task 3: Remove the assignment machinery from `file-tests.sh`, `common.sh` and the templates

In `<skill>/scripts/file-tests.sh` delete: `cmd_propose` and its dispatch entry, `resolve_team`, `validate_team`, `PROPOSE_JQ`, `REPO_ENTRY_JQ`, `collaborator_logins`, `print_collaborators`, `expand_home`, `read_assignee_block`, `render_assignee_block`, `check_assignees`, `parent_login`, the `BLOCK_*` and `TEAM_*` and `ASSIGN_*` variables, and the header text that describes them (propose, the assignee block, `ASSIGNEES confirmed`, `--assignees`, `--team`). `cmd_open` no longer reads or requires an assignee block: on the new-parent path it fills the template, creates the parent and runs the settings pass; `--commit` is required when no parent exists, as today. `settings_pass` always passes `--no-assign` (its `login` argument goes). `cmd_rows` no longer reads the block or refuses `no_assignees`. The parent is still found by `find_candidates` (title, marker, author). `open` and `rows` no longer accept `--assignees`, and no subcommand accepts `--team`.

In `<skill>/scripts/common.sh` delete `TEAM_ARG`, `ASSIGNEES_ARG`, `TABLE`, `MISSING_ROWS`, `lookup_login`, the `team` and `assignees` cases of `parse_flags` and the `login` field that `append_row` puts in each row (`record.sh` calls `expand_rows` and reads no login). In `<skill>/templates/parent-body.md` delete the `{{ASSIGNEES}}` line; delete the file `<skill>/templates/assignees.md`.

Acceptance criteria:
- `file-tests.sh` has the subcommands `open` and `rows` only; `propose`, `--team` and `--assignees` print the usage error.
- Every settings call of `open` and `rows` carries `--no-assign` and no `--assignee`; `rows` files a row without any assignee table in the parent.
- `common.sh` and `file-tests.sh` hold no word `assignee`, `TEAM_` or `lookup_login` except in the `--no-assign` flag name; `record.sh` still builds the rows (its tests pass in Task 4).
- `<skill>/templates/assignees.md` no longer exists and `parent-body.md` holds no slot `{{ASSIGNEES}}`.

## Task 4: Delete the tests of the removed assignment behaviour and keep one for the new

Depends on: Task 3

In `tests/skills/test_release_testing_file_tests.py` delete every test of `propose`, the team file, the assignee block (reader, writer, `ASSIGNEES confirmed`), `no_assignees` and `assignee_refused`, and drop `--assignees` and the assignee block from the setup of the tests that stay. Keep or add exactly one test that `open` and `rows` file the parent and the rows without an assignee table, with `--no-assign` on each settings call, and that the parent is still found by title, marker and author (a lookalike issue of another author is not taken). Fix `tests/skills/release_testing_fakes.py`, `tests/skills/test_release_testing_templates.py`, `tests/skills/test_release_testing_record.py` and `tests/skills/test_release_testing_build_template.py` only where they name `templates/assignees.md`, the `{{ASSIGNEES}}` slot or an assignee block, and delete a test of those files that only pinned that.

Acceptance criteria:
- `uv run pytest tests/skills/test_release_testing_file_tests.py tests/skills/test_release_testing_templates.py tests/skills/test_release_testing_record.py tests/skills/test_release_testing_build_template.py -q` passes.
- The word `assignee` appears in those files only in the `--no-assign` flag and in the one new test.
- The line count of `tests/skills/test_release_testing_file_tests.py` is lower than before this task.

## Phase 3: Waits instead of stops, Medium findings as issues

## Task 5: Tell a slow CI from a red one in `promote.sh`, and stop asking a person to run it again

In `<skill>/scripts/promote.sh`, `wait_and_merge` refuses with a new token `checks_pending` (not `checks_not_green`) when the bound ran out with checks still running or with no run of the Tests workflow listed (line 346); a red check keeps `checks_not_green` (line 330). The `WAITING needs_approval pr=<n>` second line (line 374) no longer says that a person runs the command again: it says the session waits for the pull request to be approved or merged and then runs the same command again. Update the header comment tokens (lines 29 to 32) and the comment of `wait_and_merge` to match. Add one test in `tests/skills/test_release_testing_promote.py`: the poll that never finishes within a short bound gives `checks_pending`, and a red poll gives `checks_not_green`; fix the existing promote tests that expected `checks_not_green` for the timeout.

Acceptance criteria:
- A timeout prints `REFUSE checks_pending: ...` with exit 1 and a red check prints `REFUSE checks_not_green: ...`; the one test shows both.
- `grep -n "run the same command again" <skill>/scripts/promote.sh` finds no line that addresses a person on the `WAITING needs_approval` or `checks_pending` path; the stop lines that need a person to repair something first (`gh_failed`, `checks_not_green`, `pr_head_moved`) keep their rerun advice (F2).
- `uv run pytest tests/skills/test_release_testing_promote.py -q` passes.

## Task 6: Remove the Medium follow-up question from `record.sh` and let `post` list several issues

In `<skill>/scripts/record.sh` delete the `QUESTION follow_up:` line of `PRINT_JQ` (line 584) and its header lines (64, 94 to 97). `--follow-up` of `post` takes one value that is a comma-separated list of issue URLs (no spaces); `check_follow_up` validates each URL as today (exactly `https://github.com/<R>/issues/<n>` of the origin repository, no control character) and the list goes into the `follow_up` field of the record unchanged (default `none`); `already_final` still compares nothing about it. The `MEDIUM <id> <step ref>: <text>` lines of `build` stay. `<skill>/refs/record.md` and `templates/record.md` keep `follow_up` (it now lists the filed issues). In `tests/skills/test_release_testing_record.py` delete the tests of the question line, and add one test: `post --decision GO --follow-up <url1>,<url2>` over a PASS verdict with Medium findings posts a record whose `follow_up` holds both URLs, and `build` prints no `QUESTION`; a Medium finding leaves the verdict PASS.

Acceptance criteria:
- `build` prints no line that starts with `QUESTION`; a PASS run with Medium findings still exits 0 and prints `VERDICT PASS`.
- The record of the new test shows `follow_up: <url1>,<url2>`; a URL of another repository is still a usage error (exit 2).
- `uv run pytest tests/skills/test_release_testing_record.py -q` passes.

## Phase 4: Skill and command text

## Task 7: Rewrite the steps of `SKILL.md` for the run without stops

Depends on: Task 2, Task 3, Task 5, Task 6

Edit `<skill>/SKILL.md` (read it in full first; line numbers shift). Required content:
- Front matter and intro: the command's arguments are `--commit`, `--coder-repo` and `--coder-workflow`; running it is the owner's "promote now" and nothing is asked before filing. Remove `--team`, the assignee sentence and the `go or no-go` ask from the description.
- Files table: add `scripts/preflight.sh`; remove `templates/assignees.md` and `file-tests.sh propose`; `templates/catalogue.md` no longer feeds an assignee table.
- Wave 0 is one call: `scripts/preflight.sh [--commit <sha>]` from the repo root; the session reads only its `PREFLIGHT` line (the repository, the three role values for `ROLES`, the version, the commit `C`, the folder to use as `$WORK`) or one `REFUSE` line, which stops the run with `status: stopped` and the token in `stop`. The old Wave 0 and step 0 command lists and the `E-NO-ROLE`, `E-GH-AUTH`, `E-NO-JQ` rows of the error table become that one refusal row (keep the advice for `no_role`, `gh_auth`, `no_jq` and `prep` in the refusal row of the table in one line each).
- Wave 1: `open --commit <C> ROLES`, then `promote.sh run`, then the Coder build, as today; remove steps (a) and (b). When `promote.sh run` prints `WAITING needs_approval pr=<n>`, the session waits for pull request `<n>` as `refs/promote.md` says, then runs the same command again; `REFUSE checks_pending` is the same (wait, run again); `REFUSE checks_not_green` and `pr_head_moved` stop as today.
- Wave 3: after the fix agent opens its pull request, the session waits for it as `refs/fix.md` and `refs/promote.md` say, then runs `promote.sh merge` again on `WAITING`; a fix agent that ends with no pull request is a failed fix round (`refs/fix.md`).
- Wave 4: after `record.sh build`: on `VERDICT PASS` the session files one issue per Medium cause with `/sc:issue --create` without asking, shows the `DOCS_DRIFT` list as information, runs `record.sh post --decision GO --follow-up <urls>` (no follow-up flag when there is no Medium finding) and then `record.sh check`. On `VERDICT FAIL` it goes to the fix loop; after two failed fix rounds, or on `ESCALATE`, it stops for the owner with the open Blocking findings and a last line `DECISION NEEDED:`. No go or no-go question and no follow-up question remain.
- Reactions and error tables: delete the rows `ASSIGNEES confirmed`, `TEAM ok`, `TEAM missing`, `QUESTION follow_up:`, the `assignee_refused` text of the `REFUSE` row, `no_assignees`, `assignee_refused` and the `VERDICT` row that asks go or no-go; change the `WAITING needs_approval` row to the wait; add `checks_pending`; the `RECORD ok` row sets `next` to words that say the release stage is next and names no command to type. The sentence that lists when the session waits on the owner names only the pull request wait of the escalation, `ESCALATE`, `pass_cap` and a waiver; no row tells a person to run the session again for a wait (F2).
- Will Do: drop "Ask the owner who each issue is assigned to, once, and go or no-go once"; add that the session waits for pull requests, files Medium findings as issues and posts GO on PASS.

Acceptance criteria:
- `SKILL.md` holds no `--team`, `assignee`, `propose`, `QUESTION follow_up`, `ASSIGNEES` or `/sc:release X.Y.Z`, and no sentence that asks a person to run the session or the command again for the approval wait or a slow CI; the stop rows `gh_failed`, `checks_not_green`, `pr_head_moved` and `candidate_open` keep their rerun advice (F2).
- The Wave 0 and step 0 command lists are replaced by the one `preflight.sh` call; Waves 1 to 4 reference `refs/promote.md` for the wait and `refs/fix.md` for the fix agent.
- The file is shorter than before; it restates no script verb by verb.

## Task 8: Update the refs and `templates/result.md` for waits, fix agents, Medium issues and GO

Depends on: Task 7

Edit these skill files (each read in full first):
- `<skill>/refs/promote.md`: add one section "Waiting for a pull request" with the one wait, run in the background, used by the promotion and by every fix pull request. It loops on `~/.claude/skills/sc-closeout-protocol/scripts/branch-landed.sh <n>` (project `.claude/skills/...` copy second; no new script) and sleeps between reads. On `OPEN` it also reads `gh pr view <n> --repo <R> --json reviewDecision`. It ends, with one line saying what it watched and how it ended, on `MERGED` (exit 0) or `APPROVED`: the session then runs `promote.sh run` or `promote.sh merge` again, which makes its own pinned merge; the wait itself merges and approves nothing and writes no file. It ends the stage with one line naming the pull request on `CLOSED`, `NONE`, and `UNKNOWN` with reason `usage`, `no_origin`, `foreign_repo` or `no_jq`; other `UNKNOWN` reasons are read again. Every `gh` call names the repository. Replace the reaction rows `checks_not_green` and `pr_head_moved` text that asks the owner to run again: `checks_pending` reruns the same command (a slow CI, safe to rerun), `checks_not_green` stops, and the approval and `checks_pending` rows no longer say "run the same command again" to a person; `checks_not_green` and `pr_head_moved` keep it, because a person repairs the cause first (F2).
- `<skill>/refs/fix.md`: after the fix agent is created, the session finds its pull request into the staging branch by the branch name the worktree create call printed (`gh pr list --repo <R> --head <branch> --base <staging>`), reading again until it exists, then waits for it as `refs/promote.md` says. When the agent's Orca state is idle or done (`orca agent list --json`, the agent of that worktree) and no pull request exists, the wait ends with one line naming the agent and that fix round counts as failed.
- `<skill>/refs/run.md`: replace the section "Medium findings: one follow-up question" with "Medium findings are issues": each Medium finding gets its own `/sc:issue --create` issue without asking (two findings with one cause are one issue), filed on the PASS build; their URLs go to `post --follow-up`. In "The fix loop and its cap" the merge is the wait of `refs/promote.md`, a failed fix round (no pull request, or a pull request closed unmerged) uses one of the two rounds, and after the second failed round the run stops for the owner with the open Blocking findings and `DECISION NEEDED:`. In "The record and the check" remove the go or no-go ask: on `VERDICT PASS` the session runs `record.sh post --decision GO` and `record.sh check`; the waiver and `ESCALATE` rows keep the owner's words. Remove the `QUESTION follow_up` and the go question from the rows that mention them.
- `<skill>/refs/result.md`: the `next` row says `the release stage is next` (words, no command) after a `RECORD ok` line and `none` otherwise; `owner_decision` stays. `<skill>/refs/record.md`: only where it describes the follow-up question, the `QUESTION` line or the owner asking for go or no-go.
- `<skill>/templates/result.md`: the first-line comment names the same words for `next` instead of `/sc:release X.Y.Z`.

Acceptance criteria:
- `refs/promote.md` holds the one wait section with the endings listed above and no line that asks a person to run the session again for the approval wait or a slow CI (the stop rows `checks_not_green` and `pr_head_moved` keep their rerun advice) (F2); `refs/fix.md` and `refs/run.md` point at it instead of copying it.
- None of `<skill>/refs/*.md` or `<skill>/templates/result.md` holds `QUESTION follow_up`, `ask the owner once whether to open one issue`, `go or no-go` as a question, or `/sc:release X.Y.Z`.
- The wait block is under 30 lines and names `branch-landed.sh`, `reviewDecision` and the repository on every `gh` call.

## Task 9: Update the command file and its test

Depends on: Task 7

Edit `src/superclaude/commands/release-testing.md`: remove `--team` from the `argument-hint` (line 9), the usage block, the options table, the STOP rules (the `--team` clause), the example that uses `--team` and every sentence about the assignment question, the go or no-go question and the follow-up question (the intro paragraph, the Records bullet, the paragraph after it, `## Outputs` and `Will`); say that the command asks nothing before it files, waits for pull requests itself, files Medium findings as issues and posts GO on a PASS verdict, and that `next` after a passing record check says in words that the release stage is next. In `tests/commands/test_release_testing_command.py` delete the tests of `--team` and of the removed questions and keep the tests of the usage and STOP behaviour that still hold.

Acceptance criteria:
- The command file holds no `--team`, `assign` or `go or no-go` question text; the three remaining options (`--commit`, `--coder-repo`, `--coder-workflow`) are unchanged.
- `uv run pytest tests/commands/test_release_testing_command.py -q` passes.
- Start state: none, launch path unchanged: src/superclaude/commands/release-testing.md:9

## Phase 5: Routing rows, user docs and changelog

## Task 10: Update the two routing rows and the doc lines that name `--team` or the questions

Edit `src/superclaude/core/HOW-WE-WORK.md` lines 239 and 308 only (the two release testing rows; lines 237 and 310 are `/sc:release` rows and stay): drop `--team` and "who each issue is assigned to" and "the owner's go or no-go", and say that it asks nothing before filing, waits for pull requests, files Medium findings as issues and posts GO on a PASS verdict. Copy the file byte for byte to `plugins/superclaude/skills/sc-recommend/refs/HOW-WE-WORK.md`. Edit `docs/user-guide/commands.md` (the `release-testing` section, lines 819 to 856), `docs/user-guide/flags.md` (line 286), `docs/testing/release/G01-routing-help.md` (lines 186 and 188: the usage block names `/sc:release-testing [--commit <sha>] [--coder-repo <owner/repo>] [--coder-workflow <file>]` and the question about assignees is no longer a failure sign) and `docs/testing/release/rehearsal.md` (line 168, the assignee question). Fix the tests that pin the old row text: `tests/core/test_how_we_work_routing_table.py`, `tests/recommend/test_routing_refresh.py` and `tests/skills/test_release_testing_step_files.py` only where they quote the removed words.

Acceptance criteria:
- The two files `src/superclaude/core/HOW-WE-WORK.md` and `plugins/superclaude/skills/sc-recommend/refs/HOW-WE-WORK.md` are byte identical (`cmp` prints nothing), and only lines 239 and 308 differ from `origin/integration` in the first.
- `uv run pytest tests/core tests/recommend tests/skills/test_release_testing_step_files.py -q` passes.
- The doc lines named above no longer mention `--team` or the assignee question.

## Task 11: Delete the protocol tests of the removed prose and add the changelog entries

Depends on: Task 7, Task 8, Task 9, Task 10

In `tests/skills/test_release_testing_protocol.py` delete the tests that pin removed prose (the assignee question, `--team`, the follow-up question, the go or no-go ask, the `ASSIGNEES` and `TEAM` reactions, the old Wave 0 command list) and fix the ones that stay so they follow the new `SKILL.md`; add no test that pins wording. In `tests/skills/test_worker_contract.py` fix the classification rows of the git and gh write-verb lines of the skill files: remove the rows of deleted lines and add rows for the new lines of `preflight.sh`, `prep_at` in `common.sh`, and the wait and fix blocks in `refs/promote.md` and `refs/fix.md` (F1). In `docs/testing/release/a6-baseline.md` replace the `path:line` list of unscoped `gh` lines with the new lines copied from the failure message of `tests/skills/test_release_testing_baselines.py` (F1). In `CHANGELOG.md` under `## [Unreleased]` add headings, each starting with a label: `### Changed: release testing runs without stops (issue 1471)` (preflight script, issues filed unassigned, waits for pull requests, Medium findings filed as issues, GO posted on PASS, the one wait for the owner left is the escalation) and `### Removed: the assignee question, --team and file-tests.sh propose of release testing (issue 1471)`. Then run the whole affected set once: `uv run pytest tests/skills/test_release_testing_*.py tests/skills/test_worker_contract.py tests/skills/test_release_testing_baselines.py tests/commands tests/core tests/recommend -q`, `make lint`, `make sync-dev` and `make verify-sync`, and count the lines added and removed (code and tests apart) with `git diff --stat origin/integration` for the pull request body.

Acceptance criteria:
- `uv run pytest tests/skills/test_release_testing_*.py tests/skills/test_worker_contract.py tests/skills/test_release_testing_baselines.py tests/commands tests/core tests/recommend -q` passes; `make lint` and `make verify-sync` pass.
- Both new `CHANGELOG.md` headings start with `Changed:` or `Removed:`; they hold no em or en dash.
- The total line count of the `tests/skills/test_release_testing_*.py` files is lower than the 17,291 lines (with the command test) measured before this change.
