---
schema: workflow-plan/1.2
source: ./source.md
strategy: systematic
depth: standard
slug: TASK-WF-buildTheScReleas-20261212-154750
version: "1"
priority: Medium
created_date: "2026-12-12"
---

# Build the /sc:release skill, command, script, tests and release page edits (issue 1269)

Source: ./source.md
Goal: The `/sc:release` skill, command, script `release.sh` with its five subcommands, templates and tests exist and pass on a branch cut from current `origin/integration`, the release procedure page and its pinning test match the new flow, the shared registration files list the command, and the pull request split is written down and held: no pull request is opened and nothing is merged.

## Constraints

- Design of record: `.dev/designs/20261210-release/design.md` (summary `.dev/designs/20261210-release/summary.md`, requirements `.dev/brainstorms/20261210-release/merged-requirements.md`). Where this plan and the design differ on a count, the design wins; line numbers in the design have drifted, so every task re-reads its target at build time.
- Issue acceptance criteria are `REQ-1269001` to `REQ-1269006`, quoted in `.dev/issues/1269/issue-summary.md`; the tasks below say which task delivers which one in their acceptance criteria.
- Open no pull request, push nothing, merge nothing. The owner will say when the record script is on integration; the last task writes the held pull request split and stops. Never stage anything under `.claude/` (sync output); `.dev/issues/` is never staged.
- Record script: `record.sh` of issue 1267 (branch `clayphi/issue-1267`, in the sibling worktree `release-testing-skill`) is written but not merged. Its contract is `record.sh check --staging <role value> --repo <R> --head <40-hex>`, printing `RECORD ok commit=<sha> version=X.Y.Z parent=<n>` with exit 0, or `RECORD refuse why=<none|head_moved|not_go|unreadable>` with exit 1; a missing script, any other exit and output with no `RECORD ok` line are refusals. Build against that contract with a fixture stub. Every task that touches `record.sh` says `Touches record.sh: yes`; those are Tasks 2, 4, 6, 7, 10 and 18, and each is rerun against the real script before any pull request (Task 18 records how).
- The `staging` branch is not on origin yet: tests build a temporary git repository with three fixture branches and a fixture roles file, never the real remote.
- Installed text (skill, command, templates) never names a `src/superclaude/` path; a cross-skill script is named by its installed path first and its project copy second.
- Pull request split, built here but opened later: A is the page, its test, `CLAUDE.md`, `CONTRIBUTING.md` and `changelog_maintenance.md` (Tasks 15 to 17); B is the command, skill, script, templates, tests and registration (Tasks 2 to 14); C is owner settings (not built here); D is `/sc:release-prep`, built by issue 1321 on branch `clayphi/issue-1321`, and must land before A. Tasks 15 and 16 name `/sc:release-prep` and `scripts/release_prep.py`, which D builds.
- Python runs through UV only: `uv run pytest <path>`, never `python -m` or `pip`.
- `/sc:release-prep` (PR D), piece 2 and piece 4 edit the same shared files as Tasks 12 to 14; the last pull request to land keeps every addition, so edits here add a name and never replace a neighbour's.

## Phase 1: A build branch that has the current base

## Task 1: Create the build branch from origin/integration and restore the design folders

The branch `clayphi/release-skill` is 117 commits behind `origin/integration` and lacks `.github/branch-roles.conf` and the `--frozen-head` option the design depends on. Run `git fetch origin`, create the branch `clayphi/issue-1269` from `origin/integration` in this worktree, then restore the design and brainstorm folders from the old branch with `git checkout clayphi/release-skill -- .dev/designs/20261210-release .dev/brainstorms/20261210-release`. Leave `.dev/issues/1269/` and this package untracked by the branch switch; commit and push nothing.

Acceptance criteria:
- `git branch --show-current` prints `clayphi/issue-1269` and `git merge-base --is-ancestor origin/integration HEAD` exits 0.
- `.github/branch-roles.conf` exists and `src/superclaude/commands/pr-submit.md` contains `--frozen-head`.
- `.dev/designs/20261210-release/design.md` and `.dev/brainstorms/20261210-release/merged-requirements.md` exist in the working tree, and `.dev/issues/1269/` is still untracked and unstaged.
- Nothing is committed or pushed and nothing under `.claude/` is staged.

