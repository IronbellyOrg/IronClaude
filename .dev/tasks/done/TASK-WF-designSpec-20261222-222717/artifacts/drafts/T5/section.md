# SuperClaude Developer Guide: Commands, Skills, and Agents

> **Last Updated**: 2026-12-22, the day this guide was last checked in full against the source. The guide names no release tag and no version.
> **Audience**: Developers creating, extending, or maintaining SuperClaude commands, skills, and agents. You need to know Markdown and YAML frontmatter; you do not need to know the codebase.
> **Source of Truth**: the files under `src/superclaude/`. Where this guide and a source file disagree, the source file wins, and the guide is the thing to fix.
> **Pointers**: Section 10 and the appendices point at real files in the repository instead of copying them. Those pointers assume a checkout close to the revision of this guide. In a much older or newer checkout a file may have moved or changed.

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

- **Personas** that activate domain-specific reasoning (security, architecture, frontend, and others). A command lists the personas it uses in its `personas:` frontmatter line.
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
- `ccsession-tag` is retired. Its frontmatter sets `user-invocable: false` and `disable-model-invocation: true`, so neither a user nor Claude can start it. The folder stays because the installer only installs a skill folder that has a `SKILL.md`. Do not use it as a model for anything.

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
- The project `.claude/` folders for commands, skills, agents, hooks and templates are git-ignored output of `make sync-dev`. Never stage them. The one tracked file under `.claude/` is `.claude/settings.json`.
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

