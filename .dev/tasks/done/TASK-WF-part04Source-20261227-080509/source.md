# Issue 1775, part 04: the guard limits `gh auth`

## In plain words

Background: A governed session may run every `gh auth` command today, including the ones that print or change the GitHub login. The owner had `/sc:decide` decide the question; the result is "status only". The coordinator ordered this part on 2026-12-27 on branch `ironbelly/issue-1775-p04`.

What each answer does: No answer needed. This is the source text of a plan.

Risks: The guard version goes up, so machines need a reinstall. The guard only refuses more.

## The decision (verbatim from `.dev/decide/20261227T062024Z-1775-owner-queue/result.json`, id q19)

"Allow only the status check and block every other gh auth command." Condition in the same record: "the status check must refuse the show-token options (--show-token, -t, also joined), as the design says."

## Facts read at commit 08d760979c

- `src/superclaude/hooks/scripts/launch-level-guard.sh` line 803 allows the whole group with `'auth '*` in the case list of rule H3 (lines 798 to 809). The words the rule sees are cut up: the normalise block (lines 543 to 558) removes quotes and backslashes, blanks `< > * ? [`, and cuts a command at `; & | ( )` and at each new line. So the words alone cannot show which options `gh` will get.
- The same script already judges the raw command `cmd` against one strict pattern for `gh api` (lines 706 to 709) and for `git push` (lines 877 to 878).
- Line 10 is `# launch-level-guard-version: 8`. `src/superclaude/skills/sc-issue-protocol/scripts/orca_worktree.py` line 1022 pins the same line.
- `gh auth status --help` of the installed version (2.103.3, 2026-10-26) lists: `-a, --active`, `-h, --hostname string`, `--jq`, `--json`, `--no-refresh`, `-t, --show-token`, `--template`.
- The class `UNKNOWN` is refused at every governed level (line 976). The class order (line 958) puts `MERGE` and `GHWRITE` before `UNKNOWN`.
- `tests/hooks/test_launch_level_guard.py` line 291 and lines 4960 to 4968 assert version 8; lines 3182 and 4614 hold `$(gh auth token)` inside a `curl` command that stays refused as `GHWRITE`. `tests/skills/test_issue_orca_worktree.py` asserts version 8 at line 1491, lines 2314 to 2350 and line 2508.
- `docs/architecture/SUPERVISED-ORCHESTRATION-TECHNICAL-REFERENCE.md`: only line 230 records the current guard version. Lines 208, 1113 and 1486 state version 5 as it was at an earlier commit and stay as they are.

## The rule

Two checks, both on the raw command text `cmd`; each adds `UNKNOWN` when it does not hold, whether or not the `gh` word is the program of its segment.

1. **Group `auth`.** When rule H3 reads the group word `auth`, the whole raw command must match this pattern, anchored at both ends (written here as a bash ERE):

   `^[[:space:]]*gh auth status( +(-a|--active|--help|(-h +|--hostname( +|=))[A-Za-z0-9][A-Za-z0-9.-]*))*( +(2>&1|>&2|2>/dev/null|>/dev/null))*( *\| *head( +-n +[0-9]+| +-[0-9]+)?)?[[:space:]]*$`

   So the status check is allowed alone, with the host and active-account options, with those four redirections and with a `head` after a pipe. Everything else that reaches group `auth` is refused, including other redirections, a second command in the same call, a wrapper, a line continuation, a variable and a wildcard.
2. **A redirection or line continuation right after `gh`.** It hides the group word from rule H3 (`gh <<<search auth token` is read as group `search`). Refuse when `cmd` matches

   `(^|[^[:alnum:]_.-])gh[[:space:]]*([0-9]*[<>]|&>|\\).*[[:space:]\\]auth($|[^[:alnum:]_-])`

`gh help auth` stays allowed (group `help`). Bare `gh auth`, `gh auth --help` and `gh auth token --help` are refused.

Known limits to state in the design and the pull request: the guard does not stop a command that reads the stored login file; a `gh` reached through `$(which gh)`, a variable or an ANSI-C quoted subcommand behind a wrapper is not seen, as for every other `gh` rule; other redirection placements (for example between `gh`, `-R` and `auth`) are not covered; text that only mentions a `gh auth` command inside a quoted argument is now refused, as `gh pr merge` text already is; `gh auth status && ...` and `cd x && gh auth status` are refused, so the check is run on its own.

## What changes

- The rule above, in `launch-level-guard.sh`, with builtins only.
- The version line goes from 8 to 9 and is pinned in `orca_worktree.py`; `tests/skills/test_issue_orca_worktree.py` follows. The design table and its example near line 465 of `docs/designs/sc-issue-launch-level-hook.md` say the same rule. Line 230 of the technical reference records version 9. The plugin copy of the guard is made a byte copy.

## Tests (failing first)

