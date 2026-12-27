# Notes for the pull request of issue 1775, part 04

Refs IronbellyOrg/IronClaude#1775 (part 04)

No closing word is used with the issue number: the issue stays open for its other parts.

## In plain words

A session started by `/sc:issue --claim` runs under a guard, a hook that refuses some commands. It let such a session run every `gh auth` command (the GitHub login commands), including the ones that print or change the login. It now allows only the plain status check. The guard version goes from 8 to 9, so machines need a reinstall (`superclaude install --force`) before a new claim passes.

## What changed in each file

- `src/superclaude/hooks/scripts/launch-level-guard.sh`: the `gh auth` group is allowed only when the whole command is the status check; a second check refuses a redirection, brace or line continuation right after `gh` that would hide the word `auth`; version 9.
- `plugins/superclaude/hooks/scripts/launch-level-guard.sh`: byte copy.
- `src/superclaude/skills/sc-issue-protocol/scripts/orca_worktree.py`: the claim now requires version 9.
- `tests/hooks/test_launch_level_guard.py`: 62 commands at four levels, six timed cases on long input, version pins.
- `tests/skills/test_issue_orca_worktree.py`: version pins, and a script stamped 8 is refused as stale.
- `docs/designs/sc-issue-launch-level-hook.md`: the rule, version 9, the limits (R21) and one example.
- `docs/architecture/SUPERVISED-ORCHESTRATION-TECHNICAL-REFERENCE.md`, `docs/developer-guide/branch-protection.md`, `docs/developer-guide/release-pipeline.md`, `docs/user-guide/freshness-hooks.md`: the version number.

## Finding

- C-0754 (a governed session may run every `gh auth` command): only the status check is allowed now.

## Verdicts that changed

Every change is from allowed to refused. Nothing that was refused before is allowed now.

- Allowed still: `gh auth status`, alone or with `-a`, `--active`, `--help`, `-h <host>`, `--hostname <host>` or `--hostname=<host>`, with `2>&1`, `>&2`, `2>/dev/null` or `>/dev/null`, and with a pipe into `head`, `head -n N` or `head -N`; and `gh help auth`.
- Refused now: every other `gh auth` command, including `token`, `login`, `logout`, `refresh`, `setup-git`, bare `gh auth`, `gh auth --help`; the status check with `-t`, `--show-token`, `--json`, a variable or a wildcard; the status check chained with another command (`gh auth status && ...`, `cd x && gh auth status`) or behind a wrapper; and text that only mentions such a command inside another command, such as a commit message.
- Refused now too, although no `gh auth` command runs: a command where a `gh` word is followed directly by a redirection, a brace or a line continuation and the word `auth` stands anywhere later, for example `which gh > /tmp/w; echo 'auth notes'`.

## Tests, before and after

| What | Before the change | After |
|---|---|---|
| New cases (`-k gh_auth`) | 205 failed, 49 passed (`./artifacts/t1-red.md`) | 254 passed, part of the runs below |
| `tests/hooks/test_launch_level_guard.py`, whole file | not run before | 4917 passed (`./artifacts/t1-green.md`) |
| Seven guard and claim test files | not run before | 5763 passed (`./artifacts/t2-green.md`) |
| The installer test file (run by the coordinator, the guard refuses the worker its name) | not run before | 56 passed (`./artifacts/t2-note.md`) |

`make sync-dev`, `make verify-sync`, `make lint` and the format check end with exit status 0 (`./artifacts/t3-checks.md`). The full test suite was not run locally; the pull request checks are the full gate.

On a busy machine (load 25 to 50) some 64 KB speed cases exceeded their 3.5 second limit. Timed afterwards in a separate run on two of those inputs, the committed guard and the changed one took the same time (`./artifacts/t2-speed-compare.md`). The new timed cases are of the same kind and can fail on such a machine.

## Known notes

- Not seen by the new rule: a command that reads the stored login file; a `gh` reached through `$(which gh)` or a variable; some `gh` words built by braces (`g{h..h} auth token` is not seen); a subcommand word pieced together by braces or a variable after a redirection, or written with `$'..'` escape codes behind a wrapper or after a redirection; redirections placed between `gh`, `-R` and `auth`.
- The two new text replacements have a timed case for quote characters only.
- The design says "a pipe into `head`"; the guard accepts `head`, `head -n N` and `head -N` only.
- The same design paragraph says "versions 6 to 8" are at its end; version 9 is described there too.

## Security item that exists today and is not changed here

On one very long word (64,000 letters) the guard is slow, both before this change and after: on a loaded machine the committed and the changed guard each had a median near 2.3 seconds, with single runs of 3.7 and 4.1 seconds (`./artifacts/t3-slow-word.md`). During planning, on a more loaded machine, single runs went over 5 seconds; that output was not saved. The live hook is stopped at 5 seconds, and a stopped hook lets the command run. It is ordered as the next part of issue 1775.

A security finding left open is reported to the coordinator before any merge. No follow-up issue is filed.
