---
schema: workflow-plan/1.2
source: ./source.md
strategy: systematic
depth: quick
slug: TASK-WF-part04Source-20261227-074200
version: "1"
priority: Medium
created_date: "2026-12-27"
---

# The launch guard limits `gh auth` to the status check

Source: ./source.md
Goal: A governed session can run the plain `gh auth status` check; every other `gh auth` command, and the forms that could hide an option or the group word are refused, apart from the source's known limits and those added in Task 1 (F15, F21).

## Constraints

- Only these files change outside this package: `src/superclaude/hooks/scripts/launch-level-guard.sh`, `plugins/superclaude/hooks/scripts/launch-level-guard.sh`, `src/superclaude/skills/sc-issue-protocol/scripts/orca_worktree.py`, `tests/hooks/test_launch_level_guard.py`, `tests/skills/test_issue_orca_worktree.py`, `docs/designs/sc-issue-launch-level-hook.md`, `docs/architecture/SUPERVISED-ORCHESTRATION-TECHNICAL-REFERENCE.md`, `docs/developer-guide/branch-protection.md`, `docs/developer-guide/release-pipeline.md`, `docs/user-guide/freshness-hooks.md` (F28).
- No change may make the guard refuse less. No test is deleted, loosened or skipped. An existing assertion changes only where it pins the old version number 8.
- Tests start hook scripts only with a temporary home folder and made-up input. No installed hook and no real settings file is touched; nothing under `.claude/` is staged; `superclaude install` is never run.
- While building, run only the named test files. No full test run, commit, push or pull request is part of this plan; each needs the coordinator's word. No GitHub issue is filed.
- Each `superclaude evidence capture` command is run from the repository root with `--owner TASK-WF-part04Source-20261227-073112` (F29); its `--out` value is the path, from the root, of the named file inside the `artifacts` folder of this package.
- If a retry ladder is needed, its adviser calls use the sonnet alias.
- Where this plan states the second check, the added refused commands and the added known limits, the plan replaces the source's (F21).

## Phase 1: The guard rule

## Task 1: Judge `gh auth` commands on the raw command

In `tests/hooks/test_launch_level_guard.py`, add the cases first, in the style of the neighbouring `gh` named cases (`GH_NAMED`, ending near line 3197, run by `test_gh_named_cases` near line 3208) and of the allowed list near line 2909. The refused and allowed commands are the two lists of the source section "Tests (failing first)"; write every one, and every added refused command below (F21). Run them and save the failing run. Then change `src/superclaude/hooks/scripts/launch-level-guard.sh` exactly as the source section "The rule" says, except that its second check is the one stated below (F21), with shell builtins only and the patterns held in variables (F27):

- in rule H3 (the `case "$LL_GG $LL_GA"` block, lines 798 to 809) take `'auth '*` out of the allowing arm at line 803 and give the group its own arm, placed before the `*' view' | ... | *' status'` arm, which adds `UNKNOWN` unless the raw command `cmd` matches the first pattern, without the command-position exception of line 808;
- add the second check (redirection, brace or line continuation right after `gh`, on the cleaned copy `C` of `cmd` stated below (F21); F15, F16, F17) where the raw command is already judged for `gh` commands (near lines 706 to 709, under the flag that says a `gh` word is present), so it runs although rule H3 reads another group word. This replaces the source's second check (check 2 of "The rule") and reads (F21):
  - Make the copy `C` of `cmd`: first `C=${cmd//$'\\\n'/ < }` (each backslash followed by a new line becomes space, `<`, space); then `C=${C//[\"\'\\\$]/}` (every double quote, single quote, backslash and dollar sign is removed). These are the only `${s//...}` replacements run over the command text.
  - Only when `C` holds both texts `gh` and `auth` (`[[ $C == *gh* && $C == *auth* ]]`), run two steps and refuse (add `UNKNOWN`) when both match (F27). Step 1: `[[ $C =~ (^|[^[:alnum:]_.-])gh[[:space:]]*([0-9]*[<>]|&>|[{])(.*) ]]`. Step 2: `rest=${BASH_REMATCH[3]}` (F30; no `${...#...}` removal is used), then `[[ $rest =~ [[:space:]<>{},]auth($|[^[:alnum:]_-]) ]]`, so the character before `auth` stands after the step 1 match.

Added refused commands (F21): `gh <<<search "auth" token`, `gh <<<search 'auth' token`, `gh <<<search a\uth token`, `"gh" <<<search auth token`, `gh'' >status auth login`, `g\h <<<search auth token`, `gh {search}>/dev/null auth token`, `gh {,}<<<search auth token`, `gh <<<search $'auth' token`, and `flock /tmp/l "gh"` then a backslash line continuation then `auth token`. Also refused (F22): `gh <<<search {auth,token}` and `gh {search}>/dev/null {auth,token}`.

Timed test, in the style of `test_speed_governed` (near line 1290), at a governed level, each case within that file's speed limit `LARGE_LIMIT_S` (F27): (a) `echo `, then `=gh >` repeated to about 64,000 characters, then `; git push --force origin master`, refused; (b) the same with ` auth` before the `; git push` part, refused (F31); (c) `echo `, then `aa ` repeated to about 64,000 characters, then ` gh >x auth`, refused (F30); (d) `gh pr view ` followed by about 64,000 quote characters, exit code 0 (F31). Before the change, case (c) is seen to be allowed, not refused (F30); the results of the other cases are recorded before and after the change (F31).

