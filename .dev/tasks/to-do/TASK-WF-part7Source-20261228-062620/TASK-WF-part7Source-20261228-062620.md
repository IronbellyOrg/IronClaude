---
schema: workflow-plan/1.2
source: ./source.md
strategy: systematic
depth: standard
slug: TASK-WF-part7Source-20261228-062620
version: "1"
priority: Medium
created_date: "2026-12-28"
---

# Pass text chosen by others to documented commands through files

Source: ./source.md
Goal: No command in the pull request tool's documents has file paths, code symbols, reply text, titles, bodies, search text or a trigger phrase typed into it.

## Constraints

- Documents and tests only. No change to Python, scripts or hooks. Never stage anything under `.claude/`.
- The repository is public: tests and documents use only inert example names, never a working attack string.
- Delete or loosen no existing test, classification or allowed-program list. An assertion that pins old text is moved to the new text.
- Every command line in a block starts with `git`, `gh`, `uv`, `make`, `jq` or `scripts/`; the skill's allowed tools are not widened.
- No follow-up issues. A narrow gap found in a scan is recorded as a known note for the pull request text.
- `S/` means `src/superclaude/skills/sc-pr-submit-protocol/`. Line numbers are at commit 04cb98fe67. The command forms are those of the section "Command forms" of ./source.md.
- Added to the rows of ./source.md (F1): each of the four "read one value" commands (conflicted path, issue search, title, trigger phrase) has the "Check a file" line of ./source.md before the read.

## Phase 1: File paths and code symbols

## Task 1: Read paths and symbols from files

In `S/SKILL.md`, section "Branch name commands", add the rule paragraph of ./source.md.

Change, using the command forms: `S/refs/conflict-intent.md` line 23 (read `P`, then a line starting `scripts/collect-conflict-evidence.sh --path "${P:?}"`), line 31 (check, then `git grep -n -F -f <symbol-file> --`) and lines 67-68; `S/refs/conflict-mechanical.md` line 107 (listed-paths form) and line 144 (listed-tests form); `S/SKILL.md` line 363 (fix commit: listed paths and message file) and line 481 (listed-tests form). With `--worktree` git lines take `-C "${WT:?}"` and uv lines `--directory "${WT:?}"`.

In `tests/skills/test_worker_contract.py`, widen the write-command pattern near line 3299 and the verb clean-up near line 3349 to accept `--literal-pathspecs`, and classify every line it newly finds, including any in `src/superclaude/skills/sc-git-protocol/refs/commit.md` and `refs/submodule.md`.

Write the new tests first in `tests/pr_submit/test_static_grep.py`: the new forms are present and the old ones absent, and the behaviour test of ./source.md (test 5) that takes the documented lines, fills in the file paths and runs them in a temporary git repository.

Acceptance criteria:
- The new tests fail before the document change and pass after it; `./artifacts/t1-test.md` records both runs.
- Exactly the listed files are staged, removed, committed or run; a file that matches only as a pattern is left alone; an empty or blank file stops each line with a non-zero exit.
- Removing the new classification entries makes `tests/skills/test_worker_contract.py` fail, so the widened pattern sees the new git lines.
- The pinned text moves (`tests/pr_submit/test_static_grep.py` near line 757, `test_conflict_sync_protocol.py` near line 292, `test_worktree_protocol.py` near line 130, `tests/skills/test_worker_contract.py` near lines 3588, 3660 and 3732), and `uv run pytest tests/pr_submit tests/skills/test_worker_contract.py` passes.
- Start state: none, launch path unchanged: src/superclaude/skills/sc-pr-submit-protocol/SKILL.md:373

## Phase 2: Free text

## Task 2: Read reply, comment, title, body, search text and trigger phrase from files

Depends on: Task 1

Change the remaining rows of the "Places" table of ./source.md: `S/refs/merge-guard.md` lines 144-149, 205 and 235; `S/refs/thread-reply.md` lines 14, 42, 100 and 109; `S/SKILL.md` lines 346, 350, 357, 363 (re-review request) and 401; `S/refs/review-retrigger.md` line 53.

Search every document in the skill folder and `src/superclaude/commands/pr-submit.md` for any other command, written or described in words, that takes such text; treat it the same way, and record in `./artifacts/t2-search.md` what was searched and what was left, with the reason.

Write the tests first in `tests/pr_submit/test_static_grep.py`: tests 1, 2, 3, 4 and 6 of ./source.md.

Acceptance criteria:
- The new tests fail before the document change and pass after it; `./artifacts/t2-test.md` records both runs.
- (F1) A test runs the documented commands for those four read values with stand-in programs that succeed and record each call, including ones placed under `scripts/` in the working folder: with a file holding only spaces each of the four commands exits non-zero and no call is recorded; with a non-blank file exactly one call is recorded (M1).
- A newly pasted placeholder, a quoted body placeholder, or a body-file command without the file check in any of those documents makes a test fail.
- The pinned text moves (`tests/pr_submit/test_static_grep.py` near lines 1574-1590, `test_pr_submit_template.py` near line 96, `tests/skills/test_worker_contract.py` near lines 3500, 3548, 4188, 4204 and the `merge-guard.md` comment entry); `uv run pytest tests/skills tests/pr_submit tests/commands` passes.
- (M4) `./artifacts/t2-search.md` holds every item of ./source.md's "Left as it is" list with its reason, and the pull request text is built with that section.
- `uv run ruff check` and `uv run ruff format --check` pass on the changed tests, `make sync-dev` then `make verify-sync` pass on a clean copy, and `superclaude evidence check --range origin/integration...HEAD` passes.
- Start state: none, launch path unchanged: src/superclaude/skills/sc-pr-submit-protocol/SKILL.md:373
