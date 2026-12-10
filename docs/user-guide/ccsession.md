# ccsession Guide

`ccsession` is a small shell command that gives your Claude Code conversations names, so you can leave one and come back to it later by typing its name instead of hunting through a list of random IDs. `superclaude install` puts it in place (the `ccsession-tag` skill folder, plus links at `~/.local/bin/ccsession` and `~/.local/bin/ccsession-orca`). `~/.local/bin` must be on your `PATH`.

This page covers everyday use, how names are chosen, the agent-versus-person markers, the commands that list and clean up sessions, the Orca launcher `ccsession-orca`, and how long a conversation is kept. Every flag below was checked against the output of `ccsession --help` (run with a throwaway `HOME`) and the script at `master` commit `51f0c9a1` (untagged; the version metadata still reads 6.1.0). The full reference, including the gateway model shim and the tier settings for Coder workspaces, is the skill's own [README](../../src/superclaude/skills/ccsession-tag/README.md). For resuming work after a crash, see [Session Management](session-management.md).

**Version wording.** The markers and the commands `--agents`, `--mark`, `--classify` and `--prune`, and the 90-day retention target, are in the `v6.1.0` tag too (`v6.0.0` set the retention target to 365 days and had none of the markers or these commands). Two things were added on `master` after the `v6.1.0` tag: the typed confirmation of `--prune --apply` and the `--yes` flag that skips it. The `--help` text at the tag names no confirmation step.

## Everyday use

```bash
ccsession notes              # start or resume the session named "notes"
ccsession "my work"          # quote a name that has spaces
ccsession --list             # every named session on this machine
ccsession --here             # named sessions of this worktree (and of removed ones)
ccsession --here --all       # named sessions of every worktree of this repo
ccsession --rm notes         # forget the name (the conversation itself is kept)
```

Inside Claude Code you can also run `/rename <name>`. It is built in, so it costs no tokens. Claude Code runs no hook at the moment of the rename, so ccsession copies the name into its list at your next message, or when you quit. Then `ccsession <name>` reopens that conversation. The old `/ccsession-tag` command is retired; use `/rename`.

## How names work

- A session has one name. It shows in ccsession's list, in Claude Code's prompt box and `/resume` picker, and on the Orca tab.
- A name may hold spaces and any other character except tabs, newlines and other control characters, up to 245 bytes (each `/` or `%`, and a leading `.`, count as 3 bytes). A name that starts with `-` would be read as an option: reopen it with `ccsession --name -wip`.
- Names belong to the repo, not the folder. Every worktree, branch and copy of a repo with the same `origin` shares one list, so a session named in one worktree resumes from any other. The same name in two different repos points at two different conversations. A folder that is not a git repo keeps its own list.
- A name another saved session already has gets `-2`, then `-3`, in the list. Claude Code's own automatic names are not listed; only names someone gave.
- `ccsession --check-name <name>` exits 0 when a name is valid and 1 when it is not.
- `ccsession --key` prints the name-list key for the current folder. The lists live in `~/.claude/projects/<key>/topics/`.

### `--here`: this worktree's sessions

`ccsession --here` follows the worktree, as Claude Code's own `/resume` picker does, because Claude Code continues a resumed conversation in the folder you start it in. It shows:

- the sessions that were started in this worktree;
- under "Sessions whose worktree was removed", the sessions whose worktree no longer exists (they are listed in every worktree, because they have nowhere else to go);
- a count of the sessions started in another worktree that still exists.

`ccsession --here --all` lists the sessions of every worktree of this repo. A session from another worktree still resumes by name from anywhere; ccsession then warns which worktree it was started in. Like `--list`, `--here` hides sessions an agent named (next section) and ends with a line such as `N agent sessions hidden`.

## Who chose the name: person or agent

Most saved sessions were never named by a person: an orchestrator starts a worker with `CCSESSION_NAME`, Claude Code is started with `--name`, or ccsession made an automatic name. When a name is saved, ccsession records who chose it in a small file `<list>/.origin/<session id>` that holds `human` or `agent`:

