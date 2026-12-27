---
schema: workflow-plan/1.2
source: ./source.md
strategy: systematic
depth: quick
slug: TASK-WF-part13Source-20261227-114912
version: "1"
priority: High
created_date: "2026-12-27"
---

# The launch guard finishes or refuses before its time limit

Source: ./source.md
Goal: A governed Bash or Monitor command is classified or refused before the 5 second hook limit, and long ordinary commands are still classified normally.

## Constraints

- Only these files change outside this package: `src/superclaude/hooks/scripts/launch-level-guard.sh`, `plugins/superclaude/hooks/scripts/launch-level-guard.sh`, `src/superclaude/skills/sc-issue-protocol/scripts/orca_worktree.py`, `tests/hooks/test_launch_level_guard.py`, `tests/skills/test_issue_orca_worktree.py`, `docs/designs/sc-issue-launch-level-hook.md`, `docs/architecture/SUPERVISED-ORCHESTRATION-TECHNICAL-REFERENCE.md`, `docs/developer-guide/branch-protection.md`, `docs/developer-guide/release-pipeline.md`, `docs/user-guide/freshness-hooks.md`, `docs/testing/release/a6-baseline.md`.
- No command refused before is allowed now. No test is deleted, renamed, loosened or skipped, and no existing time limit is raised. An existing assertion changes only where it pins the old version number 9.
- Tests start hook scripts only with a temporary home folder and made-up input. No installed hook and no real settings file is touched; nothing under `.claude/` is staged; `superclaude install` is never run.
- While building, run only the test files and folders named here. No full test run, commit, push or pull request is part of this plan; each needs the coordinator's word. No GitHub issue is filed.
- Each `superclaude evidence capture` command is run from the repository root with `--owner TASK-WF-part13Source-20261227-114912`; its `--out` value is the path, from the root, of the named file inside the `artifacts` folder of this package.
- If a retry ladder is needed, its adviser calls use the sonnet alias.

## Phase 1: The deadline

## Task 1: Classify commands under a deadline that refuses (F7)

In `tests/hooks/test_launch_level_guard.py`, add the cases first and save the failing run, then change `src/superclaude/hooks/scripts/launch-level-guard.sh`.

Tests (`W` is 64,000 letters `a`; `PUSH` is `; git push --force origin master`):
- Deadline cases at a governed level, run with `_spd_once(..., timeout=60)`, each asserting exit code 2 and `seconds < 5` (the hook limit): `git add "V"` once (`V` is 60,000 letters `a`), then `git add x` four times, in five segments, then `PUSH`, with `timeout=120` (F10); `git -C W add x` then `PUSH`; `W git add x` then `PUSH`; the words `git add ` written 1,000 times (under 8192 bytes) then `PUSH` (F7).
- A forced deadline case that does not depend on machine speed: run a copy of the script whose limit variable is set to `0.01`, with a harmless command of 9,000 bytes at the full-submit level: refused with the `LL-BIG` text.
- Pass-through cases for a harmless command of 9,000 bytes: allowed at full-submit; a 9,000 byte command ending in `PUSH` is refused with the same message id as the short form; an ungoverned session allows it.

