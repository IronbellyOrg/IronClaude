---
schema: workflow-plan/1.2
source: ./source.md
strategy: systematic
depth: standard
slug: TASK-WF-source-20261227-103735
version: "1"
priority: Medium
created_date: "2026-12-27"
---

# Reflect command line: part 1, the clear fixes

Source: ./source.md
Goal: `superclaude reflect run` previews launch nothing, never report an old result, and the medium and low audit findings of the reflect command line each have a recorded outcome.

## Constraints

- This plan is part 1 of issue 1764. Part 2 (how reviewers' findings fail the check, finding C-0384) is a later plan and pull request inside the same issue; do not change how `build_reflect_contract` fills verdict fields, the reviewer brief or the scorer prompt.
- Start no paid `reflect run`; tests use stubs. No local full test run; run only the targeted tests.
- No script or test file is removed, moved or merged.
- File no follow-up issue; what is left is written as known notes.
- Open choices, decided by this plan's approval: all five replay scripts are kept; `--fix` is made reachable and labelled as having no effect until part 2; untracked files stay ignored by the reviewer-isolation check, as the code does on purpose.
- Do not change the review panel defaults.

## Phase 1: The terminal-window (`--tmux`) faults

## Task 1: Never launch for a preview, and carry the fix flags into the window

In `src/superclaude/cli/reflect/commands.py`, `run` enters `_launch_tmux` only when neither `dry_run` nor `print_command` is set. `_build_inner_command` forwards `--fix`/`--no-fix` and `--max-fix-iterations`; the hand-built configs near lines 123 and 151 of `tests/cli/reflect/test_cli_smoke.py` gain the two fix fields. Finding C-0382 and the fix-flag half of the issue's Step 1.

Covers: REQ-1764004

Acceptance criteria:
- A test runs `reflect run --tmux --dry-run` and `--tmux --print-command` with tmux stubbed as available and asserts that no tmux command and no inner command is launched and the task file is unchanged; it fails without the fix.
- A test asserts the inner command carries the fix flag and the iteration cap.
- `docs/guides/reflect-cli-tools-guide.md` states that a preview never opens a window.
- Start state: none, reads no runtime id at start: src/superclaude/cli/reflect/commands.py:431

## Task 2: Never report an old result, and survive a leftover window

Depends on: Task 1

In `src/superclaude/cli/reflect/commands.py`, `_launch_tmux` first checks for a session of the same name; if one exists it prints a plain message and returns the blocked code, killing nothing and removing nothing. Otherwise it removes `.reflect-exitcode` in the output folder; if the removal fails for any reason other than the file not existing, it returns the blocked code without launching. A failed `tmux new-session` also prints a message and returns the blocked code. `_build_inner_command` starts with `sys.executable, "-m", "superclaude.cli.main", "reflect", "run"` (the package has no `__main__.py`). Findings C-0383 and C-0591.

Covers: REQ-1764005

Acceptance criteria:
- A test leaves `.reflect-exitcode` holding 0, stubs the inner run to fail without writing a code, and asserts a non-zero result; it fails without the fix.
- Tests cover an existing session, a failed removal and a failed launch: each exits 2 with a message and no traceback.
- A test asserts the exact first five elements of the inner command.
- Start state: none, reads no runtime id at start: src/superclaude/cli/reflect/commands.py:583

## Phase 2: The multi-reviewer route

## Task 3: Ignore an old scoring file and share one time limit with the scorer

In `src/superclaude/cli/reflect/ensemble.py`, `run_adversarial_scorer` removes both candidate return-contract files read by `parse_adversarial_contract` before launching the scorer. The scorer's time limit is what remains of the run's `--timeout` deadline already computed for the reviewers; with no time left the scorer is not launched and the result is `None` (the existing degraded path). Findings C-0450 and C-0596.

Acceptance criteria:
- A test in `tests/cli/reflect/test_ensemble_unit.py` leaves an old contract in the scorer folder, stubs a scorer that exits 0 without writing, and asserts no score is read; it fails without the fix.
- A test asserts the scorer receives no more than the remaining time, and is not launched when none remains.
- `tests/cli/reflect/test_ensemble_stub_integration.py` still passes.

## Task 4: Count unrecognised model names as one vendor

In `src/superclaude/cli/reflect/_diversity.py`, `_vendor_from_model_id` returns `unknown` for every id that matches no marker. Its callers are `compute_vendor_diversity` and `src/superclaude/cli/reflect/fallback.py`; the stub pools in `ensemble.py` use recognised names and must stay distinct. Finding C-0449.

Acceptance criteria:
- A test shows two different unrecognised ids give `single`; it fails without the fix.
- The stub-pool vendor tests, `tests/cli/reflect/test_fallback_select.py` and `test_ensemble_fallback_stub.py` pass.

## Phase 3: The runner

## Task 5: Cut tests off from live models, then choose the route by depth

First, in `tests/cli/reflect/conftest.py`, add an automatic fixture that removes every `T1*` and `T2*` proxy and model environment variable (read by `src/superclaude/cli/swarm/transports/openai_compat.py` and the fallback ladder), and a separate fixture `single_process_route` that replaces `ReflectRunner._uses_ensemble_route` with one returning False. Do not put that replacement in `patch_runner_env`, which also serves tests that need the multi-reviewer route. Use the new fixture in every test that relies on a replaced `runner.ClaudeProcess` to stay on the single-process route (search the folder for `runner.ClaudeProcess`; they are in `test_runner_e2e.py`, `test_fix_loop.py`, `test_marker_suppression.py`, `test_promote_plumbing.py`, `test_reviewer_isolation_gate.py`, `test_reviewer_swarm_target_grounding.py`, `test_base_precedence.py`, `test_claudeprocess_reflect_children_restricted.py`, `test_cli_smoke.py` and `test_contract_status_cli.py`). Use it in `test_legacy_route_preview_is_unchanged_and_equals_the_launch_prompt` (`test_preview_matches_process.py`) too; it patches through `runner_mod`, so that search misses it (R2). Only then change `_uses_ensemble_route` in `src/superclaude/cli/reflect/runner.py` to depend on the depth only, and update `test_uses_ensemble_route_truth_table` and the `_ProductionClaudeProcess` use in `test_preview_matches_process.py`. The `--fix` help in `commands.py` says that on the current review route the check does not yet fail on findings, so there is nothing to fix until part 2; say the same in `docs/guides/reflect-cli-tools-guide.md`, `docs/testing/release/guides/D12-reflect.md`, `docs/user-guide/commands.md`, `src/superclaude/commands/reflect.md` and `src/superclaude/skills/sc-reflect-protocol/refs/remediation-handoff.md`, keeping any mirrored copy under `plugins/` in step, then `make sync-dev`. Files outside the source's allowed list are named with this reason. Findings C-0451 and C-0669.

Acceptance criteria:
- A test shows a runner at depth `standard` takes the ensemble route even when `ClaudeProcess` is replaced; it fails without the fix.
- A test shows a proxy variable set by the shell is absent inside a reflect test.
- No production code decides a route by comparing `ClaudeProcess` to the original class.
- `tests/cli/reflect` passes, including `test_preview_matches_process.py`, `test_cli_smoke.py`, `test_docs_cli_parity.py`, `test_remediation_route_table.py` and `test_remediation_source_template.py`, and `make verify-sync` passes.
- Start state: none, reads no runtime id at start: src/superclaude/cli/reflect/runner.py:605

## Task 6: Resume only when nothing changed since the pass

Depends on: Task 5

The write-back in `src/superclaude/cli/reflect/runner.py` stores in `reflect_post` a hash of the task file's text with the `reflect_post` block removed. The `--resume` short-circuit skips only when the head and pass verdict match as today, the stored hash equals the current one (a record with no hash audits again), and the tree is otherwise unchanged: a call in `src/superclaude/cli/reflect/config.py` (which owns subprocesses) asks git, with exclude pathspecs and without parsing status columns, whether any tracked file other than the task file differs, and whether any untracked file exists outside the task file and the output folder. An output folder equal to the repository root or outside the repository excludes nothing (R3). Any git error means audit. Finding C-0452.

Acceptance criteria:
- A test with a prior pass on the current head and an uncommitted source change asserts the audit runs; it fails without the fix.
- A test asserts an edit to the task body audits again.
- A test in a real temporary git repository, where the only changes are the written-back task file and the untracked output folder, asserts the audit is skipped; a case with the output folder outside the repository asserts the same (R3).
- `test_e2e_resume_clean_head_skips_launch` in `tests/cli/reflect/test_runner_e2e.py` and `test_base_with_resume_still_short_circuits_clean_head` in `tests/cli/reflect/test_base_precedence.py` still skip once both prior records carry the correct hash (R1), and `tests/cli/reflect/test_writeback.py` passes.
- The `--resume` help and guide lines say what "unchanged" means.
- Start state: none, reads no runtime id at start: src/superclaude/cli/reflect/runner.py:784

## Task 7: Write back only to the top block, and fail a preview that found a blocker

Depends on: Task 5

In `src/superclaude/cli/reflect/runner.py`, `write_reflect_post` and `_read_existing_reflect_post` use `_FRONTMATTER_RE.match`, so a `---` block in the body is never rewritten or read. A dry run or print-command still prints the preview, and when preflight found a blocker returns a blocked result with that reason, writing nothing. Preflight reports a missing `claude` program, so the six preview tests that expect exit 0 (`tests/cli/reflect/test_cli_smoke.py` near lines 60 to 90 and `test_promote_plumbing.py` near lines 40 to 95) stub the lookup, as CI has no `claude`. Findings C-0597 and C-0598.

Acceptance criteria:
- A test in `tests/cli/reflect/test_writeback.py` with no top block and a `---` block in the body asserts `frontmatter-missing` and unchanged bytes; it fails without the fix.
- Tests set the program lookup explicitly and assert that a dry run with a blocker exits 2 and creates no file, and one without exits 0.
- `tests/cli/reflect/test_preview_matches_process.py`, `test_cli_smoke.py` and `test_promote_plumbing.py` pass with the lookup returning nothing for `claude` outside their stubs.
- Start state: none, reads no runtime id at start: src/superclaude/cli/reflect/runner.py:740

## Phase 4: Isolation and contract reading

## Task 8: Give snapshot operations time, refuse an option-like base, keep status paths whole

In `src/superclaude/cli/reflect/config.py`, `_git` takes a timeout, and the worktree add and remove calls in `create_review_snapshot` and `teardown_review_snapshot` get a long one; the fake `_git` functions in `tests/cli/reflect/test_isolate_reviewers_cli.py` accept the keyword. `_resolve_base` refuses a `--base` or frontmatter `start_commit` that starts with `-` with a `ValueError`. `_audit_tree_dirty` reads status output without stripping its leading space, so the first path is not cut short. The untracked-file skip there is deliberate and stays. Findings C-0592, C-0593 and C-0594.

Acceptance criteria:
- A test in `tests/cli/reflect/test_base_precedence.py` shows an option-like base from either source exits 2 before git receives it; it fails without the fix.
- A test shows the worktree add and remove use the longer limit.
- A test where the only status line is an unstaged edit of an in-scope file reads the tree as dirty; it fails without the fix.
- C-0594 is recorded as not a defect with the line that shows the intent.
- Start state: none, reads no runtime id at start: src/superclaude/cli/reflect/config.py:126

## Task 9: Block on an unreadable count and drop the dead branch

In `src/superclaude/cli/reflect/contract.py`, `_extract_deviations` never raises, and `derive_verdict` returns blocked when any deviation count is an infinite or otherwise unconvertible number, before the halt and pass rules; such a value is never read as a clean zero. The missing-contract branch sets `contract-missing` directly. Findings C-0595 and C-0657.

Acceptance criteria:
- A test gives an otherwise clean contract with an infinite regression count and asserts the verdict is blocked (exit 2), not pass and not a crash; it fails without the fix.
- `tests/cli/reflect/test_verdict_mapping.py`, `test_contract_status_cli.py`, `test_ensemble_unit.py` (which reads this function's source) and `test_ensemble_stub_integration.py` pass.

## Phase 5: Tests, leftovers and the record

## Task 10: Make the two skill-contract tests check something on a clean checkout

In `tests/cli/reflect/test_shadow_skill_contract.py`, the two tests that compare the working tree with `HEAD` get checks that run without a diff: each still reads the real skill file or folder (the path-reference count of the real folder against a pinned number; the real file's section headings the allowed list names) and has an accepting and a rejecting case on controlled input. Finding C-1050.

Acceptance criteria:
- Each of the two checks has an accepting and a rejecting case, and a case that reads the real skill, all running on a clean checkout.

## Task 11: Remove the dead default folder and record every finding's outcome

Depends on: Task 1, Task 2, Task 3, Task 4, Task 5, Task 6, Task 7, Task 8, Task 9, Task 10

In `scripts/reflect_consumer_inventory.py`, drop the default folder that does not exist, keeping the current-directory fallback; change `test_default_out` in `tests/review/test_reflect_consumer_inventory.py` so it creates the old folder and shows it is no longer used. Write `./artifacts/dispositions.md` with one line for each of the issue's 21 findings: C-0312, C-0382, C-0383, C-0384, C-0449, C-0450, C-0451, C-0452, C-0591, C-0592, C-0593, C-0594, C-0595, C-0596, C-0597, C-0598, C-0657, C-0669, C-1050, C-1148, C-1154. Each is fixed (with the commit), not a defect (with the line), or a known note: C-0384 is left to part 2 of this issue, and C-1154 keeps the scripts because which rollout stages are finished is not known. The known-note outcome departs from the source's three outcomes because no follow-up issue may be filed; the record says so. These lines are the pull request body's findings section; the body names the issue with `Refs`, and the pull request is opened by `/sc:pr-submit --monitor 3`.

Covers: REQ-1764001, REQ-1764002, REQ-1764003, REQ-1764006, REQ-1764007

Acceptance criteria:
- A plain run of the inventory script writes under the current directory, shown by a test.
- `./artifacts/dispositions.md` and the pull request body each hold one line for every one of the 21 finding numbers.
- Each fixed finding of grade high or medium names its test that fails without the fix.
- No file is removed, moved or merged, stated in the record with that reason.
- `uv run pytest tests/cli/reflect tests/review -q -k reflect`, `make lint` and `make sync-dev && make verify-sync` pass, and any changed file outside the allowed list is named with its reason.
- The pull request is opened through `/sc:pr-submit --monitor 3` and its URL starts with `https://github.com/IronbellyOrg/IronClaude/pull/`.
