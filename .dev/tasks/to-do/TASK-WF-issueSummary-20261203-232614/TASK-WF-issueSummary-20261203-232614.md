---
schema: workflow-plan/1.2
source: ./source.md
strategy: systematic
depth: standard
slug: TASK-WF-issueSummary-20261203-232614
version: "1"
priority: Medium
created_date: "2026-12-03"
---

# Allowed Orca commands table and skill-folder command scan for the coordinator skill (#787)

Source: ./source.md
Goal: The coordinator skill lists every Orca command it may name in one table, and one extension of the existing skill-text tests fails when any file in the skill folder (SKILL.md, refs, templates and the loader script) names an Orca command that is not in the table or that hits a short deny list, while the coordinator's own `worker-start` still passes.

## Constraints

- Owner option C only: one table and one scan. No per-step command lists, no `refuse(argv)` function, no change to the runtime launch guard, the observer or the sweep lists, and no wave body is built.
- The check is static text lint. A pass does not prove that a live worker or owner approval exists; runtime identity stays with the worker contract and the guards.
- Reuse the readers of `tests/skills/test_coordinator_protocol.py` (`_skill_md`, `_section`, `_files`, the `check_codes` text-reading pattern and the copy-and-break negative tests). Do not add a second scanner module.
- `src/superclaude/core/WORKER-CONTRACT.md` lets the coordinator type one copy with `orca terminal send` under its idle-prompt rules (A1b, A3). No wave body of the skill uses it today (Wave 5 is scaffolding), so the deny entry rejects every `terminal send` in the skill folder until the wave that builds it adds a narrower form and its table row.
- Edit only `src/superclaude/` and `tests/`; run `make sync-dev` and stage nothing under `.claude`.
- Do not add a bullet to `## Will Do` or `## Will Not Do` in the skill: `tests/commands/test_coordinator_command.py` requires them to equal the command's bullets.

## Phase 1: Allowed-command table in the skill

## Task 1: Add the Allowed Orca commands table to the coordinator skill

Edit `src/superclaude/skills/sc-coordinator-protocol/SKILL.md`: insert a new section `## Allowed Orca commands` after the sentence that ends the `## Waves` table ("The wave names are labels ...") and before `## Stub-first output files`. Open it with a short rule: every Orca command named anywhere in the skill folder must be a row of this table; a found command matches a row when it starts with the row's words; `orca` and `orca-ide` are read as the same command; a lowercase `orca` followed by a space starts a command in text, so prose says "Orca"; denied commands are kept in the test, not written out in skill text; Run verbs added by issue 786 become rows when they land. The table has the columns `Command`, `Run by`, `Where` and `Condition`, with two rows: `orca skills get orchestration` (coordinator, Wave 0 and `scripts/load-guide.sh`, no condition) and `orca orchestration worker-start` (coordinator, Wave 2 and `refs/start-worker.md`, only after Wave 0 succeeded). Keep the section after the Wave 0 heading so `check_ordering` in `tests/skills/test_coordinator_startup_contract.py` still sees no dispatch verb before it.

Edit `src/superclaude/skills/sc-coordinator-protocol/refs/watch.md` line 6: replace the partial command "`orca orchestration` check and wait" with plain wording ("Orca's check and wait verbs of the orchestration family"), keeping "Scaffolding", the owning-issue line and the template line, so the scan never reads an incomplete command.

Acceptance criteria:
- `src/superclaude/skills/sc-coordinator-protocol/SKILL.md` has a `## Allowed Orca commands` table of exactly two data rows, stays under 200 lines, and contains no write verb of `WRITE_VERB_RE`, no `src/superclaude/` path and no occurrence of "interrupt" (case-insensitive) outside `## Will Not Do`; the existing Will Not Do bullets stay (B1).
- `refs/watch.md` no longer contains a lowercase `orca` followed by a space, still has "Scaffolding" and at most 25 lines.
- `uv run pytest tests/skills/test_coordinator_protocol.py tests/skills/test_coordinator_startup_contract.py tests/skills/test_coordinator_guide_load.py tests/skills/test_coordinator_return_contract.py tests/commands/test_coordinator_command.py -q` passes unchanged, which keeps `check_file_table`, `check_wave_table`, `check_refs`, `check_text_rules`, `check_ordering` and `check_boundaries` green.
- `make sync-dev` followed by `make verify-sync` passes, and `git status --short` shows nothing staged under `.claude`.

## Phase 2: Command extraction and the allowed-table check

## Task 2: Extract Orca commands from the whole skill folder and check them against the table

Depends on: Task 1

In `tests/skills/test_coordinator_protocol.py` add, next to the existing checkers: a regex that finds a lowercase `orca` or `orca-ide` not preceded by a word character, `/`, `.` or `-` and followed by whitespace, so `refs/orca-guide.md` and "Orca's" never match and the loader's wrapper form `timeout "$limit" orca skills get orchestration 2>/dev/null` does match; a helper `_orca_commands(skill_dir)` that reads `SKILL.md` plus every file of `_files(skill_dir)` (refs, templates and `scripts/load-guide.sh`) the way `check_codes` does and returns `(file name, words, line)` for each command, where the words stop at the first token that starts with `-`, `<`, `$`, a quote, a backtick or a redirect; a helper `_allowed_commands(skill_dir)` that parses the table of `## Allowed Orca commands` with `_section` into rows keyed by their words (binary dropped) with the `Run by` and `Condition` cells; and `check_orca_commands(skill_dir)` that fails with the file and command named when the section is missing, has no row or more than 12 rows, or when a found command does not start with the words of any row. Add a one-line comment `shortcut: text lint; an invoked binary held in a variable is not seen, revisit if a script ever builds the command name at run time`.

