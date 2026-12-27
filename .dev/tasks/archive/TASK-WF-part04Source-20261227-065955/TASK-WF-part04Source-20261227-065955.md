---
schema: workflow-plan/1.2
source: ./source.md
strategy: systematic
depth: quick
slug: TASK-WF-part04Source-20261227-065955
version: "1"
priority: Medium
created_date: "2026-12-27"
---

# The launch guard limits `gh auth` to the status check

Source: ./source.md
Goal: A governed session can run the plain `gh auth status` check; every other `gh auth` command, and the forms that could hide an option or the group word are refused, apart from the source's known limits (F15).

## Constraints

- Only these files change outside this package: `src/superclaude/hooks/scripts/launch-level-guard.sh`, `plugins/superclaude/hooks/scripts/launch-level-guard.sh`, `src/superclaude/skills/sc-issue-protocol/scripts/orca_worktree.py`, `tests/hooks/test_launch_level_guard.py`, `tests/skills/test_issue_orca_worktree.py`, `docs/designs/sc-issue-launch-level-hook.md`, `docs/architecture/SUPERVISED-ORCHESTRATION-TECHNICAL-REFERENCE.md`.
- No change may make the guard refuse less. No test is deleted, loosened or skipped. An existing assertion changes only where it pins the old version number 8.
- Tests start hook scripts only with a temporary home folder and made-up input. No installed hook and no real settings file is touched; nothing under `.claude/` is staged; `superclaude install` is never run.
- While building, run only the named test files. No full test run, commit, push or pull request is part of this plan; each needs the coordinator's word. No GitHub issue is filed.
- Each `superclaude evidence capture` command is run from the repository root with `--owner TASK-WF-part04Source-20261227-065408`; its `--out` value is the path, from the root, of the named file inside the `artifacts` folder of this package.
- If a retry ladder is needed, its adviser calls use the sonnet alias.

## Phase 1: The guard rule

## Task 1: Judge `gh auth` commands on the raw command

In `tests/hooks/test_launch_level_guard.py`, add the cases first, in the style of the neighbouring `gh` named cases (`GH_NAMED`, ending near line 3197, run by `test_gh_named_cases` near line 3208) and of the allowed list near line 2909. The refused and allowed commands are the two lists of the source section "Tests (failing first)"; write every one. Run them and save the failing run. Then change `src/superclaude/hooks/scripts/launch-level-guard.sh` exactly as the source section "The rule" says, with shell builtins only and the two patterns held in variables:

