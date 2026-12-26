---
name: worktrees
version: "1.0.0"
description: "List the git worktrees of our repos with the reason each is kept or removable, save a finished worktree's .dev files to the evidence repo, and remove the ones whose work is safe; a worktree with no merged pull request can be saved and removed with a reason a person states (--as); nothing is removed unless --apply is typed"
category: workflow
complexity: standard
mcp-servers: []
personas: [analyzer]
argument-hint: "<list|archive|retire|prune> [<worktree>] [--as <label>] [--apply] [--skip <path>] [--out <dir>]"
allowed-tools: Bash
---

# /sc:worktrees: Clean Up Finished Git Worktrees

`/sc:worktrees <verb>` runs the cleanup script of this checkout, `scripts/worktree_cleanup.py`, and prints its table. A worktree is removed only when all nine rules hold: it is a linked worktree of one of our repos, its own pull request is merged, nothing was added after that pull request, every issue it relates to is closed, nothing unsaved is in it, nothing but its own Orca terminals is using it, it has been idle for the idle floor, it is not pinned, and every results file under its `.dev/decide/shadow/` is on the development branch on GitHub (the role in `.github/branch-roles.conf`; any remote-tracking branch where none is named) (else it is kept, with the reason `shadow results not on GitHub`). Untracked and ignored `.dev/` files are first saved to the evidence repo and checked against GitHub. If anything cannot be read or finished, the worktree is kept and the reason is shown. A worktree with no merged pull request can be saved and removed with a stated reason (`--as <label>` on `archive` or `retire`). Under `--as <label>` four rules change. Rule 1 no longer keeps a detached worktree when the label is `detached`. Rule 2 is the label: `closed-pr<N>` needs pull request N on this worktree's branch closed without merging, `landed-pr<N>` needs it merged, and the other four labels need no pull request. Rule 3 keeps the worktree only when the commits on no remote branch could not be counted. Rule 5 no longer keeps changed tracked files or untracked files outside `.dev/`; untracked files outside `.dev/` are saved under `--as`, with the token and URL-password checks. For `retire --as` the other rules apply as written.