## Phase 2: The release script and its stub tests

## Task 2: Create release.sh with its shared helpers, the ORIGIN stop and the test harness

Depends on: Task 1

Create `src/superclaude/skills/sc-release-protocol/scripts/release.sh` as bash with `set -u -o pipefail`. It takes `release.sh <state|open|before|merge|tag> <version> [--go <sha8>] [--title "<text>"] [--kind release|back]`, prints one line per check as `CHECK <name> pass|fail|stop key=value`, exits 1 on a stop or fail, prints `CHECK already_final pass` and exits 0 when an act is already done, and writes no file in the checkout. Add the shared helpers: `roles` (reads development, staging and release with `git config -f .github/branch-roles.conf --get roles.<role>`, and stops saying what to add when the file is missing, never guessing), `origin_ok` (stop `ORIGIN` unless the fetch and push URLs of the typed remote `origin` name `IronbellyOrg/IronClaude` by a boundary-anchored test and no remote names `SuperClaude-Org`; it runs first in every subcommand), and a `record` function that finds `scripts/record.sh` of the `sc-release-testing-protocol` skill in its installed copy under the home `.claude` folder first and the project copy second and runs `record.sh check --staging <staging> --repo IronbellyOrg/IronClaude --head <sha>` from the repo root. Every `gh` call names `--repo IronbellyOrg/IronClaude` or is `gh api repos/IronbellyOrg/IronClaude`. Create `tests/skills/test_release_protocol.py` with the harness, modelled on the `Scratch` class of `tests/skills/test_closeout_protocol.py`: a temporary bare remote plus clone with real git and three fixture branches, a fixture roles file, a `gh` stub on `PATH` that logs every call and answers from per-test JSON, a `git` wrapper that records write calls, and a `HOME` pointed at a temporary folder holding fixture stubs of `record.sh` and `poll-ci-checks.sh`.

Touches record.sh: yes. The helper calls it and the harness writes a stub that follows the contract in Constraints; rerun against the real script before any pull request.

Acceptance criteria:
- A test with a second remote pointing at the upstream parent makes any subcommand print `CHECK origin stop` and exit 1; a test with the correct fork remote passes `ORIGIN`.
- A test with no roles file prints a stop that names the file to add; a test with a bad version or subcommand prints the usage only.
- The record helper treats a missing `record.sh`, an exit other than 0 and output without a `RECORD ok` line as refusals (three tests), and reads only `commit`, `version` and `parent` from a good line.
- `release.sh` contains no `gh` call without the fork repository name except `gh auth status`, and no `--admin`, `--squash`, `--rebase`, `--auto`, `--delete-branch` or `--force`.

## Task 3: Add the shape check and the state subcommand

Depends on: Task 2

In `release.sh` add the helper `shape <M> <C>`: `M` has exactly two parents, `M^2` equals `C`, `M^1` is an ancestor of `C` (`git merge-base --is-ancestor`), the trees of `M` and `C` are equal, and `M` is reachable from the release tip; a failure is stop `MERGE_SHAPE`. Add the `state <version>` subcommand: it reads the remote tag `vX.Y.Z` and its peeled commit, the open pull request from the staging branch into the release branch, and the newest merged pull request from staging into release whose merge commit holds `version = "<version>"` in `pyproject.toml` and whose head equals the current staging tip (a fresh `git ls-remote`), and prints the first word that fits in the order `DONE`, `TAGGED`, `PR_OPEN`, `MERGED`, `NO_PR`. A merged pull request whose shape fails prints `MERGED` with `CHECK shape stop` and exits 1. Extend `tests/skills/test_release_protocol.py` with the shape and state tests.

Acceptance criteria:
- `uv run pytest tests/skills/test_release_protocol.py -k shape` passes with cases for a good two-parent merge, a one-parent squash, a rebase, a different tree, a first parent that is not an ancestor, and a merge not reachable from the release tip; the squash and rebase cases print `CHECK shape stop` (issue criterion REQ-1269002).
- One test per state word asserts the word and the first command the script ran, and a rerun after each simulated step moves `MERGED` to `TAGGED` to `DONE` (issue criterion REQ-1269004).
- A test with six earlier untagged merged pull requests at version 6.1.0 and the argument 6.2.0 prints `NO_PR`; a test where staging moved after a merge prints `NO_PR`; a crash between merge and tag prints `MERGED`.
- `state` runs `ORIGIN` first and never writes.