- in rule H3 (the `case "$LL_GG $LL_GA"` block, lines 798 to 809) take `'auth '*` out of the allowing arm at line 803 and give the group its own arm, placed before the `*' view' | ... | *' status'` arm, which adds `UNKNOWN` unless the raw command `cmd` matches the first pattern, without the command-position exception of line 808;
- add the second check (redirection, brace or line continuation right after `gh`, on the source's cleaned copy of `cmd`; F15, F16, F17) where the raw command is already judged for `gh` commands (near lines 706 to 709, under the flag that says a `gh` word is present), so it runs although rule H3 reads another group word.

Update the comment above each changed block, and name the source's `${s//...}` exception in the comment at lines 534 to 535 (F16).

Acceptance criteria:
- `./artifacts/t1-red.md` (`superclaude evidence capture --kind pytest`) shows the new cases run before the script changed, with the newly refused cases failing and the allowed cases passing.
- `uv run pytest tests/hooks/test_launch_level_guard.py -q -p no:cacheprovider` exits 0 after the change, saved as `./artifacts/t1-green.md`; every command of the two source lists is in the file and passes.
- A normal `git push origin <branch>` at the submit level keeps today's verdict: the existing push cases pass unchanged, and the diff of the test file removes no case and changes no expected verdict.
- The two existing commands that hold `$(gh auth token)` inside `curl` (near lines 3182 and 4614) still pass with their expected id `GHWRITE`.
- Callers that run `gh auth status` through a governed shell (`src/superclaude/skills/sc-release-testing-protocol/scripts/preflight.sh` lines 11 and 41, and the skill steps under `src/superclaude/skills/` that say `gh auth status`) are read; any step that chains it with another command or adds an option outside the pattern is listed in `./artifacts/t1-note.md`.
- Start state: none, launch path unchanged: src/superclaude/hooks/scripts/launch-level-guard.sh:803

## Phase 2: Version, copies and documents

## Task 2: Raise the guard version and bring the copy and the documents in line

Depends on: Task 1

Raise `# launch-level-guard-version: 8` (line 10 of the script) to 9 and `GUARD_VERSION_LINE` in `src/superclaude/skills/sc-issue-protocol/scripts/orca_worktree.py` (line 1022) to the same line. Update the assertions that pin 8: `tests/hooks/test_launch_level_guard.py` near line 291 and lines 4960 to 4968 (add `"8"` to the tuple of old stamps), and `tests/skills/test_issue_orca_worktree.py` near line 1491, lines 2314 to 2350 (add a row for a script stamped 8 as stale) and line 2508. In `docs/designs/sc-issue-launch-level-hook.md`: the H3 sentence of the paragraph that starts "**gh (FR-L-35 to FR-L-39).**" (line 174) takes `auth` out of the no-class group and states both checks of the source; the example near line 465 that would now be refused is updated to say so; line 136 names the same exception (F16); the new version and the known limits are recorded where that document records versions and limits. In `docs/architecture/SUPERVISED-ORCHESTRATION-TECHNICAL-REFERENCE.md`, change line 230 only, the line that records the current guard version; lines 208, 1113 and 1486 describe an earlier commit and stay. Last, copy the script byte for byte over `plugins/superclaude/hooks/scripts/launch-level-guard.sh`.

Acceptance criteria:
- `diff -q` of the two guard scripts prints nothing, and line 10 of both reads `# launch-level-guard-version: 9`.
- `uv run pytest tests/hooks/test_launch_level_guard.py tests/skills/test_issue_orca_worktree.py tests/hooks/test_launch_level_guard_registration.py tests/hooks/test_launch_level_guard_with_identity.py tests/hooks/test_launch_level_guard_l2_tokens.py -q -p no:cacheprovider` exits 0, saved as `./artifacts/t2-green.md`.
- A search of `tests/`, `src/` and the two documents finds no place that still states 8 as the current guard version; the search result is written into `./artifacts/t2-note.md`.
- The design table and the tests state the same rule.
- Start state: none, launch path unchanged: src/superclaude/skills/sc-issue-protocol/scripts/orca_worktree.py:1022

## Phase 3: Checks and notes

## Task 3: Run the repository checks and write the pull request notes

Depends on: Task 2

Run `make sync-dev`, `make verify-sync`, `make lint` and `uv run ruff format --check src/ tests/`. Write `./artifacts/t3-pr-notes.md` in plain words: what changed in each file; one outcome line for finding C-0754; the tests with results before (`./artifacts/t1-red.md`) and after (`./artifacts/t1-green.md`, `./artifacts/t2-green.md`), with counts; every verdict that changed (the newly refused commands, including the status check when chained with another command); that no command is allowed that was refused before; that installed machines need a reinstall for the new guard; every known limit of the source; the rule that an open security finding is reported to the coordinator before any merge; the line `Refs IronbellyOrg/IronClaude#1775 (part 04)` and no closing word with the issue number; no follow-up issue, anything left open listed as a known note.

Acceptance criteria:
- The four commands exit 0; their results are saved as `./artifacts/t3-checks.md`.
- `./artifacts/t3-pr-notes.md` exists and holds each item above; every count in it equals the count in the evidence file it names.
- `git status --short` shows changes outside `.dev/` only in the files of the first constraint; the output is saved as `./artifacts/t3-status.md`.