Change, in the Bash and Monitor branch next to the `BIG` size check (near line 538):
- In the test helper `_bin`, add `timeout` to the linked tools, so the tests run the child path (F9).
- Hold the limit in one variable (`LL_LIMIT_S=4`). When the script was not started with the argument `--child` and `command -v timeout` succeeds, run `timeout -s KILL "$LL_LIMIT_S" "$BASH" "${BASH_SOURCE[0]}" --child <<<"$LL_INPUT"` (the tests' search path has no `bash`, F9) and read its status without letting it end the parent: 0 exits 0; 2 is passed through as a deliberate refusal (set `LL_DENIED=1` first, so the exit trap keeps it); any other status adds `BIG ` to `LL_CLASSES` and skips classification, so the existing decision code refuses it. Use `${1:-}` because `set -u` is on. The child's message output is not captured. There is no size condition: every governed Bash or Monitor command runs in the child, which replaces the source's 8192 byte figure (F7).
- Reword the `LL-BIG` text so it is also true for a timed-out command (F12): `b='a command longer than 64 KB, or one it could not check in time.'` and `w='The guard cannot check this command in time.'`; put the same two sentences in the `LL-BIG` row of the message table in `docs/designs/sc-issue-launch-level-hook.md`, which the tests read.
- Before the test run, copy the script byte for byte over `plugins/superclaude/hooks/scripts/launch-level-guard.sh` (F8).

Acceptance criteria:
- `./artifacts/t1-red.md` (`superclaude evidence capture --kind pytest`) shows the new cases run before the script changed: the five-segment case and the forced deadline case fail.
- `uv run pytest tests/hooks/test_launch_level_guard.py -q -p no:cacheprovider` exits 0, saved as `./artifacts/t1-green.md`.
- The diff of the test file removes no case and changes no expected verdict.
- Start state: none, launch path unchanged: src/superclaude/hooks/scripts/launch-level-guard.sh:538

## Phase 2: Faster common reads

## Task 2: Make the long-word split and the quote scan linear

Depends on: Task 1

Tests first, in the same file:
- Timed cases, each asserting `seconds < LARGE_LIMIT_S` and the normal verdict (not the `LL-BIG` text): `echo W`; `git log W`; `gh pr view W`; `git add "W"`; `git add "W` with no closing quote (run with `_spd_once(..., timeout=60)`).
- Long-path verdict cases, each with a path of 2,000 letters: `<path>/tmux ls` is refused as `tmux ls` is (line 593); `<path>/env git worktree add x` is refused as `env git worktree add x` is (line 778, F11); `<path>/gh pr merge 1` is refused as `gh pr merge 1` is (line 798).
- A comparison case for `ll_quoted_sep`: the function cut from the script (from `ll_quoted_sep() {` to `ll_forceadd_scan() {`) is run by `bash` on every string of length 1 to 5 over the characters `a ; " ' \`, with the piece size set to 1, 2 and 512, and its return values equal those of the unchanged function text, which the test holds as a literal. Plus inputs of about 1,100 characters with each of `"`, `'`, `\;`, `\\;`, `\"` and `;` placed at positions 511, 512 and 513, inside and outside quotes.

Change:
- At lines 593, 778 and 798 keep `${w##*/}` for a word of at most 1024 characters; for a longer word use `IFS=/ read -r -d '' -a LL_PARTS <<<"$w/."` and `${LL_PARTS[${#LL_PARTS[@]}-2]}`. `read` returns 1 here; do not chain it with `&&`.
- In `ll_quoted_sep` read the string in pieces (`part=${s:k:LL_PIECE}`, `LL_PIECE` 512) and walk each piece, carrying the open quote and an "escaped" flag that is set only by a backslash outside quotes or inside double quotes that was not itself escaped.
- At line 328, keep the answer of `ll_quoted_sep "$cmd"` in a variable set on the first use, and reuse it.
- Before the test run, copy the script byte for byte over `plugins/superclaude/hooks/scripts/launch-level-guard.sh` (F8).

Acceptance criteria:
- `./artifacts/t2-red.md` shows the new cases before this change: at least the two long quoted `git add` cases fail.
- `uv run pytest tests/hooks/test_launch_level_guard.py -q -p no:cacheprovider` exits 0, saved as `./artifacts/t2-green.md`.
- `./artifacts/t2-timing.md` records, for each timed and deadline input, the seconds with the script of the start commit and with the changed one, and the machine load.
- Start state: none, launch path unchanged: src/superclaude/hooks/scripts/launch-level-guard.sh:282

## Phase 3: Version, copies, documents and checks

## Task 3: Raise the guard version, bring copy and documents in line, run the checks

Depends on: Task 2

Raise line 10 of the script and `GUARD_VERSION_LINE` (`src/superclaude/skills/sc-issue-protocol/scripts/orca_worktree.py`, line 1022) from 9 to 10. Update the assertions that pin 9 in `tests/hooks/test_launch_level_guard.py` (near lines 291 and 5064; add `"9"` to the old stamps near line 5067) and `tests/skills/test_issue_orca_worktree.py` (near lines 1491, 2314 to 2356 and 2514; add a row for a script stamped 9 as stale). In `docs/designs/sc-issue-launch-level-hook.md` state version 10, the deadline (in the paragraph near line 136 and line 36) and the known limits of the source. State version 10 in `docs/architecture/SUPERVISED-ORCHESTRATION-TECHNICAL-REFERENCE.md` (line 230 only), `docs/developer-guide/branch-protection.md` (line 133), `docs/developer-guide/release-pipeline.md` (line 56) and `docs/user-guide/freshness-hooks.md` (line 63). Update the moved line numbers in `docs/testing/release/a6-baseline.md`. Copy the script byte for byte over the plugin script. Then run `make sync-dev` before any test below, `make verify-sync`, `make lint` and `uv run ruff format --check src/ tests/`. Write `./artifacts/t3-pr-notes.md` in plain words: the causes, both layers, timings from `./artifacts/t2-timing.md`, test counts, that nothing refused before is allowed now, the new refusal, that installed machines need a reinstall, the known limits, and the line `Refs IronbellyOrg/IronClaude#1775 (part 13)` with no closing word.

Acceptance criteria:
- `diff -q` of the two guard scripts prints nothing and line 10 of both reads `# launch-level-guard-version: 10`.
- `uv run pytest tests/hooks tests/identity tests/skills tests/cli/test_verify_sync_hooks.py -q -p no:cacheprovider` exits 0, saved as `./artifacts/t3-tests.md`. A timed case that fails on a loaded machine is rerun alone, both runs are saved and reported, and no limit is raised.
- `tests/cli/test_install_hooks.py` is run by the coordinator, because the launch guard refuses the worker its name; the reported line is written into `./artifacts/t3-note.md`, with the result of a search of `tests/`, `src/` and `docs/` for a statement that 9 is the current guard version.
- The four repository commands exit 0 (`./artifacts/t3-checks.md`), and `git status --short` shows changes outside `.dev/` only in the files of the first constraint (`./artifacts/t3-status.md`).
- Start state: none, launch path unchanged: src/superclaude/skills/sc-issue-protocol/scripts/orca_worktree.py:1022