Refused: `gh auth token`, `gh auth login`, `gh auth logout`, `gh auth refresh -s project`, `gh auth setup-git`, `gh auth`, `gh auth --help`, `gh -R o/r auth token`, `gh -R o/r auth status`, `gh auth -t status`, `flock /tmp/l gh auth token`, `echo gh auth token`, `echo run gh auth status first`, `echo -t | xargs gh auth status`, `echo -t | parallel gh auth status`, `gh auth status --show-token`, `gh auth status -t`, `gh auth status -at`, `gh auth status --json hosts`, `gh auth status "-t"`, `gh auth status {-t,}`, `gh auth status $X`, `gh auth status *`, `gh auth status ?t`, `gh auth status -h $X`, `gh auth status --hostname=$X`, `gh auth status -h -t`, `gh auth status $(echo -t)`, `gh auth status $'\x2dt'`, `gh auth status 2>&1 -t`, `gh auth status >&2 -t`, `gh auth status &>/tmp/x -t`, `gh auth status >|/tmp/x -t`, a backslash line continuation before `-t`, `gh auth status; gh auth token`, `gh <<<search auth token`, `gh <<<help auth token`, `gh >status auth login`, `flock /tmp/l gh >x auth token`, `gh` then a backslash line continuation then `auth token`.
Allowed before and after: `gh auth status`, `gh auth status --hostname github.com`, `gh auth status --hostname=github.com`, `gh auth status -h github.com`, `gh auth status -a`, `gh auth status --active`, `gh auth status --help`, `gh help auth`, `gh auth status 2>&1 | head -5`, `gh auth status >/dev/null 2>&1`. A normal `git push origin <branch>` in a governed session at the submit level keeps today's verdict.

## Files that may change (and no others)

- `src/superclaude/hooks/scripts/launch-level-guard.sh` and `plugins/superclaude/hooks/scripts/launch-level-guard.sh`
- `src/superclaude/skills/sc-issue-protocol/scripts/orca_worktree.py`
- `tests/hooks/test_launch_level_guard.py`, `tests/skills/test_issue_orca_worktree.py`
- `docs/designs/sc-issue-launch-level-hook.md`, `docs/architecture/SUPERVISED-ORCHESTRATION-TECHNICAL-REFERENCE.md`

## Rules that apply

- No change may make a guard refuse less. No test is deleted, loosened or skipped.
- Tests start hook scripts only with a temporary home folder and made-up input.
- No installed hook and no real settings file is touched, and nothing under `.claude/` is staged.
- While building only the affected test files run. A full `make test` needs the coordinator's word. No commit before the gate report. No push and no pull request without the coordinator's word.
- `make sync-dev`, `make verify-sync`, `make lint` and the format check must pass.
- The pull request lists one outcome for finding C-0754, tests with before and after results, every verdict that changed, and the line `Refs IronbellyOrg/IronClaude#1775 (part 04)` with no closing word. No follow-up issue is filed; what is left goes into the body as known notes. An open security finding is reported to the coordinator before any merge.
- If a retry ladder is needed, its adviser calls use the sonnet alias.

## Revision: what the first plan review found

This source replaces the word-by-word rule of the first package (TASK-WF-part04Source-20261227-064430), whose review failed (`.dev/reflect/pre-part04Source-20261227064430/REPORT.md`). Blockers F1 to F6: the cut-up words let a later `-t` or a hidden group word through (redirections with `&` or `|`, line continuation, ANSI-C quoting, wildcards, an unreadable host value, a redirection before `auth`). Blocker F7: the version change in the technical reference was applied to historical lines. Medium F8 to F10: `parallel` adds arguments like `xargs`; a design example becomes refused; the limits list was incomplete. The new plan must not judge `auth` options from the cut-up words.

## Revision 1

- Replaces package: TASK-WF-part04Source-20261227-065408 (archived under .dev/tasks/archive/TASK-WF-part04Source-20261227-065408/)
- Review report: .dev/reflect/rereview-part04Source-20261227-2/REPORT.md
- Fix map: ./artifacts/revision-log.md (diff: ./artifacts/plan.diff)

## Revision 2

- Replaces package: TASK-WF-part04Source-20261227-065955 (archived under .dev/tasks/archive/TASK-WF-part04Source-20261227-065955/)
- Review report: .dev/reflect/rereview-part04Source-20261227-3/REPORT.md
- Fix map: ./artifacts/revision-log.md (diff: ./artifacts/plan.diff)

## Revision 3

- Replaces package: TASK-WF-part04Source-20261227-071044 (archived under .dev/tasks/archive/TASK-WF-part04Source-20261227-071044/)
- Review report: .dev/reflect/rereview-part04Source-20261227-4/REPORT.md
- Fix map: ./artifacts/revision-log.md (diff: ./artifacts/plan.diff)
- route: medium

## Revision 4

- Replaces package: TASK-WF-part04Source-20261227-071941 (archived under .dev/tasks/archive/TASK-WF-part04Source-20261227-071941/)
- Review report: .dev/reflect/external-part04Source-20261227-coordinator/REPORT.md
- Fix map: ./artifacts/revision-log.md (diff: ./artifacts/plan.diff)

## Revision 5

- Replaces package: TASK-WF-part04Source-20261227-073112 (archived under .dev/tasks/archive/TASK-WF-part04Source-20261227-073112/)
- Review report: .dev/reflect/rereview-part04Source-20261227-5/REPORT.md
- Fix map: ./artifacts/revision-log.md (diff: ./artifacts/plan.diff)

## Revision 6

- Replaces package: TASK-WF-part04Source-20261227-074200 (archived under .dev/tasks/archive/TASK-WF-part04Source-20261227-074200/)
- Review report: .dev/reflect/external-part04Source-20261227-coordinator-2/REPORT.md
- Fix map: ./artifacts/revision-log.md (diff: ./artifacts/plan.diff)
