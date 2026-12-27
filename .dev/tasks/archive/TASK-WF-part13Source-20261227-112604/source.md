# Issue 1775, part 13: the launch-level guard must finish inside its 5 second limit on long commands

Refs IronbellyOrg/IronClaude#1775 (part 13). The approved extra part: "The slowness that exists today is approved as one more part of issue 1775 right after part 04".

## Problem

The hook `src/superclaude/hooks/scripts/launch-level-guard.sh` is stopped at 5 seconds, and a stopped hook lets the command run. A long command (the cap is 65536 bytes) can take longer than that, so any refused action written in another part of the same command would run.

## Measured causes (2026-12-27, machine load about 22 to 25, one run each, made-up input, temporary home)

1. `${w##*/}` is quadratic on a long word. It stands at three places (lines 593, 778 and 798): the word loop, the wrapper match and the git and login-program match. A 64,000 letter word takes 2.1 to 4.5 s today and 0.10 to 0.16 s with `b=$w` plus a split on `/` only when the word holds a `/`.
2. `ll_quoted_sep` reads the command one character at a time with `${s:i:1}` over the whole string, which is quadratic. A `git add` with one long quoted or escaped argument takes 6.8 to 14.6 s today. This one is over the limit on every run measured. Reading the string in pieces of 512 characters, with the quote and backslash state carried across pieces, takes 1.1 to 2.4 s.

## Required change

- Replace the three `${w##*/}` uses with a form that is linear and gives the same value for every word, including a word that ends in `/`, is `/`, or is empty.
- Make `ll_quoted_sep` linear without changing what it returns for any input, including a backslash or a quote that falls on a piece boundary.
- No verdict changes. The guard refuses exactly what it refused before.
- Guard version 9 becomes 10. The plugin script `plugins/superclaude/hooks/scripts/launch-level-guard.sh` is a byte copy. `src/superclaude/skills/sc-issue-protocol/scripts/orca_worktree.py` requires version 10. Version pins in `tests/hooks/test_launch_level_guard.py` and `tests/skills/test_issue_orca_worktree.py` follow. The design `docs/designs/sc-issue-launch-level-hook.md` and the documents that state 9 as current (`docs/architecture/SUPERVISED-ORCHESTRATION-TECHNICAL-REFERENCE.md`, `docs/developer-guide/branch-protection.md`, `docs/developer-guide/release-pipeline.md`, `docs/user-guide/freshness-hooks.md`) follow.
- If a change moves a line listed in `docs/testing/release/a6-baseline.md`, that list follows. `tests/skills/test_release_testing_baselines.py` must pass.

## Tests

- Tests first. Timed cases in the existing speed test style (limit `LARGE_LIMIT_S`, 3.5 s) for: a 64,000 letter word alone and after `git` and `gh`; a `git add` with a long quoted, a long escaped and a long unclosed argument.
- Cases that pin what `ll_quoted_sep` returns when a quote, a backslash or a separator sits at and across a 512 character boundary.
- The whole guard test file and the files part 04 ran.

## Out of scope and known

- A command of about 21,000 separate `gh` words takes about 3 to 4 s on a loaded machine: under the limit with a small margin, not changed here.
- No time budget or self-stop inside the guard is added here.
- Never edit, disable or reinstall an installed hook. Never weaken a guard or a test.
