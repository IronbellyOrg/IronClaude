# Notes for the pull request of issue 1775, part 13

Refs IronbellyOrg/IronClaude#1775 (part 13)

## In plain words

The launch guard (the hook that refuses actions a claimed session may not take) is stopped at 5 seconds, and a stopped hook lets the command run. Some long commands took the guard far past that: one long quoted argument to `git add` took 10 seconds, and four more `git add` calls after it took 32. A refused action written in the same command then ran. The guard now checks each shell command under its own 3 second limit and refuses when it cannot finish, and the two slow steps are fast.

## Causes

- The quote scan read the command one character at a time over the whole string, which gets much slower as the string grows, and it ran again for every `git add` word.
- Taking the last part of a long word (`${w##*/}`) has the same growth.

## What changed

- `src/superclaude/hooks/scripts/launch-level-guard.sh`: for a governed Bash or Monitor command the script starts a second copy of itself under `timeout -s KILL 3`. Only the second copy's status 10 allows, 2 refuses, everything else refuses as `LL-BIG`. The quote scan reads in pieces of 512 and runs once per command; words over 1024 bytes are split. The `LL-BIG` text now also covers "could not check in time". Guard version 10.
- The plugin copy of the guard was removed on the development branch (issue 1786), so this change no longer touches it.
- `src/superclaude/skills/sc-issue-protocol/scripts/orca_worktree.py`: the claim requires version 10.
- `tests/hooks/test_launch_level_guard.py`, `tests/skills/test_issue_orca_worktree.py`: new cases and version pins; the test tool folder now links `timeout`.
- `docs/testing/release/a6-baseline.md`: moved line numbers. Four documents and the design: version and the deadline.

## Before and after (one run each, machine load 12 to 16)

| Input (W is 64,000 letters) | Before | After |
|---|---|---|
| `echo W` | 1.85 s | 0.21 s |
| `git log W` | 3.64 s | 0.25 s |
| `gh pr view W` | 3.67 s | 0.23 s |
| `git add "W"` | 10.32 s | 1.17 s |
| `git add "W` (open quote) | 9.96 s | 1.18 s |
| quoted add, four adds, forced push | 31.92 s | 1.06 s |
| `git -C W add`, forced push | 27.09 s | 3.06 s, refused as not checked |
| `W git add`, forced push | 27.09 s | 3.06 s, refused as not checked |
| 1,000 `git add` words, forced push | 10.66 s | 3.02 s, refused as not checked |

Source: `./artifacts/t2-timing-2.md` (in the task package).

## Verdicts

No command refused before is allowed now. The new refusal: a command the guard cannot finish checking within 3 seconds.

## Tests

After merging the development branch: the guard, pre-push, claim and baseline test files, 6204 passed, 1 skipped, 1 expected failure (`./artifacts/post-merge-tests.md`). One 64 KB speed case failed once in another run on a loaded machine; its inputs take about 0.06 s longer than before (`./artifacts/post-merge-large-timing.md`).

Before that merge:

- `tests/hooks`, `tests/identity`, `tests/skills` and the sync hook test: 18636 passed, 1 failed (`./artifacts/t3-tests.md`). The failure is the local sync check tripping on a leftover generated file that is not in this change; that test file passes 8 of 8 on a fresh copy of the sources (`./artifacts/t3-tests-sync-fresh.md`).
- The installer test file, run by the coordinator: 56 passed (`./artifacts/t3-note.md`).
- `make sync-dev`, `make lint`, the format check, and `make verify-sync` on a fresh copy: exit 0 (`./artifacts/t3-checks.md`).

## Installed machines

The guard is at version 10, so `superclaude install --force` is needed before a new claim passes.

## Open security item

A failed input read before the launch record is read still allows the command. This is true today and this change does not fix it.

## Known limits

- No deadline where `timeout` is not installed, or on the edit-tool and Skill-tool branches.
- On a heavily loaded machine an ordinary command may be refused because it was not checked within 3 seconds.
- Two older documents describe the size refusal without the time limit.

🤖 Generated with [Claude Code](https://claude.com/claude-code)