Added known limits, for the design and the pull request notes (F21, F22): a subcommand word pieced together by braces or a variable after a redirection, or written with `$'..'` escape codes behind a wrapper or after a redirection is not seen; nor is a `gh` word built by braces before a redirection (F24).

Update the comment above each changed block, and name the second check's `${s//...}` exception in the comment at lines 534 to 535, which says none is run (F16, F21).

Acceptance criteria:
- `./artifacts/t1-red.md` (`superclaude evidence capture --kind pytest`) shows the new cases run before the script changed, with the newly refused cases failing and the allowed cases passing.
- `uv run pytest tests/hooks/test_launch_level_guard.py -q -p no:cacheprovider` exits 0 after the change, saved as `./artifacts/t1-green.md`; every command of the two source lists and of Task 1's added list is in the file and passes (F21).
- A normal `git push origin <branch>` at the submit level keeps today's verdict: the existing push cases pass unchanged, and the diff of the test file removes no case and changes no expected verdict.
- The two existing commands that hold `$(gh auth token)` inside `curl` (near lines 3182 and 4614) still pass with their expected id `GHWRITE`.
- Callers that run `gh auth status` through a governed shell (`src/superclaude/skills/sc-release-testing-protocol/scripts/preflight.sh` lines 11 and 41, and the skill steps under `src/superclaude/skills/` that say `gh auth status`) are read; any step that chains it with another command or adds an option outside the pattern is listed in `./artifacts/t1-note.md`.
- Start state: none, launch path unchanged: src/superclaude/hooks/scripts/launch-level-guard.sh:803

## Phase 2: Version, copies and documents

## Task 2: Raise the guard version and bring the copy and the documents in line

Depends on: Task 1

Raise `# launch-level-guard-version: 8` (line 10 of the script) to 9 and `GUARD_VERSION_LINE` in `src/superclaude/skills/sc-issue-protocol/scripts/orca_worktree.py` (line 1022) to the same line. Update the assertions that pin 8: `tests/hooks/test_launch_level_guard.py` near line 291 and lines 4960 to 4968 (add `"8"` to the tuple of old stamps), and `tests/skills/test_issue_orca_worktree.py` near line 1491, lines 2314 to 2350 (add a row for a script stamped 8 as stale) and line 2508. In `docs/designs/sc-issue-launch-level-hook.md`: the H3 sentence of the paragraph that starts "**gh (FR-L-35 to FR-L-39).**" (line 174) takes `auth` out of the no-class group and states check 1 of the source and the second check of Task 1 (F21); the example near line 465 that would now be refused is updated to say so; line 136 names the exception of Task 1's second check (F16, F21); the new version and the known limits, Task 1's added ones included (F21), are recorded where that document records versions and limits. In `docs/architecture/SUPERVISED-ORCHESTRATION-TECHNICAL-REFERENCE.md`, change line 230 only, the line that records the current guard version; lines 208, 1113 and 1486 describe an earlier commit and stay. `docs/developer-guide/branch-protection.md` (line 133), `docs/developer-guide/release-pipeline.md` (line 56) and `docs/user-guide/freshness-hooks.md` (line 63) each state the current guard version: change it to 9 (F28). Last, copy the script byte for byte over `plugins/superclaude/hooks/scripts/launch-level-guard.sh`.

Acceptance criteria:
- `diff -q` of the two guard scripts prints nothing, and line 10 of both reads `# launch-level-guard-version: 9`.
- `uv run pytest tests/hooks/test_launch_level_guard.py tests/skills/test_issue_orca_worktree.py tests/hooks/test_launch_level_guard_registration.py tests/hooks/test_launch_level_guard_with_identity.py tests/hooks/test_launch_level_guard_l2_tokens.py tests/hooks/test_launch_level_guard_worker.py tests/hooks/test_launch_level_guard_speed.py tests/cli/test_install_hooks.py -q -p no:cacheprovider` exits 0, saved as `./artifacts/t2-green.md`; the last three files are run only, not changed (F29).
- A search of `tests/`, `src/` and `docs/` finds no place that still states 8 as the current guard version (F28); the search result is written into `./artifacts/t2-note.md`.
- The design table and the tests state the same rule.
- Start state: none, launch path unchanged: src/superclaude/skills/sc-issue-protocol/scripts/orca_worktree.py:1022

## Phase 3: Checks and notes

## Task 3: Run the repository checks and write the pull request notes

Depends on: Task 2

Run `make sync-dev`, `make verify-sync`, `make lint` and `uv run ruff format --check src/ tests/`. Write `./artifacts/t3-pr-notes.md` in plain words: what changed in each file; one outcome line for finding C-0754; the tests with results before (`./artifacts/t1-red.md`) and after (`./artifacts/t1-green.md`, `./artifacts/t2-green.md`), with counts; every verdict that changed (the newly refused commands, including the status check when chained with another command); that no command is allowed that was refused before; that installed machines need a reinstall for the new guard; every known limit of the source and every one added in Task 1 (F21); the rule that an open security finding is reported to the coordinator before any merge; the line `Refs IronbellyOrg/IronClaude#1775 (part 04)` and no closing word with the issue number; no follow-up issue, anything left open listed as a known note.

Acceptance criteria:
- The four commands exit 0; their results are saved as `./artifacts/t3-checks.md`.
- `./artifacts/t3-pr-notes.md` exists and holds each item above; every count in it equals the count in the evidence file it names.
- `git status --short` shows changes outside `.dev/` only in the files of the first constraint; the output is saved as `./artifacts/t3-status.md`.
