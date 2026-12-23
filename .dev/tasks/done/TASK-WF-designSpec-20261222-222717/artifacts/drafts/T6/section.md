## 2. Quick Start

This section builds three small files that fit together. The command `/sc:hello` is the interface. It hands over to a skill named `sc:hello-protocol`, which holds the steps. The skill hands the greeting to an agent named `greeter`. The files are practice files: delete them when you finish, and do not commit them. Read [section 1.3](#13-the-activation-pattern) first if the `## Activation` block is new to you. You edit only under `src/superclaude/`; the project `.claude/` copy is made by `make sync-dev` ([section 1.4](#14-where-the-files-live)).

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

## Activation

**MANDATORY**: Before executing any protocol steps, invoke:
> Skill sc:hello-protocol

Do NOT proceed with protocol execution using only this command file. The full behavioral specification is in the protocol skill at `~/.claude/skills/sc-hello-protocol/SKILL.md`.

## Boundaries

**Will:**
- Greet the user and list the available commands

**Will Not:**
- Modify files or run shell commands
````

- The command name comes from the file path: Claude Code turns `commands/sc/hello.md` into `/sc:hello`. Its skills page says a command file accepts the same frontmatter fields as a skill except `name` and `paths`, so the `name:` line is the repository's own convention (`src/superclaude/commands/brainstorm.md` has one too).
- `complexity` takes a value that real commands use: `basic`, `standard`, `enhanced`, `advanced`, `low`, `moderate`, `high` or `meta`. `simple` is used by no command, so do not write it. `category: utility` and `mcp-servers: []` also occur in real commands. A guide test reads these three values from the real commands and fails on an example value that none of them uses.
- The body ends its interface with the `## Activation` block, copied from the real one in `src/superclaude/commands/brainstorm.md`. A guide test requires three things in every command example: the `## Activation` line, the `**MANDATORY**` line and a `> Skill sc:<name>-protocol` line. That last line must name a skill that [section 2.2](#22-create-a-minimal-skill) shows, spelled exactly the same.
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

- The frontmatter `name` is `sc:hello-protocol` and the folder is `sc-hello-protocol`. That is the form of most skills here (`src/superclaude/skills/sc-task-protocol/SKILL.md` is one); [section 1.3](#13-the-activation-pattern) lists the exceptions. The `> Skill sc:hello-protocol` line of the command must match the `name` exactly.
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

