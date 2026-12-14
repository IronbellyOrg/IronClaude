# [FEATURE] /sc:release-prep: prepare a release in a fixed order with an early check (piece 5 of the release plan)

## Issue body

<!-- /sc:issue feature template (simple). Copy to <D>/issue-body.md and fill every placeholder in place. Keep every heading. Write "Not known yet" under a heading when the description and the codebase pass give nothing; never invent a fact. The exception is ## Priority, ## Fix approach and ## Test plan: fill them at every depth from the codebase pass, never write "Not known yet" there, and state any assumption in the section (rules in refs/create.md). Tag each fact from the codebase pass VERIFIED (you read the line or ran the command; name it), INFERRED (reasoned from verified facts) or UNVERIFIED (not checked; never build on it); never write that something was decided unless the user's description says so. -->

## Feature Summary

Add `/sc:release-prep [X.Y.Z] [--pr <n>]`, a thin command with a one-file skill (`sc-release-prep-protocol`) and one read-only script (`scripts/release_prep.py`), so the first phase of a release (choose the version, bump it, cut the changelog, write the notes, regenerate the retire data, open the prep pull request) is run in a fixed order with an early check, instead of by hand from a page. It stops at the owner's hand merge and prints `next: /sc:release-testing --commit <sha>`. The reader is asked to build it from the design linked below.

## Problem Statement