| Marker | When it is set |
|--------|----------------|
| **human** | A name typed at the new-tab question, `ccsession <name>` typed on a terminal outside Claude Code, or a name given with `/rename` |
| **agent** | An automatic name (including when you press Enter at the question), `CCSESSION_NAME`, Claude's `--name`, and any `ccsession` launch run from inside Claude Code or with no terminal. Only a new session is marked `agent`, at its start; resuming never writes a marker |
| **unmarked** | Every session saved before the markers existed, and any session that was only resumed. Unmarked counts as human everywhere: it is listed and never pruned |

If a session is wrongly counted as human, the cost is one extra row in the list. If it were wrongly counted as an agent it could be deleted, which is why unmarked counts as human.

### `--agents`

`ccsession --list`, `ccsession --here` and the new-tab question hide agent sessions. `--agents` shows them: `ccsession --list --agents`, `ccsession --here --agents [--all]`. Typing `+` at the new-tab question lists them too. Hiding is display only: `ccsession <name>`, `--rm` and a reopened Orca tab work on any session.

### `--mark`

```bash
ccsession --mark <name> agent|human
```

Sets who named the session saved under `<name>` in this repo's list. It is the only command that can change a `human` marker. If a session you named yourself with an automatic-looking name was marked `agent`, `ccsession --mark <name> human` protects it from pruning.

### `--classify`

```bash
ccsession --classify [--apply]
```

