---
schema: workflow-plan/1.2
source: ./source.md
strategy: systematic
depth: standard
slug: TASK-WF-issueSummary-20261227-102609
version: "1"
priority: Medium
created_date: "2026-12-27"
---

# Reflect command line: part 1, the clear fixes

Source: ./source.md
Goal: `superclaude reflect run` previews launch nothing, never report an old result, and the medium and low audit findings of the reflect command line each have a recorded outcome.

## Constraints

- This plan is part 1 of issue 1764. Part 2 (how reviewers' findings fail the check, finding C-0384) is a later plan and pull request inside the same issue; do not change `build_reflect_contract` verdict fields, the reviewer brief or the scorer prompt.
- Start no paid `reflect run`; tests use stubs. No local full test run; run only the targeted tests.
- No script or test file is removed, moved or merged.
- File no follow-up issue; what is left is written as known notes.
- Open choices, decided by this plan's approval: all five replay scripts are kept; `--fix` is made reachable and labelled as having no effect until part 2; untracked files stay ignored by the reviewer-isolation check, as the code does on purpose.
- Do not change the review panel defaults.

## Phase 1: The terminal-window (`--tmux`) faults

## Task 1: Never launch for a preview, and carry the fix flags into the window

In `src/superclaude/cli/reflect/commands.py`, `run` must enter `_launch_tmux` only when neither `dry_run` nor `print_command` is set, so a preview takes the foreground preview path. `_build_inner_command` forwards `--fix`/`--no-fix` and `--max-fix-iterations`. Findings C-0382 and the fix-flag half of the issue's Step 1.

Covers: REQ-1764004

Acceptance criteria:
- A test in `tests/cli/reflect/test_cli_smoke.py` runs `reflect run --tmux --dry-run` and `--tmux --print-command` with tmux stubbed as available and asserts that no tmux command and no inner command is launched and the task file is unchanged; it fails without the fix.
- A test asserts the inner command carries the fix flag and the iteration cap.
- `docs/guides/reflect-cli-tools-guide.md` states that a preview never opens a window.
- Start state: none, reads no runtime id at start: src/superclaude/cli/reflect/commands.py:431

## Task 2: Never report an old result, and survive a leftover window

Depends on: Task 1

In `src/superclaude/cli/reflect/commands.py`, `_launch_tmux` removes `.reflect-exitcode` in the output folder before starting the window, so a missing file after the run reads as blocked (exit 2). A leftover session of the same name, or a failed `tmux new-session`, prints a plain message and returns the blocked code instead of raising; a session that may belong to a live run is never killed, and its exit file is not removed. `_build_inner_command` starts the current interpreter's installed module instead of relying on `superclaude` being on PATH. Findings C-0383 and C-0591.

Covers: REQ-1764005

Acceptance criteria:
- A test leaves `.reflect-exitcode` holding 0, stubs the inner run to fail without writing a code, and asserts a non-zero result; it fails without the fix.
- Tests cover the existing-session case and the failed launch: both exit 2 with a message and no traceback.
- The inner command's first element is an absolute path, and existing inner-command tests are updated to match.
- Start state: none, reads no runtime id at start: src/superclaude/cli/reflect/commands.py:583

## Phase 2: The multi-reviewer route

## Task 3: Ignore an old scoring file and share one time limit with the scorer

In `src/superclaude/cli/reflect/ensemble.py`, `run_adversarial_scorer` removes both candidate return-contract files read by `parse_adversarial_contract` before launching the scorer. The scorer's time limit is what remains of the run's `--timeout` deadline already computed for the reviewers, not a fresh full one; with no time left the scorer is not launched and the result is `None` (the existing degraded path). Findings C-0450 and C-0596.

Acceptance criteria:
- A test in `tests/cli/reflect/test_ensemble_unit.py` leaves an old contract in the scorer folder, stubs a scorer that exits 0 without writing, and asserts no score is read; it fails without the fix.
- A test asserts the scorer receives no more than the remaining time, and is not launched when none remains.
- `tests/cli/reflect/test_ensemble_stub_integration.py` still passes.

## Task 4: Count unrecognised model names as one vendor

In `src/superclaude/cli/reflect/_diversity.py`, `_vendor_from_model_id` returns `unknown` for every id that matches no marker, so unlisted names cannot look like several vendors. Its callers are `compute_vendor_diversity` and `src/superclaude/cli/reflect/fallback.py`; the stub pools in `ensemble.py` use recognised names and must stay distinct. Finding C-0449.

Acceptance criteria:
- A test shows two different unrecognised ids give `single`; it fails without the fix.
- The stub-pool vendor tests and `tests/cli/reflect/test_fallback_select.py` and `test_ensemble_fallback_stub.py` pass.

## Phase 3: The runner

## Task 5: Choose the route by depth, not by what a test replaced

In `src/superclaude/cli/reflect/runner.py`, `_uses_ensemble_route` depends on the depth only. Tests that exercise the single-process launch path replace that method (in the `patch_runner_env` fixture of `tests/cli/reflect/conftest.py`, or in the test itself) in place of relying on a replaced `ClaudeProcess`. The `--fix` help in `commands.py` says that on the current review route the check does not yet fail on findings, so there is nothing to fix until part 2 lands; update the matching lines of `docs/guides/reflect-cli-tools-guide.md`, `docs/testing/release/guides/D12-reflect.md` and `src/superclaude/skills/sc-reflect-protocol/refs/remediation-handoff.md` (outside the allowed files: it says `--fix` works; then `make sync-dev`). Findings C-0451 and C-0669.

Acceptance criteria:
- A test shows a runner at depth `standard` takes the ensemble route even when `ClaudeProcess` is replaced; it fails without the fix.
- No production code decides a route by comparing `ClaudeProcess` to the original class.
- `tests/cli/reflect/test_docs_cli_parity.py`, `test_remediation_route_table.py` and `test_remediation_source_template.py` pass, and `make verify-sync` passes.
- Start state: none, reads no runtime id at start: src/superclaude/cli/reflect/runner.py:605

## Task 6: Resume only when nothing changed since the pass

Depends on: Task 5

In `src/superclaude/cli/reflect/runner.py`, the `--resume` short-circuit also requires that the working tree has no uncommitted or untracked change apart from the task file and the output folder; any git error means run the audit. Put the git call in `config.py`, which owns subprocesses. Finding C-0452.

Acceptance criteria:
- A test with a prior pass on the current HEAD and an uncommitted change asserts the audit runs; it fails without the fix.
- `test_e2e_resume_clean_head_skips_launch` in `tests/cli/reflect/test_runner_e2e.py` still skips for a clean tree.
- The `--resume` help and guide lines say what "unchanged" means.
- Start state: none, reads no runtime id at start: src/superclaude/cli/reflect/runner.py:784

## Task 7: Write back only to the top block, and fail a preview that found a blocker

Depends on: Task 5

In `src/superclaude/cli/reflect/runner.py`, `write_reflect_post` and `_read_existing_reflect_post` use `_FRONTMATTER_RE.match` so a `---` block in the body is never rewritten or read. A dry run or print-command still prints the preview, and when preflight found a blocker returns a blocked result with that reason, writing nothing. Findings C-0597 and C-0598.

Acceptance criteria:
- A test in `tests/cli/reflect/test_writeback.py` with no top block and a `---` block in the body asserts `frontmatter-missing` and unchanged bytes; it fails without the fix.
- A test asserts a dry run with a preflight blocker exits 2 and creates no file; a dry run without one still exits 0.
- `tests/cli/reflect/test_preview_matches_process.py` passes.
- Start state: none, reads no runtime id at start: src/superclaude/cli/reflect/runner.py:740

## Phase 4: Isolation and contract reading

## Task 8: Give snapshot operations time and refuse an option-like base

In `src/superclaude/cli/reflect/config.py`, `_git` takes a timeout, and the worktree add and remove calls in `create_review_snapshot` and `teardown_review_snapshot` get a long one. `_resolve_base` refuses a `--base` or frontmatter `start_commit` that starts with `-` with a `ValueError`. The untracked-file skip in `_audit_tree_dirty` is deliberate and stays. Findings C-0592, C-0593 and C-0594.

Acceptance criteria:
- A test in `tests/cli/reflect/test_base_precedence.py` shows an option-like base from either source exits 2 before git receives it; it fails without the fix.
- A test in `tests/cli/reflect/test_isolate_reviewers_cli.py` shows the worktree add and remove use the longer limit.
- C-0594 is recorded as not a defect with the line that shows the intent.
- Start state: none, reads no runtime id at start: src/superclaude/cli/reflect/config.py:126

## Task 9: Read an infinite count safely and drop the dead branch

In `src/superclaude/cli/reflect/contract.py`, `_extract_deviations` also catches `OverflowError`, and the missing-contract branch of `derive_verdict` sets `contract-missing` directly. Findings C-0595 and C-0657.

Acceptance criteria:
- A test shows an infinite count yields 0 without raising; it fails without the fix.
- `tests/cli/reflect/test_verdict_mapping.py`, `test_contract_status_cli.py`, `test_ensemble_unit.py` (which reads this function's source) and `test_ensemble_stub_integration.py` pass.

## Phase 5: Tests, leftovers and the record

## Task 10: Make the two skill-contract tests check something on a clean checkout

In `tests/cli/reflect/test_shadow_skill_contract.py`, the two tests that compare the working tree with `HEAD` check controlled input instead, so each can be shown both to accept and to reject. Finding C-1050.

Acceptance criteria:
- Each of the two checks has an accepting and a rejecting case that run on a clean checkout.

## Task 11: Remove the dead default folder and record every finding's outcome

Depends on: Task 1, Task 2, Task 3, Task 4, Task 5, Task 6, Task 7, Task 8, Task 9, Task 10

In `scripts/reflect_consumer_inventory.py`, drop the default folder that does not exist, keeping the current-directory fallback; add a default-path test to `tests/review/test_reflect_consumer_inventory.py`. Write `./artifacts/dispositions.md` with one line for each of the issue's 21 findings (fixed with the commit, not a defect with the line, or left to part 2 of this issue): C-0312, C-0382, C-0383, C-0384, C-0449, C-0450, C-0451, C-0452, C-0591, C-0592, C-0593, C-0594, C-0595, C-0596, C-0597, C-0598, C-0657, C-0669, C-1050, C-1148, C-1154. C-0312 (package marker) and C-1154 (scripts kept) are not defects to act on; C-0384 is left to part 2. This file is the pull request's findings section; the pull request names no follow-up issue, says `Refs` for the issue, and is opened by `/sc:pr-submit --monitor 3`.

Covers: REQ-1764001, REQ-1764002, REQ-1764003, REQ-1764006, REQ-1764007

Acceptance criteria:
- A plain run of the inventory script's default writes under the current directory, shown by a test.
- `./artifacts/dispositions.md` lists all 21 C-numbers, one line each.
- Each fixed finding of grade high or medium names its test that fails without the fix.
- No file is removed, moved or merged, stated in the record with that reason.
- `uv run pytest tests/cli/reflect tests/review -q -k reflect`, `make lint` and `make sync-dev && make verify-sync` pass, and any changed file outside the allowed list is named with its reason.
- The pull request is opened through `/sc:pr-submit --monitor 3` and its URL starts with `https://github.com/IronbellyOrg/IronClaude/pull/`.
