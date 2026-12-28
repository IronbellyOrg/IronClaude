---
schema: workflow-plan/1.2
source: ./source.md
strategy: systematic
depth: standard
slug: TASK-WF-part7Source-20261228-055747
version: "1"
priority: Medium
created_date: "2026-12-28"
---

# Pass text chosen by others to documented commands through files

Source: ./source.md
Goal: No command in the pull request tool's documents has file paths, code symbols, reply text, titles, bodies or a trigger phrase typed into it.

## Constraints

- Documents and tests only, under `src/superclaude/skills/sc-pr-submit-protocol/`, `src/superclaude/commands/pr-submit.md` and `tests/`. No change to Python, scripts or hooks. Never stage anything under `.claude/`.
- The repository is public: tests and documents use only inert example names, never a working attack string.
- Weaken no existing test or check. An assertion that pins an old command form is moved to the new form.
- No follow-up issues. A narrow gap found in the scan test is recorded as a known note for the pull request text.
- Placeholders that stay: ids and numbers from GitHub or git, and paths the run itself creates.

## Phase 1: File paths and code symbols

## Task 1: Read paths and symbols from files

In `src/superclaude/skills/sc-pr-submit-protocol/SKILL.md`, section "Branch name commands", add one paragraph: text from a pull request, a reviewer or the operator is written by the Write tool to a new file outside the checkout (absolute path) and the command reads that file; a list holds one repository path per line; a path with a line break or a leading double quote cannot be listed, so the step stops and names it; an empty file stops the step.

Then change these commands (line numbers at the base commit):

- `refs/conflict-intent.md` line 23: `P="$(cat <path-file>)" &&` before `scripts/collect-conflict-evidence.sh --path "${P:?}"`.
- `refs/conflict-intent.md` line 31: `test -s <symbol-file> && git grep -n -F -f <symbol-file> --`.
- `refs/conflict-intent.md` lines 67-68 and `refs/conflict-mechanical.md` line 107: `test -s <list-file> && git --literal-pathspecs add --pathspec-from-file=<list-file>`, and the same with `rm`.
- `SKILL.md` line 363 (fix commit): `git --literal-pathspecs add --pathspec-from-file=<list-file>` and `git --literal-pathspecs commit --only -F <message-file> --pathspec-from-file=<list-file>`, each after `test -s <list-file> &&`.
- `SKILL.md` line 481 and `refs/conflict-mechanical.md` line 144: `test -s <list-file> && tr '\n' '\0' < <list-file> | xargs -0 uv run pytest --`, saying each line starts with `./`.

With `--worktree` the git lines are `git -C "${WT:?}" --literal-pathspecs ...` and the files stay outside `$WT`.

Write the tests first in `tests/pr_submit/test_static_grep.py`: the old forms are absent and the new ones present, and a behaviour test that takes the documented add, rm, commit, search and pytest lines from the documents, fills in the file paths, and runs them in a temporary git repository under bash (and zsh where present) with inert file names holding spaces, quotes, `;`, `$` and `*`, with a stand-in program for `uv`.

Acceptance criteria:
- The new tests fail before the document change and pass after it; `./artifacts/t1-test.md` records both runs.
- Exactly the listed files are staged, removed, committed or passed to the stand-in; a file matching only as a pattern is left alone; an empty list file stops each line with a non-zero exit.
- The assertions that pin the old forms (`tests/pr_submit/test_static_grep.py` near line 757, `tests/pr_submit/test_conflict_sync_protocol.py` near lines 292 and 684, `tests/skills/test_worker_contract.py` near lines 3660 and 3732) pin the new forms, and `uv run pytest tests/pr_submit tests/skills/test_worker_contract.py` passes.
- Start state: none, launch path unchanged: src/superclaude/skills/sc-pr-submit-protocol/SKILL.md:373

## Phase 2: Free text

## Task 2: Read reply text, comment, title, body and trigger phrase from files

Depends on: Task 1

Change these commands (line numbers at the base commit), using the paragraph Task 1 added:

- `refs/thread-reply.md` line 14: `: "${REPO:?}" &&` and `-F body=@<file>` in place of `-f body="<reply-text>"`.
- `refs/merge-guard.md` line 235: `gh pr comment ... --body-file <file>`.
- `SKILL.md` lines 346 and 401 (create the pull request): `TITLE="$(cat <title-file>)" &&`, `--title "${TITLE:?}"` and `--body-file <body-file>`, keeping the existing rules on the body template.
- `SKILL.md` line 363 (re-review request): `PHRASE="$(cat <phrase-file>)" &&` and `scripts/retrigger-review.sh ... --body "${PHRASE:?}"`.

Search every document in the skill folder and `src/superclaude/commands/pr-submit.md` for any other command that takes such text, treat it the same way, and record in `./artifacts/t2-search.md` what was searched and what was left, with the reason.

Write the tests first in `tests/pr_submit/test_static_grep.py`: over every command block and span of those documents, each `<...>` placeholder is in an explicit list of safe ones, and no `--body`, `--title` or `body=` is followed by a quoted placeholder or a quoted `...`; add one refused and one accepted made-up example per rule.

Acceptance criteria:
- The new tests fail before the document change and pass after it; `./artifacts/t2-test.md` records both runs.
- A newly pasted placeholder such as `<path>` or a quoted body placeholder in any of those documents makes the scan fail.
- The assertions that pin the old forms (`tests/skills/test_worker_contract.py` near lines 3548 and 4188) pin the new forms; `uv run pytest tests/skills tests/pr_submit tests/commands` passes.
- `uv run ruff check` and `uv run ruff format --check` pass on the changed tests, `make sync-dev` then `make verify-sync` pass on a clean copy, and `superclaude evidence check --range origin/integration...HEAD` passes.
- Start state: none, launch path unchanged: src/superclaude/skills/sc-pr-submit-protocol/SKILL.md:373