For sessions saved before the markers existed. It marks as `agent` the unmarked sessions whose every saved name ends in the automatic-name stamp (`-MMDD-HHMMSS-xxxx`). It marks nothing for a session with a `human` marker or with any other name (a person's rename). Without `--apply` it is a dry run: it prints the counts and writes nothing.

### `--prune`

```bash
ccsession --prune [--apply [--yes]] [--days N]
```

Deletes agent-saved sessions that have not changed in more than `N` days, together with their transcript, session folder, file history, names, marker and Orca tab record, and the names whose conversation is already gone. `N` is 30 by default (or `CCSESSION_AGENT_KEEP_DAYS` from the environment) and can never be lower than 30: a smaller `--days` value stops with exit 2 and nothing deleted (checked with `ccsession --prune --days 10` and a throwaway `HOME`).

- **A dry run by default.** `ccsession --prune` lists what it would delete and ends with `Dry run: nothing was deleted. Run with --apply to delete.` ccsession never runs it by itself, and no setting or hook turns deletion on.
- **`--apply` asks a second time** (on `master` after the `v6.1.0` tag). It prints the list and the total, then asks you to type the number of things it will delete. Any other answer deletes nothing. With no terminal on standard input (a script or a hook) it refuses with exit 2 and deletes nothing, unless you add `--yes`, which deletes without asking.
- **What it never touches.** An unmarked or `human` session, and the running session (`CLAUDE_SESSION_ID`).
- **The 30-day floor and Claude Code's own limit.** If Claude Code's own limit is above 30 days, `--prune --apply` removes agent sessions between 30 days and that limit at that moment, and the dry run says so on its own line (`LOWERS THE LIMIT: ...`). If Claude Code's own limit is 30 days or less, `--prune` says Claude Code already deletes at that point and deletes no agent session.

## `ccsession-orca`: Claude from Orca

When you pick Claude directly in Orca (the + button, a new workspace or branch with Claude, the agent picker), Orca runs plain `claude`, which skips ccsession. To route those launches through ccsession, set Orca's **Settings > Agents > Claude > Command** to the absolute path of the link, for example `/home/coder/.local/bin/ccsession-orca` (Orca takes one executable and no arguments). Each launch then gets ccsession's shim, model settings and single credential, and Orca's own arguments (a prompt, `--prefill <text>`, resume flags) reach Claude unchanged.

For a new ccsession-backed Claude session, choose **Claude (CLI)** in Orca, not **New Terminal**; a plain terminal does not run `ccsession-orca`.

The session-name question is asked only when Claude starts with no task, no name and no resume, and someone can answer it (all three of stdin, stdout and standard error are a terminal, and `CCSESSION_AUTOSTART` is not `0`):

```text
Session name (Enter = auto-named, Ctrl+C = cancel; auto-named after 30s):
```

| You do | Result |
|--------|--------|
| Type a name | The session of that name starts or resumes |
| Press Enter, or wait 30 seconds | The session starts under an automatic name |
| Press Ctrl+C | `ccsession-orca` exits with status 130 and Claude is not started |
| Type `*` | Lists every worktree's sessions and asks again |
| Type `+` | Also lists the sessions an agent saved |

The time limit is `CCSESSION_ASK_TIMEOUT` seconds (`0` waits for ever). A launch that carries a prompt, `--prefill`, `--session-id`, a name (`CCSESSION_NAME` or Claude's own `--name`), a resume option (`--resume`, `-r`, `--continue`, `-c`, `--fork-session`, `--from-pr`) or print mode (`-p`) is not asked.

An automatic name is `<folder>-<up to four words of the task>-<MMDD>-<HHMMSS>-<4 hex digits>`, for example `my-repo-fix-the-login-bug-1105-091530-3a7f`; `ccsession --auto-name [<task text>]` prints one. When Orca relaunches a tab after a workspace restart, the tab reopens the session it ran instead of asking. An orchestrator that starts a worker should always pass the task or `CCSESSION_NAME`: with neither, a worker on a terminal waits for the question until the time limit.

## How long a conversation is kept

A name is only a pointer; the conversation is Claude Code's own file. Claude Code deletes a conversation whose file was last changed more than `cleanupPeriodDays` days ago, 30 by default, and a name does not protect it. The row then reads `(transcript missing)`.

`superclaude install` sets `cleanupPeriodDays` to **90** in `~/.claude/settings.json` when it is absent or lower (`retention.py:63`, `MIN_DAYS = 90`; it was 365 at `v6.0.0`). A larger value you chose, such as 365, is never lowered. A value set in managed settings (for example under `/etc/claude-code/`) wins over your user file, and the installer then writes nothing. `ccsession --list` and `ccsession --here` print one warning line on standard error while the value in force is below 90. Claude Code has one value for every session; the shorter time for sessions an agent saved is `ccsession --prune`, not this setting. See [Installation](../getting-started/installation.md) for the installer side.

## All options at a glance

The list below is the usage block of `ccsession --help`. The ones not covered above relate to the model shim and Coder tier workspaces; the skill [README](../../src/superclaude/skills/ccsession-tag/README.md) explains them.

| Option | What it does |
|--------|--------------|
| `ccsession <topic>`, `--name <topic>` | Start or resume the session named `<topic>`; `--name` takes any name, including one starting with `-` |
| `--list`, `--here`, `--here --all`, `--agents` | List sessions (see above) |
| `--mark`, `--classify`, `--prune` | Markers and cleanup (see above) |
| `--rm <topic>` | Delete a label; the conversation file is not deleted |
| `--key` | Print the name-list key for this folder |
| `--migrate-names` | Copy names saved per folder by older versions into their repo's list; runs once by itself |
| `--sync-name <session id> <name>` | Make `<name>` the session's name in this repo's list (the hooks run it) |
| `--ask [<hint>]`, `--auto-name [<task text>]`, `--check-name <name>` | The name question, an automatic name, and a name check |
| `--orca-tab-clear`, `--orca-tab-session <id>`, `--orca-tab-reopen` | Orca tab bookkeeping, run by the hooks and `ccsession-orca` |
| `-shim`, `--shim`, `--profile <name>`, `--tier <tier>`, `--model <name>` | Model shim, profiles and tiers (see the skill README) |
| `--refresh-models`, `--models-status` | Check for, or show, the model data in use |
| `--claude-args <args>` | Everything after it goes to Claude Code as given |
| `--help` | Show the help |

`CCSESSION_PERMISSIONS=default` starts Claude without `--dangerously-skip-permissions`; any other non-empty value makes every ccsession call, `--help` included, exit 2.

## Related

- [Session Management](session-management.md): project memory, resuming work, the per-turn session context
- [Context Freshness Hooks](freshness-hooks.md): the other hooks the installer registers, including the ccsession ones
- [Installation](../getting-started/installation.md): what `superclaude install` lays down for ccsession and the retention setting
