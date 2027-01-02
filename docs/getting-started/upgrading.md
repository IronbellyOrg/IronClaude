# Upgrading IronClaude

This page is for anyone who already has IronClaude installed (5.0.0, 6.0.0,
6.1.0, 6.4.0, 6.4.1, or an untagged build between 6.1.0 and 6.5.0) and wants a newer version. The same steps apply to an older 4.x install
(including the untagged 4.3.5); the parts that only matter there are marked
"from 4.x". For a first install, see the [Installation Guide](installation.md).

**Which version this page covers.** The newest release is `v6.5.0` (a minor
release on top of `v6.4.1`; the tag is made after its release pull request
merges). No 6.2.0 or 6.3.0 was tagged, so the step from `v6.1.0` goes straight
to `v6.4.0`, and `v6.4.1` is a patch release on top of it. A command that
installs "the latest commit" gives you the default branch; one that ends in
`@v6.5.0` gives you the tag once it exists.

6.0.0 removed what nobody used any more: six `superclaude` command groups
(`prd`, `cleanup-audit`, `cli-portify`, `roadmap`, `tasklist`, `sprint`), twelve
slash commands and five skills. 6.1.0 removed nine more skills and the
`/sc:tdd` command, and 6.4.0 removes nine agents. 6.4.1 removes no command,
skill or agent and adds one command, `/sc:handoff`, and one `superclaude` group,
`coordinator-standing`. 6.5.0 removes two agents (`issue-judge-t1` and
`issue-judge-t3`) and adds two commands (`/sc:iteration-plan` and
`/sc:iteration-clickup`), two skills and one agent (`iterplan-worker`); it adds
no `superclaude` group. The upgrade
therefore does more than copy new files: the installer removes the installed
copies of the removed commands, skills and agents, and it saves a copy of a
changed file before it overwrites it (for commands, rules, output
styles, core files, agents and templates). The full lists of changes are in the
[6.0.0 release notes](../releases/v6.0.0.md),
[6.1.0 release notes](../releases/v6.1.0.md),
[6.4.0 release notes](../releases/v6.4.0.md),
[6.4.1 release notes](../releases/v6.4.1.md) and
[6.5.0 release notes](../releases/v6.5.0.md) (no 6.2.0 or 6.3.0 was tagged).

From 4.x you also get the 5.0.0 changes: codegraph replaces
codebase-memory-mcp and Serena, session memory moves to plain files, and the
upgrade installs codegraph and removes old MCP registrations of known
shapes (see the [5.0.0 release notes](../releases/v5.0.0.md)). The 4.x steps
below were tested for 5.0.0 and were not re-run since; the upgrades from 5.0.0,
from 6.1.0 and from 6.4.0 to the `v6.4.1` tag were run for this page (see
[the end-to-end record](../testing/v6.0.0/post-release-report.md) for 6.0.0,
`docs/testing/v6.4.0/c-e2e-transcript.txt` for `v6.4.0` and
`docs/testing/v6.4.1/c-e2e-transcript.txt` for `v6.4.1`; the earlier run
against the untagged commit `51f0c9a1` is
`docs/testing/master-51f0c9a1/c-e2e-transcript.txt`).

## Before you start

You need:

- the Claude Code CLI `claude` on `PATH` (`claude --version` must work);
- network access to GitHub, to install the package and download codegraph;
- Linux or macOS on x64 or arm64 for the automatic codegraph download (on any
  other platform the install exits 1 unless a `codegraph` that prints `1.6.2`
  is already on `PATH` or in `~/.local/bin`);
- `pipx` (or pip: see the Management section of [Installation](installation.md)).

