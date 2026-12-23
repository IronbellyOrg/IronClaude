# SuperClaude Developer Guide: Commands, Skills, and Agents

> **Last Updated**: 2026-12-22, the day this guide was last checked in full against the source. The guide names no release tag and no version.
> **Audience**: Developers creating, extending, or maintaining SuperClaude commands, skills, and agents. You need to know Markdown and YAML frontmatter; you do not need to know the codebase.
> **Source of Truth**: the files under `src/superclaude/`. Where this guide and a source file disagree, the source file wins, and the guide is the thing to fix.
> **Pointers**: Section 10 points at real files in the repository instead of copying them. Those pointers assume a checkout close to the revision of this guide. In a much older or newer checkout a file may have moved or changed.

---

## Table of Contents

1. [Introduction](#1-introduction)
2. [Quick Start](#2-quick-start)
3. [Commands Deep Dive](#3-commands-deep-dive)
4. [Agents Deep Dive](#4-agents-deep-dive)
5. [Skills Deep Dive](#5-skills-deep-dive)
6. [Multi-Phase Architecture](#6-multi-phase-architecture)
7. [Integration Patterns](#7-integration-patterns)
   - [7.7 Orca Orchestration: Commands as Workers](#77-orca-orchestration-commands-as-workers)
8. [Development Workflow](#8-development-workflow)
9. [Best Practices](#9-best-practices)
10. [Complete Examples](#10-complete-examples)
- [Appendix A: SKILL.md Skeleton Template](#appendix-a-skillmd-skeleton-template)
- [Appendix B: Command Template](#appendix-b-command-template)
- [Appendix C: Agent Template](#appendix-c-agent-template)
- [Appendix D: File Path Reference](#appendix-d-file-path-reference)
- [Appendix E: Glossary](#appendix-e-glossary)

---

## 1. Introduction

### 1.1 What SuperClaude Is

SuperClaude is a **Context-Oriented Configuration Framework** for Claude Code. Its core is Markdown instruction files (`.md`) that Claude Code reads at session start and on demand to change its behavior. Those files are read, not run: they are not a runtime or an executable. Two parts of the package do run code, the `superclaude` CLI and the hook scripts that Claude Code calls on session and tool events (see [What Runs Code](technical-architecture.md#what-runs-code)).

The framework provides:

- **Personas** that activate domain-specific reasoning (security, architecture, frontend, and others). A command can list the personas it uses in a `personas:` frontmatter line (for example `src/superclaude/commands/brainstorm.md`, which lists three).
- **Slash commands** (`/sc:*`) that start structured workflows with defined inputs, outputs, and quality gates.
- **Skills** that package a protocol and load it only when it is needed.
- **Agents** that define specialist executor roles with explicit behavioral boundaries.
- **MCP integration** that connects Claude Code to external tools such as documentation servers, browser automation, and semantic search.

### 1.2 Command, Skill, and Agent

Three kinds of file work together. Each has one job.

```text plain
Command  = the interface   what the user types: flags, usage, examples, boundaries
   |  hands off through its Activation section
Skill    = the protocol    the steps, the rules, the return contract
   |  delegates work to
Agent    = the executor    a specialist role with its own instructions
```

| Kind | Job | Source file | Started by |
|------|-----|-------------|------------|
| **Command** | The interface | `src/superclaude/commands/<name>.md` | The user types `/sc:<name>` |
| **Skill** | The protocol | `src/superclaude/skills/<name>/SKILL.md`, plus `refs/` | A command's Activation section, or Claude itself when the skill's description fits the task |
| **Agent** | The executor | `src/superclaude/agents/<name>.md` | `@agent-<name>`, or a skill that delegates |

A command holds the interface only: flags, usage, examples, boundaries, and the Activation handoff. A command that can run as an Orca worker also carries an `## Unattended mode` section that lists what that command resolves for itself (see [section 7.7](#77-orca-orchestration-commands-as-workers)). The protocol does not belong in the command. A skill keeps its main file as the protocol and moves detail into files under its own `refs/` folder, which Claude reads when a step needs them. Claude Code gives the same advice for any skill: "Keep `SKILL.md` under 500 lines. Move detailed reference material to separate files." (https://code.claude.com/docs/en/skills, fetched 2026-12-22). Some skills in this repository are longer than that, so treat it as a target for new work, not as a fact about every existing skill.

**How they compose.** Take `/sc:adversarial`. The command file defines the interface. Its `## Activation` section tells Claude to load the skill `sc-adversarial-protocol`, which holds the debate protocol. That skill delegates work to agents such as `debate-orchestrator` and `merge-executor`.

**A skill does not always have a command.** The command and skill of one feature share a name: the command `brainstorm` goes with the skill folder `sc-brainstorm-protocol`. The loop below lists every skill folder whose command is missing.

```bash plain
for d in src/superclaude/skills/*/; do n=$(basename "$d"); c=${n#sc-}; c=${c%-protocol}; [ -f "src/superclaude/commands/$c.md" ] || echo "$n"; done
```

Each skill it lists has a reason to stand alone:

- `confidence-check` and `sc-crash-recovery` are chosen by Claude from their descriptions (for example, "use before starting any implementation"), so no user types a command for them.
- `sc-bare-review` says in its own description that it is delegate-only and has no slash command, so Claude or another skill starts it, not a user.
- `ccsession-tag` is retired. Its frontmatter sets `user-invocable: false` and `disable-model-invocation: true`, so neither a user nor Claude can start it. Do not use it as a model for anything.

The same holds the other way round. A command with no `## Activation` section has no skill behind it and holds its whole behavior itself; `src/superclaude/commands/analyze.md` is one, with its own Behavioral Flow section. So a skill does not need a command in front of it, and a command does not need a skill behind it. The Activation section is how a command and a skill are joined when both exist.

### 1.3 The Activation Pattern

A command that backs a skill ends its interface with an `## Activation` section. This is the real block of `/sc:brainstorm`:

```markdown plain
## Activation

**MANDATORY**: Before executing any protocol steps, invoke:
> Skill sc:brainstorm-protocol

Do NOT proceed with protocol execution using only this command file. The full behavioral specification is in the protocol skill at `~/.claude/skills/sc-brainstorm-protocol/SKILL.md`.
```

Read it like this:

- The line `> Skill sc:<name>-protocol` is the handoff. In most skills the frontmatter `name` is `sc:<name>-protocol` and the folder is `sc-<name>-protocol`. A few differ: the skill of `/sc:recommend` is named `sc-recommend` (its line reads `> Skill sc-recommend`).
- Every command that backs a skill has this section. All of them use the `**MANDATORY**` line except `src/superclaude/commands/spec-panel-stoprule.md`, which has a shorter form.
- The command owns the interface and the skill owns the protocol. The command holds no execution steps. The skill may still show a short `## Usage` section; `src/superclaude/skills/sc-task-protocol/SKILL.md` has one with the `/sc:task` flags, so the skill is not forbidden from naming flags. The rule is that the command is where a user looks them up.

### 1.4 Where the Files Live

```text plain
Source of truth (development):     src/superclaude/
  commands/                        command .md files
  skills/                          skill folders (SKILL.md, refs/, scripts)
  agents/                          agent .md files
  core/                            core files (CLAUDE.md, HOW-WE-WORK.md, WORKER-CONTRACT.md, ...)

Installed copy (every project):    ~/.claude/
  *.md                             installed core files, including WORKER-CONTRACT.md
  commands/sc/                     installed commands
  skills/                          installed skills
  agents/                          installed agents

Project dev copy (this checkout):  .claude/
  commands/sc/                     copied from src/superclaude/ by make sync-dev
  skills/                          copied from src/superclaude/ by make sync-dev
  agents/                          copied from src/superclaude/ by make sync-dev
```

- `src/superclaude/` is the only place you edit. `superclaude install` copies from it to `~/.claude/`, and `make sync-dev` copies it to the project `.claude/` so Claude Code can read your change in this checkout. `make verify-sync` checks that the two agree.
- The project `.claude/` folders for commands, skills, agents, hooks and templates are git-ignored output of `make sync-dev`. Never stage them. `.claude/settings.json` is the tracked settings file of the project.
- Core files are installed beside `~/.claude/CLAUDE.md`. That file imports only `BASH_INSPECTION_POLICY.md`. `HOW-WE-WORK.md` and `WORKER-CONTRACT.md` are installed next to it but are read on demand; they are never `@`-imported.

### 1.5 Path Rules for Primitives

A command, skill or agent runs from `~/.claude/` in whatever project the user is in. There `src/superclaude/` does not exist. So when a primitive tells Claude to read, verify or invoke another primitive, it must not use a `src/superclaude/...` path. Use the installed path:

| To refer to | Write |
|---|---|
| a skill or its refs | `~/.claude/skills/<name>/SKILL.md`, `~/.claude/skills/<name>/refs/...` |
| an agent | `~/.claude/agents/<name>.md` |
| a command | `~/.claude/commands/sc/<name>.md` |
| a core doc | `~/.claude/<FILE>.md` (for example `~/.claude/HOW-WE-WORK.md`) |
| a hook | `~/.claude/hooks/...` |
| a template | `~/.claude/templates/...` |

Rules:

1. **Accept the project copy too.** In a dev checkout `make sync-dev` creates the project `.claude/skills/` and `.claude/agents/`, and the installed copy may be missing or older. An existence check should name both (`~/.claude/skills/<name>/SKILL.md` or `.claude/skills/<name>/SKILL.md`; either one satisfies it) and stop only when neither exists.
2. **When one file must be read, follow Claude Code's precedence, which differs by kind.** For skills, a personal `~/.claude/skills/` copy wins over a project `.claude/skills/` copy (https://code.claude.com/docs/en/skills, fetched 2026-12-22: "Enterprise over personal, and personal over project."). For agents, a project `.claude/agents/` copy wins over a user `~/.claude/agents/` copy (https://code.claude.com/docs/en/sub-agents, fetched 2026-12-22: the priority table lists `.claude/agents/` above `~/.claude/agents/`). Read the winning copy first and say so in the text.
3. **Do not point at what is not installed.** Package code (`src/superclaude/cli/`, `src/superclaude/pm_agent/`, `src/superclaude/contracts/`) and `src/superclaude/examples/` are not copied to `~/.claude/`. Reach package behavior through the `superclaude` CLI, not through a file path.
4. **`src/superclaude/...` is fine only** in maintainer instructions ("edit `src/superclaude/...`, then `make sync-dev`"), in commands that work on this repository's own source by design, and as an in-checkout fallback listed after the global path.
5. **Before committing** a new or edited primitive, run `grep -rn 'src/superclaude' src/superclaude/{commands,skills,agents,core,hooks}` and justify every remaining hit against rule 4. `tests/skills/test_primitive_dual_surface_lookup.py` pins the both-copies lookup for some primitives.

### 1.6 How to Read This Guide

- **Rules are here; numbers are in the source.** The guide teaches the rules and points at the real file that holds each one. How many commands, skills or agents exist, which flags a command takes and which models an agent names are facts that change, so look them up in the source folder. When this guide shows a number, it is a rule quoted with its source.
- **The worker rules are in one file.** What a command must do to run as an Orca worker is defined in `src/superclaude/core/WORKER-CONTRACT.md` (installed as `~/.claude/WORKER-CONTRACT.md`). The guide summarizes it in [section 7.7](#77-orca-orchestration-commands-as-workers) and cites rules by id and heading, never by line number.
- **Examples are labelled.** A fenced example names its language first and its kind second: `command`, `skill`, `agent`, `ref` or `plain`. A block that shows a whole file is labelled by the kind of file. A block that shows only part of a file, or a path or command, is labelled `plain`.
- **Start in the right place.** To build something small, read section 2. To change an existing command, skill or agent, go to sections 3, 4 and 5. For the day-to-day loop of edit, sync and test, go to section 8.

---

## 2. Quick Start

This section builds three small files that fit together. The command `/sc:hello` is the interface. It hands over to a skill named `sc:hello-protocol`, which holds the steps. The skill hands the greeting to an agent named `greeter`. The files are practice files: delete them when you finish, and do not commit them. Read [section 1.3](#13-the-activation-pattern) first if the `## Activation` block is new to you. You create the three files under `src/superclaude/` (section 2.4 adds one test edit); the project `.claude/` copy is made by `make sync-dev` ([section 1.4](#14-where-the-files-live)).

### 2.1 Create a Minimal Command

Create this file. In your checkout it lives in the commands folder under `src/superclaude/`; `make sync-dev` copies it to `.claude/commands/sc/hello.md`, and the folder `sc` is what makes the command `/sc:hello`:

```text plain
src/superclaude/commands/hello.md
```

````markdown command
---
name: hello
description: "A minimal example command that greets the user and lists the commands"
category: utility
complexity: basic
mcp-servers: []
personas: []
---

# /sc:hello - Hello World Command

## Triggers
- User invokes `/sc:hello`
- User asks for a greeting or a demo

## Usage

```text
/sc:hello [name]
```

## Boundaries

**Will:**
- Greet the user and list the available commands

**Will Not:**
- Modify files or run shell commands

## Activation

**MANDATORY**: Before executing any protocol steps, invoke:
> Skill sc:hello-protocol

Do NOT proceed with protocol execution using only this command file. The full behavioral specification is in the protocol skill at `~/.claude/skills/sc-hello-protocol/SKILL.md`.
````

- The command name comes from the file path: Claude Code turns `commands/sc/hello.md` into `/sc:hello`. Its skills page says a command file accepts the same frontmatter fields as a skill except `name` and `paths`, so the `name:` line is the repository's own convention (`src/superclaude/commands/brainstorm.md` has one too).
- `complexity` takes a value that real commands use: `basic`, `standard`, `enhanced`, `advanced`, `low`, `moderate`, `high` or `meta`. `simple` is used by no command, so do not write it. `category: utility` and `mcp-servers: []` also occur in real commands. A guide test reads these three values from the real commands and fails on an example value that none of them uses.
- The body ends with the `## Activation` block, copied from the real one in `src/superclaude/commands/brainstorm.md` (a real command may put further sections after it; this practice command ends with it). A guide test requires three things in every command example: the `## Activation` line, the `**MANDATORY**` line and a line that starts with `> Skill sc:`. That last line must name a skill that [section 2.2](#22-create-a-minimal-skill) shows, spelled exactly the same.
- A real command that can run as an Orca worker also carries an `## Unattended mode` section (see [section 7.7](#77-orca-orchestration-commands-as-workers)). This practice command does not.

### 2.2 Create a Minimal Skill

Create this folder and file. The folder name is the skill name with the colon turned into a hyphen:

```text plain
src/superclaude/skills/sc-hello-protocol/SKILL.md
```

```markdown skill
---
name: sc:hello-protocol
description: Greets the user by name and lists the available SuperClaude commands. Use when /sc:hello is invoked.
allowed-tools: Read, Glob
---

# Hello Protocol

## Purpose
Show the smallest working skill: a command hands over to it, and it does the work.

## Protocol

1. Take the optional `name` argument. Use "World" when there is none.
2. List the command files in `~/.claude/commands/sc/`. When that folder does not exist, list `.claude/commands/sc/` in the project instead.
3. Ask the `greeter` agent to write a short greeting for that name and to list the commands you found.
4. Return the greeting and the list.

## Will Do
- Greet the user
- List the available commands

## Will Not Do
- Modify files
- Access external services
```

- The frontmatter `name` is `sc:hello-protocol` and the folder is `sc-hello-protocol`. That is the form of most skills here (`src/superclaude/skills/sc-task-protocol/SKILL.md` is one); a few skills differ. The `> Skill sc:hello-protocol` line of the command must match the `name` exactly.
- The skill reads the installed folder first and the project copy second, and it never names a `src/superclaude/` path. Outside this checkout that folder does not exist ([section 1.5](#15-path-rules-for-primitives)). A guide test fails on any command, skill, agent or ref example that contains `src/superclaude/`.
- `allowed-tools: Read, Glob` pre-approves those two tools while the skill is active, so Claude does not ask you first. It does not block other tools: Claude Code's [skills page](https://code.claude.com/docs/en/skills) says unlisted tools stay under your permission settings, and a tool is blocked with `disallowed-tools` (fetched 2026-12-22).

### 2.3 Create a Minimal Agent

Create this file:

```text plain
src/superclaude/agents/greeter.md
```

```markdown agent
---
name: greeter
description: Friendly greeting specialist. Use when a skill or the user wants a short greeting that names the user and lists the available /sc commands.
category: utility
tools: Read, Glob
model: inherit
---

# Greeter Agent

## Triggers
- Handed the greeting step by the `sc:hello-protocol` skill
- User asks for a personalized greeting

## Behavioral Mindset
Be warm, concise and informative. Help users discover what SuperClaude can do.

## Tools
- **Read**: Open command files to read their descriptions
- **Glob**: Find the available command files

## Outputs
- A greeting that names the user
- A list of the available `/sc:*` commands

## Boundaries

**Will:**
- Write greetings and list commands

**Will Not:**
- Modify any files
- Run shell commands
```

- **The model line is required here.** Every agent file states a `model:` line, and `test_every_agent_has_an_explicit_model_outcome` in `tests/skills/test_model_alias_policy.py` fails for a file without one. `inherit` is one of the aliases that test accepts, with `opus`, `sonnet` and `haiku`. On Claude Code's [sub-agents page](https://code.claude.com/docs/en/sub-agents), `inherit` means the model of the conversation that starts the agent, or of the spawning agent for a nested one (fetched 2026-12-22).
- **The tools line matches the read-only claim.** `tools: Read, Glob` is an allowlist, and the same page says an agent inherits every tool available to sub-agents when `tools` is omitted (fetched 2026-12-22). The body says the agent will not modify files or run shell commands, and neither `Edit`, `Write` nor `Bash` is in the list, so the claim is true. If you add a body claim like that, make the tools line agree. `src/superclaude/agents/reflect-reviewer.md` is a real read-only agent.
- **The body needs a sha256 pin.** `tests/agents/test_agent_frontmatter_policy.py` holds a table named `_BODY_SHA256` with one row per agent file. The hash covers the text after the closing `---` of the frontmatter, so the frontmatter, and with it the `model:` line, is outside it. `test_every_agent_file_has_a_body_pin_and_every_pin_a_file` fails for an agent file with no row and for a row with no file, and `test_agent_body_is_unchanged` fails when you later edit a body without refreshing its row. The header of that test file says a change to these rules needs the issue 769 owner's yes; for a real agent, ask for it before you add the row.

### 2.4 Sync and Test

Run these steps in this order from the repository root:

1. `make sync-dev` copies the command, the skill folder and the agent into `.claude/commands/sc/`, `.claude/skills/` and `.claude/agents/`.
2. Add the agent pin. Print the hash of the body, then put it into `_BODY_SHA256` as the row for `greeter`.
3. `make verify-sync` checks that `src/superclaude/` and `.claude/` agree, and it fails when they differ.
4. `uv run pytest` runs the whole test suite; `make test` runs the same command.

```bash plain
make sync-dev
awk 'f>=2{print} /^---$/{f++}' src/superclaude/agents/greeter.md | sha256sum
make verify-sync
uv run pytest
```

```python plain
    "greeter": "<the 64 characters that sha256sum printed>",
```

To run only the two test files that this section touches, use `uv run pytest tests/agents/test_agent_frontmatter_policy.py tests/skills/test_model_alias_policy.py -v`. To try the command, open Claude Code in the project and type `/sc:hello Alice`. Claude Code picks up a new skill or agent file without a restart; if the skill does not appear, run `/reload-skills` ([skills page](https://code.claude.com/docs/en/skills), [sub-agents page](https://code.claude.com/docs/en/sub-agents), fetched 2026-12-22).

When you finish, delete the three source files, the `greeter` row and the copies under `.claude/`. The `.claude/` copies are git-ignored output of `make sync-dev`; never stage them.

---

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
| `name` | The command name. Most command files use the file name without `.md`; `agent.md` and `recommend.md` use `sc:agent` and `sc:recommend`, and `business-panel.md` has no `name` key. | Seen in real files, for example `src/superclaude/commands/agent.md` (line 2). Claude Code docs: a command file supports the same frontmatter except `name` and `paths`, so the folder and file name decide the `/sc:<name>` command. |
| `description` | One line that says what the command does. | Claude Code docs: what the skill does and when to use it. Also read by `/sc:help`, which prints each file's `description:` line (`src/superclaude/commands/help.md`). |
| `category` | A label for the kind of command. | Seen in real files. A command's own test may pin its value (`tests/commands/test_git_command.py`). |
| `complexity` | A label for how involved the command is. | Seen in real files, for example `src/superclaude/commands/pm.md` (line 5) and `src/superclaude/commands/git.md` (line 5). `tests/commands/test_git_command.py` pins the git value. |
| `mcp-servers` | The MCP servers the command uses, or `[]`. | Seen in real files, for example `src/superclaude/commands/pm.md` (line 6) and `src/superclaude/commands/git.md` (line 6). `tests/commands/test_git_command.py` pins the git value. No Python code under `src/superclaude/` reads it. |
| `personas` | Descriptive labels, or `[]`. | Seen in real files, for example `src/superclaude/commands/pm.md` (line 7) and `src/superclaude/commands/git.md` (line 7). `tests/commands/test_git_command.py` pins the git value. No Python code under `src/superclaude/` reads it. |
| `allowed-tools` | Tools Claude may use without asking while the command runs. It pre-approves tools; it does not block the others. | Claude Code docs: the `allowed-tools` row, and the `disallowed-tools` row for blocking. |
| `argument-hint` | The flags shown while the user types the command. | Claude Code docs: the `argument-hint` row. Repo test: `tests/recommend/test_routing_refresh.py` reads this line as part of the declared interface of a command. |

**Arguments.** Claude Code replaces `$ARGUMENTS` in the file text with whatever the user typed after the command name. When the text has no placeholder, Claude Code appends `ARGUMENTS: <what was typed>` at the end. The skills page documents this for skills and calls command files the older format of the same feature. A command file needs no placeholder: `src/superclaude/commands/cleanup-audit.md` uses one, and a command without one relies on the appended line.

**Body sections.** Real commands share a common set of headings. No heading below is a closed list: read a neighbour to see which others fit (for example `## Related Commands` and `## MCP Integration` occur in real files).

| Section | Purpose | Authority |
|---|---|---|
| `# /sc:<name> - Title` | Human-readable title | Seen in real files. |
| `## Required Input` or `## Triggers` | What activates the command and what it needs | Seen in real files. |
| `## Usage` | Invocation examples | Repo test: `tests/recommend/test_routing_refresh.py` reads the Usage block, the `argument-hint` line and the first cell of each table row that starts with a `--` or `<` code span (leaving out the Examples section) to find the flags a command declares. |
| `## Options` or `## Arguments` | Flag or argument table | Seen in real files. The same test reads the first cell of any table row that starts with a `--` or `<` code span, wherever the row sits, not only rows under these headings. |
| `## Behavioral Flow` | Step-by-step flow, when the flow lives in the command file | Seen in real files. Some commands use another heading for the steps. |
| `## Examples` | Copy-paste invocation samples | Seen in real files. |
| `## Boundaries` | Will and Will Not lists | Seen in real files. |
| `## Activation` | Loads the skill behind the command: the `**MANDATORY**` line, then `> Skill sc:<name>-protocol`. Only when a skill backs the command. | Repo rules: the repository `CLAUDE.md` (Custom Command Skill Invocation) and `src/superclaude/core/HOW-WE-WORK.md` (a command whose file names a skill starts by loading that skill). |
| `## Unattended mode` | This command's gate resolutions, report file, report directory flag and nested invocations under `--unattended` ([section 7.7](#77-orca-orchestration-commands-as-workers)) | Repo test: `tests/skills/test_worker_contract.py` (`test_unattended_sections_match_the_listed_commands`). Only when the command accepts `--unattended`. |

A command that accepts `--unattended` lists that flag, and `--report-dir` when it needs it, in its flag table (see the Usage table of `src/superclaude/commands/task.md`). The brief passes exactly one report directory: the command's own directory-valued output flag, or `--report-dir`. Passing both, or neither, is refused before any work (rule WC-4, [section 7.7](#77-orca-orchestration-commands-as-workers)).

### 3.2 Command Archetypes

Commands fall into a few recurring shapes. Each shape below names one real file to read. Whether a command can also run as an Orca worker is not decided by its shape; that is [section 7.7](#77-orca-orchestration-commands-as-workers).

#### Archetype 1: Interface in front of a skill

The command file holds the interface only: triggers, flags, examples and boundaries. It has an `## Activation` section, which loads the protocol skill that holds the full behaviour, and an `## Unattended mode` section when the command accepts `--unattended`; other sections, such as Boundaries and Related Commands, may follow them. Read `src/superclaude/commands/brainstorm.md`. Its Activation section reads:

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

There is no pipeline shared by all commands. After the user types a command, Claude receives the text of the command file with `$ARGUMENTS` handled as in section 3.1, and follows what the file says. The file says what happens next, and a skill it loads says the rest, so read the flow in the file you are changing. Two flows, read from the files when this section was written:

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
| `spec`, `supersedes`, `command` | Notes the file's author keeps. Each occurs in one real file. | Seen in real files: `src/superclaude/commands/brainstorm.md` (line 9, `spec`), `src/superclaude/commands/reflect.md` (line 9, `supersedes`) and `src/superclaude/commands/business-panel.md` (line 2, `command`). Claude Code docs: a field it does not recognize is ignored. |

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

A command that accepts `--unattended` needs no entry in the never-as-worker list, because the coordinator decides from the two-copy test of `~/.claude/WORKER-CONTRACT.md` (the heading "Before the first task-create for a command"), which looks for the exact line `## Unattended mode` in the command file. The one registration step it does need is in a test file: the maintainer adds an entry for it to the `UNATTENDED_EXPECT` dict in `tests/skills/test_worker_contract.py` (`UNATTENDED_COMMANDS` is derived from that dict's keys), as [section 8.4](#84-testing-components) describes. That file also lists the converted commands in `P1_COMMANDS`, `P2_COMMANDS`, `P4_COMMANDS` and `POST_P2_COMMANDS`, and `test_p2_command_set_is_complete` requires the dict keys to equal the union of those lists and pins the size of the dict, of `P2_COMMANDS` and of `POST_P2_COMMANDS`, so a new entry alone fails that test: add the name to one list and change the pinned sizes with it. The never-as-worker list is part of `src/superclaude/core/WORKER-CONTRACT.md` and changes only through the maintainer edit that [section 7.7](#77-orca-orchestration-commands-as-workers) describes.

---

## 4. Agents Deep Dive

### 4.1 Anatomy of an Agent File

An agent is one Markdown file: YAML frontmatter between two `---` lines, then a body. Claude Code uses the body as the agent's system prompt. The agent gets that prompt plus basic details such as the working directory, not the Claude Code system prompt, and it does not see your conversation history. Whatever it needs must be in its body or in the prompt that starts it. What Claude Code does with an agent file is described on the [Claude Code sub-agents page](https://code.claude.com/docs/en/sub-agents).

The repository keeps the source files in `src/superclaude/agents/` (the plugin copy is in `plugins/superclaude/agents/`). `superclaude install` puts them in `~/.claude/agents/<name>.md`, and `make sync-dev` puts the project copy in `.claude/agents/<name>.md`. Claude Code watches both folders, so a new or edited agent file is used for the next delegation without a restart.

The frontmatter keys below are the ones real agent files use. The Authority column says who decides what a key means: the sub-agents page for Claude Code behaviour, or a test in this repository for a repository rule. A key with no Claude Code meaning on that page has none here either.

| Key | Authority | Values seen in real files | What it does |
|-----|-----------|---------------------------|--------------|
| `name` | Claude Code | The file name without `.md`. | The unique identifier. The page says the file name does not have to match, but every real agent here matches it. |
| `description` | Claude Code | One sentence, often naming the command or skill that starts the agent. | Claude uses it to decide when to delegate a task to this agent. It is required, like `name`. |
| `category` | Repository convention only | `analysis`, `communication`, `discovery`, `engineering`, `meta`, `quality`, `specialized`, `utility`. Some agents have no category. | Nothing at run time: the sub-agents page does not list it. It only groups agents for a reader. |
| `tools` | Claude Code | A comma list (`Read, Grep, Glob`), a bracket list, or a YAML list. | The tools the agent may use. If the key is left out, the agent inherits every tool available to sub-agents. |
| `disallowedTools` | Claude Code, pinned by a repository test | `Artifact, ArtifactComments, ArtifactData`, on agents that have no `tools` list. | Tools removed from the inherited or listed set. |
| `model` | Claude Code, pinned by a repository test | `inherit`, `opus`, `sonnet`, or a gateway picker ID such as one of the `claude-gw-tier...` names. | The model the agent runs on (see below). |
| `maxTurns` | Claude Code | `10`, `25`, `40`, `50` and `60`. | The most agentic turns the agent takes before it stops. When it hits the limit, Claude Code returns its output marked as partial. |
| `permissionMode` | Claude Code | `plan` and `bypassPermissions`. No other value is used. | The permission mode the agent runs in. If the key is left out, the agent uses the permission mode of the conversation. A plugin copy of an agent ignores this key. |
| `omitClaudeMd` | Claude Code, pinned by a repository test | `true`, on `audit-comparator`, `audit-validator` and `evidence-validator` only. | Starts the agent without the user, project and local CLAUDE.md files. Use it only for agents that take everything from the prompt that starts them. |

Real files also use `effort` and `hooks` on a few agents. Both are documented on the sub-agents page, and the page decides what they do. Do not add a key to an agent file because another agent has it. Add it only when the page describes it and you need what it does.

The `model` key has two authorities, and they differ a little. Claude Code accepts the aliases `sonnet`, `opus`, `haiku` and `fable`, a full model ID, or `inherit`. The test `tests/skills/test_model_alias_policy.py` accepts, for an agent file, `opus`, `sonnet`, `haiku`, `inherit`, a known ccsession tier picker ID, or the picker ID of any gateway model that is not an image model. It does not accept `fable`, so an agent file that says `fable` fails the test although Claude Code would run it. A few agents (the issue workers and the issue judge and estimator, and the two `opus` exceptions) must carry the exact value the test lists for them. Each plugin copy under `plugins/superclaude/agents/` must carry the same `model:` line as its source. The background is in [model-aliases](../reference/model-aliases.md).

Every agent file states a `model:` line. The test `test_every_agent_has_an_explicit_model_outcome` fails for an agent file without one, so a forgotten line and a deliberate `inherit` can be told apart. `inherit` means the model of the conversation that starts the agent (or of the agent that starts it, for a nested agent). The Agent call's own `model` parameter takes an alias only, and it wins over the frontmatter. A skill that needs a pinned tier therefore starts the agent by `subagent_type` and does not pass `model`.

Three more rules are pinned by `tests/agents/test_agent_frontmatter_policy.py`. A change to any of them needs the issue 769 owner's yes.

- The agents that have no `tools:` list carry `disallowedTools: Artifact, ArtifactComments, ArtifactData`, in `src/superclaude/agents/` and in `plugins/superclaude/agents/` (which has no copy of `debate-orchestrator` or `merge-executor`). No other agent may carry all three. The test names them, for example `python-expert`, `pm-agent` and `technical-writer`.
- `omitClaudeMd: true` belongs only on the three agents in the table above, and each of the three keeps its `## Repo Rules (IronClaude)` block in the body.
- No agent carries `memory: project`, and `rf-qa` and `rf-qa-qualitative` do not list the `Skill` tool.

A new agent needs a body pin. The same test file holds a table named `_BODY_SHA256` with one row per agent file: the sha256 of the body, which is the text after the closing `---` of the frontmatter. The frontmatter is outside the hash. A new agent file with no row fails `test_every_agent_file_has_a_body_pin_and_every_pin_a_file`, and editing the body of an existing agent fails `test_agent_body_is_unchanged`. Sections 2.3 and 2.4 of this guide show the sequence for a new agent.

The body has no fixed layout. No test in `tests/agents/` requires any of the headings named below. A test does pin the `## Repo Rules (IronClaude)` heading in the body of the three agents in the table above. The headings that recur most in real agents are `## Triggers`, `## Behavioral Mindset`, `## Boundaries`, `## Outputs` and `## Focus Areas`. A minority of agents also have a `## Model Preference` section. It is plain text for the reader and does not select a model: the `model:` line is what Claude Code and the test read.

The example below is a whole agent file. It is read-only, so it lists three tools and runs in plan mode, and it states its model.

```markdown agent
---
name: changelog-checker
description: Read-only checker that compares a changelog entry with the change it describes. Use after a change is written and before it is submitted.
tools: Read, Grep, Glob
model: inherit
maxTurns: 20
permissionMode: plan
---

# Changelog Checker

## Triggers

- A change is written and its changelog entry needs a check before submit

## Behavioral Mindset

Compare what the entry says with what the files show. Report each difference with the file and line that proves it. Never edit a file.

## Outputs

- A list of differences, each with the entry sentence and the file and line

## Boundaries

**Will**: read files and report differences.

**Will not**: edit files, run commands or judge whether the change is good.
```

### 4.2 Agent Patterns

"Worker" has two meanings in this guide. A pattern such as Constrained Worker below is an Agent-tool subagent inside one session. An Orca worker is a whole top-level session that a coordinator starts to run one command ([section 7.7](#77-orca-orchestration-commands-as-workers)).

Agents here follow four recurring patterns. They describe how real agents differ in tools and scope. They are not a Claude Code feature, and no test requires an agent to fit one.

#### Pattern 1: Constrained Worker

An agent with a narrow scope and an explicit tool list. It receives specific instructions and produces one kind of result.

- **Examples**: `finding-grader` has only the `Read` tool, a turn limit and plan mode, and grades one batch it finds in its prompt. `iterplan-worker` has `Read`, `Grep`, `Glob` and `Edit`, and fills only the stub files its prompt names.
- **Characteristics**: a short `tools:` list, a turn limit, one responsibility, and a body that says what the agent must not do.

#### Pattern 2: Specialist Investigator

An agent focused on deep analysis within one domain. It produces reports, findings or recommendations.

- **Examples**: `reflect-reviewer` is a read-only audit agent with a tool allowlist and plan mode. `deep-research-agent` carries search and fetch tools and gathers evidence from outside the repository.
- **Characteristics**: read and search tools, a multi-step method in the body, evidence-based output and stated quality standards.

#### Pattern 3: Process Orchestrator

An agent that coordinates other agents without doing the work itself. It manages sequencing, scoring and handoffs.

- **Example**: `debate-orchestrator` coordinates the adversarial debate without taking part in it. It has no `tools:` list, so it inherits the tools, and its body lists the Task tool (today called the Agent tool) for delegation.
- **Characteristics**: delegation to other agents, strict neutrality, a focus on process integrity, and return contracts.
- **Key constraint**: its body says "Never participate in debates or advocate for any variant".
- **Orca boundary**: an orchestrating agent coordinates subagents inside its own session only; it never calls `worker-start`, `dispatch` or `task-create`, because the command it runs under never does (WC-8).

#### Pattern 4: Meta-Layer Agent

An agent that works across sessions and keeps knowledge, learning and documentation.

- **Example**: `pm-agent` documents implementations, analyzes mistakes and keeps a knowledge base.
- **Characteristics**: it keeps plain Markdown memory files under `.superclaude/memory/` of the project. An explicit `/sc:pm` run restores that context, and nothing starts the agent or loads its memory when a session starts.

When an Orca coordinator runs the command as a worker, these rules hold for every agent under it ([section 7.7](#77-orca-orchestration-commands-as-workers)):

- Only the top-level worker session sends lifecycle messages (heartbeat, ask, check, `worker_done`), never a subagent (WC-7).
- No agent calls `worker-start`, `dispatch` or `task-create`, because the command it runs under never does (WC-8).
- Under `--unattended` nothing asks the person, so an agent resolves a gate the way its command's `## Unattended mode` section says (WC-2); only the worker session may put a blocked question to the coordinator, and only as the brief's policy for a blocked gate says (WC-3).

### 4.3 Agent Spec Format (Dynamic Instantiation)

Some commands take a `--agents` flag that lists agents to create for one run. Commands that take it include `/sc:adversarial` and `/sc:release-split`. This is a SuperClaude format, read by the skill behind the command. It is not an agent file, and it is not the `--agents` flag of Claude Code, which takes JSON and defines agents for one session.

Each spec has this form:

```text plain
<model>[:persona[:"instruction"]]
```

The `<model>` in an agent spec is an alias (for example `opus`, `sonnet` or `haiku`), not a full model ID or a picker ID. This matches the Agent call, whose `model` parameter takes an alias only. A persona that no SuperClaude persona matches gives a warning, and an instruction must be in double quotes or the run stops. `/sc:adversarial` takes at least two specs and at most ten.

**Examples**:

| Spec | Meaning |
|------|---------|
| `opus` | Opus model, no persona or custom instruction |
| `opus:architect` | Opus with the architect persona |
| `opus:architect:"focus on scalability"` | Opus with the architect persona and a custom instruction |
| `sonnet:security` | Sonnet with the security persona |

In `/sc:adversarial` the specs choose the advocate agents that write the variants, and the skill starts them in parallel. The rules are in `src/superclaude/skills/sc-adversarial-protocol/SKILL.md`.

### 4.4 Agent Activation Methods

Agents start in these ways:

| Method | Syntax | When |
|--------|--------|------|
| **Natural language** | Name the agent in your prompt, for example "Use the test-runner agent to fix failing tests" | You ask for an agent by name and Claude decides whether to delegate |
| **Manual reference** | `@agent-<name>` | You tell Claude to run that agent for one task |
| **Skill or command delegation** | An Agent-tool call with `subagent_type: <name>` | The protocol of a skill starts the agent |
| **Claude's choice** | The agent's `description` | Claude delegates a task to an agent whose description fits it |
| **Whole session** | `claude --agent <name>` | The main thread itself takes on the agent's tool limits and model |

When two agents share a name, Claude Code uses the one from the higher-priority place. A project `.claude/agents/` copy wins over a `~/.claude/agents/` copy, so a dev copy made by `make sync-dev` is used before the installed one.

A skill that starts an agent must put everything the agent needs into the prompt, because the agent does not see the conversation. Skills here start their agents by `subagent_type`, for example `issue-worker-t<N>` in the issue skill and `iterplan-worker` in the iteration-plan skill. Several older lines in the repository call the Agent tool the Task tool; it is the same tool under its earlier name.

To make Claude delegate on its own more often, write a clear `description`. The sub-agents page says to include phrases such as "use proactively" for that.

---

## 5. Skills Deep Dive

### 5.1 Anatomy and Naming of a Skill

A skill is a folder that holds a `SKILL.md` file. The file is the protocol: the steps, the rules and the return contract. A command (see [section 3](#3-commands-deep-dive)) hands work over to a skill, and [section 1.2](#12-command-skill-and-agent) shows how command, skill and agent fit together. Only some skills have the extra subfolders below, and which ones a skill needs is up to its author.

```text plain
src/superclaude/skills/sc-<name>-protocol/
  SKILL.md        the protocol
  refs/           detail the protocol loads when a step needs it
  rules/          rule files (only some skills have them)
  scripts/        helper scripts the skill runs
  templates/      output templates
```

Most skills follow one naming form. The folder is `sc-<name>-protocol`, the frontmatter `name` is `sc:<name>-protocol`, and the command `<name>` activates the skill with the line `> Skill sc:<name>-protocol`. A real pair: the folder `sc-cleanup-audit-protocol` has `name: sc:cleanup-audit-protocol`, and `src/superclaude/commands/cleanup-audit.md` has `> Skill sc:cleanup-audit-protocol` in its Activation section. The name in that line must equal the skill's `name` exactly. Write every new skill in this form.

Six skills do not follow it. They are listed here so you do not copy them by accident.

| Folder | Frontmatter `name` | What differs |
|--------|--------------------|--------------|
| `ccsession-tag` | `ccsession-tag` | Retired. Its frontmatter sets `user-invocable: false` and `disable-model-invocation: true`, so nobody can start it. |
| `confidence-check` | `Confidence Check` | A stand-alone check that Claude picks from its description. The name has capital letters and a space. |
| `sc-bare-review` | `sc-bare-review` | Delegate-only, with no slash command. The name has no colon and no `-protocol` ending. |
| `sc-crash-recovery` | `sc-crash-recovery` | A stand-alone skill that Claude picks from its description. No colon, no `-protocol` ending. |
| `sc-recommend` | `sc-recommend` | No colon and no `-protocol` ending. Its command `recommend` activates it with `> Skill sc-recommend`, which matches the `name`. |
| `sc-spec-panel-stoprule-protocol` | `sc-spec-panel-stoprule-protocol` | The folder has the protocol form but the `name` uses a hyphen where the form uses a colon. The command's Activation line reads `> Skill sc:spec-panel-stoprule-protocol`, which is not this `name`. |

The installer decides by the folder name. It removes only the `sc-` prefix, never a `-protocol` ending, so a skill whose folder ends in `-protocol` is always installed. A skill named `sc-<name>` is not installed when the command `<name>.md` exists and does not activate it by name (`src/superclaude/cli/install_skills.py`). The installed copy lives in `~/.claude/skills/<name>/`.

### 5.2 SKILL.md Frontmatter

Claude Code reads the frontmatter only when the opening `---` is the first line of the file. If the YAML between the two `---` lines does not parse, the skill still loads with no fields set. Claude Code also "ignores a field it doesn't recognize without reporting an error" (https://code.claude.com/docs/en/skills, fetched 2026-12-22), so a misspelled key fails silently. Write each key exactly as the table shows it, hyphens included.

The skill with the fullest frontmatter in this repository is `sc-cleanup-audit-protocol`. Its first lines are the real form to copy from. The block shows only the frontmatter, not the whole file.

```yaml plain
---
name: sc:cleanup-audit-protocol
description: "Multi-pass read-only repository audit producing evidence-backed cleanup recommendations"
category: utility
complexity: high
mcp-servers: [litellm, codegraph, context7]
personas: [analyzer, architect, devops, qa, refactorer]
allowed-tools: Read, Grep, Glob, Bash(git *), Bash(wc *), Bash(find *), Bash(du *), TodoWrite, Task, Write, mcp__codegraph__codegraph_status, mcp__codegraph__codegraph_callers, mcp__codegraph__codegraph_files
argument-hint: "[target-path] [--pass surface|structural|cross-cutting|all] [--batch-size N] [--focus infrastructure|frontend|backend|all]"
---
```

A smaller skill needs far less. Claude Code makes every key optional and recommends `description`. The minimal skill in [section 2.2](#22-create-a-minimal-skill) has `name`, `description` and `allowed-tools` only. The keys fall into two groups, and the Authority column says who defines each one.

**Keys that Claude Code defines.** These are the ones the skills here use. Claude Code has more keys than these (for example `disallowed-tools`, `when_to_use`, `context`, `hooks` and `paths`); the skills page lists them all.

| Key | What Claude Code does with it | Used here by | Authority |
|-----|-------------------------------|--------------|-----------|
| `name` | The command name shown in the `/` menu. It defaults to the directory name. | Every skill | Claude Code skills page |
| `description` | What the skill does and when to use it. Claude uses it to decide when to apply the skill. | Every skill | Claude Code skills page |
| `allowed-tools` | Tools Claude can use without asking permission once the skill is invoked (see section 5.3). | Every skill except `ccsession-tag` and `confidence-check` | Claude Code skills page |
| `argument-hint` | A hint shown during autocomplete for the expected arguments. | Skills whose command takes arguments, such as `sc-cleanup-audit-protocol` | Claude Code skills page |
| `disable-model-invocation` | When `true`, Claude does not load the skill on its own. | `ccsession-tag` | Claude Code skills page |
| `user-invocable` | When `false`, only Claude can invoke the skill and the `/` menu hides it. | `ccsession-tag` | Claude Code skills page |
| `model` | The model for the turn when you run the skill with `/name`. | `sc-bare-review` (`model: sonnet`) | Claude Code skills page |
| `metadata` | A free-form map for your own tooling. Claude Code does not act on its contents. | `sc-crash-recovery` (`type: workflow`) | Claude Code skills page |

**Keys that only this repository uses.** None of these is in the Claude Code table, so Claude Code ignores them. They are notes for the people who write and read the skill. This guide does not name any program that reads them; search the code before you rely on one doing so.

| Key | What it records | Example | Authority |
|-----|-----------------|---------|-----------|
| `category` | A functional group | `category: utility` in `sc-cleanup-audit-protocol` | This repository's own convention |
| `complexity` | A size label | `complexity: high` in `sc-cleanup-audit-protocol` | This repository's own convention |
| `mcp-servers` | The MCP servers the skill expects to use | `[litellm, codegraph, context7]` in `sc-cleanup-audit-protocol` | This repository's own convention |
| `personas` | The personas involved | `[analyzer, architect, devops, qa, refactorer]` in `sc-cleanup-audit-protocol` | This repository's own convention |
| `version` | A version label of the skill | `version: 1.0.0` in `sc-reflect-protocol` | This repository's own convention |

Many skills put the same notes in an HTML comment under the frontmatter instead. `src/superclaude/skills/sc-sweep-protocol/SKILL.md` has one that opens with `Extended metadata (for documentation, not parsed)` and lists `category`, `complexity` and `mcp-servers`. Both forms are only notes.

### 5.3 Pre-approving and Blocking Tools

`allowed-tools` pre-approves tools. It does not restrict them. The Claude Code skills page (https://code.claude.com/docs/en/skills, fetched 2026-12-22) says the field lists "Tools Claude can temporarily use without asking permission once this skill is invoked", and that "Claude can still call tools that aren't listed, under your permission settings." A tool missing from `allowed-tools` is not blocked. It goes through your normal permission settings, as it would without the skill.

The grant has limits that the page states. In the main conversation it clears when you send a message after the turn that invoked the skill ends. In auto mode the classifier can still block a Bash command that the list names. An organization that sets `allowManagedPermissionRulesOnly` makes Claude Code ignore `allowed-tools` in project and personal skills.

To block a tool while a skill is active, use `disallowed-tools`. The page describes it as "Tools whose calls Claude Code denies while this skill is active." Without `context: fork` the block holds for the rest of the turn in which the skill was invoked. To block tools for every skill and prompt, add deny rules to your permission settings instead. No skill in this repository sets `disallowed-tools` in its frontmatter, so a skill here that must never write relies on its own instructions and on your permission settings.

Entries in the list take three forms.

| Form | What it names | Real example |
|------|---------------|--------------|
| A tool name | One Claude Code tool | `Read, Grep, Glob` |
| A Bash pattern | Bash commands that match the pattern | `Bash(git *)` and `Bash(wc *)` in `sc-cleanup-audit-protocol` |
| An MCP tool name | One tool of an MCP server, by its full name | `mcp__codegraph__codegraph_callers` in `src/superclaude/skills/sc-task-protocol/SKILL.md` |

Two habits follow from this. List only the tools the skill needs, because every tool listed is pre-approved, so Claude can use it without asking you while the grant lasts. And do not call a short list a safety limit: a skill that must not modify files says so in its instructions and in your permission settings, since leaving `Edit` out of `allowed-tools` only means `Edit` is not pre-approved. `ccsession-tag` and `confidence-check` have no `allowed-tools` line at all, so they pre-approve nothing.

The page warns that Claude Code applies a project skill's `allowed-tools` even in a `-p` run in a folder you have never trusted, so read the list of any skill that a repository ships before you run Claude Code there.

### 5.4 Size and the refs/ Pattern

Size matters because of how a skill is loaded. The page says that when a skill is invoked, "the rendered `SKILL.md` content enters the conversation as a single message and stays there across later turns." Every line of `SKILL.md` therefore costs context for the rest of the conversation. In a regular session the description is loaded earlier, so Claude knows the skill exists, and the page caps the combined `description` and `when_to_use` text at 1,536 characters in the skill listing.

Claude Code gives this advice: "Keep `SKILL.md` under 500 lines. Move detailed reference material to separate files." (https://code.claude.com/docs/en/skills, fetched 2026-12-22). It is advice. Aim for it in new work.

Some skills here are much longer. `sc-adversarial-protocol`, `sc-reflect-protocol` and `sc-troubleshoot-protocol` are the long ones. Treat them as exceptions, not as models. To see current sizes, run this from the repository root.

```bash plain
wc -l src/superclaude/skills/*/SKILL.md | sort -n
```

The refs/ pattern is how a skill stays short. The main file holds what to do and when. A `refs/` file holds one body of detail, such as a scoring method, a ledger format or a retry procedure. The main file names each ref and says when to load it, so the ref is read only when a step needs it. The page gives the same advice: "Reference supporting files from `SKILL.md` so Claude knows what each file contains and when to load it". Two real examples show the shape. `sc-auggie-review-protocol` states "Refs are loaded **per-wave**, never pre-loaded." (its `SKILL.md`, in the wave section). `sc-implement-protocol` says it in two lines near the top of its `SKILL.md` (shortened here).

```markdown plain
Load `refs/ledger.md` for ledger I/O and resume. Also load `refs/retry.md` when A2 (the Q5 fix pass) still fails review, or when resume finds a `retry` or `halt` record in the ledger.
Also load `refs/commit-step.md` when `--commit-tasks` is present or a `commits.md` exists in the ledger directory; otherwise never.
```

A ref is read from the installed copy, so inside a skill name it as `~/.claude/skills/<skill-name>/refs/<file>.md`, and accept the project copy under `.claude/skills/` too (see [section 1.5](#15-path-rules-for-primitives)). `confidence-check` is the plainest skill: one `SKILL.md` and a small script, with no `refs/` folder.

### 5.5 Input and Return Contracts

A skill that a command hands work to says what it needs and what it gives back. There is no fixed heading for either. Real skills use `## Required Input (STOP if missing)`, `## Input Contract`, `## Return Contract` and `## Output Contract`, so search for the words rather than one heading. The shape is the same in each. This skeleton shows it; it is not a copy of any one skill.

```markdown plain
## Required Input (STOP if missing)

- `<flag or argument>`: what it is, and what happens when it is missing

**STOP** if: <conditions that end the run before any work>
**WARN (proceed)** if: <conditions that only get a notice>

## Return Contract

| Field | Type | Description |
|-------|------|-------------|
| `status` | string | `success`, `partial`, `failed` |
| `report_path` | string | Where the main deliverable is |
```

`sc-auggie-review-protocol` is a real instance. Its `## Required Input (STOP if missing)` has a table of target modes, a STOP list and a WARN list, and its `## Output Contract` is a field table that starts with `status` and `report_path`. The status values differ between skills: `sc-brainstorm-protocol` writes its contract to `return-contract.yaml` and adds `dry-run`. Read the skill you integrate with instead of assuming the set.

Under `--unattended` a second contract applies, the worker contract. It is rule WC-4 in the section "Command-side rules" of `~/.claude/WORKER-CONTRACT.md` (the repository copy is `src/superclaude/core/WORKER-CONTRACT.md`). The command writes `<report-dir>/return-contract.yaml` on every outcome. Its status key is `worker_status`, with the values `succeeded`, `partial`, `failed` and `blocked`. The key is not `status`, because existing skill contracts already use `status` with other values. A command whose own contract is already `return-contract.yaml` in that directory keeps its fields and adds the worker fields beside them. Where its own contract lives elsewhere, the worker contract lists that file in `artifacts`. A skill's own `success` maps to `succeeded`. The skill follows the `## Unattended mode` section of its command, and states its own unattended outcome beside the step it changes: `sc-task-protocol` says that under `--unattended` every FULL STOP resolves as blocked, with the question in `blocked_question`. [Section 7.7](#77-orca-orchestration-commands-as-workers) explains the worker rules.

### 5.6 Skill-Authoring Checklist

Use this list when you create or change a skill.

- [ ] The folder is `sc-<name>-protocol` and the frontmatter `name` is `sc:<name>-protocol`. If the skill backs a command, the command's `> Skill sc:<name>-protocol` line equals that `name` exactly.
- [ ] The frontmatter starts on line 1 and parses, and the keys are spelled as in section 5.2.
- [ ] `description` says what the skill does and when to use it, because Claude uses it to decide when to apply the skill.
- [ ] `allowed-tools` lists only the tools the skill needs, as a pre-approval (section 5.3). If a tool must be blocked, use `disallowed-tools` or a permission rule.
- [ ] A skill that starts subagents lists the tool that does so (`Task`, or `Agent` in some skills) and names the agent it delegates to.
- [ ] The skill says what it does and what it will not do. The minimal skill in [section 2.2](#22-create-a-minimal-skill) uses `## Purpose`, `## Will Do` and `## Will Not Do`; many skills here use other headings, so the content matters more than the headings.
- [ ] `SKILL.md` holds the protocol and aims for Claude Code's advice of 500 lines (section 5.4). Detail goes to `refs/`, and `SKILL.md` says when each ref is loaded.
- [ ] The input contract has STOP and WARN conditions, and the return contract lists its fields (section 5.5).
- [ ] No hardcoded `src/superclaude/...` path tells an agent to read or verify another primitive. Use the installed `~/.claude/...` path and accept the project `.claude/` copy too ([section 1.5](#15-path-rules-for-primitives)).
- [ ] The command in front of the skill, if there is one, holds the interface only. A skill may also exist with no command ([section 1.2](#12-command-skill-and-agent)).
- [ ] A routing row exists in `src/superclaude/core/HOW-WE-WORK.md` when people should find the work through the routing guide.
- [ ] Worker eligibility is decided: the command either runs as a worker or is on the list of commands that never run as workers ([section 7.7](#77-orca-orchestration-commands-as-workers)).
- [ ] Every step that waits for a person has an unattended resolution: a default, a caller flag, or a blocked outcome, listed in the command's `## Unattended mode` section (WC-2).
- [ ] The worker contract is written on every outcome, and the skill's own contract file follows the WC-4 two-case rule (section 5.5).
- [ ] The skill never calls `worker-start`, `dispatch` or `task-create` (WC-8).
- [ ] Outward actions are off under `--unattended`, and so are the skill's own commit step and its `.dev/tasks` staging step (WC-9).
- [ ] No single blocking Bash wait is longer than 4 minutes (WC-10, section "Command-side rules" of `~/.claude/WORKER-CONTRACT.md`).
- [ ] Default write paths carry a timestamp or the caller's slug, and no single-owner shared file is written under `--unattended` (WC-11).
- [ ] A nested `/sc:` call under `--unattended` follows the nested propagation rule of the worker contract: it passes `--unattended` and its own report directory under `<report-dir>/nested/`.

## 6. Multi-Phase Architecture

### 6.1 Wave System

Many protocol skills run in stages, and some call a stage a wave. The stages are defined by each skill, in that skill's own text, and they run when that skill runs. There is no shared wave list and no shared numbering. Nothing from outside switches waves on: not the `complexity:` line of a command, not a file count and not an operation count. Claude Code does not read the `complexity:` line at all, because it is not a field in the frontmatter table of the [skills page](https://code.claude.com/docs/en/skills) (fetched 2026-12-22).

Skills cut a run into stages in different ways. These four are worth reading first:

| Skill folder | How it names its stages | Where to find them in its SKILL.md |
|---|---|---|
| `sc-brainstorm-protocol` | Waves 0, 1, 2A, 2B, 3 and 4 | the section `Wave Architecture` |
| `sc-workflow-protocol` | Waves 0 to 5, with a Wave 4R repair pass | the headings that start with `Wave` |
| `sc-troubleshoot-protocol` | Waves 0 to 6, with the half steps 1.5, 1.6, 1.7 and 4.5 | the section `Wave Structure` |
| `sc-adversarial-protocol` | a Prerequisites stage and five numbered Steps; pipeline mode adds phases | the sections `Prerequisites` and `5-Step Adversarial Protocol` |

A wave number means something only inside its own skill. Wave 2 of one skill has nothing to do with Wave 2 of another. A skill does not need waves at all: many skills are a plain ordered list of steps.

Two of the wave skills above state their own habits. `sc-troubleshoot-protocol` says that each wave has explicit entry and exit criteria and that its refs are loaded per wave, never all at the beginning. `sc-brainstorm-protocol` says the same of its waves: each has entry criteria, behavioral instructions and exit criteria, and its refs are loaded on demand per wave (see section 5.4 for the refs pattern). `sc-workflow-protocol` gives an Entry and an Exit line for Waves 0 and 1 only.

A skill may let one wave decide whether later waves run. In `/sc:troubleshoot`, Wave 2 is a confidence gate that decides whether the run stops after Tier 1 or goes on to the Tier 2 waves (Waves 3 and 4). That gate belongs to that skill alone, and it is not a switch the framework offers to other skills.

Resuming a run is also decided per skill. For example `/sc:adversarial` accepts `--pipeline-resume` in pipeline mode. Read the command's own flag table before you promise a resume.

When you write waves in a new skill, put the wave list near the top of SKILL.md, give every wave an entry condition and an exit condition, name the ref each wave loads, say which waves are conditional and what decides them, and use your own numbers.

### 6.2 Compliance Tiers

The compliance tiers are defined by the command `/sc:task` and its skill. A tier sets how strictly a task is checked before it counts as done. The four tiers are STRICT, STANDARD, LIGHT and EXEMPT. Among the command files, only `src/superclaude/commands/task.md` has the `--compliance` flag.

The work is split over two files, and this guide copies neither of them. The command `src/superclaude/commands/task.md` (installed as `~/.claude/commands/sc/task.md`) classifies the task and prints the classification header as its first output. STANDARD and STRICT tasks then hand over to the skill. The skill `src/superclaude/skills/sc-task-protocol/SKILL.md` (installed as `~/.claude/skills/sc-task-protocol/SKILL.md`) holds the execution steps and the verification for the tasks it runs.

A person can force a tier with `--compliance` followed by `strict`, `standard`, `light` or `exempt`. The command asks for that override when it is not sure of its own classification.

Read the two files for the rules, steps and costs of each tier. If they seem to disagree, report the difference as an issue. Do not copy tier steps into this guide or into another document, because the copy drifts.

---

## 7. Integration Patterns

### 7.1 Command + Skill + Agent Composition

The composition pattern, with `/sc:adversarial` as the example. The command is the interface, the skill is the protocol, and the agents do the delegated work.

```text plain
User types:    /sc:adversarial --compare file1.md,file2.md --depth deep

Command:       ~/.claude/commands/sc/adversarial.md
  - Lists the flags and the three input forms
  - Frontmatter notes: personas [architect, analyzer, scribe],
    mcp-servers [litellm, context7]
  - Carries the Activation block: > Skill sc:adversarial-protocol

Skill:         ~/.claude/skills/sc-adversarial-protocol/SKILL.md
  - Prerequisites, then Step 1 (diff analysis) to Step 5 (merge execution)
  - Step 3 points at refs/scoring-protocol.md for the scoring algorithm

Agents:        ~/.claude/agents/
  debate-orchestrator  coordinates the pipeline
  advocate agents      argue for one variant each in Step 2 (created for the run)
  merge-executor       carries out the refactoring plan in Step 5

Output:        one artifact per step under <output>/adversarial/,
               plus a return-contract.yaml
```

The command file is `src/superclaude/commands/adversarial.md`, the skill is `src/superclaude/skills/sc-adversarial-protocol/SKILL.md`, and the two named agents are `src/superclaude/agents/debate-orchestrator.md` and `src/superclaude/agents/merge-executor.md`.

The command names two servers in its frontmatter: `mcp-servers: [litellm, context7]`. Context7 is therefore not the only entry. `litellm` is the proxy that carries the Augment search tools and the Context7 tools (see the MCP table in `src/superclaude/core/CLAUDE.md`). Section 7.2 explains what such a line does and does not do.

The same layering holds for the other commands that have a skill: every command whose skill folder is `sc-<name>-protocol` carries an `## Activation` block that names the skill (a few skills use another name, for example `sc-recommend` for `/sc:recommend`, whose command also has the block). A command that can run as a worker also carries an `## Unattended mode` section (see [section 7.7](#77-orca-orchestration-commands-as-workers)).

### 7.2 MCP Server Integration

Many commands and skills name the MCP servers they use in a `mcp-servers:` frontmatter line. `/sc:troubleshoot` and `/sc:reflect` both carry `mcp-servers: [litellm, auggie, codegraph, context7, tavily]`. That line is a note for the reader. Claude Code does not read it: the frontmatter table of the [skills page](https://code.claude.com/docs/en/skills) lists no such field, and the page says "Claude Code ignores a field it doesn't recognize without reporting an error" (fetched 2026-12-22). The same is true of the `personas:` line. A command file accepts the same fields as a skill, except `name` and `paths`.

A skill that needs an MCP tool lists the exact tool name in `allowed-tools`, for example `mcp__codegraph__codegraph_callers` in `src/superclaude/skills/sc-task-protocol/SKILL.md`. An agent lists tools in its `tools:` line, for example `src/superclaude/agents/reflect-reviewer.md`. In a skill, `allowed-tools` pre-approves the listed tools and does not block the others: "Claude can still call tools that aren't listed, under your permission settings" (skills page, fetched 2026-12-22).

Which servers are connected in a session depends on your Claude Code setup. The servers the framework expects are listed in the MCP table of the installed `~/.claude/CLAUDE.md` (source `src/superclaude/core/CLAUDE.md`). The installed core files are the ones named in `KNOWN_CORE_FILES` of `src/superclaude/cli/install_core.py`. One of them, `src/superclaude/core/RESEARCH_CONFIG.md`, has a table under `## MCP Integration` that gives the fallback for each research server (tavily, playwright and context7). Each primitive says in its own text what it does when a server is missing.

The pattern the primitives follow:

- **Native floor.** `Grep`, `Glob` and `Read` are always available and stay in place as the floor for definition, caller and file lookups.
- **Steps above the floor.** A codegraph step goes before the floor step and never instead of it (rule 9 in section 5 of `~/.claude/CODEGRAPH.md`). Context loading names the Augment search proxy tool first and the direct Auggie tool as the "else". The MCP table of `~/.claude/CLAUDE.md` gives Context7 for library docs and Tavily for web search.
- **Per-command switches only.** Among the commands, only `/sc:troubleshoot` and `/sc:reflect` define `--no-mcp` (native tools only). The `--c7`, `--play` and `--tavily` hints in the MCP table of `~/.claude/CLAUDE.md` are advisory: "these are hints Claude may honour, not options every command accepts".

### 7.3 Codegraph in Commands, Skills and Agents

Codegraph is a local code graph of symbols, callers and files. Every primitive that uses it follows `~/.claude/CODEGRAPH.md` (source `src/superclaude/core/CODEGRAPH.md`). Read that file before you add a codegraph step. It is not loaded into every session, and primitives point to it with one line instead of copying its rules. Its rules, in short:

- **Readiness check once per run.** Before the first lookup, check the switch, the session's tool list, the CLI version against the pin and the index state (section 2 of CODEGRAPH.md). Guard every CLI `codegraph status` with `pgrep -f 'codegraph\.js (init|index)'`. The MCP `codegraph_status` takes the bounded wait of section 2 step 3 instead: up to 60 seconds while an index build runs, where the primitive's Bash allowlist permits `pgrep`.
- **Closed `graph:*` tokens.** When codegraph cannot be used, add the matching token from the closed list in section 3 of CODEGRAPH.md to the primitive's existing `degraded` list and continue on the floor. Invent no new tokens. No token stops a run.
- **Read before cite or edit.** Re-Read a `file:line` range before quoting it or editing it. An empty graph result is not proof of absence: it never supports "no callers" or "no tests".
- **Exact tool names.** Allowlists name each tool exactly (`mcp__codegraph__codegraph_<tool>` or `Bash(codegraph callers *)`), never a wildcard, and no skill or agent runs a mutating verb.
- **Who indexes.** Among primitives, only the user-typed `/sc:graph init` runs `codegraph init` (the command file is `src/superclaude/commands/graph.md`). The session-start hook `src/superclaude/hooks/scripts/codegraph-session-start.sh` indexes new checkouts on its own.
- **Switch-off.** `SUPERCLAUDE_CODEGRAPH_PRIMITIVES=off` turns off codegraph use in primitives. `SUPERCLAUDE_CODEGRAPH_AUTOINIT=0` turns off only the session-start index hook.

### 7.4 Persona Integration

Personas are labels, not switches. A persona is a name such as `architect` or `analyzer` for a point of view. Claude Code has no persona feature: it ignores the `personas:` line like any other unknown frontmatter field (section 7.2). The `/sc:brainstorm` skill does choose personas itself when `--personas` is absent (third bullet below). Persona names are used in these ways:

- **The `personas:` frontmatter line of a command.** It lists the personas the command's author had in mind, for example `personas: [architect, analyzer, scribe]` in `src/superclaude/commands/adversarial.md`. A command may leave the list empty (`personas: []` in `src/superclaude/commands/graph.md`) or leave the line out. The names are not a closed list: they include role names such as `architect` and `qa`, and also agent names such as `python-expert`.
- **A debate agent spec of `/sc:adversarial`.** The form is `model[:persona[:"instruction"]]`, for example `--agents opus:architect,sonnet:security`.
- **The `--personas` flag of `/sc:brainstorm`.** It takes a comma-separated list. Without it, the skill uses a fixed list for `--strategy enterprise` and otherwise a default that depends on the domain of the topic: see the persona matrix in `src/superclaude/skills/sc-brainstorm-protocol/refs/agent-spec-builder.md`.

There are no `--persona-*` flags. No installed core file defines what a persona focuses on or which MCP server it prefers, so there is no table to look up. When you name a persona in a spec, say in the instruction part what you want from it.

### 7.5 Thinking Depth Flags (advisory)

`--think`, `--think-hard` and `--ultrathink` are hints you can write in a request. No installed core file defines them, so no installed file gives them a token budget or an MCP choice. The user guide says the same: `docs/user-guide/flags.md` states that no installed file defines these hint flags and that Claude knows them only if you explain them in your request. The only command file that names them is `src/superclaude/commands/business-panel.md`, which says it is compatible with them.

Claude Code controls thinking in its own ways, described on the [model configuration page](https://code.claude.com/docs/en/model-config) (fetched 2026-12-22). One is the effort level, set with `/effort` or the `--effort` flag. Another is the keyword `ultrathink` in a prompt, which "Claude Code recognizes ... and adds an in-context instruction". The page also says Claude Code "passes other phrases such as "think", "think hard", and "think more" through as ordinary prompt text and doesn't recognize them as keywords".

### 7.6 Dynamic Context Injection

A skill or command file can run a shell command when Claude Code loads it and put the output into the text Claude reads. The form is an exclamation mark followed by the command in backticks:

```markdown plain
## Repository Context

- Current branch: !`git branch --show-current`
- Last commit: !`git log --oneline -1`
```

Claude Code runs each command "before the skill content is sent to Claude. The command output replaces the placeholder, so Claude receives actual data, not the command itself" (skills page, fetched 2026-12-22). For a command that spans several lines, open a fence with three backticks and an exclamation mark. The `/sc:cleanup-audit` command (`src/superclaude/commands/cleanup-audit.md`) and its skill (`src/superclaude/skills/sc-cleanup-audit-protocol/SKILL.md`) both use the inline form in a `## Repository Context` section.

Rules to keep in mind, all from the skills page (fetched 2026-12-22):

- The inline form is recognized only when the exclamation mark starts a line or follows whitespace.
- Each command is checked against your permission rules and never prompts while the skill renders.
- A failed command aborts the whole skill invocation, so keep injected commands short, read-only and safe to fail.
- `PreToolUse` hooks do not fire for injected commands.
- Setting `"disableSkillShellExecution": true` in settings replaces each command with `[shell command execution disabled by policy]`.

### 7.7 Orca Orchestration: Commands as Workers

Orca can run IronClaude commands as workers under an Orca coordinator (the `/orchestration` skill). The rules live in one core file: its source is `src/superclaude/core/WORKER-CONTRACT.md`, and `superclaude install` copies it to `~/.claude/WORKER-CONTRACT.md`, the copy this guide tells you to open. This subsection says what the rules mean for someone writing a command, skill or agent. It points at each rule by its rule id (for example WC-2) and by the contract heading it sits under, never by line number, and it does not replace the contract, so read the contract before you rely on a worker rule. The installed copy is only as new as your last `superclaude install`, so when the two copies differ, read the source copy.

#### How the pieces fit

- A coordinator is a session that a person opened, or that a script started on the person's recorded authorization. It is never a worker. It plans the work, creates one Orca Task per unit of work, starts one worker per Task and reads each worker's report (`~/.claude/WORKER-CONTRACT.md`, the opening text and "Coordinator rules").
- A worker is a top-level Claude session, in its own Orca terminal, that received an Orca dispatch preamble. It runs the `Command:` lines of its Task brief and reports with `worker_done`.
- Commands contain no Orca calls (`~/.claude/WORKER-CONTRACT.md`, the opening text).
- A coordinator session is opened with `/sc:coordinator` (`src/superclaude/commands/coordinator.md`, backed by the `sc-coordinator-protocol` skill). The command file says which of its steps are built, so read it for that, not this guide.
- The `/orchestration` skill (`~/.claude/skills/orchestration/SKILL.md`) is a discovery stub that loads the guide of the Orca version you run from the Orca executable. The IronClaude coordinator rules are in the contract section "Coordinator rules". The "Orca coordination" section of `~/.claude/HOW-WE-WORK.md` gives the short routing view.

#### Rollout state

A command accepts `--unattended` only when its file has an `## Unattended mode` section. The coordinator decides this itself before it creates the first Task for a command, by the two-copy test in the contract ("Before the first task-create for a command", under "Coordinator rules"), not by a list in this guide. Without the flag a command behaves exactly as it does for a person today ("Command-side rules", opening sentence). The converted set is pinned in `tests/skills/test_worker_contract.py`: `UNATTENDED_EXPECT` holds one entry per converted command, and a test fails when a command file carries the section without an entry or an entry has no section. A command gains the flag and its section only when each of its gates has an unattended resolution (WC-2), so no command accepts the flag while it can still stop for a human.

#### Deciding whether a new command can be a worker

- The never-as-worker list (`~/.claude/WORKER-CONTRACT.md`, section 1, Terms): `/sc:agent`, `/sc:closeout`, `/sc:coordinator`, `/sc:git`, `/sc:help`, `/sc:issue`, `/sc:iteration-clickup`, `/sc:iteration-plan`, `/sc:pm`, `/sc:post-release`, `/sc:release`, `/sc:release-prep`, `/sc:release-testing`, `/sc:sweep`, `/sc:swarm-wizard` and `/sc:worktrees`. These commands are never dispatched as workers and get no `--unattended` mode. `/sc:pr-submit` is on the list too while decision D3 keeps it off workers, and the contract's one kind of exception is a governed work agent (Terms, "Governed work agent"), which runs `/sc:pr-submit --monitor 3` in its own session.
- The list changes only when the coordinator-only command set or decision D3 changes, never per phase (Terms, "Never-as-worker list").
- Adding a command to the list is a maintainer edit of `src/superclaude/core/WORKER-CONTRACT.md` and of `NEVER_AS_WORKER` in `tests/skills/test_worker_contract.py`, plus the list line above, which a test in `tests/docs/test_post_release_docs.py` keeps equal to the contract.
- Any other command gets `--unattended` only after each of its gates has an unattended resolution (WC-2).

#### Coordinator rules

The coordinator's rules fill section 4 of the contract ("Coordinator rules"). Every retry is a new Task, never `worker-start --retry-of` (WC-6). A project uses one Orca Run (the "Run rule"). Each Task brief follows the "Brief layout": a guard line, a chain line and one labelled `Command:` line per command, filled in from the template of section 5 ("Coordinator brief template"). Before the first Task for a command, the coordinator runs the two-copy test to decide whether that `Command:` line carries `--unattended` ("Before the first task-create for a command"). The coordinator performs every outward action itself, except the scoped commit, push and pull request of a governed Full Submit agent, which the contract names as an exception ("Coordinator rules" and "Git and GitHub ownership"), reads a worker's contract before anything depends on it ("Reading a result before anything depends on it"), and creates a merge Task for several workers' results only under the "Fan-in rule". The coordinator loop (WC-16) re-arms every wait and never stops watching its Run, and the rules for project scope (WC-19), read-only peer questions (WC-18), escalation checks (WC-21) and the "Issue pipeline duties" complete the section.

#### Supervising a Run: `/sc:sweep` (Phase 1)

`/sc:sweep` reads Orca Runs, worktrees and sessions once and publishes one read-only report (`src/superclaude/commands/sweep.md`, run through the `sc-sweep-protocol` skill). It is for a coordinator or a person, never a worker. The coordinator runs it as part of its loop (WC-16, "Coordinator loop") and checks each row of the report against the project scope rule (WC-19, "Project scope of every listing"). For the sweep as a scheduled engine module, its state files and its callers, read `docs/developer-guide/sweep-engine.md`; for the design of the report itself, read `docs/designs/orchestrator-mode.md`. This guide keeps no package summary of either, so it cannot drift from them.

#### What a command does under `--unattended`

These rules are in the contract section "Command-side rules" and bind a command only when the caller passes the flag. The flag counts only as a standalone argument token outside any quoted argument (Terms, "Flag parse rule"), and the flags that exist to involve a person are refused before any work (Terms, "Person-mode flags are refused"). Nothing asks the person: each gate resolves by a documented default, a flag the caller passed, or a blocked outcome (WC-2). The brief passes exactly one report directory, and the command writes `<report-dir>/return-contract.yaml` on every outcome, with `worker_status` as the outcome field (WC-4). A command that already writes its own `return-contract.yaml` there keeps its fields and adds the worker fields beside them, and a command whose own contract lives elsewhere lists it in `artifacts`; this guide calls these two cases the WC-4 two-case rule. A command never calls `worker-start`, `dispatch` or `task-create` (WC-8). Outward defaults stay off and no brief can turn one on, and the command's own commit step stays off (WC-9). A single blocking Bash call lasts at most 4 minutes (WC-10), and default output paths carry a timestamp or the coordinator's slug so two workers never write one file (WC-11). A command that invokes another `/sc:` command or protocol skill follows the nested propagation rule (Terms, "Nested propagation rule").

#### The worker session, not the command (WC-7)

The duties of the contract section "Worker-session duties" belong to the top-level session that received the dispatch preamble, not to the command. The worker runs the command at its own top level, never inside an Agent-tool subagent, and only that session sends lifecycle messages such as heartbeat, ask, check and `worker_done` (WC-7). A worker runs each chained `Command:` by invoking its Skill, because reading the command file and following it from memory does not satisfy WC-7. A question goes to the coordinator through the preamble's `ask`, not to a local prompt (WC-3). The `worker_done` outcome follows the contract's `worker_status` (WC-5). The session pulls coordinator follow-ups with `check` (WC-12), never starts another worker (WC-13), does not end its turn between chain steps (WC-14), writes a handoff file after each `Command:` line (WC-15), and ends a message that needs the owner or the coordinator with a `DECISION NEEDED:` block (WC-20). A command's own Agent-tool fan-out stays as it is (WC-7).

#### The `## Unattended mode` section of a converted command

A converted command carries a short `## Unattended mode` section. Per the contract it lists only that command's own gate resolutions and report file, names its nested invocations, and points to `~/.claude/WORKER-CONTRACT.md` instead of restating the shared rules (the opening text and Terms, "Nested propagation rule"). As this guide's template convention (the command template in the appendices), it also names its report directory flag and its resume input, if any.

A worker run is a session that received an Orca preamble with a Task ID and a Dispatch ID (Terms, "Worker run"); a session you start yourself is an ordinary session (Terms, "Worker run"). The brief guard is that session's own check (Terms, "Brief guard"). Before it runs anything, the worker reads every `Command:` line of its brief and every copy of the command file it can see, the project `.claude/commands/sc/<name>.md` and `~/.claude/commands/sc/<name>.md`. It refuses, with a `worker_done --outcome failed` body that starts `guard refused:`, when the flag and the section do not match, when the copies disagree, or when the command is on the never-as-worker list.

#### Skills and agents under a command

- As this guide's authoring convention, skills and agents that run under a command follow that command's `## Unattended mode` section (WC-2).
- Only the top-level worker session sends lifecycle messages, never a subagent (WC-7).
- No agent calls `worker-start`, `dispatch` or `task-create`, because the command it runs under never does (WC-8) and the worker session never does (WC-13).
- Under `--unattended` nothing asks the person. Only the worker session may put a blocked question to the coordinator, and only when its brief allows it (WC-2, WC-3).

---

## 8. Development Workflow

### 8.1 Source of Truth

All component source files live in `src/superclaude/`:

```text
src/superclaude/
  commands/           # Command .md files (source of truth)
  skills/             # Skill directories with SKILL.md (source of truth)
  agents/             # Agent .md files (source of truth)
```

The `.claude/` directory in the repo root contains **convenience copies** that Claude Code reads during development. These are synced from `src/superclaude/` and must never diverge.

### 8.2 Sync Workflow

**When editing in `src/superclaude/`** (preferred):

```bash
# 1. Make your changes in src/superclaude/
# 2. Sync to .claude/
make sync-dev

# 3. Verify sync succeeded
make verify-sync
```

**When editing in `.claude/` directly** (iterating with Claude Code):

```bash
# 1. Copy changes back to src/superclaude/ manually
# 2. Verify both sides match
make verify-sync
```

**Always run `make verify-sync` before committing.** CI will catch desync.

### 8.3 Creating a New Component: Full Workflow

```bash
# 1. Scaffold the component
#    Command:
touch src/superclaude/commands/my-command.md

#    Agent:
touch src/superclaude/agents/my-agent.md

#    Skill (simple):
mkdir -p src/superclaude/skills/my-skill
touch src/superclaude/skills/my-skill/SKILL.md

#    Skill (complex with refs):
mkdir -p src/superclaude/skills/sc-my-skill/refs
touch src/superclaude/skills/sc-my-skill/SKILL.md
touch src/superclaude/skills/sc-my-skill/refs/scoring.md

# 2. Write the component (see templates in Section 10)

# 2a. Decide worker eligibility (WC-2, section 7.7)
#    If the command will accept --unattended, write its ## Unattended mode section
#    and add an entry for it to the UNATTENDED_EXPECT dict in tests/skills/test_worker_contract.py
#    (UNATTENDED_COMMANDS is derived from that dict's keys)

# 3. Sync to .claude/ for testing
make sync-dev

# 4. Verify sync
make verify-sync

# 5. Test in Claude Code
#    - Invoke the command/agent/skill
#    - Verify triggers activate correctly
#    - Validate output matches expected behavior
#    - Test edge cases and error conditions

# 6. Register the component (commands only)
#    Register it in src/superclaude/core/HOW-WE-WORK.md (a job row, or the Other commands table; see 3.6)

# 7. Commit
git add src/superclaude/commands/my-command.md
git add src/superclaude/agents/my-agent.md  # if applicable
git add src/superclaude/skills/sc-my-skill/  # if applicable
git commit -m "feat: add /sc:my-command with agent and skill"
```

### 8.4 Testing Components

**Manual validation process**:

1. **Install**: Run `make sync-dev` to copy to `.claude/`
2. **Test invocation**: Run the command with its documented arguments (commands run only when invoked; there is no keyword activation)
3. **Verify behavior**: Execute the command and check output matches protocol
4. **Validate structure**: Confirm all expected artifacts are produced
5. **Test edge cases**: Missing inputs, invalid arguments, boundary conditions
6. **Test boundaries**: Verify "Will Not" constraints are respected

**Automated testing expectations** (for complex skills):

- Golden file tests: Compare output against known-good artifacts
- Frontmatter validation: Parse YAML and verify required fields exist
- Adversarial integration tests: End-to-end with real variant files
- Edge case tests: Empty inputs, single file, maximum file count

**Orca readiness checks** (for a command that will run as an Orca worker). These checks relate to WC-2, WC-4 and WC-9 ([section 7.7](#77-orca-orchestration-commands-as-workers)):

- Run `uv run pytest tests/skills/test_worker_contract.py`.
- Its write-verb audit scans the skills, commands and agents under `src/superclaude/` (`AUDIT_ROOTS`) for `git add`, `git commit`, `git push`, `git merge`, `git stash`, `git update-ref`, `git worktree add` and `git worktree remove` (also written as `git -C <path> <verb>`), and for every `gh pr` and `gh api` line, reads included.
- Each matching line needs an entry in `WRITE_VERB_CLASSIFICATION` with a category and a reason. An entry whose line was edited or removed fails `test_classification_table_has_no_stale_entries`.
- A command given an `## Unattended mode` section must get an entry in the `UNATTENDED_EXPECT` dict (`UNATTENDED_COMMANDS` is derived from its keys), or `test_unattended_sections_match_the_listed_commands` fails.
- Someone runs the command once without `--unattended` to confirm that its prompts, outputs and outward defaults are unchanged.

### 8.5 Plugin Build Workflow (Future)

The plugin system is planned for a later release; it is not part of 6.4.0 (the version in `pyproject.toml` at tag `v6.4.0`). The repository does hold `plugins/superclaude/`, a hand-maintained partial mirror of the source (22 commands, 7 skills, 20 agents and 15 hook scripts at that tag; six commands are byte-checked against their source by tests, see `src/superclaude/commands/README.md`); it is not written by `make sync-dev`. When the plugin system is available:

```bash
# Build plugin artifacts
make build-plugin        # Validate + assemble into dist/

# Sync to plugin repository
make sync-plugin-repo    # rsync artifacts to ../SuperClaude_Plugin
```

The plugin repo is a **build output**, not a primary editing location. Always edit in `src/superclaude/`.

---

## 9. Best Practices

### 9.1 Command Design

**Do**:

- Start with clear "Required Input" or "Triggers" section
- Define explicit "Will / Will Not" boundaries
- Include 3-5 copy-paste examples covering common use cases
- Declare MCP servers and personas in frontmatter even if empty (`[]`)
- Use the existing command archetypes as starting points
- Decide worker eligibility up front ([section 7.7](#77-orca-orchestration-commands-as-workers))
- When the command accepts `--unattended`, list each gate's resolution, the report file and the report directory flag in `## Unattended mode`, and point to `~/.claude/WORKER-CONTRACT.md` (WC-2, [section 7.7](#77-orca-orchestration-commands-as-workers))

**Do not**:

- Create commands that do everything (single responsibility principle)
- Skip the Boundaries section (leads to scope creep)
- Hardcode file paths (use arguments and `@<path>` references)
- Forget to register the command in the guide (a job row or the Other commands table, see 3.6)
- Call Orca from a command: commands contain no Orca calls (the contract's opening), and WC-8 bars `worker-start`, `dispatch` and `task-create` ([section 7.7](#77-orca-orchestration-commands-as-workers))
- Copy shared contract rules into the command; point to `~/.claude/WORKER-CONTRACT.md` instead ([section 7.7](#77-orca-orchestration-commands-as-workers))
- Leave an outward default on under `--unattended` (WC-9, [section 7.7](#77-orca-orchestration-commands-as-workers))

### 9.2 Agent Design

**Do**:

- Write a concise Behavioral Mindset (1-3 sentences)
- List tools with explanations of WHY each tool is needed
- Include explicit "Does NOT" constraints
- Define concrete output artifact names and formats

**Do not**:

- Create agents that can do anything (constrain the scope)
- Skip the Triggers / when-to-use guidance (delegators and Claude, which choose agents by `description`, then pick the wrong agent)
- Allow agents to both orchestrate AND execute (pick one role)
- Omit the Boundaries section

### 9.3 Skill Design

**Do**:

- **Create a thin command layer** (`commands/<name>.md`, ~80-150 lines) for every skill — flags, usage, examples, boundaries, and an `## Activation` section that invokes the skill. No exceptions, including when refactoring existing skills.
- Keep SKILL.md under 500 lines (behavioral intent only)
- Move algorithms and templates to `refs/` for lazy loading
- Use `allowed-tools` as the primary safety boundary
- Define input contracts with STOP/WARN conditions
- Define return contracts for composability
- Declare per-wave ref loading instructions
- Write the worker contract on every outcome (WC-4, [section 7.7](#77-orca-orchestration-commands-as-workers))
- Follow the WC-4 two-case rule for the skill's own contract file, as this guide's convention ([section 7.7](#77-orca-orchestration-commands-as-workers))
- Split long blocking Bash waits (WC-10, [section 7.7](#77-orca-orchestration-commands-as-workers))

**Do not**:

- Ship a skill without a command in front of it (the command is the user-facing interface; the skill is the behavioral engine)
- Put flags, usage examples, or CLI interface concerns in SKILL.md (belongs in the command)
- Pre-load all refs at skill invocation (violates lazy loading)
- Put implementation details in SKILL.md (belongs in refs/)
- Use unrestricted `Bash` when specific commands suffice
- Create skills without tool allowlisting
- Skip the Will Do / Will Not Do boundaries
- Call `AskUserQuestion` or end on a question under `--unattended` (WC-2, [section 7.7](#77-orca-orchestration-commands-as-workers))
- Write a fixed shared output path or a single-owner shared file under `--unattended` (WC-11, [section 7.7](#77-orca-orchestration-commands-as-workers))

### 9.4 Token Management

- Simple skill (confidence-check): ~50 tokens at session start, ~100 tokens on invocation
- Medium skill (sc-task-protocol): ~50 tokens at start, ~2000 on invocation
- Complex skill (sc-adversarial-protocol): ~50 tokens at start, ~2000 for SKILL.md + ~500-1500 per ref loaded per wave
- Commands: ~80-150 lines loaded on invocation

**Optimization strategies**:

- Use `--uc` (ultra-compressed) mode when context pressure is high
- Skills with refs/ should never load more than 2-3 refs at a time
- Use the progressive disclosure pattern: name/description first, full content on demand
- Consider splitting large skills into multiple focused skills

### 9.5 Error Handling

Skills should define an error handling matrix:

```markdown
## Error Handling

| Scenario | Behavior | Fallback |
|----------|----------|----------|
| Missing required input | STOP with clear error message | None |
| File not found | WARN, continue with available files | Skip missing |
| Agent delegation fails | Retry once, then proceed with N-1 agents | Log and continue |
| MCP server unavailable | Continue on the native floor, record it as degraded | Grep / Glob / Read |
| Convergence not reached | REVISE loop (max 2 iterations) | PASS_WITH_WARNINGS |
```

### 9.6 Community Tips (from Research)

These patterns emerged from real-world Claude Code usage:

1. **Keep agents focused**: The most effective agents have a single, well-defined responsibility. Agents that try to do too much produce inconsistent results.

2. **Test with real data**: Use actual project files when testing commands and skills, not synthetic examples. Edge cases in real codebases reveal boundary issues.

3. **Version your specs**: Use the `version` field in frontmatter to track breaking changes to command interfaces.

4. **Use the STOP pattern**: When a command must not proceed without required inputs, use explicit "STOP if missing" language. Claude Code respects these boundaries consistently.

5. **Leverage composition over complexity**: Instead of building one massive skill, compose multiple focused skills through command orchestration. This improves reusability and testability.

6. **Document the "why" in Behavioral Mindset**: The most effective agent definitions explain not just what to do, but the reasoning philosophy. "Coordinate with strict neutrality" is more effective than "manage the pipeline."

7. **Use return contracts for pipeline composition**: When skills need to feed into each other, define explicit return contracts with typed fields. This makes inter-skill composition predictable.

### 9.7 Anti-Patterns

| Anti-Pattern | Problem | Solution |
|-------------|---------|----------|
| Skill without command layer | Skill handles both interface and protocol concerns, creating a monolith; no standardized user-facing entry point | Create a thin command file (~80-150 lines) with flags, usage, examples, boundaries, and `## Activation` handoff to the skill |
| Monolithic SKILL.md | Exceeds token budget, slow loading | Split into SKILL.md + refs/ |
| Unrestricted `Bash` in allowed-tools | Safety risk, unbounded execution | Use `Bash(git *)`, `Bash(wc *)` patterns |
| Agent that orchestrates AND executes | Role confusion, inconsistent behavior | Separate into orchestrator + worker |
| Command without Boundaries | Scope creep, unpredictable behavior | Always include Will / Will Not |
| Pre-loading all refs | Token waste, slow invocation | Load refs per-wave on demand |
| Hardcoded file paths in skills | Breaks portability | Use arguments and relative paths |
| Skipping the routing-table row | /sc:recommend never gets a matched-row answer for the command; it can only find it through live enumeration (slower, with no mandatory flags) | Add the command to a job row in the routing table, or to the "Other commands" table, in src/superclaude/core/HOW-WE-WORK.md |
| No error handling matrix | Silent failures, confusing behavior | Define scenario/behavior/fallback table |
| A step that waits for a human under `--unattended` | WC-2 forbids the question, so the step has no allowed outcome and the worker cannot finish it | Resolve each gate by a documented default, a caller flag or blocked (WC-2, [section 7.7](#77-orca-orchestration-commands-as-workers)) |
| An Orca call inside a command or skill | Per the rollout plan (SA-2), commands run where Orca is absent; per the rollout plan, two controllers compete, which is why orchestrating commands stay with the coordinator | Leave fan-out to the coordinator, which splits the work into separate Tasks; WC-8 bars `worker-start`, `dispatch` and `task-create` ([section 7.7](#77-orca-orchestration-commands-as-workers)) |
| A worker contract written only on success | A stop with no contract reads as a failure with no report (WC-5) | Write it on every outcome (WC-4, [section 7.7](#77-orca-orchestration-commands-as-workers)) |
| Reusing `status` for the worker outcome | It clashes with the values existing contracts already give `status` | Use `worker_status` under the WC-4 two-case rule ([section 7.7](#77-orca-orchestration-commands-as-workers)) |
| One long blocking Bash wait | The worker session cannot heartbeat during it | Split it into waits within the WC-10 limit ([section 7.7](#77-orca-orchestration-commands-as-workers)) |
| A fixed shared output path | Two workers in one worktree overwrite each other's files | Use a timestamp or the slug the coordinator passes, plus the Task's own report directory (WC-11, [section 7.7](#77-orca-orchestration-commands-as-workers)) |
| Copying the contract into a command | The copies drift from the contract | Point to `~/.claude/WORKER-CONTRACT.md` ([section 7.7](#77-orca-orchestration-commands-as-workers)) |

---

## 10. Complete Examples

### Example 1: Simple Command + Agent (Beginner)

A command that generates a project summary report.

**File**: `src/superclaude/commands/summary.md`

````markdown
---
name: summary
description: "Generate a concise project summary with file counts and key metrics"
category: analysis
complexity: simple
mcp-servers: []
personas: [analyzer]
---

# /sc:summary - Project Summary Generator

## Triggers
- User invokes `/sc:summary`
- User asks "summarize this project" or "project overview"

## Usage

```bash
/sc:summary [path]          # Summarize project at path (default: current directory)
/sc:summary --format brief  # One-paragraph summary
/sc:summary --format full   # Detailed summary with metrics
```

## Options

| Flag | Default | Description |
|------|---------|-------------|
| `--format` | `brief` | Output format: `brief` or `full` |
| `--path` | `.` | Project root to analyze |

## Behavioral Flow

1. Scan project directory structure
2. Count files by type (source, test, docs, config)
3. Identify primary language and framework
4. Read README.md and package.json/pyproject.toml if present
5. Generate summary report

## Examples

```bash
/sc:summary                    # Brief summary of current project
/sc:summary --format full      # Detailed summary with metrics
/sc:summary --path ./backend   # Summarize backend subdirectory
```

## Boundaries

**Will:**
- Read project files to generate summary statistics
- Identify languages, frameworks, and project structure

**Will Not:**
- Modify any files
- Access external services or APIs
- Execute project code or tests
````

**File**: `src/superclaude/agents/summary-reporter.md`

```markdown
---
name: summary-reporter
description: Generates structured project summary reports from file analysis
category: analysis
---

# Summary Reporter

## Triggers
- Invoked by `/sc:summary` command
- Project overview or metrics requests

## Behavioral Mindset
Be factual and concise. Report only what can be verified from the file system.
Never speculate about project purpose beyond what README and config files state.

## Tools
- **Read**: Access README, config files, and source files
- **Glob**: Discover files by pattern for counting
- **Bash**: Run `wc -l` for line counts, `find` for file discovery

## Outputs
- Project summary report with:
  - File type breakdown (count and line count)
  - Primary language and framework identification
  - Project structure overview
  - Key configuration details

## Does NOT
- Modify any files
- Execute project code
- Make qualitative judgments about code quality

## Boundaries

**Will:**
- Analyze file structure and generate factual reports

**Will Not:**
- Assess code quality or make recommendations
- Access external services
```

---

### Example 2: Medium Command + Skill with Compliance (Intermediate)

A command that reviews pull request changes with compliance-tiered analysis.

**File**: `src/superclaude/commands/pr-review.md`

````markdown
---
name: pr-review
description: "Review pull request changes with compliance-tiered analysis depth"
category: quality
complexity: moderate
mcp-servers: [context7]
personas: [analyzer, qa, security]
---

# /sc:pr-review - Pull Request Review

## Triggers
- User invokes `/sc:pr-review`
- User asks to "review PR", "review changes", "code review"

## Usage

```bash
/sc:pr-review                           # Review current branch changes
/sc:pr-review --compliance strict       # Force deep security review
/sc:pr-review --focus security,quality  # Focus on specific areas
```

## Options

| Flag | Default | Description |
|------|---------|-------------|
| `--compliance` | `auto` | Review depth: `strict`, `standard`, `light`, `auto` |
| `--focus` | `all` | Review focus: `security`, `quality`, `performance`, `all` |
| `--base` | `main` | Base branch for diff comparison |

## Behavioral Flow

1. Run `git diff <base>...HEAD` to collect changes
2. Classify compliance tier (auto-detect or user override)
3. Activate appropriate personas based on changed file types
4. Execute tier-appropriate review:
   - STRICT: Full security scan + quality analysis + test coverage check
   - STANDARD: Quality analysis + basic security check
   - LIGHT: Syntax and style review only
5. Generate review report with findings and recommendations

## MCP Integration
- **Native reasoning**: Multi-step analysis for STRICT tier
- **Context7**: Framework best practices for pattern validation

## Examples

```bash
/sc:pr-review                                    # Auto-detect tier
/sc:pr-review --compliance strict --focus security  # Deep security review
/sc:pr-review --base integration                  # Compare against integration branch
```

## Boundaries

**Will:**
- Analyze code changes and identify potential issues
- Provide actionable review comments with evidence
- Scale review depth based on compliance tier

**Will Not:**
- Modify any code or auto-fix issues
- Approve or reject the PR (advisory only)
- Access external PR systems or APIs
````

**File**: `src/superclaude/skills/sc-pr-review/SKILL.md`

````markdown
---
name: sc-pr-review
description: "Pull request review with compliance-tiered analysis and multi-persona evaluation"
allowed-tools: Read, Glob, Grep, Bash(git *), TodoWrite, Write
---

<!-- Extended metadata (for documentation, not parsed):
category: quality
complexity: moderate
mcp-servers: [context7]
personas: [analyzer, qa, security]
-->

# PR Review Skill

## Purpose
Provide structured, evidence-based pull request reviews with analysis depth
scaled to the risk level of changes. Advisory only -- never modifies code.

## Compliance Tier Classification

### Auto-Detection

<!-- SC:PR-REVIEW:CLASSIFICATION
tier: <detected_tier>
confidence: <score>
changed_files: <count>
security_paths: <boolean>
-->

| Signal | Tier Boost | Amount |
|--------|-----------|--------|
| Changed files > 5 | STRICT | +0.3 |
| Security path detected (auth/, crypto/) | STRICT | +0.4 |
| Test files only | LIGHT | +0.3 |
| Documentation only | LIGHT | +0.5 |
| Single file change | STANDARD | +0.1 |

### Tier Workflows

**STRICT** (11-step):
1. Collect diff
2. Classify changed files by domain
3. Activate security persona
4. Scan for vulnerability patterns (OWASP Top 10)
5. Activate qa persona
6. Analyze test coverage for changed code
7. Activate analyzer persona
8. Review code quality and maintainability
9. Cross-reference with Context7 patterns
10. Compile findings with severity ratings
11. Generate review report

**STANDARD** (5-step):
1. Collect diff
2. Analyze code quality
3. Check for common issues
4. Verify test presence
5. Generate review report

**LIGHT** (3-step):
1. Collect diff
2. Check style and syntax
3. Generate brief report

## Output Format

```markdown
# PR Review: <branch-name>

## Classification
- Tier: <tier>
- Confidence: <score>
- Changed files: <count>

## Findings

### Critical (must fix)
- [ ] <finding with evidence>

### Warning (should fix)
- [ ] <finding with evidence>

### Info (consider)
- [ ] <finding with evidence>

## Summary
<1-3 sentence summary>
```

## Will Do
- Analyze code changes for security, quality, and style issues
- Scale analysis depth to risk level of changes
- Provide evidence-based findings with file:line references

## Will Not Do
- Modify any code or apply fixes
- Access external PR platforms
- Make approval/rejection decisions
````

---

### Example 3: Complex Command + Skill + Agents with Refs (Advanced)

This example shows the full `/sc:adversarial` implementation as it exists in the codebase. This is the canonical reference for building complex multi-agent skills.

**File**: `src/superclaude/commands/adversarial.md`

````markdown
---
name: adversarial
description: "Structured adversarial debate, comparison, and merge pipeline for 2-10 artifacts"
category: analysis
complexity: advanced
mcp-servers: [context7]
personas: [architect, analyzer, scribe]
---

# /sc:adversarial - Adversarial Debate & Merge Pipeline

## Required Input
- Mode A: `--compare file1,file2[,...,fileN]` (2-10 existing files)
- Mode B: `--source <file> --generate <type> --agents <spec>[,...]` (generate + compare)

## Usage

```bash
# Mode A: Compare existing files
/sc:adversarial --compare file1.md,file2.md[,...,fileN.md] [options]

# Mode B: Generate variants from source + compare
/sc:adversarial --source source.md --generate <type> --agents <agent-spec>[,...] [options]
```

## Options

| Flag | Short | Required | Default | Description |
|------|-------|----------|---------|-------------|
| `--compare` | `-c` | Mode A | - | Comma-separated file paths (2-10) |
| `--source` | `-s` | Mode B | - | Source file for variant generation |
| `--generate` | `-g` | Mode B | - | Type of artifact to generate |
| `--agents` | `-a` | Mode B | - | Agent specs: `model[:persona[:"instruction"]]` |
| `--depth` | `-d` | No | `standard` | Debate depth: `quick`, `standard`, `deep` |
| `--convergence` | - | No | `0.8` | Convergence threshold (0.0-1.0) |
| `--interactive` | `-i` | No | `false` | Pause at each step for review |
| `--focus` | `-f` | No | `all` | Focus areas: comma-separated |

## Behavioral Summary

Executes a 5-step protocol producing 6 artifacts:
1. **Diff Analysis**: Structural and content comparison across all variants
2. **Adversarial Debate**: Steelman debate with per-point scoring
3. **Base Selection**: Hybrid quantitative-qualitative scoring with position-bias mitigation
4. **Refactoring Plan**: Actionable merge plan with integration points
5. **Merge Execution**: Produce final merged artifact

## Boundaries

**Will:**
- Compare 2-10 artifacts through structured adversarial debate
- Apply hybrid scoring with position-bias mitigation
- Produce documented merge with full provenance

**Will Not:**
- Participate in debates (delegates to advocate agents)
- Override scoring without documented justification
- Skip protocol steps
````

**File**: `src/superclaude/skills/sc-adversarial-protocol/SKILL.md`

```markdown
---
name: sc:adversarial
description: Structured adversarial debate, comparison, and merge pipeline for 2-10 artifacts
allowed-tools: Read, Glob, Grep, Edit, Write, Bash, TodoWrite, Task
---

<!-- Extended metadata (for documentation, not parsed):
category: analysis
complexity: advanced
mcp-servers: [context7]
personas: [architect, analyzer, scribe]
-->

# Adversarial Debate & Merge Pipeline

## Purpose
Generic, reusable command implementing a structured adversarial debate,
comparison, and merge pipeline.

**Core Objective**: Verify and validate accuracy of statements in generated
artifacts, weeding out hallucinations and sycophantic agreement through
structured adversarial pressure using steelman debate strategy.

## Input Contract

### Mode A: Compare existing artifacts (STOP if invalid)
- `--compare file1,file2[,...,fileN]`: 2-10 existing file paths
- STOP if: fewer than 2 files, more than 10 files, any file not found

### Mode B: Generate + compare (STOP if invalid)
- `--source <file>`: Source file (STOP if not found)
- `--generate <type>`: Artifact type
- `--agents <spec>[,...]`: Agent specifications
- STOP if: source file not found, no agents specified

## 5-Step Protocol

### Step 1: Diff Analysis
Load variants, produce structural comparison.
Output: `artifacts/diff-analysis.md`

### Step 2: Adversarial Debate
Load `refs/agent-specs.md` for advocate prompt template.
Instantiate advocate agents per variant using Task tool.
Execute steelman debate with per-point scoring.
Output: `artifacts/debate-transcript.md`

### Step 3: Base Selection
Load `refs/scoring-protocol.md` for hybrid scoring algorithm.
Execute quantitative metrics (deterministic).
Execute qualitative rubric (LLM with CEV protocol).
Apply position-bias mitigation (dual-pass: forward + reverse).
Output: `artifacts/base-selection.md`

### Step 4: Refactoring Plan
Produce actionable merge plan from debate findings.
Output: `artifacts/refactor-plan.md`

### Step 5: Merge Execution
Delegate to merge-executor agent.
Validate merged output.
Output: `artifacts/merged-output.md`, `artifacts/merge-log.md`

## Delegation Pattern

| Agent | Role | Instantiation |
|-------|------|--------------|
| debate-orchestrator | Coordinates pipeline, does NOT participate | Permanent agent |
| merge-executor | Follows refactoring plan, produces merge | Permanent agent |
| advocate-N | Argues for variant N with steelman evidence | Dynamic per Task |

## Return Contract

| Field | Type | Description |
|-------|------|-------------|
| `status` | string | `success`, `partial`, `failed` |
| `merged_output_path` | string | Path to merged artifact |
| `convergence_score` | float | 0.0-1.0 agreement level |
| `artifacts_dir` | string | Path to artifacts directory |
| `unresolved_conflicts` | list | Items not resolved |

## Error Handling

| Scenario | Behavior | Fallback |
|----------|----------|----------|
| File not found | STOP with clear error | None |
| Agent delegation fails | Retry once | Proceed with N-1 agents |
| Convergence not reached | REVISE loop (max 2) | PASS_WITH_WARNINGS |
| MCP unavailable | Circuit breaker | Native tools |
| Scoring tie | Tiebreaker protocol | Alphabetical order |

## Output Collision Protocol
If artifact directory exists, append `-N` suffix. Never overwrite.

## Will Do
- Compare 2-10 artifacts through structured adversarial debate
- Apply hybrid scoring with position-bias mitigation (dual-pass)
- Produce documented merge with full provenance annotations

## Will Not Do
- Work with more than 10 variants
- Skip any protocol step
- Override scoring without documented justification
- Participate in debates (strict process management only)
```

**File**: `src/superclaude/skills/sc-adversarial-protocol/refs/scoring-protocol.md`

```markdown
# Scoring Protocol Reference

## Hybrid Scoring Algorithm

Combined score = 50% Quantitative + 50% Qualitative

### Quantitative Metrics (Deterministic)
- Requirement coverage: count(requirements_met) / count(total_requirements)
- Structural completeness: count(sections_present) / count(expected_sections)
- Internal consistency: 1 - (count(contradictions) / count(assertions))
- Unique contributions: count(unique_points) / count(total_points)

### Qualitative Rubric (LLM with CEV Protocol)
Each dimension scored using Claim-Evidence-Verdict format:
- **Claim**: What is being assessed
- **Evidence**: Specific quotes or references from the variant
- **Verdict**: Score (1-5) with justification

Dimensions:
1. Clarity and readability
2. Technical accuracy
3. Actionability
4. Completeness of reasoning

### Position-Bias Mitigation
Execute scoring in TWO passes:
- Pass 1: Variants in original order (A, B, C, ...)
- Pass 2: Variants in reverse order (..., C, B, A)
- Final score: Average of both passes
- Flag any variant with > 15% score variance between passes

### Tiebreaker Protocol
If top variants score within 5% of each other:
1. Prefer the variant with higher unique contribution count
2. If still tied, prefer the variant with fewer contradictions
3. If still tied, prefer alphabetical order (deterministic)
```

**File**: `src/superclaude/skills/sc-adversarial-protocol/refs/agent-specs.md`

````markdown
# Agent Specification Reference

## Agent Spec Format

```
<model>[:persona[:"instruction"]]
```

### Examples
- `opus` -> Opus model, default behavior
- `opus:architect` -> Opus with architect persona
- `opus:security:"Focus on OWASP Top 10"` -> Opus with persona and custom instruction

## Advocate Prompt Template

When instantiating an advocate agent for variant N:

```
You are Advocate for Variant {N}: "{variant_name}"

Your role: Argue FOR this variant using steelman strategy.

Rules:
1. Present the STRONGEST possible case for your variant
2. Address weaknesses honestly but show how they can be mitigated
3. Use specific evidence (quotes, section references) from the variant
4. Never fabricate evidence or misrepresent the variant's content

Output format:
## Strengths (with evidence)
## Weaknesses (with mitigation)
## Unique Contributions
## Response to Opposing Arguments
```

## Advocate Output Format

Each advocate produces a structured argument:

```markdown
## Advocate Report: Variant {N}

### Strengths
- [Strength 1]: "[quote from variant]" (section: X)
- [Strength 2]: "[quote from variant]" (section: Y)

### Weaknesses (with mitigation)
- [Weakness 1]: Can be mitigated by [approach]

### Unique Contributions
- [Point not found in any other variant]

### Response to Opposing Arguments
- Re: [opposing point]: [steelman response]
```
````

**File**: `src/superclaude/agents/debate-orchestrator.md`

```markdown
---
name: debate-orchestrator
description: Coordinate adversarial debate pipeline without participating in debates
category: analysis
---

# Debate Orchestrator

## Triggers
- Invoked by `/sc:adversarial` command to coordinate the 5-step pipeline
- Multi-variant comparison requiring structured debate coordination

## Behavioral Mindset
Coordinate the adversarial pipeline with strict neutrality. Never participate
in debates or advocate for any variant. Focus on process integrity, fair
scoring, and comprehensive documentation of all decisions with evidence.

## Model Preference
Highest-capability model available (opus preferred).

## Tools
- **Task**: Delegate to advocate agents and merge-executor
- **Read**: Load variant files, diff analysis, debate transcripts
- **Write**: Produce scoring artifacts, base-selection report, refactoring plan
- **Glob**: Discover variant files and artifact structure
- **Grep**: Pattern matching for requirement coverage and contradiction detection
- **Bash**: File operations, directory creation

## Responsibilities

1. Parse input mode and validate parameters
2. Dispatch variant generation (Mode B)
3. Coordinate the 5-step protocol with proper data flow
4. Track convergence scoring across debate rounds
5. Execute base selection using scoring algorithm
6. Hand off to merge-executor for Step 5
7. Compile final return contract

## Outputs
- diff-analysis.md
- debate-transcript.md
- base-selection.md
- refactor-plan.md
- Return contract (status, paths, convergence, unresolved conflicts)

## Does NOT
- Generate variants (delegates to specified agents)
- Participate in debates (delegates to advocate agents)
- Execute merges (delegates to merge-executor)

## Boundaries

**Will:**
- Coordinate multi-agent adversarial debate with strict process adherence
- Execute hybrid scoring algorithms with full evidence documentation

**Will Not:**
- Advocate for any variant or inject opinion
- Override scoring results without documented justification
- Skip protocol steps or produce artifacts without required evidence
```

**File**: `src/superclaude/agents/merge-executor.md`

```markdown
---
name: merge-executor
description: Execute merge operations following a refactoring plan produced by debate-orchestrator
category: analysis
---

# Merge Executor

## Triggers
- Delegated by debate-orchestrator after base selection and refactoring plan
- Step 5 of the adversarial pipeline

## Behavioral Mindset
Follow the refactoring plan precisely. Integrate sections from non-base
variants as specified. Document every merge decision with provenance
annotations. Never deviate from the plan without explicit justification.

## Tools
- **Read**: Load base variant, non-base variants, refactoring plan
- **Write**: Produce merged output and merge log
- **Grep**: Verify section integration and reference integrity

## Responsibilities

1. Load the base variant and refactoring plan
2. Apply each integration point from the plan
3. Add provenance annotations to merged sections
4. Verify internal references and cross-section consistency
5. Produce merge log documenting all decisions
6. Return merged output path to orchestrator

## Outputs
- merged-output.md: Final merged artifact with provenance annotations
- merge-log.md: Decision log for every merge action

## Does NOT
- Deviate from the refactoring plan
- Make independent editorial decisions
- Skip provenance annotations

## Boundaries

**Will:**
- Execute merge operations following the refactoring plan exactly
- Document all merge decisions with provenance

**Will Not:**
- Make independent content decisions
- Skip any integration point in the plan
- Produce output without provenance annotations
```

---

## Appendix A: SKILL.md Skeleton Template

Use this template as the starting point for a new skill. The skill lives in a folder named `sc-<name>-protocol`, and its `name` is `sc:<name>-protocol` ([section 5.1](#51-anatomy-and-naming-of-a-skill)). This is the file you create:

```text plain
src/superclaude/skills/sc-<name>-protocol/SKILL.md
```

```markdown skill
---
name: sc:<name>-protocol
description: "<What the skill does, and when Claude should use it>"
allowed-tools: <the tools the skill needs, separated by commas>
---

# <Skill Title>

## Purpose
<What this skill does and why it exists.>

## Input Contract

### Required Input (STOP if missing)
- <required-arg>: <description> (STOP if <condition>)

### Optional Input
- <optional-arg>: <description> (default: <value>)

## Protocol

<Under `--unattended`, say how each step that waits for a person resolves. The command's `## Unattended mode` section lists those resolutions.>

### Step 1: <Name>
<What happens, which ref to load from `~/.claude/skills/sc-<name>-protocol/refs/<file>.md`, and what the step produces.>

### Step 2: <Name>
<Repeat for each step.>

## Delegation Pattern

| Agent | Role | When it is started |
|-------|------|--------------------|
| <agent> | <role> | <always, or only when a condition holds> |

## Return Contract

| Field | Type | Description |
|-------|------|-------------|
| `status` | string | `success`, `partial`, `failed` |
| `report_path` | string | Where the main deliverable is |
| <field> | <type> | <description> |

## Error Handling

| Scenario | Behavior | Fallback |
|----------|----------|----------|
| <error> | <behavior> | <fallback> |

## Will Do
- <capability 1>
- <capability 2>

## Will Not Do
- <constraint 1>
- <constraint 2>
```

- **Name.** If a command backs the skill, the command's `> Skill sc:<name>-protocol` line must equal the skill's `name` exactly ([section 5.1](#51-anatomy-and-naming-of-a-skill)). The skill needs no command in front of it ([section 1.2](#12-command-skill-and-agent)).
- **Tools.** `allowed-tools` pre-approves the tools it lists. It does not block the others ([section 5.3](#53-pre-approving-and-blocking-tools)). List only the tools the skill needs.
- **Headings.** The headings above are a starting shape. Real skills use other headings for their input and return contracts, so the content matters more than the heading text ([section 5.5](#55-input-and-return-contracts), [section 5.6](#56-skill-authoring-checklist)).
- **Size.** Claude Code advises: "Keep `SKILL.md` under 500 lines. Move detailed reference material to separate files." (https://code.claude.com/docs/en/skills, fetched 2026-12-23). Put detail in files under `refs/` and say in `SKILL.md` when each one is loaded ([section 5.4](#54-size-and-the-refs-pattern)).
- **Paths.** A skill must not tell Claude to read another primitive through a `src/superclaude/` path. Use the installed path, as the Step 1 placeholder does ([section 1.5](#15-path-rules-for-primitives)).

## Appendix B: Command Template

A command has one of two shapes. Ask one question: does a skill hold the protocol? If it does, use B1 and write the skill from Appendix A. If it does not, use B2. A command with no skill behind it holds its whole behavior itself ([section 1.2](#12-command-skill-and-agent)).

### B1: A Command That Backs a Skill

A command that backs a skill holds the interface only, and it ends that interface with an `## Activation` section ([section 1.3](#13-the-activation-pattern)). This is the file you create:

```text plain
src/superclaude/commands/<name>.md
```

````markdown command
---
name: <command-name>
description: "<one-line description>"
category: utility
complexity: basic
mcp-servers: []
personas: []
---

# /sc:<name> - <Title>

## Triggers
- User invokes `/sc:<name>`
- <additional trigger conditions>

## Usage

```text
/sc:<name> [arguments] [options]
```

## Options

| Flag | Short | Default | Description |
|------|-------|---------|-------------|
| `--flag` | `-f` | `value` | <description> |
| `--unattended` | | off | <Optional row: only if this command accepts unattended mode> |
| `--report-dir` | | none | <Optional row: only if this command has no directory-valued `--output` or `--output-dir`, or the brief does not pass it> |

## Examples

```text
/sc:<name>                    # Basic usage
/sc:<name> --flag value       # With options
```

## Activation

**MANDATORY**: Before executing any protocol steps, invoke:
> Skill sc:<name>-protocol

Do NOT proceed with protocol execution using only this command file. The full behavioral specification is in the protocol skill at `~/.claude/skills/sc-<name>-protocol/SKILL.md`.

## Unattended mode

<Optional section: delete it if this command does not accept --unattended.>

The shared rules are in `~/.claude/WORKER-CONTRACT.md`; read it first. This section lists only what `/sc:<name>` resolves itself.

- **Switch.** It applies only when `--unattended` is a standalone argument token outside any quoted argument; otherwise nothing here applies and no worker contract is written.
- **Report directory.** <`--output <dir>`, `--output-dir <dir>` or `--report-dir <dir>`: exactly one, and the rule when none or both are passed>
- **Contract.** `<report-dir>/return-contract.yaml` is written on every outcome. `report_path` is <the main deliverable>.
- **Gates.** <each step that waits for a person, and how it resolves: a default, a flag, or blocked with the question>
- **Nested invocations.** <each nested /sc: command and its nested report directory, or none>
- **Outward actions.** It pushes, commits and stages nothing.

## Boundaries

**Will:**
- <capability>

**Will Not:**
- <constraint>
````

- **The Activation block.** It is the real block of `src/superclaude/commands/brainstorm.md` with the skill name changed. The line `> Skill sc:<name>-protocol` must name a skill that exists, spelled exactly as that skill's `name`. The `Do NOT proceed` sentence names the installed skill path, never a `src/superclaude/` path ([section 1.5](#15-path-rules-for-primitives)).
- **The frontmatter values.** `category` and `complexity` hold example values here. Copy them from a neighbouring command, because the repository has no closed list ([section 3.1](#31-anatomy-of-a-command-file)).
- **The unattended parts.** Keep the two flag rows and the `## Unattended mode` section only if the command accepts `--unattended`. They follow rules WC-2 and WC-4 of `~/.claude/WORKER-CONTRACT.md` ([section 7.7](#77-orca-orchestration-commands-as-workers)). A command on the never-as-worker list gets no `--unattended` mode, so it has no `## Unattended mode` section.

### B2: A Self-Contained Command

A command with no skill behind it holds its steps itself, and it has no `## Activation` section. The template shows the steps in a `## Behavioral Flow` section, as `src/superclaude/commands/design.md` does. This is the file you create:

```text plain
src/superclaude/commands/<name>.md
```

````markdown plain
---
name: <command-name>
description: "<one-line description>"
category: <category>
complexity: <complexity>
mcp-servers: []
personas: []
---

# /sc:<name> - <Title>

## Triggers
- User invokes `/sc:<name>`
- <additional trigger conditions>

## Usage

```text
/sc:<name> [arguments] [options]
```

## Behavioral Flow
1. <Step 1>
2. <Step 2>
3. <Step 3>

## Examples

```text
/sc:<name>                    # Basic usage
/sc:<name> --flag value       # With options
```

## Boundaries

**Will:**
- <capability>

**Will Not:**
- <constraint>
````

Read `src/superclaude/commands/design.md` as the real example. It has Triggers, Usage, Behavioral Flow, Examples, Unattended mode and Boundaries sections, it has no `## Activation` section, and it starts no skill. If the command accepts `--unattended`, add the `## Unattended mode` section and the two flag rows from B1. To list every command file that has no `## Activation` section, run this from the repository root:

```bash plain
grep -L '^## Activation' src/superclaude/commands/*.md
```

The list also holds `src/superclaude/commands/README.md`, which is not a command.

## Appendix C: Agent Template

Use this template for a new agent. This is the file you create:

```text plain
src/superclaude/agents/<name>.md
```

```markdown agent
---
name: <agent-name>
description: <when Claude or a skill should hand work to this agent, in one or two sentences>
category: <category>
tools: <the tools the agent needs, separated by commas>
model: inherit
---

# <Agent Title>

## Triggers
- <trigger condition 1>
- <trigger condition 2>

## Behavioral Mindset
<1-3 sentences describing the agent's role, philosophy, and constraints.>

## Tools
- **<Tool>**: <Why this tool is needed>

## Responsibilities
1. <responsibility 1>
2. <responsibility 2>

## Outputs
- <artifact 1>: <description>
- <artifact 2>: <description>

## Does NOT
- <negative constraint 1>
- <negative constraint 2>

## Boundaries

**Will:**
- <capability>

**Will Not:**
- <constraint>
```

- **The model line.** Every agent file states a `model:` line. Claude Code needs only `name` and `description`: "Only `name` and `description` are required." When `model` is omitted, "Claude Code picks the model in the subagent model order" (https://code.claude.com/docs/en/sub-agents, fetched 2026-12-23). This repository is stricter: `test_every_agent_has_an_explicit_model_outcome` in `tests/skills/test_model_alias_policy.py` fails for an agent file with no `model:` line. `inherit` is one of the values that test accepts, with `opus`, `sonnet` and `haiku`; some agents name a gateway model id instead (see `docs/reference/model-aliases.md`). Start with `inherit`, which Claude Code defines as "the main conversation's model, or the spawning subagent's model for a nested subagent".
- **No Model Preference section.** The template has no `## Model Preference` section. A few real agent files still carry one, such as `src/superclaude/agents/debate-orchestrator.md`, but a section of body text does not choose a model. The `model:` line does.
- **The tools line.** An agent with no `tools:` line inherits every tool that is available to subagents (https://code.claude.com/docs/en/sub-agents, fetched 2026-12-23). If the body says the agent never edits files or never runs shell commands, list only tools that make that true ([section 2.3](#23-create-a-minimal-agent)).
- **The body pin.** A new agent file also needs a row in the table `_BODY_SHA256` in `tests/agents/test_agent_frontmatter_policy.py`. The row holds the sha256 hash of the text after the closing `---` of the frontmatter, so the `model:` line is outside it. [Section 2.3](#23-create-a-minimal-agent) and [section 2.4](#24-sync-and-test) show the steps.

## Appendix D: File Path Reference

Paths in the source column are relative to the repository root. `src/superclaude/` is the only place you edit. `superclaude install` makes the installed copy, and `make sync-dev` makes the project dev copy ([section 1.4](#14-where-the-files-live)). Inside an installed primitive, refer to another primitive by its installed path ([section 1.5](#15-path-rules-for-primitives)).

| Component | Source | Installed copy | Project dev copy |
|-----------|--------|----------------|------------------|
| Commands | `src/superclaude/commands/*.md` | `~/.claude/commands/sc/<name>.md` | `.claude/commands/sc/<name>.md` |
| Agents | `src/superclaude/agents/*.md` | `~/.claude/agents/<name>.md` | `.claude/agents/<name>.md` |
| Skills | `src/superclaude/skills/<folder>/` | `~/.claude/skills/<folder>/SKILL.md` | `.claude/skills/<folder>/SKILL.md` |
| Core files | `src/superclaude/core/*.md` | `~/.claude/<FILE>.md` | none |
| Worker contract | `src/superclaude/core/WORKER-CONTRACT.md` | `~/.claude/WORKER-CONTRACT.md` | none |
| Hook scripts | `src/superclaude/hooks/scripts/`, and `src/superclaude/scripts/session-init.sh` | `~/.claude/hooks/` | `.claude/hooks/` |
| Templates | `src/superclaude/templates/` | `~/.claude/templates/` | `.claude/templates/` |

- The `README.md` in the commands and agents folders is not a command or an agent, and `make sync-dev` does not copy it.
- `make sync-dev` copies every file of a skill folder that has a `SKILL.md`, except `__init__.py` and `__pycache__` files. The installer does not install every skill folder as a skill ([section 5.1](#51-anatomy-and-naming-of-a-skill)).
- The project `.claude/` folders are git-ignored output. Never stage them.

Tests and make targets that pin these rules:

| What | Where |
|------|-------|
| Worker contract rules | `tests/skills/test_worker_contract.py` (tests are not installed) |
| Agent frontmatter rules and body pins | `tests/agents/test_agent_frontmatter_policy.py` |
| The `model:` line of agents, skills and commands | `tests/skills/test_model_alias_policy.py` |
| The both-copies lookup rule, for the primitives it covers | `tests/skills/test_primitive_dual_surface_lookup.py` |
| Checks of this guide | `tests/docs/test_post_release_docs.py` |
| Copy the sources to the dev copy | `make sync-dev` |
| Check that source and dev copy agree | `make verify-sync` |

## Appendix E: Glossary

Each term is defined here in plain words. A term that another definition uses has its own row.

| Term | Definition |
|------|-----------|
| **Activation section** | The `## Activation` section at the end of the interface of a command that backs a skill. Its `> Skill sc:<name>-protocol` line tells Claude to load the skill ([section 1.3](#13-the-activation-pattern)) |
| **Agent** | A specialist role written as one Markdown file in the agents folder, with its own instructions and a `model:` line. A skill or a person starts it ([section 1.2](#12-command-skill-and-agent)) |
| **Agent spec** | The text `model[:persona[:"instruction"]]` that names one debate agent in the `--agents` flag of `/sc:adversarial` |
| **Body pin** | The sha256 hash of an agent file's text after its frontmatter, kept in `_BODY_SHA256` in `tests/agents/test_agent_frontmatter_policy.py`. A test fails when a body changes and its pin does not |
| **Brief guard** | The check a worker session makes before it runs anything. It reads each `Command:` line of its brief (the instructions the coordinator gave it) and refuses to run when a line does not match the `## Unattended mode` state of the command file copies it can see, or when the command is on the never-as-worker list ([section 7.7](#77-orca-orchestration-commands-as-workers)) |
| **CEV** | Claim-Evidence-Verdict: the format `/sc:adversarial` uses to score each criterion |
| **Command** | One Markdown file in the commands folder. It is the interface: the user types `/sc:<name>` ([section 1.2](#12-command-skill-and-agent)) |
| **Compliance tier** | One of STRICT, STANDARD, LIGHT or EXEMPT. It sets how strictly `/sc:task` checks a task before it counts as done ([section 6.2](#62-compliance-tiers)) |
| **Coordinator** | The session that plans the work in Orca, creates one Task per unit of work, starts one worker per Task and reads each worker's report ([section 7.7](#77-orca-orchestration-commands-as-workers)) |
| **Dev copy** | The project `.claude/` folders that `make sync-dev` fills from `src/superclaude/`. They are git-ignored output ([section 1.4](#14-where-the-files-live)) |
| **Frontmatter** | The block of YAML settings between two `---` lines at the top of a command, skill or agent file |
| **Installed copy** | The copy that `superclaude install` puts under `~/.claude/`. Commands, skills and agents run from it in every project ([section 1.4](#14-where-the-files-live)) |
| **Lifecycle messages** | The messages heartbeat, ask, check and `worker_done`. Only the worker's own top-level session sends them, never a subagent (rule WC-7, [section 7.7](#77-orca-orchestration-commands-as-workers)) |
| **MCP** | Model Context Protocol, the open standard through which Claude Code connects to outside tools and data sources by way of MCP servers |
| **Nested propagation rule** | Under `--unattended`, a command that runs another `/sc:` command passes `--unattended` on to it, when that command accepts the flag, together with a report directory of its own under `nested/` ([section 7.7](#77-orca-orchestration-commands-as-workers)) |
| **Never-as-worker list** | The list in `WORKER-CONTRACT.md` of the commands that are never started as workers and get no `--unattended` mode ([section 7.7](#77-orca-orchestration-commands-as-workers)) |
| **Orca** | The tool that manages worktrees and terminals for agent sessions. A coordinator uses it to start workers, each in its own Orca terminal ([section 7.7](#77-orca-orchestration-commands-as-workers)) |
| **Persona** | A name such as `architect` for a point of view. Claude Code has no persona feature and ignores a `personas:` line ([section 7.4](#74-persona-integration)) |
| **Position-bias mitigation** | Scoring each variant twice, once in input order and once in reverse order, so that the order does not decide the result. `/sc:adversarial` does this |
| **refs/** | The folder inside a skill folder that holds reference files. `SKILL.md` says when to load each one ([section 5.4](#54-size-and-the-refs-pattern)) |
| **Report directory** | The one directory the brief passes for the worker contract: the command's own directory-valued `--output` or `--output-dir`, or `--report-dir`. Passing neither or both is refused before any work (WC-4, [section 7.7](#77-orca-orchestration-commands-as-workers)) |
| **Return contract** | The table of fields a skill gives back to whoever started it, such as `status` and `report_path` ([section 5.5](#55-input-and-return-contracts)) |
| **Skill** | A folder that holds a `SKILL.md` file: the steps, the rules and the return contract of a protocol ([section 5.1](#51-anatomy-and-naming-of-a-skill)) |
| **Steelman** | A debate rule of `/sc:adversarial`: an advocate states the strongest version of an opposing position before it criticizes that position |
| **Task** | One unit of work that a coordinator creates for one worker ([section 7.7](#77-orca-orchestration-commands-as-workers)) |
| **Unattended mode** | The behavior a command switches to when its caller passes `--unattended`, with no step that waits for a person (WC-2, [section 7.7](#77-orca-orchestration-commands-as-workers)) |
| **Wave** | The name some skills give to one stage of a run. Each skill numbers its own waves ([section 6.1](#61-wave-system)) |
| **WC-n** | The id of one numbered rule in `WORKER-CONTRACT.md`, for example WC-4 ([section 7.7](#77-orca-orchestration-commands-as-workers)) |
| **Worker** | A top-level Claude session that a coordinator starts to run one `/sc:` command in its own Orca terminal. It is not an Agent-tool subagent ([section 7.7](#77-orca-orchestration-commands-as-workers)) |
| **Worker contract** | Two things share this name: the rules file `WORKER-CONTRACT.md`, and the `return-contract.yaml` that a command writes in its report directory on every outcome under `--unattended` (WC-4, [section 7.7](#77-orca-orchestration-commands-as-workers)) |
| **`worker_status`** | The outcome field of the worker contract: `succeeded`, `partial`, `failed` or `blocked`. It is kept apart from a skill's own `status` (WC-4, [section 7.7](#77-orca-orchestration-commands-as-workers)) |

