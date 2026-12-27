---
schema: workflow-plan/1.2
source: ./source.md
strategy: systematic
depth: quick
slug: TASK-WF-part3Source-20261227-215403
version: "2"
priority: Medium
created_date: "2026-12-27"
---

# Make `reflect run --fix` say that it does nothing

Source: ./source.md
Goal: `superclaude reflect run --fix` prints a clear warning that nothing will be fixed and then runs the review as today; runs without the flag print nothing new.

## Constraints

- The exit code, the review, the written files and the command forwarded to tmux stay as they are with `--fix`; only a warning is added.
- Do not build the remediation-plan writer and do not remove the apply loop in `src/superclaude/cli/reflect/runner.py`.
- Edit skills and commands under `src/superclaude/`, then `make sync-dev`; never stage `.claude/`.
- Leave dated records unchanged: `docs/releases/`, `docs/testing/v*/` and `docs/testing/master-*/`.

## Phase 1: Warn

## Task 1: Print a warning when `--fix` is passed to `reflect run`

In `src/superclaude/cli/reflect/commands.py`, in `run`, when `fix` is true, write a warning to stderr before the configuration is resolved: `--fix` does nothing on the current review route (no remediation plan is written), nothing will be fixed, and the review runs as usual. The flag stays accepted and is still passed on as today, so a `--tmux` run also warns inside its window. Rewrite the help text of `--fix/--no-fix` to say it does nothing but print that warning, and the help of `--max-fix-iterations` to say it has no effect for the same reason. The recursion-breaker check of the command group stays first.

Acceptance criteria:
- Tests in `tests/cli/reflect/test_cli_smoke.py`, failing without the change: `run <task> --fix --dry-run` prints the warning and exits with the same code as without `--fix`; a launched run with `--fix` (launch stubbed) prints it and still launches the review.
- A test with `_is_tmux_available` faked to return true and `_launch_tmux` stubbed runs `run <task> --tmux --fix`, sees the warning and one launch with `fix` set.
- A test runs `run --help` and sees that the `--fix` text says it does nothing and nothing is fixed.
- A test runs without `--fix` and sees no warning, and `uv run pytest tests/cli/reflect -q` passes, including `tests/cli/reflect/test_fix_loop.py`.
- Start state: none, reads no runtime id at start: src/superclaude/cli/reflect/commands.py:344

## Phase 2: Say the same in the documents

## Task 2: Update every current document that presents `--fix` as working

Depends on: Task 1

State that `reflect run --fix` only prints a warning and fixes nothing, and remove `--fix` from example commands and caller instructions:
- `README.md` (the example command and the "validate, auto-fix, verify, promote" sentence below it) and `docs/developer-guide/technical-architecture.md` (the pipeline example).
- `docs/getting-started/upgrading.md` (the table row that says `--fix` applies the corrective plan).
- `docs/guides/reflect-cli-tools-guide.md` (the title and opening, feature list, launch step, "use when" list, option entry, examples, verdict table column, and section 3 on auto-fixable findings, which gets an opening note that its apply loop does not run on the current route; also the text on how many fix cycles run, the `--max-fix-iterations` option, the section on the loop's limit and the cost of extra fix runs), keeping the stated `Default:` values that `tests/cli/reflect/test_docs_cli_parity.py` reads.
- `docs/user-guide/commands.md` and `docs/user-guide/flags.md` (the `reflect run` text and examples).
- `docs/testing/release/guides/D12-reflect.md` (route summary, help excerpt, Step 8 and Step 15).
- `src/superclaude/commands/reflect.md` (the headless wrapper comment, including the line that says the wrapper auto-runs the fix).
- `src/superclaude/skills/sc-reflect-protocol/SKILL.md` (the headless route bullet in section 4.6 that says the wrapper runs it; add `"### 4.6 "` to `ALLOWED_SECTIONS` in `tests/cli/reflect/test_shadow_skill_contract.py`, or that test fails on the uncommitted edit; leave the contract code block of section 9.1 unchanged, because a saved copy pins it, and add one sentence under the section 9.1 heading, above that block, saying the automatic fix named in the `remediation_plan_path` comment does not run on the current route and `--fix` only prints a warning) and `refs/remediation-handoff.md` (the headless row, keeping `remediation_plan_path` and `/sc:implement` in it, and the "One route" paragraphs).
- `CHANGELOG.md`, a new entry under `[Unreleased]`.

Acceptance criteria:
- `git grep -n -i -E 'reflect run.*--fix|auto-fix|auto-run|auto-repair|wrapper runs' -- README.md docs/developer-guide docs/getting-started docs/guides docs/user-guide docs/testing/release src/superclaude/commands/reflect.md src/superclaude/skills/sc-reflect-protocol` is read hit by hit: no line presents the fix as happening. A remaining hit says it does not happen, sits under a note that says so, names a value of the classifier, or is unrelated to `reflect run`.
- `CHANGELOG.md` has the entry.
- The implementer's report gives the pull request description this line: C-0451, fixed: `--fix` now says it does nothing; the automatic repair is not built.
- `uv run pytest tests/cli/reflect tests/review -q -k reflect`, `make lint` and `make sync-dev && make verify-sync` pass.
- Start state: none, launch path unchanged: src/superclaude/commands/reflect.md:66
