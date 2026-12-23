## 3. Commands Deep Dive

This section shows what a command file holds and how to register a new one. Every value named here can be checked against the real files in `src/superclaude/commands/`; when this section and a file disagree, the file wins.

### 3.1 Anatomy of a Command File

A command is one Markdown file in `src/superclaude/commands/`. `superclaude install` copies it to `~/.claude/commands/sc/` (`src/superclaude/cli/install_commands.py`), and `make sync-dev` copies it to `.claude/commands/sc/` in the project. Claude Code builds the command name from the folder and the file name: a file in a subdirectory of `.claude/commands/` takes the subdirectory path with each `/` replaced by `:`, so `commands/sc/brainstorm.md` is `/sc:brainstorm` ([Claude Code skills page](https://code.claude.com/docs/en/skills)).

The file has two parts: YAML frontmatter between two `---` lines, and a Markdown body. A test requires every command file to start with `---` (`tests/commands/test_frontmatter_delimiters.py`). `README.md` in that folder is not a command and is not installed.

The repository keeps no closed list of values for `category`, `complexity`, `mcp-servers` or `personas`. A command's own test pins only that command's values (for example `tests/commands/test_git_command.py`). Copy the values from a neighbouring command of the same kind. To see what real commands use, run:

```bash plain
grep -h '^category:' src/superclaude/commands/*.md | sort | uniq -c
grep -h '^mcp-servers:' src/superclaude/commands/*.md | sort | uniq -c
```

**Frontmatter keys.** The column Authority says who decides: a repository test, the real files, or the Claude Code documentation.

```yaml plain
---
name: <command-name>
description: "<one-line summary>"
category: <value copied from a neighbouring command>
complexity: <value copied from a neighbouring command>
allowed-tools: <tools, optional>
argument-hint: "<flags, optional>"
mcp-servers: [<servers copied from a neighbouring command>]
personas: [<labels copied from a neighbouring command>]
---
```

| Key | What it holds | Authority |
|---|---|---|
| `name` | The command name, the same as the file name without `.md`. | Seen in real files. Claude Code docs: a command file supports the same frontmatter except `name`, so the folder and file name decide the `/sc:<name>` command. |
| `description` | One line that says what the command does. | Claude Code docs: what the skill does and when to use it. Also read by `/sc:help`, which prints each file's `description:` line (`src/superclaude/commands/help.md`). |
| `category` | A label for the kind of command. | Seen in real files. A command's own test may pin its value (`tests/commands/test_git_command.py`). |
| `complexity` | A label for how involved the command is. | Seen in real files. |
| `mcp-servers` | The MCP servers the command uses, or `[]`. | Seen in real files. No Python code under `src/superclaude/` reads it. |
| `personas` | Descriptive labels, or `[]`. | Seen in real files. No Python code under `src/superclaude/` reads it. |
| `allowed-tools` | Tools Claude may use without asking while the command runs. It pre-approves tools; it does not block the others. | Claude Code docs: the `allowed-tools` row, and the `disallowed-tools` row for blocking. |
| `argument-hint` | The flags shown while the user types the command. | Claude Code docs: the `argument-hint` row. Repo test: `tests/recommend/test_routing_refresh.py` reads this line as part of the declared interface of a command. |

**Arguments.** Claude Code replaces `$ARGUMENTS` in the file text with whatever the user typed after the command name. When the text has no placeholder, Claude Code appends `ARGUMENTS: <what was typed>` at the end. The skills page documents this for skills and calls command files the older format of the same feature. A command file needs no placeholder: `src/superclaude/commands/cleanup-audit.md` uses one, and a command without one relies on the appended line.

**Body sections.** Real commands share a common set of headings. No heading below is a closed list: read a neighbour to see which others fit (for example `## Related Commands` and `## MCP Integration` occur in real files).

| Section | Purpose | Authority |
|---|---|---|
| `# /sc:<name> - Title` | Human-readable title | Seen in real files. |
| `## Required Input` or `## Triggers` | What activates the command and what it needs | Seen in real files. |
| `## Usage` | Invocation examples | Repo test: `tests/recommend/test_routing_refresh.py` reads the Usage block, the `argument-hint` line and the first cell of each option table to find the flags a command declares. |
| `## Options` or `## Arguments` | Flag or argument table | The same test reads the first cell of each row. |
| `## Behavioral Flow` | Step-by-step flow, when the flow lives in the command file | Seen in real files. Some commands use another heading for the steps. |
| `## Examples` | Copy-paste invocation samples | Seen in real files. |
| `## Boundaries` | Will and Will Not lists | Seen in real files. |
| `## Activation` | Loads the skill behind the command: the `**MANDATORY**` line, then `> Skill sc:<name>-protocol`. Only when a skill backs the command. | Repo rules: the repository `CLAUDE.md` (Custom Command Skill Invocation) and `src/superclaude/core/HOW-WE-WORK.md` (a command whose file names a skill starts by loading that skill). |
| `## Unattended mode` | This command's gate resolutions, report file, report directory flag and nested invocations under `--unattended` ([section 7.7](#77-orca-orchestration-commands-as-workers)) | Repo test: `tests/skills/test_worker_contract.py` (`test_unattended_sections_match_the_listed_commands`). Only when the command accepts `--unattended`. |

A command that accepts `--unattended` lists that flag, and `--report-dir` when it needs it, in its flag table (see the Usage table of `src/superclaude/commands/task.md`). The brief passes exactly one report directory: the command's own directory-valued output flag, or `--report-dir`. Passing both, or neither, is refused before any work (rule WC-4, [section 7.7](#77-orca-orchestration-commands-as-workers)).

### 3.2 Command Archetypes

Commands fall into a few recurring shapes. Each shape below names one real file to read. Whether a command can also run as an Orca worker is not decided by its shape; that is [section 7.7](#77-orca-orchestration-commands-as-workers).

#### Archetype 1: Interface in front of a skill

The command file holds the interface only: triggers, flags, examples and boundaries. It ends with `## Activation`, which loads the protocol skill that holds the full behaviour, and then `## Unattended mode` when the command accepts `--unattended`. Read `src/superclaude/commands/brainstorm.md`. Its Activation section reads:

```markdown plain
## Activation

**MANDATORY**: Before executing any protocol steps, invoke:
> Skill sc:brainstorm-protocol

Do NOT proceed with protocol execution using only this command file. The full behavioral specification is in the protocol skill at `~/.claude/skills/sc-brainstorm-protocol/SKILL.md`.
```

#### Archetype 2: Self-contained command

The whole flow lives in the command file; there is no `## Activation` section and no skill behind it. Read `src/superclaude/commands/help.md`. Its `allowed-tools` line names read tools and a list of restricted shell commands, and its Boundaries section says it writes, edits and deletes no file.

#### Archetype 3: Classify, then route

The command decides from the request how much work to do, and only part of the work loads a skill. Read `src/superclaude/commands/task.md`. Its first output is a classification header written as text, before any tool call. The tier in that header decides what happens next, as section 3.3 describes.

### 3.3 Command Processing Pipeline

There is no pipeline shared by all commands. After the user types a command, Claude receives the text of the command file with `$ARGUMENTS` handled as in section 3.1, and follows what the file says. The file is the only place that says what happens next, so read the flow in the file you are changing. Two flows, read from the files when this section was written:

- `/sc:help` (`src/superclaude/commands/help.md`): lists what is installed (commands, skills, project-local files and, for a plugin install, plugin files), prints the level table between the markers `<!-- level-table:v1 -->` and `<!-- /level-table -->` of the routing guide, names two Claude Code built-in commands, and prints pointers to the guide and to `/sc:recommend`. It changes no file.
- `/sc:task` (`src/superclaude/commands/task.md`): first emits the classification header (tier STRICT, STANDARD, LIGHT or EXEMPT) as text only. EXEMPT and LIGHT work runs from the command file with no skill. STANDARD and STRICT work loads the skill `sc:task-protocol`. When its confidence is below 0.70 it asks the user to confirm the tier with `--compliance`.

### 3.4 Performance Profiles

No command needs a performance profile. One real command, `src/superclaude/commands/business-panel.md`, carries the key `performance-profile: "complex"`, and no Python code under `src/superclaude/` reads it. It sets no token budget and no resource level. A key that Claude Code does not know is ignored: the skills page says "Claude Code ignores a field it doesn't recognize without reporting an error". The keys below are the ones that few commands carry, with who decides each.

| Key | What it holds | Authority |
|---|---|---|
| `version` | A version label the command's author keeps. | Seen in real files. A command's own test may pin it (`tests/commands/test_issue_command.py`). |
| `model` | The model for the turn when the command runs. A command that sets it uses an alias such as `sonnet` or `inherit`. | Repo test: `tests/skills/test_model_alias_policy.py` (`test_frontmatter_model_is_an_alias_when_present`). Claude Code docs: the `model` row. |
| `wave-enabled` | `true` in one real file. | Seen in one real file (`src/superclaude/commands/business-panel.md`). No Python code under `src/superclaude/` reads it; see section 3.5. |
| `performance-profile` | A label in one real file. | Seen in one real file (`src/superclaude/commands/business-panel.md`). No Python code under `src/superclaude/` reads it. |
| `spec`, `supersedes`, `command` | Notes the file's author keeps. Each occurs in one real file. | Seen in real files. Claude Code docs: a field it does not recognize is ignored. |

### 3.5 Wave-Enabled Commands

Waves (stages with checks between them) are explained in [section 6.1](#61-wave-system). A command file can describe them and a skill defines them. The only frontmatter key about waves is `wave-enabled`, set in one real file and read by no Python code under `src/superclaude/`, so it switches nothing on: a command runs in waves only when its own file or its skill says so.

### 3.6 Registering a New Command

After you create the command file, register it. Each step names the file or test that decides it.

1. Create `src/superclaude/commands/<name>.md` (section 3.1), then run `make sync-dev` and `make verify-sync` (steps 1 and 2 of `src/superclaude/commands/README.md`).
2. Add the command to the routing guide `src/superclaude/core/HOW-WE-WORK.md`. Rows of the routing table are per job, not per command: if a workflow should use the new command, add it to that job's row (its steps and mandatory flags), or add a new job row. If no workflow uses it, add one row to the "Other commands" table instead.
3. A row in the "Other commands" table also needs the command added to `_OTHER_COMMANDS` in `tests/core/test_how_we_work_routing_table.py`, because `test_other_commands_membership_and_live_references` compares that set with the table exactly.
4. Copy the routing guide byte-for-byte to `plugins/superclaude/skills/sc-recommend/refs/HOW-WE-WORK.md` (`tests/commands/test_routing_plugin_parity.py` compares the two files). If you edited its level table, copy that block into `src/superclaude/core/CLAUDE.md` too (`tests/core/test_claude_md_routing_block.py`).
5. Copy the command into `plugins/superclaude/commands/` only if step 3 of `src/superclaude/commands/README.md` lists it; parity tests compare the commands named there.
6. Run the sync check and the tests that check the routing table, the plugin copy and the command files:

```bash plain
make sync-dev
make verify-sync
uv run pytest tests/core tests/commands
```

`/sc:help` needs no entry, because it lists the installed files each time it runs (`src/superclaude/commands/help.md`, Boundaries).

A command that accepts `--unattended` needs no entry in any worker list, because the coordinator decides from the two-copy test of `~/.claude/WORKER-CONTRACT.md` (the heading "Before the first task-create for a command"), which looks for the exact line `## Unattended mode` in the command file. The one registration step it does need is in a test file: the maintainer adds an entry for it to the `UNATTENDED_EXPECT` dict in `tests/skills/test_worker_contract.py` (`UNATTENDED_COMMANDS` is derived from that dict's keys), as [section 8.4](#84-testing-components) describes. The never-as-worker list is part of `src/superclaude/core/WORKER-CONTRACT.md` and changes only through the maintainer edit that [section 7.7](#77-orca-orchestration-commands-as-workers) describes.

---

