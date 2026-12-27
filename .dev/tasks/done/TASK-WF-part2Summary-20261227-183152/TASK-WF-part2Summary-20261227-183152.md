---
schema: workflow-plan/1.2
source: ./source.md
strategy: systematic
depth: quick
slug: TASK-WF-part2Summary-20261227-183152
version: "1"
priority: Medium
created_date: "2026-12-27"
---

# Issue 1777, Part 2: the eight input-check findings

Source: ./source.md
Goal: C-0797 to C-0801, C-0806, C-0813 and C-0815 are fixed, each with a test that fails without the fix.

## Constraints

- One pull request for this part; no follow-up issues. Parts 3 and 4 are not touched.
- Edit sources under `src/superclaude/`, never `.claude/`. Run Python through `uv run`. Do not run the whole test suite locally.
- Do not run the formatter on `eval_allowed_files.py`; `pyproject.toml` freezes its formatting.
- Change no stop code, output key or command line of a script unless its task says so.
- Scripts named below are under `src/superclaude/skills/sc-issue-protocol/scripts/`.

## Phase 1: Untrusted issue text stays data

## Task 1: Keep issue text inside its block in the judge file and the estimate input

In `build_shortlist.py`, `group_text` (line 85) writes `wrap(r["body"])`: after wrapping, put a backslash before every body line whose first non-blank characters are `========`. In `estimate_filter.py`, `build_input` (line 352) keeps body and comment lines: put a backslash before a kept line that, after leading white space is removed, matches `_PR_SECTION` or `_COMMIT_SECTION`. The sections built from the scout report stay as they are (C-0797, C-0800).

Acceptance criteria:
- A body holding a fence line of the judge file yields a group text whose only lines starting with `========` are the ones the script writes; a test in `tests/skills/test_issue_build_shortlist.py` fails without the fix.
- A body or comment holding `## Merged pull requests` or `### Commits` yields an input with exactly one such heading each, the script's own; a test in `tests/skills/test_issue_estimate_filter.py` fails without the fix.
- The kept and masked line counts are unchanged by the escaping.
- Start state: none, reads no runtime id at start: src/superclaude/skills/sc-issue-protocol/scripts/build_shortlist.py:102
- `uv run pytest tests/skills/test_issue_build_shortlist.py tests/skills/test_issue_estimate_filter.py -q` passes.

## Task 2: Count the estimate markers only as real marker lines

In `estimate_lookup.py`, `_place_block` (line 1316) counts `BEGIN_MARKER` and `END_MARKER` anywhere in the summary. Count and replace only lines that are exactly a marker (surrounding white space allowed) and lie outside the fenced blocks that `_fenced_blocks` returns and outside `~~~` blocks (leave `_fenced_blocks` unchanged: `definitions_hash` depends on it) (F2); the refusal for unpaired, doubled or reversed marker lines stays (C-0801).

Acceptance criteria:
- A summary that quotes a marker inside a sentence or a fenced block (backtick or `~~~`, F2), and has no real block, gets the block appended; with a real block, that block is replaced and the quoted text is unchanged. These tests in `tests/skills/test_issue_estimate_apply.py` fail without the fix.
- One lone, two or reversed marker lines are still refused.
- Start state: none, reads no runtime id at start: src/superclaude/skills/sc-issue-protocol/scripts/estimate_lookup.py:1316
- `uv run pytest tests/skills -q -k issue_estimate` passes.

## Phase 2: Remote replies and eval inputs are bounded

## Task 3: Bound the ClickUp retry wait and keep the token off redirects

In `clickup_claim.py`: `request` (line 104) sleeps for any `Retry-After`; when it asks for more than 30 seconds, raise `ClickUpError("rate_limited")` without sleeping (C-0798). Set the token with `req.add_unredirected_header`, so a redirected request does not carry it (C-0799).

Acceptance criteria:
- `Retry-After: 3600` raises `rate_limited` with no sleep; `Retry-After: 2` still sleeps 2 and retries.
- The request holds `Authorization` only as an unredirected header, and a redirect handled by `urllib.request.HTTPRedirectHandler` yields a request without it.
- Both tests in `tests/skills/test_clickup_claim.py` fail without the fix.
- Start state: none, reads no runtime id at start: src/superclaude/skills/sc-issue-protocol/scripts/clickup_claim.py:104
- `uv run pytest tests/skills/test_clickup_claim.py -q` passes.

## Task 4: Check the eval case inputs before they reach a command or a file name

In `eval_allowed_files.py`: `extract_checkout` (line 981) refuses with `EvalRefusal` a commit that is not 7 to 64 lowercase hex characters, before starting `git archive`, and waits for the `git archive` process also when starting `tar` raises. Where the run loads `cases.json` and `models.json`, refuse a case number that is not all digits and a picker id that holds anything outside letters, digits, `.`, `_`, `-`, `:`, `[` and `]` (C-0806).

Acceptance criteria:
- A base commit such as `--output=x` is refused with no process started; a case number or picker id holding `/` is refused before any file is written.
- A missing `tar` leaves no running `git archive` process.
- These tests in `tests/skills/test_allowed_files_eval.py` fail without the fix.
- Start state: none, reads no runtime id at start: src/superclaude/skills/sc-issue-protocol/scripts/eval_allowed_files.py:981
- `uv run pytest tests/skills/test_allowed_files_eval.py tests/unit/test_ccsession_tiers.py -q` passes.

## Phase 3: The worktree and the launch record

## Task 5: Skip symlinked source files and check the folder of a pending record

In `orca_worktree.py`: `copy_issue_dir` (line 463) copies a symlinked source file by content; skip it and report it the way a symlinked folder is reported (C-0813). `cmd_pending` (line 1877), for `full-submit`, reads the branch from any folder; write no record unless `git_common_dir(args.worktree)` resolves to the same folder as `git_common_dir()`, as `guarded_record_path` checks (C-0815). The coordinator step H7 in `src/superclaude/core/WORKER-CONTRACT.md` calls `pending` with a worktree of its own repository and keeps working.

Acceptance criteria:
- A symlinked file in the issue folder is not written into the worktree and is named in the result; a test fails without the fix.
- `pending --level full-submit` with a folder of another repository, on a branch named for the issue, writes no record and says why; with a linked worktree of the current repository it writes one as before. The refusal test fails without the fix.
- `_pending_full_submit` in `tests/skills/test_issue_orca_worktree.py` and the full-submit case in `tests/hooks/test_launch_level_guard_worker.py` run the script with the throwaway worktree as working folder (F1).
- Start state: none, launch path unchanged: src/superclaude/skills/sc-issue-protocol/scripts/orca_worktree.py:1877
- `uv run pytest tests/skills/test_issue_orca_worktree.py tests/skills/test_issue_l2_install.py tests/hooks/test_launch_level_pre_push.py tests/skills/test_launch_prompt_handoff.py tests/hooks/test_launch_level_guard_worker.py -q` passes.

## Phase 4: Record the outcomes

## Task 6: Write the pull request text and run the checks

Depends on: Task 5

Write `./artifacts/pr-body.md`: an `## In plain words` section, one line per finding of this part (fixed, with the slot `<commit>`), one line saying parts 3 and 4 stay open inside this issue, and the line `Refs IronbellyOrg/IronClaude#1777`.

Acceptance criteria:
- The file has eight finding lines, one `Refs` line and no `Fixes`.
- `uv run pytest tests/skills -q -k issue`, `make lint` and `make sync-dev && make verify-sync` pass.
- Only files under `src/superclaude/skills/sc-issue-protocol/`, `tests/skills/`, `tests/hooks/` and `.dev/tasks/` are changed.