Rule 4 counts only an issue named by the pull request's closing reference, the branch name or the folder name; an issue only mentioned elsewhere (the pull request title or body, the Orca card comment, the Orca linked issue) is shown but never keeps the worktree. Rule 5 treats these ignored files as generated, judged by content: the issue claim's `.claude/settings.local.json` when it holds exactly what the claim writes, a file in `.claude/output-styles/` that is byte for byte its sync-dev source, a `.claude/scheduled_tasks.lock` whose process is gone (a dead session's lock), and the folders a fixed table lists as build or test output for that repo (for IronOrca `.tmp/vitest-zod-cache`, `.anti-slop-plugin`, `.cache/typecheck` and `out`); any other ignored file still keeps the worktree. Rule 6 no longer keeps a worktree for an unreadable process that is one of Orca's own helpers (its command under `/opt/Orca/` with a `--type=` argument) when its command line does not name the worktree. A save counts at most 200 files per package, and the evidence spool is counted by owner folder: each `.dev/evidence/<owner>/` folder counts as one file, all its files are saved inside the archive and never dropped, and a `--skip` that matches a file under `.dev/evidence/` refuses the save. Files outside `.dev/` and `.superclaude/` and the spool folders always count first, and when they alone pass the limit the save is refused and a person passes `--skip` for files outside `.dev/`; of the rest, small summaries (`.md`, `.txt`, `.json`, `.yaml` and `.patch` under 1 MiB) are kept first, then shallower and smaller files, and what does not fit is not saved, is listed in the saved copy's manifest and is deleted at retire. Gate logs (`gate-*.log` and `gate-*.txt` under `.dev/issues/<number>/`) are never saved and are deleted at retire. One exception covers every file left out of the save, gate logs and `--skip` paths included: when a committed file under `.dev/tasks/` holds the SHA-256 of a left-out file, `retire` keeps the worktree and names the file and the record. An empty file, and a file whose contents are also in the saved copy, do not count. Copy the file into `.dev/evidence/` or delete it, then run again. A left-out file that cannot be read stops the removal as failed, also when the same contents are in the saved copy: delete it or make it readable, then run again. The check costs little: each non-empty left-out file is read once and the committed records are searched once per 1000 checksums (a few seconds in this repository), and nothing is read when no file is left out. A checksum that a record writes in mixed upper and lower case is not matched. A `<worktree>` is a path, a unique folder name or `REPO/FOLDER` (the repo folder's name and the worktree folder's name).

`list`, `retire` and `prune` are dry runs unless you type `--apply`. Plain `archive` writes to the evidence repository without `--apply` and removes nothing; `archive --as` does not (it is a dry run without `--apply`); and `prune` without `--apply` writes only its local report files. `/sc:worktrees` is for a person, or for the coordinator after the person's yes in chat for that exact worktree (the Issue pipeline duties in `~/.claude/WORKER-CONTRACT.md` give the steps). It is on the never-as-worker list in `~/.claude/WORKER-CONTRACT.md`, so a dispatched worker never runs it.

## Triggers

Explicit only: a person types `/sc:worktrees <verb>`, or the coordinator runs it, where `list` only reads and so may run before the question, and `archive` and `retire --apply` run only after the person's yes in chat for that exact worktree. Nothing starts it automatically.

## Usage

```text
/sc:worktrees list
/sc:worktrees archive <worktree> [--as <label> [--apply]] [--skip <path>] [--out <dir>]
/sc:worktrees retire <worktree> [--as <label>] [--apply] [--skip <path>] [--out <dir>]
/sc:worktrees prune [--apply] [--out <dir>]
```

## Options

| Argument | Meaning |
|---|---|
| `list` | Print the table of every worktree of every repo of ours with its decision and reason; removes nothing |
| `archive <worktree>` | Run only the save step for one worktree and print `VERIFIED` when the copy matches GitHub; plain `archive` writes to the evidence repo without `--apply`, `archive --as` does not (see `--as`), and neither removes anything |
| `retire <worktree>` | Remove one worktree whose work is safe; run it from outside that worktree; takes a path or a unique folder name |
| `prune` | Apply the same decision to every worktree; with `--apply` it removes the removable ones, without it it writes the table to `<out>/prune-<UTC stamp>.md` and `.json` |
| `--apply` | Actually remove (`retire` and `prune`). Pass it only when the person typed it, or, when the coordinator runs `retire`, only after the person's yes in chat for that exact worktree. Without it nothing is removed, closed or cleared |
| `--as <label>` | `archive` and `retire` only, never `prune` or `list`. The label is one of `oneoff`, `abandoned`, `cancelled`, `detached`, `closed-pr<N>` or `landed-pr<N>`. The reason is typed by a person. `archive --as` is a dry run until `--apply`; with it, it also saves tracked edits as patches and commits on no remote branch as a bundle. A possible secret refuses the save, and an open issue refuses both verbs. A process inside, or a failed process scan, refuses `archive --as` even with an Orca terminal open; `retire --as` treats a process inside as it does without `--as`. `retire --as` keeps the idle floor and the pinning keeps. A worktree holding a nested checkout is saved by `archive --as` but still kept by `retire --as` |
| `--skip <path>` | `archive` and `retire` only, for a person only, like `--as`. Leaves this worktree-relative file or folder out of the save; it is listed in the saved copy's manifest and deleted at retire, unless a committed file under `.dev/tasks/` holds its SHA-256: then `retire` keeps the worktree and names the file and the record (an empty file and a file whose contents are also in the saved copy do not count); copy the file into `.dev/evidence/` or delete it, then run again. Repeat it for more paths. A path that matches no file to save, or that lies inside a folder that is saved or left out whole, refuses the save |
| `--out <dir>` | The folder for the table files and the per-repo lock files; never inside a worktree (default `~/.local/state/worktree-cleanup`) |

## STOP rules (checked before anything runs)

Print the usage block and stop, running nothing, for: no verb; a verb that is not one of the four; `archive` or `retire` without a `<worktree>`; an unknown flag; a flag with no value. When `scripts/worktree_cleanup.py` does not exist at the top of the current git checkout (found with `git rev-parse --show-toplevel`), print "`/sc:worktrees` runs only inside an IronClaude checkout that has `scripts/worktree_cleanup.py`" and stop, running nothing.

## What it runs

Run this one command from the top of the current checkout, passing the person's arguments unchanged and adding nothing:

```text
uv run --no-project python scripts/worktree_cleanup.py <verb> [<worktree>] [--apply] [--out <dir>]
```

No skill is activated. Print the table and the summary line it prints. The exit code is 0 when the run completed, 64 for a usage error or a `retire` of a worktree that is not removable, and 69 when a lookup or a removal failed (the table still shows what happened).

## Examples

```text
/sc:worktrees list
/sc:worktrees archive issue-687
/sc:worktrees retire issue-687 --apply
/sc:worktrees prune
```

## Outputs

One table with a row per worktree (repo, folder, branch, in Orca, pull request, issues, idle days, size, saved copy, decision, reason), then one summary line with the counts of removed, kept and failed. `prune` also writes `prune-<UTC stamp>.md` and `.json` under `--out`; the JSON holds the same rows and the list of commands that ran. The script writes nothing inside any worktree.

## Boundaries

**Will:**

- Run the script of this checkout with the arguments the person typed and print its table
- Pass `--apply` only when the person typed it, or, for the coordinator, only after the person's yes in chat for that exact worktree and only with `retire`

**Will Not:**

- Add `--apply`, a force flag or any other flag of its own
- Merge anything, push to a source repo or delete a remote branch
- Remove, move or clear anything without `--apply`
- Let the coordinator run `archive` or `retire --apply` before the person's yes in chat for that exact worktree, or run `prune` for it
- Let the coordinator or a worker pass `--as`; the coordinator route stays exactly `archive <worktree>` then `retire <worktree> --apply`
- Let the coordinator or a worker pass `--skip`; like `--as`, it is for a person only
- Run as a dispatched worker
- Run outside an IronClaude checkout that has `scripts/worktree_cleanup.py`

## Related Commands

| Command | Difference |
|---|---|
| `/sc:sweep` | A read-only report on Orca Runs, worktrees and sessions; it changes nothing |
| `/sc:closeout` | Settles a merged pull request and its issue; it does not touch worktrees |