Acceptance criteria:
- `check_orca_commands(SKILL_DIR)` passes on the real skill, and a new positive test `test_every_orca_command_of_the_skill_is_in_the_allowed_table` asserts that the extraction found `("skills", "get", "orchestration")` in `scripts/load-guide.sh` and `("orchestration", "worker-start")` in `refs/start-worker.md`, so a Markdown-only scan cannot pass.
- The existing tests of the file and `check_codes` behave as before (same E- token equality), and the new code adds no module outside `tests/skills/test_coordinator_protocol.py`.
- `uv run ruff check tests/skills/test_coordinator_protocol.py` and `uv run ruff format --check tests/skills/test_coordinator_protocol.py` pass.

## Phase 3: The deny list

## Task 3: Add the contextual deny list to the command check

Depends on: Task 2

In `tests/skills/test_coordinator_protocol.py` add `check_orca_deny(skill_dir)` and call it from `check_orca_commands`. It fails, naming the file and command, in these cases only: any found command with the word `worker-stop`; any found command that starts with `terminal send`; a found `run-create` unless its table row has `Run by` equal to `coordinator` and a `Condition` cell containing the words "owner's line"; a found `task-create` or `worker-start` whose own line says a worker runs it (a module constant `WORKER_ACTOR_RE` matching forms such as "a worker runs", "the worker calls", "worker's session" before the command on that line), or whose table row has a `Run by` other than `coordinator`; and any table row whose command is on this deny list without its condition. A coordinator-side `orca orchestration worker-start` with `Run by` of `coordinator` and no worker wording on its line passes. Both binary names are normalised first, so `orca-ide worker-stop` is denied and `orca-ide orchestration worker-start` is judged like the `orca` form. Add a comment that a worker-run command is recognised only by the line wording and the table's `Run by` cell, not by runtime identity.

Acceptance criteria:
- `check_orca_deny(SKILL_DIR)` passes on the real skill, whose start-worker line and Wave 2 table row are coordinator-side `worker-start` uses.
- `src/superclaude/skills/sc-coordinator-protocol/SKILL.md` and its refs are unchanged by this task (the deny list lives only in the test file, per the table rule written in Task 1).
- `uv run ruff check tests/skills/test_coordinator_protocol.py` passes.

## Phase 4: Negative fixtures and regression run

## Task 4: Add negative-copy tests for unlisted commands, the loader, the missing table and the binary name

Depends on: Task 2

In `tests/skills/test_coordinator_protocol.py`, after the existing negative tests and using the existing `copy` fixture and `_edit_skill` helper, add tests that break one thing in the copy and assert `check_orca_commands` raises `AssertionError`: an unlisted command appended to `refs/chain.md` (for example `orca orchestration task-update`); the loader line in `scripts/load-guide.sh` changed to `orca skills list` under the same `timeout` wrapper; the loader line changed to `orca skills get other-skill`; the whole `## Allowed Orca commands` section deleted from the copy's `SKILL.md`; and a thirteenth table row added. Add tests that must pass: prose containing "Orca's" and the path `refs/orca-guide.md` added to a ref is not counted as a command; `orca-ide orchestration worker-start` added to a ref is accepted because the `orca` row lists it; `orca-ide skills list` added to a ref is rejected.

Acceptance criteria:
- Each listed negative test fails on the unmodified `check_orca_commands` only when its break is present, and each positive fixture passes.
- `uv run pytest tests/skills/test_coordinator_protocol.py -q` passes, with the existing negative tests still passing.

## Task 5: Add negative-copy tests for every deny-list entry and the legitimate worker-start, then run the neighbouring suites

Depends on: Task 3, Task 4

In `tests/skills/test_coordinator_protocol.py` add tests using the `copy` fixture that assert `check_orca_commands` raises `AssertionError` for: `orca orchestration worker-stop` appended to a ref; `orca terminal send --text x` appended to a ref; `orca orchestration run-create` appended to a ref with no table row; a `run-create` table row added with `Run by` `coordinator` and an empty `Condition`; for the `worker-stop`, `terminal send` and `run-create`-without-row copies the test also asserts that `check_orca_deny(copy)` called directly raises `AssertionError`, because the allowed-table check alone would reject those copies (B3); a line "A worker runs `orca orchestration task-create`" added to a ref (also with a table row for it); a line "The worker calls `orca orchestration worker-start`"; and a table row for `orca orchestration worker-start` with `Run by` `worker`. Add tests that must pass: a `run-create` table row with `Run by` `coordinator` and a `Condition` of "only when the owner's line names it" together with a coordinator-side use; and the unchanged real skill with the coordinator's `orca orchestration worker-start` in SKILL.md and `refs/start-worker.md`. Keep every added fixture text free of `gh` and `git` write verbs so `check_text_rules` is not tripped.

Acceptance criteria:
- `uv run pytest tests/skills/test_coordinator_protocol.py tests/skills/test_coordinator_guide_load.py tests/skills/test_coordinator_startup_contract.py tests/skills/test_coordinator_return_contract.py tests/commands/test_coordinator_command.py -q` passes.
- `uv run ruff check tests/skills/test_coordinator_protocol.py` and `uv run ruff format --check tests/skills/test_coordinator_protocol.py` pass.
- `make sync-dev` then `make verify-sync` passes, and `git status --short -- . ':(exclude).dev'` (run from the worktree root) lists only `src/superclaude/skills/sc-coordinator-protocol/SKILL.md`, `src/superclaude/skills/sc-coordinator-protocol/refs/watch.md` and `tests/skills/test_coordinator_protocol.py`, with nothing staged under `.claude` (B2).