Without `claude` or the network, the codegraph step fails and the command
exits 1. See [If the codegraph step fails](#if-the-codegraph-step-fails).

## Step 1: Back up files you edited

`superclaude install --force` overwrites every file IronClaude ships. Whether
your edited copy is saved first depends on the kind of file:

| In `~/.claude/` | If your copy differs from the shipped one |
|-----------------|-------------------------------------------|
| Commands (`commands/sc/`), rules (`rules/`), output styles (`output-styles/`), core files (`CLAUDE.md`, `RULES.md` and the other core `.md` files), agents (`agents/`) and templates (`templates/`) | A copy is saved next to it as `<name>.bak.<UTC time>` (for example `analyze.md.bak.20261118T170151Z`) before the file is overwritten. See [Saved copies](#saved-copies-of-changed-files). Releases 6.1.0 and earlier overwrite core files, agents and templates with no copy; 6.4.0 saves them. |
| Skill folders (`skills/`) and hook scripts (`hooks/`) | Overwritten with no copy. Each shipped skill folder is replaced whole, so any file you added inside one is lost. One exception: a hook script that is a symbolic link stays a link, and the file it points to, when it differs, is saved next to the link as `<name>.bak.<UTC time>` before it is updated. |
| `settings.json` | Backed up as `settings.json.bak.<timestamp>` before the installer merges its entries, on every run. When two backups fall in the same second, a number is added to the name (`-2`, `-3`). |

Copy any file you changed or added inside a skill folder, and any hook script
you changed, to a place outside `~/.claude/skills/` before you run either
command (`superclaude install --force` or `superclaude update`), for example:

```bash
cp ~/.claude/skills/<skill-name>/<file> ~/<file>.mine
```

Re-apply your changes after the upgrade.

## Step 2: Upgrade the package and the installed files

```bash
pipx install --force git+https://github.com/IronbellyOrg/IronClaude
superclaude install --force
```

To install exactly the `v6.5.0` release rather than the latest commit, use
`git+https://github.com/IronbellyOrg/IronClaude@v6.5.0` in the first command. To
install one exact commit, put its full hash after the `@`. The last end-to-end
test of this page installed `@v6.4.1`; no install of `@v6.5.0` was run before
the tag (release testing's install rows run on the release commit), so the
6.5.0 steps below are UNVERIFIED by an install run.

Use `superclaude install --force`, not the other two install commands:

| Command | Refreshes existing files | Installs codegraph | Retires old MCP registrations | Removes the commands, skills and agents a release no longer ships |
|---------|--------------------------|--------------------|-------------------------------|------------------|
| `superclaude install` | No, skips files that already exist (it names the kept files that differ) | Yes | Yes | Yes |
| `superclaude update` | Yes | No | No (it only prints a notice when a legacy registration is present) | Yes |
| `superclaude install --force` | Yes | Yes | Yes | Yes |

If you already upgraded with `superclaude update`, run
`superclaude install --force` now: `update` does not install codegraph.

### From a clone

In an IronClaude clone, check out the release first, then run `./update.sh`:

```bash
git fetch origin --tags
git checkout v6.5.0
./update.sh
```

`update.sh` installs whatever is checked out in that folder, not the latest
release: it runs `pipx install --force ./`, then `superclaude install --force`,
`make sync-dev` and `superclaude doctor`. It needs `pipx` and `make` on `PATH`;
without `pipx` it stops at that first command (exit 127). Install pipx with
`uv tool install pipx` or your distribution's `pipx` package. The `make sync-dev`
step also needs `uv` on `PATH` and network access (or a warm uv cache): it runs
`uv run python src/superclaude/cli/pragmatic_helper.py --check`, and in the
`v6.4.1` end-to-end run on a clean home folder that step downloaded `pygments`
and installed 27 packages (`docs/testing/v6.4.1/c-e2e-transcript.txt`, scenario 4).

## What the upgrade does

`superclaude install --force` runs these steps in order:

1. Refreshes the framework files in `~/.claude/`, wires ccsession, merges its
   hook entries and the settings defaults into `~/.claude/settings.json` (see
   [Settings the installer fills in](installation.md#settings-the-installer-fills-in)),
   and installs the default plugins. On the `v6.4.1` tag it lays down 15 core files, 42
   commands, 45 agents, 33 skills, 21 hook scripts, 53 template files, 21 rules
   and 2 output styles; the `v6.4.0` tag lays down the same except 41 commands,
   and the `v6.1.0` tag lays down 12, 34, 48, 26, 18, 53, 21 and 1.
   A command, rule, output-style, core, agent or template file that differs from
   the shipped one is saved as `<name>.bak.<UTC time>` first. Releases 6.1.0 and
   earlier overwrite core files, agents and templates with no copy.
2. Installs codegraph 1.6.2: downloads the release for your platform, checks its
   SHA-256, extracts it under `~/.codegraph/`, links `~/.local/bin/codegraph`
   and registers it as a user-scope MCP server.
3. Retires old MCP registrations at user scope. It removes a
   `codebase-memory-mcp` entry by its shape, also when you added it by hand: an
   absolute path to a file of that name, stdio (or no type), no arguments and no
   `env` or `headers`. It keeps that entry while the path is
   `~/.local/bin/codebase-memory-mcp`, the binary exists and codegraph is not
   ready, or when the path ends in `/.local/bin/codebase-memory-mcp` under a
   different home folder. It removes the `serena` entries only IronClaude wrote.
   Once codegraph is ready it also removes the `codebase-memory-mcp` entry that
   points at `~/.local/bin/codebase-memory-mcp` and any uncustomised Serena
   launcher (a stdio entry that runs `start-mcp-server` with no `env` or
   `headers`), whatever user-scope name it is registered under, except
   `serena-local`. A `codebase-memory-mcp` or `serena` entry it keeps is
   reported as `<name>: kept: <reason>`; only a legacy Serena entry kept until
   codegraph is ready also prints `claude mcp remove serena --scope user`.
   Other user-scope entries are left alone without a message. The removal
   commands are under [What stays on purpose](#what-stays-on-purpose).
   Each `claude` call has 10 seconds and the
   whole step 15 seconds, and nothing in this step changes the exit code.
4. Retires the commands, skills and agents this release no longer ships:
   removes the installed copies it can prove it installed and keeps (and
   explains) any copy you changed. See
   [Commands, skills and agents a release no longer ships](#commands-skills-and-agents-a-release-no-longer-ships).

The MCP retire step (item 3) never touches:

- a Serena registered under the name `serena-local`;
- local-scope registrations or a project's `.mcp.json`;
- binaries, uv tools, indexes, caches or memories;
- a registration you customised with its own `env` or `headers`.

### Expected output

In the end-to-end upgrade test from 4.3.5, the codegraph and retire steps
printed (temporary paths shortened to `~`):

```text
📦 Installing codegraph (required user-level phase)...
installed codegraph 1.6.2 (SHA-256 verified) at ~/.codegraph/versions/v1.6.2
Registration: exact user stdio entry verified (codegraph 1.6.2 at ~/.codegraph/versions/v1.6.2/bin/codegraph). Restart Claude sessions to load it; no indexing or live MCP handshake was performed.

📦 Retiring stale MCP registrations...
   Retired MCP registrations (user scope only):
   Removed the codebase-memory-mcp user registration (codegraph is ready: kind-B registration (binary and companions stay))
   Removed the serena user registration (Tier R row (c): serena start-mcp-server --context ide-assistant --project '$(pwd)')
   Restart running Claude sessions; a running session can write the entry back. Check with `superclaude install --list`.
```

It then printed the manual cleanup commands listed under
[What stays on purpose](#what-stays-on-purpose). Which lines you see depends on
what was registered before the upgrade.

### If the codegraph step fails

The framework files are already refreshed when the codegraph step runs. If it
fails (no network, `claude` missing, or an unsupported platform), the command
prints the failed stage, still runs the retire step, and exits 1. Fix the cause
and run `superclaude install --force` again; the codegraph step only repairs what
differs. The failure table is in the
[MCP Installation Guide](../user-guide/mcp-installation.md#if-the-codegraph-phase-fails).

## Step 3: Restart Claude sessions

Restart every running Claude Code session. MCP servers and skills load at
session start, and a running session can write a removed registration back.

If you use ccsession, restart its shim too, because a running shim keeps the old
behaviour. Run this only when no ccsession session needs the shim, because it
stops the shim for every running session; the next `ccsession` launch starts a
new one:

```bash
pkill -f local-gateway-alias-proxy.py
```

## Step 4: Check the result

```bash
superclaude --version          # prints: SuperClaude, version 6.5.0
superclaude install --list     # read-only; ends with the codegraph and retired-registration blocks
superclaude doctor --verbose
```

Check that:

- the `codegraph MCP` block of `superclaude install --list` shows a
  `User registration:` line that is not `absent` (after a clean upgrade it reads
  `matches`) and ends with `Ready for Serena retirement: yes`;
- the `Retired MCP registrations (user scope):` block lists
  `codebase-memory-mcp` and `serena` as `absent`, or as kept with a reason;
- `superclaude doctor --verbose` ends with `✅ SuperClaude is healthy` and prints
  no `no codegraph registration` line. Plain `superclaude doctor` passes even
  when codegraph is missing, so use `--verbose`;
- on 6.5.0, the source holds 44 commands, 44 agents and 35 skills, so those
  are the counts to expect from `superclaude doctor --verbose` and
  `superclaude install --list` (counted from the files at the release commit,
  not from an install run: UNVERIFIED). The paragraph below records the 6.4.1
  run;
- on 6.4.1, `superclaude doctor --verbose` counts 45 agents and 33 skills, and
  `superclaude install --list` ends its lists with `Core: 15 available, 15 installed`
  and the same for commands (42), agents (45), skills (33) and templates (53). A
  count of 46 agents (or 43 commands, or 34 skills) means a retired item you had
  edited is still there; the installer printed the `rm` command for it (see below).
  On 6.4.0 the command count is 41 (42 and 34 for the kept-item cases).
  The end-to-end run of `docs/testing/v6.4.1/c-e2e-transcript.txt` printed exactly
  these counts, and, while kept items remained, 46 agents after the upgrade from
  6.1.0 and 43 commands and 34 skills after the upgrade from 5.0.0 (two separate
  runs of that script's scenarios). The upgrade from 6.4.0 kept nothing.

Then, in a new Claude Code session, run `/sc:graph status`. It reports the
code-graph index state of that folder and the next action to take.

## What stays on purpose

### codebase-memory-mcp binary and companions

The retire step removes only the registration. The codebase-memory-mcp binary
and the client companions its own installer added stay. After the end-to-end
upgrade from 4.3.5 (run for 5.0.0), `superclaude doctor --verbose` counted 48
agents and 39 skills (including a `codebase-memory` skill), while 5.0.0 ships 45
agents and 38 skills. The extra skill and 3 agents are those companions, and
they are still there after a later upgrade.

To remove a codebase-memory-mcp installed under `~/.local/bin` (by you or by
IronClaude) together with its companions, run its own uninstall. Use the
absolute path, because a bare `codebase-memory-mcp` could resolve to another
copy, such as the one in a Coder workspace image. This keeps its indexes:

```bash
"$HOME/.local/bin/codebase-memory-mcp" uninstall -y --dir="$HOME/.local/bin"
```

Delete the indexes only if you no longer need them:

```bash
rm -rf ~/.cache/codebase-memory-mcp
```

### Serena

If you still want Serena, register it under the name `serena-local`, which the
installer never removes:

```bash
claude mcp add --scope user serena-local -- uvx --from serena-agent==1.7.0 serena start-mcp-server --context claude-code --project-from-cwd --enable-web-dashboard false --enable-gui-log-window false
```

If you no longer want Serena at all:

```bash
uv tool uninstall serena-agent   # if you installed it yourself; Coder workspaces reinstall it at start
rm -rf ~/.serena                 # only if you no longer need Serena's user data
```

To remove a `codebase-memory-mcp` or `serena` registration the retire step
kept:

```bash
claude mcp remove codebase-memory-mcp --scope user
claude mcp remove serena --scope user
```

### Files 5.0.0 no longer ships

The installer never deletes core files. Copies of the retired core files
(`ORCHESTRATOR.md`, `COMMANDS.md`, `PERSONAS.md`, `MODES.md`, `FLAGS.md`,
`MCP.md`) stay in `~/.claude/`, and an old `~/.claude/commands/sc/README.md`
keeps showing a `/sc:README` command. Nothing loads the retired core files; delete
them if you like:

```bash
cd ~/.claude && rm -f ORCHESTRATOR.md COMMANDS.md PERSONAS.md MODES.md FLAGS.md MCP.md commands/sc/README.md
```

Commands, skills and agents are different: from 6.0.0 the installer retires the
ones a release stops shipping. See
[Commands, skills and agents a release no longer ships](#commands-skills-and-agents-a-release-no-longer-ships).

### Commands, skills and agents a release no longer ships

An upgraded workspace would otherwise keep dead commands: a `/sc:roadmap` left in
`~/.claude/commands/sc/` calls a `superclaude roadmap run` that no longer exists.
From 6.0.0, `superclaude install` (with or without `--force`) and
`superclaude update` end with a retire step that removes them, but only files
IronClaude can prove it wrote.

- **Proof.** A command or agent file is removed only when its SHA-256 equals the
  file as shipped at an earlier release tag (the list and hashes are generated
  from the `v5.0.0`, `v6.0.0`, `v6.1.0` and `v6.4.0` tags into
  `src/superclaude/cli/install_retired_data.py`; 6.4.1 added `v6.4.0` to the
  list and retires nothing new). A
  skill is a folder: it is removed only when every file in it is a shipped file
  with a matching hash and nothing else is in it. Only released tags count: a
  copy installed from an untagged build between `v6.1.0` and `v6.4.0` stays when
  its bytes differ from the tagged file, and you delete it by hand.
- **Removed from 5.0.0.** 12 commands: `build`, `cli-portify`, `improve`,
  `index-repo`, `index`, `load`, `review-translation`, `roadmap`, `save`, `spawn`,
  `tasklist`, `validate-roadmap`. 5 skills: `sc-cli-portify-protocol`,
  `sc-review-translation-protocol`, `sc-roadmap-protocol`, `sc-tasklist-protocol`,
  `sc-validate-roadmap-protocol`. No agent is removed in 6.0.0.
- **Removed from 6.0.0 (in 6.1.0).** 1 command: `tdd`. 9 skills: `operational-guide`,
  `prd`, `readme`, `roadmap`, `task`, `task-builder`, `tdd`, `tech-reference`,
  `tech-research`. No agent is removed in the `v6.1.0` tag, and `/sc:task`,
  `/sc:validate-tests` and the eight `rf-*` agents were kept there.
- **Removed in 6.4.0.** 9 agents: `business-panel-experts`,
  `frontend-architect`, `learning-guide`, `rf-analyst`, `rf-assembler`,
  `rf-task-builder`, `rf-task-executor`, `rf-task-researcher`, `rf-team-lead`.
  Six of them are `rf-*` agents, so only `rf-qa` and `rf-qa-qualitative` remain.
  `/sc:task` and `/sc:validate-tests` are still shipped. A workspace upgraded
  straight from 5.0.0 to 6.4.0 or 6.4.1 gets all three lists in one run (6.4.1
  adds nothing to them).
- **Kept and explained.** A file you edited, a skill folder with a file or folder
  you added (including a `__pycache__` a skill script created), a link, or
  anything unreadable is kept. The installer prints one line for each, with the
  reason and the exact command that removes it, for example
  ``Kept /sc:roadmap: its content differs ... Remove it yourself with `rm ~/.claude/commands/sc/roadmap.md` ``.
  `superclaude doctor` fails with `Missing command-required skill(s)` while a kept
  command still asks for a removed skill; removing the kept item clears it.
- **Never touched.** Any name not on the generated list, and anything outside
  `~/.claude/commands/sc/` (or the folder you passed to `--target`),
  `~/.claude/skills/` and `~/.claude/agents/`.
- **Safe to repeat.** A second run changes nothing and prints "No retired
  commands, skills or agents present." (plus the kept lines while you keep
  anything). It works when `~/.claude` does not exist, and nothing in it changes
  the exit code of `install` or `update`.
- **Older than 5.0.0.** Files installed by an earlier release than the tag the
  list was generated from differ in content, so they are kept and reported the
  same way.

In the end-to-end test for 6.0.0 (a genuine 5.0.0 install upgraded with
`superclaude install --force`, after an edit to `roadmap.md` and a `my-notes.txt`
added to `sc-tasklist-protocol`) the step printed, with temporary paths
shortened to `~`:

```text
📦 Retiring commands, skills and agents this release no longer ships...
   Removed /sc:build (this release no longer ships it; unchanged since it was installed)
   Removed /sc:cli-portify (this release no longer ships it; unchanged since it was installed)
   ... 9 more "Removed /sc:..." lines ...
   Kept /sc:roadmap: its content differs from every copy IronClaude shipped (you edited it, or it came from another source). This release no longer ships it, so it is dead weight. Remove it yourself with `rm ~/.claude/commands/sc/roadmap.md`
   Removed skill sc-cli-portify-protocol (this release no longer ships it; unchanged since it was installed)
   ... 2 more "Removed skill ..." lines ...
   Kept skill sc-tasklist-protocol: 1 path(s) in it were added or changed after IronClaude installed it (my-notes.txt). This release no longer ships it, so it is dead weight. Remove it yourself with `rm -r ~/.claude/skills/sc-tasklist-protocol`
   Removed skill sc-validate-roadmap-protocol (this release no longer ships it; unchanged since it was installed)
   Restart running Claude Code sessions so the removed commands and skills disappear.
```

The counts went from 45 commands, 45 agents and 38 skills (5.0.0) to 36 commands
(the 35 shipped plus the kept `roadmap`), 48 agents and 36 skills (the 35 shipped
plus the kept `sc-tasklist-protocol`).
`superclaude doctor --verbose` then failed with `Missing command-required
skill(s): sc:roadmap-protocol` until the two printed `rm` commands were run, and
printed `✅ SuperClaude is healthy` after them. The transcript is
[`docs/testing/v6.0.0/c-e2e-transcript.txt`](../testing/v6.0.0/c-e2e-transcript.txt).

The end-to-end test for `v6.4.0` (15 December 2026; the record is
`docs/testing/v6.4.0/c-e2e-transcript.txt`) ran two upgrades with
`superclaude install --force` to the `v6.4.0` tag, each in a throwaway home folder:

- **From a genuine 6.1.0 install** (34 commands, 48 agents, 26 skills), with all
  nine retired agents present and one of them, `rf-team-lead`, edited. The step
  printed `Removed agent ...` for the eight unchanged ones and
  ``Kept agent rf-team-lead: its content differs from every copy IronClaude shipped ... Remove it yourself with `rm ~/.claude/agents/rf-team-lead.md` ``.
  The install then held 41 commands, 46 agents (the 45 shipped plus the kept one)
  and 33 skills. `superclaude doctor --verbose` printed `✅ SuperClaude is healthy`
  (exit 0) before and after the `rm`, and counted 45 agents after it.
- **From a genuine 5.0.0 install** (45 commands, 45 agents, 38 skills), after an
  edit to `roadmap.md` and a `my-notes.txt` added to `sc-tasklist-protocol`. The
  step removed 12 unchanged retired commands (including `/sc:tdd`), the nine
  agents and 13 skills, and kept the two edited ones with their `rm` commands.
  The install then held 42 commands and 34 skills (the shipped 41 and 33 plus the
  two kept items) and 45 agents, and `superclaude doctor --verbose` exited 1 with
  `Missing command-required skill(s): sc:roadmap-protocol` until the two printed
  `rm` commands were run. After them it counted 45 agents and 33 skills and
  printed `✅ SuperClaude is healthy` (exit 0).

The earlier end-to-end test for the untagged commit `51f0c9a1` (8 December 2026;
the record is `docs/testing/master-51f0c9a1/c-e2e-transcript.txt`) ran two
upgrades with `superclaude install --force`; it is kept as a dated record:

- **From a genuine 6.1.0 install** (34 commands, 48 agents, 26 skills), with all
  nine retired agents present and one of them, `rf-team-lead`, edited. The step
  printed `Removed agent ...` for the eight unchanged ones and
  ``Kept agent rf-team-lead: its content differs from every copy IronClaude shipped ... Remove it yourself with `rm ~/.claude/agents/rf-team-lead.md` ``.
  The install then held 46 agents (the 45 shipped plus the kept one);
  `superclaude doctor --verbose` printed `✅ SuperClaude is healthy` before and
  after the `rm`, and counted 45 agents after it.
- **From a genuine 5.0.0 install** (45 commands, 45 agents, 38 skills), after an
  edit to `roadmap.md` and a `my-notes.txt` added to `sc-tasklist-protocol`. The
  step removed every unchanged retired command, agent and skill, including
  `/sc:tdd`, the nine agents and the nine skills of 6.1.0, and kept the two edited
  ones with their `rm` commands. The install then held 39 commands and 31 skills
  (the shipped 38 and 30 plus the two kept items), and `superclaude doctor
  --verbose` failed with `Missing command-required skill(s): sc:roadmap-protocol`
  until the two printed `rm` commands were run. After them it counted 38 commands,
  45 agents and 30 skills and printed `✅ SuperClaude is healthy`.

Restart running Claude Code sessions afterwards so the removed commands and skills
disappear from them.

### Saved copies of changed files

`superclaude install --force` and `superclaude update` save a copy of every
command, rule, output-style, core, agent and template file that differs from the
shipped one before they overwrite it. The install output lists the copies, for
example `Saved 27 changed command(s) before overwriting:` (and the same for
`rule file(s)`, `output style(s)`, `core file(s)`, `agent(s)` and
`template(s)`).

- **Why so many.** A file from an older release and a file you edited look the
  same to the installer, so both are saved. Every forced upgrade saves each file
  whose shipped bytes changed, edited or not, so an upgrade from 5.0.0 leaves a
  copy of every file that changed since then. The newest copy may be an older
  shipped version rather than your edit, so read the copies before you restore
  one.
- **Not loaded.** The copy is named `<name>.bak.<UTC time>` (for example
  `analyze.md.bak.20261118T170151Z`). It ends in a time stamp, not in `.md`, so
  Claude Code does not load it as a command, agent or core file.
- **New in 6.4.0.** The `v6.1.0` tag saves copies of commands, rules and
  output styles only; core files, agents and templates are saved from 6.4.0
  (issue 676).
- **Not covered.** Skill folders and hook scripts get no copy (see Step 1),
  except a hook script that is a symbolic link: the file it points to, when it
  differs, is saved next to the link before it is updated.
  A plain `superclaude install` overwrites nothing; it names each kept file that
  differs from this version (`N kept command(s) differ from this version and
  were NOT updated`).
- **If a copy cannot be saved,** that one file is left as it is, and
  `superclaude install --force` or `superclaude update` prints it as a failure
  (`could not save a copy first, left untouched`) and exits 1. The installer
  could not write the `.bak.` copy next to the file, because the folder is not
  writable, the disk is full, the file cannot be read, or a folder sits at the
  file's path. Make the folder writable or free space and run the command
  again, or move the file aside yourself. A `.bak.` file left behind by a failed
  save may be incomplete.
- **Nothing deletes them.** List the copies, then delete them when you no longer
  need what is in them (look at the ones for files you edited first). The first
  pair covers the folders and the second pair the core files in `~/.claude`
  itself:

  ```bash
  find ~/.claude/commands/sc ~/.claude/rules ~/.claude/output-styles ~/.claude/agents ~/.claude/templates -name '*.bak.*'
  find ~/.claude/commands/sc ~/.claude/rules ~/.claude/output-styles ~/.claude/agents ~/.claude/templates -name '*.bak.*' -delete
  find ~/.claude -maxdepth 1 -name '*.md.bak.*'
  find ~/.claude -maxdepth 1 -name '*.md.bak.*' -delete
  ```

  The `settings.json.bak.<timestamp>` files in `~/.claude/` are separate: the
  installer writes one on every run, and the root search above leaves them
  alone.

  In the end-to-end test for `v6.4.0` (`docs/testing/v6.4.0/c-e2e-transcript.txt`),
  a fresh install saved one copy, the `settings.json` backup. The two upgrades
  saved far more:
  - `superclaude install --force` to 6.4.0 over a genuine **6.1.0** install saved
    91 copies: 5 core files, 14 commands, 37 agents, 26 templates, 6 rule files, 1
    output style and 2 `settings.json` backups. A second forced install saved one
    more `settings.json` backup (92 in all), and a `superclaude update` after it
    added one more copy (the transcript does not list it), so 93 stood before the
    clean-up. A `find ... -delete` over only `commands/sc`, `rules` and
    `output-styles` removed the 21 copies in those three folders and left 72: the
    copies of core files, agents and templates and the `settings.json` backups.
  - The same upgrade over a genuine **5.0.0** install saved 110 copies: 8 core
    files, 30 commands, 35 agents, 28 templates, 6 rule files, 1 output style and 2
    `settings.json` backups; a second forced install made it 111 (one more
    `settings.json` backup), and after the same `update` step the `find ... -delete`
    removed 37 and left 75.

  `superclaude doctor --verbose` still ended with `✅ SuperClaude is healthy` after
  the clean-up. Because the clean-up covers commands, rules and output styles only,
  the agent copies stay (35 to 37), so use the four commands above to clear all of
  them. The earlier run for the untagged commit `51f0c9a1` over a genuine 6.1.0
  install saved copies of 5 core files, 13 commands, 37 agents, 19 templates, 1
  rule file and 1 output style, plus a `settings.json` backup.

## Step 5: Move your session memories

`/sc:pm` and the PM agent keep session memory in
`<project>/.superclaude/memory/<key>.md`, where `<project>` is the top folder of
the git checkout (one store per worktree). Nothing reads `.serena/memories/`
any more: 6.0.0 removed the memory save and load commands, and with them the
read-only fallback to the old Serena folder.

To keep your Serena memories, copy them in each project (or worktree). The
second line adds the `.gitignore` that the PM agent creates on its first write, so
the store is not committed:

```bash
mkdir -p .superclaude/memory && cp -Rn .serena/memories/. .superclaude/memory/
[ -e .superclaude/.gitignore ] || printf '*\n' > .superclaude/.gitignore
```

## Step 6: Update your scripts

### From 5.0.0 to 6.0.0

| Old usage | In 6.0.0 |
|-----------|----------|
| `superclaude prd`, `cleanup-audit`, `cli-portify`, `roadmap`, `tasklist`, `sprint` (any subcommand) | Removed; `superclaude <group>` answers "No such command". Replacements: the interactive `prd` skill, `/sc:cleanup-audit`, and `/sc:workflow` then `/sc:implement`. The per-group table is in the [6.0.0 release notes](../releases/v6.0.0.md#command-line-groups-and-their-flags). If a script or CI job needs one, stay on `v5.0.0`. |
| `/sc:build`, `/sc:cli-portify`, `/sc:improve`, `/sc:index`, `/sc:index-repo`, `/sc:load`, `/sc:review-translation`, `/sc:roadmap`, `/sc:save`, `/sc:spawn`, `/sc:tasklist`, `/sc:validate-roadmap` | Removed; replacements are in the [release notes](../releases/v6.0.0.md#slash-commands-12). |
| `/sc:workflow --handoff tasklist`, `/sc:brainstorm --handoff tasklist` | `tasklist` is gone. `/sc:workflow --handoff` takes `none`, `design` or `implement`; `/sc:brainstorm --handoff` takes `none`, `design` or `task`. |
| A model alias in `~/.aienv` whose name starts with a capital letter (for example `GLM`) | `ic` no longer resolves it and passes the name through as typed. Rename the alias to start with a lowercase letter. |

### From 6.0.0 to 6.1.0 and 6.4.0

| Old usage | Now |
|-----------|-----|
| `/sc:tdd`, `/task`, `/task-builder`, `/roadmap` and the skills `prd`, `tdd`, `tech-research`, `tech-reference`, `operational-guide` and `readme` | Removed in 6.1.0. `/sc:workflow` writes the plan and `/sc:implement` runs it. The list is in the [6.1.0 release notes](../releases/v6.1.0.md). |
| `/sc:brainstorm --handoff task` | Refused since 6.1.0; `--handoff` takes `none` or `design`. Plan from `merged-requirements.md` with `/sc:workflow`. |
| `superclaude reflect run --fix` | It only prints a warning and nothing is fixed: the current review route writes no remediation plan. The review runs as without the flag. |
| `/sc:pr-submit` with the earlier round limit (since 6.4.0) | The default is 4 repair rounds and `--max-rounds` accepts up to 6; 7 is rejected. |
| `/sc:pr-submit --monitor 3` that marks the PR ready after each fix cycle (since 6.4.0) | The PR is held as a draft from create or attach until one final decision, then marked ready once. New flags: `--frozen-head` (for a PR whose head must not change) and `--worktree <path>` (for a branch checked out in another worktree); `--merge-guard off` is the way back to no guard. |
| `/sc:reflect` Tier 2 review (since 6.4.0) | The panel is the default engine; `--t2-engine legacy` is the way back to the earlier one. |
| A removed agent such as `rf-team-lead` (since 6.4.0) | Gone after 6.1.0; see [the retire list](#commands-skills-and-agents-a-release-no-longer-ships). |
| `/sc:post-release` writing the user and system-operator hand-test guides (since 6.4.0) | It no longer writes them and the two guide templates are gone; guide folders written by earlier runs stay as history. |
| `superclaude review merge` with its earlier review cap (since 6.4.0) | `--cap` now defaults to 4 reviews (3 fix cycles) when round 1 creates the ledger; a round past the cap is refused. |

### After 6.5.0 (not yet released)

| Old usage | Now |
|-----------|-----|
| (new) `superclaude review merge --files LIST` and `review ledger revise --old-files LIST --new-files LIST` | Review several files in one ledger, format `review-ledger/2`. `--doc`, `--old`, `--new` and `review-ledger/1` ledgers work as before; an older `superclaude` cannot read a `/2` ledger. See [review ledger for several files](../reference/review-panel-callers.md#review-ledger-for-several-files). |

### From 6.4.1 to 6.5.0

| Old usage | In 6.5.0 |
|-----------|----------|
| `issue-judge-t1` and `issue-judge-t3` agents | Removed. The `/sc:issue --create` related-issue check screens and judges at every depth with `issue-judge-t2`. `superclaude install --force` removes an installed copy of either one only when it is byte-identical to the copy shipped in `v6.4.1` (or an older tag in the retire list); a copy you changed is kept and the installer prints the `rm` command. |
| `/sc:release-prep` that stopped at the pull request and sent you to `/sc:post-release` after the tag | With the version typed it runs the docs update itself (a second commit, `docs(release): sync the docs of X.Y.Z`), ends when its one pull request is open, green and clean, and prints no command for you to run. It has three new stop codes: `E-SYNC`, `E-PROTECT` and `E-DOCS-COMMIT`. |
| `/sc:post-release` that needed an existing tag | New `--anchor <commit>` (run before the tag), `--since <commit>`, `--protect <paths>` and a read-only `drift` form (`drift --manifest <path> --head <ref>`). The plain run after a tag stays as the repair. |
| `/sc:release-testing` that left the Coder test template build to a schedule | It starts the build for the promoted commit itself and reports the new template version; new options `--coder-repo <owner/repo>` and `--coder-workflow <file>` override the defaults for one run. A failed build is reported and the tests go on. |
| `PONYTAIL_DEFAULT_MODE` of `lite` in the shipped settings | The shipped default is `off`. An existing workspace keeps the value it has: the installer adds the key only when it is missing. To move to `off`, back up `~/.claude/settings.json` and set it yourself (steps in the Ponytail section of the [Installation Guide](installation.md)). |
| Questions that were not in one ask block | A new hook, `ask-format-check.sh`, checks them in `warn` mode by default and never denies a call; see [the hook list](../user-guide/freshness-hooks.md) and `superclaude asks check`. Set `SUPERCLAUDE_ASK_CHECK=off` to turn it off. |
| The `superclaude asks` group with `relay`, `retire-net` and `net-status` | Also has `check`, `outstanding`, `answer`, `decided`, `repair` and `retire-copy` (the decision ledger); see [CLI groups](../user-guide/cli-groups.md#superclaude-asks). Nothing to change unless you use them. |
| (new) `/sc:iteration-plan` and `/sc:iteration-clickup` | Two new commands and their skills; nothing to change. `/sc:iteration-clickup` is read only in this release. See the [commands reference](../user-guide/commands.md). |

This section is written from the source at the release-prep commit (`52558486a`) and the 6.5.0 changelog, not from an upgrade run: no upgrade from a `v6.4.1` install to a `v6.5.0` build was run before the tag, so what the installer retires, keeps and saves on that upgrade is UNVERIFIED.

### From 6.4.0 to 6.4.1

| Old usage | In 6.4.1 |
|-----------|----------|
| `superclaude asks install-net` | Removed; `superclaude asks <anything else>` is unchanged. The engine tick (`superclaude engine tick`) now runs the ask relay itself, and `superclaude asks retire-net` removes the old recurring Orca job `ironclaude-ask-net` if one is still listed (`--dry-run` lists it first). `superclaude asks install-net` now answers "No such command". |
| `superclaude asks net-status` read as "the old job is installed and running" | It now says whether the old job is still listed; it exits `0` only when the Orca list was read, no old job that is enabled or of unknown state is listed, and a complete ask scan is recorded that is 10 minutes old or less. |
| `/sc:workflow` plan review that stops after 2 fix cycles | At most 3 fix cycles (4 reviews), and it stops earlier when the same blocker returns twice. |
| Release commands that print a stop reason in free text | `/sc:release-prep` stops print `RELEASE_PREP STOPPED code=<code> next: <text>`; `/sc:release` ends with `next: none` when its status is `complete` and names no post-release command (release prep runs the docs update); `/sc:release-testing` ends a waiting message with a `DECISION NEEDED:` line. |
| The Ponytail plugin at v5.3.3 | Pinned at v5.4.0 (commit `4b36f09c2754e7663f93afe1ee8b79b684e59356`) in the settings defaults. After `superclaude install --force` from a genuine 6.4.0 install, the plugin record points at `plugins/cache/ironclaude/ponytail/5.4.0`; the old `5.3.3` folder stays in the cache. |
| A workspace restart that could start a second coordinator | New `superclaude coordinator-standing` group (`decide`, `begin-create`, `record`, `clear`, `owned`) for the Coder script; see [CLI groups](../user-guide/cli-groups.md#superclaude-coordinator-standing). Nothing to change unless you run that script. |

The upgrade from a genuine 6.4.0 install to `v6.4.1` retired and kept nothing ("No retired commands, skills or agents present") and laid down the 42nd command, `/sc:handoff`. It saved 11 copies first: nine of files that differ from the 6.4.1 file (the three the test had edited, `CLAUDE.md`, `commands/sc/analyze.md` and `output-styles/pragmatic.md`, and six that changed between the tags: `WORKER-CONTRACT.md` and the commands `pr-submit`, `release-prep`, `release-testing`, `release` and `workflow`) and two `settings.json` backups.

### From 4.x (the changes of 5.0.0)

| Old usage | In 5.0.0 |
|-----------|----------|
| `/sc:pr-submit --yes` | `--yes` is removed; drop it. With no `--monitor`, `/sc:pr-submit` now runs level 3 and pushes review and CI fixes; pass `--monitor 2` to stop before pushing. |
| `superclaude mcp --uninstall` or `--yes` | Both options are removed; drop them. |
| `superclaude mcp --servers serena` | Serena is no longer a registry server; the command reports an unknown selection. |
| `superclaude reflect run` | It does not promote: `--promote` and `--no-promote` have no effect on the current review route, and a run says so when you type one. |
| `/sc:reflect --onboard` or `--with-hierarchy` | Removed; drop them. |
| `/ccsession-tag` | Removed; use `/rename`. |

## See also

- [6.5.0 release notes](../releases/v6.5.0.md): the minor release after 6.4.1
  (release prep runs the docs update, two iteration planning commands, the
  Coder template build from release testing)
- [6.4.1 release notes](../releases/v6.4.1.md): the patch release after 6.4.0
  (the `/sc:release-prep` repairs; the other 6.4.1 changes are listed above)
- [6.4.0 release notes](../releases/v6.4.0.md): the seven new commands, three
  command groups, nine removed agents and the upgrade steps
- [6.1.0 release notes](../releases/v6.1.0.md): the nine skills and `/sc:tdd`
  that 6.1.0 removes, and the routing guide's three levels
- [6.0.0 release notes](../releases/v6.0.0.md): what is removed, replacements,
  migration steps and known issues
- [5.0.0 release notes](../releases/v5.0.0.md): migration steps, breaking
  changes and known issues for the 4.x upgrade
- [Installation Guide](installation.md): requirements, what is installed, and
  uninstalling
- [MCP Installation Guide](../user-guide/mcp-installation.md): codegraph
  details, failures, indexing and removal
