# Issue 1775, part 04: the guard limits `gh auth`

## In plain words

Background: A governed session may run every `gh auth` command today, including the ones that print or change the GitHub login. The owner had `/sc:decide` decide the question; the result is "status only". The coordinator ordered this part on 2026-12-27 on branch `ironbelly/issue-1775-p04`.

What each answer does: No answer needed. This is the source text of a plan.

Risks: The guard version goes up, so machines need a reinstall. The guard only refuses more.

## The decision (verbatim from `.dev/decide/20261227T062024Z-1775-owner-queue/result.json`, id q19)

"Allow only the status check and block every other gh auth command." Condition in the same record: "the status check must refuse the show-token options (--show-token, -t, also joined), as the design says."

## Facts read at commit 08d760979c

- `src/superclaude/hooks/scripts/launch-level-guard.sh` line 803 allows the whole group with `'auth '*` in the case list of rule H3 (lines 798 to 809). `LL_GG` is the group word and `LL_GA` the next non-option word; `-R`/`--repo` values are skipped; `--help`/`--version` set `LL_HV`. A `gh` word anywhere in a segment is checked (lines 776 to 822), so a wrapper such as `flock /tmp/l gh auth token` reaches the rule.
- Line 10 is `# launch-level-guard-version: 8`. `src/superclaude/skills/sc-issue-protocol/scripts/orca_worktree.py` line 1022 pins the same line.
- `gh auth status --help` of the installed version (2.103.3, 2026-10-26) lists: `-a, --active`, `-h, --hostname string`, `--jq`, `--json`, `--no-refresh`, `-t, --show-token`, `--template`.
- `tests/hooks/test_launch_level_guard.py` line 2909 already has `gh auth status` as an allowed command.
- The design table is rule H3 in section 5.1 of `docs/designs/sc-issue-launch-level-hook.md`.

- Observed on 2026-12-27 by running only the guard's normalise block on made-up text: quotes, backslashes and braces are removed before the rule sees the words (`"-t"`, `-\t`, `{-t,}` and `$'-t'` all arrive as `-t`); `$(...)` and backticks leave a bare `$` word in the first segment; a redirection drops its operator and keeps the target or the descriptor number as a plain word (`gh auth status 2>&1 | head` arrives as `gh auth status 2`); `<(...)` leaves no word.
- The class `UNKNOWN` is refused at every governed level (line 976). The class order (line 958) puts `MERGE` and `GHWRITE` before `UNKNOWN`.
- `tests/hooks/test_launch_level_guard.py` line 291 and lines 4960 to 4968 assert version 8; lines 3182 and 4614 hold `$(gh auth token)` inside a `curl` command that stays refused as `GHWRITE`. `tests/skills/test_issue_orca_worktree.py` asserts version 8 at line 1491, lines 2314 to 2350 and line 2508.

## The rule (words as the guard sees them)

For a `gh` word whose group word is `auth` (rule H3), whether or not that `gh` word is the segment's program, allow only when all of these hold, else add `UNKNOWN`:

- the word right after `gh` is `auth` and the next is `status` (so `gh -R o/r auth status` and `gh auth -t status` are refused);
- no earlier word of the segment has the base name `xargs` (it appends words the guard cannot see);
- every later word is one of `-a`, `--active`, `--help`, `--hostname=<non-empty value>`, or `-h` / `--hostname` followed by a value that does not start with `-`; or is a word that does not start with `-` and holds none of `$`, `*`, `?`, `[` (a redirection target, a descriptor number, or an argument the command itself rejects).

So bare `gh auth` and `gh auth --help` are refused too; `gh help auth` and `gh auth status --help` stay allowed.

Known limits to state in the pull request: the guard does not stop a command that reads the stored login file; text that merely mentions another `gh auth` command inside a quoted argument (for example a commit message) is now refused, as `gh pr merge` text already is.

## What changes

- `gh auth status` is the only allowed command of the group, wherever `gh` stands in the command, including after `-R`/`--repo` values.
- Every word after `status` in that part of the command must be on a short allow-list: the host option (`-h`, `--hostname`, with its value, also `--hostname=value`) and the active-account option (`-a`, `--active`). Anything else is refused: `--show-token`, `--show-token=...`, `-t`, a joined short group that holds `t`, `--json`, `--jq`, `--template`, `--no-refresh`, and a word the guard cannot read (a variable or a brace form).
- `--help` of a `gh auth` command stays allowed as it is today, so that `gh auth status --help` still works. The plan states the exact rule and tests it.
- The version line is raised from 8 to 9 and pinned in `orca_worktree.py`; `tests/skills/test_issue_orca_worktree.py` follows. The design table says the same rule as the code. `docs/architecture/SUPERVISED-ORCHESTRATION-TECHNICAL-REFERENCE.md` records the version change. The plugin copy of the guard is made a byte copy.
- Written limit: the guard does not stop a command that reads the stored login file directly.

## Tests (failing first)

Refused: `gh auth token`, `gh auth login`, `gh auth refresh -s project`, `flock /tmp/l gh auth token`, `gh auth status --show-token`, `gh auth status -t`, a joined short group that holds `t`, `gh auth status` followed by a variable.
Allowed before and after: `gh auth status`, `gh auth status --hostname github.com`. A normal `git push origin <branch>` in a governed session at the submit level keeps today's verdict.

## Files that may change (and no others)

- `src/superclaude/hooks/scripts/launch-level-guard.sh`
- its plugin copy under `plugins/`
- `src/superclaude/skills/sc-issue-protocol/scripts/orca_worktree.py`
- its plugin copy under `plugins/`, if one exists and an equality test requires it
- `tests/hooks/test_launch_level_guard.py`
- `tests/skills/test_issue_orca_worktree.py`
- `docs/designs/sc-issue-launch-level-hook.md`
- `docs/architecture/SUPERVISED-ORCHESTRATION-TECHNICAL-REFERENCE.md`

## Rules that apply

- No change may make a guard refuse less. No test is deleted, loosened or skipped.
- Tests start hook scripts only with a temporary home folder and made-up input.
- No installed hook and no real settings file is touched, and nothing under `.claude/` is staged.
- While building only the affected test files run. A full `make test` needs the coordinator's word. No commit before the gate report. No push and no pull request without the coordinator's word.
- `make sync-dev`, `make verify-sync`, `make lint` and the format check must pass.
- The pull request lists one outcome for finding C-0754, tests with before and after results, every verdict that changed, and the line `Refs IronbellyOrg/IronClaude#1775 (part 04)` with no closing word. No follow-up issue is filed; what is left goes into the body as known notes. An open security finding is reported to the coordinator before any merge.
- If a retry ladder is needed, its adviser calls use the sonnet alias.