## Task 4: Add the before subcommand with the RECORD, NOT_ANCESTOR and PREP checks

Depends on: Task 3

In `release.sh` add `before <version> [--go <sha8>]`, which runs only in `NO_PR` or `PR_OPEN` and makes only reads. Checks in order: `ORIGIN`; `RECORD` (`record.sh check` OK, its `version` equals the argument, `--go` of 8 to 40 hex characters is a prefix of its `commit`; `--head` is the pull request's `headRefOid` when one exists, else a fresh staging tip; reasons are `none`, `head_moved`, `not_go`, `unreadable`, `missing_script`, `version_differs`, `go_mismatch`); `NOT_ANCESTOR` (the fresh release tip is an ancestor of the record commit); `PREP` (the tag `vX.Y.Z` is absent on the remote by exact ref; `## [Unreleased]` in `CHANGELOG.md` at the commit holds no entries; `SOURCE_TAGS` in `src/superclaude/cli/install_retired_data.py` at the commit names the newest remote `v*` tag; `docs/releases/vX.Y.Z.md` at the commit exists and holds none of `X.Y.Z`, `YYYY-MM-DD` or a bracketed capital phrase, with the reasons `notes_missing` and `notes_template_left`; the stop text names `/sc:release-prep X.Y.Z`). Print the number of open pull requests into staging as an information line that never stops. Extend `tests/skills/test_release_protocol.py`.

Touches record.sh: yes. The RECORD check calls it; tests use the fixture stub and must be rerun with the real script.

Acceptance criteria:
- Stub tests show `RECORD` stops for a no-go record, a candidate opened by another login (`why=none`), a go sha8 for another commit, a missing script and a version mismatch, with no write call in each (issue criterion REQ-1269003, first half).
- A test where the release branch gains a commit prints `NOT_ANCESTOR`.
- One stub test per `PREP` leg: tag present, `[Unreleased]` with entries, `SOURCE_TAGS` missing the newest tag, notes file missing (`notes_missing`), and one test per placeholder token in the notes file (`notes_template_left`); the message of each names `/sc:release-prep X.Y.Z` (issue criterion REQ-1269005); a leftover tag `v1.4.10` with the argument `1.4.1` does not fire the tag leg.
- A test that runs `state` and `before` with the write-recording stubs asserts no `gh pr merge`, `gh pr create`, `gh issue`, `git tag`, `git push` or `git worktree add` call was made, which is what `/sc:release X.Y.Z --check` runs (issue criterion REQ-1269001).

## Task 5: Add the open subcommand that prepares the pr-submit checkout

Depends on: Task 4

In `release.sh` add `open <version> --kind release|back`. `--kind release` (head staging, base release) needs state `NO_PR` or `PR_OPEN`; `--kind back` (head release, base development) needs `TAGGED`; any other state prints `CHECK open fail why=wrong_state`. It runs `git fetch origin` and `git worktree prune`, and when an open pull request for the pair exists prints `CHECK open pass pr=<n>`, removes its own temporary checkout with `git worktree remove` and exits 0. With no pull request it prints `CHECK open fail why=frozen_head_missing` unless `--frozen-head` appears in the installed `pr-submit.md` command or the project copy; otherwise it creates the checkout at `${TMPDIR:-/tmp}/ironclaude-release-<kind>-<version>` (reused when it already holds the head branch, else `git worktree add -B <head> <folder> origin/<head>`; `why=branch_checked_out_elsewhere` and `why=checkout_failed` are the two failures) and prints `NEXT open_pr` with the two commands `cd <folder>` and `/sc:pr-submit --monitor 3 --frozen-head --head <head> --base <base> --title "<title>" --body "<two-line body>" --timeout 1800 --output-dir <folder>-log`, then exits 1. Extend `tests/skills/test_release_protocol.py`.

Acceptance criteria:
- A test with no pull request asserts the `NEXT open_pr` line holds `--monitor 3 --frozen-head` and the right `--head` and `--base` for both kinds; a test with an open pull request asserts `open pass pr=<n>` and that the temporary checkout was removed.
- One test per failure token (`wrong_state`, `frozen_head_missing`, `branch_checked_out_elsewhere`, `checkout_failed`) prints it in its case.
- The only writes `open` makes are its own `git worktree add` and `git worktree remove` under `${TMPDIR:-/tmp}`; a test asserts no `gh pr create` call.

## Task 6: Add the merge subcommand with the pinned merge command

Depends on: Task 5

In `release.sh` add `merge <version> --go <sha8>` for an approved pull request, and the shared `checks` helper. Order: `ORIGIN`; `state` must be `PR_OPEN` (in `MERGED`, `TAGGED` or `DONE` run `shape`, print `already_final`, stop); `git fetch` and `find_pr` (exactly one open, non-draft, same-repository pull request from staging into release whose head is the record commit, else `PR_SELECT`); `record.sh check --head <headRefOid>` with the version and `--go` rules of Task 4; a fresh release tip that is an ancestor of the record commit (`NOT_ANCESTOR`); `REVIEW` unless `reviewDecision` is `APPROVED`; `CHECKS`; then the one allowed command `gh pr merge <n> --repo IronbellyOrg/IronClaude --merge --match-head-commit <record commit>`; then `shape`. `checks` runs the installed `sc-pr-submit-protocol/scripts/poll-ci-checks.sh --pr <n> --repo IronbellyOrg/IronClaude` (project copy second) and stops when it is missing (`missing_script`), exits non-zero (`poll_failed`), lists no checks (`none_listed`), reports `polling` (`pending`), reports `findings` (`failed`) or a `head_sha` other than the expected head (`head_differs`); a skipped check counts as passed. A refused merge is never retried. Extend `tests/skills/test_release_protocol.py`.

Touches record.sh: yes. The merge gate calls the record check for the exact head.

Acceptance criteria:
- Stub tests cover every `CHECKS` token with a stub `poll-ci-checks.sh` line and show no `gh pr merge` call in each (issue criterion REQ-1269003, second half).
- A stub with `REVIEW_REQUIRED` prints stop `REVIEW`; two open pull requests, a draft and a head that is not the record commit print `PR_SELECT`.
- The merge call in the log equals the one pinned command exactly, with the record commit as the pin; a test asserts it is the only `gh pr merge` form in `release.sh`.
- A rerun after a successful merge prints `already_final` and makes no second merge call.

## Task 7: Add the tag subcommand with create, compare, push and prove

Depends on: Task 6

In `release.sh` add `tag <version> --go <sha8> --title "<short description>"`. Order: `ORIGIN`; `state` is `MERGED` or `TAGGED`; find the merge commit `M` two ways, by a first-parent walk of the release branch (capped at 200 commits, stated in a `shortcut:` comment) for the commit whose second parent starts with `--go`, and by `mergeCommit.oid` of the merged pull request; the two must agree (`MERGE_SHAPE`); `shape`; `record.sh check --head <M^2>` with the same version (`RECORD`, which also gives `parent=<n>`); `CHECKS` on the merged pull request; read the remote tag by exact ref (peels to `M` prints `already_final`, elsewhere is `MERGE_SHAPE`, a local tag with another peel stops and tells the owner); then `git tag -a vX.Y.Z <M> -m "Release vX.Y.Z - <title> (parent issue #<n>)"`, compare `git rev-parse vX.Y.Z^{commit}` with `M`, `git push origin vX.Y.Z`, and prove the remote with `git ls-remote origin 'refs/tags/vX.Y.Z^{}'` and `git cat-file -t vX.Y.Z` printing `tag`. The script never deletes or moves a tag. Extend `tests/skills/test_release_protocol.py`.

Touches record.sh: yes. The tag step repeats the record check for the commit that was actually merged.

Acceptance criteria:
- A stub release pull request merged by someone else as a two-parent merge of the record commit makes `state` print `MERGED` and `tag` create the tag; the same pull request merged as a squash, with another head, or with a red or empty check list stops with `MERGE_SHAPE`, `RECORD` or `CHECKS` and the log shows no `git tag` call (issue criteria REQ-1269002, REQ-1269003 and REQ-1269004).
- The create, compare, push, prove order is asserted from the call log, and a rerun after a crash at each step prints `already_final` or resumes without a second tag.
- A local tag with another peel stops and the script makes no delete or move call.

## Task 8: Pin the script with a banned-flag scan and a stop-code coverage test

Depends on: Task 7

Extend `tests/skills/test_release_protocol.py` with `test_every_stop_code_has_a_seeded_case`, which compares the eight codes (`ORIGIN`, `RECORD`, `NOT_ANCESTOR`, `PREP`, `REVIEW`, `CHECKS`, `PR_SELECT`, `MERGE_SHAPE`) with the codes used in `release.sh` and in the stub tests, and a raw-line scan that reads every non-comment line of `release.sh` for `--admin`, `--auto`, `--squash`, `--rebase`, `--delete-branch`, `--force`, `--delete`, `tag -d`, `tag -f` and `gh pr create`, and asserts only the two writer functions hold a push or merge command. Fix any script line the scan flags.

Acceptance criteria:
- The stop-code test fails when a code is removed from the stub tests and passes with all eight present.
- The raw-line scan passes on `release.sh` and fails on a copy with `--squash` added (tripwire only, noted in the test comment).
- `uv run pytest tests/skills/test_release_protocol.py` passes in full.

## Phase 3: The result template, skill text and command

## Task 9: Create the result template and its key-set test

Depends on: Task 1

Create `src/superclaude/skills/sc-release-protocol/templates/result.md` from the shape of `src/superclaude/skills/sc-closeout-protocol/templates/result.md`: one stub comment line, then one fenced yaml block printed last, every key stays and none is added. Keys: `status` (complete, partial, stopped or checked), `stop`, `version`, `record` (parent, commit), `staging_tip`, `release_pr` (number, head), `last_good_pin`, `merge_commit` with its two parents, `shape`, `tag` (name, kind, peel), `release_url`, `merge_back` (pr, state), `coder` (the fixed sentence "Coder: the bump for this release pins <merge-sha> (tag vX.Y.Z); this skill reports it and does not touch or judge the Coder bump PR."), and `next` as the last key. Add the key-set test to `tests/skills/test_release_protocol.py`.

Acceptance criteria:
- The template has exactly the keys above, with `next` last and the value form `/sc:post-release vX.Y.Z` (issue criterion REQ-1269006, first half).
- The key-set test fails if a key is added or removed by hand.
- The template names no `src/superclaude/` path.

## Task 10: Write SKILL.md with the waves, the go sentence and the stop table

Depends on: Task 8

Create `src/superclaude/skills/sc-release-protocol/SKILL.md`, at most 125 lines, with the frontmatter name `sc:release-protocol`. It carries: wave 0 intake (`gh auth status`, the three roles, `origin` is the fork), waves 1 to 6 of the design, section 2; the go prompt and the pinned reply `go release X.Y.Z at <sha8>` ending with a line starting `DECISION NEEDED:`, shown with the record commit, the parent issue URL, the review state, the check state, the pr-submit result and the open pull request count; the `REVIEW` hand-off message (pull request number and URL, head sha8, check state, parent issue URL, "merge it yourself in GitHub with the Merge commit button, then run `/sc:release X.Y.Z` again"); the eight stop codes with their reasons; the typed wave 6 lines (read the parent first, post the evidence block ending with `<!-- sc:release evidence vX.Y.Z -->` only when that marker is absent, list open row issues with `gh api repos/IronbellyOrg/IronClaude/issues/<parent>/sub_issues --paginate`, close them with `--reason "not planned"` and a comment naming the tag, then close the parent with the tag link); `gh release view` before `gh release create --verify-tag`; the merge-back typed lines; the Will Not list (never approves, never types `--admin`, never pops up the question tool, never runs post-release); never-as-worker and no `--unattended`. It names `record.sh` and `poll-ci-checks.sh` by installed path and project path and names no `src/superclaude/` path. Add the structure tests to `tests/skills/test_release_protocol.py`.

Touches record.sh: yes. The skill text names it by both paths and shows the commit and parent it prints.

Acceptance criteria:
- The skill folder holds exactly three files (`SKILL.md`, `scripts/release.sh`, `templates/result.md`) and `SKILL.md` is at most 127 lines (the target is 125), each asserted by a test.
- A test pins the go sentence and the `DECISION NEEDED:` line, a test asserts the stop table names exactly the eight codes, and a test asserts both cross-skill scripts appear with an installed path and a project path.
- The scan asserts `SKILL.md` has none of `git add`, `git commit`, `git push`, `git tag`, `--admin`, `--squash`, `--rebase`, `--auto`, `--delete-branch`, `make test`, `uv build`, `update.sh` or a `src/superclaude/` path; the one typed merge-back `gh pr merge --merge --match-head-commit` line is allowed and is classified in Task 12.
- The result block printed at the end ends with `next: /sc:post-release vX.Y.Z` and a test confirms the skill text says so (issue criterion REQ-1269006, first half).

## Task 11: Write the release command and its test

Depends on: Task 10

Create `src/superclaude/commands/release.md`, at most 98 lines, modelled on `src/superclaude/commands/closeout.md` (read it at build time for the frontmatter, options table, STOP-rules-before-activation shape and the line `Skill sc:closeout-protocol`). Usage is `/sc:release <X.Y.Z> [--check]` with the version as `X.Y.Z` and no `v`; a bad value prints the usage only, before the skill starts, with no result block; `--check` runs `state` and `before` and prints the block with `status: checked`. It lists no `--record`, `--unattended`, `--repo`, `--no-tag`, `--dry-run` or `--yes`, has no unattended section, states never-as-worker, carries the `DECISION NEEDED:` line, and ends its Activation section with `Skill sc:release-protocol`. Create `tests/commands/test_release_command.py` modelled on `tests/commands/test_closeout_command.py`.

Acceptance criteria:
- `uv run pytest tests/commands/test_release_command.py` passes: frontmatter fields, options table with exactly the version and `--check`, no forbidden option, STOP rules before Activation, at most 100 lines (the target is 98), activation names the skill, `DECISION NEEDED:` present, no unattended section.
- The command names no `src/superclaude/` path and no write verb.

## Phase 4: Registration in the shared files

## Task 12: Add /sc:release to the never-as-worker list and the write-verb audit

Depends on: Task 11

Re-read each target on the current branch, then add `/sc:release` where `/sc:closeout` is listed: the never-as-worker list at `src/superclaude/core/WORKER-CONTRACT.md:24`, its mirror in `docs/developer-guide/SuperClaude-Developer-Guide-Commands-Skills-Agents.md` (line 991 on integration), and in `tests/skills/test_worker_contract.py` the pinned sentence (lines 86 to 90 on integration), the `NEVER_AS_WORKER` tuple (from line 978), and the list assertion near line 1279. Then add the write-verb audit rows (the pattern `WRITE_VERB_RE` near line 2833 matches `git add|commit|push|merge|worktree add|remove` and `gh pr|api`, and a stale row fails) for every matching line of `SKILL.md`, `release.sh` and the command, each classified `read-only` or `never-worker` with a reason that names the never-as-worker list. Keep any neighbouring addition already in these lists.

Acceptance criteria:
- `uv run pytest tests/skills/test_worker_contract.py` passes with `/sc:release` in all four places and no stale or missing audit row (expect 12 to 28 rows).
- The `WORKER-CONTRACT.md` list and the mirror line name the same commands in the same order as the test tuple.
- No row classifies a write line as `wc9-allowed`.

## Task 13: Add /sc:release to the routing guide, its plugin copy and the two routing tests

Depends on: Task 12

Edit `src/superclaude/core/HOW-WE-WORK.md`: add one row for `/sc:release` in the "Other commands" table (near the closeout row, line 297 on integration) saying it is not `/sc:release-split` (a planning-only command), and add the one order sentence in the lifecycle text (`/sc:release-prep`, `/sc:release-testing`, `/sc:release`, `/sc:post-release`). Copy the file byte for byte to `plugins/superclaude/skills/sc-recommend/refs/HOW-WE-WORK.md`. Add `sc:release` to `_OTHER_COMMANDS` in `tests/core/test_how_we_work_routing_table.py` (line 27) and `release` to `_POST_REFRESH_ADDITIONS` in `tests/recommend/test_routing_refresh.py` (line 37).

Acceptance criteria:
- `sha256sum` of the source and the plugin copy are equal.
- `uv run pytest tests/core/test_how_we_work_routing_table.py tests/recommend/test_routing_refresh.py` passes.
- The new row says `/sc:release` is not `/sc:release-split`, and the order sentence names the four commands in order.

## Task 14: Add the user guide section, the changelog entry and sync the dev copies

Depends on: Task 13

In `docs/user-guide/commands.md` add a row to the command table (near the closeout row, line 107 on integration) and a section `/sc:release` modelled on the closeout section (lines 391 to 428), including the usage, the `--check` flag, the hand-merge hand-off and the result block. Add an entry under `## [Unreleased]` of `CHANGELOG.md` for the new command. Run `make sync-dev` and then `make verify-sync`; do not stage the resulting `.claude/` files.

Acceptance criteria:
- `make verify-sync` exits 0 and `git status` shows no staged path under `.claude/`.
- `docs/user-guide/commands.md` lists `/sc:release X.Y.Z [--check]` and the command count line (line 11) is updated if it counts commands.
- The changelog entry sits under `## [Unreleased]` and names `/sc:release`.

## Phase 5: The release procedure page and the docs that restate the model

## Task 15: Rewrite the release procedure page for the new flow

Depends on: Task 14

Edit `docs/developer-guide/release-procedure.md`, keeping exactly 9 H2 headings and the 8 contents anchors (only text after "Step N" changes). Replace the plain `gh pr create` release pull request line (79) and the line that forbids `/sc:pr-submit --monitor 3` for it (85), and the merge-back `gh pr create` line (176), with the two `/sc:pr-submit --monitor 3 --frozen-head --head <staging> --base <release>` and `--head <release> --base <development>` lines plus the sentence that a person first switches their own clone to the head branch; re-read the paragraph at line 184 for the same wording. Use role placeholders for branch names. Step 2 becomes "prepare the release in development": it begins "Run `/sc:release-prep X.Y.Z`, or follow the items by hand", keeps the by-hand lines, adds the two script lines (`uv run --no-project python scripts/release_prep.py propose X.Y.Z` and `... check X.Y.Z --base origin/<development>`) and the stage and commit lines the prep skill owns, and ends "Prep stops here: merge the PR, then run the next: line". Step 3 becomes the record call and `before`, with a "was" column naming the old gate number. Step 4 becomes the typed merge, tag and publish lines with the owner's hand merge as the normal path, the by-hand tag lines in the order create, compare, push (the message ends `(parent issue #<n>)`), and a six-row "if something goes wrong" table covering untagged, revert, new patch version and the Coder bump PR. Step 5 drops the "0 files" rule. Step 6 cuts the branch from the development role, cites "the WARN bullet of Wave 0" in place of "`SKILL.md` line 74", drops "human-run test guides" and says the command writes its report and manifest to `docs/testing/vX.Y.Z/`, and the sources row for `/sc:post-release` cites the command's own text. Remove the detached-checkout item, `make sync-dev`, the G5 to G8 rows and the post-merge gate wait.

Acceptance criteria:
- The page still has exactly 9 H2 headings and 8 contents anchors, and every contents link resolves.
- The page contains the two `--frozen-head` pull request lines and no `gh pr create` line, names `/sc:release-prep`, and contains the sentence "Prep stops here".
- The page names `/sc:release X.Y.Z` as the agent path while every by-hand line stays usable without the skill.
- The Step 6 text has none of "line 74" and "human-run test guides" (issue criterion REQ-1269006, second half).

## Task 16: Update the page's pinning test to match

Depends on: Task 15

Edit `tests/docs/test_release_procedure.py`: change the `_REQUIRED_COMMANDS` rows (from line 19) that name the old branches to role placeholders, replace the two plain `gh pr create` rows with the two `/sc:pr-submit --monitor 3 --frozen-head` rows, delete the rows for `git switch --detach <reviewed-head-sha>`, the `gh run list ... --commit <merge-sha>` check and the `.files | length` line, and add rows for the prep pull request merge command, `git show <merge-sha>:docs/releases/vX.Y.Z.md > <notes-file>`, the evidence `gh issue comment`, the `sub_issues` call and the two `gh issue close` lines, plus a row for each fenced prep line. Add `test_release_and_merge_back_are_opened_with_pr_submit`, `test_page_has_the_go_wrong_table` (Step 4 holds "untagged", "revert", "new patch version" and "bump PR"), a test that Steps 4 and 5 say the owner merges by hand when there is no approval and runs the skill again, and the pins for "Prep stops here", the `/sc:release-prep` name and the parity of the page's stage and commit lines with the prep skill's `SKILL.md` (that parity row waits for PR D, marked skip-until-present). Move `test_step2_warns_that_checks_may_not_be_registered_yet` to read Step 4, parameterize `test_merge_steps_read_the_review_state_before_the_merge` for the prep pull request, Step 4 and Step 5, turn `test_step2_has_its_own_commands` into the Step 3 ancestry test, and add `git switch --detach`, `./update.sh`, `uv build`, `human-run test guides` and `line 74` to `test_removed_text_is_gone`. Add a page-equals-script check that the page's merge and push lines appear in `release.sh`.

Acceptance criteria:
- `uv run pytest tests/docs/test_release_procedure.py` passes against the Task 15 page; the prep-skill parity row is skipped with a stated reason until PR D lands.
- The untouched tests (`test_verify_tag_on_the_release_line`, `test_every_gh_line_names_the_fork`, `test_banned_merge_options`, `test_contents_links_resolve`) still pass unedited.
- Reverting one required line on the page makes its row fail.

## Task 17: Update CLAUDE.md, CONTRIBUTING.md and the changelog rule file

Depends on: Task 16

In `CLAUDE.md` replace the release sentence at line 135 so it says development to staging to release, an agent runs the steps and a person decides, and add `release.sh open` to the worktree-exception paragraph at line 152 (it says "The four cases are"; piece 2's `promote.sh` is added by whichever pull request lands first). In `CONTRIBUTING.md` replace the sentence at line 74. In `src/superclaude/rules/core/changelog_maintenance.md` add one sentence under each of Step 4 (tagging) and Step 5 (GitHub release), lines 124 to 145: "In the IronClaude repository, run `/sc:release X.Y.Z` (or Steps 4 and 5 of `docs/developer-guide/release-procedure.md`) instead of tagging from this rule." Re-read `docs/developer-guide/documentation-index.md`, `docs/developer-guide/README.md` (line 58) and `docs/developer-guide/git-standards-protocols.md` (line 595) and edit one only if it restates the old integration-to-master model.

Acceptance criteria:
- `CLAUDE.md:135` no longer says a person merges, tags and merges back by hand, and the worktree-exception paragraph names `release.sh open`.
- `CONTRIBUTING.md` no longer says a maintainer promotes `integration` to `master` without naming staging.
- The rule file carries the IronClaude-only sentence under both steps and no other change; `grep -rn 'release-procedure' docs CLAUDE.md CONTRIBUTING.md` before and after shows no link that breaks.

## Phase 6: Hold the pull request split

## Task 18: Write the held pull request split and the real-record-script rerun note

Depends on: Task 17

Write `./artifacts/pr-split-hold.md` in this package. It lists, per pull request, its branch name, files and the task that built them: A (page, page test, `CLAUDE.md`, `CONTRIBUTING.md`, `changelog_maintenance.md`; needs PR D first), B (command, skill, script, templates, tests, registration), C (optional `fetch-tags: true` and the Coder monitor sentence; owner settings, not built here), D (`/sc:release-prep`, issue 1321, built elsewhere). It lists the steps to run when the owner says the record script is on integration: rebase the branch onto `origin/integration`, rerun `uv run pytest tests/skills/test_release_protocol.py tests/commands/test_release_command.py tests/docs/test_release_procedure.py tests/skills/test_worker_contract.py` with the real `record.sh` in place of the fixture stub (Tasks 2, 4, 6, 7 and 10), then open each pull request with `/sc:pr-submit --monitor 3`. It states that no pull request was opened, nothing was pushed and nothing was merged.

Touches record.sh: yes. The note names the stub-to-real swap for each task marked above.

Acceptance criteria:
- `./artifacts/pr-split-hold.md` exists and names A, B, C and D with files and the PR D before PR A order.
- The note lists Tasks 2, 4, 6, 7 and 10 as the tasks to rerun against the real `record.sh`.
- `git log origin/integration..HEAD` shows no pull request opened, `git ls-remote --heads origin clayphi/issue-1269` prints nothing, and no merge call was made.