The release has four phases: prep, test (`/sc:release-testing`, #1267), release (`/sc:release`, #1269) and post-release (`/sc:post-release`, #1270). The last three are designed as commands. Prep is Step 1 and Step 2 items 1 to 6 of `docs/developer-guide/release-procedure.md`, done by hand, and "no skill owns it" (brief 05). A page step can be skipped, and the 6.1.0 prep pull request (PR 657) touched files the page does not list (VERIFIED: `docs/developer-guide/release-procedure.md:28-73`; `gh pr view 657 --repo IronbellyOrg/IronClaude --json state,files`). Today the retire-data generator checks its output for the tags the caller supplies, but does not require the newest release tag, and the page has no notes-placeholder check (VERIFIED: `scripts/gen_retired_install_data.py:193-231`; `docs/developer-guide/release-procedure.md:57-66`). The planned release gate would check newest-tag coverage only after a test round (INFERRED: the release design's `prep-facts.md`, "What the other pieces already check", lines 26 to 30). Release owner, and every agent that prepares a release, has this problem.

## User Story

As the release owner, I want one command that prepares a release in a fixed order and stops at my hand merge, so that a skipped page step cannot reach the test round.

## Proposed Solution

Design (pushed on the branch `clayphi/release-packaging`, commit e53994de3): https://github.com/IronbellyOrg/IronClaude/tree/clayphi/release-packaging/.dev/designs/20261211-release-packaging (files `design.md`, `summary.md`, and the independent review in `review/`); brainstorm: https://github.com/IronbellyOrg/IronClaude/tree/clayphi/release-packaging/.dev/brainstorms/20261211-release-packaging. The owner accepted assumed answers 1 to 15 of the design on 11 Dec. In short: the command prints usage for bad arguments and activates the skill; the skill runs five waves (intake, state, edit, pull request, after the merge). The script has two read-only subcommands, `propose` (where is prep: it reads the PR, then the tree, then the tags, and prints one word) and `check` (eight named legs, run on the working tree before the commit and on the merge commit after it). Every call ends with one line: `RELEASE_PREP <WORD> ... next: <text>`. The release page keeps the prep steps it already has and the skill runs them in order; the skill owns the gates and the two lines the page lacks (stage the five paths, commit), which the release design's page edit copies to the page with one parity test. The skill is never-as-worker, makes no worktree, never merges or pushes, and opens the prep PR only through `/sc:pr-submit --monitor 3` (not frozen).

## Acceptance Criteria

- [ ] `/sc:release-prep` with no version runs `propose` and prints facts and three candidate versions without writing a file (`uv run pytest tests/release_prep -k propose_readonly`).
- [ ] `propose X.Y.Z` finds a merged or open prep PR before it tests the working tree, so a prep branch that is behind development after the merge is not refused (`uv run pytest tests/release_prep -k order_of_reads`).
- [ ] Each of the fourteen refusal tokens (including `role_branch`, a run on the development, staging or release branch itself) and the eight `check` legs has a stub test, and every script call ends in the fixed last line (`uv run pytest tests/release_prep`).
- [ ] Release tags are read only from names matching `v<N>.<N>.<N>` and sorted by number: `v6.10.0` is above `v6.9.0` with `v3.9` and `archive/...` tags listed (`uv run pytest tests/release_prep -k tag_sort`).
- [ ] `check X.Y.Z --pr <n>` runs every leg against the merge commit and prints the sha only on a pass, and `next:` carries `--commit <sha>` (`uv run pytest tests/release_prep -k merged`).
- [ ] The script runs on Python 3.10 with no `tomllib`, writes no file, makes only `gh pr list` and `gh pr view` reads that carry `--repo`, and types no branch name (`uv run pytest tests/release_prep -k "py310 or readonly or no_branch_name"`).
- [ ] SKILL.md is at most 80 lines, is the only file of its folder, runs `check` before it stages and commits, and names the sentence "Prep stops here"; the command is at most 70 lines (`uv run pytest tests/skills/test_release_prep_protocol.py tests/commands/test_release_prep_command.py`).
- [ ] `/sc:release-prep` is on the never-as-worker list and registered (`uv run pytest tests/skills/test_worker_contract.py tests/core tests/recommend tests/commands -q`; `make sync-dev`, `make verify-sync`, `make lint-architecture` pass).

The release-prep test paths and selectors above are planned, not existing tests or recorded passes (UNVERIFIED until implemented; the codebase pass found no release-prep implementation or tests).

## Out of Scope

- Testing the candidate (#1267), tagging and publishing (#1269), docs and the install run (#1270).
- A mode `/sc:release X.Y.Z --prep` (judged and refused: design section 1), a pipeline command, and any nesting of release-testing in another skill.
- A script that writes the prep files (`apply`), a `state` subcommand, a heading rule for the version, and a drift scan of files that restate the version.
- The release page rewrite and its test rows (#1269, PR A), the release-testing refusal text and `next:` key (#1267), and `--frozen-head` (#1276). A mirror under `plugins/superclaude/commands/`. Do not edit any closed design file.

## Components Affected (from `/sc:analyze`)

- `src/superclaude/commands/release-prep.md`, `src/superclaude/skills/sc-release-prep-protocol/SKILL.md`, `tests/commands/test_release_prep_command.py` and `tests/skills/test_release_prep_protocol.py`: new (VERIFIED: pattern read in `src/superclaude/commands/closeout.md:39-41,84-90`, `src/superclaude/skills/sc-closeout-protocol/SKILL.md:56-71` and `tests/commands/test_closeout_command.py:91-140`).
- `scripts/release_prep.py` and `tests/release_prep/`: new (VERIFIED: precedents `scripts/staging_parity.py:683-716`, `scripts/merged_pr_log.py:29-31`, `tests/merged_pr_log/test_merged_pr_log.py:23-30`).
- `src/superclaude/core/WORKER-CONTRACT.md` line 24, `docs/developer-guide/SuperClaude-Developer-Guide-Commands-Skills-Agents.md` line 991, `tests/skills/test_worker_contract.py` (tuple lines 979 to 991, sentence lines 89 to 90, about 2 audit rows): edit (VERIFIED: those source lines were opened in this pass; the audit scans skill, command and agent files at lines 2815 to 2826 and requires exact classified lines at 2880 to 2886; about 2 new rows remains UNVERIFIED until the skill is written).
- `src/superclaude/core/HOW-WE-WORK.md` (Other commands table), its byte copy `plugins/superclaude/skills/sc-recommend/refs/HOW-WE-WORK.md`, `tests/core/test_how_we_work_routing_table.py` (`_OTHER_COMMANDS`), `tests/recommend/test_routing_refresh.py` (`_POST_REFRESH_ADDITIONS`): edit (VERIFIED: guide lines 288 to 309; routing test lines 27 to 38 and 283 to 299; refresh test lines 37 and 631 to 662; byte-copy check `tests/commands/test_routing_plugin_parity.py:29-38`).
- `docs/user-guide/commands.md`, `docs/user-guide/flags.md`, `CHANGELOG.md`: edit (VERIFIED: command count at `docs/user-guide/commands.md:11`, flag-table pattern at `docs/user-guide/flags.md:250-258`, unreleased section at `CHANGELOG.md:5-7`). In all 16 files, 6 new and 10 edited (INFERRED: design section 8 and the registration points above). Assumption: `tests/release_prep/` contains one new test file for this count; splitting tests or fixtures into more files increases the total.

## Related Issues/PRs

States re-checked with `gh issue view <N> --repo IronbellyOrg/IronClaude --json state` on 12 Dec 2026 (VERIFIED: all six OPEN); PR 657 re-checked with `gh pr view 657 --repo IronbellyOrg/IronClaude --json state,files` (VERIFIED: MERGED).

- IronbellyOrg/IronClaude#1267 (OPEN): `/sc:release-testing`; constrains this work (its `version_not_ready` refusal text names this command; its result block gains `next:`).
- IronbellyOrg/IronClaude#1268 (OPEN): the branch names file; context (the file is on the development branch; this script reads two roles from it).
- IronbellyOrg/IronClaude#1269 (OPEN): `/sc:release`; constrains this work (its page names this command, its `PREP` stop gains the notes leg; PR D lands before its page PR A).
- IronbellyOrg/IronClaude#1270 (OPEN): `/sc:post-release` update; context only (the tag handoff).
- IronbellyOrg/IronClaude#1276 (OPEN): pr-submit `--frozen-head`; context only (the page PR A waits for it; this work does not).
- IronbellyOrg/IronClaude#429 (OPEN): the original request for a release test gate; context only (it lives in #1267; prep adds an early check before that gate).
- PR 657 (MERGED): the 6.1.0 prep PR, context only (the example of what a prep PR touches).

## Priority

Medium: a planned feature with a manual workaround today (the page steps), per the Medium trigger of the Priority rule set.

## Fix approach

Status: proposed at filing; not an approved plan.

Repo: IronbellyOrg/IronClaude. Base branch: the development branch (today `integration`; read the role from `.github/branch-roles.conf`; VERIFIED: lines 5 to 8).

Allowed files: the 16 files of the Components Affected section (six new, ten edited, with the one-test-file assumption stated there); keep the diff under about 1,200 changed lines (an estimate; the script and its tests are most of it). Stop and ask first if a change would leave the allowed files, needs a GitHub write, or breaks a test that pins existing wording (the never-as-worker sentence at `tests/skills/test_worker_contract.py` lines 89 to 90 is one; VERIFIED: checked by `test_contract_states_rule` at lines 1417 to 1419).

Commands, in order: `/sc:brainstorm` and `/sc:design` are done (`.dev/brainstorms/20261211-release-packaging/`, `.dev/designs/20261211-release-packaging/`); then `/sc:workflow @.dev/designs/20261211-release-packaging/design.md`, then `/sc:implement` on its plan, then `/sc:pr-submit --monitor 3`.

Steps, in order:

- Step 1: write `scripts/release_prep.py` and `tests/release_prep/` first (the script is the part nothing else needs yet), with stub git and stub `gh`.
- Step 2: write the command and SKILL.md and their two test files (copy closeout's pins that apply).
- Step 3: register: the never-as-worker sentence, tuple, developer-guide mirror and audit rows; the Other-commands row, its byte copy, `_OTHER_COMMANDS` and `_POST_REFRESH_ADDITIONS`; `commands.md`, `flags.md`, `CHANGELOG.md`; then `make sync-dev` and `make verify-sync`.
- Step 4: open the PR with `/sc:pr-submit --monitor 3` (the body needs a "## Generator-Constraint Considered" section if the check script counts as a gate file; VERIFIED: the current workflow selects only `**/gates.py`, `**/structural_checkers.py` and `**/*_validator.py`, so none of the 16 allowed files triggers it, per `.github/workflows/contract3-generator-constraint-lint.yml:22-29`; reconsider if scope changes).

Drawback: 6 new and 10 edited files for a phase a person can do by hand, and the shared files conflict with the PRs of #1267 and #1269. Rollback: delete the command, skill, script and tests and revert the registration edits; the release page still works by hand.

## Test plan

- Tests to add or change: `tests/release_prep/` (one test per refusal token and per `check` leg; `order_of_reads` fails if the tree is tested before the PR; `tag_sort` fails on a plain sort), `tests/commands/test_release_prep_command.py`, `tests/skills/test_release_prep_protocol.py` (`check` before commit), the worker-contract tuple, sentence and audit rows, `_OTHER_COMMANDS`, `_POST_REFRESH_ADDITIONS`. The planned skill test `test_check_runs_before_commit` must fail when the early check is missing or comes after staging and committing (INFERRED: proposed in design section 9, line 185; not an existing test).
- Regression gate:
  - [ ] `uv run pytest tests/release_prep tests/commands tests/skills tests/core tests/recommend -q` passes.
  - [ ] `make test` passes the full suite.
  - [ ] `make lint` and `make lint-architecture` pass.
  - [ ] `make sync-dev` then `make verify-sync` pass.
- How a reviewer verifies:
  - [ ] `uv run --no-project python scripts/release_prep.py propose` on a clean worktree off the development tip prints facts and ends with a `RELEASE_PREP PROPOSED` line, and `git status --short` shows no change.
  - [ ] `uv run pytest tests/skills/test_release_prep_protocol.py::test_check_runs_before_commit` passes with the early check present and fails if that check is removed or moved after staging and committing.
  - [ ] `make test`, `make lint`, `make lint-architecture`, `make sync-dev` and `make verify-sync` pass, and `git diff --cached --name-only` lists only the allowed files.

[masked line]

## Comments

(none)

## Merged pull requests

(none)

## Commits

(none)
